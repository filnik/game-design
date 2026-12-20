# Fullerton's playcentric design

**Reviewed:** 2026-12-20 · **Applies to:** both · **Level:** foundation

> Playcentric design uses repeated prototypes and playtests to develop the experience a game promises. Fullerton's formal elements describe what players can do and how play resolves, while dramatic elements help explain why they care. Use both sets of elements to diagnose a session before changing the design.

## The idea

Tracy Fullerton organizes *Game Design Workshop* (fourth edition, 2018) around the structure of games and a
playcentric process. Start with a player experience goal, build a playable version, observe people playing,
and revise from the evidence. Repeat the process at a fidelity appropriate to the question.

### Formal elements

The elements below come from Fullerton (2018). Use the same unit of play when describing them. For example, a
mission and a campaign have different outcomes and may have different boundaries.

| Element | What to record |
|---|---|
| Players | Who participates, their roles, how they enter, and whom they cooperate or compete with. |
| Objectives | What each player or group tries to achieve through play. |
| Procedures | Allowed methods of play, including setup, the order of actions, and how play ends. |
| Rules | Definitions and constraints that govern legal actions and state changes. |
| Resources | Things with value in play and how players acquire, use, lose, or exchange them. |
| Conflict | What stands between players and their goals, including obstacles, opponents, and dilemmas. |
| Boundaries | Where the activity applies, including the playable space and when rules begin or cease to apply. |
| Outcome | How the system resolves play and what state, result, or record persists when it ends. |

### Dramatic elements

Fullerton (2018) uses dramatic elements to discuss involvement in the activity. Look for each where it affects the
design. An abstract game can engage players through challenge and freedom within its rules.

| Element | What to inspect |
|---|---|
| Challenge | The demands placed on a player and whether players can find a satisfying way to meet them. |
| Play | Room to experiment, improvise, or act freely within the structure. |
| Premise | The situation that gives game actions a context and stakes. |
| Character | The identities, relationships, and motivations that invite involvement. |
| Story | The authored events or events generated in play that become meaningful to the player. |

### System dynamics

Write down the objects, their properties, the relationships among them, and the behaviors those relationships
allow. Then follow how a change propagates over time. A rule for generating resources looks different when those
resources can buy more generators and when using them prevents a loss. Watch for feedback loops, unwanted
equilibria, and surprising strategies. A formal description is a snapshot of the system, while a session shows
which parts interact in practice.

## How to apply it

### Describe a game from play

1. **Set the boundary.** Choose the build and scope, such as a turn, an encounter, or a full match. Record setup and the condition that ends this unit of play.
2. **Follow a legal example.** Trace one complete sequence and write each action as actor, precondition, action, state change, and feedback. Keep player instructions and system resolution distinct.
3. **Fill the formal-elements table.** Identify players and roles, objectives, procedures, rules, resources, conflict, boundaries, and outcomes. Compare the stated objective with what players actually pursue.
4. **Trace an edge case.** Try a pass, tie, interruption, depleted pool, or simultaneous action that can occur in this design. Mark unresolved behavior for a rule decision.
5. **Check the dramatic effects and dynamics.** Note where players appear invested and what the current rules give them reason to do. Test a case where an incentive could undermine the intended involvement.

The deliverable is a compact rule sheet and a sample turn that another person can run from the sheet. Include
open questions, the affected formal elements, and where the group of rules applies.

### Iterate with players

1. **Set an experience goal.** Describe a moment the intended player should recognize or care about. Decide what would count as an observation of that experience.
2. **Generate options.** Use brainstorming to collect distinct actions before evaluating them. Use a mind map to explore what connects to a theme, or combine a familiar activity with a new constraint. Narrow the options by player experience, production constraints, and ease of testing.
3. **Prototype the uncertain part.** Use paper, tokens, a facilitator, or a rough build, whichever can reproduce the relevant decision or interaction.
4. **Play internally, then recruit representative players.** Use internal sessions to expose broken procedures. External sessions can reveal assumptions the team shares. Give instructions at the level the product will provide and record any rescue the facilitator supplies.
5. **Diagnose and revise.** Sort failures by rule completeness, legibility, interaction among rules, or the experience goal. Change the implicated part, rerun a comparable scenario, and include a scenario where the change might cause a new problem.

## Worked example

**Hypothetical turn-based historical strategy game for mobile.** A border campaign should make the player weigh
immediate expansion against a fragile supply line. The prototype covers a campaign that can end in capture or retreat.

| Formal element | Border campaign specification |
|---|---|
| Players | A commander controlled by the player and a rival controlled by the game. |
| Objectives | The commander seeks to secure the crossing. The rival seeks to hold it. |
| Procedures | Read the map, assign orders, resolve movement and supply, then check whether the campaign has ended. |
| Rules | Units enter adjacent legal tiles. During resolution, connected units can draw from a friendly depot. |
| Resources | Supply, unit readiness, and time before the campaign deadline. |
| Conflict | The rival can deny a route. Spending time securing a depot delays the advance. |
| Boundaries | The border map and the interval from deployment until capture, retreat, or the deadline. |
| Outcome | The crossing changes hands or stays with the rival. Surviving units return in their current condition. |

The premise makes protecting a route feel like sustaining an expedition. The challenge should come from deciding
when to commit. A trace shows that taking a depot awards enough supply to take the next one immediately, so the
first capture may make continued expansion self-reinforcing. Compare a prototype where supply arrives in the
following resolution phase. Test both a player who rushes and one who prepares, and ask players to explain why
they advanced when they did. Decide what should happen when a unit reaches the crossing on the turn that the
deadline expires, then add that outcome to the rule sheet.

## Evidence and limits

Fullerton's book is a practitioner textbook with design exercises and examples. The element lists support
description and the playcentric process supports iteration. A playtest can show what happened in a particular
prototype and help explain why. It cannot alone establish how frequently the same problem occurs across audiences.
Recruit for different experience levels and record the conditions under which the problem appears.

Paper prototypes can reveal timing ambiguity in a resolution sequence. Test real-time controls, feedback, or
mobile ergonomics in a version that represents those properties.

## Common mistakes

- Recording what counts as victory under Objectives and omitting the actual end condition and persistent result.
- Assuming players know an implicit procedure because the facilitator explained it in the first test.
- Fixing a resource value when the real problem is a self-reinforcing relationship among systems.
- Treating brainstorming popularity or internal opinions as playtest evidence.

## When not to use it

- For a narrowly scoped defect with a reproducible state, verify the rule or interaction directly.
- For a routine workflow app, begin with the user's job, who controls the process, and the real consequences. Use small prototypes and the relevant formal elements where they clarify a design decision.

## Related

- [Meaningful play](05-rules-of-play-meaningful-play.md) explains how local feedback and later consequences give actions meaning.
- [Prototyping and scope](../craft/08-prototyping-and-scope.md) helps match prototype fidelity to the design risk.
- [Playtesting and metrics](../craft/06-playtesting-and-metrics.md) provides ways to observe and record sessions.

## Sources

- Tracy Fullerton, [*Game Design Workshop: A Playcentric Approach to Creating Innovative Games*](https://books.google.com/books?id=9kNnDwAAQBAJ&num=20) (fourth edition, 2018), CRC Press, formal and dramatic elements, system dynamics, conceptualization, prototyping, and playtesting.
