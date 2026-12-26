# QA Setup & Verification Guide — WakuWaku AI Companion

A step-by-step guide for event attendees and testers to set up, run, and verify the **WakuWaku AI Companion** (`main.py` + `character.py`) and **`multi_tool_agent`** on a fresh laptop.

---

## 1. Check Laptop Prerequisites

Run the following checks in your terminal (**PowerShell** on Windows, **Terminal** on macOS/Linux) before cloning.

| Requirement | Minimum / Recommended | Verification Command | Expected Result |
| --- | --- | --- | --- |
| **Python** | Python 3.10+ (tested on 3.14) | `python --version` (or `py --version`) | `Python 3.1x.x` |
| **pip** | Bundled with Python | `python -m pip --version` | `pip 2x.x ...` |
| **Git** | Any recent version | `git --version` | `git version 2.x.x` |
| **Browser** | Chrome or Microsoft Edge | — | Needed for Web Speech API (TTS) |
| **Gemini API Key** | Free/paid key from Google AI Studio | — | Required for `gemini` model calls |

> **QA Check:** If `python` opens the Microsoft Store on Windows, use `py -3` instead of `python`, or install Python from [python.org](https://www.python.org/downloads/) with **"Add Python to PATH"** checked.

---

## 2. Clone the Repository

```bash
git clone <YOUR_REPO_URL>
cd agents
```

Verify the core files are present:

```powershell
# Windows PowerShell
Get-ChildItem
```

```bash
# macOS / Linux
ls -la
```

You should see `main.py`, `character.py`, `index.html`, `static/`, and `multi_tool_agent/`.

---

## 3. Create and Activate a Virtual Environment

Keeping dependencies inside `.venv` avoids conflicts with system Python packages.

### Windows (PowerShell)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

> **If PowerShell blocks script execution** (`running scripts is disabled on this system`), run:
> ```powershell
> Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
> .\.venv\Scripts\Activate.ps1
> ```

### macOS / Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Verify:** Your terminal prompt should now show `(.venv)` at the beginning.

---

## 4. Install Python Dependencies

With `(.venv)` active, install the required packages:

```bash
pip install --upgrade pip
pip install google-adk fastapi uvicorn python-dotenv
```

**QA Verification:** Confirm all imports succeed with zero errors:

```bash
python -c "import google.adk, fastapi, uvicorn, dotenv; print('Dependencies OK')"
```

Confirm the `adk` CLI is available inside `.venv`:

```bash
adk --version
```

---

## 5. Configure Environment Variables (`.env`)

Create a `.env` file inside `multi_tool_agent/` (or at the project root) with your Gemini API key:

```env
GOOGLE_GENAI_USE_VERTEXAI=FALSE
GOOGLE_API_KEY=your_actual_gemini_api_key_here
```

> [!CAUTION]
> **Windows PowerShell Encoding Warning:** Do **NOT** create `.env` using `echo "..." > .env` in Windows PowerShell 5.1—that writes **UTF-16 LE**, which causes `UnicodeDecodeError: 'utf-8' codec can't decode byte 0xff` when `adk` or `python-dotenv` reads it.
>
> Create `.env` using VS Code / Notepad (saved as **UTF-8**), or run:
> ```powershell
> [System.IO.File]::WriteAllText("$PWD\multi_tool_agent\.env", "GOOGLE_GENAI_USE_VERTEXAI=FALSE`nGOOGLE_API_KEY=your_actual_gemini_api_key_here`n", (New-Object System.Text.UTF8Encoding($false)))
> ```

---

## 6. Pre-Flight Asset & Agent Checks

Before starting the server, verify the agent module and lip-sync images load properly:

```bash
python -c "import character; print(character.root_agent.name, [t.__name__ for t in character.root_agent.tools])"
```

Expected output:
```text
companion_agent ['get_weather', 'get_current_time']
```

Verify both portrait images exist:
- `static/images/mouth_closed.jpg`
- `static/images/mouth_open.jpg`

---

## 7. Run the Application

### Option A: WakuWaku Companion Web App (Recommended for Demo)

From the project root (`agents/`):

```bash
uvicorn main:app --reload
```

Open **http://127.0.0.1:8000** in Chrome or Microsoft Edge.

### Option B: ADK CLI / Built-in Dev UI (`multi_tool_agent`)

From the project root (`agents/`):

```bash
# Terminal chat
adk run multi_tool_agent

# ADK built-in dev web UI
adk web
```

> **Note:** Always run `adk run multi_tool_agent` and `adk web` from the **parent folder** (`agents/`), not from inside `multi_tool_agent/`.

---

## 8. QA Acceptance Checklist

Test each item below in the browser at **http://127.0.0.1:8000**:

| # | Test Case | Action | Expected Result |
| --- | --- | --- | --- |
| 1 | **Initial Load** | Open `http://127.0.0.1:8000` | Dark UI loads, Waku portrait is centered (`mouth_closed.jpg`), status says `"Ask me something!"`. |
| 2 | **Basic Chat & Persona** | Send `"Hi Waku, who are you?"` | Status shows `"Thinking..."`, then types out a playful, lighthearted roast reply (≤ 3 sentences, no emojis). |
| 3 | **Lip-Sync Animation** | Observe portrait during reply | Mouth alternates between `mouth_open.jpg` and `mouth_closed.jpg` while speaking, then returns to `mouth_closed.jpg` when finished. |
| 4 | **Voice Playback (TTS)** | Listen to device audio | Browser speaks the reply aloud using `Microsoft David - English (United States)` (or local `en-US` fallback) without noticeable delay. |
| 5 | **Tool Calling (`get_weather`)** | Send `"What is the weather in New York?"` | Agent calls `get_weather("New York")` and replies with sunny / 25°C (77°F) in Waku's persona. |
| 6 | **Tool Calling (`get_current_time`)** | Send `"What time is it in New York?"` | Agent calls `get_current_time("New York")` and replies with the current `America/New_York` time. |
| 7 | **Responsive Layout** | Resize window to mobile width (`<= 600px`) | Portrait scales smoothly, status text remains readable, and the input bar stays visible at the bottom. |

---

## 9. Troubleshooting Common Issues

- **`UnicodeDecodeError` or `SyntaxError: source code string cannot contain null bytes`**:
  Re-save `.env` and `__init__.py` as **UTF-8 (without BOM)**.
- **`adk` command not found**:
  Ensure `.venv` is activated (`(.venv)` in prompt) and `pip install google-adk` completed inside `.venv`.
- **No sound or mouth doesn't move**:
  - Make sure the browser tab and system volume are unmuted.
  - Use **Microsoft Edge** or **Google Chrome** on Windows (local `Microsoft David` voice).
  - Hard-refresh the page (`Ctrl + Shift + R`) after any JS/CSS changes.
- **Model error on `/chat`**:
  Check that `GOOGLE_API_KEY` in `.env` is valid and has quota. If `'gemini-3.5-flash'` is unavailable for your key, update `model=` in `character.py` to `'gemini-2.5-flash'` or `'gemini-flash-latest'`.
