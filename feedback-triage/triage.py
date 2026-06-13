"""Feedback-Triage Agent — categorise, cluster, prioritise, escalate.

Single-agent design with a confidence guardrail.
    python triage.py
"""
import json
import os
from collections import Counter

from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()
client = Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])

CONFIDENCE_THRESHOLD = 0.6
CATEGORIES = ["bug", "performance", "feature-request", "ux", "integration", "other"]


def categorize(text: str) -> dict:
    """Return {category, confidence, priority} as structured data."""
    prompt = (
        f"Classify this feedback into one of {CATEGORIES}. "
        "Also rate confidence 0-1 and priority (low/med/high). "
        'Return JSON only: {"category":..., "confidence":..., "priority":...}\n\n'
        f"Feedback: {text}"
    )
    msg = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=150,
        messages=[{"role": "user", "content": prompt}],
    )
    return json.loads(msg.content[0].text)


def triage(items: list[str]):
    results, escalate = [], []
    for it in items:
        r = categorize(it)
        if r.get("confidence", 0) < CONFIDENCE_THRESHOLD:
            escalate.append(it)                      # guardrail: hand to human
        else:
            results.append({**r, "text": it})
    return results, escalate


def report(results, escalate):
    themes = Counter(r["category"] for r in results)
    print("## Triage summary\n")
    print("| Theme | Count | Example |")
    print("|-------|-------|---------|")
    for cat, n in themes.most_common():
        example = next(r["text"] for r in results if r["category"] == cat)
        print(f"| {cat} | {n} | {example[:50]}... |")
    print(f"\n**Escalated to human ({len(escalate)}):**")
    for e in escalate:
        print(f"- {e}")


if __name__ == "__main__":
    items = [l.strip() for l in open("sample_feedback.txt") if l.strip()]
    results, escalate = triage(items)
    report(results, escalate)
