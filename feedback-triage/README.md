# Feedback-Triage Agent

**Skill:** AI agents & automation · **Module 4**

Ingests a batch of raw feature requests, categorises each, clusters by theme, and drafts a prioritisation view — with a **guardrail** that escalates low-confidence items to a human instead of force-tagging them.

## Why this matters
Agents that handle recurring PM work (triaging feedback, clustering requests, prepping release notes) are exactly what AI PMs are expected to deploy. This shows I can build one *and* exercise the senior judgment of knowing when an agent is overkill.

## Run it
```bash
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python triage.py
```

## How it works
- `triage.py` — tools (`categorize`, `score_priority`) as plain functions, plus a loop that processes each item and applies the confidence guardrail.
- `sample_feedback.txt` — ~12 example items to test with.
- `WHEN_NOT_TO_USE_AN_AGENT.md` — a short note on a case where a single prompt beats an agent (common interview question; senior signal).

## Tradeoffs / decisions
- **Single-agent first.** A multi-agent setup (e.g. crewAI) is only justified if tasks genuinely need separate specialised roles — added orchestration cost otherwise.
- **Confidence guardrail.** Below a threshold, items go to a human queue. Better to escalate than to mislabel.

## Definition of done
A batch comes out clustered, tagged and prioritised into a clean table; low-confidence items are escalated; the repo explains one case where an agent was the wrong tool.
