# Werbach's 6D and Player Centered Design

**Reviewed:** 2026-12-20 · **Applies to:** apps · **Level:** practice

> Kevin Werbach and Dan Hunter's 6D framework (2012, revised 2020) turns an objective into a testable set of behaviors and activity loops. Janaki Mythily Kumar and Mario Herger's Player Centered Design (2013) starts with the people doing the work and treats the design as an ongoing program. Use both to connect a proposed mechanic to a user benefit, a meaningful result, and a way to monitor side effects.

## The idea

Werbach and Hunter introduced their design process in *For the Win* (2012). The revised edition (2020)
extends the discussion across business, education, government, and social impact. Their DMC pyramid organizes
game elements from the experience that frames play down to the pieces a designer implements.

| Layer | What it describes | Example in an expense-reporting tool |
| --- | --- | --- |
| Dynamics | Broad patterns and conditions that shape the experience, such as progression, relationships, and constraints | Practice progresses from routine claims to cases with exceptions. |
| Mechanics | Processes that move activity along, such as challenges, feedback, cooperation, and rewards | Users check a draft, see why it failed a check, and can correct it. |
| Components | Concrete features that instantiate the mechanics, such as quests, levels, badges, and progress displays | A practice case and a checklist that updates when a correction passes. |

Think in both directions. Start with the desired experience and choose a mechanism, then check whether the
component actually delivers it. The same progress display can communicate mastery in practice and pressure
someone to rush during a real submission. DMC describes design elements. [MDA](../game-design/foundations/01-mda.md)
uses its own vocabulary to trace how rules give rise to play and player experience.

Kumar and Herger's *Gamification at Work* (first edition, 2013) describes a cycle of knowing the player,
identifying the mission, understanding motivation, applying mechanics, and managing, monitoring and measuring.
The book addresses legal and ethical considerations in a dedicated chapter. In practice those considerations
belong in the design brief and test plan, since they can rule out a mechanic before development.

## How to apply it

### Use 6D to specify behavior and loops

Follow the sequence in Werbach and Hunter (2012, 2020). Keep the results in a brief the team can revise.

- **Define business objectives.** Rank outcomes and name the beneficiary. Specify a baseline, a metric and a
  review window. Separate the outcome, such as fewer valid claims sent back for correction, from delivery
  items such as installing a leaderboard.
- **Delineate target behaviors.** Write each behavior as an actor, action, context, and observable success
  condition. Include a quality condition so the system gives credit for useful work. For a submission,
  verify that requirements are met and exceptions are explicitly routed.
- **Describe players.** Interview people who perform, approve, or depend on the work. Record their goals,
  experience, obstacles, and discretion. Validate differences between roles with observations of their work.
- **Devise activity loops.** An engagement loop runs from motivation to action to feedback that informs the
  next action. A progression loop spans multiple encounters and alternates manageable challenges with
  milestones, recovery, and opportunities to apply a new skill. Sketch each loop, including how users resume
  after a delay or an error.
- **Don't forget the fun.** Prototype the activity and check what people enjoy, such as a satisfying
  correction, an interesting practice case, or helping a colleague. For obligatory work, clarity and relief
  from rework may matter more than an overtly playful presentation.
- **Deploy the appropriate tools.** Pick the smallest set of DMC components that supports the loop. Test
  it against the current workflow or an equivalent usability improvement. Define who can turn the mechanic
  off, how users report problems, and what would justify a wider rollout.

### Use Player Centered Design to run the program

| Step from Kumar and Herger (2013) | What to produce |
| --- | --- |
| Know your player | A map of roles and working conditions. Observe novice users, occasional users, specialists, and people who depend on the resulting work. |
| Identify the mission | A result employees and sponsors can understand and support, with trade-offs and measures of success. |
| Understand motivation | A hypothesis about why employees would welcome the change. Check whether skill, autonomy, social support, or removal of friction offers the strongest explanation. |
| Apply mechanics | A small prototype tied to the mission. Test whether private feedback, practice, or optional teamwork solves the observed problem. |
| Manage, monitor and measure | An owner and review cadence. Track mission outcomes, user experience, uneven effects across roles, and the cost of operating the feature. Iterate or retire mechanics based on the results. |

Review who can see data, whether people can meaningfully decline the game layer, how feedback can be corrected
or appealed, and whether incentives change workload or invite surveillance. Ask the appropriate privacy,
accessibility, HR, and legal owners to review the design for the intended workplace and jurisdiction. Keep the
underlying work accessible when participation in the game layer is declined. Set review triggers for complaints,
quality degradation, and pressure to work outside expected hours.

### Choose the framework by the decision

- Use **6D** when a sponsor has an objective and the team needs a shared way to connect behaviors,
  feedback, progression, and implementation. Use DMC to explain what each proposed feature does.
- Use **Player Centered Design** when teams share a workflow, people have uneven discretion, and ownership
  after rollout is a major design constraint. Map the buyer, users, and people affected by the data.
- For a small B2B change, keep a single brief with the mission, observed player need, target behavior, feedback
  loop, and safeguards. Apply the [proportion matrix](../../playbook/01-proportion-matrix.md) before adding
  visible rewards or a new competitive system.

## Worked example

A hypothetical B2B expense-reporting tool has finance reviewers returning reports for missing evidence.
An observation session follows occasional claimants submitting travel reports and reviewers handling exceptions.

- **Mission and target behavior.** Reduce avoidable rework. Before submitting, the claimant resolves an
  actionable evidence warning or routes a legitimate exception with a reason. Measure returns for missing
  evidence among submitted reports, alongside time to submit and delayed claims.
- **Engagement loop.** A claimant wants their reimbursement processed, adds a receipt, and receives a
  private explanation of which required fields are present and what needs attention. A correction updates
  the checklist. The claimant can resume a draft or ask finance for help.
- **Progression loop.** Offer optional practice with routine receipts first and a travel-policy exception
  after the claimant understands the basics. Keep practice accessible from the help area when a new kind of
  claim arises. Keep the real submission path open throughout.
- **Deployment and operating review.** Compare precise inline error messages with the same messages plus
  the checklist and optional practice. Finance and product review rework, delayed reimbursement, and support
  contacts. Use aggregate reporting for evaluation and keep individual practice activity out of performance reviews.

## Evidence and limits

Both books offer practitioner frameworks for planning and iteration. Their examples can suggest a mechanism
to try. A causal comparison requires a baseline and a study that isolates the proposed change.

Sailer et al. (2017) experimentally compared combinations of game elements in a simulated order-picking
task. A condition with badges, leaderboards, and performance graphs supported competence satisfaction and
perceived task meaningfulness, while a condition with avatars, a meaningful story, and teammates supported
relatedness. Effects on perceived decision freedom were inconclusive. The study speaks to particular bundles
and outcomes in a simulation. In a workplace pilot, assess actual work quality and user experience with the
same care as task activity.

## Common mistakes

- Selecting a points system before identifying the problem in the underlying workflow.
- Rewarding throughput while reviewers absorb the resulting errors or users avoid difficult cases.
- Measuring novelty-period uptake while omitting quality, correction time, and equity across roles.
- Treating assent from a sponsor as evidence that employees welcome the feature.
- Leaving the game layer without a review owner, feedback channel, or retirement plan.

## When not to use it

- Start with a workflow or reliability fix when people already want to act and missing information, a broken form,
  or contradictory policy blocks them.
- Use direct guidance and checks when a delay, shortcut, or mistake has serious consequences.
- Skip persistent progression for an occasional, straightforward task with little skill to build.

## Related

- [Octalysis](01-octalysis.md) — maps motivational hypotheses once the objective and behavior are clear.
- [Gamification elements](07-gamification-elements-catalog.md) — compare concrete tools for a chosen loop.
- [Ethical gamification](../ethics/02-ethical-gamification.md) — review autonomy, pressure, and ways to exit.

## Sources

- Kevin Werbach and Dan Hunter, *For the Win: How Game Thinking Can Revolutionize Your Business* (first edition, 2012), Wharton Digital Press — DMC and the 6D process.
- Kevin Werbach and Dan Hunter, [*For the Win: The Power of Gamification and Game Thinking in Business, Education, Government, and Social Impact*](https://www.pennpress.org/9781613631058/for-the-win-revised-and-updated-edition/) (revised and updated edition, 2020), Wharton School Press, DOI 10.9783/9781613631041 — revised context and framework.
- Janaki Mythily Kumar and Mario Herger, [*Gamification at Work: Designing Engaging Business Software*](https://ixdf.org/literature/book/gamification-at-work-designing-engaging-business-software) (first edition, 2013), Interaction Design Foundation — Player Centered Design, program operation, and legal and ethical considerations.
- Michael Sailer, Jan Ulrich Hense, Sarah Katharina Mayr, and Heinz Mandl, [*How gamification motivates*](https://www.sciencedirect.com/science/article/pii/S074756321630855X) (2017), *Computers in Human Behavior*, DOI 10.1016/j.chb.2016.12.033 — experiment on element bundles and psychological need satisfaction.
