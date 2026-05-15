# 🏏 The Scriptwriter's Revenge: Shadow Director (IPL Edition)

> *“What if the conspiracy theories are real? What if every dropped catch and every last-ball six in the IPL is scripted by an AI in a dark room?”*

**The Scriptwriter’s Revenge** is a rogue "Control Room" dashboard built for Hackathons. It intercepts real-time cricket data, monitors betting anomalies and Twitter sentiment, and uses **Generative AI** to dynamically output a "staged script" for the next 3 overs to maximize broadcaster TRP and syndicate profits.

---

## 🚀 Features
- **Live Cricket Uplink:** Pulls real-time match scores via CricAPI (with an automatic IPL fallback engine).
- **AI-Powered Conspiracies:** Uses **Groq (Llama-3)** to instantly write dramatic, context-aware scripts (e.g., instructing the umpire to call a strategic no-ball if Twitter is trending against the bowler).
- **Millisecond Sync:** A Python backend continuously pushes intercepted payloads to **Firebase Realtime Database**.
- **Hacker UI:** A Next.js (React) frontend that listens to Firebase via WebSockets, flashing updates in a high-contrast, neon-green UI.

## 🛠️ Tech Stack (Google Ecosystem Included)
- **Frontend:** Next.js (App Router), Tailwind CSS, React
- **Backend:** Python
- **Database / Sync:** Google Firebase Realtime Database
- **AI Engine:** Groq API (Llama 3.1 8B)
- **Data Source:** CricAPI
- **Typography:** Google Fonts (Inter)

## ⚙️ How to Run Locally

### 1. The Engine (Python)
Navigate to the `backend` folder and add a `.env` file with your `GROQ_API_KEY` and `CRIC_API_KEY`. Also place your `firebase-admin-key.json` here.
```bash
cd backend
pip install -r requirements.txt
python server.py
```

### 2. The Dashboard (Next.js)
Navigate to the `frontend` folder.
```bash
cd frontend
npm install
npm run dev
```
Open `http://localhost:3000` to access the uplink.

---
*Built with ⚡ during the Hackathon.*
