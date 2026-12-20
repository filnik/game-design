# Starbucks Rewards

**Reviewed:** 2026-12-20 · **Kind:** app · **Category:** retail loyalty

> Starbucks Rewards turns eligible purchases into Stars that members can spend on drinks, food, and discounts.
> The US redesign shows how earn rates, membership status, redemption caps, and expiry can change the value of the same balance.

## Snapshot

Starbucks dates the launch of My Starbucks Rewards to 2009 in its 2023 company timeline.
The redesigned free program launched on March 10, 2026, according to Starbucks' launch announcement.
Members can identify themselves in stores or order in the app, and can manage their accounts in the
app and on the web. The program supports repeat retail purchases. This case covers US consumer
rules at participating stores, as of December 2026, using Starbucks' published terms.

## Design moves

- **Earn Stars through purchases.** The Points Guy's pre-launch analysis (2026) describes the old
  US rate as 1 Star per eligible dollar on ordinary payments and 2 when paying with a registered
  Starbucks Card. The 2026 terms set base rates of 1, 1.2, and 1.7 Stars per eligible dollar for
  Green, Gold, and Reserve respectively, with digital reload bonuses of 10 Stars at $30 and
  25 Stars at $50 or more. The source of the acceleration shifted from payment method to status
  and qualifying reloads. See [economy design](../../topics/game-design/systems/03-economy-design.md).
- **Track status and spendable Stars.** The 2026 terms put new members at Green. Earning 500 Stars
  in the applicable 12-month period unlocks Gold. Reserve requires 2,500 new Stars in the 12 months
  after reaching Gold. Members must requalify to keep their status. Redeeming Stars does not reduce
  the status balance, and a reset of status progress leaves the redemption balance available.
  Higher status also extends the birthday reward window. See
  [progression and pacing](../../topics/game-design/systems/02-progression-and-pacing.md).
- **Set expiry by status.** The Points Guy's 2026 comparison describes a prior general expiry of
  six months. Under Starbucks' 2026 terms, Green Stars generally expire six months after the
  month of earning. A qualifying purchase, reward redemption, or digital reload of at least $30
  in the month before expiry extends the expiring Stars by one month. Gold and Reserve Stars stay
  valid while eligible status is maintained. See
  [behavioral economics for engagement](../../topics/psychology/04-behavioral-economics-for-engagement.md).

## What worked

These comparisons use available Star balances and eligible items at US stores that support
the listed tiers.

| Member and balance | Before the redesign | From the redesign |
| --- | --- | --- |
| Occasional member with a small balance | At 60 Stars, the member could use 25 for a drink customization or save for a brewed drink or bakery item at 100, per Axios (2023). | At 60 Stars, a Green member can take $2 off a qualifying item. An eligible brewed drink or bakery item still takes 100 Stars, now with a $6 pre-tax cap, per Starbucks' 2026 terms. |
| Frequent member saving for a handcrafted drink | At 200 Stars, the member could redeem a qualifying handcrafted drink in full, per Axios (2023). | At 200 Stars, a Gold or Reserve member can redeem a qualifying handcrafted drink up to $10 pre-tax and pay any difference, per Starbucks' 2026 terms. Green members have access to the same redemption tier. |

- **Rollout communication.** Starbucks announced the change in January 2026,
  published a member FAQ with rule examples and the updated terms, and said members would see
  their starting status in the app and by email on March 10, 2026. Its January announcement said
  initial status came from Stars earned in calendar year 2025 and existing spendable Stars carried
  over. The FAQ dated the next status-earning period from launch. These company materials
  document the published transition and how Starbucks said it would notify members.

## What backfired or drew criticism

- **A faster tier can earn less than the old payment route.** The Points Guy's January 2026
  analysis calculated that loading and spending $50 in qualifying purchases earned a Gold member
  85 Stars under the new rules, including the 25-Star reload bonus, compared with 100 on a
  registered Starbucks Card under the old rules. At that balance, the member could previously
  get a brewed drink or bakery item and would now qualify for the smaller discount, using the
  redemption thresholds reported by Axios (2023) and confirmed in Starbucks' 2026 terms.
- **Preserving a balance can still change its value.** The new discount helps a member with a
  small balance if their store supports it. A member who saved for a specific drink can owe a
  top-up under the cap, and a Green member's next visit can fall after their balance expires.
  The published rules establish these trade-offs. Their effects on redemption, retention, and
  margin remain uncertain.

## Lessons to transfer

- **Apps.** Replay purchase histories for infrequent and frequent members, with the old and new
  earn rates, store coverage, and time between visits. Show the first useful reward, the amount
  still owed at checkout, and what happens after a break. Measure rewards members actually use
  before expiry and out-of-pocket spending alongside repeat purchases. Use the
  [earn-and-burn procedure](../../topics/gamification/10-money-loyalty-and-financial-apps.md#design-an-earn-and-burn-loyalty-program)
  to model offer cost, breakage, and incremental margin.
- **Games.** When changing a token economy, show what existing balances buy before and after the
  change. Explain any status or expiry reset in the balance view and give players time to act on
  the old rules. See [monetization and live operations](../../topics/game-design/systems/08-monetization-and-live-ops.md).
- **Boundary.** A discount on a planned purchase can be useful. In savings, debt repayment, or
  other consequential workflows, avoid tying status or expiry relief to extra spending. Review
  the cost of declining and returning later with [ethical gamification](../../topics/ethics/02-ethical-gamification.md).

## Sources

- Starbucks, *Company Timeline* (2023). Launch of My Starbucks Rewards. [Company timeline](https://about.starbucks.com/uploads/2023/02/AboutUs-Company-Timeline-2.6.23.pdf#page=3)
- Starbucks, *Starbucks Unveils Reimagined Loyalty Program* (January 2026). Announcement, initial status, carryover, and notice channels. [Press release](https://about.starbucks.com/press/2026/starbucks-unveils-reimagined-loyalty-program-to-deliver-more-meaningful-value-personalization-and-engagement-to-members/)
- Starbucks, *Reimagined Starbucks Rewards Loyalty Program Launches with New Member Benefits* (March 2026). Launch and rollout. [Press release](https://about.starbucks.com/press/2026/reimagined-starbucks-rewards-loyalty-program-launches-with-new-member-benefits/)
- Starbucks, *Starbucks Rewards Refresh Adds New Member Perks*. Member FAQ for the 2026 change, consulted December 2026. [Member FAQ](https://about.starbucks.com/starbucks-rewards-faq/)
- Starbucks, *Starbucks Rewards Terms of Use* (effective March 10, 2026). US earn, status, expiry, and redemption rules, as of December 2026. [Program terms](https://www.starbucks.com/terms/rewards)
- Kelly Tyko, Axios, *Why Starbucks “Free” Drinks Will Now Cost More* (2023). Secondary reporting on the earlier redemption thresholds. [Article](https://www.axios.com/2023/02/07/starbucks-rewards-changes-inflation-free-drink)
- Summer Hull, The Points Guy, *Starbucks Rewards Program Changes: New Status Tiers, Perks and More* (January 2026). Secondary reporting and comparison of the old card earn rate with the new reload bonuses. [Article](https://thepointsguy.com/news/starbucks-rewards-introduces-elite-status-tiers)
