# Cho sẵn: TraceRow.from_dict (harness/contracts.py) kiểm schema, kiểu và token
# của một dòng trace. paired_bootstrap_ci (harness/stats.py) cố định cách lấy mẫu.
import math

from harness.contracts import TraceRow, is_hash
from harness.stats import paired_bootstrap_ci


class EvidenceError(ValueError):
    pass


def check_integrity(base: list[dict], cand: list[dict], lock: dict) -> None:
    """Nhận hai trace val và khóa tương ứng, trả None khi bằng chứng hợp lệ.

    lock có tasks (map task_id sang sha256, protected, family), lock_hash,
    base_hash, cand_hash, evaluator_hash, budget_hash. Mọi vi phạm sau, và mọi
    dòng làm TraceRow.from_dict ném lỗi, đều gây EvidenceError:

    1. Mỗi nhánh có đúng tập task_id của lock, không thiếu, trùng hoặc thừa.
    2. split là "val", version là "v0" ở base và "v1" ở cand.
    3. config_hash bằng base_hash hoặc cand_hash theo nhánh; task_hash, family,
       protected khớp mục tác vụ; evaluator_hash, budget_hash, lock_hash khớp.
    4. usage.call_ids là list gồm 1 đến 3 phần tử khác nhau.
    5. Cả hai nhánh cùng một bộ (mode, model, seed, run_id).
    6. pair_order: sắp task_id, cặp thứ i (từ 0) dùng hai số 2i và 2i+1. i chẵn
       thì v0 nhận 2i, i lẻ thì v1 nhận 2i. Ví dụ task a: v0=0, v1=1; task b:
       v1=2, v0=3.

    Ví dụ 39 trong 40 task_id là lỗi, CLI ghi ERROR và thoát 2.

    Xem docs/GUIDE.md § CP4, docs/CONTRACTS.md § Bằng chứng gate.
    """
    if not isinstance(lock, dict) or not isinstance(lock.get("tasks"), dict):
        raise EvidenceError("Lock thiếu map tasks hợp lệ")
    tasks = lock["tasks"]
    expected_ids = set(tasks)
    if not expected_ids or any(not isinstance(task_id, str) or not task_id for task_id in expected_ids):
        raise EvidenceError("Lock có task_id không hợp lệ")
    for key in ("base_hash", "cand_hash", "evaluator_hash", "budget_hash", "lock_hash"):
        value = lock.get(key)
        if not is_hash(value):
            raise EvidenceError(f"Lock thiếu hash hợp lệ: {key}")
    for task_id, task in tasks.items():
        if (not isinstance(task, dict)
                or not is_hash(task.get("sha256"))
                or not isinstance(task.get("family"), str) or not task["family"]
                or type(task.get("protected")) is not bool):
            raise EvidenceError(f"Metadata task trong lock không hợp lệ: {task_id}")

    branches = ((base, "v0", lock["base_hash"]), (cand, "v1", lock["cand_hash"]))
    branch_rows = []
    common_conditions = None

    for rows, version, config_hash in branches:
        if not isinstance(rows, list):
            raise EvidenceError("Trace phải là danh sách")
        by_id = {}
        for raw in rows:
            if not isinstance(raw, dict):
                raise EvidenceError("Dòng trace không phải object")
            try:
                trace = TraceRow.from_dict(raw)
            except (TypeError, ValueError, KeyError) as exc:
                raise EvidenceError(f"Trace không hợp lệ: {exc}") from exc

            task_id = trace.task_id
            if not isinstance(task_id, str) or not task_id:
                raise EvidenceError("Trace thiếu task_id hợp lệ")
            if (not isinstance(trace.family, str) or not trace.family
                    or not isinstance(trace.split, str) or not isinstance(trace.version, str)
                    or not isinstance(trace.model, str) or not isinstance(trace.run_id, str)):
                raise EvidenceError(f"Metadata trace không hợp lệ: {task_id}")
            if task_id in by_id:
                raise EvidenceError(f"Trace trùng task_id: {task_id}")
            task = tasks.get(task_id)
            if task is None:
                raise EvidenceError(f"Trace có task_id ngoài lock: {task_id}")
            if trace.split != "val" or trace.version != version:
                raise EvidenceError(f"Sai split hoặc version: {task_id}")
            if trace.config_hash != config_hash:
                raise EvidenceError(f"Sai config_hash: {task_id}")
            if (trace.task_hash != task["sha256"] or trace.family != task["family"]
                    or trace.protected != task["protected"]):
                raise EvidenceError(f"Metadata task không khớp lock: {task_id}")
            if (trace.evaluator_hash != lock["evaluator_hash"]
                    or trace.budget_hash != lock["budget_hash"]
                    or trace.lock_hash != lock["lock_hash"]):
                raise EvidenceError(f"Hash bằng chứng không khớp lock: {task_id}")

            call_ids = trace.usage.get("call_ids")
            if (not isinstance(call_ids, list) or not 1 <= len(call_ids) <= 3
                    or any(not isinstance(call_id, str) or not call_id for call_id in call_ids)
                    or len(set(call_ids)) != len(call_ids)):
                raise EvidenceError(f"usage.call_ids không hợp lệ: {task_id}")
            if type(trace.pair_order) is not int:
                raise EvidenceError(f"pair_order không hợp lệ: {task_id}")

            conditions = (trace.mode, trace.model, trace.seed, trace.run_id)
            if common_conditions is None:
                common_conditions = conditions
            elif conditions != common_conditions:
                raise EvidenceError("Mode, model, seed hoặc run_id không đồng nhất")
            by_id[task_id] = trace

        if set(by_id) != expected_ids:
            raise EvidenceError("Tập task_id của trace thiếu hoặc thừa so với lock")
        branch_rows.append(by_id)

    base_by_id, cand_by_id = branch_rows
    for index, task_id in enumerate(sorted(expected_ids)):
        base_order = 2 * index + (index % 2)
        cand_order = 2 * index + (1 - index % 2)
        if (base_by_id[task_id].pair_order != base_order
                or cand_by_id[task_id].pair_order != cand_order):
            raise EvidenceError(f"pair_order không khớp: {task_id}")


def paired_table(base, cand, protected: set[str]) -> dict:
    """Nhận hai trace đã kiểm và tập ID protected, trả bảng kết quả ghép cặp.

    Khóa kết quả gồm n11, b, c, n00, c_protected và flips. Ghép theo task_id
    dù thứ tự list khác nhau. Không có cặp đổi kết quả thì flips rỗng.
    Ví dụ 2 cặp từ trượt thành đạt và 1 cặp protected từ đạt thành trượt
    cho b=2, c=1, c_protected=1. Bằng chứng lỗi thuộc check_integrity.

    Xem docs/STATS.md § Bảng ghép cặp.
    """
    base_by_id = {row["task_id"]: row for row in base}
    cand_by_id = {row["task_id"]: row for row in cand}
    n11 = b = c = n00 = c_protected = 0
    flips = []

    for task_id in sorted(set(base_by_id) & set(cand_by_id)):
        before = base_by_id[task_id]
        after = cand_by_id[task_id]
        if before["passed"] and after["passed"]:
            n11 += 1
        elif not before["passed"] and after["passed"]:
            b += 1
            flips.append({
                "task_id": task_id,
                "family": after["family"],
                "direction": "b",
                "protected": after["protected"],
            })
        elif before["passed"] and not after["passed"]:
            c += 1
            c_protected += int(task_id in protected)
            flips.append({
                "task_id": task_id,
                "family": after["family"],
                "direction": "c",
                "protected": after["protected"],
            })
        else:
            n00 += 1

    return {
        "n11": n11,
        "b": b,
        "c": c,
        "n00": n00,
        "c_protected": c_protected,
        "flips": flips,
    }


def mcnemar_exact(b: int, c: int) -> float:
    """Nhận số nguyên không âm b, c và trả xác suất McNemar exact hai phía.

    Giá trị nằm trong [0, 1]. Không có cặp bất đồng thì p=1. Đầu vào ngoài
    miền gây ValueError. Ví dụ b=10, c=4 cho p xấp xỉ 0,1796.

    Xem docs/STATS.md § McNemar exact.
    """
    if type(b) is not int or type(c) is not int or b < 0 or c < 0:
        raise ValueError("b và c phải là số nguyên không âm")
    discordant = b + c
    if discordant == 0:
        return 1.0
    tail = sum(math.comb(discordant, index) for index in range(min(b, c) + 1))
    return min(1.0, 2 * tail / (2 ** discordant))


def decide(stats: dict, prereg: dict) -> tuple[str, list[str]]:
    """Nhận thống kê val hợp lệ và ngưỡng khóa, trả quyết định cùng lý do.

    ACCEPT khi thỏa mọi ngưỡng gate, danh sách lý do khi đó rỗng hoặc chứa
    ghi chú. REJECT trả đúng một chuỗi tiếng Việt cho mỗi ngưỡng bị vi phạm,
    chỉ áp alpha nếu require_significance bật. Giá trị bằng
    ngưỡng được chấp nhận. Ví dụ gain=3 với min_net_gain=4 cho REJECT,
    CLI thoát 1. EvidenceError và ERROR thuộc bước kiểm bằng chứng.

    Xem docs/BENCHMARK.md § Ngưỡng, docs/CONTRACTS.md § Bằng chứng gate.
    """
    reasons = []
    if stats["delta_pp"] < prereg["min_net_gain"]:
        reasons.append(
            f"Δpass {stats['delta_pp']:.2f} pp thấp hơn min_net_gain={prereg['min_net_gain']} pp"
        )
    if stats["c"] > prereg["max_broken"]:
        reasons.append(f"Số bài bị hỏng c={stats['c']} vượt max_broken={prereg['max_broken']}")
    if stats["c_protected"] > prereg["max_protected_broken"]:
        reasons.append(
            f"Số bài protected bị hỏng c_protected={stats['c_protected']} "
            f"vượt max_protected_broken={prereg['max_protected_broken']}"
        )
    if stats["critical"] > prereg["max_critical"]:
        reasons.append(
            f"Số lỗi critical={stats['critical']} vượt max_critical={prereg['max_critical']}"
        )
    if stats["token_increase_pct"] > prereg["max_token_increase_pct"]:
        reasons.append(
            f"Tăng token {stats['token_increase_pct']:.2f}% vượt "
            f"max_token_increase_pct={prereg['max_token_increase_pct']}%"
        )
    if prereg["require_significance"] and stats["p_value"] > prereg["alpha"]:
        reasons.append(f"p-value {stats['p_value']:.4f} vượt alpha={prereg['alpha']}")
    return ("REJECT", reasons) if reasons else ("ACCEPT", [])
