# Gamification elements catalog

**Reviewed:** 2026-12-20 · **Applies to:** both · **Level:** practice

> Use this catalog to choose a mechanic for a behavior or experience the user already values. Each entry
> describes a plausible motivational mechanism, conditions for using it, ways it can backfire and the
> evidence available. Measure the quality of the underlying activity alongside any change in participation.

## The idea

An element is a rule or affordance with a job to do. A score can help a person understand their progress,
cue a benchmark or make an activity feel monitored. The rule, the audience and how the information is used
determine its effect.

The drive names below refer to [Octalysis](01-octalysis.md). Autonomy, competence and relatedness refer to
[Self-Determination Theory (SDT)](../psychology/01-self-determination-theory.md). These mappings are design
hypotheses. They help decide what to observe and which downsides to check.

### Progress and recognition

| Element and proposed mechanism | When it works and how to design it | Where it backfires | Evidence |
| --- | --- | --- | --- |
| **Points and XP.** A score counts valued actions or reports performance. Cumulative experience points (XP) can represent progress toward a milestone. Accomplishment, with possible competence feedback. | Tie awards to quality criteria users understand. Show which action earned the points. Distinguish an experience total from any spendable balance. | Counting easy repetitions rewards volume. Blindly mixing skill, activity and spending produces a score with little diagnostic meaning. | Mekler et al. (2017) found higher tag quantity in an image annotation experiment with points, levels or rankings, with no detected change in intrinsic motivation or competence satisfaction. |
| **Badges and achievements.** An achievement records a milestone or feat. A badge can display it and recognize skill or contribution. Accomplishment and Social Influence, with potential competence and relatedness. | Make the criterion specific and the artifact optional to display. Use achievements to signal distinct kinds of mastery or contribution. | Trivial or overlapping criteria create clutter. Public badges can make private learning or sensitive activity visible. | Hamari's marketplace field study (2017) found higher activity in the post-badge cohort. The groups used the site in different periods. Sailer et al. (2017) included badges in a bundle associated with competence. |
| **Levels.** A discrete stage makes progression legible and sets expectations for the next challenge. Accomplishment, with potential competence. | Link level changes to new challenges or demonstrated readiness. If levels measure cumulative participation, name them accordingly and explain the next threshold. | Players can grind easy actions through an XP threshold. A stage can then suggest readiness the player has yet to demonstrate. | Mekler et al. (2017) tested levels in a short task. That study offers limited evidence about multi-session mastery. |
| **Progress bars and completion meters.** Visible distance to a goal helps people plan and can focus effort near completion. Accomplishment, with potential competence feedback. | Use a real endpoint and explain the denominator and remaining steps. Show actual status in text as well as visually. If work varies in effort, use milestones or an explicit estimate. | Fake starting progress, shifting totals and equal weighting for unequal steps can mislead. A full bar can be mistaken for mastery. | Kivetz, Urminsky and Zheng (2006) found goal-proximity effects in reward programs. This is adjacent evidence, with limited bearing on usability of a particular meter. |
| **Streaks.** A run of completed opportunities gives continuity a visible form. Accomplishment can support competence, while Loss and Avoidance can add pressure. | Count the cadence the user chooses. A freeze arranged in advance protects continuity through an eligible missed opportunity. Repair addresses a streak that has already broken. Offer a fresh start with prior work still available. [Participant control](../ethics/02-ethical-gamification.md) | A daily count can encourage meaningless check-ins, anxious participation or quitting after a break. Charging for recovery makes that pressure part of the business model. | Silverman and Barasch (2023) found that showing a broken versus intact streak affected subsequent participation. A repair option reduced the difference in their experiment. |

### Comparison and social play

| Element and proposed mechanism | When it works and how to design it | Where it backfires | Evidence |
| --- | --- | --- | --- |
| **Leaderboards.** Rank gives a social comparison and an implicit performance goal. Social Influence and Accomplishment, with potential competence feedback. | Use a meaningful score, comparable opportunities, an opt-in audience and a clear time window. Display the scoring criteria and give users a private way to track progress. | People near the bottom can experience a gap as unreachable or see low rank as public failure. Rank can also motivate some people to improve. Inspect outcomes among low-ranked users, newcomers and users who opt out. | Landers, Bauer and Callan (2017) found improved brainstorming task performance with a leaderboard and a role for goal commitment. Li et al. (2024) report varied effects in higher education, including discouragement in some participants. |
| **Teams, gifting and kudos.** Teams create interdependence, gifts invite reciprocity and kudos recognize contribution. Social Influence, with potential relatedness. | Give people a shared goal with flexible roles and a way to participate asynchronously. Make gifts and peer recognition optional. Give people control over audiences and notifications. | Unequal effort can turn into blame. Gifts can feel like debt and kudos can reward popularity. A mandatory team can expose personal information or exclude people with different schedules. | The avatar, story and teammate bundle in Sailer et al. (2017) supported relatedness. The study cannot isolate teammates or speak directly to gifts and kudos. |
| **Avatars and customization.** A representation or editable space gives identity and expression a visible form. Ownership and Creativity, with potential autonomy and relatedness. | Use meaningful choices, usable defaults and previews. Let people change what they show and to whom. Keep appearance independent of functional access. | Too many choices before the core task add friction. Limited representation can alienate people, and public customization can become a spending signal. | Sailer et al. (2017) tested avatars as part of a social bundle. The contribution of customization and its effect on autonomy remain open. |
| **Narrative and theme.** Narrative supplies context and consequences. Theme supplies a coherent setting or presentation. Epic Meaning can help users connect an activity to a purpose they choose. | Make story actions depend on the target activity. Explain a role or situation in the fewest beats required to make choices meaningful. Offer a fast path through repeated scenes. | An unrelated story can add cognitive load. A forced role or moral framing can make a routine feel patronizing. | Sailer et al. (2017) included a meaningful story in a social bundle. Sailer and Homner (2020) found game fiction moderated behavioral outcomes in learning studies, with designs varying across studies. |

Choose the comparison group before choosing the leaderboard layout.

| Leaderboard type | Best fit | Design check |
| --- | --- | --- |
| Absolute | An opt-in competition where participants care about the top scores and face comparable conditions. | Consider showing top scores and a private personal standing to limit unwanted exposure. |
| Relative or neighborhood | A participant wants nearby reference scores and an attainable next step. | Keep the surrounding rank window stable enough to interpret. Include the score gap so movement has context. |
| Friends | Players who explicitly choose to compare with people they know. | Obtain consent to appear and support blocking or hiding without loss of access. |
| Cohort | Newcomers, seasonal participants or people with comparable experience or conditions. | Define entry, eligibility and reset rules before play. Check that grouping does not reveal sensitive attributes. |

### Goals, access and rewards

| Element and proposed mechanism | When it works and how to design it | Where it backfires | Evidence |
| --- | --- | --- | --- |
| **Quests, missions and challenges.** A bounded objective turns an open-ended task into something the user can attempt and finish. Accomplishment and Creativity, with potential competence and autonomy. | State the objective, success criteria and available choices. Offer a difficulty range and a retry or alternative route. | Mandated side tasks and arbitrary quotas can replace the main activity with checklist work. | Goal-setting experiments such as Landers et al. (2017) provide adjacent evidence. Test the quest framing and difficulty in context. |
| **Unlockables and content gating.** A gate paces complexity or marks access earned through progress. Accomplishment or Scarcity, with possible competence support when the prerequisite prepares the user. | Gate optional complexity using a relevant prerequisite. Show requirements and offer an accessible path that recognizes prior mastery. | An arbitrary gate blocks basic utility and can force grind or payment. Expiring access can add pressure. | Design rationale from progression practice. Test whether the prerequisite predicts readiness and improves success with the next task. |
| **Virtual currencies and goods.** Spendable units give people budget choices. Goods can supply function, expression or collection value. Ownership, with possible autonomy when choices are meaningful. | Explain what earns and spends each currency. Show true costs. Give optional goods clear descriptions, and model how balances grow and drain. | Opaque conversions hide cost. Inflation devalues effort, and power purchases can undermine fair competition. | Practitioner economy design. A higher spend rate alone gives little evidence of autonomy, fair play or perceived value. |
| **Feedback and celebrations.** Feedback explains what happened and where to go next. Celebration marks an accomplishment. Creativity and Feedback or Accomplishment, with potential competence. | Make result and next step legible first. Keep celebratory effects proportionate, dismissible and accessible without animation or audio. | Generic praise cannot locate an error. Repeated interruptions or public celebrations can embarrass or slow people. | Wisniewski, Zierer and Hattie (2020) found effects on learning varied by feedback content. Their meta-analysis gives limited support for decorative celebration effects. |
| **Timers and countdowns.** A timer can clarify a real constraint or create a pacing challenge. Scarcity and Loss and Avoidance are black-hat drives in Octalysis. Time pressure can undermine autonomy or competence. | Explain a real deadline and its consequences. Use optional timed modes for practice where speed belongs to the skill. Offer pause or extra time wherever feasible. | Resetting a deadline, hiding terms until time runs out or penalizing slow reading pressures people into decisions. | Octalysis offers a practitioner account of urgency. Assess comprehension, error rates and perceived pressure before interpreting faster completion. |
| **Collections.** Related items invite discovery and set completion. Ownership, Curiosity and Accomplishment, with potential competence when a set reflects learning or exploration. | Give the set a recognizable theme and clear boundaries. Show known ways to obtain items and allow a collection to remain incomplete. | Forced scarcity, unreachable entries and punitive duplicate drops turn exploration into grind. | Gao, Huang and Simonson (2014) found that initial possession affected adoption of collection goals in consumer experiments. This is adjacent evidence. |
| **Mystery rewards.** A surprise makes the payoff uncertain. Unpredictability and Curiosity can add interest. There is no inherent SDT need benefit. | Use bounded, optional surprises with low stakes and a reliable core outcome. Show what can vary and provide a clear stopping point. | Repeated paid chances, uncertain progress and escalating scarcity can encourage spending or play beyond intent. | Shen, Fishbach and Hsee (2015) found uncertainty increased investment under a process-focused condition. The experiments do not establish long-term benefit or safety. |

Choose the goal and its feedback together. Locke and Latham's (2002) research synthesis distinguishes
learning a strategy from applying an established one. Calibrate difficulty against observed attempts and
available resources. Ask users to explain the goal and say whether they want to pursue it. Use progress and
error patterns to adjust difficulty or add practice.

| What the user can do now | Goal to set | Feedback to give |
| --- | --- | --- |
| The task is new or complex and the user still needs a strategy. | Set a learning goal such as trying a new strategy and explaining when it works. Scale the challenge with examples, hints, or simpler cases. | Identify which step worked or stalled. Offer a specific action to try and a chance to retry. |
| The method is familiar and the user has the skills and resources to apply it. | Set a specific, challenging performance goal with a quality condition. Use baseline attempts to tune difficulty, and revisit it if errors rise or the goal requires shortcuts. | Show the gap to the criterion, identify a correctable cause where the evidence supports it, and give the next action. |

Kluger and DeNisi's (1996) meta-analysis found that feedback helped on average and reduced performance in
some studies. Feedback was less effective when it directed attention toward the self and away from the task.
If a public score draws attention to status, test a private cue tied to a correctable action and check
whether users can apply it in the next attempt.

### SAPS reward options

Gabe Zichermann and Christopher Cunningham's *Gamification by Design* (2011) uses **SAPS** to categorize
rewards.

| Reward | What the recipient gets | Design check |
| --- | --- | --- |
| Status | Recognition or visibility. | Let the recipient control visibility. |
| Access | Entry to an opportunity, event or capability. | Keep essential access independent of optional achievements. |
| Power | An additional ability or a say in what happens. | Scope privileges and keep competition fair. |
| Stuff | An item or perk with use or exchange value. | Explain its value, cost and expiry. |

Treat this as a practitioner taxonomy. Ask recipients what they value in their context before using the
ordering as a priority list.

## How to apply it

1. **Name the useful action and its quality standard.** Define what success looks like without any score.
   Interview or observe users to identify a real obstacle and the relevant need or drive.
2. **Choose an element with a specific job.** Write down who encounters it, what action it invites, what
   changes afterward and how users can decline.
3. **Set the edge rules.** Specify eligibility, visibility, reset behavior, error recovery and
   accessibility. Walk through how a late entrant, a frequent user and an occasional user experience the
   same rule.
4. **Try to game the measure.** Find how someone could score without doing useful work. Remove the incentive
   or change the criterion. Check whether people with less time, fewer resources or different accessibility
   needs face an unfair cost.
5. **Compare with plain functionality.** Judge the intended outcome and watch task quality, opt-outs,
   workload and perceived pressure. Track who benefits and who leaves. Compare early and later effects
   under comparable exposure to test for novelty decay. Measure again after optional incentives end where
   feasible. [Gamification evidence](../psychology/06-gamification-evidence.md#measure-time-value-and-harm)

## Worked example

A hypothetical language-learning app for adults wants learners to revisit phrases they forget. The
underlying outcome is recall and appropriate use in an unfamiliar context.

- Start with explanatory feedback on errors and a progress meter for a user-selected set of difficult
  phrases. Count progress when the learner successfully recalls a phrase in a spaced review. Explain the
  reset or regression rule if a phrase becomes due again.
- Offer an optional conversation challenge with a choice of scenarios. A badge can record successful
  retrieval in different situations. Leave the badge private by default and let learners attempt the
  underlying exercises independently.
- During the challenge, ask a learner who is new to clarifying meaning to try a rephrasing strategy and
  explain when it helps. Give private feedback on the wording and invite a retry with a concrete next step,
  such as replacing the unknown word with a description. Once the learner can use the strategy without
  hints, raise the standard to resolving a misunderstanding in an unfamiliar conversation. Adjust scenario
  difficulty using comprehension and successful clarification.
- Compare with the same exercises and feedback without the meter or badge. Check delayed recall on new
  prompts, whether people repeatedly choose easy phrases, and whether progress changes make sense to
  learners.

A hypothetical B2B expense-reporting tool has a different constraint. A factual checklist helps employees
submit an accurate report. Ranking submissions would invite people to optimize speed and volume while
finance needs correct records.

## Evidence and limits

Keep outcomes distinct. An element can increase activity while leaving competence, quality or perceived
autonomy unchanged. Sailer et al. (2017) randomized configurations of elements, so their results support
effects of those configurations. Mekler et al. (2017) isolated elements in a specific task and assessed
quantity and motivation. Hamari (2017) adds field evidence in a marketplace using sequential cohorts. Use
each finding at the level the design supports.

For a proposed mechanic with indirect evidence, record the missing evidence and measure the closest outcome
in the product. A package test can compare the package with a baseline. To estimate one component's effect,
vary that component and keep the rest of the experience comparable.

## Common mistakes

- Bundling many elements and attributing the result to the most visible one.
- Rewarding an easy proxy and treating changes in the proxy as changes in skill or output quality.
- Using a global rank where people enter at different times or have unequal opportunities.
- Turning lost streaks, rare drops or expired access into pressure to spend.
- Building a second economy for an action that needs clear instructions or better feedback.

## When not to use it

Keep the plain workflow where users need quick completion, where mistakes carry serious consequences, or
where the gamified layer would require unfair comparisons or pressure. Give essential access, accurate
feedback and recovery paths priority over optional rewards.

## Related

- [Octalysis](01-octalysis.md) identifies drives a mechanic might activate.
- [Self-Determination Theory](../psychology/01-self-determination-theory.md) helps assess autonomy, competence and relatedness.
- [Meaningful gamification and critiques](08-meaningful-gamification-and-critiques.md) covers overjustification and proxy metrics.
- [Economy design](../game-design/systems/03-economy-design.md) covers currency sources, sinks and inflation.
- [Dark patterns](../ethics/01-dark-patterns.md) and [loot boxes and monetization law](../ethics/03-loot-boxes-and-monetization-law.md) cover coercive urgency and randomized purchases.

## Sources

- Gabe Zichermann and Christopher Cunningham, *Gamification by Design: Implementing Game Mechanics in Web and Mobile Apps* (first edition, 2011, O'Reilly Media) — practitioner taxonomy of rewards and mechanics.
- Yu-kai Chou, [*The Octalysis Framework*](https://yukaichou.com/gamification-examples/octalysis-gamification-framework/) (reviewed December 2026) — core drives and black-hat classification.
- Elisa D. Mekler, Florian Brühlmann, Alexandre N. Tuch and Klaus Opwis, [*Towards Understanding the Effects of Individual Gamification Elements on Intrinsic Motivation and Performance*](https://www.sciencedirect.com/science/article/pii/S0747563215301229) (2017, *Computers in Human Behavior*, DOI 10.1016/j.chb.2015.08.048) — controlled comparison of points, levels and leaderboards.
- Michael Sailer, Jan Ulrich Hense, Sarah Katharina Mayr and Heinz Mandl, [*How Gamification Motivates*](https://www.sciencedirect.com/science/article/pii/S074756321630855X) (2017, *Computers in Human Behavior*, DOI 10.1016/j.chb.2016.12.033) — randomized configurations and psychological needs.
- Juho Hamari, [*Do Badges Increase User Activity?*](https://doi.org/10.1016/j.chb.2015.03.036) (2017, *Computers in Human Behavior*) — marketplace field study using sequential cohorts.
- Richard N. Landers, Kristina N. Bauer and Rachel C. Callan, [*Gamification of Task Performance With Leaderboards*](https://www.sciencedirect.com/science/article/pii/S0747563215300868) (2017, *Computers in Human Behavior*, DOI 10.1016/j.chb.2015.08.008) — goal-setting experiment.
- Li et al., [*The Use of Leaderboards in Education*](https://onlinelibrary.wiley.com/doi/10.1111/jcal.13077) (2024, *Journal of Computer Assisted Learning*, DOI 10.1111/jcal.13077) — systematic review of designs and responses in higher education.
- Ran Kivetz, Oleg Urminsky and Yuhuang Zheng, [*The Goal-Gradient Hypothesis Resurrected*](https://journals.sagepub.com/doi/abs/10.1509/jmkr.43.1.39) (2006, *Journal of Marketing Research*, DOI 10.1509/jmkr.43.1.39) — reward-goal proximity.
- Jackie Silverman and Alixandra Barasch, [*On or Off Track: How (Broken) Streaks Affect Consumer Decisions*](https://academic.oup.com/jcr/article/49/6/1095/6623414) (2023, *Journal of Consumer Research*, DOI 10.1093/jcr/ucac029) — experiments on logged streaks and repair.
- Michael Sailer and Lisa Homner, [*The Gamification of Learning: A Meta-Analysis*](https://link.springer.com/article/10.1007/s10648-019-09498-w) (2020, *Educational Psychology Review*, DOI 10.1007/s10648-019-09498-w) — educational outcomes and possible moderators.
- Benedikt Wisniewski, Klaus Zierer and John Hattie, [*The Power of Feedback Revisited*](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2019.03087/full) (2020, *Frontiers in Psychology*, DOI 10.3389/fpsyg.2019.03087) — meta-analysis of educational feedback.
- Leilei Gao, Yanliu Huang and Itamar Simonson, [*The Influence of Initial Possession Level on Consumers' Adoption of a Collection Goal*](https://journals.sagepub.com/doi/pdf/10.1509/jm.13.0475) (2014, *Journal of Marketing*, DOI 10.1509/jm.13.0475) — experiments on collection goals.
- Luxi Shen, Ayelet Fishbach and Christopher K. Hsee, [*The Motivating-Uncertainty Effect*](https://academic.oup.com/jcr/article-abstract/41/5/1301/2962097) (2015, *Journal of Consumer Research*, DOI 10.1086/679418) — experiments on uncertainty and pursuit.
- Edwin A. Locke and Gary P. Latham, [*Building a Practically Useful Theory of Goal Setting and Task Motivation*](https://doi.org/10.1037/0003-066X.57.9.705) (2002, *American Psychologist*) — secondary synthesis on goal difficulty, commitment, and learning goals.
- Avraham N. Kluger and Angelo DeNisi, [*The Effects of Feedback Interventions on Performance*](https://doi.org/10.1037/0033-2909.119.2.254) (1996, *Psychological Bulletin*) — secondary evidence from a meta-analysis and a proposed theory of how feedback directs attention.
