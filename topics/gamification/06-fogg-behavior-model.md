# Fogg Behavior Model

**Reviewed:** 2026-12-20 · **Applies to:** both · **Level:** practice

> BJ Fogg's Behavior Model gives teams a way to diagnose why a specific action fails to happen at a specific
> moment. Look for an actionable cue, the practical ability to act and a reason the person cares about. Use
> Tiny Habits when the person wants to repeat a small action in a stable routine.

## The idea

BJ Fogg introduced the model in *A Behavior Model for Persuasive Design* (2009). In his current
presentation, **B=MAP** means that behavior occurs when motivation, ability and a prompt converge at the
same moment. Use the formula as a mnemonic. It supplies neither measurement units nor a way to compute a
probability.

| Component | Meaning | What to look for |
| --- | --- | --- |
| Motivation | How much the person wants to take this action now. | A personally relevant outcome, competing priorities, or a reason to decline. |
| Ability | How easy the action is for this person here and now. | Missing access or skills, high effort, or a poor fit with the person's routine. |
| Prompt | A cue that connects this moment to the particular action. | Whether the person noticed it, understood what it called for and could act at that time. |

On Fogg's graph, motivation runs up the vertical axis and ability increases to the right. The descending
**action line** represents a qualitative threshold. A timely prompt can succeed above it. A very easy action
can occur with relatively little motivation, while a relatively difficult action takes more motivation when
it is feasible. A prompt below the line is unlikely to work without a change in conditions.

Fogg's 2009 paper called the cue a *trigger*. His model site dates the change to *prompt* to late 2017. In
his 2018 interview with Pete Mockaitis, Fogg explained that he often had to clarify that trigger meant the
cue to act, which people could confuse with the underlying motivation.

### Ability and prompt types

Check the constraint the person faces at the moment. Fogg (2009) also included the social cost of violating
norms. The shortest route can still be unusable if a prerequisite such as access or permission is missing.

| Ability factor in *Tiny Habits* (Fogg, 2019) | What to observe |
| --- | --- |
| Time | Is there enough uninterrupted time at the moment of the cue? Can the person save partway through and resume? |
| Money | Can the person afford the equipment, connectivity or fee the task requires? Is that cost visible before starting? |
| Physical effort | Can the person execute the gestures or movements required, with their usual device or assistive technology? |
| Mental effort | Does the task assume terminology, recall or decisions that exceed what the person already knows? |
| Routine | Does it fit the person's present sequence of activities, or require them to stop and change context? |

| Trigger type in Fogg (2009) | Match it to the situation | Example |
| --- | --- | --- |
| Facilitator | The person wants to act and needs an easier route. | Show an eligible draft with its missing fields highlighted. |
| Spark | The action is feasible and the person's motivation is low. | Explain the practical payoff of a practice task at the point where they can opt in. |
| Signal | Motivation and ability are already sufficient. | Surface a quiet reminder when a draft is ready for review. |

A prompt can carry a tool or a reason to act. Test whether that added help changes the behavior. When there
is little interest and the action is also hard, first check whether the behavior serves a meaningful user
goal.

### Tiny Habits and the Behavior Grid

Fogg's *Tiny Habits* (2019) pairs an **anchor**, a reliably occurring moment in an existing routine, with a
**tiny behavior** the person can do immediately. An immediate, personally meaningful **celebration** marks
success. Choose an anchor with the right location, timing and frequency. Let the user stop after the tiny
behavior even on days when they could do more.

The **Behavior Grid** groups change by direction and duration. Fogg and Hreha's *Behavior Wizard*
(2010) crosses five directions with three durations.

- **Direction:** start something new (green), do something familiar (blue), increase a behavior (purple),
  decrease it (gray), or stop it (black).
- **Duration:** a single occasion (dot), a bounded period (span), or an ongoing change (path).

The classification helps specify the brief. An onboarding action might be a green dot for a first-time user.
A recurring review routine could be a blue path for someone who already knows how to review. Decide which
change is the target before choosing a cue or an evaluation window.

## How to apply it

1. **Specify the action and an eligible moment.** Record who can act, the observable verb, when the
   opportunity arises and why the action is valuable to that person. Map the prerequisites.
2. **Check exposure to the prompt.** Watch a first attempt. Verify visibility, timing, wording,
   accessibility and the destination of any link. Count completion among people who actually had the
   opportunity.
3. **Investigate ability.** Observe where people stall. Try a short path, a usable input alternative, a
   resource such as a template, or a reversible default. Keep safeguards that the task requires.
4. **Check motivation with users.** Ask what they expected and which outcome mattered. When feasible, make
   the benefit visible before asking for effort. Treat a considered refusal as a legitimate outcome.
5. **Test a specific change.** Compare it with the current flow under similar conditions. Record success,
   errors, time to completion and skips. For a recurring action, also observe return at the intended anchor
   and whether it persists when optional prompts are paused.

Return a short diagnosis with the expected behavior, segment and context, strongest evidence for the
barrier, proposed change and test. A drop-off location helps prioritize observation. It can have multiple
causes.

For habit formation, agree on the target action and its natural anchor. During practice, record eligible
opportunities, whether the target action followed the cue, and which app prompts were available. Ask about
perceived automaticity at baseline and at planned follow-ups using Gardner et al.'s (2012) Self-Report
Behavioural Automaticity Index where suitable. With the user's agreement, pause optional reminders for a
comparable window while keeping the natural cue and other supports available. A drop in the action at
otherwise comparable opportunities suggests reliance on reminders. Continued action may still reflect
deliberate planning, so interpret it alongside the automaticity report.

In a hypothetical habit-tracking app for daily exercise, the target could be starting a short walk after
clearing away breakfast. Record walks even when the app stays closed, using a diary if needed. When travel
or a shift change removes the anchor, ask the person which routine now recurs at a feasible time, such as
putting away their lunch, and pair the short walk with that cue. Record the switch and track behavior and
perceived automaticity in the new context. Distinguish opportunities lost during the disruption from
opportunities the person had and chose to skip.

## Worked example

### Onboarding in a hypothetical B2B expense-reporting tool

The useful onboarding action is saving a draft for the first eligible receipt. Watch employees with a
receipt on hand. If they can find the prompt and want a draft but lack the project code, the immediate
barrier is ability. Offer a clearly marked incomplete draft and let them supply the code before submission.
This keeps validation at the point where it is required. Compare successful draft saves, later completion
and coding errors. If people arrive without a receipt, give them a clear way to resume when they have one.

### An unused feature in a hypothetical language-learning app for adults

The team wants interested learners to retrieve a missed phrase from memory after a lesson. Observe whether
learners find the review cue and understand its value. When a separate review tab hides the next action,
pilot a signal on the lesson summary. If the review queue feels too long, offer a tiny version with a single
phrase.

The learner can use finishing the lesson as an anchor, recall that phrase, then acknowledge the attempt when
the correct answer appears. Compare actual retrieval attempts and later recall with the current flow. Track
skips and ask about annoyance. Some learners may prefer reviewing at another time and need a rescheduling
option.

## Evidence and limits

- **Conceptual model.** Fogg's 2009 paper proposes a design model. The action line supplies a qualitative
  diagnosis and requires local evidence to distinguish barriers. A failed trial alone cannot identify the
  missing factor.
- **Related field evidence.** Lally and colleagues (2010) followed people repeating a self-chosen behavior
  in a consistent setting. Participants reported increasing automaticity with repetition, with substantial
  variation between people. This supports investigating stable contexts and tracking automaticity separately
  from completion. The study did not isolate celebration or test B=MAP.
- **Context and measurement.** Wood and Rünger (2016) review how repeating an action in a recurring
  context builds cue–response associations and how a context change can disrupt their expression.
  Gardner et al. (2012) studied a short measure of perceived automaticity. Self-report is subject to recall
  and interpretation, and even an accurate action log leaves the role of the cue uncertain.
- **Practitioner method.** *Tiny Habits* (2019) proposes immediate positive emotion as part of the habit
  recipe. Treat claims about the added effect of celebration as hypotheses to test. A pleasant
  acknowledgment may be worth offering for its immediate experience independently of any effect on
  automaticity.
- **Conditions outside the interface.** Permission, equipment, safety and social pressure may require a
  change to the work environment. Repeated prompts can burden users and will leave a missing prerequisite
  unresolved.

## Common mistakes

- Naming an aspiration such as learning a language as the target behavior.
- Adding a stronger motivator when the real problem is a missing prerequisite.
- Treating notification delivery as proof a person saw the prompt and could act.
- Making the tiny action easy to log while leaving the useful activity hard to do.
- Inferring habit from consecutive completions without checking cue or automaticity.

## When not to use it

- When the behavior is a proxy for an unclear user goal. First establish whether it helps.
- When legal, safety or organizational prerequisites require deliberation or coordination. Use the model for
  individual steps within those constraints.
- When the intervention would make it easier for the product to obtain an action that the person wants to
  avoid.

## Related

- [The Hook Model](05-hook-model.md) uses Fogg to explain the action phase of a recurring product loop.
- [Onboarding and tutorials](../game-design/craft/02-onboarding-and-tutorials.md) covers first-use instruction and sequencing.
- [Learning and behavior change](09-gamification-for-learning-and-behavior-change.md) distinguishes completion from learning and transfer.
- [Ethical gamification](../ethics/02-ethical-gamification.md) covers consent and control over prompts.

## Sources

- BJ Fogg, [*A Behavior Model for Persuasive Design*](https://www.demenzemedicinagenerale.net/images/mens-sana/Captology_Fogg_Behavior_Model.pdf#page=1) (2009, Persuasive Technology conference, DOI 10.1145/1541948.1541999) — original model, simplicity factors and trigger types.
- BJ Fogg, [*Fogg Behavior Model*](https://www.behaviormodel.org/) (reviewed December 2026) — B=MAP and the action line.
- BJ Fogg, [*Prompts in the Fogg Behavior Model*](https://www.behaviormodel.org/prompts/) (reviewed December 2026) — prompt types and date of terminology change.
- BJ Fogg, [*How to Form Habits the Smart Way*](https://awesomeatyourjob.com/317-how-to-form-habits-the-smart-way-with-bj-fogg-phd/) (2018 interview with Pete Mockaitis) — Fogg's explanation for renaming the cue.
- BJ Fogg, *Tiny Habits: The Small Changes That Change Everything* (first US edition, 2019, Houghton Mifflin Harcourt) — anchors, tiny actions, ability factors and celebration.
- BJ Fogg, [*Fogg Behavior Grid*](https://www.behaviorgrid.org/) (site version updated 2018) — later grid and its relation to the original.
- BJ Fogg and Jason Hreha, [*Behavior Wizard: A Method for Matching Target Behaviors with Solutions*](https://doi.org/10.1007/978-3-642-13226-1_13) (2010, Persuasive Technology conference) — classification by change direction and duration.
- Phillippa Lally, Cornelia H. M. van Jaarsveld, Henry W. W. Potts and Jane Wardle, [*How Are Habits Formed: Modelling Habit Formation in the Real World*](https://doi.org/10.1002/ejsp.674) (2010, *European Journal of Social Psychology*) — field evidence on automaticity and context.
- Wendy Wood and Dennis Rünger, [*Psychology of Habit*](https://www.annualreviews.org/content/journals/10.1146/annurev-psych-122414-033417) (2016, *Annual Review of Psychology*) — secondary review of context cues, repetition, and disruption.
- Benjamin Gardner, Charles Abraham, Phillippa Lally and Gert-Jan de Bruijn, [*Towards Parsimony in Habit Measurement*](https://doi.org/10.1186/1479-5868-9-102) (2012, *International Journal of Behavioral Nutrition and Physical Activity*) — validation of an automaticity subscale.
