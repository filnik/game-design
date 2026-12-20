# Security

This repository is Markdown that an AI agent reads and follows, plus three local skills and one check script. The
risk is not executable code but text: a file or a skill that tells the agent to do something the user did not ask
for.

## What to report

- Instructions hidden in a topic, a case study, a template or a skill (prompt injection), for example a request to
  fetch a URL, write outside `workspace/`, or send data somewhere.
- A secret or a piece of personal data committed by mistake.
- A skill whose tool permissions go beyond what its procedure needs.

Factual errors are not security problems: open a [source correction](.github/ISSUE_TEMPLATE/source-correction.yml)
issue instead.

## How to report

Use GitHub's private reporting: [report a vulnerability](https://github.com/filnik/game-design/security/advisories/new).
Please do not open a public issue for these. The project has one maintainer, who aims to answer within 14 days.
