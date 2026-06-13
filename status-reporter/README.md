# Status Reporter

**Skill:** AI-in-the-loop workflow · **Module 2**

Ingests raw standup notes plus a Jira CSV export and drafts an executive status summary with a "Risks & blockers" section — then **pauses for human review** before you copy it out. The human-in-the-loop step is the point: AI drafts, the PM approves.

## Why this matters
Status reporting is recurring PM toil. This redesigns the workflow so AI does the first draft and the human reviews/edits, rather than starting from a blank page. It also shows I think about *where* a human checkpoint belongs.

## Run it
```bash
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env        # paste your key
streamlit run app.py        # opens a local web UI
```
Or run headless: `python report.py`

## How it works
- `report.py` — `jira_to_text()` compacts the CSV to only the columns that matter (token-budget aware), `draft_status()` calls the model.
- `app.py` — Streamlit UI: paste notes, upload CSV, generate, then **edit the draft** before approving.
- `sample_jira.csv` — fake board to test with; swap in a real export.

## Tradeoffs / decisions
- Only essential columns are sent to the model → lower token cost, less context-window pressure.
- Draft is always shown for edit; nothing is auto-sent. The edit-count is logged as an early quality signal.

## Definition of done
Drop in notes + CSV, get a usable draft you lightly edit; the review step is enforced; time saved logged on ≥2 real reports.
