from flask import Flask, request
import requests, json, difflib, os
from openai import OpenAI
import gspread
from google.oauth2.service_account import Credentials
from datetime import datetime

app = Flask(__name__)

# Telegram config
TOKEN = "8396884697:AAEMxg5XB4okOh4KdCIBT63EnRRJuj_xg-s"
TELEGRAM_URL = f"https://api.telegram.org/bot{TOKEN}/"

# Load Netflix FAQ
with open("faq.json", "r", encoding="utf-8") as f:
    FAQS = json.load(f)

# OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Google Sheets setup
SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]
creds = Credentials.from_service_account_file("credentials.json", scopes=SCOPES)
gc = gspread.authorize(creds)
SHEET_URL = "https://docs.google.com/spreadsheets/d/1icz-ciLoGyLb9nGieWkq0hbO8Muc3XRrsxAUwxrBvBo/edit?usp=sharing"
sheet = gc.open_by_url(SHEET_URL).worksheet("Logs")

def log_to_sheet(user_msg, bot_reply):
    """Append log entry to Google Sheet"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    sheet.append_row([timestamp, user_msg, bot_reply])

def find_faq_answer(user_message):
    questions = [q["question"] for q in FAQS]
    match = difflib.get_close_matches(user_message.lower(), [q.lower() for q in questions], n=1, cutoff=0.6)
    if match:
        for q in FAQS:
            if q["question"].lower() == match[0]:
                return q["answer"]
    return None

def ask_openai(msg):
    resp = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "You are a customer support assistant for Netflix."},
            {"role": "user", "content": msg}
        ]
    )
    return resp.choices[0].message.content.strip()

def send_message(chat_id, text):
    requests.post(TELEGRAM_URL + "sendMessage", json={"chat_id": chat_id, "text": text})

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.get_json()
    if "message" in data:
        chat_id = data["message"]["chat"]["id"]
        text = data["message"].get("text", "")

        faq_answer = find_faq_answer(text)
        if faq_answer:
            reply = f"[FAQ] {faq_answer}"
        else:
            reply = ask_openai(text)

        send_message(chat_id, reply)
        log_to_sheet(text, reply)  # Log message and reply to Google Sheets

    return {"ok": True}

@app.route('/')
def home():
    return "Netflix Customer Support Bot is running", 200

if __name__ == '__main__':
    app.run(port=5000)

