# PRD Generator

**Skill:** prompt engineering · **Module 1**

Takes a one-line feature idea and returns a structured PRD (problem, target users, acceptance criteria, risks, success metrics). The system prompt lives in a versioned file so improvements are tracked over time.

## Why this matters
A PM's leverage is turning vague ideas into clear, buildable specs. This shows I can engineer a reliable prompt — not just type into a chatbot — and that I treat prompts as versioned artifacts.

## Run it
```bash
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env        # paste your key
python prd.py
```

## How it works
- `prompts/prd_v1.txt` — the versioned system prompt. Improve it → save `prd_v2.txt`, keep both.
- `prd.py` — loads the prompt, calls the model, prints a PRD.
- `FINDINGS.md` — log of where outputs were wrong/vague/invented. This feeds the eval suite in `../evals`.

## Tradeoffs / decisions
- Prompt-only (no fine-tuning): cheapest, fastest to iterate, good enough for structured generation.
- Output kept as plain markdown so it drops straight into any PM tool.

## Definition of done
A one-line idea produces a consistent, well-structured PRD; the prompt is versioned; `FINDINGS.md` lists ≥5 concrete failure cases.
