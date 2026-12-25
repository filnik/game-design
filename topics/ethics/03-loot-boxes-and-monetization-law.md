# Loot boxes and monetization law

**Reviewed:** 2026-12-20 · **Applies to:** both · **Level:** advanced

> A paid random item gives a player a chance at an item or benefit in exchange for money or something bought with money. Review the real payment path, access by minors, the reward rules and the ability to trade or redeem what drops. Gambling law, consumer protection, store policy and age ratings can all apply to the same design.

## The idea

A chest, card pack or character pull may use the same underlying transaction. The player pays before knowing exactly what they will receive. Describe what enters the mechanism, what is determined by chance and what a player can do with the result.

Trace an offer through any purchased currency, premium pass, paid key or bundle used to activate it. Track whether the same balance can contain earned and purchased credits. A market may regulate paid randomness, trading, a particular collection mechanic or the offer to minors under different rules. Review simulated gambling separately even when no item can be redeemed for money.

### Jurisdictions as of December 2026

This checklist is not legal advice. Verify current requirements for the actual feature, market and build before release.

#### Belgium

For paid random draws, check whether the mechanic meets the definition of a game of chance under the Gambling
Act of 7 May 1999. The Gaming Commission concluded in 2018 that several games it reviewed met that definition.
The Chamber's November 2026 bill to clarify the rules for paid random rewards is pending.
[1999 Gambling Act](https://www.ejustice.just.fgov.be/eli/loi/1999/05/07/1999010222/justel) ·
[Chamber record of the 2018 findings](https://www.dekamer.be/doc/CCRI/html/56/ic107x.html) ·
[Bill 56K1922 (2026)](https://www.dekamer.be/flwb/pdf/56/1922/56K1922001.pdf) ·
[Bill status (December 2026)](https://www.dekamer.be/kvvcr/showpage.cfm?cfm=flwbn.cfm?lang%3DN&dossierID=1922&language=nl&legislat=56&section=%7Cflwb)

#### Netherlands

For paid packs, check how the draw fits into play and how items can be traded. In 2022 the Council of
State overturned the gambling regulator's penalty order against EA. It held that the FIFA Ultimate Team
packs at issue were part of the wider game and did not constitute a separate game of chance under the
law. Check new mechanics against their own facts, including how the draw is played and how items are
used or traded.
[Council of State, ECLI:NL:RVS:2022:690 (2022)](https://www.raadvanstate.nl/uitspraken/@130150/202005769-1-a3/)

#### United Kingdom

- **Gambling law.** Trace sale, trade and cash-out of prizes. In Great Britain the Gambling Act 2005 applies.
  The UK government's July 2022 assessment said most loot boxes fall outside it because their rewards usually
  have value only inside the game. Northern Ireland has its own 1985 Order, amended in 2022. Whether a particular
  paid loot box constitutes gaming under that Order is unverified as of 20 December 2026. Get a local assessment
  for a Northern Ireland release with paid draws.
  [Gambling Act 2005, section 6](https://www.legislation.gov.uk/ukpga/2005/19/section/6) ·
  [Government response (July 2022)](https://www.gov.uk/government/calls-for-evidence/loot-boxes-in-video-games-call-for-evidence/outcome/government-response-to-the-call-for-evidence-on-loot-boxes-in-video-games) ·
  [Betting, Gaming, Lotteries and Amusements (Northern Ireland) Order 1985](https://www.legislation.gov.uk/nisi/1985/1204/contents) ·
  [Betting, Gaming, Lotteries and Amusements (Amendment) Act (Northern Ireland) 2022](https://www.legislation.gov.uk/nia/2022/14/contents)
- **Store listing.** For App Store and Google Play listings within CAP's remit and accessible to UK audiences,
  including Northern Ireland, the ASA and CAP notice of 26 February 2026 calls for prominent disclosure of paid
  loot boxes, including when bought with virtual currency available only by purchase. Put it next to the general
  in-app purchase disclosure or prominently at the top of the description. Generic purchase labels and itemized
  price lists alone are insufficient. The notice set 26 May 2026 for active monitoring. Check the listing as
  users see it and verify pre-purchase odds separately against the store policies below.
  [ASA and CAP enforcement notice (February 2026)](https://www.asa.org.uk/resource/enforcement-notice-disclosure-of-loot-boxes-in-app-stores.html) ·
  [Gambling Commission, ASA remit in Northern Ireland (2026)](https://www.gamblingcommission.gov.uk/about-us/guide/page/our-role-and-remit-in-northern-ireland)
- **Voluntary safeguards.** Use the UK-wide July 2023 industry guidance for parental permission and transparent
  disclosures, including for the Northern Ireland release. The 4 December 2026 government review found gaps and
  recorded further voluntary commitments, with more detail expected in January 2027.
  [DCMS industry guidance update (July 2023)](https://www.gov.uk/guidance/loot-boxes-in-video-games-update-on-improvements-to-industry-led-protections) ·
  [DCMS review (December 2026)](https://www.gov.uk/guidance/loot-boxes-independent-research-into-industry-led-principles) ·
  [Written statement HCWS537 (December 2026)](https://questions-statements.parliament.uk/written-statements/detail/2026-12-04/HCWS537)

#### Spain

Article 5 of the 2025 bill on minors in digital environments proposed restricting minors' access to covered
random-reward mechanisms. The bill lapsed under Article 207 of the Congress Standing Orders when Royal Decree
806/2026 dissolved the Cortes Generales in October 2026. Check the actual mechanic for applicable consumer and
gambling requirements.
[Congress bill amendments, BOCG 52-4 (December 2025)](https://www.congreso.es/public_oficiales/L15/CONG/BOCG/A/BOCG-15-A-52-4.PDF#page=140) ·
[Congress Standing Orders, Article 207](https://www.boe.es/buscar/act.php?id=BOE-A-1982-5196#a207) ·
[Dissolution decree (October 2026)](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-20742)

#### Germany

For a new rating submission, include representative purchase and play flows. The USK has included usage
risks such as purchase incentives, loot boxes and pressure to keep playing in its assessment of newly
submitted games since January 2023 under the revised youth-protection framework. Such features may
influence the age rating and generate supplementary information.
[USK criteria announcement](https://usk.de/usk-pressemitteilung-umsetzung-neues-jugendschutzgesetz/)

#### Australia

Since 22 September 2024, in-game purchases linked to chance have an advisory minimum rating of M, including draws
bought with paid currency or unlocked with paid keys. Simulated gambling, such as playable casino games, has an
adult-only minimum rating of R18+. Chance rewards earned entirely through play and passive casino imagery alone
fall outside these specific criteria. Check the resulting rating and consumer advice. Look for *Chance-based
in-game purchases* for paid chance, *High-impact simulated gambling* for simulated gambling, or *Gambling themes*
for gambling-like content below the simulated-gambling threshold.
[Australian Classification guidance (September 2024)](https://www.classification.gov.au/classification-ratings/new-classifications-for-gambling-content-video-games) ·
[Industry fact sheet (2024)](https://www.classification.gov.au/sites/default/files/documents/game-guidelines-for-gambling-like-content-fact-sheet.pdf)

For a live update, section 21 of the Classification Act makes a modified game unclassified unless an exception
applies. For the exception in section 6 of the Modifications Instrument, verify that the change meets the
instrument's definition of a minor or technical modification, leaves gameplay materially unchanged, keeps the
original title and is unlikely to change the rating. Obtain a new classification before releasing a modification
outside the exceptions.
[Classification Act 1995, section 21 (February 2025 compilation)](https://www.legislation.gov.au/C2004A04863/2025-02-21/2025-02-21/text/original/pdf#page=59) ·
[Modifications of Computer Games Instrument 2015, section 6 (March 2024 compilation)](https://www.legislation.gov.au/F2015L01078/latest) ·
[Australian Classification, Modifications (accessed December 2026)](https://www.classification.gov.au/for-industry/exemptions-and-modifications/modifications)

#### Brazil

Article 20 of Digital ECA, in force since 17 March 2026, prohibits loot boxes in games directed at or likely
to be accessed by minors, taking the age classification into account. Under Article 23 of the 18 March 2026
decree, verify age and prevent minors from accessing the feature, offer a version without boxes, or block the
feature entirely by default. For the default block, test that the player cannot buy or use a box via an existing
balance, paid key, direct link or linked environment. Hiding the store button leaves those paths open.
[Digital ECA, Article 20 (2025)](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/lei/l15211.htm) ·
[Decree 12.880, Article 23 (March 2026)](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/decreto/d12880.htm) ·
[Ministry technical note 55 (October 2026)](https://www.gov.br/mj/pt-br/assuntos/noticias/mjsp-pede-a-anpd-que-monitore-jogos-eletronicos-com-caixas-de-recompensa-que-nao-implementaram-verificacao-de-idade/NotaTcnican55.pdf/%40%40download/file#page=6)

See [Brazil's child-safety and age-assurance requirements](04-minors-and-wellbeing.md#brazil) for the ANPD timetable.

#### Mainland China

For paid random draws, check truthful disclosure and the conditions of the game's mainland approval. The Ministry
of Culture's 2016 notice required publication of draw probabilities from May 2017 and was repealed in 2019. The
NPPA's December 2023 consultation draft proposed new draw rules. An enacted nationwide successor to the draft's
game-specific random-draw provisions is unverified as of 20 December 2026. General consumer information obligations
apply. Verify current licensing and disclosure requirements locally and prepare to disclose the actual draw odds.
[Ministry of Culture notice (2016)](https://zwgk.mct.gov.cn/zfxxgkml/scgl/202012/t20201206_918193.html) ·
[Repeal notice (2019)](https://zwgk.mct.gov.cn/zfxxgkml/zcfg/gfxwj/202012/t20201204_906343.html) ·
[Repealed documents, entry 49 (2019)](https://zwgk.mct.gov.cn/zfxxgkml/zcfg/gfxwj/202012/W020190927664226135766.doc) ·
[NPPA consultation statement (December 2023)](https://www.nppa.gov.cn/xxfb/ywxx/202312/t20231223_823532.html) ·
[Consumer Rights Protection Law (2013 revision)](https://www.samr.gov.cn/zfjcj/tzgg/art/2023/art_615af9ed6bcd4974bf853dd2e02bc663.html)

#### Japan

The Consumer Affairs Agency explained in 2012 that *kompu gacha*, awarding an extra prize for
completing a prescribed set of distinct randomly obtained items through paid draws, can fall within the
prohibited card-matching method under the existing premium rules. Review collection bonuses and
combination mechanics as well as individual draws.
[CAA interpretation (2012)](https://www.caa.go.jp/policies/policy/representation/fair_labeling/pdf/120518premiums_1.pdf)

#### South Korea

- **Odds.** For covered chance items, disclose item types and odds in-game, on the website and in advertising or
  promotions as applicable. Article 33 has applied since 22 March 2024. Review the decree for exceptions and
  changing odds. Article 33-2, effective 1 August 2025, makes operators liable for loss caused by missing or false
  disclosures unless they prove they acted without intent or negligence. For intentional violations, courts can
  award up to triple the recognized loss. Keep live draw configurations and the corresponding published odds.
  [MCST disclosure guidance (March 2024)](https://www.mcst.go.kr/english/policy/pressView.jsp?pSeq=407) ·
  [Decree, Article 19-2 (2026)](https://www.law.go.kr/lsLinkCommonInfo.do?lspttninfSeq=56614) ·
  [Act 20738, Article 33-2 (January 2025)](https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq=268737&viewCls=lsRvsDocInfoR)
- **Domestic agent.** Since 23 October 2025, covered overseas operators without a Korean address or place of
  business must designate a domestic agent to handle obligations including labeling. Check the decree's revenue,
  installation or Ministry reporting criteria. Act 22085, promulgated on 20 October 2026 and effective on
  21 April 2027, strengthens agent selection, supervision and continuity and adds duties to handle complaints
  and respond to user harm. Some existing designations have a six-month transition. Record the responsible
  operator and agent and verify whether the appointment needs to change.
  [MCST designation guide (October 2025)](https://www.mcst.go.kr/site/s_notice/press/pressView.jsp?pMenuCD=0302000000&pSeq=22052) ·
  [Decree, Article 18-3 (March 2026)](https://www.law.go.kr/lsLinkCommonInfo.do?lspttninfSeq=196539) ·
  [Act 22085 (October 2026)](https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq=291207&viewCls=lsRvsDocInfoR)

#### United States

For real-money purchases or paid-currency conversions, test informed consent, total cost, displayed odds and
parental authorization. The FTC's final Epic Games billing order of March 2023 addressed unauthorized charges.
In January 2025 the US District Court for the Central District of California entered a stipulated order in
*United States v. Cognosphere*, No. 2:25-cv-00447-MCS-PVC, docket entry 8. The order requires Cognosphere to
obtain parental permission for covered purchases by players under 16 and disclose costs and odds. Whenever it
offers a covered draw, Cognosphere must give consumers a way to buy the chance directly in fiat currency,
without buying or exchanging virtual currency, and clearly state the cost of that direct purchase.
The complaint alleged misleading prices and odds and violations of children's privacy law.
[FTC Epic billing order (March 2023)](https://www.ftc.gov/system/files/ftc_gov/pdf/1923203epicgamesfinalconsent.pdf#page=24) ·
[FTC Cognosphere case file (January 2025)](https://www.ftc.gov/legal-library/browse/cases-proceedings/222-3152-cognosphere-llc-us-v) ·
[Entered order, docket entry 8, section II (January 2025, Justia reading copy)](https://docs.justia.com/cases/federal/district-courts/california/cacdce/2:2025cv00447/954513/8)

#### European Union

- **Current consumer law.** For purchased virtual currency, check real-money price display, forced currency
  purchases, withdrawal rights and pressure on vulnerable players against the CPC Network's March 2025 principles.
  The March 2025 *Star Stable Online* action raised concerns about direct appeals to children, time pressure
  and currency prices. The CPC Network also opened a dialogue with Microsoft and Activision Blizzard over
  *Call of Duty Mobile* and *Diablo Immortal* in early 2026. Its tracker lists nine further coordinated actions
  concerning in-game currencies alongside the September 2026 joint statement. The tracker describes suspected
  infringements and dialogues with providers.
  [CPC principles (March 2025)](https://commission.europa.eu/document/download/8af13e88-6540-436c-b137-9853e7fe866a_en?filename=Key%2520principles%2520on%2520in-game%2520virtual%2520currencies.pdf) ·
  [Star Stable announcement (March 2025)](https://ec.europa.eu/commission/presscorner/api/files/document/print/en/ip_25_831/IP_25_831_EN.pdf) ·
  [CPC joint statement (September 2026)](https://commission.europa.eu/document/download/75ff33d4-77a6-4f14-916a-766a8c6c281c_en) ·
  [Commission action tracker (December 2026)](https://commission.europa.eu/topics/consumers/consumer-rights-and-complaints/enforcement-consumer-protection/coordinated-actions/social-media-online-games-and-search-engines_en)
- **Proposals.** The 11 November 2026 Digital Fairness Act proposal is in Parliament's preparatory phase.
  It addresses real-money prices, default restrictions on paid currencies in specified circumstances involving
  minors, disclosure and opt-out for paid random rewards, and access to those rewards by minors. The separate
  17 September 2026 EU KIDS Act proposal also addresses spending safeguards for covered games and app stores.
  See [EU child-safety checks](04-minors-and-wellbeing.md#european-union) for current DSA obligations and the
  KIDS Act's proposed safety-by-design measures.
  [DFA proposal (November 2026)](https://ec.europa.eu/info/law/better-regulation/api/download/090166e536be656f) ·
  [DFA procedure file (December 2026)](https://oeil.europarl.europa.eu/oeil/en/procedure-file?reference=2026%2F0356%28COD%29) ·
  [Commission, KIDS Act explanation (September 2026)](https://digital-strategy.ec.europa.eu/en/faqs/kids-act-explained)

### Store policies and ratings as of December 2026

| Body | What to verify |
| --- | --- |
| Apple App Store | The App Review Guidelines require disclosure of the odds of each type of paid randomized virtual item before purchase. Review the screen users actually see before committing. [Apple, App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/) |
| Google Play | The Developer Program Policy requires clearly disclosed odds in advance and in close, timely proximity to the purchase. Link from the offer and test that disclosure stays available when the offer rotates. [Google Play, Developer Program Policy](https://support.google.com/googleplay/android-developer/answer/18977446?hl=en&rd=1) |
| PEGI | The paid random items label flags purchases whose outcome is unknown beforehand. Under the criteria applied to new submissions from June 2026, games with paid random items receive at least PEGI 16. PEGI began raising ratings to PEGI 16 for a selection of existing digital-only titles in October 2026. Check the specific listing during the rollout. [PEGI labels](https://pegi.info/what-do-the-labels-mean) · [PEGI ratings update (2026)](https://pegi.info/uk/node/103) |
| ESRB | *In-Game Purchases (Includes Random Items)* is an interactive element label for paid randomized items, including purchases with currency bought using real money. Check it independently of the ESRB age category and content descriptors. [ESRB Ratings Guide](https://www.esrb.org/ratings-guide/) |

## How to apply it

1. **Inventory offers.** Record direct payment, each conversion to virtual currency, free routes, paid passes, keys, time limits, trade or transfer, cash-out and effects on play. Identify who can see and buy each offer and under which profile or family settings.
2. **Create a release matrix.** For every market and store, record age groups, rating and descriptor, applicable legal text or policy, status, disclosure point, and the decision to ship, alter, disable or seek local review. Include regional builds, cross-platform entitlements and post-launch updates.
3. **Draft the purchase flow.** Put the price in real money and the actual odds on or next to the confirmation screen. Show the possible outcomes, duplicates, changing odds, limits and conditions. Make any separate currency step visible in the total cost, including required bundles. Verify any market-specific disclosure on the store listing before users download.
4. **Audit the draw.** Derive display values from the same configuration as the live draw. Check probabilities for the exact offer and player state, including shared currency, guarantee counters and a rotating reward pool. Check whether each advertised guarantee is for a particular item or a broader group.
5. **Exercise exceptional cases.** Test an account with an unknown age, a child on a parent's device, regional travel, offers after an update, reverting a transaction and interrupted checkout. Keep a versioned record of disclosures, approvals and live configuration changes.

For a pity system, simulate a player whose last possible qualifying draw activates the guarantee. Repeat with a duplicate, a returning player after a banner change, and a currency purchase that leaves a balance. Verify the total cash required from an empty wallet and the additional cash required from the player's current wallet. A guarantee is easier to explain when it applies to the advertised item and the counter has a predictable carry-over rule.

## Worked example

A hypothetical **roguelite deckbuilder for PC and mobile** considers selling card packs. The proposal has a paid gem balance, duplicates and a guarantee of a rare card after a series of purchases. This caps the wait for the rarity tier. The cost of getting a specific card within that tier remains open. The review logs those conditions and checks whether paid gems, the rating and the storefront listing are consistent across versions.

The team chooses a fixed-price expansion whose card list is visible before checkout. It keeps surprise cards earned inside each run. Players can enjoy uncertainty through play, and a buyer can decide on the expansion using its known contents and price. The test build verifies that child accounts cannot reach a paid draw through menus, featured offers or a shared balance.

For an Australian live update, the same deckbuilder team checks whether adding paid gems as a route to the
existing random packs or adding a playable casino minigame falls within a modification exception. It considers
how each change affects gameplay and the rating. It obtains a new classification for any nonexempt change
before release and verifies the consumer advice on the updated listing.
[Australian Classification, Modifications (accessed December 2026)](https://www.classification.gov.au/for-industry/exemptions-and-modifications/modifications)

## Evidence and limits

Xiao (2023) found paid loot boxes in 82 of 100 iPhone games audited in Belgium in 2022 using a May 2021 top-grossing chart. Xiao, Henderson and Newall (2023) found odds disclosures in 48 of the 75 UK top-grossing iPhone games with first-party loot boxes in their 2021 sample (64.0%). Disclosure quality and prominence varied. These audits describe specific stores and dates. They support testing actual offers and visibility and give limited grounds for estimating today's compliance in a different market. [Belgium audit](https://online.ucpress.edu/collabra/article/9/1/57641/195100/Breaking-Ban-Belgium-s-Ineffective-Gambling-Law) · [UK audit](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0286681)

The independent work published by the UK government in December 2026 found that the industry guidance had been only partly effective and identified variation in the findability and completeness of disclosures. The government's 2022 evidence review documented an association between loot-box spending and gambling-related harms without establishing causality. Put the receipt, controls and probabilities in the path the player actually takes and verify them after launch. [UK independent research (2026)](https://www.gov.uk/guidance/loot-boxes-independent-research-into-industry-led-principles) · [UK evidence review (2022)](https://www.gov.uk/government/calls-for-evidence/loot-boxes-in-video-games-call-for-evidence/outcome/government-response-to-the-call-for-evidence-on-loot-boxes-in-video-games)

## Common mistakes

- Publishing the odds for a rarity tier while advertising a particular item without disclosing its chance.
- Treating a prepaid currency or a paid pass as a free route into the draw.
- Using a generic probability table when prior purchases, duplicates or a reset change this player's odds.
- Treating a parental-control menu, age rating or store review as proof of compliance everywhere.
- Relying on automatic refunds while leaving accidental purchase paths open.

## When not to use it

Prefer a direct purchase when a player is shopping for a specific item. Keep paid random items and their promotions away from minors. Apply the local age-assurance and classification requirements when an adult-only offer is permissible.

For an adult paid draw that passes market and store review, disclose the current odds before payment. Consider a pity system that caps the purchases needed to reach a stated outcome. Show remaining purchases, worst-case real cost for that outcome, and when progress carries over or resets. Treat any guarantee that changes the odds as part of the offer. Keep a direct-purchase option where a guarantee still leaves the desired item uncertain.

## Related

- [Randomness and uncertainty](../game-design/systems/05-randomness-and-uncertainty.md) — preserve surprise in play and make purchase outcomes intelligible.
- [Monetization and live ops](../game-design/systems/08-monetization-and-live-ops.md) — compare paid content, virtual currency and other revenue models.
- [Dark patterns](01-dark-patterns.md) — review promotion, consent and accidental charges.
- [Minors and wellbeing](04-minors-and-wellbeing.md) — design safeguards for child and teen accounts.
- [Channels, fees and rules](../../game-monetization/03-channels-fees-and-rules.md) — what stores and payment channels ask and keep.

## Sources

- Belgian Federal Public Service Justice and Chamber of Representatives — gambling framework, the regulator's 2018 assessment and the 2026 bill and its status. [1999 Gambling Act](https://www.ejustice.just.fgov.be/eli/loi/1999/05/07/1999010222/justel) · [Chamber record of the 2018 findings](https://www.dekamer.be/doc/CCRI/html/56/ic107x.html) · [Bill 56K1922 (2026)](https://www.dekamer.be/flwb/pdf/56/1922/56K1922001.pdf) · [Bill status (December 2026)](https://www.dekamer.be/kvvcr/showpage.cfm?cfm=flwbn.cfm?lang%3DN&dossierID=1922&language=nl&legislat=56&section=%7Cflwb)
- Dutch Council of State (9 March 2022) — judgment on the FIFA penalty order. [Council of State, ECLI:NL:RVS:2022:690 (2022)](https://www.raadvanstate.nl/uitspraken/@130150/202005769-1-a3/)
- UK Parliament, Northern Ireland Assembly, DCMS, ASA and CAP, and the Gambling Commission (1985–2026) — gambling scope, advertising and industry safeguards. [Gambling Act 2005, section 6](https://www.legislation.gov.uk/ukpga/2005/19/section/6) · [Government response (July 2022)](https://www.gov.uk/government/calls-for-evidence/loot-boxes-in-video-games-call-for-evidence/outcome/government-response-to-the-call-for-evidence-on-loot-boxes-in-video-games) · [Betting, Gaming, Lotteries and Amusements (Northern Ireland) Order 1985](https://www.legislation.gov.uk/nisi/1985/1204/contents) · [Betting, Gaming, Lotteries and Amusements (Amendment) Act (Northern Ireland) 2022](https://www.legislation.gov.uk/nia/2022/14/contents) · [ASA and CAP enforcement notice (February 2026)](https://www.asa.org.uk/resource/enforcement-notice-disclosure-of-loot-boxes-in-app-stores.html) · [Gambling Commission, ASA remit in Northern Ireland (2026)](https://www.gamblingcommission.gov.uk/about-us/guide/page/our-role-and-remit-in-northern-ireland) · [DCMS industry guidance update (July 2023)](https://www.gov.uk/guidance/loot-boxes-in-video-games-update-on-improvements-to-industry-led-protections) · [DCMS review (December 2026)](https://www.gov.uk/guidance/loot-boxes-independent-research-into-industry-led-principles) · [Written statement HCWS537 (December 2026)](https://questions-statements.parliament.uk/written-statements/detail/2026-12-04/HCWS537)
- Spanish Congress and Official Gazette (1982–2026) — proposed restrictions, rules on pending business and dissolution. [Congress bill amendments, BOCG 52-4 (December 2025)](https://www.congreso.es/public_oficiales/L15/CONG/BOCG/A/BOCG-15-A-52-4.PDF#page=140) · [Congress Standing Orders, Article 207](https://www.boe.es/buscar/act.php?id=BOE-A-1982-5196#a207) · [Dissolution decree (October 2026)](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-20742)
- USK (criteria applied from January 2023) — usage risks in classification. [USK criteria announcement](https://usk.de/usk-pressemitteilung-umsetzung-neues-jugendschutzgesetz/)
- Australian Government and Australian Classification (1995–2026) — ratings, declassification and exceptions. [Australian Classification guidance (September 2024)](https://www.classification.gov.au/classification-ratings/new-classifications-for-gambling-content-video-games) · [Industry fact sheet (2024)](https://www.classification.gov.au/sites/default/files/documents/game-guidelines-for-gambling-like-content-fact-sheet.pdf) · [Classification Act 1995, section 21 (February 2025 compilation)](https://www.legislation.gov.au/C2004A04863/2025-02-21/2025-02-21/text/original/pdf#page=59) · [Modifications of Computer Games Instrument 2015, section 6 (March 2024 compilation)](https://www.legislation.gov.au/F2015L01078/latest) · [Australian Classification, Modifications (accessed December 2026)](https://www.classification.gov.au/for-industry/exemptions-and-modifications/modifications)
- Presidency of Brazil and Ministry of Justice and Public Security (2025–2026) — scope of the ban and compliance routes. [Digital ECA, Article 20 (2025)](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/lei/l15211.htm) · [Decree 12.880, Article 23 (March 2026)](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/decreto/d12880.htm) · [Ministry technical note 55 (October 2026)](https://www.gov.br/mj/pt-br/assuntos/noticias/mjsp-pede-a-anpd-que-monitore-jogos-eletronicos-com-caixas-de-recompensa-que-nao-implementaram-verificacao-de-idade/NotaTcnican55.pdf/%40%40download/file#page=6)
- Ministry of Culture, Ministry of Culture and Tourism, NPPA and SAMR (2013–2023) — historical rules, repeal, draft and general consumer duties. [Ministry of Culture notice (2016)](https://zwgk.mct.gov.cn/zfxxgkml/scgl/202012/t20201206_918193.html) · [Repeal notice (2019)](https://zwgk.mct.gov.cn/zfxxgkml/zcfg/gfxwj/202012/t20201204_906343.html) ·
[Repealed documents, entry 49 (2019)](https://zwgk.mct.gov.cn/zfxxgkml/zcfg/gfxwj/202012/W020190927664226135766.doc) · [NPPA consultation statement (December 2023)](https://www.nppa.gov.cn/xxfb/ywxx/202312/t20231223_823532.html) · [Consumer Rights Protection Law (2013 revision)](https://www.samr.gov.cn/zfjcj/tzgg/art/2023/art_615af9ed6bcd4974bf853dd2e02bc663.html)
- Consumer Affairs Agency (May 2012) — application of the card-matching prohibition. [CAA interpretation (2012)](https://www.caa.go.jp/policies/policy/representation/fair_labeling/pdf/120518premiums_1.pdf)
- Republic of Korea and MCST (2024–2026) — disclosure, civil liability and domestic agents. [MCST disclosure guidance (March 2024)](https://www.mcst.go.kr/english/policy/pressView.jsp?pSeq=407) · [Decree, Article 19-2 (2026)](https://www.law.go.kr/lsLinkCommonInfo.do?lspttninfSeq=56614) · [Act 20738, Article 33-2 (January 2025)](https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq=268737&viewCls=lsRvsDocInfoR) · [MCST designation guide (October 2025)](https://www.mcst.go.kr/site/s_notice/press/pressView.jsp?pMenuCD=0302000000&pSeq=22052) · [Decree, Article 18-3 (March 2026)](https://www.law.go.kr/lsLinkCommonInfo.do?lspttninfSeq=196539) · [Act 22085 (October 2026)](https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq=291207&viewCls=lsRvsDocInfoR)
- US Federal Trade Commission and US District Court for the Central District of California (2023–2025) — case-specific purchase and disclosure orders. [FTC Epic billing order (March 2023)](https://www.ftc.gov/system/files/ftc_gov/pdf/1923203epicgamesfinalconsent.pdf#page=24) · [FTC Cognosphere case file (January 2025)](https://www.ftc.gov/legal-library/browse/cases-proceedings/222-3152-cognosphere-llc-us-v) · [Entered order, C.D. Cal. No. 2:25-cv-00447-MCS-PVC, docket entry 8 (January 2025, Justia reading copy)](https://docs.justia.com/cases/federal/district-courts/california/cacdce/2:2025cv00447/954513/8)
- CPC Network, European Commission and European Parliament (2025–2026) — principles, enforcement actions and separate legislative proposals. [CPC principles (March 2025)](https://commission.europa.eu/document/download/8af13e88-6540-436c-b137-9853e7fe866a_en?filename=Key%2520principles%2520on%2520in-game%2520virtual%2520currencies.pdf) · [Star Stable announcement (March 2025)](https://ec.europa.eu/commission/presscorner/api/files/document/print/en/ip_25_831/IP_25_831_EN.pdf) · [CPC joint statement (September 2026)](https://commission.europa.eu/document/download/75ff33d4-77a6-4f14-916a-766a8c6c281c_en) · [Commission action tracker (December 2026)](https://commission.europa.eu/topics/consumers/consumer-rights-and-complaints/enforcement-consumer-protection/coordinated-actions/social-media-online-games-and-search-engines_en) · [DFA proposal (November 2026)](https://ec.europa.eu/info/law/better-regulation/api/download/090166e536be656f) · [DFA procedure file (December 2026)](https://oeil.europarl.europa.eu/oeil/en/procedure-file?reference=2026%2F0356%28COD%29) · [Commission, KIDS Act explanation (September 2026)](https://digital-strategy.ec.europa.eu/en/faqs/kids-act-explained)
- Apple, [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/) (accessed December 2026) — pre-purchase odds disclosure.
- Google, [Play Developer Program Policy](https://support.google.com/googleplay/android-developer/answer/18977446?hl=en&rd=1) (accessed December 2026) — odds disclosure timing and placement.
- PEGI, [Label guide](https://pegi.info/what-do-the-labels-mean) (accessed December 2026) — paid random items and current ratings.
- PEGI, [Update to ratings of existing games](https://pegi.info/uk/node/103) (2026) — October rollout.
- ESRB, [Ratings Guide](https://www.esrb.org/ratings-guide/) (accessed December 2026) — interactive element label.
- Leon Y. Xiao, [*Breaking Ban*](https://online.ucpress.edu/collabra/article/9/1/57641/195100/Breaking-Ban-Belgium-s-Ineffective-Gambling-Law) (2023, DOI 10.1525/collabra.57641) — empirical audit of iPhone games in Belgium.
- Leon Y. Xiao, Laura L. Henderson and Philip W. S. Newall, [*What are the odds?*](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0286681) (2023, DOI 10.1371/journal.pone.0286681) — audit of UK odds disclosure before the later industry principles.
