# Evals

**Skill:** AI evaluation · **Module 5** (cross-cutting)

A pytest suite that scores the PRD generator (Project 1) and knowledge assistant (Project 3) against a rubric on a fixed set of cases, and **fails the build** if quality drops below a threshold — like a CI gate for AI output.

## Why this matters
Knowing whether an AI output is actually good is the skill that separates senior from junior. Eval design maps directly onto a PM's instinct for acceptance criteria and quality gates — this is the strongest signal in the whole portfolio.

## Run it
```bash
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
pytest -v
```

## How it works
- `cases.json` — 20 test cases (feature ideas + what a good PRD must contain).
- `judge.py` — LLM-as-judge: sends model output + rubric to a fresh LLM call, returns pass/fail per criterion as JSON. Mixes in cheap deterministic checks too.
- `test_prd.py` — pytest that runs the suite and asserts pass rate ≥ 80%.

## The senior nuance
LLM-as-judge has a self-grading bias — a model grading model output can be lenient. So the suite **combines** the judge with deterministic checks (does the PRD contain all 5 section headers? any invented dates?) which are cheaper and more reliable for structural criteria. Document which criteria you trust to the judge vs. to code.

## Definition of done
`pytest` runs a 20-case suite for two tools, returns a pass rate, gates on a threshold; you can point to one regression the suite caught after a prompt change.
