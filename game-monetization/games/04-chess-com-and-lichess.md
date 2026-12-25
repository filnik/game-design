# chess.com and Lichess

**Reviewed:** 2026-12-25 · **Earns through:** subscription and ads (chess.com), donations (Lichess) ·
**Who pays:** a few, on both

> One free game, two opposite businesses. chess.com caps learning tools and sells them back; Lichess gives every
> feature to everyone and asks for gifts. The first is far richer; the second reported a loss in 2025.

## Snapshot

| Item | chess.com | Lichess |
|---|---|---|
| Who | Company; investors General Atlantic (since 2022) and CVC (2026) | French non-profit association |
| Audience | Over 250 million members, 10 million daily active (CVC, June 2026) | 5.2 million games a day (costs sheet, undated) |
| Income | $150 million revenue (Adweek, 2026, year not stated) | €608,309 in donations (filed accounts, 2025) |
| Spending | Not published | €746,968 (filed accounts, 2025) |

**chess.com US prices before tax** (RecurDash, a third-party tracker, checked 3 December 2026):

| Tier | A month | A year | What it adds, per the help centre |
|---|---|---|---|
| Basic | $0 | $0 | 1 full Game Review and 3 puzzles a day, limited lessons |
| Gold | $6.99 | $49.99 | No ads, unlimited puzzles and lessons |
| Platinum | $10.99 | $79.99 | Unlimited Game Review |
| Diamond | $16.99 | $119.99 | Coach explanations on every move |

## Timeline

| Date | Event (source) |
|---|---|
| September 2022 | New plans: Gold no longer includes unlimited Game Review (chess.com) |
| December 2022 | chess.com buys Play Magnus Group, about US$80 million; its chess24 closes in January 2024 (Wikipedia) |
| July 2024 | Redesigned Game Review, limited for non-subscribers (Naavik) |
| June 2026 | CVC agrees to invest in chess.com; terms not disclosed (CVC) |

## How they earn

**chess.com.** Subscriptions brought about 88% and ads about 10% of revenue, with nearly 2 million paying
subscribers, over half of them on yearly Diamond (Adweek, attributed to co-founder Danny Rensch, whom it calls
chief executive; [PocketGamer.biz](https://www.pocketgamer.biz/cvc-capital-partners-invests-in-chesscom-to-support-global-growth/)
gives that title to Erik Allebest). Nearly
2 million of 250 million registered is under 1% (my arithmetic); registered accounts include inactive ones.
Sensor Tower estimates mobile in-app revenue at $58.8 million in 2025, without web sales, ads or China Android
(Naavik, 2026).

**Figures that disagree.** Allebest said on a podcast recorded in August 2026:
“I think this year we'll do a little over 200 million” (machine transcript). Adweek reports $150 million. One is a
forecast for 2026; the other has no stated year.

**Lichess.** Donors become Patrons and get an icon. The project's own text says: “No, because Lichess is entirely
free, forever, and for everyone. That's a promise.”

| Filed accounts, EUR | 2023 | 2024 | 2025 |
|---|---|---|---|
| Donations | 637,710 | 595,680 | 608,309 |
| Spending | 584,409 | 650,336 | 746,968 |
| Result | +53,301 | +15,038 | -103,545 |

The association's costs sheet, a yearly running budget, totals US$789,389: servers $64,824, the rest mostly people
(developers, moderators, content, operations), title-player arenas and payment fees. Its founder is paid as a
developer. So the bill of a free game at scale is mainly work, with servers under a tenth (my arithmetic).

## Design moves

- **Sell the learning, keep the play free.** Caps sit on review, puzzles and lessons, after the game that made the
  player want them. See [core loops](../../topics/game-design/systems/01-core-loops.md).
- **A daily cap instead of a lock.** One free review a day shows the value and meets it again tomorrow. See
  [monetization and live ops](../../topics/game-design/systems/08-monetization-and-live-ops.md).
- **Habit furniture:** daily puzzle, streaks, divisions, seasonal bots, widgets (Naavik).
- **A gift with a badge** (Lichess): status without advantage. See
  [meaningful gamification](../../topics/gamification/08-meaningful-gamification-and-critiques.md).

## What worked

| Point | Kind of evidence |
|---|---|
| A redesigned Game Review raised subscription purchases by 20% (2024) | Company officer, via Naavik |
| Donations alone run a very large service | Filed accounts, 2023 to 2025 |

## What backfired or drew criticism

- **A benefit moved up a tier.** chess.com's note reads: “On September 1 we changed our membership plans. Gold
  members no longer have unlimited access to game reviews.” Existing members kept price and features for the time
  being, and the company cited inflation, VAT and hosting costs.
- **Caps tighten and users notice.** A student columnist (December 2026) reports free puzzles going from five a day
  to three, and calls the paywall aggressive; forum users petition for free reviews. These show complaints exist,
  not how many left.
- **Buying a rival and closing it.** chess24 shut 13 months after the purchase (31 January 2024).
- **Donations did not follow costs.** Lichess's spending rose about 28% from 2023 to 2025 (my arithmetic) while
  gifts were flat or lower, ending in a 2025 deficit of €103,545.
- **Ethics.** Streaks and daily caps press for return visits ([dark
  patterns](../../topics/ethics/01-dark-patterns.md)). Children play, and chess.com runs ChessKid for under-13s
  ([minors](../../topics/ethics/04-minors-and-wellbeing.md)). Neither site sells paid chance.

## Effect on spread

- On both, playing a friend costs nothing; chess.com shows free users ads.
- On chess.com a minority funds the free play that keeps opponents available (inference).
- A free, complete alternative did not stop chess.com from growing (inference).

## Lessons to transfer

- **Charge for improvement, not for the match.** Does not transfer to a party game where nobody studies.
- **Expect under 1 payer per 100 sign-ups, and plan the volume.** Does not transfer as a rate: it mixes years of
  dead accounts, and your own funnel needs measuring.
- **Donations can keep a game running without enriching anyone.** Does not transfer to a small audience: Lichess
  has years of reputation and millions of daily games.

**What had to be true:** a game nobody owns, a huge audience and a skill players want to measure. See also
[Board Game Arena](02-board-game-arena.md) and [how earning affects spread](../04-spread-and-earn.md).

## Sources

- chess.com (primary): [premium plans](https://support.chess.com/en/articles/8562418),
  [Game Review announcement](https://www.chess.com/news/view/chesscom-releases-new-game-review),
  [price change 2022](https://www.chess.com/article/view/prices-changing). CVC (primary),
  [investment](https://www.cvc.com/media/news/2026/cvc-capital-partners-invests-in-chess/) (2026).
- Lichess (primary): filed accounts at the French official journal,
  [2025](https://www.journal-officiel.gouv.fr/telechargements/ASSOCIATIONS/DCA/PDF/2025/3112/830378717_31122025.pdf) and
  [2023](https://www.journal-officiel.gouv.fr/telechargements/ASSOCIATIONS/DCA/PDF/2023/3112/830378717_31122023.pdf);
  [costs sheet](https://docs.google.com/spreadsheets/d/1Si3PMUJGR9KrpE5lngSkHLJKJkb0ZuI4/preview);
  [Patron page text](https://raw.githubusercontent.com/lichess-org/lila/master/translation/source/patron.xml) in its source code.
- Secondary: [Adweek](https://www.adweek.com/media/chess-makes-new-advertising-gambit/) (2026),
  [No Priors machine transcript](https://www.audioscrape.com/podcast/no-priors-artificial-intelligence-technology-startups/episode/building-a-200m-bootstrapped-chess-empire-with-chesscom-ceo-erik-allebest-15200) (2026),
  [Naavik, Sensor Tower estimates](https://naavik.co/f2p-mobile/how-chess-com-100xd-mobile-revenue-in-10-years/) (2026),
  [RecurDash prices](https://recurdash.com/subscription-pricing/chess-com) (2026),
  Wikipedia [Chess.com](https://en.wikipedia.org/wiki/Chess.com) and [Chess24](https://en.wikipedia.org/wiki/Chess24).
- Complaints: [The Saratoga Falcon](https://saratogafalcon.org/37244/features/chess-com-is-a-decent-platform-tainted-by-corporate-greed/)
  (2026, student opinion),
  [forum petition](https://www.chess.com/forum/view/site-feedback/petition-give-free-game-review-for-free-players-121151224) (2025).
