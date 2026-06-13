"""Judge — score a PRD against a rubric.

Combines a cheap deterministic check with an LLM-as-judge call.
"""
import json
import os
import re

from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()
client = Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])

REQUIRED_SECTIONS = [
    "Problem", "Target users", "Proposed solution",
    "Acceptance criteria", "Risks", "Success metrics",
]

JUDGE_RUBRIC = [
    "Acceptance criteria are specific and measurable",
    "No requirements, numbers, or dates were invented beyond the input",
]


def deterministic_checks(prd: str) -> dict:
    """Cheap structural checks — no API call, fully reliable."""
    has_sections = all(s.lower() in prd.lower() for s in REQUIRED_SECTIONS)
    # crude 'invented date' flag: a specific date the judge should confirm
    has_date = bool(re.search(r"\b20\d{2}-\d{2}-\d{2}\b", prd))
    return {"has_all_sections": has_sections, "contains_specific_date": has_date}


def llm_judge(prd: str) -> dict:
    prompt = (
        "Score this PRD against each criterion as pass/fail. Return JSON only, "
        'shaped like {"criterion": true/false, ...}.\n'
        f"Criteria: {JUDGE_RUBRIC}\n\nPRD:\n{prd}"
    )
    msg = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=300,
        messages=[{"role": "user", "content": prompt}],
    )
    return json.loads(msg.content[0].text)


def score(prd: str) -> dict:
    return {**deterministic_checks(prd), **llm_judge(prd)}


def passed(result: dict) -> bool:
    # All boolean criteria except the date flag must be True.
    checks = {k: v for k, v in result.items() if k != "contains_specific_date"}
    return all(checks.values())
