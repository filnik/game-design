---
name: gamify
description: Designs or audits the gamification of a non-game product (a habit, learning, fitness, productivity, community or B2B app, or one feature of it) with this knowledge base. Covers target behaviors, a Fogg B=MAP diagnosis, users (HEXAD, Self-Determination Theory), Octalysis drives for each journey phase, mechanics rated for the kind of product, an ethics gate and a measurement plan. Writes a gamification brief, or an audit report with --audit. Use for "/gamify", "/gamify --audit", "gamify my app", "add gamification to…", "how do I get users to come back", "nobody uses this feature", "should we add streaks or badges", "audit the gamification of…", and Italian requests such as "gamifica la mia app" or "come faccio a far tornare gli utenti". Also for an app with a minigame or other playable part when the deliverable is the app's behavior design or audit. Not for designing a video game or the playable part itself (game-concept) or a single theory question (game-design).
user-invocable: true
argument-hint: "[product, feature, repo path or URL] [--audit] [--out PATH]"
allowed-tools: Read, Write, Glob, Grep, WebSearch, WebFetch
---

# /gamify: design or audit the gamification of a product

Paths are relative to the repository root, the folder that holds `CLAUDE.md`.

## Input and mode

- The product comes as a description, a repository path, a store or web URL, or screenshots. Read what is given
  before asking anything.
- **Design mode** (default): propose the gamification of the product or of one feature.
- **Audit mode** (`--audit`): score the gamification the product already has.
- **App with a playable part.** If a minigame or other playable component affects the target behavior or depends on
  its rewards, keep the app-behavior deliverable as the lead. Use
  `playbook/01-proportion-matrix.md#apps-with-a-playable-game` to apply the relevant parts of
  `playbook/04-game-concept-procedure.md` to the playable component, and record the shared decision in the brief or
  audit.
- `--out PATH`: where to write the result. Default: `workspace/<product-slug>/` in this repository, which is
  gitignored. Write into the product's own repository only when the user asks for it.

## Read first

1. `synthesis/decision-matrix.md`, the "Apps" sections: the row that fits the request.
2. `playbook/02-gamify-procedure.md`: the procedure. Follow it step by step, in order (design mode or audit mode).
3. `playbook/01-proportion-matrix.md`: what fits this kind of product.
4. The topic files each step of the procedure links, when the step needs them. Do not load the whole knowledge base.

## Rules that the procedure applies and that matter most

- **Kind first.** Detect the kind of product (proportion matrix, last section) and state it on the first line of the
  result. Every rating that follows depends on it.
- **Behavior before mechanics.** Name the target behaviors in measurable terms before any point, badge or loop.
- **Diagnose before rewarding.** For each behavior, find which part of B=MAP is missing. When ability or the prompt is
  the problem, the fix is to make the action easier or better timed, and a reward would not help: say so even if the
  user asked for badges.
- **Proportion.** A mechanic rated "overkill" or "avoid" for the product's kind is left out, or kept with the reason
  it is an exception.
- **Ethics gate.** Every mechanic goes through the checks in `topics/ethics/`. A mechanic that fails is dropped or
  redesigned, never shipped with a warning. Flag minors, finance and gambling-like mechanics explicitly.
- **Measure.** Every proposal ends with a success metric, guardrail metrics (opt-outs, complaints, wellbeing) and a
  way to tell a real effect from novelty.

## Questions to the user

Infer what you can from the input. Ask only what changes the design: the business objective, the target behaviors,
who the users are, constraints. Ask at most five questions, in one message, before step 1 of the procedure; if the
user prefers not to answer, go on with stated assumptions and list them in the result.

## Output

- **Design mode:** two files. `gamification-brief-YYYY-MM-DD.md` on the template
  `playbook/templates/gamification-brief.md`, and `octalysis-scorecard.md` on the template
  `playbook/templates/octalysis-scorecard.md`, scoring the proposed design.
- **Audit mode:** `gamification-audit-YYYY-MM-DD.md` with the checklist `playbook/03-gamification-checklist.md` and
  the scorecard for the current product, grouped in this order: present but harmful, essential missing, recommended
  missing, overkill for this product, present and fine. Every finding cites its evidence (file and line, screen,
  store text) and its GAM item.
- Write the file in the language the user writes in, unless they ask otherwise.
- In chat, reply in the user's language with at most 15 lines: the product kind, the three most important
  recommendations or findings, what the ethics gate blocked, the open questions, and the path of the file.

## Never

- Invent statistics, studies or company results to support a recommendation.
- Recommend a mechanic only because a well-known app uses it: cite why it works there and whether that applies here.
- Put private product material in tracked files of this repository.
