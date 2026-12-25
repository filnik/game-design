# Playbook: earn from a small game without losing its players

**Reviewed:** 2026-12-25 · **For:** a solo developer or small team with little money · **Level:** practice

> Start from the income you need, choose who pays, write down what stays free, test with one real sale and set the
> point where you stop. Most small games earn little; this procedure finds that out early and keeps the players'
> trust if the model has to change. Background: [how games earn](01-how-games-earn.md) and
> [spread and earn](04-spread-and-earn.md).

## 0. Work out the income you need

1. Write the monthly sum the team must take home, before income tax, plus servers, services and contractors
   ([Birkett](experts/06-jake-birkett.md) puts his own pay in the cost of each game).
2. Divide by what one sale leaves ([step 4](#4-set-the-price-and-see-what-is-left)). The result is sales a month.
3. Divide by the share who buy, which you do not know yet. Try two or three values and see how many players each needs.
4. Set the budget from the chance of success, not from the hope. [Cook](experts/08-daniel-cook.md) takes target revenue
   times its chance, and asks a success to earn five to ten times its cost to pay for the failures (2015).

**Output:** one line: *we need ___ a month, which is ___ sales and about ___ players.* If the last number is far out
of reach, treat the game as side income, cut the scope or change who pays. Do this before building anything.

## 1. Find what is worth paying for

- Ask what players already do that a paid thing would serve: gather friends, keep a record, show who they are, play more
  content, improve. [Cook's](experts/08-daniel-cook.md) group report on cozy games advises selling to needs players
  already have.
- Check the game keeps people first: a returning group, a second session. A shop cannot repair a
  [core loop](../topics/game-design/systems/01-core-loops.md) ([Luton](experts/02-will-luton.md): without people who
  come back, nobody spends again).
- Ask five returning players what they would miss, and what they would gladly pay for. Their answers are leads, not
  sales.
- Apply [Lovell's](experts/01-nicholas-lovell.md) test to each offer: would a buyer who saw the total a month later be
  glad?

**Output:** up to three offers, each with the player and the moment it serves.

## 2. Choose who pays

| Who pays | Choose it when | Check before | Cases |
|---|---|---|---|
| Every player | The game is played alone or the buyer can judge it from a video or demo | Copies of a simple game; a free first taste | [Threes](games/09-threes-and-2048.md), [Vampire Survivors](games/08-vampire-survivors.md) on PC |
| The host | Sessions have an organiser, and guests can join in seconds | Who organises, how often, and how a guest becomes a host | [Jackbox](games/01-jackbox-party-packs.md), [Board Game Arena](games/02-board-game-arena.md) |
| The fan | The game is whole for free and has depth some players chase | You have many players, or fans who return for months | [chess.com](games/04-chess-com-and-lichess.md), [Wordle](games/11-wordle.md) |
| The advertiser | Very many short sessions with natural breaks | Children, consent, ad content, and [income per player](01-how-games-earn.md#money-per-player-where-it-can-be-said) | [Crossy Road](games/10-crossy-road.md), [Ludo King](games/05-ludo-king.md) |
| The donor | A loyal community, low costs, years ahead | A gift with a perk counts as a sale ([rules](03-channels-fees-and-rules.md#6-support-without-selling)) | [Lichess](games/04-chess-com-and-lichess.md), [Dwarf Fortress](games/12-dwarf-fortress.md) |
| A sponsor or platform | Somebody already has the audience or a reason to show your game | Exclusivity, link bans, what your players will accept | No case measured; [portals](03-channels-fees-and-rules.md#4-web-game-portals), [grants and sponsors](03-channels-fees-and-rules.md#7-grants-licences-and-sponsors) |

Pick one payer first. Add a second only when the first is measured.

**Output:** *___ pays ___ for ___, at the moment they ___.*

## 3. Decide what stays free for ever

Write a short list and publish it: joining a friend, the daily or basic game, what players have already made, saves
and history, and whatever you shared as a link. State any limit and date on the rest.
[Board Game Arena](games/02-board-game-arena.md) answered price complaints by saying the old rate was never meant to
last; say that before it matters. Anything free that might become paid should be called free *for now*, with a date.

**Output:** a public page of five lines at most.

## 4. Set the price and see what is left

1. Show the total price with tax, in money, before the order. No invented currency for a single purchase.
2. Subtract VAT and the channel's fee with the [fee table](03-channels-fees-and-rules.md#what-is-left-of-a-small-price).
   On a €4 price, at an illustrative 20% VAT, a card payment on your own site leaves about €3.02 and a 15% app store
   about €2.83, before income tax (December 2026).
3. Note the fixed fee: it takes a large share of a very small price.
4. Check store rules before promising that an unlock bought on the web works in the app
   ([rules](03-channels-fees-and-rules.md#2-app-stores)), and the EU rules on withdrawal.
5. Ask an accountant how your country treats the income, tips included.

[Birkett](experts/06-jake-birkett.md) raises discounts from shallow to deep, because deep ones are hard to take back
(Steam, 2019). Do not invent an original price to discount from.

**Output:** a table: price, tax, fee, left, sales needed for step 0.

## 5. Test before you build a shop

The aim is one real payment from a player who is not a friend of the team, before shops, currencies or catalogues.

| Test | What it shows | Weakness |
|---|---|---|
| One paid item with a hosted checkout or a store price | Whether anyone pays, and at what step they leave | Needs a merchant, consumer rules and a way to restore the purchase |
| Pay what you want on a page such as itch.io | That some value it enough to pay | Not a price |
| A paid page with wishlists, for a PC game | Interest before release | A wishlist is not a sale |
| A list headed *not on sale yet, tell me when* | Some interest | The weakest; say plainly that nothing can be bought |

Do not fake a purchase or charge for what does not exist without saying so. Decide before the test how many offers
you will make and what result means go.

**Output:** offers shown, sales, price, and the players' reasons for saying no.

## 6. Measure

Count each cohort by the month it joined, not all players on one day.
[Kumar's](experts/10-vineet-kumar.md) storage-service study found that payers take weeks or months.

| Measure | Why |
|---|---|
| Buyers ÷ players of the cohort | The rate step 0 guessed |
| Money left per player, gross and net apart | What one more arrival is worth |
| Refunds, cancellations, payment complaints | Buyers who felt misled |
| Share of revenue from the top 1% and 10% | Dependence on a few, and possible harm ([Zendle](experts/09-david-zendle.md)) |
| `v` and invited players who start playing, before and after | What the offer does to spread ([definition](../viral-games/02-playbook.md#7-measure-honestly)) |
| Cost per player and support hours | What a free crowd costs |

Test a change on a random half when there is enough traffic. With a few hundred players, one sale more or less decides
the rate, so write it as unknown. Arithmetic for scale: if 4% would truly buy, 25 offers bring no sale about one time
in three; 100 offers bring none about one time in fifty.

**Output:** one page a month, with the same rows.

## 7. Change a model without breaking trust

1. **Add beside what is free.** An archive, a new set, an easier paid edition
   ([Dwarf Fortress](games/12-dwarf-fortress.md), [Wordle](games/11-wordle.md)).
2. **Leave buyers what they bought,** and let existing subscribers keep their price for a stated time.
   [chess.com](games/04-chess-com-and-lichess.md) kept it for the time being;
   [GeoGuessr](games/03-geoguessr.md) applied a new price at the next billing date.
3. **Announce before, with the reason and the date.** Never let a paywall be discovered in play.
4. **Treat a new platform as a new launch.** GeoGuessr's Steam version drew very poor reviews at launch.
5. **Carry over streaks, saves and names** across any move or sale.
6. **Have a way back.** Write what would make you reverse the change, and say what happens to money already paid.

**Output:** the announcement, written before the change is built.

## 8. Stop rule

Write it before the first sale: a date, a sum spent and a result. For example: *after ___ offers or on ___, if fewer
than ___ bought, we remove the shop, keep the game online while it costs under ___ a month, and stop.* Size the number
of offers so that zero sales would mean something (step 6). When income covers costs but not the team's pay, decide on
purpose whether it is a side project; do not drift. Do not let costs follow a launch month: [Dwarf
Fortress](games/12-dwarf-fortress.md)'s second payment was about a seventh of the first (maker, 2023).

## Ethics gate

Drop the idea, do not soften it, when any answer is yes:

- Does money buy chance, directly or through a currency?
- Does it buy an advantage over another player?
- Is a wait, a limit or a loss put into play in order to sell the way out?
- Does a friend's disappointment, safety or progress do the selling?
- Is the real price hidden, or shown after the player has committed?
- Is the countdown, the discount or the scarcity invented?
- Is leaving or cancelling harder than joining or paying?
- Can a child pay without an adult, meet an unfit ad or be tracked without the protections the law requires?
- Would you be unwilling to show a buyer what they spent this year?

See [dark patterns](../topics/ethics/01-dark-patterns.md),
[ethical gamification](../topics/ethics/02-ethical-gamification.md),
[loot boxes and law](../topics/ethics/03-loot-boxes-and-monetization-law.md) and
[minors and wellbeing](../topics/ethics/04-minors-and-wellbeing.md). This gate is not legal advice.

## Worked example: a hypothetical cozy farming game

The shared farming and crafting game, here in a browser, with up to four friends on one farm from a link, made by two
people. No figures below are real; the arithmetic uses the assumptions of
[the worked calculation](04-spread-and-earn.md#worked-calculation-an-example-not-a-benchmark).

| Step | Decision |
|---|---|
| Need | €1,000 a month from sales: at €6.02 left per €8 sale, about 170 sales a month. At 4% of hosts and one host in four players, about 17,000 new players a month, before running costs |
| Reality | The team can reach a few hundred by hand. The plan is side income, and the budget is cut to match |
| Worth paying for | Testers return with the same friends and argue about how the farm looks. Offer: a season set of crops and buildings |
| Who pays | The farm's owner. Everyone on that farm plays with the set |
| Free for ever | Joining a farm, one whole season, everything a player has already grown |
| Price | €8 once, shown with tax; no subscription and no currency |
| Test | One set sold through a merchant of record to the first 100 owners who finish a season |
| Measure | Owners who buy, refunds, guests who later open a farm of their own, before and after the offer |
| Change | A second set sold beside the first; the free season stays |
| Stop | 100 offers with fewer than 2 sales: remove the offer, keep the game online if it costs little |
| Ethics | No timers on crops that wither, no paid chance; a child-safe way to join |

What this does not decide is whether owners will buy a second set, on which most of the income would depend.

## Checklist

| # | Item |
|---|---|
| MO-01 | The monthly income needed is written, with the team's pay and running costs |
| MO-02 | The players needed are computed with two or three buying rates |
| MO-03 | Each offer names the player, the moment and the need it serves |
| MO-04 | One payer is chosen, and why |
| MO-05 | What stays free for ever is public |
| MO-06 | An invited player reaches the first play without paying |
| MO-07 | Every price is shown in money with tax, before the order |
| MO-08 | The amount left per sale after tax and fees is written |
| MO-09 | Store, consumer, VAT and age rules for each market were read at the source |
| MO-10 | A real sale was tested before a shop or currency was built |
| MO-11 | Buyers are counted by cohort, with refunds and complaints |
| MO-12 | Revenue share of the top 1% and 10% is known once there are enough buyers |
| MO-13 | Invitations and `v` are read before and after each change to the offer |
| MO-14 | The cost of a free crowd and the limit that protects it are written |
| MO-15 | A change of model adds rather than removes, and is announced in advance |
| MO-16 | Every answer in the ethics gate is no |
| MO-17 | A stop rule with a date, a sum and a result exists before the first sale |

MO numbers are stable, like the VG, GAM and GD numbers: add new items at the end and never renumber.

## When not to use it

- The game does not yet keep testers: fix that first.
- The product is an application that people must use, or a service sold to companies: start from the
  [proportion matrix](../playbook/01-proportion-matrix.md) and [gamification](../playbook/02-gamify-procedure.md).
- The audience is mainly children: start from the ethics files.

## Related

- [Spread playbook](../viral-games/02-playbook.md) — finding the players first, with the VG checklist.
- [Monetization and live ops](../topics/game-design/systems/08-monetization-and-live-ops.md) — models, seasons and
  metric definitions.
- [Economy design](../topics/game-design/systems/03-economy-design.md) — if a currency is unavoidable.
- [Indie production and release](../topics/game-design/craft/09-indie-production-and-release.md) — price and store.

## Sources

The advice and figures come from the linked case, expert and channel files, which list the sources opened in December
2026. The order of the steps, the table of payers, the offer counts, the ethics gate, the checklist and the worked
example are this file's own synthesis; they have not been tested as a whole.
