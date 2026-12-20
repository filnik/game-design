# Minors and wellbeing

**Reviewed:** 2026-12-20 · **Applies to:** both · **Level:** practice

> Use age-appropriate design when children or teenagers are likely to encounter a game or gamified feature. Start with protective defaults and make stopping easy without erasing progress or making a child responsible for others' losses. Evaluate pressure, spending, privacy and the child's ability to control play alongside session duration.

## The idea

A design review for minors begins with the realistic audience. Children may arrive through a shared device, a friend invitation, a family account or a storefront that reaches a broader audience than the publisher intended. A feature that feels optional to an adult can carry more weight for a child who depends on others for purchases, has less privacy, or cannot readily assess a commercial message.

Design for a child who needs to stop immediately, an adolescent who wants control over social visibility, and a guardian who needs understandable purchase and safety controls. Consider these needs together. Parental controls work best when children can see whether monitoring is active and have a practical way to seek help themselves.

### Regulatory references as of December 2026

| Market | Status and implications |
| --- | --- |
| United Kingdom | The ICO's statutory Age-appropriate Design Code came into force on 2 September 2020, with its transition ending on 2 September 2021. It guides compliance with data-protection law for relevant online services likely to be accessed by children. Relevant standards cover best interests, a data protection impact assessment, risk-based age recognition, clear privacy explanations, high-privacy defaults, data minimization, profiling and parental controls. Standard 13 calls for avoiding nudges that lead children to give unnecessary personal data or weaken privacy protections. Use the code to audit what points, prizes and progress prompts ask children to disclose. [ICO code (2020)](https://ico.org.uk/media/for-organisations/guide-to-data-protection/ico-codes-of-practice/age-appropriate-design-a-code-of-practice-for-online-services-2-1.pdf#page=12) |
| European Union | The Digital Services Act is in force and generally applies since February 2024. Article 28 requires covered online platforms accessible to minors to take appropriate and proportionate measures to ensure a high level of privacy, safety and security. It bars profiling-based ads using personal data when the platform is aware with reasonable certainty that the recipient is a minor. The article does not require processing extra personal data solely to establish age. Check platform scope and the small-provider exception under Article 19. [DSA (2022)](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32022R2065) |
| European Union, Commission guidance | The Commission published its Article 28 guidelines in 2025. They guide implementation of the DSA obligations. They address safety and privacy defaults, age assurance appropriate to the risk, disabling features such as streaks that can contribute to excessive use by default, putting breaks and other controls within reach, and protecting minors from paid loot boxes and other manipulative commercial designs. Apply them to covered services and check how the recommendations fit the service's risks. [Commission guidelines (2025)](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=OJ%3AC_202505519#page=26) |
| United States | The FTC's amended COPPA Rule was published on 22 April 2025, took effect on 23 June 2025, and generally required compliance by 22 April 2026. It applies to covered child-directed online services and to other covered operators with actual knowledge that they collect personal information online from a child under 13. The amendments include separate verifiable parental consent for third-party disclosures unless integral to the service, data retention limits, and security program requirements. Safe Harbor programs had earlier deadlines of 21 July 2025 for public participant lists and 22 October 2025 for initial reports and proposed guideline updates. [Federal Register final rule (2025)](https://www.govinfo.gov/content/pkg/FR-2025-04-22/html/2025-05904.htm) |
| Mainland China | The National Press and Publication Administration's 2021 notice is in force for online game services. It restricts providers to allowing players under 18 to play from 20:00 to 21:00 on Fridays, Saturdays, Sundays and statutory holidays, and requires verified real-name registration and login. Build this into scheduling and account flows for the mainland release where applicable. [NPPA notice (2021)](https://www.nppa.gov.cn/xxfb/tzgs/202108/t20210830_666285.html) |

## How to apply it

1. **Map who can reach the feature.** Record the intended and likely age ranges by region and store. Include unauthenticated users, family accounts, shared devices and accounts whose age is unknown. Evaluate proportionate age assurance and prefer the least data needed for the applicable requirements.
2. **List what happens during and after a session.** Cover push notifications, autoplay, events, guild obligations, status, purchases and paid random rewards. For each, describe what changes when a child walks away, a guardian imposes a limit or an app is suspended mid-action.
3. **Choose protective defaults.** Start with private profiles, appropriately restricted contact, limited notifications, minimized data, and purchase protections. Apply age-appropriate controls wherever a child can encounter a feature, including features exposed through social invitations and marketing surfaces.
4. **Design a safe stopping point.** Save progress frequently enough to stop at a reminder or limit. Show time in the session and offer a break at a natural boundary. Keep an immediate exit available when the next boundary is still far away. Disable streak pressure and preserve earned progress.
5. **Design child and guardian controls together.** Provide easy ways to see time and spending, set limits, approve allowed purchases where applicable, restrict communication and report harm. Show children what a guardian can see and where to ask for help. Use plain language suited to the child's age.
6. **Test and document the failure cases.** Try a device handoff, incorrect age status, interrupted purchases, lost connectivity, changed device time, a missed event, and resumption after a limit. Verify server and client behavior where protections depend on both. Document exceptions, escalation routes, how to reverse errors, and who reviews the evidence before release.

### Healthy-engagement rules

| Feature | Design rule | Behavior to verify |
| --- | --- | --- |
| Time reminders and breaks | Use a neutral reminder and offer both a break and immediate exit. Put breaks before a new commitment and after meaningful units of play. | At the prompt, a child can leave with earned progress saved. Repeat sessions keep the reminder setting. |
| Streaks | Keep them off by default for minors. Prefer a private progress history, flexible goals or a nonpunitive routine, without social shame, purchasable repair or loss of earned progress. | A missed day retains completed work and leaves the next activity available without payment or a warning to peers. |
| Notifications | Avoid urgency tied to sleep hours or to missing an ordinary day. Make prompts easy to silence and respect quiet hours. | Opting out carries across routine app updates and repeated visits. |
| Social features | Limit unsolicited contact and design teams to tolerate an absence. Provide child-accessible blocking and reporting. | Leaving or taking a break neither broadcasts the reason nor imposes a penalty on teammates. |
| Spending | Separate play and checkout. Keep paid random items and their promotion away from minors. Apply age-appropriate approvals and present actual prices before commitment. | No direct link or alternate currency flow exposes a blocked purchase. |
| Guardian settings | Make controls discoverable, tell the child when monitoring is active and show when limits or preferences take effect. | In a family account, the adult can adjust permitted controls and the child can see the effect on their own session. |

Measure how often people stop successfully, resume deliberately after a break, hit a purchase error, or experience pressure or unwanted contact. Look at these alongside task completion and sustained benefit. Collect only what can support a defined product decision, and keep it for a defined period.

### Test likely failure points

| Scenario | Passing behavior |
| --- | --- |
| A child uses a device where an adult has just finished playing. | Cached adult settings, shown offers and payment authority clear on profile switch. |
| Play reaches a time limit during a mission or interactive lesson. | The child can stop immediately and later recover meaningful progress. |
| Age status changes or becomes unavailable after a server error. | The account receives protective defaults for features gated by age while the team resolves the issue. |
| A child receives a friend invitation with a direct link to an adult feature. | The same eligibility and contact rules apply from the link as from the main menu. |
| A child wants help with unwanted contact or a purchase. | They can reach plain-language controls from the relevant screen and know what will be shared. |
| A guardian changes a control while the child is in play. | Both can tell when it takes effect, and ending or resuming play is predictable. |

Review the flows with child-safety specialists and test language and controls with age-appropriate participants where feasible. Ask participants to show how they would stop, mute a reminder or block contact. Include participants who use assistive technology or share devices.

Require a clear decision on launch when a control fails. Record who can disable the feature, whether the affected state can be restored and what signal will show that the fix works. Test again when the team changes the reward schedule or adds a new shop or event.

## Worked example

A hypothetical **cozy farming and crafting game** wants players to check their gardens and contribute to a community market. The original proposal lets crops wither after a missed real-world day and sends a reminder that neighbors are waiting. A child who stops during a school week risks losing work and feeling responsible for the team.

The team makes crops advance with play or stay ready to harvest. Community contributions are optional and the game can save at any time. It shows a neutral reminder after a meaningful play interval and offers a direct route to save and exit. On a shared device, the test team switches from an adult to a child profile before opening the market and checks that privacy, social and purchase protections apply immediately. After a long gap, the child sees their saved progress and can resume normally.

## Evidence and limits

### Gaming disorder

Under the WHO's ICD-11 criteria for gaming disorder, a person has trouble controlling how they play, gives gaming precedence over everyday activities, and keeps playing or plays more despite the harm. The pattern must seriously disrupt an area of life such as school, family or relationships. The WHO's 2024 clinical manual specifies that the pattern normally lasts at least 12 months and allows a shorter period in severe cases meeting all other requirements. Use these criteria to understand why consequences and impaired control matter. A product team should evaluate whether its design increases pressure and support access to help without diagnosing users. [WHO clinical manual (2024)](https://www.who.int/publications/i/item/9789240077263?trk=article-ssr-frontend-pulse_little-text-block) · [WHO gaming disorder FAQ](https://www.who.int/standards/classifications/frequently-asked-questions/gaming-disorder)

### What playtime studies can tell you

Vuorre et al. (2022) linked six weeks of game telemetry from seven games for 38,935 active adult players to repeated self-reports of wellbeing. They found little evidence of a practically meaningful average short-term relationship between time spent playing and wellbeing in that sample. Motivations to play showed associations with wellbeing. The study has limited coverage of minors, long-term outcomes and risks concentrated in specific groups or mechanics. [Vuorre et al. (2022)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9326284/)

Johannes et al. (2021) found a small positive association in a different sample using objective playtime from two games. Game selection, who agreed to participate, and observational methods limit the conclusions. The studies give reasons to look beyond a single session-length target and test whether a specific feature changes play in a way that matters to its audience. [Johannes et al. (2021)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8074794/)

Zendle et al. (2023) used game telemetry to study China's 2019 playtime restrictions and checked the 2021 changes in a sensitivity analysis. They found no evidence of reduced heavy play in the accounts they examined. Karhulahti et al. (2026) point out that the telemetry lacked age information, so the study could only describe changes across accounts of unknown age. Evaluate a time limit's enforcement and its effects on children's wellbeing as separate questions. [Zendle et al. (2023)](https://findresearcher.sdu.dk/ws/portalfiles/portal/243359137/s41562_023_01669_8_1_.pdf#page=2) · [Karhulahti et al. (2026)](https://online.ucpress.edu/collabra/article/12/1/161080/218280/No-Evidence-That-Chinese-Playtime-Mandates-Reduced)

## Common mistakes

- Using a marketing age label to skip checking who can realistically access the experience.
- Offering a break button after the player has already committed to a team event or a long round.
- Sending reminders that tie a child's absence to loss of earned items or status.
- Collecting more identity or activity data than the protective feature needs.
- Evaluating a time reminder only by whether it reduces minutes, with no check that stopping and resuming work.
- Putting the guardian in charge of every action while leaving the child unable to mute, leave, block or seek help.

## When not to use it

- Use local legal and privacy review to determine whether a specific service is covered and how to implement age assurance. The table supports an initial design review.
- Use clinical sources and qualified professionals for assessment of a person's health. Product telemetry supports feature evaluation and user controls.
- Omit a mechanic when its intended effect depends on a child's fear of missing out, loss of prior work or pressure from peers.

## Related

- [Ethical gamification](02-ethical-gamification.md) — design consent, meaningful goals and easy exits.
- [Loot boxes and monetization law](03-loot-boxes-and-monetization-law.md) — review paid randomness, account age and ratings.
- [Dark patterns](01-dark-patterns.md) — inspect pressure, accidental choices and barriers to stopping.
- [UX and accessibility](../game-design/craft/05-ux-and-accessibility.md) — check that controls are easy to find, understand and operate.

## Sources

- UK Information Commissioner's Office, [*Age appropriate design: a code of practice for online services*](https://ico.org.uk/media/for-organisations/guide-to-data-protection/ico-codes-of-practice/age-appropriate-design-a-code-of-practice-for-online-services-2-1.pdf#page=12) (2020) — scope, timing, data protection and nudge standards.
- European Parliament and Council, [*Digital Services Act*](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32022R2065) (2022) — online platform obligations toward minors.
- European Commission, [*Guidelines on measures to ensure a high level of privacy, safety and security for minors online*](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=OJ%3AC_202505519#page=26) (2025) — guidance under Article 28 on defaults, excessive use and commercial practices.
- US Federal Trade Commission, [*Children's Online Privacy Protection Rule*](https://www.govinfo.gov/content/pkg/FR-2025-04-22/html/2025-05904.htm) (final rule, 2025) — amendments and compliance dates.
- National Press and Publication Administration, [Notice on preventing minors from becoming addicted to online games](https://www.nppa.gov.cn/xxfb/tzgs/202108/t20210830_666285.html) (2021) — playtime and registration requirements.
- World Health Organization, [*Clinical descriptions and diagnostic requirements for ICD-11 mental, behavioural and neurodevelopmental disorders*](https://www.who.int/publications/i/item/9789240077263?trk=article-ssr-frontend-pulse_little-text-block) (2024) — clinical criteria and duration.
- World Health Organization, [Gaming disorder FAQ](https://www.who.int/standards/classifications/frequently-asked-questions/gaming-disorder) — diagnostic description and functional impairment.
- Matti Vuorre et al., [*Time spent playing video games is unlikely to impact well-being*](https://pmc.ncbi.nlm.nih.gov/articles/PMC9326284/) (2022, DOI 10.1098/rsos.211839) — longitudinal adult play telemetry and wellbeing.
- Niklas Johannes, Matti Vuorre and Andrew K. Przybylski, [*Video game play is positively correlated with well-being*](https://pmc.ncbi.nlm.nih.gov/articles/PMC8074794/) (2021, DOI 10.1098/rsos.202049) — observational telemetry from two games.
- David Zendle et al., [*No evidence that Chinese playtime mandates reduced heavy gaming in one segment of the video games industry*](https://findresearcher.sdu.dk/ws/portalfiles/portal/243359137/s41562_023_01669_8_1_.pdf#page=2) (2023, DOI 10.1038/s41562-023-01669-8) — account-level telemetry under playtime restrictions.
- Veli-Matti Karhulahti et al., [*“No Evidence That Chinese Playtime Mandates Reduced Heavy Gaming”: Zendle et al. (2023) Cannot Support Its Claims Due to a Flawed Design*](https://online.ucpress.edu/collabra/article/12/1/161080/218280/No-Evidence-That-Chinese-Playtime-Mandates-Reduced) (2026, DOI 10.1525/collabra.161080, methodological commentary) — limits of inferring effects on minors from age-unknown accounts.
