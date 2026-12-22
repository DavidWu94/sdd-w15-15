"""輸入檢查的測試（DavidWu94）：空白筆記與字數上限。使用假的 AI，不需要 key。"""
import pytest

import service
from ai_client import make_fake_ask


@pytest.mark.parametrize("notes", ["", "   ", "\n\t ", None])
def test_blank_notes_are_rejected(notes):
    result = service.make_cards(notes, "基礎", make_fake_ask())
    assert result["ok"] is False
    assert result["message"] == "請先貼上筆記內容。"


def test_1000_chars_is_accepted():
    result = service.make_cards("字" * 1000, "基礎", make_fake_ask())
    assert result["ok"] is True


def test_1001_chars_is_rejected():
    result = service.make_cards("字" * 1001, "基礎", make_fake_ask())
    assert result["ok"] is False
    assert result["message"] == "筆記太長，請在 1000 字以內。"


def test_ai_is_not_called_when_input_is_invalid():
    calls = []
    service.make_cards("", "基礎", calls.append)
    assert calls == []
