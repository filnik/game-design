---
name: game-design
description: Answers one question about game design or gamification from this knowledge base, with sources and evidence strength. Covers frameworks (Octalysis, Self-Determination Theory, Fogg, HEXAD, Hook Model, MDA, Schell's lenses), core loops, progression, economies, balance, randomness, opponent AI, onboarding, game feel, playtesting, genres, case studies, dark patterns and loot-box law. Use for "/game-design", "what does Octalysis say about…", "is a leaderboard a good idea for…", "why do players quit after…", "how do roguelites handle meta-progression", "are streaks manipulative", "is my loot box legal in Belgium", and Italian requests such as "come funziona il core loop" or "che cos'è il flow". Not for designing the gamification of a whole product (gamify) or a whole game concept (game-concept).
user-invocable: true
argument-hint: "[question]"
allowed-tools: Read, Glob, Grep, WebSearch, WebFetch
---

# /game-design: ask the knowledge base

Answer the question from the files of this repository. Paths are relative to the repository root, the folder that
holds `CLAUDE.md`.

## Steps

1. **Frame the question.** Is it about a game, a non-game product or both? Is there a specific product behind it
   (the user's app, a game in a folder they name)? If a product is named and you can read it, read just enough of it
   to know its kind.
2. **Route.** Read `synthesis/decision-matrix.md` and find the row that matches. If none does, read
   `synthesis/game-design.md` or `synthesis/gamification.md` and pick from the competency map.
3. **Read the files the row names.** Usually one to four topic files. Add a case study from `gallery/` when a
   concrete example will make the answer clearer. Do not answer from memory: if you have not opened the file, you do
   not know what it says.
4. **Proportion.** When the answer recommends a mechanic for a specific product, check that product's kind in
   `playbook/01-proportion-matrix.md`. A mechanic rated "overkill" or "avoid" for that kind is not recommended, or is
   recommended with the reason it is an exception.
5. **Ethics.** When the answer recommends a mechanic that uses loss, scarcity, paid chance, simulated gambling, social
   pressure, or that may reach minors, check it against `topics/ethics/` and say what the risk is. For simulated
   gambling, follow `topics/ethics/03-loot-boxes-and-monetization-law.md` and check market and storefront
   classification even when play is free and nothing can be bought or cashed out.
6. **Answer.**

## The answer

In the user's language, in this order, without headings for a short answer:

- the direct answer in one to three sentences;
- why: the mechanism or framework behind it;
- how it applies to the user's case, if there is one;
- evidence strength, in one line: strong (replicated studies or meta-analyses), mixed, weak (single studies or case
  reports), or practitioner opinion; say which;
- the common mistake to avoid;
- the files read, as relative links.

## Rules

- **Never invent** a statistic, a study, a quotation or a company result. If the knowledge base has no number, say
  there is none.
- **Web search only** for facts that change over time (laws, a live product's current features) or that the
  knowledge base does not cover. Mark what comes from the web and give the source with its date.
- **Gaps.** If the knowledge base does not cover the topic, say so plainly, answer from the web with sources, and
  offer to add a file. Write one only when the user agrees, following `docs/authoring-guide.md` (in English).
- **Disagreement.** When frameworks disagree (for example Octalysis and Self-Determination Theory on extrinsic
  rewards), present both and say which one the evidence favors for the user's case.
