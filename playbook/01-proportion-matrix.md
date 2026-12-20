# Proportion matrix

Use these ratings as starting judgments about fit. Read the row for the job users came to do or the experience players came to have. Assign a rating to each mechanic in its actual context. Use the [elements catalog](../topics/gamification/07-gamification-elements-catalog.md), [game progression](../topics/game-design/systems/02-progression-and-pacing.md), and [monetization and live ops](../topics/game-design/systems/08-monetization-and-live-ops.md) to check the implementation.

| Rating | Decision |
| --- | --- |
| **E** Essential | Verify that the function is covered. Accept a simpler equivalent that delivers the same user or player benefit. |
| **R** Recommended | Test it when a target behavior, pillar, or observed friction calls for it. |
| **O** Optional | Use it only with a specific need, a plausible benefit, and capacity to support it. |
| **K** Overkill | Default to omitting it. Reconsider if evidence supports a benefit the simpler design cannot deliver. |
| **A** Avoid | Exclude it by default. Reconsider only if evidence shows the mechanism addresses the reason listed below and it passes the ethics gate. |

Read the **Drives** column as priorities to investigate. CD1–CD8 follow Yu-kai Chou (2015) in [Octalysis](../topics/gamification/01-octalysis.md). Use the [journey map](../topics/gamification/02-player-journey-and-game-thinking.md) to choose when to support them.

- **M** marks likely access by minors. Verify age exposure, protective defaults, sharing, and spending. Apply this flag to any row if minors can plausibly reach the feature. [Minors and wellbeing](../topics/ethics/04-minors-and-wellbeing.md)
- **F** marks consequential financial decisions. Check the incentive to transact, suitability, and the clarity of fees, risk, and confirmation. Route market-specific questions to the relevant compliance owner. [Dark patterns](../topics/ethics/01-dark-patterns.md) [Financial decision checks](../topics/gamification/10-money-loyalty-and-financial-apps.md#apply-the-money-checks-to-financial-decisions)
- **G** prompts a review of gambling-like mechanics. Apply it to simulated gambling and to random rewards accessible through money, purchased currency, keys, or passes. Check classification for simulated gambling even when it is free and has no cash-out. [Loot boxes and monetization law](../topics/ethics/03-loot-boxes-and-monetization-law.md)
- A dash means the row has no presumptive flag. Check actual audiences, offers, and payment paths in every row. Block mechanics that fail the [ethics gate](../topics/ethics/02-ethical-gamification.md) at any fit rating.

## Apps

| Kind | Points / XP | Badges | Global leaderboards | Friend / cohort leaderboards | Levels | Streaks | Progress meters | Quests / challenges | Virtual currency | Mystery rewards | Narrative / theme | Social features | Reminders / notifications | Timers / scarcity | Loss mechanics | Avatars / customization | Drives | Flags |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Habit and health | O | O | A | O | K | O | R | R | K | K | O | O | R | A | A | O | CD2, CD3, CD4 | — |
| Consumer learning (languages, skills) | R | O | K | O | R | O | E | R | K | O | R | O | R | O | A | O | CD2, CD3, CD7 | — |
| Education for children | O | O | A | K | R | K | E | R | K | K | R | O | O | K | A | O | CD2, CD3, CD7 | M |
| Fitness and sport | O | O | O | R | O | O | R | R | K | K | O | R | O | O | A | O | CD2, CD3, CD5 | — |
| Productivity and personal tools | K | K | A | K | K | O | R | O | K | K | O | O | R | O | A | O | CD2, CD3, CD4 | — |
| B2B SaaS and internal tools | K | K | A | K | K | K | R | O | K | K | K | O | R | O | A | O | CD2, CD3 | — |
| Enterprise training and HR | O | R | A | K | O | K | E | R | K | K | R | O | O | O | A | O | CD1, CD2, CD3 | — |
| Fintech and trading | A | K | A | A | K | A | R | O | K | A | K | K | O | A | A | K | CD2, CD3, CD4 | F |
| Community and Q&A | R | R | K | O | O | K | O | O | K | K | K | E | O | K | O | R | CD1, CD2, CD5 | — |
| Marketplace and e-commerce | O | K | K | K | K | K | R | O | O | A | O | O | O | O | A | O | CD2, CD3, CD4 | G |
| Sustainability and civic | O | O | K | O | K | O | R | R | K | K | R | R | O | O | A | O | CD1, CD2, CD5 | — |

### Essential and avoid reasons by app kind

- **Habit and health · global leaderboards (A).** Comparing different health baselines can expose personal information and reward activity unsuitable for the individual. [Elements catalog](../topics/gamification/07-gamification-elements-catalog.md)
- **Habit and health · timers / scarcity (A).** Urgency around a health behavior can undermine a chosen cadence or legitimate rest. Keep real appointment information factual. [Ethical gamification](../topics/ethics/02-ethical-gamification.md)
- **Habit and health · loss mechanics (A).** Setbacks should lead to a feasible next action and preserve the record of completed work. [Ethical gamification](../topics/ethics/02-ethical-gamification.md)
- **Consumer learning (languages, skills) · progress meters (E).** Learners need a private view of demonstrated skills and what to practice next. A mastery map or milestones can fill this role. [Learning and behavior change](../topics/gamification/09-gamification-for-learning-and-behavior-change.md)
- **Consumer learning (languages, skills) · loss mechanics (A).** Erasing progress or making it costly to resume discourages recovery and obscures actual learning. [Ethical gamification](../topics/ethics/02-ethical-gamification.md)
- **Education for children · global leaderboards (A).** Public rank exposes learners to comparison on unequal opportunities to practice. [Elements catalog](../topics/gamification/07-gamification-elements-catalog.md)
- **Education for children · progress meters (E).** Children need clear, private feedback on what they can do and a legible next step. [Learning and behavior change](../topics/gamification/09-gamification-for-learning-and-behavior-change.md)
- **Education for children · loss mechanics (A).** A child must be able to stop or reach a limit and return with earned progress. [Minors and wellbeing](../topics/ethics/04-minors-and-wellbeing.md)
- **Fitness and sport · loss mechanics (A).** Penalizing absence can make rest or injury recovery feel costly. [Ethical gamification](../topics/ethics/02-ethical-gamification.md)
- **Productivity and personal tools · global leaderboards (A).** Public comparisons turn personal goals into an output contest across unlike tasks. [Elements catalog](../topics/gamification/07-gamification-elements-catalog.md)
- **Productivity and personal tools · loss mechanics (A).** Interruptions are routine. Preserve drafts and make unfinished work easy to resume. [Core loops](../topics/game-design/systems/01-core-loops.md)
- **B2B SaaS and internal tools · global leaderboards (A).** Public ranks expose individual workloads and can reward speed at the expense of accuracy. [Ethical gamification](../topics/ethics/02-ethical-gamification.md)
- **B2B SaaS and internal tools · loss mechanics (A).** Penalties for legitimate interruptions can disrupt required work and its handoff. [Ethical gamification](../topics/ethics/02-ethical-gamification.md)
- **Enterprise training and HR · global leaderboards (A).** Employees have unequal practice opportunities and limited freedom to decline public comparison. [Learning and behavior change](../topics/gamification/09-gamification-for-learning-and-behavior-change.md)
- **Enterprise training and HR · progress meters (E).** Show trainees which required competencies or assessments are still outstanding and how they can demonstrate them. [Learning and behavior change](../topics/gamification/09-gamification-for-learning-and-behavior-change.md)
- **Enterprise training and HR · loss mechanics (A).** Shift changes and legitimate absences should leave practice history intact and keep the path back usable. [Ethical gamification](../topics/ethics/02-ethical-gamification.md)
- **Fintech and trading · points / xp (A).** Points for real transactions can encourage frequency or risk independent of the customer's goal. [Dark patterns](../topics/ethics/01-dark-patterns.md)
- **Fintech and trading · global leaderboards (A).** Public ranks can encourage risk chasing and expose activity across incomparable financial circumstances. [Ethical gamification](../topics/ethics/02-ethical-gamification.md)
- **Fintech and trading · friend / cohort leaderboards (A).** A familiar comparison group can add peer pressure to decisions that carry real financial consequences. [Ethical gamification](../topics/ethics/02-ethical-gamification.md)
- **Fintech and trading · streaks (A).** A transaction streak rewards acting on schedule even when waiting better serves the user. [Meaningful gamification and critiques](../topics/gamification/08-meaningful-gamification-and-critiques.md)
- **Fintech and trading · mystery rewards (A).** Surprise payouts tied to transactions can encourage repeated decisions that put real money at risk. [Reinforcement and variable rewards](../topics/psychology/03-reinforcement-and-variable-rewards.md)
- **Fintech and trading · timers / scarcity (A).** Promotional urgency can crowd out reading and deliberation. Communicate actual terms and deadlines neutrally. [Dark patterns](../topics/ethics/01-dark-patterns.md)
- **Fintech and trading · loss mechanics (A).** Threatened forfeiture can pressure users to transact to protect a prior benefit. [Behavioral economics](../topics/psychology/04-behavioral-economics-for-engagement.md)
- **Community and Q&A · social features (E).** Asking, answering, or collaborating is the core service. Provide an interaction path with privacy and moderation. [Social systems](../topics/game-design/systems/07-social-and-multiplayer.md)
- **Marketplace and e-commerce · mystery rewards (A).** Uncertain purchase-linked perks can hide value and invite repeat spending. [Reinforcement and variable rewards](../topics/psychology/03-reinforcement-and-variable-rewards.md)
- **Marketplace and e-commerce · loss mechanics (A).** Threatening to remove accrued value or access can pressure a purchase. Present legitimate program terms clearly and review them on their merits. [Dark patterns](../topics/ethics/01-dark-patterns.md)
- **Sustainability and civic · loss mechanics (A).** Penalizing absence can punish people whose resources and opportunities to contribute vary. [Ethical gamification](../topics/ethics/02-ethical-gamification.md)

Treat **progress meters** in finance as factual status for a user-chosen goal or a bounded workflow. Treat **quests** in finance as optional practice or education away from real-money actions. Treat **timers / scarcity** rated optional as real deadlines or optional skill tests, with the rules visible in advance. Test recommended XP and badges as fit hypotheses. Measure demonstrated skill and contribution quality directly. [Elements catalog](../topics/gamification/07-gamification-elements-catalog.md#progress-and-recognition) · [Dark patterns](../topics/ethics/01-dark-patterns.md)

## Games

Rate **energy / stamina** that limits entry or continued play across sessions. Review tactical resources spent within a turn or encounter through [economy design](../topics/game-design/systems/03-economy-design.md). Rate paid or purchase-linked **loot boxes / gacha** separately from earned drops, procedural generation, and other [gameplay randomness](../topics/game-design/systems/05-randomness-and-uncertainty.md).

| Kind | Meta-progression | Energy / stamina | Loot boxes / gacha | Battle pass | Ads | Daily login rewards | Leaderboards | Difficulty options / assists | Live events | Social / guild features | Cosmetics shop | Drives | Flags |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Premium indie (PC / console) | O | A | A | K | A | K | O | R | K | O | O | CD2, CD3, CD7 | — |
| Premium mobile | O | A | A | K | A | K | O | R | K | O | O | CD2, CD3, CD7 | — |
| Free-to-play casual mobile | R | O | A | O | O | O | O | R | O | O | O | CD2, CD3, CD7 | G |
| Free-to-play competitive multiplayer | R | A | A | O | K | O | R | R | O | R | R | CD2, CD3, CD5 | G |
| Single-player strategy | O | A | A | K | K | K | O | E | K | O | K | CD2, CD3, CD7 | — |
| Roguelite | E | A | A | K | K | K | O | R | O | O | O | CD2, CD3, CD7 | — |
| Narrative | O | A | A | K | A | K | K | R | K | O | O | CD1, CD3, CD7 | — |
| Cozy | R | A | A | A | A | K | K | R | O | O | O | CD3, CD4, CD5 | — |
| Games for children | O | A | A | A | A | A | K | E | O | O | K | CD2, CD3, CD7 | M, G |

### Essential and avoid reasons by game kind

- **Premium indie (PC / console) · energy / stamina (A).** A session gate interrupts access to the purchased core game. [Monetization and live ops](../topics/game-design/systems/08-monetization-and-live-ops.md)
- **Premium indie (PC / console) · loot boxes / gacha (A).** Paid chance adds repeat-spend pressure to a purchased experience. [Loot-box law](../topics/ethics/03-loot-boxes-and-monetization-law.md)
- **Premium indie (PC / console) · ads (A).** Commercial interruptions can break pacing and compromise the value of upfront access. [Monetization and live ops](../topics/game-design/systems/08-monetization-and-live-ops.md)
- **Premium mobile · energy / stamina (A).** An access gate blocks short play opportunities after the player has paid for access. [Casual mobile, idle, and quiz games](../topics/game-design/genres/04-casual-mobile-idle-and-quiz.md)
- **Premium mobile · loot boxes / gacha (A).** Repeated paid draws obscure the total cost of obtaining wanted content beyond the upfront price. [Loot-box law](../topics/ethics/03-loot-boxes-and-monetization-law.md)
- **Premium mobile · ads (A).** Ad interruptions consume the short session the player paid to use. [Monetization and live ops](../topics/game-design/systems/08-monetization-and-live-ops.md)
- **Free-to-play casual mobile · loot boxes / gacha (A).** A short replay loop paired with paid chance can encourage spend beyond intent. Test direct or earned selection. [Variable rewards](../topics/psychology/03-reinforcement-and-variable-rewards.md)
- **Free-to-play competitive multiplayer · energy / stamina (A).** A match-entry gate separates parties and makes practice opportunity depend on a refilling balance. [Social systems](../topics/game-design/systems/07-social-and-multiplayer.md)
- **Free-to-play competitive multiplayer · loot boxes / gacha (A).** Players can face repeat-spend pressure, and power from draws undermines comparable access to competitive tools. [Monetization and live ops](../topics/game-design/systems/08-monetization-and-live-ops.md)
- **Single-player strategy · energy / stamina (A).** A session gate cuts a planning sequence off an external clock, independent of in-game trade-offs. [Strategy and 4X](../topics/game-design/genres/01-strategy-and-4x.md)
- **Single-player strategy · loot boxes / gacha (A).** Paid random access can replace deliberate planning and earned access to strategic options. [Economy design](../topics/game-design/systems/03-economy-design.md)
- **Single-player strategy · difficulty options / assists (E).** Provide a path to learn system complexity and a way to challenge mastery. Scenarios or settings can supply the range. [Balance](../topics/game-design/systems/04-balance.md)
- **Roguelite · meta-progression (E).** Specify what persists across the defining run reset, such as options, knowledge recorded by the game, or story. Keep permanent power optional. [Roguelikes and roguelites](../topics/game-design/genres/02-roguelikes-and-roguelites.md)
- **Roguelite · energy / stamina (A).** A retry gate blocks using a freshly learned lesson in the next run. [Roguelikes and roguelites](../topics/game-design/genres/02-roguelikes-and-roguelites.md)
- **Roguelite · loot boxes / gacha (A).** Buying another chance after a loss adds spending pressure to the run's learning and reset cycle. [Variable rewards](../topics/psychology/03-reinforcement-and-variable-rewards.md)
- **Narrative · energy / stamina (A).** An external refill determines when the story can continue and can sever setup from payoff. [Narrative design](../topics/game-design/craft/04-narrative-design.md)
- **Narrative · loot boxes / gacha (A).** Paid chances make access to expected story or characters unpredictable and costly. [Loot-box law](../topics/ethics/03-loot-boxes-and-monetization-law.md)
- **Narrative · ads (A).** Forced commercial interruptions can disrupt attention at a consequential story beat. [Monetization and live ops](../topics/game-design/systems/08-monetization-and-live-ops.md)
- **Cozy · energy / stamina (A).** Session quotas take pacing away from players in a game centered on a self-directed routine. [Ethical gamification](../topics/ethics/02-ethical-gamification.md)
- **Cozy · loot boxes / gacha (A).** Paid chance can turn optional collection and expression into spending pressure. [Variable rewards](../topics/psychology/03-reinforcement-and-variable-rewards.md)
- **Cozy · battle pass (A).** Expiring rewards can make self-directed play feel like a scheduled obligation. [Monetization and live ops](../topics/game-design/systems/08-monetization-and-live-ops.md)
- **Cozy · ads (A).** Commercial interruptions compete with calm, player-chosen pacing. [Monetization and live ops](../topics/game-design/systems/08-monetization-and-live-ops.md)
- **Games for children · energy / stamina (A).** Refillable play gates can pressure return or purchase. Use protective break and session controls. [Minors and wellbeing](../topics/ethics/04-minors-and-wellbeing.md)
- **Games for children · loot boxes / gacha (A).** Keep paid chance and its promotion away from children, including alternate currency and shared-device paths. [Minors and wellbeing](../topics/ethics/04-minors-and-wellbeing.md)
- **Games for children · battle pass (A).** Expiring paid goals can tie progression to spending and regular attendance beyond the child's control. [Minors and wellbeing](../topics/ethics/04-minors-and-wellbeing.md)
- **Games for children · ads (A).** Ads introduce commercial prompts into play. Rewarded ads also tie in-game value to viewing. [Minors and wellbeing](../topics/ethics/04-minors-and-wellbeing.md)
- **Games for children · daily login rewards (A).** Attendance rewards create pressure to return around schedules a child may not control. [Minors and wellbeing](../topics/ethics/04-minors-and-wellbeing.md)
- **Games for children · difficulty options / assists (E).** Provide an accessible route through the core activity for the intended range of skills and access needs. [UX and accessibility](../topics/game-design/craft/05-ux-and-accessibility.md)

For competitive games, put assists that change the rules in solo practice or clearly defined competition settings. Apply input and presentation accessibility across modes. Rank competitive results on comparable terms. [Social systems](../topics/game-design/systems/07-social-and-multiplayer.md) · [UX and accessibility](../topics/game-design/craft/05-ux-and-accessibility.md)

## Detect the product kind

1. **Identify the primary job.** From a repository, start with the README, design docs, user-facing routes or scenes, and rules for a representative task or session. From a store page, inspect the promise, screenshots, age information, price and purchases. From a description, extract what the intended user does and why. Record the sources, version if known, and evidence for the dominant job. [Player journey](../topics/gamification/02-player-journey-and-game-thinking.md) · [Core loops](../topics/game-design/systems/01-core-loops.md)
2. **Choose app or game and select the row governing the feature.** For apps, use the core user outcome and participation context. A required professional workflow points to B2B, instruction for employees to enterprise training, and handling orders or assets with real-money consequences to fintech. A workflow that only moves money as a side effect, such as expense reimbursement or payroll, stays in its own row; apply the F checks to its claim and payment errors. For games, establish platform, upfront versus ongoing revenue, dominant loop, genre, and audience. [Player Centered Design](../topics/gamification/04-werbach-6d-and-player-centered-design.md) · [Monetization and live ops](../topics/game-design/systems/08-monetization-and-live-ops.md)
3. **Resolve overlaps by mechanic.** Use the genre row for fit with the core experience and the business model row for revenue or live operations. For an app with distinct jobs, use the row for the feature's job. If constraints conflict, take the more protective rating for the affected audience or context, and record the reason. Apply child and financial protections wherever exposure exists. [Design pillars](../topics/game-design/foundations/08-pillars-and-player-fantasy.md) · [Minors and wellbeing](../topics/ethics/04-minors-and-wellbeing.md) · [Dark patterns](../topics/ethics/01-dark-patterns.md)
4. **Declare the result.** Output kind, secondary context if it changes a rating, fit evidence, flags, and confidence. Ask about ambiguous jobs, age access, markets, or revenue when those answers change the recommendation. Use a labeled provisional row if necessary and hold affected high-risk mechanics until the uncertainty is resolved. [Ethical gamification](../topics/ethics/02-ethical-gamification.md) · [Loot-box law](../topics/ethics/03-loot-boxes-and-monetization-law.md)

### Apps with a playable game

Choose the lead by the requested deliverable. Use [game concept or review](04-game-concept-procedure.md) for the playable experience, [gamification design or audit](02-gamify-procedure.md) for the app behavior, and the [decision matrix](../synthesis/decision-matrix.md) for one focused question.

When the two loops affect each other, apply both procedures to that dependency. Record the app benefit and qualifying behavior, how it changes access or stakes in the game, and whether declining, missing, or disputing credit affects either experience. Check app fit and the app ethics gate, then check the playable loop, progression, fairness, and game ethics gate. In the lead artifact, record the outcomes to test on each side and the decision for any shared mechanic.
