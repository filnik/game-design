# Slay the Spire

**Reviewed:** 2026-12-20 · **Kind:** game · **Category:** roguelite deckbuilder

> Slay the Spire turns an uncertain deck and route into combat decisions the player can reason about. Mega Crit's
> balance process shows how to preserve distinct builds while using telemetry to investigate outliers.

## Snapshot

Mega Crit brought the premium single-player game out of Early Access on PC in 2019, according to its Steam listing.
It serves players who enjoy drafting a deck under constraints and learning from repeat runs.
As of December 2026, the sequel remained in Steam Early Access. Mega Crit's store page dates that launch to March 5,
2026 and lists online co-op alongside single-player.

## Design moves

**Expose enemy intent.** The combat interface previews an enemy's next action so the player can decide whether to
block, attack, or invest in a setup. If a heavy attack is coming, a hand of attacks has a different value than it
would on a turn when the enemy is preparing a buff. The deck draw and future encounters still produce
[uncertainty](../../topics/game-design/systems/05-randomness-and-uncertainty.md).

**Offer ingredients before the whole build.** A card may solve the next fight, enable a later interaction, or do
both. Relics can give cards a new use by rewarding a repeated action. Taking a card also changes later draws, so a
player can pass on a card that would dilute the deck. This connects
[interesting choices](../../topics/game-design/foundations/06-interesting-choices.md) to the
[core loop](../../topics/game-design/systems/01-core-loops.md).

**Make routing part of balance.** A stronger deck may justify a more dangerous route for better rewards, while a
fragile deck may need a safer path and a chance to recover. Evaluate rewards in the situations where players can
obtain and use them. A card's isolated damage or block value gives only part of its value to a run.

**Use difficulty tiers to segment feedback.** Ascension adds constraints for repeat players. A card that rescues
a beginner's shaky opening can be a poor long-term pick for a veteran. A useful balance target leaves room for
both use cases. See [balance](../../topics/game-design/systems/04-balance.md).

## What worked

In his 2019 GDC talk, Anthony Giovannetti described early testing with experienced Netrunner players, in-house
metrics collection, and later feedback through Discord and the Early Access community. He discussed Ascension as
a way to distinguish different levels of play and described a weekly Early Access update cadence. This is
practitioner evidence about the workflow.

The data helped the team decide what to inspect. A low pick rate can be a prompt to watch the reward screen with
players and ask how they judged the alternatives. Comparing feedback with play traces gives a designer several
plausible explanations to investigate before adjusting the card.

## What backfired or drew criticism

In a 2019 Ars Technica interview, Giovannetti recalled that early testers had too little information to judge
when their cards would come in handy. The intent display came out of that problem.

Giovannetti's 2019 slides explicitly caution against relying too heavily on metrics. A rare pick may be useful
only in a narrow build, and a card acquired late may appear in winning decks partly because those decks survived
long enough to see it. These are selection effects to look for in a draft system. An aggregate ranking cannot
isolate the contribution of the card.

A balance patch can also remove the payoff that made a build worth learning. Keep a test run for each intended
play style and check that its payoff survives numerical changes.

## Lessons to transfer

- **Games:** Log offers, picks, route, deck context, difficulty, and patch together. Inspect comparable offers
  before changing a weak-looking card, then replay its expected use cases. Use
  [playtesting and metrics](../../topics/game-design/craft/06-playtesting-and-metrics.md) to pair the trace with a
  question about the player's reasoning.
- **Games:** When previewing a threat, check whether a player can explain what they will give up to mitigate it.
  If they always choose block, give them a meaningful alternative or vary the threat.
- **Apps:** An expense-reporting tool can preview which policy check or approval a proposed edit will trigger
  before submission. The user can fix the report while the relevant information is in view.
- **Transfer limit:** Hidden future options make drafting interesting. For expense approvals, expose the governing
  rule and show how to resolve blockers so the user can complete the work.

## Sources

- Mega Crit, [Slay the Spire Steam listing](https://store.steampowered.com/app/646570/Slay_the_Spire/) (2019 release) — original game and deck, relic, and route systems.
- Anthony Giovannetti, [Metrics Driven Design and Balance, GDC](https://www.gdcvault.com/play/1025731) (2019) — developer talk about the balance process.
- Anthony Giovannetti, [GDC presentation slides](https://media.gdcvault.com/gdc2019/presentations/Giovannetti_Anthony_SlayTheSpire.pdf) (2019) — tools, Ascension, and limits of metrics.
- Mega Crit, [Slay the Spire 2 Steam listing](https://store.steampowered.com/app/2868840/Slay_the_Spire_2/) (2026) — Early Access and co-op, checked December 2026.
- Sam Machkovech, [Ars Technica interview with Anthony Giovannetti and Casey Yano](https://arstechnica.com/gaming/2019/05/video-slay-the-spire-is-a-friendly-game-of-death-but-it-was-hard-to-get-it-right/) (2019) — developer testimony on early feedback and enemy intents.
