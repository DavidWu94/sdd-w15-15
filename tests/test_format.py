"""測試 AI 回覆格式異常時 service.make_cards 的處理。"""
import service
from ai_client import make_fake_ask


def test_reply_missing_qa():
    result = service.make_cards("分層架構的筆記", "基礎", make_fake_ask("這段內容完全沒有問答格式"))
    assert result["ok"] is False
    assert result["message"] == "AI 回覆格式不正確，請再試一次。"
    assert result["cards"] == []


def test_reply_empty_string():
    result = service.make_cards("分層架構的筆記", "基礎", make_fake_ask(""))
    assert result["ok"] is False
    assert result["message"] == "AI 回覆格式不正確，請再試一次。"
    assert result["cards"] == []


def test_reply_only_q_without_a():
    result = service.make_cards("分層架構的筆記", "基礎", make_fake_ask("Q: 什麼是分層架構？"))
    assert result["ok"] is False
    assert result["message"] == "AI 回覆格式不正確，請再試一次。"
    assert result["cards"] == []
