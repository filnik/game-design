# Ethical gamification

**Reviewed:** 2026-12-20 · **Applies to:** both · **Level:** practice

> Ethical gamification helps people pursue a goal they endorse and gives them control over how they participate. Use this review before adding streaks, competition, incentives or behavioral prompts. Test whether a person can decline, take a break and return with their underlying progress intact.

## The idea

In Octalysis, Yu-kai Chou calls drives associated with meaning, accomplishment and creative agency *White Hat*. He calls drives associated with scarcity, unpredictability, and loss avoidance *Black Hat*. He describes the latter as capable of prompting action quickly while creating anxiety when overused. Treat this distinction as a practitioner heuristic. Review who controls the stakes, what happens when someone misses a prompt, and whether the pressure serves a goal that person chose. [Chou's Octalysis guide](https://yukaichou.com/gamification-video-course/beginners-guide-gamification-4-90-gamification-framework-octalysis/)

Nir Eyal's Manipulation Matrix asks whether the designer personally uses the product and believes it materially improves users' lives. The combinations are facilitator, peddler, entertainer, and dealer. Use the questions to expose assumptions in the proposal. Verify the claimed benefit with the intended audience, including people who face constraints the designer does not share. [Eyal's Manipulation Matrix](https://www.nirandfar.com/the-art-of-manipulation/)

Kim and Werbach (2016) identify risks of taking unfair advantage of people, undermining their control, causing harm, and encouraging habits that can damage participants' moral character. For example, an expense-reporting score can reward speed while undermining careful review. The benefit in that case depends on both accuracy and turnaround, and the incentive can change the meaning of good work. [Kim and Werbach (2016)](https://link.springer.com/article/10.1007/s10676-016-9401-5)

### Autonomy, consent and reward rules

- **Autonomy.** Let people adopt or change their goals, control reminder timing, and choose private participation. Make the ordinary task accessible if a person ignores the game layer.
- **Consent.** Explain what participation changes before it starts. Give separate choices for public display, social invitations and any extra data collection. Make declining and withdrawing practical, with no penalty imposed through the core service.
- **Transparency.** Explain how to earn, lose or spend rewards, what expires, how ties are handled, and which signals are visible to whom. Document changes before they take effect and explain how earned progress is treated.
- **Easy exits.** Make pause and notification controls available from the feature itself. Offer free advance protection or rest days for people who choose a streak, and a free path back after a break. Keep accomplishments and underlying task history accessible on return.
- **Pressure from a threatened loss.** Review any design that puts an established record, rank, or balance at stake. A purchased repair after a predictable absence turns a pressure point into a sales opportunity. Use weekly goals, cumulative progress, or voluntary rest days to sustain a routine through interruptions. Distinguish the streak's value as a goal from loss aversion in risky choices and from the effect of prior investment. [Behavioral economics](../psychology/04-behavioral-economics-for-engagement.md#progress-investment-and-restarting)

### Workplace participation and surveillance

A feature can be optional on paper while declining it exposes a worker as less committed. Ask who sees the participation flag, activity records and rankings. Keep optional play out of performance reviews, pay, schedules and access to assignments. Collect only data the feature requires, keep visibility narrow, and set a deletion date.

In *Mandatory Fun*, Mollick and Rothbard (2014) examined a gamified sales workplace and ran a follow-up lab experiment. In the field study, the game was associated with more positive feelings among employees who accepted it and less positive feelings among those who did not. Their field setting was a specific workplace, and the paper circulated as a working draft. [Mollick and Rothbard (2014)](https://concetticontrastivi.org/wp-content/uploads/2023/04/ssrn-id2277103.pdf#page=1)

In 2019, *The Washington Post* reported that Amazon warehouse games translated workers' task activity into game progress using existing tracking systems. The report described voluntary game participation alongside existing productivity monitoring. Audit both the visible game and the data already collected by the underlying work system, including access by managers and whether skipping the game changes that access. [The Washington Post (2019), secondary reporting](https://www.washingtonpost.com/technology/2019/05/21/missionracer-how-amazon-turned-tedium-warehouse-work-into-game/)

Run the [sales and workforce checks in the playbook](../../playbook/02-gamify-procedure.md#6-run-the-ethics-gate)
to test informal retaliation, downstream use of scores, and unequal opportunities to earn credit.

## How to apply it

1. **Write the benefit in the participant's terms.** Name the activity, what improvement looks like, and who asks for it. In a learning app, test whether users recall or apply material. In an expense tool, check whether claims reach the right reviewer with fewer errors.
2. **Map the incentive.** For each reward or penalty, record the behavior it rewards, the best way to earn it under the rules, and what shortcut could earn it without delivering the intended benefit.
3. **Map control and data.** Walk acceptance, refusal, pause, return, and withdrawal, including the underlying task with the game layer disabled where applicable. Check that the person can choose targets, hide progress, and mute prompts, that earned work remains available, and that reminders respect a break or withdrawal. Mark who can access gameplay and telemetry, what decisions they can make with it, and how long it is retained.
4. **Simulate difficult weeks.** Walk through illness, holidays, shift changes, weak connectivity, time-zone changes and shared devices. Check whether a lapse creates shame, monetary loss, disclosure to other people, or a more expensive route back.
5. **Test the choice alongside the outcome.** Ask participants to explain the rules and turn off the feature without coaching. Compare task benefit with reports of pressure, unwanted sharing, harm to work quality and willingness to return after a break.
6. **Write the launch decision.** Assign an owner to each risk and specify what would trigger a pause or removal. Include a way to surface concerns privately in workplace settings.

### Test a proposal before rollout

| Design decision | Ask for this evidence | Revise when |
| --- | --- | --- |
| Choice of goal | Participants can describe the benefit and choose a cadence that fits their lives. | People adopt the default because opting out is confusing or conspicuous. |
| Framing of progress | Participants know what the app stores, when rewards expire and what a missed day changes. | A missed day appears to erase completed work or costs money to recover. |
| Visibility at work | Test accounts can show the view of a participant, colleague and supervisor. | A supervisor can infer who declined or use the game record to evaluate work. |
| Timing and frequency | Participants can interrupt the routine and resume on their own terms. | Reminders continue during a declared break or after withdrawal. |
| Contribution to the goal | A pilot measures the work or learning outcome and includes reports from people who decline or stop. | Only time in the feature rises while the intended outcome stalls or workload increases. |

In the pilot, include a period when participants know they can freely switch the game off. Ask privately which controls they used and whether using them carried a social cost. Keep the original task available throughout so people can exercise that choice.

### Ethics checklist for a proposal

- [ ] The target behavior serves a participant-endorsed goal with an observable outcome.
- [ ] The core task works with the game layer off, including for employees who decline it.
- [ ] Reward rules, expiry, audience and changes are clear before participation.
- [ ] Pause, mute, private use and withdrawal are easy to find and exercise.
- [ ] An absence keeps earned progress visible. A return requires no payment or public explanation.
- [ ] The incentive remains sensible if followed literally. It does not reward unsafe exertion, rushed work or low-value repetition.
- [ ] Data access, retention and deletion are documented. Supervisors lack access to individual participation records for voluntary workplace play.
- [ ] The proposal names an affected group, a responsible owner and a response for each plausible harm.

## Worked example

A hypothetical **language-learning app for adults** wants learners to return after a missed session. The team replaces a mandatory daily streak with a voluntary weekly plan and free pause. Completed lessons and vocabulary remain visible. A returning learner gets a short refresher that helps them resume. The team evaluates recall and whether learners return when ready, alongside complaints about reminders and pressure to complete low-value lessons.

A hypothetical **B2B expense-reporting tool used by finance teams** considers a public leaderboard for approvals. The proposal review finds that speedy approvals could reward overlooking exceptions, and names on the board could expose individual workloads. The team instead offers a private checklist for completeness and a team dashboard for outstanding work. Managers can see the workload they need to allocate, while choosing the optional checklist creates no extra individual scoring record.

## Evidence and limits

Silverman and Barasch (2023, published online 2022) found across studies that showing a streak as broken reduced subsequent engagement relative to showing it as intact, even with the same prior behavior. The effect was smaller when the streak could be repaired. Use these experiments to form hypotheses about return behavior. Measure distress separately. [Silverman and Barasch (2023)](https://academic.oup.com/jcr/article/49/6/1095/6623414)

In 2024, *The Guardian* interviewed a Duolingo learner who described anxiety about losing his streak and guilt after repeated prompts, and a runner who described finding it difficult to interrupt a streak. These are individual accounts. Duolingo's own 2022 explanation of Streak Freeze illustrates an implemented way to give users flexibility. Its product reporting measures engagement and supplies limited independent evidence about wellbeing. [The Guardian (2024), secondary reporting](https://www.theguardian.com/lifeandstyle/article/2024/sep/08/streak-daily-ritual-can-enrich-your-life-or-become-unhealthy-obsession) · [Duolingo product account (2022)](https://blog.duolingo.com/how-duolingo-streak-builds-habit/)

The White Hat and Black Hat distinction and the Manipulation Matrix are practitioner tools for discussing intent and perceived control. The workplace findings and streak experiments give reasons to check what participants experience. Estimates of benefit, pressure or uptake need evidence from the actual audience and conditions.

## Common mistakes

- Treating increased returns as proof of learning, fitness or work quality.
- Making a freeze scarce, expensive or difficult to find when a user needs rest.
- Letting a raw activity count become a proxy for employee effort.
- Asking for participation in front of a supervisor or teammate who can penalize a refusal.
- Offering an opt-out that also withdraws access to an ordinary task or earned work.

## When not to use it

- Leave the activity ungamified when the apparent benefit comes only from extra time in the product or when a work requirement precludes meaningful choice.
- Use stronger age-appropriate defaults for products likely to be used by minors. A child should be able to stop without losing status, spending opportunities or a sense of belonging.

## Related

- [Octalysis](../gamification/01-octalysis.md) — map the motives a feature uses.
- [The Hook Model](../gamification/05-hook-model.md) — connect repeat-use design to Eyal's intent checks.
- [Self-determination theory](../psychology/01-self-determination-theory.md) — assess autonomy, competence and relatedness.
- [Dark patterns](01-dark-patterns.md) — audit the actual screens and rules.
- [Minors and wellbeing](04-minors-and-wellbeing.md) — apply protections when children may use the product.
- [GitHub](../../gallery/apps/13-github.md) — examine what a public activity record makes visible and how a
  streak counter can change work patterns.

## Sources

- Yu-kai Chou, [*Octalysis Framework: 8 Core Drives of Gamification*](https://yukaichou.com/gamification-video-course/beginners-guide-gamification-4-90-gamification-framework-octalysis/) — author's account of White Hat and Black Hat drives.
- Nir Eyal, [*Morality of Manipulation in a More Addictive World*](https://www.nirandfar.com/the-art-of-manipulation/) — author's explanation of the Manipulation Matrix.
- Ethan Mollick and Nancy Rothbard, [*Mandatory Fun: Consent, Gamification and the Impact of Games at Work*](https://concetticontrastivi.org/wp-content/uploads/2023/04/ssrn-id2277103.pdf#page=1) (working draft, 2014, DOI 10.2139/ssrn.2277103) — consent and affect at work.
- Tae Wan Kim and Kevin Werbach, [*More than just a game: ethical issues in gamification*](https://link.springer.com/article/10.1007/s10676-016-9401-5) (2016, DOI 10.1007/s10676-016-9401-5) — ethical framework.
- Jackie Silverman and Alixandra Barasch, [*On or Off Track: How (Broken) Streaks Affect Consumer Decisions*](https://academic.oup.com/jcr/article/49/6/1095/6623414) (2023, DOI 10.1093/jcr/ucac029) — peer-reviewed experiments on streaks and repair.
- Chloë Hamilton, [*Don't break the streak!*](https://www.theguardian.com/lifeandstyle/article/2024/sep/08/streak-daily-ritual-can-enrich-your-life-or-become-unhealthy-obsession) (The Guardian, 2024, secondary) — individual experiences of pressure and anxiety.
- Duolingo, [*The Duolingo Streak Uses Habit Research to Keep You Motivated*](https://blog.duolingo.com/how-duolingo-streak-builds-habit/) (2022, company account) — implementation of Streak Freeze.
- Greg Bensinger, [*‘MissionRacer’: How Amazon turned the tedium of warehouse work into a game*](https://www.washingtonpost.com/technology/2019/05/21/missionracer-how-amazon-turned-tedium-warehouse-work-into-game/) (The Washington Post, 2019, secondary) — connection between the games and warehouse tracking.
