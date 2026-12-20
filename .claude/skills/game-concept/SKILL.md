---
name: game-concept
description: Turns a video game idea into a concept with this knowledge base, or reviews an existing game design. A concept covers player fantasy, pillars, target aesthetics, the core loop at three time scales, the key systems (progression, economy, balance, randomness, opponent AI, social), genre conventions and differentiation, onboarding, monetization and ethics, risks, and a prototype and playtest plan; it is written as a one-page design and a concept document. With --review it checks a design document or a game repository against the GD checklist. Use for "/game-concept", "/game-concept --review", "I have an idea for a game", "help me design my game", "review my GDD", "is my core loop fun", "the late game of my strategy game is boring", and Italian requests such as "ho un'idea per un gioco" or "rivedi il design del mio gioco". Also for a minigame or other playable part inside a non-game app when the deliverable is that playable experience ("design a minigame inside my app"). Not for gamifying a non-game app's behavior (gamify) or a single theory question (game-design).
user-invocable: true
argument-hint: "[idea, design document or game repo path] [--review] [--out PATH]"
allowed-tools: Read, Write, Glob, Grep, WebSearch, WebFetch
---

# /game-concept: from idea to concept, or review a design

Paths are relative to the repository root, the folder that holds `CLAUDE.md`.

## Input and mode

- The game comes as an idea in a few lines, a design document, or a repository path. Read what is given before
  asking anything; in a repository, start from its README and design documents, then the code that holds the rules.
- **Concept mode** (default): from an idea to a concept.
- **Review mode** (`--review`): review an existing design. The user may name a focus (the economy, the AI, the first
  session): then review that area in depth and the rest only for blocking problems.
- **Playable part of an app.** For a minigame or other playable component inside an app, lead with this skill when
  the user asks for a concept or review of that component. When the app's behavior changes access to the game or its
  stakes, use `playbook/01-proportion-matrix.md#apps-with-a-playable-game` to apply the relevant parts of
  `playbook/02-gamify-procedure.md` to the host app, and record that review in the game document.
- `--out PATH`: where to write the result. Default: `workspace/<game-slug>/` in this repository, which is gitignored.
  Write into the game's own repository only when the user asks for it.

## Read first

1. `synthesis/decision-matrix.md`, the "Games" sections: the row that fits the request.
2. `playbook/04-game-concept-procedure.md`: the procedure. Follow it step by step, in order (concept mode or review
   mode).
3. The genre file in `topics/game-design/genres/` and one or two case studies in `gallery/games/` close to the idea:
   in concept mode at step 5, in review mode at step 1, to set the baseline.
4. The topic files each step of the procedure links, when the step needs them. Do not load the whole knowledge base.

## Rules that the procedure applies and that matter most

- **Constraints first.** Platform, team size, timeline, budget and business model decide the scope. A solo developer
  does not get a design that needs a live-ops team.
- **Experience before systems.** Name the player fantasy and the target aesthetics before any system, and check every
  system against the pillars: one that serves no pillar is cut or questioned.
- **Decisions.** For the core loop, name the interesting decisions the player makes and what makes them interesting.
  A loop without real decisions is flagged, whatever its rewards.
- **Risks lead to prototypes.** Each major risk gets the cheapest test that would reveal it, and the first prototype
  targets the riskiest assumption about fun.
- **Ethics and monetization.** Run the gate in `topics/ethics/`: energy systems, loot boxes, pay-to-win and anything
  aimed at children are flagged with the law that applies as of the files' review date.
- **Commercial release.** When the concept includes a commercial launch, apply
  `topics/game-design/craft/09-indie-production-and-release.md` and the “Release check” in
  `playbook/04-game-concept-procedure.md#release-check` at the matching step.

## Questions to the user

Ask only what changes the concept: constraints, the player fantasy if the idea does not imply one, the audience, the
business model. In concept mode, at most five questions, in one message, before step 1. In review mode, read first
and ask only for the build, a missing rule or the audience when the answer would change a finding. If the user
prefers not to answer, go on with stated assumptions and list them in the result.

## Output

- **Concept mode:** `one-page-design.md` on `playbook/templates/one-page-design.md` and `concept-doc.md` on
  `playbook/templates/game-concept-doc.md`; add `playtest-plan.md` on `playbook/templates/playtest-plan.md` when the
  user is ready to test.
- **Review mode:** `design-review-YYYY-MM-DD.md` with `playbook/05-game-design-checklist.md`. Findings are ordered by
  their impact on the player's experience; each one cites its evidence (document section, file and line, rule) and
  its GD item, and proposes a fix.
- Write the files in the language the user writes in, unless they ask otherwise.
- In chat, reply in the user's language with at most 15 lines: the three most important points, the biggest risk and
  its test, the open questions, and the path of the files.

## Never

- Invent statistics, sales figures or studies.
- Copy a specific existing game (its name, characters, art, levels or look): borrow mechanics and patterns, and say
  where they come from.
- Put private project material in tracked files of this repository.
