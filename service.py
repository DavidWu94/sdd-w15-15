"""應用邏輯：檢查輸入、組指令、整理 AI 回覆、決定訊息。

不 import groq、不 import gradio；AI 函式（ask）由外面傳進來。
"""
import re

from config import CARD_COUNT, LEVELS, MAX_NOTE_CHARS

# 可接受「Q: 」「Q：」「Q1: 」「**Q:** 」等 AI 常見的寫法
_LINE = re.compile(r"^[\s*#>-]*([QA])\s*\d*[\s*]*[:：][\s*]*(.*?)[\s*]*$", re.IGNORECASE)


def _result(ok, message, cards=None):
    return {"ok": ok, "message": message, "cards": cards or []}


def check_input(notes, level):
    """輸入有問題就回傳錯誤訊息，沒問題回傳 None。"""
    if not notes or not notes.strip():
        return "請先貼上筆記內容。"
    if len(notes) > MAX_NOTE_CHARS:
        return f"筆記太長，請在 {MAX_NOTE_CHARS} 字以內。"
    if level not in LEVELS:
        return "請選擇難度。"
    return None


def build_prompt(notes, level):
    """組出給 AI 的指令。"""
    return (
        f"請根據下面的課堂筆記，用繁體中文出 {CARD_COUNT} 張「{level}」難度的複習卡片。\n"
        "每張卡片用兩行回答：一行以「Q:」開頭寫問題，一行以「A:」開頭寫答案。\n"
        "每個答案請保持簡短，控制在 50 字以內。\n"
        "不要加上其他說明。\n\n"
        f"課堂筆記：\n{notes}"
    )


def parse_cards(reply):
    """把 AI 的回覆整理成 [{"q": 問題, "a": 答案}, ...]，最多 CARD_COUNT 張。"""
    cards, question = [], ""
    for line in (reply or "").splitlines():
        match = _LINE.match(line)
        if not match:
            continue
        kind, text = match[1].upper(), match[2]
        if kind == "Q":
            question = text
        elif question and text:
            cards.append({"q": question, "a": text})
            question = ""
    return cards[:CARD_COUNT]


def make_cards(notes, level, ask):
    """整個流程的入口，回傳 {"ok", "message", "cards"}。"""
    error = check_input(notes, level)
    if error:
        return _result(False, error)
    try:
        reply = ask(build_prompt(notes, level))
    except Exception:
        return _result(False, "AI 暫時無法回應，請稍後再試。")
    cards = parse_cards(reply)
    if not cards:
        return _result(False, "AI 回覆格式不正確，請再試一次。")
    return _result(True, f"已產生 {len(cards)} 張卡片。", cards)
