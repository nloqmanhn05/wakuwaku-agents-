<div align="center">

# 🐱✨ WakuWaku AI Companion & ADK Agents

**A playful, lightly-roasting cat companion built with Google ADK, FastAPI, and a lip-syncing web UI.**

![Python](https://img.shields.io/badge/Python-3.14-blue?logo=python&logoColor=white)
![Google ADK](https://img.shields.io/badge/Google-ADK-4285F4?logo=google&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)

</div>

---
## Reference: https://codelabs.developers.google.com/companion-adk-beginner/instructions#0

## 🌟 What's Inside

This workspace contains two Google ADK agent setups:


1. **🎭 WakuWaku Companion Web App (`character.py` + `main.py`)**
   - **Persona:** **Waku** (`companion_agent`) a witty, sarcastic, super intelligent cat who playfully roasts you *just for fun* while still helping out.
   - **Built-in Tools:** `get_weather` and `get_current_time` (currently configured for New York).
   - **Interactive UI:** Dark-themed, responsive web interface (`index.html`, `static/style.css`, `static/app.js`) featuring:
     - 💬 Typewriter reply animation
     - 🔊 Browser Text-to-Speech (`Microsoft David - English (United States)`)
     - 👄 Real-time mouth-open / mouth-closed lip-sync animation

2. **🛠️ Multi-Tool ADK Agent (`multi_tool_agent/`)**
   - Standalone ADK package (`weather_time_agent`) ready for `adk run` and `adk web`.

---

## 📁 Project Structure

```text
agents/
├── main.py                  # FastAPI + Google ADK Runner server
├── character.py             # Waku companion agent (LlmAgent + tools)
├── index.html               # Companion web UI
├── requirements.txt         # Pinned Python dependencies
├── setup.md                 # Full QA setup & troubleshooting guide
├── .gitignore               # Ignores .venv, .env, __pycache__, .adk
├── static/
│   ├── style.css            # Responsive dark-mode styling
│   ├── app.js               # Chat fetch, typewriter, TTS & lip-sync
│   └── images/
│       ├── mouth_closed.jpg
│       └── mouth_open.jpg
└── multi_tool_agent/
    ├── __init__.py
    ├── agent.py             # weather_time_agent
    └── .env                 # Local API key (git-ignored)
```

---

## 🚀 Quick Start

> For a fresh laptop setup, prerequisites, `.env` encoding tips, and troubleshooting, see [`setup.md`](setup.md).

### 1. Install Dependencies

```powershell
python -m venv .venv
.\.venv\Scripts\pip.exe install -r requirements.txt
```

### 2. Run WakuWaku Companion Web App

```powershell
.\.venv\Scripts\uvicorn.exe main:app --reload --port 8001
```

Open **http://127.0.0.1:8001** in your browser and start chatting with Waku!

### 3. Run the ADK CLI / Dev Web UI (`multi_tool_agent`)

```powershell
# CLI chat
.\.venv\Scripts\adk.exe run multi_tool_agent

# ADK built-in dev UI
.\.venv\Scripts\adk.exe web --port 8000
```

Open **http://127.0.0.1:8000** and select **`multi_tool_agent`** (you can run this alongside WakuWaku on port `8001`).

---

<div align="center">
<sub>Built with 🐾 and Google ADK</sub>
</div>
