# Dark patterns in games and apps

**Reviewed:** 2026-12-20 · **Applies to:** both · **Level:** practice

> Use a dark-pattern audit when an interface or game rule steers users toward spending, sharing data, or returning on a schedule. Follow the whole decision, from the first prompt to refusal, exit, or recovery. A design can undermine choice through the rules of play as well as through the screen that presents them.

## The idea

Harry Brignull coined *dark patterns* in 2010 and collected examples of deceptive interfaces. His project now runs at [deceptive.design](https://deceptive.design/about-us/). The term gives designers a way to ask who benefits when a user misunderstands a consequence or finds their preferred option hard to take. [FTC staff report (2022)](https://www.ftc.gov/system/files/ftc_gov/pdf/P214800%20Dark%20Patterns%20Report%209.14.2022%20-%20FINAL.pdf?date=2024-04-30#page=2)

Zagal, Björk and Lewis (2013) described patterns in games by what the player gives up. Temporal patterns extract time through repetition or obligations to return on schedule. Monetary patterns push spending, for example by creating friction that payment removes. Social-capital patterns exploit relationships or status, for example by tying progress to recruitment or making players feel responsible for other people's losses. A single mechanic can impose several of these costs. [Zagal et al. (2013)](https://ri.diva-portal.org/smash/get/diva2%3A1043332/FULLTEXT01.pdf#page=1)

Gray et al. (2018) organize interface strategies into nagging, obstruction, sneaking, interface interference, and forced action. Look for repeated requests, barriers to a user's chosen action, obscured consequences, presentation that steers attention, and an unrelated requirement attached to the task. Mathur et al. (2019) used an automated crawl with human review to document patterns on shopping sites, including urgency, scarcity, and misleading social proof. Use the game categories to describe the cost and the interface categories to pinpoint how the design produces it. [Gray et al. (2018)](https://classes.cs.uchicago.edu/archive/2020/fall/33231-1/readings/2018_Grayetal_CHI_DarkPatternsUXDesign#page=1) · [Mathur et al. (2019)](https://bpb-us-w2.wpmucdn.com/voices.uchicago.edu/dist/1/2826/files/2020/12/mathurdarkpatters.pdf#page=1)

### Patterns to look for

| Pattern | What to inspect | What to change |
| --- | --- | --- |
| Confirmshaming | The decline label attaches guilt or failure to a reasonable preference. | Label the action neutrally and make its consequence clear. |
| Nagging | A dismissed prompt returns without new information or a new user request. | Remember refusal. Make reminder timing and frequency user-controlled. |
| Fake scarcity | A countdown restarts or stock and demand claims lack a verifiable basis. | Remove unsupported claims. Show the real terms of any deadline and what happens afterward. |
| Grinding that pushes purchases | The free route repeats low-value tasks while the shop sells relief from the delay. | Playtest the unpaid route as shipped. Progress through meaningful play and price optional goods directly. |
| Energy systems | Running out interrupts a natural session and the interruption funnels players into paid refills. | End at sensible stopping points. Give players useful, free options when energy runs out. |
| Playing by appointment | Rewards or progress vanish unless people return at hours the game chooses. | Use broad or player-set windows. Let people collect later or resume without forfeiture. |
| Social obligation | Missing an event costs teammates rewards, or declining to invite contacts stalls progress. | Let teams absorb absences. Keep invitations optional and let players leave quietly. |

### Regulatory references

Status as of December 2026. Match the authority to the service, data, transaction, and jurisdiction involved.

| Authority | Status and design implications |
| --- | --- |
| EU Digital Services Act, Article 25 | Regulation (EU) 2022/2065 is in force and generally applies since February 2024. For covered online platforms, the article prohibits interface choices that deceive or manipulate users or seriously interfere with their ability to decide freely and with adequate information. Its prohibition excludes practices covered by the UCPD or GDPR. The article names preferential presentation, repeated requests after a choice and harder termination as areas for possible Commission guidelines. [DSA (2022)](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32022R2065) |
| EU Unfair Commercial Practices Directive (UCPD) | The Commission's published 2021 guidance explains how the existing directive can apply to business-to-consumer practices, including misleading omissions, false urgency and undue influence. Assess the effect on the consumer's transactional decision. The guidance explains that proof of intent is unnecessary under the UCPD. [Commission guidance (2021), §4.2.7](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?from=EN&uri=CELEX%3A52021XC1229%2805%29#page=101) |
| European Data Protection Board | The final Guidelines 03/2022, adopted in 2023, interpret GDPR obligations for social-media interfaces. Use their examples to review how a person finds privacy information, changes a setting, exercises a right or deletes an account. [EDPB final guidelines (2023)](https://www.edpb.europa.eu/system/files/documents/2023-02/edpb_03-2022_guidelines_on_deceptive_design_patterns_in_social_media_platform_interfaces_v2_en_0.pdf) |
| US Federal Trade Commission | The published 2022 staff report describes practices around purchases, fees, subscriptions and privacy. The FTC announced a proposed administrative settlement with Epic Games in 2022 over alleged unwanted and unauthorized charges, including confusing purchase controls. The Commission finalized the billing order in 2023. It requires express informed consent before charging and bars blocking account access for disputing unauthorized charges. A separate action addressed children's privacy. [FTC report (2022)](https://www.ftc.gov/reports/bringing-dark-patterns-light) · [FTC announcement (2022)](https://www.ftc.gov/news-events/news/press-releases/2022/12/fortnite-video-game-maker-epic-games-pay-more-half-billion-dollars-over-ftc-allegations?os=fno_journeys%3Dtrue) · [Final billing order announcement (2023)](https://www.ftc.gov/news-events/news/press-releases/2023/03/ftc-finalizes-order-requiring-fortnite-maker-epic-games-pay-245-million-tricking-users-making) |

For mobile-game storefront disclosures, see the [UK release check for paid loot boxes](03-loot-boxes-and-monetization-law.md#united-kingdom).
For multistep currency conversions and purchase disclosures, see the [Cognosphere order](03-loot-boxes-and-monetization-law.md#united-states).

## How to apply it

1. **Write down the user's goal.** Name the choice they came to make and the product's incentive at that moment. Look for conflicts when conversion, minutes played, notifications or invitations count toward a team target.
2. **Trace both paths on screen.** Use the [participant-control review](02-ethical-gamification.md#how-to-apply-it)
   for acceptance, refusal, and returning. Annotate labels, defaults, prompts, intermediate currencies and
   consequences. Exercise checkout, retries, refunds, unpaid play and missed events where applicable.
3. **Record the burden.** Identify extra time, cost, data or social exposure. Identify who bears it and who benefits. Include people using a shared device, playing intermittently, with accessibility settings enabled or with limited spending authority.
4. **Test comprehension and control.** Give participants a task with a clear intention, such as previewing an item without buying it. Ask them to predict the consequence before committing, find the decline option, and recover from a plausible error. Observe accidental purchases, resets, mistaken expectations and repeated prompts after refusal.
5. **Keep a screen audit record.** Capture the screen and state, the affected group, the rule or design that
   caused the problem, the fix, and a reproducible retest. Use the
   [participant-control review](02-ethical-gamification.md#how-to-apply-it) to assign the risk owner and make
   the launch decision. Resolve the underlying rule where the interface accurately describes an unfair burden.

### Walk through decisions in context

| Start the test here | Ask the participant to | Check after the action |
| --- | --- | --- |
| An expired live offer | Decide whether to buy using the terms on screen. | The end time, displayed availability and actual purchase window agree across a restart. |
| A game session with depleted energy | Continue through normal play without spending. | Free actions are easy to find and the paid refill remains dismissed. |
| A purchase sheet on a shared device | Preview an item and return to the game. | The preview cannot authorize a charge. An interrupted or repeated confirmation yields at most the intended purchase. |
| A privacy setting linked to an achievement | Keep the profile private while earning the achievement. | The achievement remains possible and existing activity stays private as requested. |
| An event that ran during an absence | Resume or leave the group silently. | The player sees any announced consequences and can depart without an unexpected invitation or public message. |

Record the participant's expected result before showing the actual result. An error that can be reversed still matters when users are likely to miss it, such as a recurring charge on a family payment method.

### Designer's checklist

- [ ] The user can tell what they will pay, what data they will share, and what they will receive before confirming.
- [ ] Decline, cancel and change-of-mind paths are easy to find and use. A prior refusal is respected.
- [ ] Prices, limits, availability and deadlines match the actual system. Preview and purchase have distinct actions.
- [ ] Unpaid play, missed visits and leaving a group have consequences that serve the experience and are known in advance.
- [ ] Users can undo an error or request support without losing unrelated purchases or access.
- [ ] Release checks include stateful paths such as exhausted energy, depleted balances, blocked permissions and interrupted checkout.
- [ ] The team tracks user-intent failures and repeated complaints alongside conversion. It can remove a pattern that drives sales through mistakes.

## Worked example

A hypothetical **turn-based historical strategy game for mobile** lets players queue construction. Upgrading a city now pauses routine play and opens a paid boost sheet. An offer timer resets after reopening the sheet. The reviewer documents the timer's real behavior, the unpaid loop during the wait, and how easy it is to dismiss the offer.

The team removes the false countdown, finishes the turn before presenting the construction timer, and leaves other strategic actions playable. It separates preview from purchase and makes a closed offer stay closed. In a playtest, a participant starts construction, dismisses the boost, spends nothing and leaves. On return, they can explain the timer and see their queued construction. The team repeats the flow when the network drops during a purchase.

## Evidence and limits

Zagal et al. (2013) give designers qualitative examples and a way to discuss harm. Gray et al. (2018) derive categories from interface examples. Mathur et al. (2019) give observational evidence of patterns detectable in their shopping-site sample. The shopping crawl gives limited coverage of practices dependent on account history, game state, or interactions among players.

Luguri and Strahilevitz (2021) found in experiments that deceptive interfaces increased uptake of the tested offer, with backlash under more aggressive conditions. These results support testing the consequences of interface choices. Exposure, consent and harm in another product still depend on the audience and the decision. [Luguri and Strahilevitz (2021)](https://chicagounbound.uchicago.edu/public_law_and_legal_theory/782/)

## Common mistakes

- Reviewing the purchase dialog alone and missing the engineered obstacle immediately before it.
- Treating a high acceptance rate as evidence that users understood the offer.
- Using a genuinely limited event as grounds for leaving costs, dates or re-entry rules unclear.
- Counting only money and overlooking time, unwanted data sharing and pressure from teammates.
- Testing a translated offer against the source text alone. Check how price, decline labels and event timestamps render on the target device and in that locale.
- Applying one legal label across storefronts without checking which authority and obligations apply.

## When not to use it

- Use a balance or usability review for ordinary difficulty or friction that players can understand, choose and leave. Revisit the ethics audit if the difficulty funnels players toward a paid bypass or other unwanted commitment.
- Use the relevant law and specialist review for a legal determination. The categories help document the behavior and its effects for that review.

## Related

- [Ethical gamification](02-ethical-gamification.md) — build voluntary participation and easy exits into the proposal.
- [Loot boxes and monetization law](03-loot-boxes-and-monetization-law.md) — check how payment, probability and platform rules interact.
- [Monetization and live ops](../game-design/systems/08-monetization-and-live-ops.md) — review how commercial design changes play.
- [Behavioral economics for engagement](../psychology/04-behavioral-economics-for-engagement.md) — identify scarcity and loss-framing effects.

## Sources

- Harry Brignull, [About Deceptive Patterns](https://deceptive.design/about-us/) — the project's account of its origins and current scope.
- José P. Zagal, Staffan Björk and Chris Lewis, [*Dark Patterns in the Design of Games*](https://ri.diva-portal.org/smash/get/diva2%3A1043332/FULLTEXT01.pdf#page=1) (FDG, 2013) — temporal, monetary and social-capital categories.
- Colin M. Gray et al., [*The Dark (Patterns) Side of UX Design*](https://classes.cs.uchicago.edu/archive/2020/fall/33231-1/readings/2018_Grayetal_CHI_DarkPatternsUXDesign#page=1) (CHI, 2018, DOI 10.1145/3173574.3174108) — taxonomy of interface strategies.
- Arunesh Mathur et al., [*Dark Patterns at Scale*](https://bpb-us-w2.wpmucdn.com/voices.uchicago.edu/dist/1/2826/files/2020/12/mathurdarkpatters.pdf#page=1) (CSCW, 2019, DOI 10.1145/3359183) — shopping-site crawl and taxonomy.
- Jamie Luguri and Lior Jacob Strahilevitz, [*Shining a Light on Dark Patterns*](https://chicagounbound.uchicago.edu/public_law_and_legal_theory/782/) (2021, DOI 10.1093/jla/laaa006) — experimental evidence on uptake and backlash.
- European Parliament and Council, [Digital Services Act](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32022R2065) (2022) — scope and interface obligations.
- European Commission, [UCPD guidance](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?from=EN&uri=CELEX%3A52021XC1229%2805%29#page=101) (2021) — interpretation of unfair commercial practices in digital interfaces.
- European Data Protection Board, [Guidelines 03/2022, version 2.0](https://www.edpb.europa.eu/system/files/documents/2023-02/edpb_03-2022_guidelines_on_deceptive_design_patterns_in_social_media_platform_interfaces_v2_en_0.pdf) (2023) — GDPR-focused guidance on deceptive design.
- Federal Trade Commission, [*Bringing Dark Patterns to Light*](https://www.ftc.gov/system/files/ftc_gov/pdf/P214800%20Dark%20Patterns%20Report%209.14.2022%20-%20FINAL.pdf?date=2024-04-30#page=2) (staff report, 2022) — pattern categories and enforcement examples.
- Federal Trade Commission, [Epic Games settlement announcement](https://www.ftc.gov/news-events/news/press-releases/2022/12/fortnite-video-game-maker-epic-games-pay-more-half-billion-dollars-over-ftc-allegations?os=fno_journeys%3Dtrue) (2022) — allegations and separate billing and privacy actions.
- Federal Trade Commission, [Epic Games final billing order announcement](https://www.ftc.gov/news-events/news/press-releases/2023/03/ftc-finalizes-order-requiring-fortnite-maker-epic-games-pay-245-million-tricking-users-making) (2023) — consent and disputed-charge requirements.
