# Complexity and content sets

**Reviewed:** 2026-12-21 · **Applies to:** games · **Level:** practice

> Treat complexity as a budget spread across a whole set of cards, units, items, or relics. Spend it where players
> who can use it will meet it. Read this before designing a large set, or when newcomers drown in one that veterans
> enjoy. Control what a new player meets in the first sessions, which can differ widely from the average item.

## The idea

Mark Rosewater, head designer of *Magic: The Gathering*, described the *New World Order* policy in 2011. New players
own mostly common cards, so his team limited complexity there and let higher rarities carry more. He separates three
kinds. The audit questions adapt his 2012 and 2014 columns. The symptoms and the fourth row, built on his remarks about
bookkeeping, are this file's.

| Kind | Audit question | Symptom in a playtest | Who feels it |
|---|---|---|---|
| Comprehension | Can a newcomer say what it does and why anyone would want it, after one reading? | Rereads, misplays, or asks what it is for | Newcomers most |
| Board | Does it change the value of several other things in play? | Long pauses, missed interactions | Newcomers most |
| Strategic | Is it easy to use and hard to use best? | Experts disagree about timing | Mostly invisible to newcomers |
| Upkeep | Must the player remember something the interface does not show? | Forgotten triggers, surprise outcomes | Everyone |

Strategic complexity is the cheap kind, because beginners rarely see it. Simpler text can push the load elsewhere:
Rosewater (2011) reports that clearer wording in one block left a tangled board.

A second tool describes why people play, which helps check who an item serves. Rosewater's **psychographics** (2025
version) are Timmy/Tammy, who wants to experience something, Johnny/Jenny, who wants to express something, and Spike,
who wants to prove something. Two separate scales cover taste: Vorthos for flavour, Mel for mechanical craft (2015). **These are a
practitioner's prompts for checking coverage. They are not a validated segmentation**, and he says few players fit one
profile. For researched models, see [Player motivation models](../../psychology/05-player-motivation-models.md).

## How to apply it

### 1. Replace rarity with exposure

List how items reach a player, ordered by how early and how often.

| Game | Exposure tiers, from most to least | What to watch |
|---|---|---|
| Run-based deckbuilder | Starter deck, initial pool, later unlocks, low-weight or boss rewards | Enemies and events also need reading. |
| Unit roster | Units in the first missions, early tech, late tech, optional units | A roster screen shows everything at once, so low frequency hides nothing. |
| Competitive roster | Your own pick, then everything opponents can pick | Playing a complex unit is a choice. Facing one is imposed. |

Riot (2020) rates *League of Legends* champions on mechanical demands, required knowledge, and the burden on others in
the match. It wants a range within each class and position, and sets a limit on the last kind.

### 2. Flag every item

Answer yes or no: **C** for comprehension, **B** for board, **U** for upkeep. One yes makes the item flagged. Note
strategic depth separately. Have someone outside the team explain each item after one reading. Remove U flags first,
with a counter, preview, or highlight. An engine resolves rules, but the player must still notice them.

### 3. Measure what newcomers meet

For each tier, multiply the items offered per run by the share of that tier's available items carrying a flag. Add the
tiers. The result counts offers, repeats included, so it can exceed the number of flagged items. This
adapts what *Magic* calls **as-fan**, the expected number of cards of a kind in one booster pack. It assumes equal odds
inside a tier; simulate the real generator if offers depend on class, build, or past picks.

Choose your own ceiling. Watch newcomers play the smallest pool, raise exposure, and stop where they can no longer
explain their choices. *Magic* allowed 20% of commons above its baseline (Rosewater, 2013), a figure tied to its packs
and audience.

### 4. Give each flagged item a verdict

The table extends Rosewater's rule for flagged commons (2012).

| Finding | Verdict |
|---|---|
| Flagged, and it teaches or pays off the main theme | Keep it in the early tier, inside the ceiling, with plain items around it |
| Flagged, on theme, over the ceiling | Move it to a later tier |
| Flagged only for wording or a hidden state | Rewrite it or fix the interface |
| Flagged and off theme | Move or cut it, however well liked |
| Plain, with no job in the set | Cut it |

Then audit the set. Count the named mechanics and the items that use each. Many mechanics on few items each cost more
than a few used widely. Mark which ones interact in play: simple mechanics can still form a web too tangled to track,
a risk Rosewater named in his 2025 review.

### 5. Build the skeleton before the items

This adapts the design skeleton Rosewater describes (2010, 2011).

1. State the theme and check that the early tier shows it. In Rosewater's words (2011): "If your theme is not at
   common, it's not your theme."
2. Create coded slots with tier, role, cost, theme job (enabler, payoff, none), flag allowance, and audience.
3. Fill the early tier first and playtest it alone, so later items cannot hide that it is dull.
4. Fill the hardest slots first: new mechanics, narrow requirements, and matched groups.
5. Park good ideas that fit no slot.
6. Protect the plain slots. Iteration tends to add text and exceptions, so recount flags after each round.

### 6. Write items that read simply and play deeply

Rosewater (2014) calls this **lenticular design**. This file condenses his rules into a four-step test for each early item:

1. **Surface value.** A newcomer can name a reason to use it now.
2. **No orphan clause.** Every sentence fits that reason or reads as a harmless bonus.
3. **Safe naive use.** Playing it the obvious way is reasonable. An item that seems to demand a special target gets
   held too long.
4. **Expert question.** Timing, order, or combination changes its value.

### 7. Decide on an item only one kind of player likes

Keep it if that group seeks it out, others can ignore it cheaply, and the set serves other groups elsewhere. Put it in
a low-exposure tier if it takes up an offer others needed. Rework it if everyone must face it. If it blends two
audiences with opposite wishes, split it into two items. Rosewater (2016) reports that, among rares, his team usually
prefers a card that splits opinion to one everybody rates as fine.

Tag each item with its main audience and look for empty cells by tier.

## Worked example

A hypothetical roguelite deckbuilder for PC and mobile has 80 cards, 31 of them flagged. A run offers 60 cards: 42
core, 15 wider, 3 rare. All numbers are invented design inputs.

| Tier | Before: flagged / available | Flagged met per run | First runs, after | Flagged met per run | All unlocked, after | Flagged met per run |
|---|---|---|---|---|---|---|
| Core | 8 / 40 | 8.4 | 4 / 40 | 4.2 | 4 / 40 | 4.2 |
| Wider | 15 / 30 | 7.5 | 4 / 15 | 4.0 | 19 / 30 | 9.5 |
| Rare | 8 / 10 | 2.4 | 2 / 4 | 1.5 | 8 / 10 | 2.4 |
| **Total** | **31 / 80** | **18.3** | **10 / 59** | **9.7** | **31 / 80** | **16.1** |

The team's ceiling for first runs is 10. It swaps four flagged core cards with four plain wider ones and holds 21
cards for later unlocks. No card is cut, yet first-run exposure falls by almost half. Veterans can skip the unlock
order.

The theme is sealed letters that pay off when held. The core skeleton has 40 slots: 12 attacks, 12 defences, 6 draw or
energy, 6 letter enablers, and 4 letter payoffs. The four flags go to two enablers and two payoffs.

- **Passes:** "Gain 6 block. At the end of this turn, if you played no attack, draw one extra card next turn." A newcomer
  blocks. An expert weighs the card against attacking. The screen shows the pending draw, so it carries no U flag.
- **Fails:** "Deal 5 damage. Remove one enemy buff." Newcomers may hold it for a buff. It moves to the wider tier and
  unlocks with an enemy that teaches buffs.
- **One audience:** a rare that doubles every letter and empties the hand. Combo builders love it and others skip it,
  so it stays rare.

In a hypothetical turn-based strategy game, the pool method fails because the whole roster is visible. The team orders
units by mission, starting with pikemen that stop cavalry. Engineers, who change the value of nearby tiles, arrive
later. The computer opponent cannot field them until the player has met them.

## Evidence and limits

- **Mostly one team's experience.** Rosewater presents the policy as an answer to falling player numbers and says it
  made sets better. He offers no controlled comparison, so other causes remain possible.
- **The policy moved.** In a one-line answer in June 2024, after Play Boosters changed the mix of cards per pack, he
  said parts of it survive while complexity at common rose a little. His December 2026 review describes a set that put
  its whole complexity allowance into one mechanic, which he says reads as complex and plays simply.
- **Simplicity may have a cost.** Jon Agley (2011) asked whether plain commons would be less memorable and hurt drafting,
  then argued that flavour and interactions between simple pieces could compensate. No source here measures such a cost.
- **Related research is indirect.** Cognitive load theory rates learning tasks by how many elements must be handled
  together, and expertise lowers that load (Chen, 2023). The parallel with board complexity is this file's.
- **The profiles are untested.** Varismaa's exploratory survey (2026, 360 respondents recruited through Discord) found
  five motives among card-game players: competitiveness, escapism, social, manipulation, and design. It did not test
  Rosewater's profiles or represent all players. This review found no peer-reviewed test of them.
- **The analogy breaks in places.** Roguelite players do not collect cards from random packs, repeated runs expose the
  whole pool, and unlocks can [dilute a reward pool](../genres/02-roguelikes-and-roguelites.md). Do not copy
  paid randomness to get tiers; see [Loot boxes and monetization law](../../ethics/03-loot-boxes-and-monetization-law.md).

## Common mistakes

- Counting words only, and missing a short item that changes the whole board.
- Averaging complexity over the full set when newcomers meet a small part of it.
- Citing *New New World Order* (2013) for hard limits such as a word cap. That column is an April Fools' joke.
- Treating complexity as power. A late, complex item need not be stronger; check [Balance](04-balance.md).
- Assigning real players to a profile, or using profiles to target offers.

## When not to use it

- The set is small enough to learn whole. Test each item directly.
- A dense system is the promise. Still remove upkeep and unclear wording.
- Players struggle with goals, controls, or rules. Start with [Onboarding](../craft/02-onboarding-and-tutorials.md).

## Related

- [Interesting choices](../foundations/06-interesting-choices.md) — check that depth comes from real decisions.
- [Flow and challenge](../../psychology/02-flow-and-challenge.md) — separate demand from difficulty.
- [Progression and pacing](02-progression-and-pacing.md) — time the unlocks that carry complexity.
- [Playtesting and metrics](../craft/06-playtesting-and-metrics.md) — set the ceiling from observed play.
- [Slay the Spire](../../../gallery/games/01-slay-the-spire.md) and [Dominion](../../../gallery/games/14-dominion.md) — compare reward pools and visible card sets.

## Sources

- Mark Rosewater, [*New World Order*](https://magic.wizards.com/en/news/making-magic/new-world-order-2011-12-05) (2011) — kinds of complexity, bookkeeping, and the policy at common.
- Mark Rosewater, [*Nuts & Bolts: Higher Rarities*](https://magic.wizards.com/en/news/making-magic/nuts-bolts-higher-rarities-2012-02-27) (2012) — review flags, focus, and as-fan.
- Mark Rosewater, [*Unanswered Questions: Theros*](https://web.archive.org/web/20150710061108/http://magic.wizards.com/en/articles/archive/making-magic/unanswered-questions-theros-2013-11-01) (2013, archived) — the 20% allowance.
- Mark Rosewater, [*New New World Order*](https://magic.wizards.com/en/news/making-magic/new-new-world-order-2013-03-29) (1 April 2013) — the joke column.
- Mark Rosewater, [*Lenticular Design*](https://magic.wizards.com/en/news/making-magic/lenticular-design-2014-03-31) (2014) — simple reading, deeper play.
- Mark Rosewater, [*Design Skeleton*](https://magic.wizards.com/en/news/making-magic/nuts-bolts-design-skeleton-2010-02-15) (2010) and [*Filling in the Design Skeleton*](https://magic.wizards.com/en/news/making-magic/nuts-bolts-filling-design-skeleton-2011-02-28) (2011) — slots and filling order.
- Mark Rosewater, [*Nuts & Bolts: Iteration*](https://magic.wizards.com/en/news/making-magic/nuts-bolts-iteration-2014-03-03) (2014) — complexity added by fixes.
- Mark Rosewater, [*Nuts & Bolts #15: Structural Support*](https://magic.wizards.com/en/news/making-magic/nuts-and-bolts-15-structural-support) (2023) — how many mechanics.
- Mark Rosewater, *Twenty Years, Twenty Lessons*, [part 2](https://magic.wizards.com/en/news/making-magic/twenty-years-twenty-lessons-part-2-2016-06-06) and [part 3](https://magic.wizards.com/en/news/making-magic/twenty-years-twenty-lessons-part-3-2016-06-13) (2016) — polarizing cards and intended audiences.
- Mark Rosewater, [*The Three Magic Psychographics*](https://magic.wizards.com/en/news/making-magic/the-three-magic-psychographics) (2025), [*Timmy, Johnny, and Spike*](https://magic.wizards.com/en/news/making-magic/timmy-johnny-and-spike-2013-12-03) (2002, reposted 2013), and [*Vorthos and Mel*](https://magic.wizards.com/en/news/making-magic/vorthos-and-mel-2015-08-31) (2015) — profiles and their limits.
- Mark Rosewater, [*What Are Play Boosters?*](https://magic.wizards.com/en/news/making-magic/what-are-play-boosters) (2023) and [answer on complexity at common](https://markrosewater.tumblr.com/post/754236275434864640) (June 2024) — what changed.
- Mark Rosewater, *State of Design* [2025](https://magic.wizards.com/en/news/making-magic/state-of-design-2025) and [2026, part 2](https://magic.wizards.com/en/news/making-magic/state-of-design-2026-part-2) — interacting mechanics and concentrated complexity.
- Riot Games, [*Quick Gameplay Thoughts: October 30*](https://www.leagueoflegends.com/en-us/news/dev/quick-gameplay-thoughts-october-30/) (2020) — champion complexity ratings.
- Vilma Varismaa, [*The Demographics and Motivations of Trading Card Game Players*](https://doi.org/10.26503/dl.v2026i3.2812) (DiGRA, 2026) — exploratory player survey.
- Ouhao Chen, [*Using Element Interactivity to Measure the Complexity of Learning Tasks*](https://blog.lboro.ac.uk/cmc/2023/07/05/using-element-interactivity-to-measure-the-complexity-of-learning-tasks/) (2023) — the author's summary of a co-authored paper.
- Jon Agley, [*New World Order and Complexity Creep*](https://articles.starcitygames.com/articles/new-world-order-and-complexity-creep/) (2011) — contemporary commentary (secondary).
