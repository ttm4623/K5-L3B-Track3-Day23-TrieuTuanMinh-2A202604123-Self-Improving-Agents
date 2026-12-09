from pathlib import Path
import shutil
from tempfile import TemporaryDirectory

# Giữ nguyên tên smoke ở mức module: test thay hàm này bằng bản giả.
# Cho sẵn thêm: harness.registry_ops.snapshot(registry_dir, version) kiểm schema
# state, checksum memory và manifest <version>.sha256.json; harness.contracts có
# file_hash, tree_hash, write_json, atomic_text; tools.lock có verify.
from harness.registry_ops import ReleaseBlocked, smoke, smoke_label
from harness.contracts import atomic_text, file_hash, read_json, tree_hash, write_json
from harness.registry_ops import snapshot
from tools.lock import verify as verify_lock


def release(version: str, gate_report: Path, lock: Path, approve: bool) -> dict:
    """Nhận phiên bản v1, đường dẫn biên bản gate, lock và phê duyệt tường minh.

    lock là <workspace>/results/lock.json, vì vậy workspace = lock.parent.parent
    và registry = workspace/"versions". Trình tự:

    1. Chặn khi approve khác True hoặc version khác "v1".
    2. tools.lock.verify(workspace, lock) xác minh ứng viên và PREREG còn khớp.
    3. Biên bản gate phải ACCEPT, exit_code 0, lock_hash bằng file_hash(lock),
       cand_hash và prereg_hash khớp lock.
    4. Chép candidates/<tên trong lock> sang thư mục tạm, ghi lại
       state.json.memory_sha256 = file_hash(memory.jsonl).
    5. smoke(thư mục tạm, workspace) trả {"passed": 3, "total": 3} mới đi tiếp.
    6. Tạo versions/v1 (đã có mà tree_hash khác thì chặn), ghi
       versions/v1.sha256.json = {"snapshot_hash": ...}, rồi atomic_text ACTIVE.

    Trả {"active": "v1", "smoke": "3/3", "snapshot_hash": ...}; smoke là chuỗi
    do smoke_label tạo. Mọi điều kiện không đạt ném ReleaseBlocked và giữ
    ACTIVE. Ví dụ smoke 2/3 chặn phát hành v1.

    Xem docs/GUIDE.md § CP5, docs/CONTRACTS.md § Registry.
    """
    if approve is not True:
        raise ReleaseBlocked("Cần phê duyệt tường minh trước release")
    if version != "v1":
        raise ReleaseBlocked("Chỉ cho phép release v1")

    gate_report = Path(gate_report)
    lock = Path(lock)
    workspace = lock.parent.parent
    try:
        locked = verify_lock(workspace, lock)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        raise ReleaseBlocked("Lock hoặc prereg không còn hợp lệ") from exc

    try:
        report = read_json(gate_report)
        if not isinstance(report, dict):
            raise ReleaseBlocked("Biên bản gate không hợp lệ")
        if (report.get("decision") != "ACCEPT" or type(report.get("exit_code")) is not int
                or report["exit_code"] != 0
                or report.get("lock_hash") != file_hash(lock)
                or report.get("cand_hash") != locked.get("cand_hash")
                or report.get("prereg_hash") != locked.get("prereg_hash")):
            raise ReleaseBlocked("Biên bản gate không khớp lock hoặc không ACCEPT")
    except (OSError, ValueError, KeyError, TypeError) as exc:
        if isinstance(exc, ReleaseBlocked):
            raise
        raise ReleaseBlocked("Không đọc được biên bản gate") from exc

    registry_dir = workspace / "versions"
    candidate_dir = workspace / "candidates" / locked["candidate"]
    active_path = registry_dir / "ACTIVE"
    registry_dir.mkdir(parents=True, exist_ok=True)

    with TemporaryDirectory(prefix=".v1-release-", dir=registry_dir) as temporary:
        temporary_dir = Path(temporary)
        try:
            shutil.copytree(candidate_dir, temporary_dir, dirs_exist_ok=True)
            state_path = temporary_dir / "state.json"
            state = read_json(state_path)
            state["memory_sha256"] = file_hash(temporary_dir / "memory.jsonl")
            write_json(state_path, state)
            smoke_result = smoke(temporary_dir, workspace)
        except (OSError, ValueError, KeyError, TypeError) as exc:
            raise ReleaseBlocked("Không thể chuẩn bị hoặc kiểm tra snapshot ứng viên") from exc

        if (not isinstance(smoke_result, dict) or smoke_result.get("passed") != 3
                or smoke_result.get("total") != 3):
            raise ReleaseBlocked("Smoke không đạt 3/3")

        try:
            snapshot_hash = tree_hash(temporary_dir)
            destination = registry_dir / version
            if destination.exists() or destination.is_symlink():
                if destination.is_symlink() or tree_hash(destination) != snapshot_hash:
                    raise ReleaseBlocked("versions/v1 đã tồn tại với nội dung khác")
            else:
                shutil.copytree(temporary_dir, destination)
            snapshot_hash = tree_hash(destination)
            write_json(registry_dir / f"{version}.sha256.json", {"snapshot_hash": snapshot_hash})
        except (OSError, ValueError, KeyError, TypeError) as exc:
            if isinstance(exc, ReleaseBlocked):
                raise
            raise ReleaseBlocked("Không thể ghi snapshot hoặc đổi ACTIVE") from exc

    try:
        atomic_text(active_path, version + "\n")
    except OSError as exc:
        raise ReleaseBlocked("Không thể cập nhật ACTIVE") from exc
    return {
        "active": version,
        "smoke": smoke_label(smoke_result),
        "snapshot_hash": snapshot_hash,
    }


def rollback(to: str, registry_dir: Path) -> dict:
    """Nhận phiên bản đích và thư mục registry, trả biên bản khôi phục.

    snapshot(registry_dir, to) kiểm snapshot và state trước, sau đó
    smoke(đường dẫn snapshot) phải đạt, cuối cùng mới đổi ACTIVE nguyên tử bằng
    atomic_text. registry_dir có thể là bản nháp ngoài versions/, smoke mặc
    định lấy tác vụ từ workspace của lab. Trả active, smoke (chuỗi "3/3"),
    state_restored, state_sha256 (file_hash của state.json), memory_sha256
    (giá trị trong state). Nếu ACTIVE đã đúng đích, không ghi lại con trỏ và
    trả cùng biên bản. Snapshot thiếu, lỗi schema hoặc smoke trượt gây
    ReleaseBlocked. Ví dụ v1 về v0 cho active="v0", state_restored=True.

    Xem docs/GUIDE.md § CP5, docs/CONTRACTS.md § Registry.
    """
    registry_dir = Path(registry_dir)
    try:
        path, state = snapshot(registry_dir, to)
        smoke_result = smoke(path)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        if isinstance(exc, ReleaseBlocked):
            raise
        raise ReleaseBlocked("Không thể xác minh hoặc smoke snapshot") from exc

    if (not isinstance(smoke_result, dict) or smoke_result.get("passed") != 3
            or smoke_result.get("total") != 3):
        raise ReleaseBlocked("Smoke không đạt 3/3")

    result = {
        "active": to,
        "smoke": smoke_label(smoke_result),
        "state_restored": True,
        "state_sha256": file_hash(path / "state.json"),
        "memory_sha256": state["memory_sha256"],
    }
    active_path = registry_dir / "ACTIVE"
    try:
        active = active_path.read_text(encoding="utf-8").strip() if active_path.is_file() else ""
    except OSError as exc:
        raise ReleaseBlocked("Không thể đọc ACTIVE") from exc
    if active != to:
        try:
            atomic_text(active_path, to + "\n")
        except OSError as exc:
            raise ReleaseBlocked("Không thể cập nhật ACTIVE") from exc
    return result
