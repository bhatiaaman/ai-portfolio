"""Status Reporter — drafts an exec status update from notes + a Jira CSV.

Core logic lives here; app.py wraps it in a Streamlit human-review UI.
"""
import os

import pandas as pd
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()
client = Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])

# Only send the columns that matter — keeps token cost + context low.
ESSENTIAL_COLS = ["key", "summary", "status", "assignee", "due_date"]


def jira_to_text(csv_path: str) -> str:
    df = pd.read_csv(csv_path)
    keep = [c for c in ESSENTIAL_COLS if c in df.columns]
    return df[keep].to_string(index=False)


def draft_status(notes: str, csv_path: str) -> str:
    context = jira_to_text(csv_path)
    prompt = (
        f"Standup notes:\n{notes}\n\n"
        f"Jira board:\n{context}\n\n"
        "Write a concise executive status update with: a 3-sentence summary, "
        "a bulleted progress list, and a 'Risks & blockers' section. "
        "Do not invent status not supported by the data."
    )
    msg = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1200,
        messages=[{"role": "user", "content": prompt}],
    )
    return msg.content[0].text


if __name__ == "__main__":
    print(draft_status("Team shipped login; payments slipped a day.", "sample_jira.csv"))
