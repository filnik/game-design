# Authoring guide

How every file in this knowledge base is written. Claude Code reads these files to design games and to gamify
applications, so a file is judged by one test: could an agent apply it to a real product without guessing?

## Language and voice

- English, plain and direct. Short paragraphs; a table where it compresses a comparison.
- Write in your own words. A quotation is at most 25 words, attributed, and a file holds at most three.
- No filler openings ("In today's world…"), no rhetorical question followed by its answer, no "it's not X, it's Y"
  pivots, no closing aphorism. State the idea, then how to use it.
- Name people and products descriptively and neutrally. Framework names (Octalysis, Hooked, MDA) belong to their
  authors: credit them, do not promote them.

## Sources and facts

- Primary sources first: the author's book (with edition and year), the original paper (with DOI when there is one),
  the author's own site, the GDC Vault talk, the official documentation or ruling. Secondary sources (press,
  summaries, blogs about the framework) are allowed when no primary one exists, and are marked as secondary.
- Every source in the list was opened during the review, or is a book cited by author, title, edition and year.
  Never cite a URL that was not checked. When a page is blocked or behind a paywall, replace it with another source
  or leave the fact out: never read it through an archive, a cache or a repost to get around the block. An archived
  copy is fine when the original no longer exists or its server does not answer; say which in the source, with the
  date. If a claim could not be verified, write "(unverified)" next to it, or drop it.
- Every number carries its source and year in the same sentence or table row. Never invent a statistic, a quote, a
  study or a company result, including "illustrative" ones. Invented examples are allowed only when they are
  clearly hypothetical products and carry no fake metrics.
- Mark the strength of evidence where it matters: peer-reviewed study, meta-analysis, practitioner experience,
  company claim, anecdote.
- Laws, platform rules and regulations change: give the date of the state you describe ("as of December 2026") and
  link the ruling or official text.
- Do not reproduce a book's complete list with its text (for example every lens of *The Art of Game Design* with its
  questions). Names, structure and short paraphrases of the items most useful in practice are fine.

## Topic file template

Topic files live in `topics/`. Aim for 120 to 300 lines. Dense beats long; never pad.

```markdown
# <Title>

**Reviewed:** 2026-12-20 · **Applies to:** games | apps | both · **Level:** foundation | practice | advanced

> Two to four sentences: what it is, when to reach for it, the one idea to remember.

## The idea
Who proposed it, when and where. The core concepts in your own words.

## How to apply it
A procedure an agent can follow on a real product: the questions to ask, the order of the steps, what to produce.

## Worked example
One or two hypothetical products from the shared set below, worked through the procedure.

## Evidence and limits
What research or practice supports, what contradicts it, the known criticisms, where it breaks down.

## Common mistakes
Bullet list.

## When not to use it
Bullet list or short paragraph.

## Related
Relative links to other files of this knowledge base, each with half a line on why.

## Sources
- Author, *Title* (edition, year), publisher or URL — what it supports. Mark secondary sources.
```

## Case study template

Case studies live in `gallery/`. Aim for 70 to 150 lines.

```markdown
# <Product>

**Reviewed:** 2026-12-20 · **Kind:** app | game · **Category:** <e.g. language learning, roguelite deckbuilder>

> Two or three sentences: what it is and why it is in the gallery.

## Snapshot
Platform, launch year, audience, business model. Figures only with source and year.

## Design moves
The mechanics and systems that matter, each mapped to the frameworks in `topics/` (relative links).

## What worked
With evidence: company reports, studies, credible press, the designers' own talks. Say which kind of evidence.

## What backfired or drew criticism
Removed features, lawsuits, regulatory action, player or user backlash, studies that found harm.

## Lessons to transfer
For games and for apps, as concrete design rules. Say where the lesson does not transfer.

## Sources
```

## Viral games templates

Files live in `viral-games/games/` (80 to 140 lines) and `viral-games/experts/` (60 to 110 lines). At least five
sources per game and four per expert, one of them primary. Say for each important statement whether it is a documented
fact, the creator's account, someone's interpretation or your inference.

```markdown
# <Game>

**Reviewed:** 2026-12-25 · **Spread through:** <main channel> · **Team and budget:** <if known>

> Two or three sentences: what happened and the one thing to learn from it.

## Snapshot
Creator, platform, release, price, what a session is, peak figures.

## Timeline
Dated rows from the first prototype or release to after the peak, with the quiet period.

## How it spread
What people sent, why, who amplified it and in which order, the newcomer's steps, what was chance.

## Design moves
Features that made it easy to spread or watch, linked to `topics/` or `gallery/`.

## What worked
Each point with its kind of evidence.

## What backfired or drew criticism
Copies, exhaustion, servers, spam, decline, harm.

## Lessons to transfer
Rules for a small team, "Does not transfer when…", what was luck, and counter-evidence.

## Sources
```

```markdown
# <Name>

**Reviewed:** 2026-12-25 · **Speaks from:** <games, data, research> · **Kind of evidence:** practitioner | data analyst | researcher

> Two or three sentences: who this is and the one idea to take.

## Who they are
Track record, and what they sell or whom they work for.

## What they advise
Five to eight pieces of advice, each with reason, evidence, date and place.

## How to apply it
Steps for this month and what each produces.

## Evidence and limits
What supports it, what contradicts it, platform and years.

## Where others disagree
Named experts or studies, linked.

## Related
## Sources
```

## Game monetization templates

Files live in `game-monetization/games/` (80 to 140 lines) and `game-monetization/experts/` (60 to 110 lines). At least
five sources per game and four per expert, one of them primary; when a case rests on fewer bulleted entries, each
entry names several. Every money figure says whether it is a filed account, a company or maker claim, an estimate or a
press report, gross or net when known, and its year. A worked calculation may use assumed round inputs, each labelled
as an assumption and never offered as a benchmark.

```markdown
# <Game>

**Reviewed:** 2026-12-25 · **Earns through:** <ways> · **Who pays:** <payer>

> Two or three sentences: what it sells and the one thing to learn.

## Snapshot
Maker, platforms, audience, prices and the date read, best revenue figure with its kind.

## Timeline
Dated rows for the money events.

## How it earns
What is sold, to whom, what stays free, what is not known. ("How they earn" for two games in one file.)

## Design moves
Features that carry the model, linked to `topics/`.

## What worked
Each point with its kind of evidence.

## What backfired or drew criticism
Price complaints, lost trust, costs, harm, ethics and children.

## Effect on spread
What a newcomer meets, who pays so that others can join. Mark inferences.

## Lessons to transfer
Rules for a small team, "Does not transfer when…", what had to be true.

## Sources
```

```markdown
# <Name>

**Reviewed:** 2026-12-25 · **Speaks from:** <games, data, research> · **Kind of evidence:** practitioner | data analyst | researcher

> Two or three sentences: who this is and the one idea to take.

## Who they are
## What they advise
("What the research says" for a researcher.)
## How to apply it
## Evidence and limits
## Where others disagree
## Related
## Sources
```

## Shared hypothetical examples

Use these when a file needs a worked example, so the knowledge base reads as one piece. Pick the one or two that fit;
never attach invented metrics to them.

| Kind | Example |
|---|---|
| App | A habit-tracking app for daily exercise |
| App | A language-learning app for adults |
| App | A B2B expense-reporting tool used by finance teams |
| Game | A turn-based historical strategy game for mobile |
| Game | A roguelite deckbuilder for PC and mobile |
| Game | A cozy farming and crafting game |

## Links

Link other files with relative paths (`../psychology/01-self-determination-theory.md`). Link only files that exist
in the [file map](../CLAUDE.md#file-map). Each file in `topics/`, `gallery/`, `viral-games/` and `game-monetization/`
should link at least two others.
