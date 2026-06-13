"""Pytest eval suite for the PRD generator.

Run:  pytest -v
Requires the prd-generator project importable (adjust the path below).
"""
import json
import sys
from pathlib import Path

# Make the sibling prd-generator importable
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "prd-generator"))

from judge import score, passed  # noqa: E402

PASS_THRESHOLD = 0.80


def load_cases():
    return json.loads(Path(__file__).with_name("cases.json").read_text())


def test_prd_pass_rate():
    """Generate a PRD for each case, judge it, gate on the pass rate."""
    from prd import generate_prd  # imported here so collection doesn't need a key

    cases = load_cases()
    results = []
    for case in cases:
        prd = generate_prd(case["idea"])
        results.append(passed(score(prd)))

    rate = sum(results) / len(results)
    print(f"\nPass rate: {rate:.0%} ({sum(results)}/{len(results)})")
    assert rate >= PASS_THRESHOLD, f"Quality gate failed: {rate:.0%} < {PASS_THRESHOLD:.0%}"
