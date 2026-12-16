import pytest

from product.voice import parse


@pytest.mark.parametrize("correction", ["đê hát hai... tôi quên mất rồi", "DH-12"])
def test_incomplete_correction_requires_confirmation(correction):
    assert parse(f"đơn DH-123, à nhầm, {correction}") == {
        "order_id": None,
        "confidence": 0.0,
        "evidence": "",
        "ask_back": True,
    }
