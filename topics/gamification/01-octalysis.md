# Octalysis

**Reviewed:** 2026-12-20 · **Applies to:** both · **Level:** practice

> Yu-kai Chou's Octalysis maps reasons people might act to design patterns that could support those motives. Use it to audit a specific journey or to design and test a change around a desired behavior. Treat the octagon as a record of hypotheses and the observations behind them.

## The idea

Chou published the framework on his site in 2012 and developed it in *Actionable Gamification* (2015).
Packt published an edition in 2019. The framework places eight psychological Core Drives around an
octagon. A feature can activate several drives, and its effect can change with the rules, the audience,
and the moment in the journey.

### Core Drives and selected Game Techniques

Chou's Game Techniques are named design patterns with reference numbers. The numbers identify patterns
across the catalog. They carry no priority or strength. Chou groups patterns around the drives they often
activate. Use a technique to express a testable idea about a behavior and its feedback, and check what
people experience in context.

| Core Drive | What it can feel like | Selected techniques and how to use them |
| --- | --- | --- |
| 1. Epic Meaning & Calling (Chou, 2015) | My action contributes to something larger than my own score. | **Narrative (#10)** gives the action a reason within a story. **Humanity Hero (#27)** makes a genuine contribution to others visible. Chou, 2015. |
| 2. Development & Accomplishment (Chou, 2015) | I'm getting better and have earned this milestone. | **Progress Bars (#4)** show progress toward a concrete goal. **Status Points (#1)** make accumulation legible. Credit meaningful progress so the display reflects something users value. Chou, 2015. |
| 3. Empowerment of Creativity & Feedback (Chou, 2015) | I can try my own approach and see what it changes. | **Plant Picker (#11)** gives distinct options with real trade-offs. **Milestone Unlock (#19)** opens a new capability after a useful accomplishment. Chou, 2015 and 2021. |
| 4. Ownership & Possession (Chou, 2015) | This is mine and I want to improve or complete it. | **Build-From-Scratch (#43)** lets users shape a useful artifact. **Collection Sets (#16)** let users assemble a coherent set at their own pace. Chou, 2015. |
| 5. Social Influence & Relatedness (Chou, 2015) | I belong here, can help, or can see how my performance compares. | **Group Quests (#22)** make contributions add up to a shared result. **Mentorship (#61)** gives a newcomer guidance from someone with experience. Match people by consent and make solo participation viable. Chou, 2021. |
| 6. Scarcity & Impatience (Chou, 2015) | I want an opportunity that I cannot use right now. | **Appointment Dynamics (#21)** tie an activity to a scheduled occasion. **Dangling (#44)** previews an option that becomes available later. Use accurate availability and allow users to skip nonessential opportunities. Chou, 2015 and van Mechelen and Chou, 2017. |
| 7. Unpredictability & Curiosity (Chou, 2015) | I want to see what happens next. | **Easter Eggs (#30)** provide a small surprise for exploration. **Oracle Effect (#71)** invites a prediction and a later check, such as guessing the outcome of a puzzle move. Chou, 2015 and van Mechelen and Chou, 2017. |
| 8. Loss & Avoidance (Chou, 2015) | I want to protect something I value or prevent a setback. | **Protector Quest (#36)** gives the player something to keep safe in a clearly bounded challenge. **Sunk Cost Prison (#50)** describes keeping users through threatened loss of their accumulated work. Flag this pattern in audits and look for ways to preserve progress and support exit. Van Mechelen and Chou, 2017. |

Chou (2015) also describes a hidden ninth drive, **Sensation**, for the pleasure of the sensory experience
itself, such as a satisfying sound or tactile response. Record it alongside the scorecard in a comment.
The main octagon scores psychological motives. A gratifying click can provide sensation and also signal
successful execution.

### The two axes

- **White Hat and Black Hat** describe how motivation tends to feel. In Chou's 2015 framework, drives
  1–3 sit at the top and tend to support purpose, accomplishment, and agency. Drives 6–8 sit at the bottom
  and can exert pull through scarcity, uncertainty, or threatened loss. Ownership and social influence
  (drives 4–5) sit between them. The ethical question depends on the implementation. A transparent limit
  in an optional game can create tension. A fabricated deadline on a purchase can mislead.
- **Left Brain and Right Brain** are Chou's diagram metaphors (2015). The left side, drives 2, 4, and 6,
  tends toward extrinsic goals or things to obtain. The right side, drives 3, 5, and 7, tends toward
  interest in the activity, relationships, and discovery. Meaning and avoidance sit on the vertical
  axis. Use the labels as shorthand for design tendencies. A real user's reasons can cross the axes,
  and [Self-Determination Theory](../psychology/01-self-determination-theory.md) offers a finer account
  of how users can internalize goals.

Ask whether people still have a reason to continue if urgency subsides or external rewards end. Check
[whether an early effect declines with continued exposure](../psychology/06-gamification-evidence.md#measure-time-value-and-harm).
Chou (2015) suggests that external incentives can help people try something and that the
activity needs its own value to sustain engagement. In Discovery, present the value honestly. In
Onboarding, let users experience it directly. In Scaffolding and Endgame, invest in meaningful challenge,
choice, relationships, and contribution. Keep any pressure proportional, transparent, and easy to leave.
Review anxiety, unwanted checking, and resumption after a break alongside completion or return.

### Levels of application

| Level | What it adds |
| --- | --- |
| 1. Overall profile (Chou, 2015 and 2026) | Map drives across an experience for one stated audience and goal. Compare what the product offers with what users say and do. |
| 2. Journey phases (Chou, 2015 and 2026) | Draw a profile for **Discovery** (decide to try), **Onboarding** (learn and get a first win), **Scaffolding** (repeat the core activity and improve), and **Endgame** (find value once the experience is familiar). |
| 3. Player types (Chou, 2015 and 2026) | Repeat the phase profiles for meaningful user groups. Chou illustrates this with Bartle's types. Use observed goals, roles, or behaviors when they explain differences in your own audience. |
| 4. Detailed experience (Chou, 2026) | Zoom in on specific actions and micro-interactions. Trace the paths and feedback that deliver or undermine motivation. |
| 5. Wider system (Chou, library reviewed December 2026) | Chou's library describes portfolio-level strategy across products. His advanced framework article also describes the upper levels in terms of metagame architecture and cultural context. Public descriptions give direction and few operational details. |

### Strategy Dashboard

Chou's Strategy Dashboard (2015, 2021) gives a design team the inputs for a proposal.

| Field | What to write |
| --- | --- |
| Business metrics | The outcome the organization wants, its baseline and evaluation window, and the user benefit that justifies the objective. |
| Users | The people doing the activity, their reasons, constraints, and relevant journey phases. Document what research supports any groups you use. |
| Desired actions | Observable behaviors in sequence, with conditions for quality and signs of genuine success. |
| Feedback mechanics | What users see or hear before, during, and after the action, including how they understand a failure or recover from it. |
| Incentives and rewards | What users receive, what triggers it, whether it is optional, and how its effect could change over time. Include the inherent benefit of the task. |

## How to apply it

### Audit an existing app

1. **Set the scope.** Choose the product version, audience, desired action, phase, and question. Start with
   an overall profile and split by phase or group when observations warrant it.
2. **Trace actual use.** Walk the production flow, observe users, and check event data or support themes.
   Note the cue, action, feedback, and likely motive at each meaningful step. Include barriers, pressure,
   accessibility issues, and ordinary reasons to stop.
3. **Score each drive and record confidence.** Chou (2026) scores each drive from 0 to 10. For repeatability,
   agree on anchors before scoring. For example, 0 means no observed support after checking the relevant
   path and 10 means the drive is central and consistently supported in the audited experience
   (team anchors adapted from Chou, 2026). Mark missing evidence as unknown. Record the score, feature,
   evidence for and against the interpretation, and confidence. Have reviewers reconcile disagreements.
4. **Read the shape alongside the journey.** Chou's optional total squares and sums the drive scores
   (2026), emphasizing peaks. Use this practitioner heuristic to compare judgments under the same rubric.
   It has no established interpretation as a validated motivation scale. Prioritize a specific user
   obstacle or a risk even when the overall shape appears strong.
5. **Leave an audit record.** Keep the scorecard, the most consequential transition, and a short list
   of changes with outcomes and guardrails. Distinguish observed feature use from inferred motivation.

### Design a new feature

1. **Fill the Dashboard.** Identify the user benefit, the phase and audience, and the behavior to support.
   Check that people have the ability, time, and access to act.
2. **Choose a hypothesis.** Explain why the target users would care. Choose a pattern that supports that
   motive and sketch what users see when they succeed, make a mistake, or return later.
3. **Prototype and check proportionality.** Compare with a simpler version of the core task. Inspect
   pressure, opt-out, accessibility, and whether progress is recoverable. Use the
   [proportion matrix](../../playbook/01-proportion-matrix.md) and review any pressure against
   [ethical gamification](../ethics/02-ethical-gamification.md).
4. **Test and revisit.** Compare behavior and experience with the baseline across meaningful opportunities
   to return. Monitor side effects and test for novelty decay during continued exposure. Where feasible,
   measure again after the reward ends. Revise the profile when evidence changes and keep or retire the
   mechanic based on the user outcome. [Gamification evidence](../psychology/06-gamification-evidence.md#measure-time-value-and-harm)

## Worked example

A hypothetical daily-exercise habit tracker already shows a streak and resets it after a missed session.
The audit focuses on Scaffolding and the first opportunity to resume after a break.

- **Audit.** In a walkthrough, log a completed workout, miss a planned session, and return. The streak
  can signal Development & Accomplishment when it grows and Loss & Avoidance when it resets. Inspect
  whether users can choose an easier activity or see previous work. Keep ratings provisional until
  observations or interviews show which motives actually matter to this audience.
- **Dashboard.** The product outcome is resuming a personally chosen exercise plan after interruption.
  The desired action is choosing a suitable next activity and recording what was completed. Users get a
  brief summary of past activity, a clear way to adjust the plan, and a useful next step.
- **Prototype.** Test an editable weekly plan and preserved history. Offer a choice of feasible activities
  and show progress after logging one. Compare with a simpler resume screen that also preserves history.
  Assess resumption, appropriateness of chosen activities, and reported pressure. Let users pause easily.

## Evidence and limits

- **Randomized intervention.** Chien et al. (2025) found that nurses assigned to an Octalysis-guided
  workshop retained larger improvements on the study's evidence-based practice competence measure at six
  months than nurses in the comparison workshop, particularly in acquiring and appraising evidence.
  The intervention bundled points, badges, leaderboards, and team challenges at one medical center.
  This supports the workshop package in context. A comparison
  between planning frameworks or a design that varies individual elements would answer different questions.
- **Descriptive research.** Li et al. (2026) used Octalysis to categorize game elements across physical
  activity trials. The scoping review documents patterns and gaps. Its design cannot establish that the
  mapped drives caused the reported outcomes.
- **Framework limits.** The available examples support using Octalysis as a design vocabulary and coding
  scheme. Evidence for the boundaries between all drives, the predictive power of the squared total,
  and the superiority of Octalysis over other design methods remains limited. Several drives can explain
  the same action, and a reviewer's score can confound feature visibility with user motivation.
  The left/right terminology can also invite a neurological reading that Chou explicitly treats as metaphor.

## Common mistakes

- Chasing a symmetric octagon or a higher total without an observed problem.
- Scoring the number of mechanics instead of the support a user encounters.
- Reading a strong Black Hat profile as permission to intensify pressure.
- Using acquisition incentives as the only reason to return.
- Treating a player type or a lifecycle phase as a permanent attribute.

## When not to use it

- Start with a workflow or accessibility fix when users already want to act and the product blocks them.
- Use direct research or controlled testing when the decision requires a validated measure or a causal estimate.
- Keep the audit small for straightforward, obligatory tasks. Private feedback may be sufficient.

## Related

- [Player journey and Game Thinking](02-player-journey-and-game-thinking.md) — maps phase transitions and the repeatable learning loop.
- [HEXAD user types](03-hexad-user-types.md) — generates hypotheses about different motives without fixing user identities.
- [Gamification evidence](../psychology/06-gamification-evidence.md) — places intervention results in the broader research.
- [Dark patterns](../ethics/01-dark-patterns.md) — assesses fake urgency, lock-in, and manipulation.

## Sources

- Yu-kai Chou, *Actionable Gamification: Beyond Points, Badges, and Leaderboards* (first edition, 2015), Octalysis Media — drives, Sensation, axes, levels, numbered techniques, and Strategy Dashboard.
- Yu-kai Chou, [*Actionable Gamification*](https://www.packtpub.com/en-gb/product/actionable-gamification-9781839210778) (Packt edition, 2019) — publisher listing for the later edition.
- Yu-kai Chou, [*The Octalysis Framework*](https://yukaichou.com/gamification-examples/octalysis-gamification-framework/) (2012, updated 2026), author's site — framework and drives.
- The Octalysis Group, [*The Octalysis Framework*](https://octalysisgroup.com/octalysis-framework/) (reviewed December 2026) — consultancy's description of the framework.
- Yu-kai Chou, [*Level II and III Octalysis*](https://yukaichou.com/gamification-study/level-ii-iii-octalysis-advanced-framework/) (2026), author's site — time, user groups, and the limited public description of upper levels.
- Yu-kai Chou, [*Behavioral Framework Library*](https://yukaichou.com/behavioral-framework-library/) (reviewed December 2026), author's site — portfolio-level description.
- Yu-kai Chou, [*The Octalysis Scoring Method*](https://yukaichou.com/gamification-analysis/octalysis-scoring-method-diagnose-experience/) (2026), author's site — scoring range, squared total, and micro-interaction scoring.
- Yu-kai Chou, [*The Strategy Dashboard for Gamification Design*](https://yukaichou.com/gamification-study/the-strategy-dashboard-for-gamification-design/) (2021), author's site — dashboard fields.
- Yu-kai Chou, [*Empowerment of Creativity & Feedback*](https://yukaichou.com/gamification-study/8-core-drives-gamification-3-empowerment-creativity-feedback/) (2021), author's site — meaningful choices and milestone unlocks.
- Yu-kai Chou, [*Social Influence & Relatedness*](https://yukaichou.com/gamification-study/8-core-drives-of-gamification-5-social-influence-relatedness/) (2021), author's site — group quests and mentorship.
- Yu-kai Chou, [*When to Use Extrinsic Rewards to Motivate People*](https://yukaichou.com/behavioral-design/extrinsic-rewards-motivate-people/) (2015), author's site — practitioner account of changing the mix of motivations over time.
- Erik van Mechelen and Yu-kai Chou, [*Using the 8 Core Drives to Make Seriously Fun Lifestyle Changes*](https://yukaichou.com/lifestyle-gamification/using-8-core-drives-make-seriously-fun-lifestyle-changes/) (2017, updated 2026), Chou's site — applied technique examples and numbering.
- Ling-Yu Chien et al., [*The Effect of Gamified Workshops on Nurses' Evidence-Based Practice Competence*](https://www.sciencedirect.com/science/article/pii/S1471595325003269) (2025), *Nurse Education in Practice*, DOI 10.1016/j.nepr.2025.104569 — randomized trial of a workshop guided by Octalysis.
- Sijia Li et al., [*Gamification Elements in Physical Activity Interventions*](https://games.jmir.org/2026/1/e85804/) (2026), *JMIR Serious Games*, DOI 10.2196/85804 — scoping review using Octalysis as a taxonomy.
