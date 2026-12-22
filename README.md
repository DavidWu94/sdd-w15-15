# AI 讀書卡片產生器

貼上一段課堂筆記、選擇難度，系統請 AI 產生 3 張「問題／答案」複習卡片。

## 執行步驟

1. `pip install -r requirements.txt`
2. 複製 `.env.example` 成 `.env`，填入自己的 Groq key（`.env` 不可以 commit）
3. `python app.py`，再用瀏覽器打開畫面上的網址

沒有 key 時可以用假的 AI：`python app.py --fake`

## 測試

`python -m pytest`（使用假的 AI，不需要 key）

## 分層

| 檔案 | 職責 |
|---|---|
| `app.py` | 介面 |
| `service.py` | 應用邏輯 |
| `ai_client.py` | AI 呼叫（Groq 與假的 AI） |
| `config.py` | 設定 |

依賴方向：`app.py` → `service.py` → `config.py`。AI 函式由 `app.py` 傳給 `service.py`。

## 分工表

| 成員編號 | 姓名 | 學號 | GitHub 帳號 | 負責 |
|---|---|---|---|---|
| 1 | （待填） | （待填） | DavidWu94 | 組長 |
| 2 | （待填） | （待填） | （待填） | 組員 |
| 3 | （待填） | （待填） | （待填） | 組員 |
| 4 | （待填） | （待填） | （待填） | 組員 |
