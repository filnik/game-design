# Randomness and uncertainty

**Reviewed:** 2026-12-20 · **Applies to:** games · **Level:** advanced

> Uncertainty gives players something to anticipate, investigate, or manage. Random draws are one way to create it.
> Use this distinction when an outcome needs tension but players still need to understand and influence their odds.
> Decide what players can learn and what they can do about it before choosing the randomizer.

## The idea

Greg Costikyan's *Uncertainty in Games* (first edition, 2013) describes several sources of uncertainty, including
randomness, hidden information, opponent behavior, and the player's ability to execute. A deterministic game
can stay uncertain when an opponent has private intentions or the consequences of a move are hard to calculate.

Keith Burgun's *Randomness and Game Design* (2014) and Geoffrey Engelstein and Isaac Shalev's *Building Blocks of
Tabletop Game Design* (first edition, 2019) distinguish the timing of randomness relative to a decision.

| Timing | How it works | Example and design implication |
|---|---|---|
| Input randomness | The random result is available before a player commits to the decision at issue. | Reveal the weather before orders. Players can choose which route to take and must be able to act on the alternatives. |
| Output randomness | The random result resolves part of an already committed action. | Roll for casualties after an attack is ordered. Give players ways to judge the stakes, insure against losses, or recover. |
| A sequence of both | One choice's uncertain result becomes the next choice's information. | A missed shot is output for the attack and input for the retreat or reinforcement decision. |

Burgun (2014) argues against using output randomness in strategy games. Treat that as a design position.
The distinction is about the window for action. A random starting map can decide too much if its opening
affords little response. An uncertain combat result can reward judgment when a player can choose exposure,
diversify risks, or plan for a setback. Compare skill and luck at the scale of a turn, a full match, and a
series of matches. Repeated decisions give skill more opportunities to matter when early outcomes leave room
for recovery. They amplify luck when an early roll decides access to later choices.

### Displayed odds and streaks

In his GDC keynote (2010), Sid Meier described players' reactions to losing favorable fights in
*Civilization Revolution*. He reported that different presentations of the same ratio could feel different
and that long-odds results could surprise players in ways that affected trust. These are development
observations. Use them to motivate comprehension tests for your own presentation.

| Method | What it changes | Trade-off |
|---|---|---|
| Hidden adjustment of displayed odds | Resolves a stated chance using a different underlying rule, such as a curve that favors attacks rated as likely. | Can change the frequency of surprises and mislead a player using the display to compare risk. If the interface says probability, show the effective chance. |
| True Hit in some *Fire Emblem* entries | Community analysis from Serenes Forest (undated) documents averaging two rolls before comparing with the Hit rating, making high Hit ratings more reliable and low ones less reliable relative to the displayed value. | A rating can diverge from frequency. Scope the example to entries using that rule. |
| Pseudo-random distribution in *Dota 2* | Valve's 2016 patch notes document use for Essence Aura. Diplograph's community analysis (undated) describes how repeated eligible failures raise the chance and a success resets it. | Long streaks of successes or failures become less common. The next chance depends on history. Define where history carries and how players can see or influence it. |
| Bad-luck protection | Increases the chance or guarantees an outcome after eligible failures. Blizzard's *Hearthstone* announcement (2017) promised a Legendary within the first 10 packs of a new set. | Define how attempts count, when they reset, and whether protection carries across offers. Surface the guarantee and its conditions before a commitment. |

The *Dota 2* term describes a distribution rule for particular effects. A computer can also use a pseudorandom
number generator for independent draws. Track whether the effective probability is per attempt, conditional
on a streak, or a long-run frequency. Document which one the label means.

## How to apply it

1. **Name what should remain uncertain.** Decide whether the desired experience is adaptation, suspense,
   bluffing, or execution. Mark where the player gains information, chooses, and can respond again.
2. **Allocate the risk.** List who can reduce it through scouting, positioning, loadout, or a fallback plan.
   Identify the worst routinely reachable outcome and whether it leaves a meaningful decision. Reduce the
   stakes of output randomness when the entire plan otherwise rests on one roll.
3. **Build the forecast from the resolver.** Share the combat evaluator or its underlying rules with the
   preview. Compute branch probabilities and damage bounds under the actual conditional rules. Include miss,
   critical, retaliation, destruction, retreat, and other outcomes where relevant. If exact evaluation is too
   expensive, label the approximation and validate it against sampled resolutions.
4. **Show outcomes in the order players need them.** Lead with likely impact and costs on both sides.
   Show branches that change the decision, especially the probability of losing a unit. Distinguish damage
   conditional on a hit from overall damage including a miss. Label ranges, guaranteed effects, and assumptions.
   If a hidden reserve can intervene, show the uncertainty compatible with the scouting rules.
5. **Calibrate and test.** Compare predicted frequency bands with observed results. Replay extreme outcomes
   under logged seeds, including forecasts near guaranteed hit, capped damage, and a triggered protection.
   Ask testers to explain the chance of failure and name their fallback before they commit.
6. **Expose history when it matters.** A visible protection counter or a clear guarantee lets players reason
   about dependent draws. For purchases, check the applicable [platform and legal rules](../../ethics/03-loot-boxes-and-monetization-law.md)
   separately and keep the disclosures current with the offer.

## Worked example

A hypothetical turn-based historical strategy game for mobile gives a player a choice between attacking a
bridgehead now or taking a detour to establish a supply line. The advance forecast shows the hit probability,
defender damage if the attack connects, risk of losing the attacking unit, and potential counterattack.
Counterattack depends on the defender surviving, so the two risks share a branch. The detour shows the likely
delay and a better retreat path with reduced exposure.

The prototype includes a basic view and an expandable breakdown of terrain, fatigue, and relevant unit
effects. When scouting is incomplete, the forecast identifies what assumption can change, such as the enemy
holding reserves beyond the hill. Reveal the possible reinforcements through scouting early enough to affect
the decision. Track whether players choose the risky advance to make a deadline and whether a failed push
still leaves them a defensible choice next turn. Add a visible fallback and verify that the forecast reflects any odds adjustment.

## Evidence and limits

Costikyan offers a critical taxonomy. Burgun and Engelstein and Shalev provide design vocabulary and
practitioner analysis. Meier's account explains issues observed in a specific project. The mechanics cited
above show how draws can be shaped. They do not measure how much a forecast misleads or what players prefer
in another game. Frequency checks establish calibration under the modeled state. Observed play reveals if
people read the forecast and use it to make decisions.

## Common mistakes

- Using a single average damage value when defeat depends on the worst branch.
- Showing a long-run proc rate as the current chance when failed trials change the next draw.
- Changing the roll rule while maintaining a separate forecast that drifts out of sync.
- Letting a player reroll freely where commitment is supposed to carry risk.
- Extrapolating the behind-the-scenes rule of one game version to an entire series.

## When not to use it

Prefer deterministic resolution when the intended appeal is deduction or a reliable tactical plan. Keep
uncertainty in the puzzle's initial state or the opponent's behavior if that serves the experience.

## Related

- [Interesting choices](../foundations/06-interesting-choices.md) — check what a player can decide before and after the roll.
- [Balance](04-balance.md) — simulate outcomes and test whether a lead remains reversible.
- [Opponent AI design](06-opponent-ai-design.md) — use telegraphing to move information before a decision.
- [Reinforcement and variable rewards](../../psychology/03-reinforcement-and-variable-rewards.md) — assess pressure from repeated random rewards.

## Sources

- Keith Burgun, [*Randomness and Game Design*](https://www.gamedeveloper.com/design/randomness-and-game-design) (2014) — timing of randomness and the critique of output randomness.
- Geoffrey Engelstein and Isaac Shalev, *Building Blocks of Tabletop Game Design: An Encyclopedia of Mechanisms* (first edition, 2019), CRC Press — uncertainty mechanisms in tabletop games.
- Greg Costikyan, [*Uncertainty in Games*](https://mitpress.mit.edu/9780262018968/uncertainty-in-games/) (first edition, 2013), MIT Press — different sources of uncertainty.
- Sid Meier, [*The Psychology of Game Design (Everything You Know Is Wrong)*](https://gdcvault.com/play/1012186) (GDC, 2010) — practitioner observations on players' perception of odds.
- Serenes Forest, [*True Hit*](https://serenesforest.net/general/true-hit/) (undated, reviewed 2026, secondary) — the double-roll rule reported for some *Fire Emblem* entries.
- Valve, [*Dota 2 Update — May 7th 2016*](https://store.steampowered.com/oldnews/21776) (2016) — documented adoption of pseudo-random distribution for Essence Aura.
- Diplograph, [*The Dota 2 Pseudo-Random Distribution Creates Semi-Consistent Effects*](https://diplograph.net/notes/games/randomness/dota-2-prd) (undated, reviewed 2026, secondary) — conditional chances and reset behavior.
- Blizzard Entertainment, [*Hearthstone Update: Upcoming Card Pack Changes*](https://hearthstone.blizzard.com/en-gb/news/20852959/hearthstone-update-upcoming-card-pack-changes-6-22-2017) (2017) — historical Legendary guarantee.
