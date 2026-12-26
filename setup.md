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
git clone https://github.com/nloqmanhn05/wakuwaku-agents-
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
pip install -r requirements.txt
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
> "GOOGLE_GENAI_USE_VERTEXAI=FALSE", "GOOGLE_API_KEY=your_actual_gemini_api_key_here" | Set-Content multi_tool_agent\.env -Encoding UTF8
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

```powershell
# Windows (works even without activating .venv)
.\.venv\Scripts\uvicorn.exe main:app --reload --port 8001
```

```bash
# macOS / Linux (with .venv activated)
uvicorn main:app --reload --port 8001
```

Open **http://127.0.0.1:8001** in Chrome or Microsoft Edge.

### Option B: ADK CLI / Built-in Dev UI (`multi_tool_agent`)

From the project root (`agents/`):

```powershell
# Terminal chat
.\.venv\Scripts\adk.exe run multi_tool_agent

# ADK built-in dev web UI
.\.venv\Scripts\adk.exe web --port 8000
```

Open **http://127.0.0.1:8000** and select **`multi_tool_agent`**.

### Option C: Run Both at the Same Time

Open two terminals in `agents/`:

- **Terminal 1 — ADK Web (`http://127.0.0.1:8000`):**
  ```powershell
  .\.venv\Scripts\adk.exe web --port 8000
  ```
- **Terminal 2 — WakuWaku Companion (`http://127.0.0.1:8001`):**
  ```powershell
  .\.venv\Scripts\uvicorn.exe main:app --reload --port 8001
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

### 9.1 `UnicodeDecodeError` or `SyntaxError: source code string cannot contain null bytes`
**Cause:** `.env` or `__init__.py` was saved as UTF-16 LE (common when using `>` or `Out-File` in Windows PowerShell).

**How to fix (pick one):**

- **VS Code (easiest):** Open the file, click the encoding label in the bottom-right status bar (shows `UTF-16 LE`), choose **Save with Encoding**, then **UTF-8**.
- **PowerShell (one line per file):**
  ```powershell
  (Get-Content multi_tool_agent\.env) | Set-Content multi_tool_agent\.env -Encoding UTF8
  (Get-Content multi_tool_agent\__init__.py) | Set-Content multi_tool_agent\__init__.py -Encoding UTF8
  ```

Then re-run `.\.venv\Scripts\adk.exe run multi_tool_agent` or `.\.venv\Scripts\uvicorn.exe main:app --reload --port 8001`.

---

### 9.2 `adk` or `uvicorn` is not recognized
**Cause:** Your virtual environment is not activated, or the packages were installed globally in a different Python version.

**How to fix:**
1. Activate `.venv`:
   ```powershell
   # Windows PowerShell
   .\.venv\Scripts\Activate.ps1
   ```
   ```bash
   # macOS / Linux
   source .venv/bin/activate
   ```
2. Verify `adk.exe` / `uvicorn` lives inside `.venv`:
   ```powershell
   # Windows PowerShell
   Test-Path .\.venv\Scripts\adk.exe
   ```
3. If `False`, install inside the active `.venv`:
   ```bash
   python -m pip install google-adk fastapi uvicorn python-dotenv
   ```
4. If `uvicorn` still isn't on `PATH`, run it as a module:
   ```bash
   python -m uvicorn main:app --reload
   ```

---

### 9.3 `adk run` or `adk web` cannot find the agent
**Cause:** You are running the command from inside `multi_tool_agent/` instead of the parent `agents/` folder.

**How to fix:**
1. Navigate back to the parent folder (`agents/`):
   ```bash
   cd ..
   ```
2. Confirm `multi_tool_agent/` contains `__init__.py`, `agent.py`, and `.env`, and run:
   ```bash
   adk run multi_tool_agent
   ```

---

### 9.4 No voice, delayed voice, or mouth does not open/close
**Cause:** Remote `Google` TTS voices can stall `utterance.onstart` (which drives the lip-sync animation), browser cache may be serving an older `app.js`, or system/tab audio is muted.

**How to fix:**
1. Hard-refresh the page (`Ctrl + Shift + R` on Windows, `Cmd + Shift + R` on macOS) so the latest `static/app.js` and `static/style.css` load.
2. Check that your browser tab and OS audio output are unmuted.
3. Open Browser DevTools (`F12`) → **Console** and run:
   ```javascript
   speechSynthesis.getVoices().map(v => `${v.name} (${v.lang}) local=${v.localService}`)
   ```
   Verify a local `en-US` voice (such as `Microsoft David - English (United States)`) is listed.
4. Confirm both images load with HTTP `200` in DevTools → **Network**:
   - `/static/images/mouth_closed.jpg`
   - `/static/images/mouth_open.jpg`

---

### 9.5 `/chat` returns `500` or `"Sorry, something went wrong"`
**Cause:** Missing/invalid `GOOGLE_API_KEY`, quota limit, or an unavailable model ID.

**How to fix:**
1. Check the terminal running `uvicorn` for the exact Python traceback.
2. Verify `.env` is loaded and contains a valid `GOOGLE_API_KEY`:
   ```bash
   python -c "from dotenv import load_dotenv; import os; load_dotenv('multi_tool_agent/.env'); print('Key set:', bool(os.getenv('GOOGLE_API_KEY')))"
   ```
3. If the error mentions the model name (`gemini-3.5-flash` not found), open `character.py` and change `model='gemini-3.5-flash'` to `model='gemini-2.5-flash'` or `model='gemini-flash-latest'`.

---

### 9.6 Port `8000` is already in use
**Cause:** Another local server is already bound to port `8000`.

**How to fix:** Run Uvicorn on a different port:
```bash
uvicorn main:app --reload --port 8001
```
Then open **http://127.0.0.1:8001**.
