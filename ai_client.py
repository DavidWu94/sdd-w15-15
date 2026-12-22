"""AI 呼叫：把一段指令送給 AI，拿回一段文字。只有這個檔案可以 import groq。

真的 AI 與假的 AI 都是「給一段 prompt、回一段文字」的函式，可以互換。
"""
import os
import sys

from config import MODEL

FAKE_REPLY = """Q: 什麼是資料庫正規化？
A: 將資料表拆分成結構清晰且減少重複的欄位，降低更新異常。
Q: 主鍵與外鍵的主要差異是什麼？
A: 主鍵用來唯一識別每筆資料，外鍵用來建立資料表之間的關聯。
Q: 什麼情況適合建立索引？
A: 經常出現在查詢條件或關聯欄位的資料，能加快讀取速度。"""


def groq_ask(prompt):
    """真的 AI：從 .env 或環境變數讀 GROQ_API_KEY。失敗時丟出例外，由應用邏輯處理。"""
    from dotenv import load_dotenv
    from groq import Groq

    load_dotenv()
    key = os.environ.get("GROQ_API_KEY")
    if not key:
        # 只提示開發者；使用者看到的訊息由應用邏輯決定
        print("找不到 GROQ_API_KEY，請依 README 建立 .env", file=sys.stderr)
        raise RuntimeError("missing GROQ_API_KEY")

    client = Groq(api_key=key, timeout=30)
    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
    )
    return response.choices[0].message.content or ""


def make_fake_ask(reply=FAKE_REPLY):
    """假的 AI：不論問什麼都回傳 reply，不連網、不需要 key。"""
    def ask(prompt):
        return reply
    return ask
