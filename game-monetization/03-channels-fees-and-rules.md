# Channels, fees and rules

**Reviewed:** 2026-12-25 · **Level:** reference

> Where a small browser and mobile game with no accounts can take money, what each channel keeps and what it asks.
> Written for a seller in Europe with buyers anywhere. This is not legal or tax advice. Codes such as S1 point to
> [Sources](#sources); every source was read on 2026-12-25. “Secondary” marks a fact not read from its owner.

## 1. Selling on your own site

| Route | What it keeps | What you get and still owe | Source |
|---|---|---|---|
| Stripe, standard | 1.5% + €0.25 on standard EEA cards, 2.8% + €0.25 on premium ones, 2.5% + €0.25 on UK cards | Payments only: you are the seller | S1 |
| Stripe Managed Payments | 3.5% on top of standard processing | Stripe is merchant of record | S1, S2 |
| Paddle | 5% + 50¢ per checkout; under $10, other pricing on request | Merchant of record | S3 |
| Lemon Squeezy | Closed to new sign-ups; shuts down 31 March 2027 | Its successor is Stripe Managed Payments | S4 |
| FastSpring | No published rate: quote by volume, no minimum | Merchant of record | S5 |

A merchant of record is the legal seller and takes on sales tax and VAT, fraud and chargebacks (S2, S3); my inference
is that your age rules, consent screens and income tax stay yours. Stripe Managed Payments lists video games among
supported products and Italy and Ireland among seller countries (S6). On a card refund Stripe does not give back the
original processing fee (S1).

### What is left of a small price

My arithmetic from the list prices above (S1, S3, 2026). Assumptions: standard EEA card, euro price that includes VAT at an
illustrative 20% (real rates differ by country), fee charged on the full price, Paddle's 50¢ read as €0.50, no
currency conversion, no refund, before income tax. The store column is 15% of the price without VAT (section 2).

| Price | VAT inside | Stripe standard: fee / left | Managed Payments: fee / left | Paddle: fee / left | Store at 15%: left |
|---|---|---|---|---|---|
| €2 | €0.33 | €0.28 / €1.39 | €0.35 / €1.32 | €0.60 / €1.07 | €1.42 |
| €4 | €0.67 | €0.31 / €3.02 | €0.45 / €2.88 | €0.70 / €2.63 | €2.83 |
| €8 | €1.33 | €0.37 / €6.30 | €0.65 / €6.02 | €0.90 / €5.77 | €5.67 |
| €15 | €2.50 | €0.48 / €12.02 | €1.00 / €11.50 | €1.25 / €11.25 | €10.63 |

My inference: the fixed part hurts at €2, where a 15% store leaves about as much as a card payment on your site.

### EU rules for selling digital content to consumers

| Rule | What to do | Source |
|---|---|---|
| Price | Show the total price with taxes before the order | S7 |
| Order button | Label it “order with obligation to pay” or an unambiguous equivalent | S7 |
| Withdrawal | 14 days by default | S7, S8 |
| Ending it for a download or unlock | Before delivery get express consent to start at once and the buyer's acknowledgement that the right is lost, then confirm both on a durable medium such as email | S7 |
| If you skip any of those | The right is not lost and the consumer pays nothing for what was supplied | S7 |
| Withdrawal button | Since 19 June 2026, online contracts need a function labelled “withdraw from contract here” or equivalent during the withdrawal period | S9 |

Ask a lawyer how the button applies where the right ends at once. With no accounts you still need an email or another
way to send the confirmation and restore a purchase.

### VAT

| Case | Rule | Source |
|---|---|---|
| EU seller in one Member State, under €10,000 a year without VAT | May keep charging home VAT; the total counts digital services and distance sales of goods to other Member States, this year and last | S10 |
| Over €10,000 | VAT of the buyer's country, from the sale that crosses it | S10 |
| One Stop Shop | One quarterly return for those countries, nil returns included; a non-Union scheme exists for sellers outside the EU | S11 |
| Outside the EU | Each country sets its own rule: the UK, for one, makes a non-UK seller register when its sales are taxable there, unless a platform accounts for the VAT | S12 |

## 2. App stores

Rates change by country, programme and install date. Reopen the page before pricing.

| Where | Rate on digital sales | Conditions | Source |
|---|---|---|---|
| Apple Small Business Program | 15% | Up to US$1 million proceeds in the prior year, or new; you must enrol | S13 |
| Apple, standard rate | 30% (secondary) | Outside the EU terms; other countries may differ, not checked | S16 |
| Apple EU, in-app purchase | 26%, or 15% small business | Terms from 1 October 2026; 15% also for some programmes and renewals after a year | S14 |
| Apple EU, other payment in the app | 20%, or 10% | Parental gate and age limits below | S14 |
| Apple EU, link out to the web | 15%, or 10% | Sales within 7 days of the tap | S14 |
| Apple EU, outside the App Store | 5% Core Technology Commission | Alternative marketplaces and web distribution | S14 |
| Apple US, link out | No commission today | No entitlement needed; a court may approve a fee (section 8) | S15, S17 |
| Google EEA, UK, US (from 30 June 2026), Australia, Japan (from 30 September 2026), new installs | 10% on first US$1M a year, then 20% (15% in two quality programmes); subscriptions 10% | Plus a billing fee if you use Play Billing (5% in EEA, UK, US); web links also pay a service fee | S18, S19 |
| Google, same regions, installs from before | 10% on first US$1M, then 25% in app or 20% web link; less in the programmes; subscriptions 10% | Paid apps: 25%, 20% or 10% plus billing fee | S18 |
| Google, rest of the world | 15% on first US$1M a year, then 30%; subscriptions 15% | Enrol for 15%; until the new structure reaches the region | S20 |

| Question | Apple | Google Play | Source |
|---|---|---|---|
| Unlock bought on your site, used on the phone | Allowed if the same item is also sold as in-app purchase | A consumption-only app may show it, without selling or direct links unless a programme allows | S15, S21 |
| Tip to the developer | Through in-app purchase | Without Play Billing only if 100% goes to the creator and it unlocks nothing | S15, S21 |
| Links to web payment elsewhere | Not allowed outside the US except under entitlements for specific regions | Only under listed programmes and exceptions | S15, S21 |
| Charity collection in the app | Only approved nonprofits | Not checked | S15 |
| Loot boxes | Odds must be disclosed before purchase | Not checked | S15 |

Google's US programme for external links also sets per-install fees for app downloads: US$3.65 for games, US$2.85 for
apps, within 24 hours of the click (S22). Apple's EU terms bar out-of-app offers for users under 13 and put a parental
gate before them for ages 13 to 17 (S14). Apps in Apple's Kids Category need a parental gate for links out and
purchases, and may not carry third-party ads or analytics, with narrow exceptions (S15).

## 3. Steam and itch.io

| Item | Steam | itch.io |
|---|---|---|
| Entry cost | US$100 per game, recouped after US$1,000 adjusted gross revenue (S23) | Uploading is free (S28) |
| Share kept | 30% (secondary, S25); 25% beyond US$10M, 20% beyond US$50M (S24) | You choose 0 to 100%, default 10% (S29) |
| Time to release | 21 days after paying the fee; “coming soon” page at least two weeks (S26) | Not stated |
| Refunds | 14 days and under 2 hours played; in-game items only if the developer opts in (S27) | Not found |
| Pay what you want | Not mentioned in the pricing documentation (S30) | Your price is a minimum; free projects can take donations (S31) |
| Ads in the game | No paid ads, rewarded ads or ad gating (S32) | Not checked |
| Tax and payout | Not covered here | Direct mode: you are merchant of record and handle VAT; collected mode: itch.io pays VAT. PayPal about 2.9% + $0.30, US$5 minimum (S29) |

The lowest Steam price tier is about US$0.99 (S30). A web game paid by ads needs another model there (my inference).

## 4. Web game portals

| Portal | Pays | Conditions and bans | How to get in | Source |
|---|---|---|---|---|
| Poki, web exclusive | All revenue from players who come directly, half from players Poki brings | Web exclusivity, Discord and YouTube Playables included, 5 years by default; Steam, app stores and consoles stay free | Upload to Poki for Developers; curated and playtested | S33 |
| Poki, non-exclusive | One-time flat licence fee, no share | For games already elsewhere on the web or with a narrower fit | Same | S33 |
| CrazyGames | Share of ad revenue, percentage not published; +50% during an optional 2 months of web exclusivity | Only its SDK ads; purchases by invitation (Xsolla); no cross-promotion; no app store links in game; 1 year, renews; €100 payout minimum | Developer Portal; first stage runs without ads or pay | S34 |
| GameDistribution | 33% of net revenue from ads and in-game purchases | Non-exclusive; no outside links without consent, no own ads, payments or tracking; €100 minimum | Developer terms | S35 |
| Newgrounds | Not verified | Terms pages refused the request | Not verified | none |
| Discord Activities | Platform fee 15% on the first US$1M of gross sales, 30% after (June 2024) | US, UK and EU developers; price there not higher than through other payment options; verified app, owner 18+ | Enable monetization in the developer portal | S36, S37 |
| YouTube Playables | 55% of net ad revenue | Only YouTube ads; no purchases, share prompts or external links; 500 subscribers and 100,000 play hours in 365 days | Invitation only, beta | S38 |
| Facebook Instant Games | Purchases 70% of gross; ads about 70% of net | No links out; sharing through its own calls; no publishing fee | First be accepted into the Approved Partner Program (business verification, links to live games); then submit, most reviews take 5 to 7 business days | S39 |
| Reddit (Devvit) | Purchases in Reddit Gold, pilot with few developers | No gambling, no paywalled functionality or deceptive pricing, no off-platform payment or links out to promote | Eligibility and verification | S40 |

- The automatic summary on YouTube's requirements page says ads are not supported; its body and FAQ differ (S38).
- Reddit points to Developer Funds terms for the second half of 2026; the page was blocked, so no amount is given.
- Under either Poki deal: no other ads, no in-app purchases, outgoing links only through its SDK (S33).
- Before signing a web exclusive, ask whether your own website counts; the public guide is not the agreement (S33).

## 5. Ads on your own site

| Item | Rule or fact | Source |
|---|---|---|
| AdSense H5 Games Ads | Interstitial and rewarded ads for web and WebView games through the Ad Placement API | S41 |
| Access | Apply; needs an approved AdSense account; approval not guaranteed | S41 |
| Placement | Full-screen ads only at natural breaks | S41 |
| Consent in EEA, UK, Switzerland | Personalised ads need a Google-certified consent platform on the IAB TCF; without it, only non-personalised or limited ads may serve | S42 |
| Consent records | Ask consent for cookies or local storage where law requires and for personalisation; keep records, say how to withdraw, name who receives data | S43 |
| Children | Tag the site or the requests as child-directed where it applies (COPPA covers under 13); Google may treat a site as child-directed on its own | S44 |

**Revenue per thousand views:** no official figure found. Two self-reports from portals, not from own-site ads:

| Report | Money | Per thousand (my division) | Source |
|---|---|---|---|
| One developer, 8 web games on CrazyGames, undated | €556.92 from 451,327 plays | about €1.23 per 1,000 plays | S45 |
| Rob a Garden on CrazyGames, 2 and 9 December 2026 (secondary) | €90.94 from 23,562 players; €173.92 from 41,959 | about €3.86 and €4.14 per 1,000 players | S46 |

Plays and players differ, so the two rows do not compare. Plan with your own numbers. Rewarded ads press the player
when progress is made scarce to sell the reward: see [dark patterns](../topics/ethics/01-dark-patterns.md) and
[minors and wellbeing](../topics/ethics/04-minors-and-wellbeing.md).

## 6. Support without selling

| Service | Fee | Notes | Source |
|---|---|---|---|
| GitHub Sponsors | None from personal accounts; up to 6% from organisations | GitHub says sponsorships are generally not tax deductible | S47 |
| Patreon | 10% platform fee plus payment, currency and payout fees and taxes | Collects VAT on top of the price where required | S48 |
| Ko-fi (secondary) | 0% on one-time tips if you opt out of the default 5% Contributor option; 5% on memberships and shop on the free plan; Gold US$12 a month removes it; processor about 3% + $0.30 | Official pages refused the request; the source sells a competing product | S49 |
| PayPal | Not verified | Fee pages refused the request | none |
| itch.io donations | Your chosen share plus payment fee | Free projects can accept them | S29, S31 |

A donation and a sale differ. The EU Court held in Tolsma that a service is supplied for consideration, and so falls
under VAT, only where there is a legal relationship with reciprocal performance; a street musician's voluntary,
unquantified receipts were outside it (S50). My inference: once money buys a perk, a name in the credits or an unlock,
treat it as a sale, with VAT, consumer rules and store billing. A real gift can still be taxable income. Ask an
accountant how your country treats it before you put up a tip button.

## 7. Grants, licences and sponsors

Both public schemes checked here are for companies. Creative Europe's 2026 call for video games had
a €10 million budget, €200,000 per project at a 60% funding rate and a deadline of 11 February 2026; applicants
needed a game commercially distributed since 2023 (S51). Italy's tax credit is 25% of eligible costs, up to €1 million per
company a year, for companies with ATECO code 62 or 58.2, a seat in the EEA, taxed in Italy, at least €10,000 of capital and net
equity, and a cultural test (S52). Licences to venues can be simple: Keep Talking and Nobody Explodes sells commercial
use only through Steam's site licence, US$29.99 then US$9.99 a month per seat, while classrooms that charge nothing
buy one copy per computer (S53). Brands publish games too: KFC is the listed publisher of the free dating sim *I Love
You, Colonel Sanders!*, developed by Psyop in 2019 (S54); I found no published fee for it.

## 8. What changes soon

| Date | What | Status on 2026-12-25 | Source |
|---|---|---|---|
| 21 March 2025 | EU consumer authorities' principles on in-game virtual currencies: show the real-money price, do not hide cost or force buying spare currency, respect withdrawal, protect the vulnerable | Published, non-exhaustive guidance | S55 |
| 11 November 2026 | Digital Fairness Act proposal: real-money value of virtual-currency prices; paid currency off by default for minors; odds and an off switch for paid random rewards, none offered to minors; no pay-to-progress for minors; addictive features can be switched off | Proposal, not law; would apply 12 months after entry into force (bracketed in the draft) | S56 |
| 31 December 2026 | Google's new fees reach South Korea, Türkiye and South Africa | Announced | S18 |
| 11 January 2027 | US Supreme Court hears Apple against the contempt finding behind free link-outs | Set for argument | S57 |
| Open | Fee for US link-outs: Apple proposed 15%, 10% for some programmes and renewals, 5% small business (August 2026, secondary) | District court decides | S16, S17 |
| 1 February 2027 | Deadline for reports under Google's US external links programme | Announced | S22 |
| 31 March 2027 | Lemon Squeezy shuts down | Announced | S4 |
| 30 September 2027 | Google's new fees reach the rest of the world | Announced | S18 |

## How to use this file

1. Pick the channels your players already use, then read only those rows and reopen their sources.
2. Price with section 1's table, using your own VAT rate and fees.
3. Before you ship, check section 8, the children rules and, for tax, an accountant.

## Related

- [Monetization and live ops](../topics/game-design/systems/08-monetization-and-live-ops.md): the models themselves.
- [Playbook](02-playbook.md): choosing a model for a small game.
- [Spread and earn](04-spread-and-earn.md): how sharing and income pull on each other.
- [Dark patterns](../topics/ethics/01-dark-patterns.md): pressure and hidden prices to keep out of a checkout.
- [Loot boxes and monetization law](../topics/ethics/03-loot-boxes-and-monetization-law.md): paid chance by country.
- [Minors and wellbeing](../topics/ethics/04-minors-and-wellbeing.md): duties when children may play.

## Sources

- S1. Stripe, [Pricing, Ireland](https://stripe.com/ie/pricing).
- S2. Stripe, [Managed Payments](https://stripe.com/managed-payments) and [documentation](https://docs.stripe.com/payments/managed-payments).
- S3. Paddle, [Pricing](https://www.paddle.com/pricing).
- S4. Lemon Squeezy, [2026 update](https://www.lemonsqueezy.com/blog/2026-update) and [fees](https://docs.lemonsqueezy.com/help/getting-started/fees).
- S5. FastSpring, [Pricing](https://fastspring.com/pricing/).
- S6. Stripe, [Managed Payments eligibility](https://docs.stripe.com/payments/managed-payments/eligibility).
- S7. Directive 2011/83/EU on consumer rights, consolidated text, from the [Publications Office](https://publications.europa.eu/resource/celex/02011L0083-20220528).
- S8. Your Europe, [Guarantees and returns](https://europa.eu/youreurope/citizens/consumers/shopping/returns/index_en.htm).
- S9. [Directive (EU) 2023/2673](https://publications.europa.eu/resource/celex/32023L2673), Publications Office.
- S10. [Directive 2006/112/EC](https://publications.europa.eu/resource/celex/02006L0112-20250101), Article 59c, Publications Office.
- S11. European Commission, [One Stop Shop](https://vat-one-stop-shop.ec.europa.eu/one-stop-shop_en) and [declare and pay](https://vat-one-stop-shop.ec.europa.eu/one-stop-shop/declare-and-pay-oss_en).
- S12. HMRC, [VAT on digital services to private consumers](https://www.gov.uk/guidance/the-vat-rules-if-you-supply-digital-services-to-private-consumers).
- S13. Apple, [App Store Small Business Program](https://developer.apple.com/app-store/small-business-program/).
- S14. Apple, [Apps in the EU](https://developer.apple.com/support/apps-in-the-eu/) and [news of 18 August 2026](https://developer.apple.com/news/?id=gmws0jgp).
- S15. Apple, [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/), updated 16 October 2026.
- S16. MacRumors, [Apple's proposed link-out fees](https://www.macrumors.com/2026/08/13/app-store-fees-apple-link-outs/) (13 August 2026), secondary.
- S17. US Court of Appeals, Ninth Circuit, [opinion of 11 December 2025](https://cdn.ca9.uscourts.gov/datastore/opinions/2025/12/11/25-2935.pdf).
- S18. Google, [Service fees under the new structure](https://support.google.com/googleplay/android-developer/answer/16954621?hl=en).
- S19. Android Developers Blog, [Play expanded billing](https://android-developers.googleblog.com/2026/06/play-expanded-billing.html) (June 2026).
- S20. Google, [Service fees](https://support.google.com/googleplay/android-developer/answer/112622?hl=en).
- S21. Google, [Payments policy](https://support.google.com/googleplay/android-developer/answer/10281818?hl=en).
- S22. Google, [US external content links program](https://support.google.com/googleplay/android-developer/answer/16470497?hl=en).
- S23. Valve, [Steam Direct fee](https://partner.steamgames.com/doc/gettingstarted/appfee).
- S24. Valve, [New revenue share tiers](https://steamcommunity.com/groups/steamworks/announcements/detail/1697191267930157838) (30 November 2018).
- S25. Fortune, [Valve gives developers a bigger share](https://fortune.com/2018/12/01/steam-valve-developer-revenue-agreement/) (2018), secondary.
- S26. Valve, [Onboarding](https://partner.steamgames.com/doc/gettingstarted/onboarding) and [releasing](https://partner.steamgames.com/doc/store/releasing).
- S27. Valve, [Steam refunds](https://store.steampowered.com/steam_refunds/).
- S28. itch.io, [Creator FAQ](https://itch.io/docs/creators/faq).
- S29. itch.io, [Payments](https://itch.io/docs/creators/payments).
- S30. Valve, [Pricing documentation](https://partner.steamgames.com/doc/store/pricing).
- S31. itch.io, [Pricing](https://itch.io/docs/creators/pricing).
- S32. Valve, [Advertising on Steam](https://partner.steamgames.com/doc/marketing/advertising).
- S33. Poki for Developers: [working with Poki](https://developers.poki.com/guide/working-with-poki), [deal types](https://developers.poki.com/guide/revenue-deal-types), [quality requirements](https://developers.poki.com/guide/requirements-quality), [monetization](https://developers.poki.com/guide/how-monetization-works).
- S34. CrazyGames: [requirements](https://docs.crazygames.com/requirements/intro/), [ads](https://docs.crazygames.com/requirements/ads/), [gameplay](https://docs.crazygames.com/requirements/gameplay/), [developer terms](https://files.crazygames.com/documents/developer_terms_20250818.pdf) (18 August 2025).
- S35. GameDistribution, [Developer terms](https://static.gamedistribution.com/terms/developer.html) (19 June 2025).
- S36. Discord, [developer updates](https://discord.com/blog/feast-your-moniteyes-on-todays-exciting-developer-updates) (6 June 2024). Current monetization terms were not readable.
- S37. Discord, [Enabling monetization](https://docs.discord.com/developers/monetization/enabling-monetization).
- S38. YouTube Playables: [monetization FAQ](https://developers.google.com/youtube/gaming/playables/support/monetization_faq), [monetization requirements](https://developers.google.com/youtube/gaming/playables/certification/requirements_monetization), [design requirements](https://developers.google.com/youtube/gaming/playables/certification/requirements_design).
- S39. Meta: [in-app purchases](https://developers.facebook.com/documentation/games/monetize/in-app-purchases.md), [in-app ads](https://developers.facebook.com/documentation/games/monetize/in-app-ads/overview.md), [games FAQ](https://developers.facebook.com/documentation/games/build/faq.md), [Approved Partner Program](https://developers.facebook.com/documentation/games/launch/approved-partner-program.md).
- S40. Reddit for Developers: [rules](https://developers.reddit.com/docs/devvit_rules), [payments](https://developers.reddit.com/docs/earn-money/payments/payments_overview).
- S41. Google: [H5 Games Ads](https://support.google.com/adsense/answer/9959170?hl=en), [access](https://support.google.com/adsense/answer/1705831?hl=en), [sign-up](https://developers.google.com/ad-placement/docs/signup).
- S42. Google, [Consent management requirements](https://support.google.com/adsense/answer/13554116?hl=en).
- S43. Google, [EU user consent policy](https://www.google.com/about/company/user-consent-policy/).
- S44. Google, [Child-directed sites](https://support.google.com/adsense/answer/3248194?hl=en).
- S45. donislawdev, [Earnings from my 8 games](https://donislawdev.com/earnings-and-statistics-from-my-8-games-android-ios-webgl/), undated.
- S46. browsergaming.com, [How browser games make money](https://browsergaming.com/guides/how-browser-games-make-money/), anonymous publisher, secondary.
- S47. GitHub, [Sponsorship fees and taxes](https://docs.github.com/en/sponsors/sponsoring-open-source-contributors/about-sponsorships-fees-and-taxes).
- S48. Patreon, [Pricing](https://www.patreon.com/pricing) and [legal](https://www.patreon.com/policy/legal).
- S49. Welly Mulia, [Ko-fi fees](https://cartmango.com/ko-fi-fees/) (19 August 2026), CartMango, secondary.
- S50. Court of Justice of the EU, [C-16/93 Tolsma](https://publications.europa.eu/resource/celex/61993CJ0016).
- S51. European Commission, [call CREA-MEDIA-2026-DEVVGIM](https://ec.europa.eu/info/funding-tenders/opportunities/docs/2021-2027/crea/wp-call/2026/call-fiche_crea-media-2026-devvgim_en.pdf).
- S52. Italian Ministry of Culture, [video game production tax credit](https://cinema.cultura.gov.it/cosa-facciamo/sostegni-economici/linee-di-sostegno/tax-credit/produzione-videogiochi/).
- S53. Steel Crate Games, [commercial licensing](https://keeptalkinggame.com/commercial-license) and [non-commercial use](https://keeptalkinggame.com/non-commercial-use/).
- S54. Steam, [*I Love You, Colonel Sanders!* store page](https://store.steampowered.com/app/1121910/).
- S55. CPC Network, [Key principles on in-game virtual currencies](https://commission.europa.eu/document/download/8af13e88-6540-436c-b137-9853e7fe866a_en?filename=Key+principles+on+in-game+virtual+currencies.pdf) (21 March 2025).
- S56. European Commission, [announcement](https://commission.europa.eu/news-and-media/news/making-your-online-experience-fairer-2026-11-11_en) and [proposal COM(2026) 1100](https://publications.europa.eu/resource/cellar/ce41d25c-de86-11f1-ba80-01aa75ed71a1.0001.03/DOC_1).
- S57. Supreme Court of the United States, [docket 25-1311](https://www.supremecourt.gov/docket/docketfiles/html/public/25-1311.html).
