# Behavioral economics for engagement

**Reviewed:** 2026-12-20 · **Applies to:** both · **Level:** practice

> Behavioral economics and related motivation research explain how framing, past effort, and the decision
> environment can change what people do. Use these mechanisms when an otherwise valuable activity has a specific
> barrier such as starting, resuming, or making a choice. Test the behavior in context, including what happens
> when the frame or incentive goes away.

## The idea

Several different mechanisms can produce the same short-term rise in activity. The prospect of finishing feels
different from the pressure of losing a streak, and both differ from making an option easier to choose. Identify
the proposed mechanism before choosing a UI or a reward. The evidence below ranges from controlled lab
experiments to field experiments and meta-analyses. The names alone tell you little about plausible effect size
for a new product.

### Progress, investment, and restarting

| Mechanism | What changes | Design use | Evidence and replication caveat |
|---|---|---|---|
| Endowed progress | A person sees a goal as already underway, even when the remaining effort is the same. | Credit a real completed setup step or disclose a starter credit, then state what remains. | Nunes and Drèze (2006) found effects in a loyalty-program field experiment and follow-up studies. Kivetz et al. (2006) also report effects of apparent head starts in reward programs. Check transfer beyond tangible rewards and avoid fabricated progress. |
| Goal gradient | Effort can rise as a valued goal comes into reach. | Show the remaining work for a finite milestone and explain the benefit of finishing. | Kivetz, Urminsky, and Zheng (2006) found acceleration in café purchases and online song rating as rewards approached. Milestone completion can end the acceleration. Test behavior beyond the threshold and allow for people who never start. |
| Loss aversion and streaks | In prospect theory, losses relative to a reference point can weigh more than comparable gains. A streak can also become a goal in its own right. | Offer a private, forgiving continuity record. Preserve historical progress and give a clear restart with no payment. | Kahneman and Tversky (1979) supplied evidence on risky choice. Silverman and Barasch (2023) tested intact and broken logged streaks and found effects that depended on how breaks were attributed and whether repair was possible. Those studies give direct evidence about streak representation, with no universal loss multiplier or proof of a single mechanism. |
| Zeigarnik effect | Unfinished or interrupted tasks may be remembered better than completed ones. | Keep unfinished tasks findable in a resume view so return can work even if users forget. | Ghibellini and Meier's meta-analysis (2025) found no general recall advantage for unfinished tasks. Replication has been sensitive to setting and task. |
| Ovsiankina effect | Given another opportunity, a person may spontaneously resume an interrupted task. | Preserve work and show the next action after interruptions. | Ghibellini and Meier (2025) found a general resumption tendency across the reviewed studies. Measures and conditions vary. A short interruption in an experiment differs from coming back to an app later. |
| IKEA effect | Successful effort spent creating something can increase the value its creator assigns it. | Let a player decorate a space or a user tailor a plan with a clear path to a usable result. | Norton, Mochon, and Ariely (2012) found effects in experiments with physical objects. The effect diminished when work was unsuccessful or the output was destroyed. Transfer to routine digital setup needs a local test. |
| Sunk cost | Irrecoverable prior effort or money can affect whether people continue or use something they bought. | Make the future cost and benefit of continuing legible. Preserve portable work so leaving is viable. | Arkes and Blumer (1985) documented the effect in experiments and field behavior. Roth, Robbert, and Straus (2015) found meta-analytic support with moderators and differences between continuing an investment and using a purchase. Past spending may also correlate with existing preference. |

### Starting, choosing, and remembering

| Mechanism | What changes | Design use | Evidence and replication caveat |
|---|---|---|---|
| Commitment devices | A person chooses a present constraint or arrangement to help carry out a future plan when preferences may shift. | Let users opt into a scheduled practice slot or a mutual commitment. Make risks explicit and cancellation proportionate. | Bryan, Karlan, and Nelson (2010) review field evidence, including hard contracts and softer arrangements. Take-up, effectiveness, and welfare vary. A reminder alone acts as a prompt unless it changes the commitment or consequences. |
| Fresh start | A meaningful time boundary can make a new period feel distinct from past setbacks. | Offer a restart at a user-chosen landmark such as the next week or a return from leave. Retain the activity history. | Dai, Milkman, and Riis (2014) found increased aspirational activity around temporal landmarks in archival field studies. The analyses track starts or commitment, with limited evidence for persistence or the proposed psychological pathway. |
| Temptation bundling | Pairing an immediately enjoyable activity with a useful one can make starting the useful activity more attractive. | Offer an optional audio activity that pairs naturally with a walk and can be accessed independently. | Milkman, Minson, and Volpp (2014) found that gym attendance initially rose in a field experiment pairing visits and audiobooks. Effects waned over time. Preference for the bundle and fit between the tasks matter. |
| Social norms and the boomerang | A descriptive norm reports what peers do. Comparing against it can draw people on both sides toward the norm. An injunctive cue conveys approval or disapproval. | Use truthful, relevant comparisons sparingly. If lower usage is the goal, explicitly affirm people who already use less, and give them a private view. | Schultz et al. (2007) found both conservation and increased consumption after descriptive feedback about household energy. An approval cue countered the increase among low users. The result is a field test in one setting. Effects depend on reference group, baseline, and incentive. |
| Defaults | A preselected option can be interpreted as a recommendation, accepted to save effort, or treated as the status quo. | Preselect a low-burden setting and make the alternatives visible and easy to change. Seek active choice for consequential settings such as public sharing. | Jachimowicz et al. (2019) found a positive average default effect in a meta-analysis with substantial variation. Adoption by default gives limited evidence that the option fits the user's preferences. |
| Choice overload | A difficult selection can lead to deferral or lower satisfaction when options are hard to compare. | Present a concise starting view, meaningful comparisons, and access to the full set. Measure decision quality as well as completion. | Scheibehenne, Greifeneder, and Todd (2010) reported an average near zero with considerable variation. Chernev, Böckenholt, and Goodman (2015) found moderators including decision difficulty, assortment complexity, preference uncertainty, and decision goal. A universal limit on choice lacks support. |
| Peak-end rule | Intense moments and the end can influence the remembered evaluation of a bounded experience. | Fix painful peaks such as a confusing error and give users a clear, useful finish. | Kahneman et al. (1993) tested brief painful episodes. Alaybek et al. (2022) found a substantial relationship with remembered evaluations in meta-analysis, with overall average experience also predictive. Scope, duration, and real-time welfare still matter when transferring to a product. |

## How to apply it

1. Define the real outcome and locate the barrier. Inspect starting, continuing, resuming, deciding, or
   finishing separately. Use interviews and observed behavior to identify what the user was trying to achieve.
2. Choose a mechanism suited to that barrier. For example, genuine progress addresses uncertainty about
   remaining effort. A resume cue addresses an interruption. If either works, adding a loss or social pressure
   has little justification.
3. Write a prediction and its failure mode. If the milestone makes difficult practice feel achievable, users
   should attempt useful exercises. They might also rush easy ones to fill the bar. Decide how to distinguish
   these outcomes.
4. Compare against a baseline with equivalent task access and information. Where feasible, change one
   presentation or contingency at a time and keep other prompts, incentives, and channels constant.
5. Check sustained value and harm. Inspect behavior after a threshold, lapse, or end of support. Pair the task
   outcome with guardrails such as pressure, choice reversals, or low-quality completions. Preserve consent,
   settings, and exit paths.

## Worked example

In a hypothetical habit-tracking app for daily exercise, people miss an activity and subsequently stop following
their plan. Interviews and task observation should distinguish a scheduling problem, an inaccessible goal, a
broken record, and guilt from a streak.

Suppose users understand the goal and want to resume, but the history highlights the break. Keep completed
activities visible. At the next chosen opportunity, show a simple way to reschedule the unfinished activity or
set a more suitable plan for the new week. Leave rewards and reminders as they were for the comparison. Track
completed activities after a missed session and voluntary continuation after reminders end. Ask whether the
interface made people feel pressured to exercise when they intended to rest.

If a later test targets initiation, consider offering a favorite podcast as an optional walking companion. Keep
that test separate from the restart view so a positive result can be attributed to the appropriate change.

Use the same app to audit the choice about exercise reminders. Tell users the objective in plain language.
The setting helps them remember activity at a time they choose and protects time they set aside for rest.
List financial incentives or commitments separately if the design includes them. Thaler and Sunstein
(2021, final edition) describe defaults, ordering, and ease of action as parts of the choice environment.

| Design decision | What to compare or inspect |
| --- | --- |
| Active choice or default | Compare an on/off choice with neither option preselected against the same choice with Off preselected. Use the same labels and offer a way to continue without setup in both versions. Ask for a schedule before sending reminders. |
| Ordering | Give both options equal prominence. Check separately whether reversing the order changes the choices people make or what they believe the app recommends. |
| Friction and exits | Walk turning reminders on and off from the same settings screen with a schedule already saved. Check that either change takes comparable effort. Provide a direct mute control from a reminder, honor quiet hours immediately, and keep the plan and history available either way. |

Measure decision quality by asking whether people can explain what they chose and when a reminder will
arrive, then compare the setting with their stated preference. On follow-up, assess regret, unwanted
messages, deliberate reversals, and completed chosen activity. A higher opt-in rate alone gives little
reason to prefer one flow.

## Evidence and limits

Milkman et al. (2021) ran a *Nature* megastudy that randomized gym members across 53 interventions and a placebo
control under a common measurement design. Milkman et al. (2021) report that 45% of the interventions
increased weekly gym visits relative to the placebo control during the program at the study's unadjusted
significance threshold, and 8% did so in the following four weeks. The top-performing program included
small incentives for returning after a missed workout. This is comparatively strong field evidence for
comparing interventions in that setting. The top result is an estimate selected from many arms and should
be tested again. Gym check-ins measure attendance. Health outcomes and applicability to people without gym
access need separate evidence.

DellaVigna and Linos (2022) found smaller average effects in the trials run by two government nudge units
than in the published academic studies they compared. Treat the results as evidence about scale and
selection in those samples. Estimate the benefit and burden again with the people and setting of the
actual release.

Use field experiments to estimate what changed in a real setting and follow-up to see whether it persisted. Use
lab work to refine a mechanism and test the boundary conditions directly. Meta-analyses can summarize variation
across studies. They cannot resolve substantial differences in outcomes or populations for a specific product.
For several mechanisms here, evidence comes from related tasks or consumer settings with limited evidence of
long-term digital transfer.

## Common mistakes

- Treating streak loss as a uniquely validated explanation for every change in return behavior.
- Showing a progress bar when the remaining effort is unknown or moving the milestone as users approach it.
- Interrupting deliberate work on purpose to exploit a disputed recall effect.
- Aggregating social-norm effects across users who start above and below the advertised norm.
- Counting every accepted default or completed milestone as a decision the user endorses.

## When not to use it

Skip behavioral framing when the obstacle is missing functionality, material access, or a task users have no
good reason to perform. Avoid penalty-based commitment, forced disclosure, and loss framing in sensitive
settings or where the audience has limited ability to opt out. When defaults have consequential effects, make
the terms visible and evaluate user understanding as well as uptake.

## Related

- [Self-determination theory](01-self-determination-theory.md) — evaluate pressure and continued interest after
  incentives.
- [Gamification evidence](06-gamification-evidence.md) — design a credible comparison and measure persistence.
- [Fogg Behavior Model](../gamification/06-fogg-behavior-model.md) — distinguish motivation gaps from ability
  and prompt problems.
- [Ethical gamification](../ethics/02-ethical-gamification.md) — check that users can decline, pause, or leave.

## Sources

- Nunes and Drèze, *The Endowed Progress Effect: How Artificial Advancement Increases Effort* (2006), DOI
  10.1086/500480,
  [Journal of Consumer Research](https://academic.oup.com/jcr/article-abstract/32/4/504/1787425)
  — effects of a head start.
- Kivetz, Urminsky, and Zheng, *The Goal-Gradient Hypothesis Resurrected: Purchase Acceleration, Illusionary
  Goal Progress, and Customer Retention* (2006), DOI 10.1509/jmkr.43.1.39,
  [paper](https://business.columbia.edu/sites/default/files-efs/pubfiles/1200/goalgradient.pdf#page=1) — effort
  near a reward.
- Kahneman and Tversky, *Prospect Theory: An Analysis of Decision under Risk* (1979), [DOI
  10.2307/1914185](https://www.jstor.org/stable/1914185), [paper](https://web.mit.edu/curhan/www/docs/Articles/15341_Readings/Behavioral_Decision_Theory/Kahneman_Tversky_1979_Prospect_theory.pdf) — reference-dependent preferences under risk.
- Silverman and Barasch, *On or Off Track: How (Broken) Streaks Affect Consumer Decisions* (2023), DOI
  10.1093/jcr/ucac029, [Journal of Consumer
  Research](https://academic.oup.com/jcr/article/49/6/1095/6623414)
  — intact and broken logs.
- Ghibellini and Meier, *Interruption, Recall and Resumption: A Meta-Analysis of the Zeigarnik and Ovsiankina
  Effects* (2025), [Humanities and Social Sciences Communications](https://www.nature.com/articles/s41599-025-05000-w), DOI 10.1057/s41599-025-05000-w — distinct results for
  memory and resumption.
- Norton, Mochon, and Ariely, *The IKEA Effect: When Labor Leads to Love* (2012), [DOI
  10.1016/j.jcps.2011.08.002](https://myscp.onlinelibrary.wiley.com/doi/abs/10.1016/j.jcps.2011.08.002) —
  valuation and successful completion.
- Arkes and Blumer, *The Psychology of Sunk Cost* (1985), DOI 10.1016/0749-5978(85)90049-4,
  [paper](https://cognition.aau.at/bg/BA/Arkes%20%26%20Blumer%201985.pdf#page=1) — original field and
  experimental evidence.
- Roth, Robbert, and Straus, *On the Sunk-Cost Effect in Economic Decision-Making: A Meta-Analytic Review*
  (2015), [DOI 10.1007/s40685-014-0014-8](https://link.springer.com/article/10.1007/s40685-014-0014-8) — use and
  progress decisions.
- Bryan, Karlan, and Nelson, *Commitment Devices* (2010), [DOI
  10.1146/annurev.economics.102308.124324](https://www.annualreviews.org/content/journals/10.1146/annurev.economics.102308.124324)
  — research review on voluntary constraints.
- Dai, Milkman, and Riis, *The Fresh Start Effect: Temporal Landmarks Motivate Aspirational Behavior* (2014),
  [DOI 10.1287/mnsc.2014.1901](https://pubsonline.informs.org/doi/10.1287/mnsc.2014.1901) — evidence around
  temporal landmarks.
- Milkman, Minson, and Volpp, *Holding the Hunger Games Hostage at the Gym: An Evaluation of Temptation
  Bundling* (2014), [DOI 10.1287/mnsc.2013.1784](https://pubsonline.informs.org/doi/10.1287/mnsc.2013.1784) —
  audiobook field experiment.
- Schultz, Nolan, Cialdini, Goldstein, and Griskevicius, *The Constructive, Destructive, and Reconstructive
  Power of Social Norms* (2007), DOI 10.1111/j.1467-9280.2007.01917.x,
  [paper](https://sparq.stanford.edu/sites/g/files/sbiybj19021/files/media/file/schultz_et_al._2007_-_power_of_social_norms.pdf) — descriptive and injunctive messaging
  in households.
- Jachimowicz, Duncan, Weber, and Johnson, *When and Why Defaults Influence Decisions: A Meta-Analysis of
  Default Effects* (2019), DOI 10.1017/bpp.2018.43, [Cambridge University
  Press](https://www.cambridge.org/core/journals/behavioural-public-policy/article/when-and-why-defaults-influence-decisions-a-metaanalysis-of-default-effects/67AF6972CFB52698A60B6BD94B70C2C0)
  — heterogeneous default effects.
- Scheibehenne, Greifeneder, and Todd, *Can There Ever Be Too Many Options? A Meta-Analytic Review of Choice
  Overload* (2010), DOI 10.1086/651235, [University of
  Basel](https://edoc.unibas.ch/entities/publication/1cd7cefa-8ab9-4be8-9a0f-5412feb5350d) — near-zero pooled
  choice overload effect.
- Chernev, Böckenholt, and Goodman, *Choice Overload: A Conceptual Review and Meta-Analysis* (2015), [DOI
  10.1016/j.jcps.2014.08.002](https://myscp.onlinelibrary.wiley.com/doi/10.1016/j.jcps.2014.08.002) — moderators
  of choice overload.
- Kahneman, Fredrickson, Schreiber, and Redelmeier, *When More Pain Is Preferred to Less: Adding a Better End*
  (1993), DOI 10.1111/j.1467-9280.1993.tb00589.x,
  [paper](https://www.ius.uzh.ch/dam/jcr%3A5ae9adc9-61ec-4174-b37c-4b752f36c23b/Kahnemann%20et%20al.%20-%20When%20More%20Pain%20is%20Preferred%20to%20Less%20%281993%29.pdf#page=2)
  — experiment on remembered experience.
- Alaybek et al., *All’s Well That Ends (and Peaks) Well? A Meta-Analysis of the Peak-End Rule and Duration
  Neglect* (2022), DOI 10.1016/j.obhdp.2022.104149, [study
  abstract](https://www.researchgate.net/publication/360024293_All%27s_well_that_ends_and_peaks_well_A_meta-analysis_of_the_peak-end_rule_and_duration_neglect)
  — pooled evidence on retrospective evaluation.
- Milkman et al., *Megastudies Improve the Impact of Applied Behavioural Science* (2021), DOI
  10.1038/s41586-021-04128-4, [Nature](https://www.nature.com/articles/s41586-021-04128-4) —
  randomized comparison of gym attendance interventions.
- Richard H. Thaler and Cass R. Sunstein, [*Nudge*](https://yalebooks.yale.edu/book/9780300262285/nudge/) (final edition, 2021, Yale University Press) — choice architecture and freedom to choose.
- Stefano DellaVigna and Elizabeth Linos, [*RCTs to Scale: Comprehensive Evidence From Two Nudge Units*](https://onlinelibrary.wiley.com/doi/abs/10.3982/ECTA18709) (2022, *Econometrica*) — comparison of published nudge studies and trials run at scale.
