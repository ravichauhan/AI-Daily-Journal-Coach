from typing import Optional

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from openai import OpenAI
import os

from models import JournalEntry, CoachResponse
from prompt_builder import build_prompt

app = FastAPI(title="AI Daily Journal Coach", version="1.0.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

client: Optional[OpenAI] = None


def get_client() -> OpenAI:
    global client
    if client is None:
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise HTTPException(status_code=500, detail="OPENAI_API_KEY is not set")
        client = OpenAI(api_key=api_key)
    return client


@app.post("/coach", response_model=CoachResponse)
async def coach(entry: JournalEntry) -> CoachResponse:
    entry_text = entry.entry_text.strip()
    if len(entry_text) < 20:
        raise HTTPException(status_code=400, detail="Entry is too short for coaching feedback")

    prompt = build_prompt(entry_text=entry_text, mood=entry.mood.strip() if entry.mood else None)

    try:
        completion = get_client().responses.create(
            model="gpt-4.1-mini",
            input=prompt,
            temperature=0.4,
        )
    except Exception as exc:  # pragma: no cover
        raise HTTPException(status_code=502, detail=str(exc)) from exc

    text = completion.output[0].content[0].text.strip()
    reflection, next_step, affirmation = _split_sections(text)
    return CoachResponse(reflection=reflection, next_step=next_step, affirmation=affirmation)


def _split_sections(output: str) -> tuple[str, str, str]:
    lines = [line.strip() for line in output.splitlines() if line.strip()]
    reflection = lines[0] if lines else "Here's a gentle reflection on your day."
    next_line = next(
        (line for line in lines[1:] if line.lower().startswith("next")),
        "Next: schedule five quiet minutes to plan the morning.",
    )
    affirmation = next(
        (
            line
            for line in lines
            if line.startswith("\"") and line.endswith("\"") and len(line) > 2
        ),
        '"You are making consistent progress."',
    )
    return reflection, next_line, affirmation


@app.get("/")
async def root():
    return {
        "message": "POST /coach with {entry_text, mood?} to receive reflection, next step, and affirmation",
        "prompt": "You are a thoughtful journaling coach helping someone grow daily.",
    }
