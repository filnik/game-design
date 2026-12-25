# Monetization and live operations

**Reviewed:** 2026-12-20 · **Applies to:** games · **Level:** practice

> Monetization defines what a player pays for and what the studio promises in return. Live operations manage
> recurring content, events, and the health of a released game. Choose both with the core experience, team
> capacity, and players' ability to understand and control spending in mind.

## The idea

Revenue models make different promises. Choose the offer and the work of sustaining it before attaching a
shop or a season calendar to a prototype. A live event can support a premium game. A free-to-play game can
run without seasons when its value comes from a stable set of repeatable experiences.

| Model | What the player buys or gives | Design and operating cost |
|---|---|---|
| Premium | An upfront purchase for a defined game | Explain scope and access. Maintain the supported product and budget for launch visibility. |
| Free-to-play with purchases | Free entry with optional permanent items, content, or consumables | Make the free path satisfying and the paid offer clear. Maintain purchasing, refund handling, and economy integrity. |
| Rewarded ads | An optional ad view in exchange for a disclosed benefit | Verify the opt-in and grant reliably. A reward with a large power effect can turn the ad into a perceived requirement. |
| Interstitial ads | Attention at an interruption, ideally after a natural break | Test interruption cost and frequency. Preserve state when an ad fails or the player closes it. |
| Subscription | Recurring payment for continued access or benefits | Sustain ongoing value and communicate renewal, cancellation, and what happens at expiry. |
| Battle pass | A reward track usually advanced during a fixed season, sometimes with a paid tier | Set expectations for time, missed progress, and what remains available after the season. Budget repeatable content. |
| DLC or expansion | A distinct content purchase, such as a substantial campaign or scenario pack | Make dependencies clear. Test saves and crossplay compatibility. Keep paid content divisions out of shared queues unless planned. |

An early lineage of the modern battle pass is Valve's *Dota 2* International Interactive Compendium (Valve,
2013). Its scope grew into the progression and rewards of a Battle Pass, documented by Valve's event page
(2016) and retrospective (2023). Valve's account also describes an operating trade-off when one big annual
event absorbed content that could have supported the game through the year.

**Pay-to-win** describes purchases that materially improve competitive outcomes. Test direct power and indirect
advantages such as accelerated roster access, paid attempts, or faster recovery in a contested mode. Compare
what paying and non-paying players can field at equivalent time and skill. Cosmetics can sell expression while
preserving competitive parity if their silhouettes, animations, and effects remain equally readable.

## How to apply it

1. **Define the payable value.** Write what the player receives, the complete price, whether access expires,
   and what they can do for free. Use the [proportion matrix](../../../playbook/01-proportion-matrix.md) to
   choose a scope the product and team can sustain.
2. **Walk through purchase and exit.** Test declined purchases, cancellations, refunds, and restores from
   the normal player flow. Preserve purchase state when the network drops. Use clear real-money prices when a
   currency intervenes. Apply the [ethical gamification](../../ethics/02-ethical-gamification.md) and
   [dark patterns](../../ethics/01-dark-patterns.md) checks to free play as well as checkout.
3. **Plan live content.** Give each event a purpose tied to play, such as a scenario with different constraints.
   For a season, define start and end, reward access, how a late player can participate, and what carries over.
   Document cadence, staffing, assets, communication, and support. Have a way to pause the event or roll back
   a faulty offer without losing correctly earned progress.
4. **Define KPIs before interpreting them.** Use unique accounts or another stable unit, one calendar and
   time zone, a qualifying activity, and explicit revenue scope. Choose the cohort, observation window,
   attribution rules, and the handling of refunds, taxes, and platform fees.
5. **Measure outcomes and costs.** Compare an event with eligible players in a control or comparable cohort
   when feasible. Watch core enjoyment and completion, financial concentration, complaints, and pressure to
   play or pay. Check whether event activity displaces normal play or moves forward a purchase that would
   have happened later.
6. **Prepare the end.** Define what remains playable, what happens to unspent balances, how paid entitlements
   are honored, and when players are told about a schedule change or end of support.

### Live operations metrics

| Measure | Definition and reading |
|---|---|
| DAU and MAU | Distinct qualifying active users per day and month, respectively. Pick a calendar or rolling monthly window. A DAU-to-MAU ratio needs an explicit day or average of daily values within that scope. |
| ARPDAU | Average revenue per daily active user. Divide the day's revenue by its active users. Split ads and purchases, label gross or net, and note the treatment of days with no qualifying users. |
| LTV | Observed value to date plus projected future value per user, using the acquisition cohort as the denominator. Specify horizon, channels, and whether value is revenue or contribution after costs. Keep observed and modeled portions visible. |
| Retention | Share of a starting cohort who return under a defined rule. Label exact-day return and return on or after a day separately. ironSource's 2020 Unity article gives day 1, 7, and 30 as common checkpoints. |

Run these alongside event participation and completion, return after the event, support incidents, purchase
refunds, and spend shares by percentile. LTV is sensitive to assumptions about churn and long-term spend.
Use ranges, compare to acquisition and servicing costs, and update the forecast with mature cohorts.

### Random virtual items and platform rules

Use the [paid-offer review in Loot boxes and monetization law](../../ethics/03-loot-boxes-and-monetization-law.md#how-to-apply-it)
for current market and store rules, price and odds disclosures, and guarantee checks. Use
[Randomness and uncertainty](05-randomness-and-uncertainty.md#how-to-apply-it) to test whether the preview describes
the resolver in the player's current state. At the business-model decision, compare repeat paid draws with direct
item choice and assess whether each offer can support the promised access, fair play and team capacity. Review
[age-appropriate access](../../ethics/04-minors-and-wellbeing.md) wherever minors can reach the offer.

## Worked example

A hypothetical turn-based historical strategy game for mobile can sell a premium base game with complete
campaigns and a priced expansion containing a distinct historical scenario. The base offers an offline
campaign and clear save support. Optional balance and accessibility patches plus a modest update schedule fit
a small team. Estimate whether the team can afford support and expansion work from actual sales and costs.
Evaluate campaign completion and reported value, with daily activity in context for a game players may finish.

For a free-to-play version, start with a complete playable scenario set and optional cosmetics or a clearly
priced solo campaign. Keep ranked modes on equal rules and include late participants in optional events.
If testing rewarded ads, choose a natural post-match break and disclose the reward before the player opts in.
Scope a small scenario rotation with a content budget and a way to finish later. Run retention and revenue
cohorts alongside fair-play support and purchase reports. If the team cannot staff economy tuning and player
support, the live model lacks a critical dependency regardless of projected acquisition.

The team wants an optional river-flood scenario to give players a different supply problem and a reason to
return to ordinary play afterward. Eligible accounts have unlocked supply scenarios on a supported build.
Enroll accounts on their first eligible session during the event window, including late arrivals. Randomly
assign access with a skippable home tile or holdout with the ordinary rotation. Log eligibility and assignment
for both groups. Record actual tile views, scenario starts and finishes, and the time left at first exposure.
Include assigned accounts who never saw the tile when estimating the effect of offering the event. Use
exposure and participation to diagnose where the offer lost players.

Compare event, ordinary, and total scenario turns during the same calendar dates. Inspect weekday and weekend
mix, holidays, concurrent updates, and how much event time each entry cohort had. For each entry cohort,
compare the share of assigned accounts that play an ordinary scenario turn in the week starting on the first
calendar day after closing, using the same time zone and dates for the holdout. Wait for the full window and run the
[experiment integrity checks](../craft/06-playtesting-and-metrics.md#run-experiments-when-traffic-and-design-allow).
With little traffic, compare earlier rotations matched on weekdays, progression, and time since entry. Add
short diaries or interviews about what the event displaced and why players returned. Treat the comparison
as observational because calendar events or player mix can still explain differences.

Set guardrails before opening. Give players a way to finish later and keep earned rewards. Exclude daily
attendance requirements, expiring purchases, and competitive advantages. Review late-entry completion,
reports of rushing or lost progress, and whether players can stop at an ordinary save point. Suppose event
participation grows while ordinary turns fall, return shows no clear improvement, and diaries describe rushing
to finish while the tile is up. **Revise** the rotation by explicitly offering an archive and moving the tile
away from the continue button, then retest. **Keep** it if players value the scenario, post-event return meets
the agreed target, and guardrails hold. **Stop** it if players lose earned progress or feel pushed to pay, or if
the revised rotation offers no lasting value and still displaces ordinary play. Preserve valid progress when pausing.

## Evidence and limits

Close and colleagues (2021) pooled self-reports from 7,771 loot-box purchasers in a peer-reviewed study. In that
sample, nearly a third of all reported spending came from the highest-spending 2%. Participants who reported
spending more than US$100 a month made up about 5% of the sample and reported more than half of total spending.
Higher spending was associated with higher problem gambling scores. The study design does not establish causality.
Use this evidence to inspect spend concentration and player harm in your own model, with the revenue source
and population explicit. Valve's retrospective is a company account of production and delivery trade-offs.
The KPI definitions describe business observations whose changes need a credible comparison to interpret.
Long and colleagues' GDC session gives practitioner examples of diaries, analytics, and other retention
research. Diaries can explain a decision to return or skip an event, while a valid experiment is needed to
estimate the effect of the offer with the design above.

## Common mistakes

- Budgeting a season's reward art and forgetting support, tuning, and incident response.
- Calling purchases cosmetic when they affect readability or access to viable strategies.
- Attributing a revenue or retention spike to a live event without checking seasonality and cohort mix.
- Measuring only averages when spending or reward completion clusters in a small group.
- Freezing odds disclosure in store copy while the live offer or purchase counter changes.

## When not to use it

Skip seasons, ads, or subscriptions when the game has a finite promise or the team cannot reliably support
the cadence. A complete paid game can deliver its value through campaigns and occasional updates.

## Related

- [Economy design](03-economy-design.md) — reconcile currencies, grants, sinks, and refunds.
- [Progression and pacing](02-progression-and-pacing.md) — check how seasons change rewards, resets, and catch-up.
- [Dark patterns](../../ethics/01-dark-patterns.md) — audit price obfuscation and interruption.
- [Ethical gamification](../../ethics/02-ethical-gamification.md) — review exit, control, and informed choice.
- [Loot boxes and monetization law](../../ethics/03-loot-boxes-and-monetization-law.md) — verify jurisdiction-specific rules.
- [Minors and wellbeing](../../ethics/04-minors-and-wellbeing.md) — account for age and purchase vulnerability.
- [How games earn](../../../game-monetization/01-how-games-earn.md) — 12 dated cases with their figures.
- [Monetization playbook](../../../game-monetization/02-playbook.md) — choose a payer, price and test in a small game.

## Sources

- Google AdMob, [*Set Up Google Mobile Ads Unity Plugin*](https://developers.google.com/admob/unity/quick-start) (documentation reviewed 2026) — rewarded and interstitial ad formats.
- Valve, [*The International Interactive Compendium*](https://www.dota2.com/international2013/compendium/?l=english) (2013) — original event companion.
- Valve, [*The International Battle Pass*](https://www.dota2.com/international2016/battlepass?l=english) (2016) — documented progression and rewards.
- Valve, [*Learning from the Past, Looking to the Future*](https://store.steampowered.com/news/posts/?appids=570&enddate=1687471147) (2023) — first-party account of the Compendium's evolution and production trade-offs.
- James Close et al., [*Secondary Analysis of Loot Box Data: Are High-Spending “Whales” Wealthy Gamers or Problem Gamblers?*](https://wlv.openrepository.com/bitstream/2436/623924/3/Close_et_al_Secondary_analysis_of_loot_box_data_2021.pdf#page=4), *Addictive Behaviors* (2021), DOI 10.1016/j.addbeh.2021.106851 — self-reported spending concentration and gambling association.
- ironSource content team, [*Mobile Game KPIs, Analytics & Metrics Every Developer Should Be Paying Attention To*](https://unity.com/blog/mobile-game-kpis-analytics-and-metrics) (2020) — retention, active users, ARPDAU, and LTV.
- Unity, [*Analytics Dashboards*](https://docs.unity.com/en-us/analytics/dashboards/dashboards) (documentation reviewed 2026) — operational metric definitions.
- Sebastian Long, Sarah Romoslawski, Alexander Kohorst, Molly Sirota, and Jennifer Torson, [*Research Methods to Improve Live Game Retention, D1 to D100*](https://gdcvault.com/play/1026091/Research-Methods-to-Improve-Live) (GDC, 2019, session overview) — practitioner use of diaries, analytics, surveys, and playtests for retention research.
