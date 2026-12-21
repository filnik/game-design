# Progression and pacing

**Reviewed:** 2026-12-20 · **Applies to:** both · **Level:** practice

> Progression changes what players can do, know, or express over time. Pacing controls how densely those changes and demands arrive.
> Use them to plan what mastery feels like and to decide where to introduce novelty, tension, and rest.
> Model the time and decisions between milestones as carefully as the reward at each milestone.

## The idea

Schreiber and Romero's *Game Balance* (2021) treats progression curves as relationships between game variables.
Jesse Schell's *The Art of Game Design* (third edition, 2019) uses an **interest curve** to trace attention
through an experience. Mark surprise, discovery, and anticipation as well as difficulty. A quiet story reveal
can be a high-interest beat. A mechanically taxing encounter can be tedious when its solution is already known.

| Kind of progression | What advances | What to watch |
|---|---|---|
| Power, or vertical | Strength, capacity, or margin for error | Old threats and equipment can become irrelevant. |
| Skill | The player's judgment, timing, or mental model | Time logged can rise while the ability stays flat. |
| Content | Access to new scenarios, locations, or challenges | Later milestones may depend on content some players skip. |
| Horizontal | Access to different tools or capabilities at comparable power | A supposed sidegrade may dominate the available encounters. |
| Narrative | Knowledge, relationships, or consequences | A generic grind can break the emotional rhythm of the story. |
| Social or status | Recognition, roles, or trusted responsibilities | Rank pressure can exclude late arrivals or punish absence. |
| Cosmetic | Ways to express identity | Acquisition rules can overshadow expression if they depend on scarcity or chores. |

A level can advance several tracks at once. Track each separately so a jump in power cannot be mistaken for
mastery and cosmetic rewards can be evaluated for expression.

### Experience curves

Choose whether a curve expresses the price of the next level or cumulative XP. The formulas below use cumulative
XP `T(n)`, with `n` the count of advances from the starting level. The actual next price is
`T(n+1) − T(n)`. These formulas adapt curve families discussed by Schreiber and Romero (2021). They fix the starting
total at zero and use the same positive first-level price `a` across families.

| Cumulative curve | Formula and design effect (Schreiber and Romero, 2021) |
|---|---|
| Linear | `T(n) = a*n`, with `a > 0`. Each advance costs the same XP. |
| Polynomial | `T(n) = a*n^k`, with integer `k > 1`. Each step becomes dearer, at a rate set by the degree. |
| Exponential | `T(n) = a*(b^n − 1)/(b − 1)`, with `b > 1`. Each next-level price is `a*b^n`. |

For a worksheet estimate, divide the next price by XP per minute for the activities available at that level
(Aversa, 2018). Use observed rates once you have them. If XP rewards grow too, an exponential XP requirement can
still yield roughly steady intervals. A fixed story reward or a large quest payout can produce very different
real times from a steady-rate estimate. Round cumulative thresholds explicitly and enforce strictly increasing
thresholds after rounding. Keep curve parameters and any hand-tuned overrides in the same table.

## How to apply it

1. Define the actions you want players to master and what parts of the experience should change. Use a table with
   the intended skill, new decisions, resources, carryover, and completion condition for each milestone.
2. Sketch expected time-to-milestone for early, typical, and slow paths. Map activities available before each
   milestone and compare likely XP sources. Identify repeatable shortcuts that could displace intended play.
3. Sketch difficulty and interest on separate tracks. Try a **sawtooth** structure for learning. Introduce a
   concept in a forgiving setting, increase demands as it becomes familiar, then test it in combination. Ease
   immediate pressure when introducing the next concept, while raising what the player can handle over time.
4. Choose gates according to their purpose. A mastery gate asks for a demonstration. A story gate needs an
   intelligible precondition. A resource gate creates a trade-off when there are valuable competing uses.
   Give blocked players a visible path forward. Use waits only where time serves a purpose the player understands.
5. Model finishing and returning. Try the design from a new save, a save after a reset, and a save returning from
   an absence. Record what each player retains and whether earlier choices still matter.
6. Review where to stop advancing a track. A series can end, rotate problems at a stable power level, or open
   harder optional constraints. Define the endgame payoff and how the player can recognize completion.

Use observed signs to diagnose a rough patch. A long pause around a gate could mean a missing explanation,
scarce inputs, a difficult test, or a satisfying planning moment. Watch choices before adjusting the curve.

### Persistence and long-running games

| Design | Use it to | Checks |
|---|---|---|
| Roguelite meta-progression | Carry forward story, options, or limited power between runs | Decide what a failed run teaches. Compare early runs with and without permanent power to see what explains improvement. |
| Prestige reset | Offer a deliberate restart with a new rule, goal, or constraint | Preview what resets and what persists. Check whether the new route makes renewed play interesting and whether declining is viable. |
| Endgame | Sustain mastery after basic progression closes | Try rotating goals, challenge runs, build experimentation, or a clear finish. Avoid a treadmill of redundant upgrades. |
| Catch-up | Let a late or returning player reach friends or relevant content | Reduce obsolete prerequisites, lend baseline gear, or offer optional accelerated access. Preserve teaching and the value of prior accomplishments. |
| Power creep control | Keep later releases from retiring earlier content and strategies | Maintain a power budget. Compare across tiers under the same scenarios, patch old options when needed, and test whether a new sidegrade really has a cost. |

## Worked example

A hypothetical roguelite deckbuilder for PC and mobile asks players to build a deck that can adapt to changing
threats. Within a run, the player picks cards and spends scarce removal opportunities. Between runs, they unlock
alternative starters with different weaknesses. The first stretch of a run offers readable threats, then asks
players to use synergies under pressure. A safe rest or shop after an elite fight gives space to reconsider the
deck. A new mechanic later in the run arrives in a forgiving encounter before appearing in a boss fight.

Build a milestone sheet to compare a slow attempt that ends early with a run that reaches the next region. Give
the early exit the chance to reveal a useful card interaction or story development. Gate an advanced starter on
a relevant demonstration or an optional challenge. If XP is used to pace starter choices, compare a linear and
a polynomial cumulative curve at observed run yields. Pick the curve that puts a choice near the point where a
player understands the trade-off. The unlock should remain optional for a skilled player attempting a clear.

Endgame trials can remix constraints at a stable power level. If a prestige option is added, offer a separate
challenge save and explicitly preview the carried accomplishments. Track whether a new starter yields new viable
lines or simply makes the familiar route easier.

## Evidence and limits

Schell's interest curve and the progression curves in *Game Balance* are design models. Actual pacing varies with
skill, activity choice, and play conditions. Supergiant's *Hades* patch notes (2020) document a concrete use of
persistent Mirror of Night talents and an expanded set of choices. The notes describe implementation, with no
controlled estimate of its effect on retention or difficulty. Validate the shape and the reasons for any peaks
with playtesting. A rising challenge can include relief, and sustained mastery can work with flat power.

## Common mistakes

- Mixing cumulative XP and next-level cost in the same data column.
- Using difficulty as the sole proxy for interest.
- Hiding dull milestones behind a larger XP reward or mandatory wait.
- Assuming upgrades are sidegrades without testing old and new builds in the same encounters.
- Resetting the player's resources without a clear benefit or informed choice.

## When not to use it

A short, focused puzzle or a quick work task can fulfill its purpose without persistent levels. Pace the
challenge or the task itself. Leave room for repetition when the player's goal is practice or relaxation.

## Related

- [Core loops](01-core-loops.md) — locate the decisions each progression track changes.
- [Economy design](03-economy-design.md) — model rewards and costs together.
- [Flow and challenge](../../psychology/02-flow-and-challenge.md) — reason about demand relative to skill.
- [Roguelikes and roguelites](../genres/02-roguelikes-and-roguelites.md) — design persistence across attempts.
- [Role-playing games](../genres/07-role-playing-games.md) — trace persistent builds through quests, loot
  replacement, and respec.
- [Complexity and content sets](09-complexity-and-content-sets.md) — decide which items unlock late because they are harder to read.

## Sources

- Ian Schreiber and Brenda Romero, *Game Balance* (first edition, 2021), CRC Press — progression types and game curves.
- Jesse Schell, *The Art of Game Design: A Book of Lenses* (third edition, 2019), A K Peters/CRC Press — interest curves and pacing.
- Davide Aversa, [*GameDesign Math: RPG Level-based Progression*](https://www.davideaversa.it/blog/gamedesign-math-rpg-level-based-progression/) (2018) — modeling experience in terms of elapsed play time.
- Supergiant Games, [*Hades: The Nighty Night Update Patch Notes*](https://www.supergiantgames.com/blog/hades-the-nighty-night-update-patch-notes/) (2020) — Mirror of Night talent options.
