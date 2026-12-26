from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types
from pydantic import BaseModel

from character import HIGH_TRAFFIC_RESPONSE, root_agent

BASE_DIR = Path(__file__).resolve().parent

# Load .env from root or multi_tool_agent/
for env_candidate in (BASE_DIR / ".env", BASE_DIR / "multi_tool_agent" / ".env"):
    if env_candidate.exists():
        load_dotenv(env_candidate, override=False)
        break

APP_NAME = "waku_companion"
USER_ID = "local_user"

app = FastAPI(title="WakuWaku Companion")
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")

session_service = InMemorySessionService()
runner = Runner(
    agent=root_agent,
    app_name=APP_NAME,
    session_service=session_service,
)


class ChatRequest(BaseModel):
    message: str
    session_id: str = "default"


class ChatResponse(BaseModel):
    response: str


@app.get("/")
async def index() -> FileResponse:
    return FileResponse(BASE_DIR / "index.html")


@app.post("/chat", response_model=ChatResponse)
async def chat(payload: ChatRequest) -> ChatResponse:
    message = payload.message.strip()
    if not message:
        raise HTTPException(status_code=400, detail="Message cannot be empty.")

    session = await session_service.get_session(
        app_name=APP_NAME,
        user_id=USER_ID,
        session_id=payload.session_id,
    )
    if session is None:
        await session_service.create_session(
            app_name=APP_NAME,
            user_id=USER_ID,
            session_id=payload.session_id,
        )

    user_content = types.Content(
        role="user",
        parts=[types.Part(text=message)],
    )

    final_text = ""
    try:
        async for event in runner.run_async(
            user_id=USER_ID,
            session_id=payload.session_id,
            new_message=user_content,
        ):
            if event.is_final_response() and event.content and event.content.parts:
                parts = [p.text for p in event.content.parts if p.text]
                if parts:
                    final_text = "".join(parts)
    except Exception as exc:
        err_text = str(exc).lower()
        if getattr(exc, "code", None) == 503 or "503" in err_text or "unavailable" in err_text or "high demand" in err_text:
            return ChatResponse(response=HIGH_TRAFFIC_RESPONSE)
        raise

    if not final_text:
        final_text = "Meow... I didn't catch that! Try asking me again."

    return ChatResponse(response=final_text)
