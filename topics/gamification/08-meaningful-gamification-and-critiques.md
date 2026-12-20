# Meaningful gamification and critiques

**Reviewed:** 2026-12-20 · **Applies to:** apps · **Level:** advanced

> Meaningful gamification helps people connect an activity to their own goals and explore it on terms they
> understand. Use Nicholson's RECIPE when a product needs a reason to participate beyond the offer of a
> reward. Test whether the underlying activity improves, participation remains voluntary and the benefit
> survives removal of incentives.

## The idea

Sebastian Deterding, Dan Dixon, Rilla Khaled and Lennart Nacke (2011) defined gamification as the “use of
game design elements in non-game contexts”. Their account distinguishes gameful design, which draws on
features of structured gameplay to create gameful experiences, from a broader concept of playful design. A
gameful design might let people choose an objective, act within rules and interpret consequences. The
definition identifies a class of design. Whether an implementation benefits people is an empirical and
ethical question.

Scott Nicholson's user-centered framework (2012) starts from the user's context. It draws on organismic
integration theory, part of [Self-Determination Theory](../psychology/01-self-determination-theory.md), to
explain how people can come to endorse a task because its value matters to them. It also draws on
situational relevance, motivation in context, Universal Design for Learning and player-generated content. In
practice, offer multiple ways to engage, let people bring their own goals and give them information they can
use to interpret progress.

Nicholson's *A RECIPE for Meaningful Gamification* (2015 volume, first published online in 2014) turns that
proposal into design questions.

| Ingredient in Nicholson (2015) | Design move | What to check with users |
| --- | --- | --- |
| Reflection | Invite people to connect what happened to their own goals and consider a future action. | Can they describe what changed and where they could use it outside the product? |
| Exposition | Reveal a narrative that makes the underlying situation and choices easier to understand. Let users shape parts of it where appropriate. | Does the story clarify why decisions matter? |
| Choice | Offer meaningful paths, goals, difficulty or a plain workflow. | Can someone choose a different course or decline without losing essential access? |
| Information | Explain how actions affect outcomes and why feedback appears. | Can people explain the criteria and use feedback to improve a decision? |
| Play | Create room to try ideas safely, improvise and recover from errors. | Can users experiment without a permanent penalty or a hit to their standing? |
| Engagement | Support involvement with the activity and, where useful, with peers. | Can people get useful support or find an appropriate challenge on their own? |

### Critiques and their design implications

- **Exploitationware.** Ian Bogost (2011) argues that commercial gamification can use the appeal of games to
  sell shallow control systems and extract value from users. Trace who gets the benefit for each action the
  system encourages. Inspect who supplies the time, data or unpaid work.
- **Pointsification.** Margaret Robertson (2010) argues that points are a narrow tool and that adding them
  alone can leave out qualities such as choice and consequence. Look for an interesting decision or
  informative feedback in the experience with the score hidden.
- **Controlling rewards.** Alfie Kohn's *Punished by Rewards* (1993) argues that incentives can shift
  attention toward securing the reward, narrow experimentation and harm relationships. Ask whether users
  experience a reward as useful information or pressure. In mandatory settings, check how the system affects
  people who have little power to decline.
- **Goodhart's law.** Once incentives depend on a proxy, people can improve the proxy in ways that degrade
  the underlying outcome. Marilyn Strathern's analysis of university audit (1997) applies this idea to
  performance measurement. In a language app, a reward for completed drills can encourage easy repetition
  while leaving conversational ability untested.

## How to apply it

1. **Find a user-endorsed outcome.** Ask what someone wants to do, why it is worth doing, and what currently
   gets in the way. Observe existing workarounds and include people who would be free to decline the game
   elements.
2. **Specify the job of the mechanic.** Pick the RECIPE ingredients that address the barrier. A
   hard-to-interpret result calls for information. A safe place to try a different strategy calls for play.
   A person already satisfied with the plain flow should be able to keep it.
3. **Review the incentive as a user would.** Identify the easiest way to earn the score, preserve a streak
   or win a rank. Check whether it advances the goal. Look for quantity replacing quality, tasks being split
   or repeated to score, and people avoiding work the measure ignores.
4. **Compare against usable plain functionality.** If the proposed change includes better feedback or
   content, retain that improvement in the baseline so you can test the added effect of the game elements.
   Choose an observation window that covers first use and ordinary repeat use.
5. **Observe outcomes and costs.** Measure task quality, skill transfer or another outcome users value.
   Compare voluntary participation and self-reported interest while rewards are available and after their
   removal, where feasible. Ask people who opted out or left what drove that choice.
6. **Set a condition for revising or removing the mechanic.** Decide in advance what to do if the proxy
   rises while task quality, access or perceived autonomy worsens. Assign someone to review the data and
   provide a clear path for users to report pressure or unfair scoring.

| Signal | What to investigate |
| --- | --- |
| Reward claims rise and the unscored assessment is flat. | Sample actual work. Find which actions earn rewards and what skill or outcome the scoring rule misses. |
| Participation drops below baseline when incentives end. | Check prior interest, seasonal changes, the user experience of removal and whether the plain comparison group also fell. |
| People avoid harder tasks or unfamiliar strategies. | Check whether the scoring rule makes success too costly to risk. Review retry, feedback and privacy settings. |
| More people participate while complaints or opt-outs cluster in a subgroup. | Check access, public exposure, time constraints and power differences. Overall usage can conceal unequal burdens. |

When checking proxy distortion, sample work without using the gamified score to select examples. Include
work that earns few points and user goals the score does not record. Let a reviewer assess task quality
without seeing the score. If the underlying work is hard to rate at scale, use qualitative review during the
pilot before tying access or recognition to the metric.

## Worked example

A hypothetical B2B expense-reporting tool is considering a leaderboard for the fastest submissions.
Employees want reimbursement with minimal rework. Finance wants reports with enough evidence to review.
Ranking elapsed time would reward submitting fast and leave accuracy to a later stage.

- **Information and choice.** Give people field-level explanations and allow them to save or submit the
  report when ready. Make a private progress checklist available without public rank.
- **Play and reflection.** Offer a sandbox with a fictional receipt and an ambiguous category. After the
  employee sees the consequences of a choice, invite them to explain what they would check in a real report.
  Keep practice actions out of employee performance records.
- **Evaluation.** Compare a usable checklist with and without the sandbox for employees who can choose to
  practice. Check correct first submissions and corrections after review. Ask if the sandbox helps with an
  unfamiliar receipt and whether it feels like an extra requirement.

If submission counts increase while corrections and employee workload rise, revisit the rule or remove the
game element. If the checklist resolves the problem by itself, the workflow has a clear stopping point for
design.

## Evidence and limits

- **Frameworks and critique.** Deterding et al. (2011) propose a definition, and Nicholson (2012, 2015)
  proposes a theory and a set of design ingredients. Bogost (2011), Robertson (2010) and Kohn (1993) offer
  arguments to test against the design. These sources do not yield an effect size for a RECIPE intervention.
- **Original overjustification study.** Lepper, Greene and Nisbett (1973) studied preschool children who
  already showed interest in drawing. Children who expected a reward for drawing later spent less
  free-choice time on it than children in the unexpected-reward and no-reward groups. The result concerns
  prior interest and the conditions of that reward.
- **Meta-analyses and debate.** Deci, Koestner and Ryan (1999) found lower subsequent free-choice
  participation under several expected, contingent reward conditions, alongside positive effects of
  informational feedback in their aggregate. Cameron, Banko and Pierce (2001) reported narrower harms,
  particularly when tangible, expected rewards were loosely tied to performance on an initially interesting
  task. They distinguished effects by reward contingency and initial task interest. The debate concerns
  which studies and conditions to pool and what outcomes represent intrinsic motivation.
- **Implication for measurement.** Time doing a rewarded task, free choice after removal and self-reported
  interest answer different questions. Preserve the distinction when reviewing results. A reduction in
  voluntary activity deserves investigation alongside changes in quality and the person's own explanation.

## Common mistakes

- Asking users what reward they want before asking what outcome they value.
- Adding reflection as a mandatory form or collecting personal reflections for supervisory scoring.
- Scoring optional experimentation by success on the first attempt.
- Interpreting every reduction after a reward ends as overjustification without a baseline.
- Treating a disclosed scoring rule as harmless when users have little power to decline.

## When not to use it

- When the plain activity is incomplete, unreliable or inaccessible. Repair those conditions first.
- When the proposed reward encourages users to optimize a proxy at the expense of safety, quality or
  fairness.
- When the relationship makes opting out costly, such as a public workplace ranking employees cannot avoid.

## Related

- [Self-Determination Theory](../psychology/01-self-determination-theory.md) covers internalization and motivational needs.
- [Gamification elements catalog](07-gamification-elements-catalog.md) describes mechanics and the evidence for specific designs.
- [Ethical gamification](../ethics/02-ethical-gamification.md) covers transparency, choice and exit.
- [Gamification evidence](../psychology/06-gamification-evidence.md) discusses what study designs can establish about benefit.

## Sources

- Sebastian Deterding, Dan Dixon, Rilla Khaled and Lennart Nacke, [*From Game Design Elements to Gamefulness: Defining Gamification*](https://static1.squarespace.com/static/6630ed9bc5eb9f113a59adeb/t/6995dce4ee27166d786c034f/1771429092373/gamification.pdf#page=1) (2011, MindTrek, DOI 10.1145/2181037.2181040) — definition and gamefulness.
- Scott Nicholson, [*A User-Centered Theoretical Framework for Meaningful Gamification*](https://scottnicholson.com/pubs/meaningfulframework.pdf) (2012, Games+Learning+Society) — conference paper on personal relevance and user-centered design.
- Scott Nicholson, [*A RECIPE for Meaningful Gamification*](https://scottnicholson.com/pubs/recipepreprint.pdf) (2015 volume, *Gamification in Education and Business*, DOI 10.1007/978-3-319-10208-5_1) — author preprint of the design framework.
- Ian Bogost, [*Gamification Is Bullshit*](https://www.bogost.com/blog/gamification_is_bullshit.shtml) (2011) — original exploitationware critique.
- Margaret Robertson, [*Can't Play, Won't Play*](https://kotaku.com/cant-play-wont-play-5686393) (2010, author essay republished by Kotaku) — original pointsification argument.
- Alfie Kohn, [*Punished by Rewards*](https://www.alfiekohn.org/punished-rewards/) (first edition, 1993, Houghton Mifflin) — critique of controlling rewards.
- Mark R. Lepper, David Greene and Richard E. Nisbett, [*Undermining Children's Intrinsic Interest With Extrinsic Reward*](https://web.mit.edu/curhan/www/docs/Articles/15341_Readings/Motivation/Lepper_et_al_Undermining_Childrens_Intrinsic_Interest.pdf#page=1) (1973, *Journal of Personality and Social Psychology*, DOI 10.1037/h0035519) — original overjustification experiment.
- Edward L. Deci, Richard Koestner and Richard M. Ryan, [*A Meta-Analytic Review of Experiments Examining the Effects of Extrinsic Rewards on Intrinsic Motivation*](https://pubmed.ncbi.nlm.nih.gov/10589297/) (1999, *Psychological Bulletin*, DOI 10.1037/0033-2909.125.6.627) — reward categories and measures of intrinsic motivation.
- Judy Cameron, Katherine M. Banko and W. David Pierce, [*Pervasive Negative Effects of Rewards on Intrinsic Motivation: The Myth Continues*](https://pmc.ncbi.nlm.nih.gov/articles/PMC2731358/) (2001, *The Behavior Analyst*, DOI 10.1007/BF03392017) — competing meta-analysis.
- Marilyn Strathern, [*Improving Ratings: Audit in the British University System*](https://gwern.net/doc/statistics/decision/1997-strathern.pdf#page=1) (1997, *European Review*, DOI `10.1002/(SICI)1234-981X(199707)5:3<305::AID-EURO184>3.0.CO;2-4`) — Goodhart's law applied to institutional assessment.
