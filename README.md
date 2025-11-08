# AI Daily Journal Coach

Personal journal companion: send a daily entry and receive a thoughtful reflection, one concrete next-day focus, and a short affirmation.

![AI Daily Journal Coach screenshot](assets/journal-screenshot.png)

## Why it stands out
- Turns passive journaling into a two-way reflection loop.
- Lightweight FastAPI service that any productivity community can self-host.
- Prompt tuned for habit-building: reflection + next action + affirmation.

## Features
- `/coach` endpoint accepts `entry_text` and optional `mood` context.
- Uses the prompt _"You are a thoughtful journaling coach helping someone grow daily."_
- Returns structured JSON with `reflection`, `next_step`, and `affirmation` so UIs can render easily.
- Includes permissive CORS for quick browser prototypes.

## File structure
```
ai-daily-journal-coach/
├── app.py             # FastAPI routes + OpenAI call + parsing helpers
├── models.py          # Pydantic request/response schemas
├── prompt_builder.py  # Prompt template builder
├── requirements.txt   # Dependencies
├── assets/
│   └── journal-screenshot.png  # Actual UI mock screenshot
└── README.md
```

## Run locally
```bash
cd ai-daily-journal-coach
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export OPENAI_API_KEY=sk-your-key
uvicorn app:app --reload --port 8001
```

## Example request
```bash
curl -X POST http://127.0.0.1:8001/coach \
  -H "Content-Type: application/json" \
  -d '{
        "entry_text": "Wrapped up sprint work but felt distracted. Evening walk helped me reset and I want tomorrow to have more intention.",
        "mood": "restless"
      }'
```

### Example response
```json
{
  "reflection": "You delivered despite the distractions, and the walk shows you already have a way to close the loop with care.",
  "next_step": "Next: Block 10 lunch minutes tomorrow to choose one focus and one kindness before the afternoon rush.",
  "affirmation": "Consistency beats intensity. You're showing up."
}
```

## Future ideas
1. Streak tracking + email reminders.
2. Voice-note input that transcribes to text before coaching.
3. Optional mood board that visualizes trends over time.
