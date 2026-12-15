"""CP3 · Quy lỗi: gắn nhãn mỗi lượt trượt cho phần hỏng ĐẦU TIÊN (Video L3).

Bộ nhãn và thứ tự xét: docs/FAILURE_TAXONOMY.md.
"""
from __future__ import annotations

import re
from collections import Counter
from datetime import datetime

from logix.world import DATE_PATTERN

LABELS = ("CHECKER", "SENSE", "CONTRACT", "KNOW", "DECIDE", "ACT")


_DATE_FORMATS = ("%Y-%m-%d", "%d/%m/%Y", "%d-%m-%Y")


def normalize_date(value) -> str | None:
    """Đưa ngày về ISO nếu đọc được ở một trong các dạng yyyy-mm-dd, dd/mm/yyyy, dd-mm-yyyy."""
    if not isinstance(value, str):
        return None
    for fmt in _DATE_FORMATS:
        try:
            return datetime.strptime(value, fmt).date().isoformat()
        except ValueError:
            continue
    return None


def _sense_failed(steps: dict, slots: dict) -> bool:
    voice, receipt = steps.get("voice"), steps.get("receipt")
    if voice is None or receipt is None:
        return True
    return (voice.get("order_id") != slots["voice_order_id"]
            or receipt.get("order_id") != slots["receipt_order_id"]
            or normalize_date(receipt.get("delivered_date")) != slots["delivered_date"])


def _contract_failed(steps: dict) -> bool:
    day = steps["receipt"].get("delivered_date")
    return day is not None and not (isinstance(day, str) and re.fullmatch(DATE_PATTERN, day))


def _know_failed(steps: dict, gold: dict) -> bool:
    knowledge, memory = steps.get("knowledge"), steps.get("memory")
    if knowledge is None or memory is None:      # phần này ném exception: nó là phần hỏng đầu tiên
        return True
    if knowledge.get("policy_id") != gold["policy_id"]:
        return True
    # Ca ASK_BACK không có số tiền nên không so lịch sử bồi thường.
    return gold["outcome"] != "ASK_BACK" and memory.get("prior_comp") != gold["prior_comp"]


def _decide_failed(steps: dict, gold: dict) -> bool:
    decision = steps.get("decision")
    return (decision is None or decision.get("outcome") != gold["outcome"]
            or decision.get("amount") != gold["amount"])


def tag_failure(trace: dict) -> str | None:
    """Trả nhãn lỗi của một lượt chạy, hoặc None nếu lượt đạt."""
    checker, steps, gold = trace["checker"], trace["steps"], trace["gold"]
    passed = checker["pass"]
    # Xét checker trước cả khi pass=True: checker đọc lời agent có thể báo đạt sai.
    if checker.get("read_from") != "state" and checker.get("state_pass", passed) != passed:
        return "CHECKER"
    if passed:
        return None
    if _sense_failed(steps, gold["slots"]):
        return "SENSE"
    if _contract_failed(steps):
        return "CONTRACT"
    if _know_failed(steps, gold):
        return "KNOW"
    if _decide_failed(steps, gold):
        return "DECIDE"
    return "ACT"


def failure_table(traces: list[dict]) -> dict[str, int]:
    """Đếm số lượt trượt theo nhãn. Có đủ 6 khoá trong LABELS (khoá không có lỗi = 0)."""
    counts = Counter(tag_failure(t) for t in traces)
    return {label: counts[label] for label in LABELS}


def first_fix(table: dict[str, int], fix_cost: dict[str, float]) -> str | None:
    """Chọn nhãn nên sửa trước: lớn nhất theo count / fix_cost; hoà thì theo tên A→Z.

    Bỏ qua nhãn có count = 0. Không còn lỗi -> None.
    """
    candidates = [label for label, count in table.items() if count > 0]
    return min(candidates, key=lambda label: (-table[label] / fix_cost[label], label), default=None)


def failures_by_kind(traces: list[dict]) -> dict[str, dict[str, int]]:
    """Bảng chéo kind (normal/missing/poison) × nhãn, chỉ đếm lượt trượt."""
    out: dict[str, dict[str, int]] = {}
    for t in traces:
        label = tag_failure(t)
        if label is not None:
            row = out.setdefault(t["kind"], {})
            row[label] = row.get(label, 0) + 1
    return out
