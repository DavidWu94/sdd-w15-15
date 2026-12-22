"""介面：Gradio 畫面，把輸入交給應用邏輯，再把結果顯示出來。

執行：python app.py；沒有 key 時用假的 AI：python app.py --fake
"""
import sys

import gradio as gr

import service
from ai_client import groq_ask, make_fake_ask
from config import APP_TITLE, LEVELS


def render(result):
    """把結果排成 Markdown。"""
    parts = [result["message"]]
    for i, card in enumerate(result["cards"], start=1):
        parts.append(f"**Q{i}. {card['q']}**\n\nA：{card['a']}")
    return "\n\n".join(parts)


def build_demo(ask):
    def on_click(notes, level):
        return render(service.make_cards(notes, level, ask))

    with gr.Blocks(title=APP_TITLE) as demo:
        gr.Markdown(f"# {APP_TITLE}")
        notes = gr.Textbox(label="課堂筆記", lines=8, placeholder="請貼上課堂筆記，最多 1000 字")
        level = gr.Dropdown(choices=LEVELS, value=LEVELS[0], label="難度")
        button = gr.Button("產生卡片", variant="primary")
        output = gr.Markdown()
        button.click(on_click, inputs=[notes, level], outputs=output)
    return demo


if __name__ == "__main__":
    build_demo(make_fake_ask() if "--fake" in sys.argv else groq_ask).launch()
