# The Hook Model

**Reviewed:** 2026-12-20 · **Applies to:** apps · **Level:** practice

> Nir Eyal's Hook Model describes how a recurring situation can come to cue the use of a product. Use it
> when users already face a recurring need and the product can reliably help at that moment. Test whether
> the loop improves the user's routine and whether users can interrupt it on their own terms.

## The idea

Nir Eyal, with Ryan Hoover, presented the Hook Model in *Hooked: How to Build Habit-Forming Products*
(Portfolio, 2014). The book draws on product examples and behavioral research to propose a design pattern.

As of December 2026, Penguin Random House lists a Portfolio paperback dated October 2026. Its catalog
description mentions an added case study and also appears on the 2014 listing. Penguin's UK listing
separately announces a May 2027 paperback with an updated foreword.

| Phase in *Hooked* (2014) | What it does | What to look for |
| --- | --- | --- |
| Trigger | An external trigger supplies the cue, such as a reminder the user scheduled. An internal trigger is an association with a thought, emotion or situation that can bring the product to mind. | Identify the situation that users already describe. Ask what they normally do when it occurs. |
| Action | The user performs a simple action in anticipation of a reward. Eyal draws on Fogg's account of motivation, ability and a cue converging at the moment of action. | Identify the shortest usable path to the benefit and test it in that situation. |
| Variable reward | Something about the payoff varies. *Tribe* covers social rewards such as recognition. *Hunt* covers discovering information or acquiring resources. *Self* covers personal outcomes such as solving a problem or finding out what one has mastered. | Keep the core benefit reliable. Where variety matters, identify exactly what varies and give the session a clear end. |
| Investment | An action builds stored value, such as saved preferences or a practice history. It can also load the next trigger by creating a future event, such as scheduling a review or inviting a reply. | Link each extra request to a benefit the user can see next time. Give users control over stored data and any future reminder. |

In Eyal's *Habit Zone*, frequency is how often the behavior occurs. Perceived utility is
the user's sense of how well the action meets the need compared with available alternatives. Eyal proposes
that sufficient frequency and utility can put a behavior in range of habitual use. Treat the graph as a
qualitative heuristic. Use the actual cadence of the underlying need when deciding whether to design for
habit.

### The Manipulation Matrix

Eyal's *Hooked* (2014) asks whether the maker would use the product and whether it materially improves the
user's life. The workbook phrases the first axis as whether the maker uses it.

| User benefit | Maker uses it | Maker does not use it |
| --- | --- | --- |
| Material improvement | Facilitator | Peddler |
| No material improvement | Entertainer | Dealer |

Treat the label as the start of an ethics review. A maker's preference gives limited insight into
interruptions, peer pressure or the stakes for people in the target audience. A team outside that audience
can investigate benefit with users who face the need. Ask users what they would miss if the loop
disappeared, who bears the costs, and whether the company benefits from use beyond the point of user value.

### Indistractable

In *Indistractable* (2019), Eyal approaches the same problem from the user's side. His practice is to notice
internal sources of distraction, reserve time for intended activities, manage external cues and use
voluntary pacts to protect commitments. In a product, that suggests user-chosen schedules, quiet hours, a
clear completion state and controls that remain easy to find after onboarding. A person should be able to
pause the loop and return when they choose.

## How to apply it

1. **Name the useful behavior and its cadence.** Write down who wants to do what, in which situation, and
   what they get from doing it. Use interviews or diaries to check how often the situation actually arises
   and which substitutes people use.
2. **Trace the existing loop.** Identify the real cue and the first action. Observe people trying it with
   their usual device, time constraints and distractions. Use the [Fogg Behavior
   Model](06-fogg-behavior-model.md) to identify why a wanted action stalls.
3. **Deliver the value early.** Specify the predictable outcome and decide if the experience benefits from
   any variation. Check whether each variation still helps the user complete the task. Give users a visible
   stopping point.
4. **Justify the investment.** Ask for it after the first useful outcome. Identify what it improves next
   time, whether it schedules a cue, and how the user can edit, export or remove what they have saved.
5. **Review incentives and controls.** Apply the matrix, then make mute, skip and exit easy to use. Check
   what happens when someone misses a session, disables reminders or wants to leave with their data.
6. **Test against a simpler baseline.** Keep the core utility the same and add one change at a time. Compare
   task success, returns tied to a real need and perceived control. Ask about unwanted checking and
   interruptions. Where appropriate and agreed to, observe whether the behavior survives a period without
   product reminders.

Record the behavior, user benefit, natural cue, action, payoff, investment, next cue and stopping condition.
Keep a note of each benefit or cost that still needs testing.

| What the pilot shows | What to check next |
| --- | --- |
| Users respond to reminders and seldom initiate the action themselves. | Ask what happens at the natural cue and whether the action ever comes to mind there. Check whether reminders arrived during an actual opportunity. |
| Users start promptly and stop before getting the promised benefit. | Watch the action in context. Fix confusing steps, unavailable input or a mismatch between the prompt and the destination. |
| Users finish and skip the proposed investment. | Check whether it creates enough future value to justify the effort or data request. Test keeping it optional or offering it when they next need it. |
| Visits rise while users say they are checking beyond their intent. | Review the trigger and stopping point. Remove the prompt or variable payoff that drives the unwanted sessions, then reassess user benefit. |

## Worked example

A hypothetical language-learning app for adults serves people who want to practice recall while waiting for
their morning coffee. Interviews would establish whether that gap exists and whether it is a useful time to
study.

- **Trigger.** The learner can choose a quiet reminder. Starting the coffee maker can become a cue to open
  practice when it fits their routine.
- **Action.** Open directly to a short review. Let the learner retrieve the first phrase without browsing
  lessons or choosing a mode.
- **Reward.** Show whether the learner recalled the phrase and explain the correction. Vary the example
  sentences to test recall across contexts and end the set visibly.
- **Investment.** Offer to save a troublesome phrase to a review queue. Show when it will reappear and let
  the learner edit the queue and choose whether it schedules a reminder.
- **Test.** Compare with the same review and a fixed queue. Check delayed recall, study sessions at the
  intended time and reports of unwanted prompts. A learner who recalls the phrases and studies on their own
  schedule is succeeding even if they open the app less often.

The same design would be a poor fit for a hypothetical expense-reporting tool used only when an employee has
an expense. Draft restoration and reminders tied to real deadlines fit its cadence.

## Evidence and limits

- **Practitioner model.** Eyal's product examples explain how to generate hypotheses. They cannot establish
  which component caused repeat use or whether the full sequence is necessary. A repeat visit can reflect a
  reminder, an obligation or the continuing usefulness of the product. Ask about cue-dependent automaticity
  separately from frequency.
- **Adjacent empirical evidence.** In Lally and colleagues' everyday habit study (2010), participants who
  repeated a chosen behavior in a stable context reported increased automaticity over time, with substantial
  individual variation. The study supports testing stable cues and repetition. It did not test Eyal's
  sequence or his proposed frequency and utility boundary.
- **Attention economy critique.** The Center for Humane Technology argues that attention-funded incentives
  can reward products for capturing more attention than users intended to spend. Treat that as a critique of
  the business incentive. Check whether the product can recognize a completed task and reward the team for
  that outcome.
- **Academic ethics critique.** Susser, Roessler and Nissenbaum (2019) argue that covert influence can
  bypass a person's ability to decide for themselves. Applied to a hook, ask whether users can recognize the
  influence, understand why a cue appeared and choose another course. This is a normative argument about
  autonomy.
- **Political economy critique.** Sabine Pfeiffer (2022) reads *Hooked* as a design for investment that can
  convert users' time, data and contributions into commercial value. For each investment, document who
  benefits and whether the user's benefit depends on continuing to use the service.
- **Scope of rewards.** Eyal's categories describe kinds of payoff. The presence of variety alone cannot
  establish that a specific reinforcement schedule, neurological response or harmful use pattern occurred.

## Common mistakes

- Counting every app open as a successful instance of the user's target behavior.
- Inventing a daily use case for an occasional task.
- Adding interruptions before checking the action's usability.
- Trading a reliable outcome for a random chance of useful feedback.
- Calling stored data an investment without showing its future benefit or offering an exit.
- Treating the maker's willingness to use the product as evidence of safety for the audience.

## When not to use it

- For rare or high-stakes decisions where deliberate review protects the user.
- When the user needs a tool for finishing an occasional task and wants to leave immediately afterward.
- When the business case depends on people repeatedly checking past their stated goals or on making breaks
  expensive.

## Related

- [Fogg Behavior Model](06-fogg-behavior-model.md) explains how to diagnose friction at the moment of action.
- [Reinforcement and variable rewards](../psychology/03-reinforcement-and-variable-rewards.md) covers reward schedules and evidence.
- [Meaningful gamification and critiques](08-meaningful-gamification-and-critiques.md) covers effects on motivation and autonomy.
- [Ethical gamification](../ethics/02-ethical-gamification.md) gives criteria for evaluating benefit, choice and exit.

## Sources

- Nir Eyal with Ryan Hoover, [*Hooked: How to Build Habit-Forming Products*](https://www.penguinrandomhouse.com/books/317898/hooked-by-nir-eyal/9781591847786/) (Portfolio hardcover, 2014) — Hook phases, Habit Zone and reward categories.
- Penguin Random House, [*Hooked*, US paperback](https://prhinternationalsales.com/book/?isbn=9798217435951) (Portfolio, 2026) — publisher listing for the revised paperback.
- Penguin, [*Hooked*, UK paperback](https://www.penguin.co.uk/books/278201/hooked-by-eyal-nir/9780241246962) (announced for 2027, listing reviewed December 2026) — updated foreword.
- Nir Eyal, [*Hooked* supplemental workbook](https://www.nirandfar.com/download/hooked-workbook.pdf) (2014) — author exercises and Manipulation Matrix.
- Nir Eyal with Julie Li, [*Indistractable: How to Control Your Attention and Choose Your Life*](https://benbellabooks.com/shop/indistractable/) (first US edition, 2019, BenBella Books) — practice for acting on chosen intentions.
- Phillippa Lally, Cornelia H. M. van Jaarsveld, Henry W. W. Potts and Jane Wardle, [*How Are Habits Formed: Modelling Habit Formation in the Real World*](https://doi.org/10.1002/ejsp.674) (2010, *European Journal of Social Psychology*) — field study of repetition and self-reported automaticity.
- Center for Humane Technology, [*The Attention Economy*](https://www.humanetech.com/youth/the-attention-economy) (reviewed December 2026) — advocacy account of attention-based incentives.
- Daniel Susser, Beate Roessler and Helen Nissenbaum, [*Online Manipulation: Hidden Influences in a Digital World*](https://pure.uva.nl/ws/files/45242068/Susser_Roessler_Nissenbaum_Online_Manipulation_.pdf#page=1) (2019, *Georgetown Law Technology Review*) — conceptual account of covert influence and autonomy.
- Sabine Pfeiffer, [*Digital Capitalism and Distributive Forces*](https://www.sabine-pfeiffer.de/files/downloads/Pfeiffer-Digital-Capitalism-DistributiveForces-2022.pdf#page=219) (first English edition, 2022, transcript Verlag, DOI 10.14361/9783839458938) — direct critique of the economic incentives behind Eyal's model.
