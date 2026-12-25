import os
import threading
import time

import openai
import requests
from flask import Flask, abort, request
from linebot import LineBotApi, WebhookHandler
from linebot.exceptions import InvalidSignatureError
from linebot.models import MessageEvent, TextMessage, TextSendMessage

from replies import REPLIES

app = Flask(__name__)
line_bot_api = LineBotApi(os.environ["LINE_CHANNEL_ACCESS_TOKEN"])
handler = WebhookHandler(os.environ["LINE_CHANNEL_SECRET"])

WAKE_UP_URL = "https://usrlinebot2.onrender.com/render_wake_up"
WAKE_UP_INTERVAL_SECONDS = 14.98 * 60  # Render 閒置 15 分鐘會休眠
GPT_PREFIX = "gpt:"


@app.route("/render_wake_up")
def render_wake_up():
    return "Hey!Wake Up!!"


def wake_up_render():
    while True:
        try:
            res = requests.get(WAKE_UP_URL, timeout=60)
            print(f"喚醒 render：HTTP {res.status_code}")
        except requests.RequestException as err:
            # 單次連線失敗不能結束這個執行緒，否則服務之後會一直休眠
            print(f"喚醒 render 失敗：{err}")
        time.sleep(WAKE_UP_INTERVAL_SECONDS)


threading.Thread(target=wake_up_render).start()


@app.route("/callback", methods=["POST"])
def callback():
    signature = request.headers.get("X-Line-Signature", "")
    body = request.get_data(as_text=True)
    try:
        handler.handle(body, signature)
    except InvalidSignatureError:
        abort(400)
    return "OK"


def ask_gpt(prompt):
    openai.api_key = os.environ["OPENAI_API_KEY"]
    response = openai.Completion.create(
        model="text-davinci-003",
        prompt=prompt,
        max_tokens=256,
        temperature=0.5,
    )
    return response["choices"][0]["text"].replace("\n", "")


@handler.add(MessageEvent, message=TextMessage)
def handle_message(event):
    text = event.message.text
    if not text.startswith(GPT_PREFIX) and text not in REPLIES:
        return
    try:
        if text.startswith(GPT_PREFIX):
            messages = TextSendMessage(text=ask_gpt(text[len(GPT_PREFIX) :]))
        else:
            messages = REPLIES[text]
        line_bot_api.reply_message(event.reply_token, messages)
    except Exception:
        app.logger.exception("回覆 %r 失敗", text)
        line_bot_api.reply_message(
            event.reply_token, TextSendMessage(text="發生錯誤！")
        )


if __name__ == "__main__":
    app.run(debug=True, port=8000)
