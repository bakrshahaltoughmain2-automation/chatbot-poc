import os
from flask import Flask, request, jsonify
from openai import OpenAI

app = Flask(__name__)
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.get_json()
    print("Received data:", data)

    # Extract user message from Telegram payload
    message_text = data.get("message", {}).get("text", "")
    chat_id = data.get("message", {}).get("chat", {}).get("id")

    if not message_text or not chat_id:
        return jsonify({"status": "no message"}), 200

    # 🧠 Send user message to ChatGPT
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful assistant for Baker’s Telegram bot."},
                {"role": "user", "content": message_text}
            ]
        )

        ai_reply = response.choices[0].message.content.strip()
        print("AI Reply:", ai_reply)

        # Send reply back to Telegram
        send_message(chat_id, ai_reply)

    except Exception as e:
        print("Error from OpenAI:", e)
        send_message(chat_id, "Sorry, I had trouble thinking just now 🤖")

    return jsonify({"status": "ok"}), 200


import requests

def send_message(chat_id, text):
    TOKEN = "8396884697:AAEMxg5XB4okOh4KdCIBT63EnRRJuj_xg-s"
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    payload = {"chat_id": chat_id, "text": text}
    requests.post(url, json=payload)

