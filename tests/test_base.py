"""第一版的基本測試。每位組員的測試請寫在自己的檔案。"""
import service
from ai_client import make_fake_ask


def test_make_cards_success():
    result = service.make_cards("分層架構的筆記", "基礎", make_fake_ask())
    assert result["ok"] is True
    assert result["message"] == "已產生 3 張卡片。"
    assert len(result["cards"]) == 3
