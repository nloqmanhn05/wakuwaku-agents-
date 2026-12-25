<div align="center">

# 🐱✨ WakuWaku AI Companion & ADK Agents

**A playful, lightly-roasting cat companion built with Google ADK, FastAPI, and a lip-syncing web UI.**

![Python](https://img.shields.io/badge/Python-3.14-blue?logo=python&logoColor=white)
![Google ADK](https://img.shields.io/badge/Google-ADK-4285F4?logo=google&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)

</div>

---
---
## Reference: https://codelabs.developers.google.com/companion-adk-beginner/instructions#0
---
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

### 1. Run the WakuWaku Companion Web App

From `c:\Users\nloqm\agents`:

```powershell
py -3.14 -m uvicorn main:app --reload
```

Open **http://127.0.0.1:8000** in your browser and start chatting with Waku!

### 2. Run the ADK CLI / Dev Web UI (`multi_tool_agent`)

From `c:\Users\nloqm\agents`:

```powershell
# CLI chat
adk run multi_tool_agent

# ADK built-in dev UI
adk web
```

---

<div align="center">
<sub>Built with 🐾 and Google ADK</sub>
</div>
