from pydantic import BaseModel, Field


class JournalEntry(BaseModel):
    entry_text: str = Field(..., min_length=20, description="Daily journal reflection")
    mood: str | None = Field(None, description="Optional mood descriptor like 'energized'")


class CoachResponse(BaseModel):
    reflection: str
    next_step: str
    affirmation: str
