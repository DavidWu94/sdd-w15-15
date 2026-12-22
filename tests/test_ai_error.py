"""AI 失敗的測試（74klw）：AI 函式丟出例外時不會當掉，並回傳正確訊息。使用假的 AI，不需要 key。"""
import pytest

import service


def _make_failing_ask(exc):
    def ask(prompt):
        raise exc
    return ask


def test_ai_runtime_error_returns_error_message():
    result = service.make_cards("課堂筆記", "基礎", _make_failing_ask(RuntimeError("network error")))
    assert result["ok"] is False
    assert result["cards"] == []
    assert result["message"] == "AI 暫時無法回應，請稍後再試。"


@pytest.mark.parametrize(
    "exc",
    [TimeoutError("timeout"), ConnectionError("offline"), Exception("quota exceeded")],
)
def test_ai_various_exceptions_do_not_crash(exc):
    result = service.make_cards("課堂筆記", "基礎", _make_failing_ask(exc))
    assert result["ok"] is False
    assert result["cards"] == []
    assert result["message"] == "AI 暫時無法回應，請稍後再試。"
