# 🤖 Telegram FAQ Chatbot + Google Sheets Logger

This project is a **Telegram AI chatbot** that:
1. Answers user questions using OpenAI and a predefined FAQ list.
2. Logs every chat (user messages + AI replies) into **Google Sheets** in real time.

---

## 🧱 System Architecture

**Flow:**

Telegram → Webhook (Render/ngrok) → Python Flask App → OpenAI + FAQ Logic → Reply to User → Log to Google Sheets


**Components:**
- **Telegram Bot** — Handles messages and sends replies.
- **Flask Webhook** — Receives updates from Telegram.
- **OpenAI API** — Generates intelligent responses.
- **FAQ Matching** — Answers common questions instantly.
- **Google Sheets API** — Stores all chat logs (user input, bot reply, timestamps).

---

## 🚀 Features

- 🔹 Smart AI replies using OpenAI
- 🔹 Instant FAQ matching
- 🔹 Chat logging to Google Sheets
- 🔹 Webhook-based Telegram integration
- 🔹 Fully automated and deployable 24/7

---

## ⚙️ Setup Guide

### 1️⃣ Create Google Cloud Credentials
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project.
3. Enable **Google Sheets API**.
4. Create a **Service Account** and download the JSON credentials.

### 2️⃣ Create and Share Google Sheet
1. Create a new Google Sheet.
2. Share it with your service account email (from JSON file) as **Editor**.

### 3️⃣ Set Up Environment Variables
You’ll need to define the following (in `.env` or in Render dashboard):

BOT_TOKEN=your_telegram_bot_token
OPENAI_API_KEY=your_openai_api_key
SHEET_ID=your_google_sheet_id
GOOGLE_APPLICATION_CREDENTIALS=credentials.json


### 4️⃣ Run Locally

python app.py


Expose your local port using ngrok:


Set your Telegram webhook:

curl -F "url=https://<your_ngrok_url>/webhook" https://api.telegram.org/bot
<YOUR_BOT_TOKEN>/setWebhook


### 5️⃣ Deploy to Render (for 24/7 hosting)
- Push your repo to GitHub.
- Create a new **Render Web Service**.
- Connect it to your repo.
- Add environment variables in the Render dashboard.
- Start command:

- Render gives you a live HTTPS URL → set that as your Telegram webhook.

---

## 📊 Google Sheets Log Format

| Timestamp | User | Message | Bot Reply |
|------------|-------|----------|------------|
| 2025-10-07 18:33 | @user123 | What are your hours? | We’re open 9AM–6PM daily. |

---

## 🎥 Loom Demo

🎬 Watch the project demo here:  
👉 [https://www.loom.com/share/3ddceea9a37346729457b9d7d25aa184?sid=e2d62f82-6689-4e40-bdd0-4a2aa161aa91]
---

## 🧩 Tech Stack

- **Python 3.10+**
- **Flask**
- **OpenAI API**
- **Google Sheets API**
- **Telegram Bot API**
- **ngrok / Render Hosting**

---

## 🧠 Lessons Learned

- Using service accounts to log data securely to Google Sheets.
- Integrating OpenAI into real-time chat systems.
- Deploying production bots with webhooks instead of polling.
- Automating business communication workflows.

---

## 📢 Author

**Baker — AI Automation Specialist**  
Helping businesses automate conversations, data entry, and workflows using AI.  
🌍 Jordan | 💼 Freelance Automation Engineer

---

