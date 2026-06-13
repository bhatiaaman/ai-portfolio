"""PRD Generator — turns a one-line feature idea into a structured PRD.

Setup:
    pip install -r requirements.txt
    cp .env.example .env   # then paste your ANTHROPIC_API_KEY
Run:
    python prd.py
"""
import os
from pathlib import Path

from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()
client = Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])

# Versioned prompt — bump to prd_v2.txt when you improve it, keep both.
SYSTEM = Path("prompts/prd_v1.txt").read_text()


def generate_prd(idea: str) -> str:
    """Return a structured PRD for a one-line feature idea."""
    msg = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1500,
        system=SYSTEM,
        messages=[{"role": "user", "content": idea}],
    )
    return msg.content[0].text


if __name__ == "__main__":
    # TODO: replace with 3 real backlog items, log results in FINDINGS.md
    sample_idea = "A dashboard so PMs can see which epics are at risk this sprint"
    print(generate_prd(sample_idea))
