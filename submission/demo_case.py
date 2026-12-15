"""Chạy live MỘT ca trên slice của nhóm, cho nhịp 2 và nhịp 3 của demo.

    python submission/demo_case.py C-009              # bản hiện tại (product/)
    python submission/demo_case.py C-012 --v0         # bản v0 đóng băng, để so
    python submission/demo_case.py C-012 --seed 22
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

LAB = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LAB))

from logix.gen import load_slice  # noqa: E402
from logix.harness import load_parts, run_case  # noqa: E402


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("case_id")
    ap.add_argument("--seed", type=int, default=11)
    ap.add_argument("--v0", action="store_true", help="chạy baseline.product_v0 thay cho product/")
    a = ap.parse_args()
    pack = load_slice(LAB / "data" / "my_slice")
    case = next((c for c in pack["cases"] if c["case_id"] == a.case_id), None)
    if case is None:
        print(f"Không có {a.case_id} trong data/my_slice", file=sys.stderr)
        return 2
    t = run_case(case, pack["world"], a.seed, load_parts("baseline.product_v0" if a.v0 else "product"))
    s = t["steps"]
    view = {
        "case_id": t["case_id"], "seed": t["seed"], "kind": t["kind"],
        "voice": {k: s.get("voice", {}).get(k) for k in ("order_id", "evidence", "ask_back")},
        "receipt": {k: s.get("receipt", {}).get(k) for k in ("order_id", "delivered_date", "raw_text")},
        "knowledge": {k: s.get("knowledge", {}).get(k) for k in ("policy_id", "valid_from", "valid_to")},
        "decision": {k: s.get("decision", {}).get(k) for k in ("outcome", "amount", "needs_approval")},
        "tool_requests": [r.get("idempotency_key") for r in s.get("tool_requests", [])],
        "error": t["error"],
        "final_state": t["final_state"],
        "checker": t["checker"],
    }
    print(json.dumps(view, ensure_ascii=False, indent=2))
    return 0 if t["checker"]["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
