#!/usr/bin/env python3
"""Generate a blank research brief template for a question.

Usage:
    python3 research_brief.py "How do solid-state batteries work?"
    python3 research_brief.py "Topic" --date 2026-12-30
"""

from __future__ import annotations

import argparse
import datetime


def build_brief(question: str, date: str) -> str:
    """Return a Markdown research brief skeleton for *question*."""
    question = question.strip()
    if not question:
        raise ValueError("question must not be empty")
    return f"""# Research brief

- **Question:** {question}
- **Date started:** {date}
- **Fact needed:**
- **Place / scope:**
- **Must be true as of:**

## Sources opened

| # | Source | Published / updated | What it establishes |
| --- | --- | --- | --- |
| 1 |  |  |  |
| 2 |  |  |  |

## Findings

- Claim:
  - Evidence:
  - Confidence: high / medium / low

## Disagreements between sources

- None yet.

## Caveats

- What could not be verified:
- What may change, and when to re-check:

## Answer draft

"""


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("question", help="The research question")
    parser.add_argument(
        "--date",
        default=datetime.date.today().isoformat(),
        help="Date the research starts (YYYY-MM-DD, default: today)",
    )
    args = parser.parse_args()
    print(build_brief(args.question, args.date))


if __name__ == "__main__":
    main()
