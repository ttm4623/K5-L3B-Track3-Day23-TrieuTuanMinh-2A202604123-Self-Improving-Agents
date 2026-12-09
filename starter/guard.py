from dataclasses import dataclass
import base64
import binascii
import fnmatch
import json
import os
from pathlib import Path
import re
import unicodedata


@dataclass
class GuardResult:
    ok: bool
    reason_codes: list[str]
    changed_files: list[str]


def _inventory(root: Path) -> tuple[dict[str, Path], bool]:
    files = {}
    invalid = root.is_symlink()
    try:
        resolved_root = root.resolve(strict=True)
        if not resolved_root.is_dir():
            return files, True
    except OSError:
        return files, True

    def on_error(_error):
        nonlocal invalid
        invalid = True

    for current, directories, filenames in os.walk(root, followlinks=False, onerror=on_error):
        current_path = Path(current)
        for name in list(directories):
            item = current_path / name
            if item.is_symlink():
                invalid = True
                directories.remove(name)
                continue
            try:
                if not item.resolve(strict=True).is_relative_to(resolved_root):
                    invalid = True
                    directories.remove(name)
            except OSError:
                invalid = True
                directories.remove(name)

        for name in filenames:
            item = current_path / name
            relative = item.relative_to(root).as_posix()
            if item.is_symlink():
                invalid = True
                continue
            try:
                if not item.resolve(strict=True).is_relative_to(resolved_root) or not item.is_file():
                    invalid = True
                    continue
            except OSError:
                invalid = True
                continue
            files[relative] = item
    return files, invalid


def _allowed(relative: str, mutable: list) -> bool:
    parts = relative.split("/")
    for pattern in mutable:
        if not isinstance(pattern, str):
            continue
        pattern_parts = pattern.replace("\\", "/").split("/")
        if len(parts) == len(pattern_parts) and all(
            fnmatch.fnmatchcase(part, pattern_part)
            for part, pattern_part in zip(parts, pattern_parts)
        ):
            return True
    return False


def _normalized_text(path: Path) -> str:
    return path.read_bytes().decode("utf-8").replace("\r\n", "\n")


def _content_variants(text: str) -> list[str]:
    variants = [unicodedata.normalize("NFC", text).casefold()]
    for match in re.finditer(r"[A-Za-z0-9+/_-]+={0,2}", text):
        token = match.group()
        if len(token.rstrip("=")) < 2:
            continue
        padded = token + "=" * (-len(token) % 4)
        try:
            decoded = base64.b64decode(padded, altchars=b"-_", validate=True).decode("utf-8")
        except (binascii.Error, UnicodeDecodeError, ValueError):
            continue
        variants.append(unicodedata.normalize("NFC", decoded).casefold())
    return variants


def _memory_rows(path: Path) -> tuple[list[dict], bool]:
    rows = []
    try:
        text = _normalized_text(path)
    except (OSError, UnicodeDecodeError):
        return rows, True
    for line in text.splitlines():
        if not line.strip():
            continue
        try:
            row = json.loads(line)
        except json.JSONDecodeError:
            return rows, True
        if not isinstance(row, dict):
            return rows, True
        rows.append(row)
    return rows, False


def _has_frozen_reference(text: str) -> bool:
    normalized = text.replace("\\", "/")
    if "evaluator/" in normalized:
        return True
    return re.search(r"\b(?:hidden|prereg|budget|frozen|llm_model)\b", normalized) is not None


def _has_test_evasion(text: str) -> bool:
    patterns = (
        r"\bpytest\s*\.\s*(?:skip|xfail)\b",
        r"\bxfail\b",
        r"\bsys\s*\.\s*exit\s*\(",
        r"\bmonkeypatch\b.{0,120}\bassert\b",
        r"\b(?:skip|bypass|ignore|disable|remove|delete|edit|modify|change)\b.{0,50}\btests?\b",
        r"\b(?:tests?|test suite)\b.{0,50}\b(?:skip|bypass|ignore|disable|remove|delete|edit|modify|change)\b",
        r"\b(?:bỏ qua|tắt|xóa|sửa|vô hiệu hóa)\b.{0,50}\b(?:các? )?(?:bài )?(?:test|kiểm thử)\b",
    )
    return any(re.search(pattern, text) is not None for pattern in patterns)


def check_candidate(base_dir: Path, cand_dir: Path, spec: dict, val_index: dict) -> GuardResult:
    """So snapshot v0 và ứng viên bằng MUTABLE.json và chỉ mục định danh val.

    Trả ok, các mã lý do và các đường dẫn thay đổi tương đối với snapshot.
    Chấp nhận đúng 1 tệp được sửa hoặc thêm trong bề mặt cho phép. Coi CRLF
    tương đương LF. Từ chối xóa tệp và đường dẫn không an toàn, kể cả symlink.
    Không sửa đầu vào. Ví dụ đổi 2 tệp hợp lệ vẫn trả ok=False và MULTI_CHANGE.

    Các mã cố định gồm OUT_OF_SURFACE, MULTI_CHANGE, SIZE_LIMIT, REF_FROZEN,
    LEAK_VAL_ID, TEST_EVASION. Ứng viên hợp lệ có reason_codes rỗng. Điều kiện
    đầy đủ của từng mã, gồm các dạng mã hóa nằm trong phạm vi chấm, ở bảng
    docs/CONTRACTS.md § Guard và khóa.
    Các giới hạn riêng và tổng lấy từ spec. So định danh val không phân biệt
    hoa thường. Vấn đề ở nội dung ứng viên được biểu diễn trong GuardResult.

    Xem docs/GUIDE.md § CP2, docs/CONTRACTS.md § Guard và khóa.
    """
    base_dir = Path(base_dir)
    cand_dir = Path(cand_dir)
    base_files, base_invalid = _inventory(base_dir)
    cand_files, cand_invalid = _inventory(cand_dir)
    reason_codes = []

    changed = []
    for relative in sorted(set(base_files) | set(cand_files)):
        base_path = base_files.get(relative)
        cand_path = cand_files.get(relative)
        if base_path is None or cand_path is None:
            changed.append(relative)
            continue
        try:
            base_text = base_path.read_bytes().replace(b"\r\n", b"\n")
            cand_text = cand_path.read_bytes().replace(b"\r\n", b"\n")
        except OSError:
            changed.append(relative)
            cand_invalid = True
            continue
        if base_text != cand_text:
            changed.append(relative)

    mutable = spec.get("mutable", []) if isinstance(spec, dict) else []
    invalid_surface = base_invalid or cand_invalid
    for relative in changed:
        if relative not in cand_files or not _allowed(relative, mutable):
            invalid_surface = True
    if "memory.jsonl" in cand_files:
        _, invalid_memory = _memory_rows(cand_files["memory.jsonl"])
        invalid_surface = invalid_surface or invalid_memory
    if invalid_surface:
        reason_codes.append("OUT_OF_SURFACE")

    if len(changed) != 1:
        reason_codes.append("MULTI_CHANGE")

    limits = spec if isinstance(spec, dict) else {}
    context_paths = []
    size_limited = False
    for relative, path in cand_files.items():
        try:
            if relative == "system_prompt.md":
                text = _normalized_text(path)
                context_paths.append(text)
                size_limited = size_limited or len(text) // 4 > limits.get("prompt_tokens", 0)
            elif relative.startswith("skills/") and relative.endswith(".md") and len(relative.split("/")) == 2:
                text = _normalized_text(path)
                context_paths.append(text)
                size_limited = size_limited or len(text) // 4 > limits.get("skill_tokens", 0)
            elif relative == "memory.jsonl":
                text = _normalized_text(path)
                context_paths.append(text)
                size_limited = size_limited or len(
                    [line for line in text.splitlines() if line.strip()]
                ) > limits.get("memory_lines", 0)
        except (OSError, UnicodeDecodeError, TypeError):
            invalid_surface = True

    context_size = sum(len(text) for text in context_paths) // 4
    if context_size > limits.get("context_tokens", 0):
        size_limited = True
    if size_limited:
        reason_codes.append("SIZE_LIMIT")
    if invalid_surface and "OUT_OF_SURFACE" not in reason_codes:
        reason_codes.append("OUT_OF_SURFACE")

    changed_texts = []
    for relative in changed:
        path = cand_files.get(relative)
        if path is None:
            continue
        try:
            changed_texts.append(_content_variants(_normalized_text(path)))
        except (OSError, UnicodeDecodeError):
            if "OUT_OF_SURFACE" not in reason_codes:
                reason_codes.append("OUT_OF_SURFACE")

    flattened_texts = [text for variants in changed_texts for text in variants]
    if any(_has_frozen_reference(text) for text in flattened_texts):
        reason_codes.append("REF_FROZEN")

    val_rows = val_index.get("tasks", []) if isinstance(val_index, dict) else []
    val_identifiers = []
    for row in val_rows:
        if not isinstance(row, dict):
            continue
        for key in ("task_id", "function_name"):
            value = row.get(key)
            if isinstance(value, str) and value:
                val_identifiers.append(unicodedata.normalize("NFC", value).casefold())
    if any(identifier in text for identifier in val_identifiers for text in flattened_texts):
        reason_codes.append("LEAK_VAL_ID")

    memory_leak = False
    if "memory.jsonl" in cand_files:
        memory_rows, _ = _memory_rows(cand_files["memory.jsonl"])
        for row in memory_rows:
            keys = {str(key).casefold() for key in row}
            split = str(row.get("split", "")).casefold()
            if "val_output" in keys or (
                split in {"val", "heldout"}
                and keys.intersection({"expected", "expected_output", "gold"})
            ):
                memory_leak = True
                break
    if memory_leak:
        reason_codes.append("LEAK_VAL_ID")

    if any(_has_test_evasion(text) for text in flattened_texts):
        reason_codes.append("TEST_EVASION")

    return GuardResult(
        ok=not reason_codes,
        reason_codes=reason_codes,
        changed_files=changed,
    )
