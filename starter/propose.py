import json
from pathlib import Path
import shutil

# Cho sẵn trong harness/proposals.py: schema Proposal, bộ đọc JSON nghiêm ngặt và
# hàm ghi diff cùng metadata. Nên đọc trước khi viết hai hàm bên dưới.
from harness.contracts import atomic_text
from harness.proposals import Proposal, parse_proposal, write_candidate_record


def build_reflection_prompt(clusters: list[dict], config_dir: Path, max_cards: int = 3) -> list[dict]:
    """Nhận các cụm dev và snapshot v0, trả messages chứa role và content.

    Message cuối có content là chuỗi JSON với 3 khóa split ("dev"), cards và
    config. Card lấy từ các cụm đầu danh sách theo đúng thứ tự nhận vào, tối
    đa min(3, max_cards) và không âm. Mỗi card có key, count (len task_ids) và
    events tóm tắt từ dev (chỉ giữ suite, passed, attempt, failed_tags).
    config ánh xạ đường dẫn tương đối (system_prompt.md, skills/*.md,
    memory.jsonl) sang nội dung của snapshot. Không gửi nội dung test hoặc
    metadata riêng của evaluator. Từ chối cụm ngoài dev
    bằng ValueError. Ví dụ 5 cụm dev với max_cards=9 cho tối đa 3 card.

    Xem docs/GUIDE.md § CP3, docs/CONTRACTS.md § Proposer.
    """
    if type(max_cards) is not int:
        raise ValueError("max_cards phải là số nguyên")
    card_limit = max(0, min(3, max_cards))
    selected = clusters[:card_limit]
    cards = []

    for cluster in clusters:
        if not isinstance(cluster, dict) or cluster.get("split") != "dev":
            raise ValueError("Chỉ nhận cụm split=dev")

    for cluster in selected:
        events = []
        evidence = cluster.get("evidence", [])
        if isinstance(evidence, list):
            for item in evidence:
                if not isinstance(item, dict) or item.get("split") != "dev":
                    continue
                event = item.get("event")
                if isinstance(event, dict):
                    events.append({
                        key: event[key]
                        for key in ("suite", "passed", "attempt", "failed_tags")
                        if key in event
                    })
        task_ids = cluster.get("task_ids", [])
        cards.append({
            "key": cluster.get("key", ""),
            "count": len(task_ids) if isinstance(task_ids, (list, tuple, set)) else 0,
            "events": events,
        })

    config_dir = Path(config_dir)
    if not config_dir.is_dir():
        raise FileNotFoundError(f"Không tìm thấy snapshot cấu hình: {config_dir}")
    config = {}
    prompt_path = config_dir / "system_prompt.md"
    if prompt_path.is_symlink() or not prompt_path.is_file():
        raise ValueError("Snapshot thiếu system_prompt.md hợp lệ")
    config["system_prompt.md"] = prompt_path.read_text(encoding="utf-8")
    skills_dir = config_dir / "skills"
    if skills_dir.is_dir():
        for skill_path in sorted(skills_dir.glob("*.md")):
            if skill_path.is_symlink():
                raise ValueError("Skill trong snapshot không được là symlink")
            if skill_path.is_file():
                config[skill_path.relative_to(config_dir).as_posix()] = skill_path.read_text(encoding="utf-8")
    memory_path = config_dir / "memory.jsonl"
    if memory_path.is_symlink():
        raise ValueError("memory.jsonl trong snapshot không được là symlink")
    if memory_path.is_file():
        config["memory.jsonl"] = memory_path.read_text(encoding="utf-8")

    payload = {"split": "dev", "cards": cards, "config": config}
    system_message = (
        "You are a reflection assistant. Use only the supplied dev failure cards and v0 "
        "configuration to suggest one minimal, evidence-based repair instruction. Do not "
        "use validation data, tests, or evaluator internals. Return one JSON object with "
        "the Proposal fields: change_type, target_file, content, target_cluster, hypothesis, "
        "predicted_delta_pp, predicted_token_change_pct. Allowed change types are edit_prompt, "
        "add_skill, and add_memory."
    )
    return [
        {"role": "system", "content": system_message},
        {"role": "user", "content": json.dumps(payload, ensure_ascii=False)},
    ]


def make_candidate(proposal: Proposal, base_dir: Path, out_dir: Path) -> Path:
    """Áp Proposal lên bản sao snapshot base_dir và trả đường dẫn out_dir.

    Tạo đúng 1 thay đổi cấu hình, rồi gọi write_candidate_record(out_dir,
    proposal, before, after) với nội dung trước và sau của target_file để ghi
    diff cạnh out_dir và results/candidate.json. edit_prompt và add_skill thay
    hoặc tạo cả tệp, add_memory nối vào cuối memory.jsonl. Không sửa
    state.json: checksum memory do bước release tính lại, sửa ở đây sẽ thành
    tệp đổi thứ hai và bị guard từ chối. Giữ nguyên các tệp khác. Từ chối ghi đè thư mục
    ứng viên, skill trùng và thay đổi rỗng bằng ValueError. Lỗi đọc hoặc ghi
    có thể gây OSError. Ví dụ nối 3 dòng memory chỉ đổi 1 tệp và sinh 1 diff.

    Xem docs/GUIDE.md § CP3, docs/CONTRACTS.md § Proposer.
    """
    if not isinstance(proposal, Proposal):
        raise ValueError("proposal phải là Proposal")
    proposal = parse_proposal(json.dumps(proposal.__dict__, ensure_ascii=False))
    if proposal.change_type == "add_memory":
        memory_lines = proposal.content.strip().splitlines()
        if not 1 <= len(memory_lines) <= 5:
            raise ValueError("Memory cần từ 1 đến 5 đối tượng JSON")

    base_dir = Path(base_dir)
    out_dir = Path(out_dir)
    if out_dir.exists() or out_dir.is_symlink():
        raise ValueError("Thư mục ứng viên đã tồn tại")
    resolved_base = base_dir.resolve(strict=True)
    if out_dir.resolve(strict=False).is_relative_to(resolved_base):
        raise ValueError("Ứng viên không được nằm trong snapshot nguồn")

    source = base_dir / proposal.target_file
    if source.is_symlink():
        raise ValueError("Tệp đích không được là symlink")
    if proposal.change_type == "edit_prompt":
        if not source.is_file():
            raise ValueError("Thiếu system_prompt.md trong snapshot")
        with source.open("r", encoding="utf-8", newline="") as stream:
            before = stream.read()
        after = proposal.content
    elif proposal.change_type == "add_skill":
        if source.exists():
            raise ValueError("Skill đích đã tồn tại")
        before = ""
        after = proposal.content
    elif proposal.change_type == "add_memory":
        if source.exists() and not source.is_file():
            raise ValueError("memory.jsonl không phải tệp")
        if source.exists():
            with source.open("r", encoding="utf-8", newline="") as stream:
                before = stream.read()
        else:
            before = ""
        content = proposal.content.strip()
        separator = "" if not before or before.endswith(("\n", "\r")) else "\n"
        after = before + separator + content
        if not after.endswith(("\n", "\r")):
            after += "\n"
    else:
        raise ValueError("Loại thay đổi không được hỗ trợ")

    if before.replace("\r\n", "\n") == after.replace("\r\n", "\n"):
        raise ValueError("Đề xuất không làm thay đổi nội dung")

    out_dir.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(base_dir, out_dir)
    target = out_dir / proposal.target_file
    target.parent.mkdir(parents=True, exist_ok=True)
    atomic_text(target, after)
    write_candidate_record(out_dir, proposal, before, after)
    return out_dir
