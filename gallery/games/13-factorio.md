# Factorio

**Reviewed:** 2026-12-20 · **Kind:** game · **Category:** factory automation and management simulation

> Factorio makes a shortage into a project the player can choose and carry out. The factory floor shows where to
> investigate, and production graphs help the player see whether their redesign improved the result they care about.

## Snapshot

Wube Software's press kit dates the full PC release to 2020 and the Nintendo Switch release to 2022. The base game
is a paid purchase with a free demo. It offers solo and multiplayer factory building for players who enjoy planning
production chains, making them run, and redesigning them as demand grows.

## Design moves

**Let a shortage suggest the next project.** Research needs science packs, which need parts, which in turn need
processed materials. If the gear assemblers keep running out of iron plates, the empty input gives the player a
lead. Follow the belt back. Furnaces waiting for ore point to mining or delivery. Furnaces with backed-up outputs
and starved assemblers point to transport. The same symptom can justify different projects. See
[economy design](../../topics/game-design/systems/03-economy-design.md).

**Show the result at the machine and over time.** The player can watch the belt and check whether the assemblers
resume, then use the production screen to compare production and consumption rates over similar periods. Suppose
the player adds smelting capacity where the ore supply can support it. If plate production rises and science pack
output stays flat, inspect the next input. Copper supply might now set the pace. A surplus of plates in storage
can also mask a shortage until the buffer drains. The trace connects a local edit to the next decision in the
[core loop](../../topics/game-design/systems/01-core-loops.md).

**Use research to give the redesign a purpose.** A desired technology creates a reason to keep labs supplied.
Producing the required packs at a steady rate can justify a new line. With that line running, the player can
choose whether to scale it, rebuild it, or use the unlocked technology to tackle another part of the factory.
See [progression and pacing](../../topics/game-design/systems/02-progression-and-pacing.md).

## What worked

Wube's 2024 statistics post describes adding a science output series because pack consumption alone misses
productivity bonuses. It also describes breaking production down by surface when planets and platforms made a
global total too coarse for local decisions. The developer account gives a concrete test for an inspection tool.
Use a view that matches both the outcome the player wants and the part of the system they can change.

The production screen documents item filters and adjustable time windows. A player can isolate a low-volume
ingredient that gets lost alongside bulk materials, then widen the window to see whether a change holds.
The post and documentation establish how the feedback works. A playtest would be needed to measure whether
players diagnose constraints more accurately after using it.

## What backfired or drew criticism

In its 2019 tutorial retrospective, Wube explained why it abandoned an introduction that pushed players into
research and assembling machines early. That sequence compressed the move from manual mining to automated
mining, logistics, and production. The team wanted each stage to give players a reason to discover the next
tool. This is the developer's account of a discarded approach.

A factory total can hide a delivery problem on a single branch. A short time window can also exaggerate bursts
from machines that cycle. Use local input and output states to test the graph's explanation, and wait long
enough to see how the upstream and downstream stages settle.

## Lessons to transfer

- **Games:** Prototype a short production chain with a desired output, a visible stalled stage, and two plausible
  repairs. Ask players to predict which repair will raise output, make one change, and check the same output
  afterward. Move the constraint to another stage and see whether they can find it independently.
- **Games:** In a cozy farming and crafting game, let a crowded processing station suggest an optional upgrade and
  show how work moves afterward. A city builder also needs service coverage and demand cues. A survival game
  needs room for inventory pressure, risk, and recovery. Throughput is one reason to act in those games.
- **Apps:** In a B2B expense-reporting tool, a finance team could inspect the stage where reports wait and verify
  whether a workflow change clears the queue. Show the status of actual reports alongside the summary.
- **Transfer limit:** Factory players can choose efficiency as a goal. In expense reporting, a faster queue is
  valuable only if reports still receive the review the policy requires.

## Sources

- Wube Software, [Factorio press kit](https://factorio.com/support/press-kit) (reviewed 2026) — release, platforms, purchase model, and production loop.
- Albert, kovarex, and Klonan, [Friday Facts #327](https://factorio.com/blog/post/fff-327) (2019) — Wube's tutorial retrospective and freeplay progression.
- Klonan and raiguard, [Friday Facts #408](https://factorio.com/blog/post/fff-408) (2024) — statistics changes, science output, and per-surface reporting.
- Factorio Wiki, [Production statistics](https://wiki.factorio.com/Production_statistics) (updated 2026, secondary) — graph controls, rates, and interpretation.
