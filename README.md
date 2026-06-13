# AI Program Manager — Portfolio

Four working AI projects built during a 14-week transition from senior Agile / program management into an AI product/program management role. Each project targets a skill recruiters prioritise in 2026 — prompt engineering, AI-in-the-loop workflows, RAG, agents — with a fifth cross-cutting piece on evaluation.

The emphasis throughout is **applied judgment**: not just "I used an LLM," but where AI adds value, what tradeoffs were made (RAG vs fine-tuning, agent vs single prompt, cost vs latency), and how output quality was measured before being trusted.

## Projects

| # | Project | Skill | What it does |
|---|---------|-------|--------------|
| 1 | [prd-generator](./prd-generator) | Prompt engineering | Turns a one-line feature idea into a structured PRD with a versioned prompt template |
| 2 | [status-reporter](./status-reporter) | AI-in-the-loop workflow | Drafts an exec status report from standup notes + a Jira export, with an enforced human-review step |
| 3 | [knowledge-assistant](./knowledge-assistant) | RAG | Answers questions over my own project docs with citations, and refuses out-of-scope questions |
| 4 | [feedback-triage](./feedback-triage) | Agents | Clusters and prioritises feature requests, escalating low-confidence items to a human |
| — | [evals](./evals) | Evaluation | A pytest suite that scores projects 1 and 3 against a rubric and gates on a quality threshold |

## How to run any project

Each folder is self-contained:

```bash
cd <project-folder>
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env            # then paste your API key into .env
python <main-script>.py
```

## Notes

- API keys live in `.env` (git-ignored) — never committed.
- Built and tested with Python 3.10+.
- Model strings in the code (e.g. `claude-sonnet-4-6`) can be swapped for any provider/model you prefer.
