# Balance

**Reviewed:** 2026-12-20 · **Applies to:** games · **Level:** advanced

> Balance is the tuning of relationships among options, players, and challenges so the intended decisions stay
> viable. Use it when one opening, build, or early lead makes later play predictable. Define which trade-offs
> should survive and test them in the situations where players actually encounter them.

## The idea

Ian Schreiber and Brenda Romero's *Game Balance* (first edition, 2021) covers relationships among game objects,
cost curves, and the evaluation of balance through tests and simulation. David Sirlin's multiplayer balance
writing and GDC talk (2009) put practical emphasis on viable strategic options at the skill level under study.
Frame the goal as a play experience, such as fair chances across factions and room for opponents to respond.

### Power, cost, and counters

| Relationship | How it works | How to test it |
|---|---|---|
| Transitive | In the stated context A outranks B and B outranks C, so A outranks C on that dimension. | Check that stronger options demand a meaningfully higher cost or arrive later. |
| Intransitive | Matchups can form a cycle where each option has a different favorable opponent. | Build a matchup matrix and check that counters are available, readable, and viable outside the matchup they counter. |
| Mixed | A tier has a general power budget alongside situational advantages. | Compare value across contexts and measure whether an upgrade erases the intended counters. |

A **power curve** maps a tier, stat, or investment level to its effect on play. A **cost curve** maps expected
capability to a price, production delay, slot, or other scarcity. Declare the unit on both axes. Damage per
turn can misprice an area attack if its many targets cluster on some maps only. Mobility and initiative can
multiply one another, so a baseline price is a starting hypothesis. Leave room for overrides with a reason,
and compare marginal gain against marginal cost at breakpoints.

### Feedback and the metagame

Positive feedback amplifies an advantage or disadvantage. An early territorial gain can yield extra income
that buys the army for the next gain. This can reward decisive play and help conclude a match. It becomes a
snowball problem when a recoverable early mistake erases subsequent decisions for a long time.
Negative feedback dampens a lead. Upkeep that rises with the territory controlled or a vulnerable supply line
can make further expansion riskier. A comeback mechanic can give a trailing player agency. If it punishes
visible success too sharply, players may intentionally hold back. Give both sides ways to read and respond to it.

The **metagame** is the population's changing mix of strategies and expectations. A strong opening can become
common before its counters spread. A specialist faction may win often because its remaining players know it
well. Asymmetric factions can support distinct plans at viable power levels even when some pairings favor one
side. Availability of alternatives, matchup severity, and skill matter alongside a global win rate.

## How to apply it

1. **Write a balance target.** Name the intended skilled and novice experiences, the relevant modes, and
   the level of asymmetry you are willing to support. Identify tolerated advantages such as setup investment and
   distinguish them from unintended ones such as access to a paid upgrade.
2. **Make the comparison concrete.** List tools, costs, time to acquire, likely targets, and sources of counterplay.
   For a transitive baseline estimate power under a reference encounter and price by performance. For
   intransitive matchups use rows for plans and columns for responses. Change side, map, and starting conditions.
3. **Map the lead.** Follow a lead from its origin through income, initiative, and territorial access. Locate
   where an advantage starts increasing itself and how long a disadvantaged player still has a decision.
   Consider spreading the rewards, adding exposure to a lead, or offering contested opportunities for recovery.
4. **Playtest different questions.** Use scripted tests to check rule interactions, blind observation to
   uncover misunderstandings, and specialist sessions to seek dominant combinations. Swap sides and
   starting positions. Record why a player felt able or unable to respond.
5. **Simulate uncertain outcomes.** For Monte Carlo analysis, sample maps or outcome rolls across many
   replicated matches and log seeds, versions, AI policies, and settings. Use matched seeds for before-and-after
   comparisons where possible, and use multiple policies to expose blind spots. Report uncertainty, the
   distribution of outcomes, and the assumptions that most change the conclusion.
6. **Read telemetry with context.** Compare pick rates and win rates by matchup, experience, mode, map, starting
   side, and version. Inspect sample sizes, win curves conditional on an early lead, surrender timing, and how
   often players switch plans. Condition on initial state and skill when looking for snowballs. An observed
   association between early lead and victory can also reflect skill or matchup strength.
7. **Change the cause and retest.** Prefer a targeted change to the cost, access, or interaction responsible.
   Run the formerly dominant build, its alternatives, and the worst pairing again. Observe whether strategies
   return to play after players have had a chance to discover them.

### Single-player strategy against AI

Choose a target range of challenge and pacing for each difficulty. Give players enough information to learn
from defeat and enough reason to adapt before victory is assured. Play the same scenario against different
AI policies and with weaker and stronger human plans. Check whether a unit appears balanced only because the
AI fails to counter it, or appears weak because the AI cannot use it. Separate economy and combat tuning from
difficulty bonuses in test settings so one cannot hide a defect in the other. Evaluate AI choices and player
counterplay as well as end-to-end win rates.

## Worked example

A hypothetical turn-based historical strategy game for mobile has a river-trading faction and a frontier faction.
The traders gain strength through a connected network. The frontier faction can mobilize efficiently near the
border. Make a cost sheet for escorts, outposts, and trade links, then test on both a river-heavy map and a map
with strong inland routes. Swapping sides and starting locations helps reveal whether the trade route or the
faction caused the consistent advantage.

If the first conquered outpost pays for the next attack too quickly, test delaying revenue until the new route
is supplied. Compare that to a targeted response such as blocking the crossing. In simulation, replay matched
map seeds under both rules with aggressive and defensive AI policies. Watch the tail of matches where an early
loss leaves no meaningful choices. In playtests, ask the defending player to identify when they could act,
what they would do on a replay, and whether the same answer works in every campaign.

If the trade faction is weak only under its default AI, inspect its route choices before raising income.
If high-skill testers can abuse the frontier opening against both policies, reprice or limit the opening
while preserving the faction's mobility later in the campaign.

## Evidence and limits

Schreiber and Romero give practitioner methods for modeling and testing. Sirlin gives competitive design
criteria and examples. Neither fixes a single target for every competitive game. Global parity can hide lopsided
pairings and a narrow set of viable openings. Simulations describe the modeled opposition and randomness.
Human playtests reveal discovery, reading difficulty, and frustration, while observational telemetry reflects
the people and strategies that stayed in the sample. Use agreement across these methods to prioritize changes.

## Common mistakes

- Tuning a unit in isolation from the maps, objectives, and combinations where its value appears.
- Calling a counter fair when it requires advance knowledge with no scouting or recovery.
- Combining skill cohorts or game versions into a single win rate.
- Allowing sandbagging by making a comeback reward more valuable than a defensible lead.
- Treating a win-rate change after a patch as sufficient evidence that more decisions became viable.

## When not to use it

Intentionally unequal story encounters can serve dread, comedy, or a power fantasy. Tune their readability and
escape paths to the scene's purpose. Competitive parity would give the wrong target for those encounters.

## Related

- [Interesting choices](../foundations/06-interesting-choices.md) — identify decisions a balance change should preserve.
- [Economy design](03-economy-design.md) — trace systemic costs and income.
- [Opponent AI design](06-opponent-ai-design.md) — separate opponent policy from game advantage.
- [Playtesting and metrics](../craft/06-playtesting-and-metrics.md) — triangulate observed play and telemetry.

## Sources

- Ian Schreiber and Brenda Romero, *Game Balance* (first edition, 2021), CRC Press — transitive and intransitive relations, curves, balance models, simulation, and analytics.
- David Sirlin, [*Balancing Multiplayer Games, Part 1: Definitions*](https://www.sirlin.net/articles/balancing-multiplayer-games-part-1-definitions) (2014) — meaningful and viable choices in competitive play.
- David Sirlin, [*Balancing Multiplayer Competitive Games*](https://media.gdcvault.com/gdc09/slides/GDC09_sirlin_balancing.pdf#page=1) (GDC, 2009) — competitive balance criteria and tuning.
