# The skills

Three skills in `.claude/skills/` run the procedures in [playbook/](../../playbook/). Each reads only the files the
current step needs, not the whole knowledge base.

## `/game-design [question]`

One question, one answer. Use it for a concept ("what is the overjustification effect?"), a judgement on a mechanic
("are daily login rewards manipulative?"), a comparison ("HEXAD or Bartle for my app?") or a legal check ("can I sell
loot boxes in Belgium?").

The answer comes in this order: the direct answer, the mechanism behind it, how it applies to your case, the evidence
strength (strong, mixed, weak or practitioner opinion), the common mistake, and the files read.

Web search is used only for facts that change (laws, a live product's features) or that the knowledge base does not
cover, and those parts are marked. If the topic is missing, Claude says so and offers to add a file.

It writes nothing.

## `/gamify [product] [--audit] [--out PATH]`

For a non-game product or one feature of it, including an app with a playable component when the requested work is
about app behavior. The input can be a description, a repository path, a store or web URL, or screenshots. See the
[handoff for apps with a playable game](../../playbook/01-proportion-matrix.md#apps-with-a-playable-game).

**Design mode** (default) follows [the gamify procedure](../../playbook/02-gamify-procedure.md):

1. detect the kind of product, stated on the first line of the result;
2. the business objective and the target behaviors, measurable;
3. the users, their motivations and the journey phases;
4. a Fogg B=MAP diagnosis of each behavior: when the missing piece is ability or a prompt, the fix is there and not in
   a reward;
5. Octalysis drives for each phase, balancing white and black hat;
6. mechanics chosen with the [proportion matrix](../../playbook/01-proportion-matrix.md);
7. the ethics gate: a mechanic that fails is dropped or redesigned;
8. a measurement plan with guardrail metrics.

Output: `gamification-brief-YYYY-MM-DD.md` and an Octalysis scorecard.

**Audit mode** (`--audit`) scores what the product already has, with the
[GAM checklist](../../playbook/03-gamification-checklist.md), and groups the findings as present but harmful,
essential missing, recommended missing, overkill for this product, and present and fine. Each finding cites its
evidence and its GAM item. Output: `gamification-audit-YYYY-MM-DD.md`.

## `/game-concept [idea] [--review] [--out PATH]`

For a video game or a playable component inside an app. The input can be an idea in a few lines, a design document
or a game repository.

**Concept mode** (default) follows [the game concept procedure](../../playbook/04-game-concept-procedure.md):
constraints, player fantasy and target aesthetics, pillars, the core loop at three time scales and its decisions, the
key systems, genre conventions and differentiation, onboarding, monetization and the ethics gate, risks and a
prototype plan, a playtest plan. Output: `one-page-design.md` and `concept-doc.md`, plus `playtest-plan.md` when you
are ready to test.

**Review mode** (`--review`) checks an existing design with the
[GD checklist](../../playbook/05-game-design-checklist.md). Name a focus ("review the AI", "only the first session")
to go deep on one area. Findings are ordered by impact on the player, each with evidence and a fix. Output:
`design-review-YYYY-MM-DD.md`.

## Common to all three

- Results are written in the language you write in, unless you ask otherwise.
- The chat reply is short: the kind of product, the three most important points, what the ethics gate blocked, the
  open questions, and the path of the file.
- No skill invents a statistic, a study or a company result. When the knowledge base has no number, it says so.
