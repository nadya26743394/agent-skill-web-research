# Agent Skill: Web Research

[![Tests](https://github.com/nadya26743394/agent-skill-web-research/actions/workflows/test.yml/badge.svg)](https://github.com/nadya26743394/agent-skill-web-research/actions/workflows/test.yml)
![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![AI Agent Skill](https://img.shields.io/badge/AI%20Agent-Skill-7C3AED)
![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)
![Last commit](https://img.shields.io/github/last-commit/nadya26743394/agent-skill-web-research)

A reusable skill that teaches an AI agent how to research a question on the web
and return an answer that is **sourced, dated, and honest about uncertainty** —
instead of a confident summary of whatever the first search result said.

## What's inside

| File | Purpose |
| --- | --- |
| `SKILL.md` | The skill itself: workflow, source rules, and output format an agent should follow. |
| `examples/example-prompts.md` | Example requests and what a good answer looks like. |
| `scripts/research_brief.py` | A tiny, dependency-free helper that generates a research brief template. |
| `tests/test_research_brief.py` | Tests for the helper script. |

## Quick start

Generate a blank research brief for a topic:

```bash
python3 scripts/research_brief.py "How do solid-state batteries work?"
```

Run the tests:

```bash
python3 -m unittest discover -s tests
```

## Using the skill

Drop `SKILL.md` into your agent's skills directory (or paste it into its
system prompt). The agent will then follow the research workflow whenever a
question needs current or verifiable information.

## License

MIT — see `LICENSE`.
