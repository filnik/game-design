# What the evidence says about gamification

**Reviewed:** 2026-12-20 · **Applies to:** apps · **Level:** practice

> Studies find benefits for some gamified interventions in learning and physical activity, with results varying
> by design, population, outcome, and duration. Use the record to decide which changes deserve a controlled test
> in your product. Measure the outcome users came for and check whether any benefit lasts after the launch
> period.

## The idea

Gamification is a family of design changes. A private progress display, a team challenge, and public rankings
can alter feedback, practice, and social relationships in different ways. A study of a bundled intervention
estimates the package's effect in its setting. Pick the most comparable research by looking at the game
elements, the comparison condition, the people, and the outcome that was actually measured.

### Reviews and meta-analyses

| Study | Finding | Inference for design |
|---|---|---|
| Hamari, Koivisto, and Sarsa (2014), empirical literature review | The early record tended positive, with results dependent on users and context. Many studies had methodological limitations, including short periods, limited samples, or weak comparisons. | Use as an account of recurring design and measurement problems. Individual studies offer hypotheses about particular affordances. |
| Koivisto and Hamari (2019), systematic review | A larger body of research still produced a mix of positive and mixed findings. Research concentrated in areas such as education and health, often applying points, badges, and leaderboards. | Evidence for one popular bundle covers a narrower question than how users experience gamification in general. Inspect the proposed motivational link. |
| Sailer and Homner (2020), learning meta-analysis | Pooled Hedges’ g was 0.49 for cognitive, 0.36 for motivational, and 0.25 for behavioral outcomes. Cognitive effects were more stable in the subset using more rigorous methods. | Measure learning, motivation, and behavior separately. Fiction and social interaction were among the examined moderators. Use subgroup results to formulate a test of design choices. |
| Bai, Hew, and Huang (2020), learning meta-analysis and qualitative synthesis | The pooled academic-performance effect was Hedges’ g 0.504 (95% CI 0.284 to 0.723). The largest estimate by duration was for interventions lasting one to three months. Students described benefits and concerns, including competition and a sense that some mechanics added little. | Learning can improve on average under studied implementations. Differences by duration across studies leave room for differences in design, populations, and assessment. |
| Mazeas, Duclos, Pereira, and Chalabaev (2022), meta-analysis of randomized physical-activity trials | In a sensitivity analysis against active nongamified comparison groups, pooled Hedges’ g was 0.23 (95% CI 0.05 to 0.41). The main follow-up analysis was inconclusive. The follow-up estimate became statistically significant in a sensitivity analysis. | Match tracking, goals, and feedback in the control. Look at steps and activity intensity separately, and plan for a follow-up that can detect a smaller effect. |
| Wang et al. (2025), meta-analysis of randomized trials in children and adolescents | The review found a small pooled increase in moderate-to-vigorous activity. Pooled effects for daily steps and sedentary behavior were inconclusive. The authors flagged limits from difficulty blinding. | Effects differ by population and measure. Assess whether the activity outcome, intervention setting, and age group match the intended product. |

Hedges’ g is a standardized difference. The pooled values do not express a percentage change in grades,
retention, or activity. Review inclusion rules and outcome definitions before comparing magnitudes. Reviews can
also include overlapping studies.

### Novelty and longer use

An initial response to a new feature can fade even when the underlying task stays useful. An apparent decline
can also come from seasonality, reminders ending, selective dropout, or earlier users differing from later
users. Measure the change within comparable exposure windows and inspect attrition in both arms.

- **Perceptions over tenure.** Koivisto and Hamari (2014) surveyed users of Fitocracy. Longer tenure correlated
  with lower perceived enjoyment and usefulness. Women in that sample reported more social benefit, and
  perceived ease of use declined with age. The survey captures perceptions in one service. It gives no
  within-person estimate of novelty decay and no basis for assigning a mechanic to a user by age or gender.
- **Classroom risks.** Hanus and Fox (2015) followed course sections using equivalent curricula with or without
  badges and a leaderboard. Motivation, satisfaction, and empowerment were lower over time in the gamified
  section. This longitudinal comparison concerns that package and classroom context. Shared conditions within a
  section limit generalization about individual mechanics.
- **Marketplace activity.** Hamari (2017) compared successive cohorts in a service before and after badges
  arrived. Users in the postimplementation cohort carried out more platform actions, including transactions. A
  time-separated control leaves room for changes in audience and marketplace conditions.
- **Design changes across cohorts.** Tsay et al. (2020) followed successive course deliveries and reported
  sustained engagement in a later iteration of a gamified learning design. Teaching changes and cohort
  differences complicate attribution to individual game elements.
- **Randomized follow-up.** In STEP UP, Patel et al. (2019) compared support, collaboration, and competition
  variants with a wearable feedback control. All gamification arms increased steps during the intervention. Step
  counts fell after withdrawal, with the competition arm retaining a statistically reliable advantage under the
  study's comparison threshold. The result concerns volunteer adults in the trial, with no universal ranking of
  social designs.

## How to apply it

### Define the claim and the comparison

1. Define who is eligible and what they should gain. For an educational app, use delayed recall or transfer to a
   new task. For an activity app, use a measure of useful activity. For business software, use completion and
   quality together.
2. Record the hypothesis from mechanic to experience to behavior. Change the smallest component that tests it.
   Give the control the same underlying task, functional feedback, onboarding exposure, and measurement
   opportunity. If testing only the whole package, attribute the estimate to the package.
3. Use the [playtesting experiment procedure](../game-design/craft/06-playtesting-and-metrics.md#run-experiments-when-traffic-and-design-allow)
   for instrumentation, allocation, and exposure checks. Interpret results at the level of the assignment and
   account for dependence when people were assigned in groups.
4. Choose the smallest effect worth acting on and a sample size and window that can distinguish it. Specify the
   primary metric, guardrails, segmentation rules, and decision thresholds before looking at outcomes. If
   randomization is infeasible, document the baseline, a comparable untreated group where available, and
   plausible confounders.

### Measure time, value, and harm

| Window or measure | What to capture |
|---|---|
| Baseline and activation | Prior behavior or proficiency, eligibility, exposure, and the first meaningful action. |
| Sustained use | Retention defined as repeated useful behavior among all eligible assigned users, measured by time since assignment. Also show calendar time if external events could drive both groups. |
| Novelty | Compare early and later effects during continued availability. Report uncertainty, exposure and attrition by arm. Before attributing a decline to novelty, check prompt changes, seasonality and selective dropout. |
| Follow-up | Repeat the main measure after a relevant task cycle or after a temporary incentive ends. Keep the comparison observable. Distinguish testing under continued availability from testing after removal. |
| Guardrails | Monitor activity quality, perceived pressure, complaints, opt-outs, exclusion, and unnecessary time or cost. Use guardrails relevant to the activity, such as injury reports or shame around rest for exercise. |

Keep the primary analysis by original assignment. Report missing data and attrition by arm, and test whether
reasonable assumptions about missing outcomes change the conclusion. Record denominator, effect estimate and
uncertainty, data quality, and guardrail results. Use completed activity to interpret engagement and interviews
to check why the action changed.

## Worked example

A hypothetical language-learning app for adults wants learners to practice the material they repeatedly get
wrong. The team proposes a private mastery map that makes progress through skills visible.

Recruit eligible learners before they see the map. Give both groups the same lessons, progress information, and
feedback on mistakes. Randomly display the skills as a map in one group and in the existing list in the control.
Compare the groups on a delayed assessment with unfamiliar examples. Track repeat practice across comparable
windows since assignment, alongside lesson skipping, time spent navigating, opt-outs, and the accessibility of
both screens.

Study differences by baseline proficiency only if the comparison has suitable coverage and the subgroup question
was defined in advance. If opens rise early while transfer and useful return stay flat, the result supports
interest in the presentation but gives little reason to roll it out as a learning feature.

In a hypothetical B2B expense-reporting tool used by finance teams, test an optional department challenge
that recognizes correctly routed reimbursements. Assign whole departments because colleagues see shared
progress and can influence each other's work. If departments share a review queue or routinely swap staff,
identify larger independent groups or treat the pilot as a feasibility check. Fix the eligible reviewers
before assignment and use a pre-period to check volume, case mix, and accurate routing by department.
Give both arms the same workflow, checklist, and functional feedback. Add the challenge only in the
treatment arm. Keep individual scores and participation out of employment decisions.

Plan sample size around the smallest worthwhile improvement in accurate routing, the available number and
sizes of departments, and a plausible range of intracluster correlations estimated from pre-period data
or comparable studies. Campbell et al. (2012) explain why correlations within departments reduce how much
independent information extra reviewers provide. If enough independent departments are available, balance
assignment on the pre-period routing rate and case volume. Compare the average department-level change
from baseline under original assignment, using inference that respects the department-level allocation.
Include eligible reviewers who decline play, and report cluster and reviewer counts, missing outcomes,
spillover, and uncertainty.

If there are too few independent departments to distinguish a worthwhile improvement from noise, use the
pilot to document feasibility, contamination, and harms such as rushed reviews or pressure to join.
Report the observed differences and their uncertainty. Reserve an effectiveness decision for a study
with enough independent groups.

## Evidence and limits

- **Context.** Self-directed practice, assigned course work, and mandatory employment tasks differ in what users
  can choose and the risks of failure. Results from a voluntary gym cohort transfer best to settings with a
  comparable objective, opportunity, and level of support.
- **Users.** Baseline experience, access needs, pre-existing motivation, and exposure to social comparison can
  affect outcomes. Demographic correlations in a product survey warrant checking accessibility and fit, with
  separate evidence required for stable subgroup effects.
- **Design quality.** A mechanic can change whether useful work is easier or better understood. Check whether it
  only rewards a proxy, relies on competition users did not choose, or creates new work. Narrative, feedback,
  and social context can travel together in a study. Isolate components where knowing their effects would change
  a decision.
- **Decision rule.** Ship when the estimated benefit on the primary outcome is useful over the relevant time
  horizon and the guardrails meet the thresholds set before the test. Revise if users learn to pursue the metric
  at the expense of the task. Extend or replicate the test when uncertainty includes both a worthwhile effect
  and negligible benefit.

## Common mistakes

- Comparing a new program with a waitlist and attributing all differences to its game elements.
- Reporting opens or claims when learning, sustained activity, or work quality is the goal.
- Excluding people who left the experiment before measuring retention.
- Ending measurement during a launch campaign or immediately after rewards stop.
- Looking for a favorable subgroup after the test and presenting it as a confirmed moderator.

## When not to use it

Skip a gamification rollout when the underlying usability or access problem remains unresolved. In consequential
settings, choose the comparison duration and guardrails before a broad launch. If a credible comparison cannot
be run, treat the results as exploratory and avoid promising a causal benefit.

## Related

- [Gamification for learning and behavior
  change](../gamification/09-gamification-for-learning-and-behavior-change.md) — design interventions linked to
  a real outcome.
- [Behavioral economics for engagement](04-behavioral-economics-for-engagement.md) — select a mechanism and test
  its boundary conditions.
- [Playtesting and metrics](../game-design/craft/06-playtesting-and-metrics.md) — combine observed behavior with
  qualitative diagnosis.
- [Ethical gamification](../ethics/02-ethical-gamification.md) — set guardrails for pressure and involuntary
  participation.

## Sources

- Hamari, Koivisto, and Sarsa, *Does Gamification Work? A Literature Review of Empirical Studies on
  Gamification* (2014), DOI 10.1109/HICSS.2014.377,
  [Aalto University research portal](https://research.aalto.fi/en/publications/does-gamification-work-a-literature-review-of-empirical-studies-o/)
  — early findings and study limitations. Secondary synthesis.
- Koivisto and Hamari, *The Rise of Motivational Information Systems: A Review of Gamification Research* (2019),
  DOI 10.1016/j.ijinfomgt.2018.10.013, [university
  repository](https://www.utupub.fi/bitstream/handle/10024/165153/Koivisto_Hamari_2019_International_Journal_of_Information_Management.pdf?sequence=1#page=1)
  — scope and variation of the research record.
- Sailer and Homner, *The Gamification of Learning: A Meta-Analysis* (2020), [DOI
  10.1007/s10648-019-09498-w](https://link.springer.com/article/10.1007/s10648-019-09498-w) — outcome families,
  rigor, and moderators.
- Bai, Hew, and Huang, *Does Gamification Improve Student Learning Outcome? Evidence From a Meta-Analysis and
  Synthesis of Qualitative Data in Educational Contexts* (2020), DOI 10.1016/j.edurev.2020.100322, [Educational
  Research Review](https://doi.org/10.1016/j.edurev.2020.100322) — academic outcomes and
  student accounts.
- Koivisto and Hamari, *Demographic Differences in Perceived Benefits From Gamification* (2014), DOI
  10.1016/j.chb.2014.03.007, [Tampere
  University repository](https://trepo.tuni.fi/bitstream/handle/10024/102270/978-952-03-0550-5.pdf#page=167)
  — tenure and demographic associations in Fitocracy.
- Hanus and Fox, *Assessing the Effects of Gamification in the Classroom: A Longitudinal Study on Intrinsic
  Motivation, Social Comparison, Satisfaction, Effort, and Academic Performance* (2015), DOI
  10.1016/j.compedu.2014.08.019,
  [publisher article](https://doi.org/10.1016/j.compedu.2014.08.019) — classroom
  outcomes over a semester.
- Hamari, *Do Badges Increase User Activity? A Field Experiment on the Effects of Gamification* (2017), DOI
  10.1016/j.chb.2015.03.036, [publisher article](https://doi.org/10.1016/j.chb.2015.03.036)
  — successive cohorts in a marketplace.
- Tsay, Kofinas, Trivedi, and Yang, *Overcoming the Novelty Effect in Online Gamified Learning Systems* (2020),
  [DOI 10.1111/jcal.12385](https://onlinelibrary.wiley.com/doi/10.1111/jcal.12385) — successive gamified course
  designs.
- Mazeas, Duclos, Pereira, and Chalabaev, *Evaluating the Effectiveness of Gamification on Physical Activity*
  (2022), DOI 10.2196/26779, [JMIR](https://www.jmir.org/2022/1/e26779/) — randomized trials, comparison groups,
  and follow-up.
- Wang, Xu, Zhou, Li, and Zheng, *Effectiveness of Gamification Interventions to Improve Physical Activity and
  Sedentary Behavior in Children and Adolescents* (2025), DOI 10.2196/68151, [JMIR Serious
  Games](https://games.jmir.org/2025/1/e68151/) — meta-analysis of randomized trials in youth.
- Patel et al., *Effectiveness of Behaviorally Designed Gamification Interventions With Social Incentives for
  Increasing Physical Activity Among Overweight and Obese Adults Across the United States* (2019), DOI
  10.1001/jamainternmed.2019.3505, [STEP UP
  trial](https://jamanetwork.com/journals/jamainternalmedicine/fullarticle/2749761)
  — social incentive arms and follow-up.
- Marion K. Campbell, Gilda Piaggio, Diana R. Elbourne, and Douglas G. Altman, [*CONSORT 2010 Statement: Extension to Cluster Randomised Trials*](https://doi.org/10.1136/bmj.e5661) (2012, *BMJ*) — recruitment, sample size, allocation, and analysis for trials that assign groups.
