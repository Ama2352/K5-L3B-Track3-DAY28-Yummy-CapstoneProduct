"""Giọng nói → lõi: chuẩn hoá mã đơn từ transcript (Ngày 26)."""
from __future__ import annotations

import re

WORD2DIGIT = {"không": "0", "linh": "0", "một": "1", "mốt": "1", "hai": "2", "ba": "3", "bốn": "4",
              "tư": "4", "năm": "5", "lăm": "5", "sáu": "6", "bảy": "7", "bẩy": "7", "tám": "8", "chín": "9"}
FILLERS = {"à", "ừ", "ờ", "thì", "là", "số"}
_ORDER_START = re.compile(r"\b(?:dh[\s-]?(?P<digits>\d+)|đê\s+hát)\b", re.I)
_TOKEN = re.compile(r"[^\s,.!?]+")


def parse(transcript: str) -> dict:
    """Trả slot theo hợp đồng giong_noi (docs/CONTRACTS.md)."""
    out = {"order_id": None, "confidence": 0.0, "evidence": "", "ask_back": True}
    mentions = list(_ORDER_START.finditer(transcript))
    if not mentions:
        return out

    # An incomplete final attempt invalidates an earlier candidate.
    start = mentions[-1]
    written = start.group("digits")
    if written is not None:
        if len(written) == 3:
            out.update(order_id=f"DH-{written}", confidence=0.95, evidence=start.group(), ask_back=False)
        return out

    digits: list[str] = []
    for token in _TOKEN.finditer(transcript, start.end()):
        word = token.group().lower()
        if word in FILLERS:
            continue
        if word not in WORD2DIGIT:
            break
        digits.append(WORD2DIGIT[word])
        if len(digits) == 3:
            evidence = transcript[start.start():token.end()]
            out.update(order_id="DH-" + "".join(digits), confidence=0.8, evidence=evidence, ask_back=False)
            break
    return out
