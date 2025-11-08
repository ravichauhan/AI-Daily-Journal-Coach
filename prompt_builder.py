from textwrap import dedent
from typing import Optional

PROMPT = """You are a thoughtful journaling coach helping someone grow daily."""


def build_prompt(entry_text: str, mood: Optional[str]) -> str:
    mood_line = f"Reported mood: {mood}." if mood else ""
    template = f"""\
    {PROMPT}

    Instructions:
    - Write a compassionate reflection synthesizing the key themes.
    - Suggest one concrete next-day focus in 1-2 sentences starting with "Next:".
    - Provide a short affirmation in quotes.
    - Keep the tone supportive but realistic.
    {mood_line}

    Journal entry:
    {entry_text}
    """
    return dedent(template)
