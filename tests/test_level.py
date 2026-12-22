import pytest
import service
from ai_client import make_fake_ask


@pytest.mark.parametrize("level", ["基礎", "進階"])
def test_make_cards_valid_level(level):
    result = service.make_cards("分層架構的筆記", level, make_fake_ask())
    assert result["ok"] is True
    assert result["message"] == "已產生 3 張卡片。"
    assert len(result["cards"]) == 3


def test_make_cards_invalid_level():
    result = service.make_cards("分層架構的筆記", "不存在的難度", make_fake_ask())
    assert result["ok"] is False
    assert result["message"] == "請選擇難度。"
    assert result["cards"] == []


def test_make_cards_none_level():
    result = service.make_cards("分層架構的筆記", None, make_fake_ask())
    assert result["ok"] is False
    assert result["message"] == "請選擇難度。"
    assert result["cards"] == []