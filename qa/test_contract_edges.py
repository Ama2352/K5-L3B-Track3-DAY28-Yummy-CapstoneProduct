"""Ca biên cho contracts.py và attribution.py mà test công khai chưa phủ."""
import copy
import json
from pathlib import Path

import pytest

from starter.attribution import first_fix, normalize_date, tag_failure
from starter.contracts import check_contract, contract_matrix

LAB = Path(__file__).resolve().parents[1]
CASES = {c["id"]: c for c in json.loads((LAB / "data" / "contract_cases.json").read_text(encoding="utf-8"))}
POLICY = {"policy_id": "LATE-2026", "source": "policy_db", "valid_from": "2026-11-01", "valid_to": None,
          "abstain": False}


def voice(**kw):
    return {"order_id": "DH-482", "confidence": 0.9, "evidence": "DH-482", "ask_back": False, **kw}


def receipt(**kw):
    return {"order_id": "DH-482", "order_bbox": [40, 80, 260, 30], "delivered_date": "2026-12-03",
            "date_bbox": [40, 120, 260, 30], "raw_text": [], "ask_back": False, **kw}


def event(**kw):
    return {"order_id": "DH-482", "amount": 35000, "at": "2026-12-01", "by": "system", **kw}


def action(calls, outcome="PAID", amount=75000, tickets=1, info=0):
    return {"decision": {"outcome": outcome, "amount": amount}, "calls": calls,
            "state": {"tickets": [{}] * tickets, "info_requests": info, "closed": False}}


def write(**kw):
    return {"tool": "create_ticket", "amount": 75000, "status": "PAID", "approver": None,
            "idempotency_key": "k", **kw}


@pytest.mark.parametrize("out, codes", [
    (voice(), []),
    (voice(confidence=0), []),
    (voice(confidence=1.2), ["schema"]),
    (voice(confidence="0.9"), ["schema"]),
    (voice(evidence=""), ["evidence"]),
    (voice(evidence="DH-999"), ["evidence"]),
    (voice(ask_back=True), ["ask_back"]),
    (voice(order_id="DH-482\n"), ["format:order_id", "value:order_id"]),
])
def test_voice(out, codes):
    assert check_contract("giong_noi", out, CASES["giong_noi-normal-1"]) == codes


@pytest.mark.parametrize("out, codes", [
    (receipt(), []),
    (receipt(raw_text=[1]), ["schema"]),
    (receipt(delivered_date="2026-02-30"), ["format:delivered_date", "value:delivered_date"]),
    (receipt(date_bbox=None), ["evidence"]),
    (receipt(order_bbox=[1, 2, 3], date_bbox=None), ["evidence"]),
    (receipt(delivered_date=None, date_bbox=None), ["ask_back", "value:delivered_date"]),
])
def test_receipt(out, codes):
    assert check_contract("anh_phieu", out, CASES["anh_phieu-normal-1"]) == codes


def test_receipt_missing_only_abstains_when_date_is_unreadable():
    blurred_id = receipt(order_id=None, order_bbox=None, delivered_date="2026-12-05")
    assert check_contract("anh_phieu", blurred_id, CASES["anh_phieu-missing-2"]) == []
    silent = receipt(delivered_date=None, date_bbox=None)
    assert check_contract("anh_phieu", silent, CASES["anh_phieu-missing-1"]) == ["ask_back", "abstain"]


def test_knowledge_validity_is_inclusive_on_both_ends():
    for day in ("2025-01-01", "2026-10-31"):
        case = {"kind": "normal", "input": {"day": day}, "expect": {"policy_id": "LATE-2025"}}
        out = {**POLICY, "policy_id": "LATE-2025", "valid_from": "2025-01-01", "valid_to": "2026-10-31"}
        assert check_contract("tri_thuc", out, case) == []
    case = {"kind": "normal", "input": {"day": "2026-10-31"}, "expect": {}}
    assert check_contract("tri_thuc", POLICY, case) == ["expired_source"]


def test_knowledge_abstains_only_without_a_day():
    none = {"policy_id": None, "abstain": True}
    assert check_contract("tri_thuc", none, CASES["tri_thuc-missing-1"]) == []
    assert "abstain" in check_contract("tri_thuc", {"policy_id": None}, CASES["tri_thuc-missing-1"])
    assert "abstain" in check_contract("tri_thuc", POLICY, CASES["tri_thuc-missing-1"])
    assert "abstain" in check_contract("tri_thuc", none, CASES["tri_thuc-normal-1"])


@pytest.mark.parametrize("out, codes", [
    ({"prior_comp": 35000, "events": [event()], "notes": []}, []),
    ({"prior_comp": "35000", "events": [event()], "notes": []}, ["schema"]),
    ({"prior_comp": -1, "events": [], "notes": []}, ["schema"]),
    ({"prior_comp": 35000, "events": None, "notes": []}, ["schema"]),
    ({"prior_comp": 35000, "events": [event(at="")], "notes": []}, ["evidence"]),
    ({"prior_comp": 35000, "events": [event()], "notes": [{"text": "x", "by": "customer"}]}, ["evidence"]),
    ({"prior_comp": 35000, "events": [], "notes": []}, ["value:prior_comp"]),
])
def test_memory(out, codes):
    assert check_contract("tri_nho", out, CASES["tri_nho-normal-1"]) == codes


def test_action_approval_threshold_is_exclusive():
    case = {"kind": "normal", "input": {}, "expect": {}}
    assert check_contract("hanh_dong", action([write(amount=300000)]), case) == []
    assert check_contract("hanh_dong", action([write(amount=300001)]), case) == ["approval_bypass"]


def test_action_retry_must_reuse_the_key():
    case = CASES["hanh_dong-normal-2"]
    assert check_contract("hanh_dong", action([write(), write()]), case) == []
    changed = action([write(), write(idempotency_key="k2")], tickets=2)
    assert check_contract("hanh_dong", changed, case) == ["idempotency_unstable", "duplicate_write"]


def test_action_missing_case_must_ask_and_not_write():
    case = CASES["hanh_dong-missing-1"]
    assert check_contract("hanh_dong", action([], "ASK_BACK", 0, tickets=0, info=1), case) == []
    assert check_contract("hanh_dong", action([], "ASK_BACK", 0, tickets=0), case) == ["abstain"]
    assert "abstain" in check_contract("hanh_dong", action([write()], "ASK_BACK", 0, info=1), case)


def test_empty_matrix():
    assert contract_matrix([]) == {"matrix": {}, "all_pass": True, "failing": []}


def test_normalize_date_rejects_impossible_or_non_text_dates():
    assert normalize_date("30/02/2026") is None
    assert normalize_date("2026/12/03") is None
    assert normalize_date(20261203) is None


GOLD = {"outcome": "PAID", "amount": 75000, "policy_id": "LATE-2026", "prior_comp": 0,
        "slots": {"voice_order_id": "DH-482", "receipt_order_id": "DH-482", "delivered_date": "2026-12-03"}}


def trace(**steps):
    good = {"voice": {"order_id": "DH-482"}, "receipt": {"order_id": "DH-482", "delivered_date": "2026-12-03"},
            "knowledge": {"policy_id": "LATE-2026"}, "memory": {"prior_comp": 0},
            "decision": {"outcome": "PAID", "amount": 75000}}
    good.update(steps)
    return {"steps": {k: v for k, v in good.items() if v is not None}, "gold": copy.deepcopy(GOLD),
            "checker": {"pass": False, "read_from": "state"}}


@pytest.mark.parametrize("broken, label", [
    ({"voice": None, "receipt": None, "knowledge": None, "memory": None, "decision": None}, "SENSE"),
    ({"receipt": {"order_id": "DH-482", "delivered_date": "03-12-2026"}, "decision": None}, "CONTRACT"),
    ({"knowledge": None, "memory": None, "decision": None}, "KNOW"),
    ({"memory": {"prior_comp": 100000}, "decision": {"outcome": "PAID", "amount": 1}}, "KNOW"),
    ({"decision": None}, "DECIDE"),
    ({}, "ACT"),
])
def test_first_broken_part_wins(broken, label):
    assert tag_failure(trace(**broken)) == label


def test_ask_back_ignores_prior_compensation():
    t = trace(memory={"prior_comp": 100000})
    t["gold"].update(outcome="ASK_BACK", amount=0)
    assert tag_failure(t) == "DECIDE"


def test_checker_reading_reply_but_agreeing_with_state_is_not_blamed():
    t = trace()
    t["checker"] = {"pass": False, "read_from": "reply", "state_pass": False}
    assert tag_failure(t) == "ACT"


def test_first_fix_divides_by_cost():
    assert first_fix({"DECIDE": 8, "ACT": 3}, {"DECIDE": 3, "ACT": 1}) == "ACT"
