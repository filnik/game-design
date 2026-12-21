# Prototyping and scope

**Reviewed:** 2026-12-20 · **Applies to:** games · **Level:** practice

> A prototype tests a design uncertainty with the least work that can produce useful evidence.
> Use a vertical slice to test a representative experience and the pipeline that will have to deliver it.
> Define what must survive a cut in terms of the experience the player was promised.

## The idea

Paper prototypes externalize rules with cards, maps, tokens, and a human facilitator. They make it easy to
change decisions, state, and information flow. Digital prototypes can expose problems with input latency,
camera, simulation, timing, touch interactions, and production tools. The medium should let participants
experience the question you need to answer.

**Finding the fun** means discovering which repeatable action or decision produces the intended experience.
Write what players will do and why it should be satisfying. A player facing a meaningful trade-off,
understanding a surprising result, or replaying to try a different plan can supply evidence. Ask what
they enjoyed and watch what they choose once they understand the rules.

Will Wright's distinction between a software **toy** and a **game** in his *ICON* interview (2008) is useful
when choosing a test. A toy lets players explore interactions and make their own goals. A game can add goals,
constraints, stakes, and criteria for an outcome. Start with a toy when the interaction itself is uncertain.
Add a real objective and decision context before judging whether it sustains a game.

Derek Yu's *Finishing a Game* was posted in September 2010. He discusses choosing a feasible project,
maintaining a playable build, and learning how to finish through completed projects. His book *Spelunky*
(2016) and its published excerpt show the value of inspecting a modest early build and tracing how the
design developed from it.

## How to apply it

### Prototype the uncertainty

1. **Write a falsifiable design question.** State the intended player experience, the risky assumption,
   what you would expect to observe, and what would make you revise or abandon the idea. Prefer a question
   about an interaction over a broad verdict about the game.
2. **Choose the cheapest valid medium.** Use paper for card effects, economy choices, turn order, or
   narrative structure. Use a digital blockout for camera and navigation. Use real device input or a scoped
   technical prototype when response timing, networking, or save behavior is the risk. Record any manual
   simulation and list the questions that require an automated implementation.
3. **Make the shortest complete loop.** Set an initial state, a goal if the test needs one, meaningful
   options, the consequence, and a reset. Use placeholders that keep the information readable. Prepare a
   small set of starting situations so you can retest the choice under different conditions.
4. **Run it with others.** Let players try without solving the decision for them. Ask what outcome they
   expected, where they hesitated, and what they would try next. Play a second situation to see whether a
   rule becomes usable once learned. Compare observed behavior with the original pass or fail criteria.
5. **Decide and record.** Keep the interaction, change the parameters or rules and retest, or drop it.
   Save the smallest artifact and notes needed to reproduce the learning. Review prototype code before
   carrying it into production. Quick simulations and hard-coded data may need replacement.

| Deliverable | What it can answer | What else needs evidence |
| --- | --- | --- |
| Paper or rules prototype | Does a defined decision have understandable, worthwhile alternatives? | Digital interface, real pacing, automated bookkeeping, and repeated use. |
| Digital interaction or technical prototype | Can a specific control, simulation, or integration behave as intended? | A complete game loop, production throughput, and long-term variety. |
| Vertical slice | Can a representative path deliver the experience at target quality with the real pipeline? | Total content volume, long-tail balance, and costs outside the slice's sample. |

### Contain scope creep

Put each candidate feature through the [pillars and player fantasy](../foundations/08-pillars-and-player-fantasy.md).
Write what player experience it serves, whether that experience already exists, and what dependencies it
creates. Estimate design, code, art, writing, testing, accessibility, localization, and maintenance as
applicable. Move optional features behind the milestone when their largest cost is uncertainty.

| Triage decision | Apply when |
| --- | --- |
| Keep | Cutting the feature would break a pillar, a critical path, or an established release requirement. |
| Simplify | The same player value survives in a smaller rule set, environment, content set, or device scope. |
| Defer | The feature would be valuable after the current decision and can be added without forcing premature decisions now. |
| Cut | Another system supplies the same experience or the feature creates dependencies the team cannot support. |

Treat any scope addition as a real change in effort. Record the implementation and upkeep it adds, the
capacity it consumes, and what can be removed or simplified. Cut early enough to remove dependent work.
When removing a feature, update tutorials, content assumptions, progression, saves where relevant, and the
release definition. Verify that the remaining game still has a satisfying end or stopping point.

A game jam gives a short deadline and a shared constraint. Use it to explore a mechanic, practice shipping,
or learn a tool. Agree on a small resettable loop and set aside time to package and play it. Evaluate a jam
build on the intended question. Revisit platform, maintenance, and content costs before turning it into a
commercial plan.

**Produce** a test question, runnable or playable artifact, observation notes, and a decision. For a slice,
add the required quality, pipeline work observed, and criteria for investing in production.

## Worked example

**Hypothetical roguelite deckbuilder for PC and mobile.** The central question is whether visible enemy
intent makes a defensive card a real choice instead of an automatic play. On paper, expose the opponent's
intent and let players assemble turns from a small card set. Give them encounters where attacking can remove
a threat and others where blocking preserves resources. Observe when they can explain the cost of each move.
If defense stays automatic after players understand the options, revise the resource trade-off before adding cards.

A digital prototype checks whether a player can preview targets and undo selection on a phone without
accidentally committing the card. The vertical slice includes a complete encounter, a reward, and resume
from a save, with representative controls and content built through the intended pipeline. The team records
where encounter authoring depends on manual work it cannot repeat at scale.

A pre-release proposal adds multiplayer trading. The pillars emphasize adapting your deck through play and
reading opponents' intent in combat. Trading adds infrastructure and economy dependencies and is outside the
planned release. The team keeps the combat pillar intact and uses the available effort to make existing card
choices legible on small screens.

## Evidence and limits

Yu and Wright provide practitioner accounts. A paper experiment can reveal rule and choice problems
quickly, while a touch prototype can expose input and presentation issues a facilitator will compensate for.
Neither medium alone establishes whether repeated play, production pace, or accessibility will hold across
the full game.

A jam build demonstrates delivery under its particular constraints. A good slice can give a credible
estimate for the material it actually represents. A heavily hand-built opening can hide the costs of
ordinary content creation, testing, and support. Track how representative the work was before extrapolating.

## Common mistakes

- Polishing the wrong hypothesis or abandoning a promising rule because placeholder cues made it unreadable.
- Treating facilitator knowledge, instant bookkeeping, or invented terrain as features that already exist in a digital build.
- Treating enthusiasm for a toy as evidence a complete game loop will support the intended experience.
- Measuring a cherry-picked slice without its hardest dependency or repeated production step.
- Deferring cuts until the tutorials, systems, and tools already depend on the features.

## When not to use it

- Use paper for rule questions only when real-time input or presentation is not central to the result.
- Skip a high-fidelity slice while a basic decision or the project's technical feasibility is still in doubt.
- Keep a jam prototype small when the purpose is to learn or finish within the event.

## Related

- [Pillars and player fantasy](../foundations/08-pillars-and-player-fantasy.md) for choosing what to cut or preserve.
- [Fullerton's playcentric design](../foundations/04-fullerton-playcentric-design.md) for iterative prototyping and testing.
- [Design documents](07-design-documents.md) for recording decisions and planning a representative slice.
- [Playtesting and metrics](06-playtesting-and-metrics.md) for matching a method to the uncertainty.
- [Indie production and release](09-indie-production-and-release.md) — use slice evidence to decide how to
  publish and support a commercial game.
- [Level design](01-level-design.md#author-a-level) for the gates between sketch, blockout, and art.

## Sources

- Derek Yu, [*Finishing a Game*](https://makegames.tumblr.com/post/1136623767/finishing-a-game) (2010) — scope, playable projects, and finishing as a skill.
- Derek Yu, *Spelunky* (1st ed., 2016), Boss Fight Books — firsthand account of developing the game.
- Derek Yu, [*EXPLORER.GMK: An Excerpt From the Spelunky Book*](https://www.gamedeveloper.com/design/explorer-gmk-an-excerpt-from-the-spelunky-book) (Game Developer, 2016) — inspection of the early build and design development.
- Will Wright, [*Will Wright Interview*](https://www.iconeye.com/back-issues/will-wright-interview-3) (*ICON*, 2008) — software toys and self-directed play.
- Mark Cerny and Michael John, [*Myth vs. Method*](https://media.gdcvault.com/GD_Mag_Archives/GDM_June_2002.pdf#page=19) (*Game Developer*, 2002) — a representative first playable as evidence about game experience and production.
- Global Game Jam, [*What Is a Game Jam?*](https://globalgamejam.org/what-game-jam) (reviewed December 2026) — rapid creation under shared constraints.
