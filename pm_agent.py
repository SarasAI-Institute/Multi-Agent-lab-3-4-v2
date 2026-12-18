"""
Lab 3.4 -- pm_agent.py
======================
Implement a lightweight PM agent that analyses a user requirement and
produces a structured Spec for the Coder agent.

Spec schema
-----------
    goal:        str        -- one-sentence restatement of the task
    constraints: list[str]  -- specific requirements the code must satisfy
    filename:    str        -- always "word_counter.py" here

Do NOT change _get_client(), MODEL, or TARGET_FILE.
"""

import os
from dotenv import load_dotenv
load_dotenv()

from openai import AsyncOpenAI
from pydantic import BaseModel

TARGET_FILE = "word_counter.py"
_client: AsyncOpenAI | None = None
MODEL = "openai/gpt-6-luna"


def _get_client() -> AsyncOpenAI:
    global _client
    if _client is None:
        _client = AsyncOpenAI(
            api_key=os.environ.get("OPENROUTER_API_KEY", "test-key"),
            base_url=os.environ.get("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1"),
        )
    return _client


# TODO 1 -- Define the Spec Pydantic model
# class Spec(BaseModel):
#     goal:        str
#     constraints: list[str]
#     filename:    str
raise NotImplementedError("TODO 1: Define the Spec model.")


# TODO 2 -- Implement run_pm_agent
async def run_pm_agent(requirement: str) -> "Spec":
    """Analyse requirement, return Spec via structured LLM output.
    Use _get_client().chat.completions.parse with response_format=Spec.
    Prompt must extract goal, constraints, and set filename=TARGET_FILE.
    """
    raise NotImplementedError("TODO 2: Implement run_pm_agent.")
