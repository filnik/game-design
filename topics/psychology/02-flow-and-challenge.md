# Flow and challenge

**Reviewed:** 2026-12-20 · **Applies to:** both · **Level:** practice

> Flow is an experience of deep involvement in an activity that feels rewarding in itself. Use it to examine
> where a game loses players to frustration or boredom, or where an app interrupts a task that calls for
> concentration. Tune challenge against what a person can do in that moment and make the next action legible.

## The idea

In *Flow: The Psychology of Optimal Experience* (1990), Mihaly Csikszentmihalyi describes conditions such as a
meaningful challenge within perceived reach, clear goals, immediate feedback, and room to concentrate. Reports
of flow can include a merging of action and awareness, a sense of control, reduced self-consciousness, and an
altered sense of time. The activity becomes rewarding to do.

The flow channel depicts challenge and skill as changing together. A challenge beyond perceived skill can
produce anxiety. A familiar challenge that demands little from a skilled person can produce boredom. Both skill
and challenge can also be low, with little reason to concentrate. Treat the channel as a hypothesis about a
particular task and person. As a player learns, the designer may need to introduce a new demand or let the
player choose one.

Jenova Chen's *Flow in Games* thesis (2006) and *Communications of the ACM* article (2007) argue for a range of
viable challenge levels and ways for players to navigate among them through play. His thesis prototype *flOw*
demonstrates player-directed pacing through movement to other depths. It is an example of a player selecting
challenge through game actions.

Sweetser and Wyeth's GameFlow model (2005) translates flow concepts into an expert-review rubric for player
enjoyment.

| GameFlow element | What to inspect in a playtest |
|---|---|
| Concentration | Notice where interruptions pull attention away from the task. |
| Challenge | Watch for sections with repeated incomprehensible failures or no consequential decisions. |
| Player skills | Identify the skills the game teaches before it demands independent use. |
| Control | Check whether actions behave consistently and players can recover from errors. |
| Clear goals | Ask the player to explain the current objective and the next step. |
| Feedback | Watch whether the player can connect the response to the action that caused it. |
| Immersion | Ask where involvement deepens or breaks and what changed. |
| Social interaction | If relevant, see whether people can coordinate and manage social interruptions. |

### Difficulty, assistance, and pacing

| Approach | Use when | What to protect |
|---|---|---|
| Player-selected difficulty | The player wants an understandable challenge setting, with a choice about combat intensity or other broad demands. | Describe what changes. Let people revise the setting with a clear account of any consequences. |
| Granular assist | A specific demand such as timing or input precision blocks access. | Keep individual options visible, reversible, and usable with other accessibility settings. |
| Player-directed challenge | Players can judge and choose risk through routes, optional encounters, or other visible choices. | Signal the risk before commitment and make the exit legible. |
| Dynamic difficulty adjustment (DDA) | The design can infer a mismatch from several signals and adjust a bounded lever during play or between attempts. | State the behavior where it affects fairness. Guard against abrupt changes, punished improvement, and exploitable rules. |

Hunicke (2005) examined DDA in Hamlet, an experimental *Half-Life* system that monitored the player and adjusted
access to resources. The paper offers design constraints and preliminary evaluation. Valve's *Left 4 Dead*
Director adapts the timing of population pressure as survivor intensity changes. Booth (2009) describes it as
adaptive dramatic pacing, a way to create peaks and recovery periods.

As of December 2026, Supergiant's *Hades* FAQ documents an opt-in God Mode that increases damage resistance
after deaths. It combines a player-selected assist with an automatic rule. The official *Celeste* changelog
documents a player-controlled game-speed assist.

## How to apply it

1. Pick a specific moment and name the intended experience. Identify the challenge and the skill it tests.
   Separate decision complexity, precision, reaction time, memory, and input requirements.
2. Observe players with different experience and access needs. Ask what they were trying to do, what they
   expected, and why the result occurred. Use retries and idle time to locate problems for observation.
3. Fix unclear objectives, feedback, controls, or onboarding first. Then plan an attainable path, an optional
   stretch, and a way to recover.
4. Choose a lever to match the diagnosis. For DDA, specify inputs, adjustable parameters, bounds, when a change
   can happen, and an override. Require repeated signals before changing difficulty. Test resource scarcity,
   deliberate experimentation, unusually strong builds, and poor input conditions.
5. Test the revised encounter against a stable baseline. Compare perceived challenge, learning on a new
   encounter, voluntary continuation, and reports of unfairness. Define when to disable or revise the adaptive
   behavior.

For focused apps, make the next meaningful action obvious and give feedback near the action. Bundle
interruptions until a natural break. Support pause and resume without losing the task's state. Give learners
more challenge as mastery grows. For workflows such as approving an expense, optimize for accurate completion
and easy recovery from interruptions.

## Worked example

### Roguelite deckbuilder for PC and mobile

In a hypothetical deckbuilder, the first status-effect encounter produces losses. Ask players to explain what
the enemy is about to do and how their deck can respond. When players miss the icon meaning, add a legible
preview and teach the counter during a low-risk turn.

If players understand the status effect and still want a broader range of challenge, add an optional elite route
with visible risks. Offer a manual assist that gives players time to inspect enemy intent. If testing an
adaptive rule, adjust resources at a room boundary and show what changed. Compare the chosen routes and the
quality of decisions on an unfamiliar encounter after the tutorial.

### Language-learning app for adults

In a hypothetical language-learning app, the exercise alternates between recognition and free production.
Preview the session goal, let users replay an example, and provide feedback after each task. Use recall across
attempts and the learner's own difficulty reports to suggest the next exercise. Keep reminders and reward
messages at the session boundary and let learners resume from a saved item. Test transfer to a new prompt and
the ability to pause without penalty.

## Evidence and limits

- **Flow theory and measurement.** Csikszentmihalyi's account draws on reports of experience across activities.
  Abuhamdeh (2020) documents differences in how researchers define and measure flow, including whether they
  treat it as a discrete state or a matter of degree. Specify which definition and instrument you use before
  comparing sessions.
- **Heuristics and prototypes.** Chen (2006, 2007) offers design reasoning and a prototype. Sweetser and Wyeth
  (2005) illustrate expert review on real-time strategy games. Hunicke (2005) reports preliminary results from
  one implementation. These sources motivate prototypes and comparisons. A production game or app needs evidence
  from its own audience.
- **Triangulation.** Combine a brief post-segment report of concentration, perceived challenge, and perceived
  skill with observations of task understanding and behavior. Frequent prompts can disrupt the experience being
  measured. Retrospective ratings can miss changes within a session. Long sessions can reflect confusion,
  persistence, or difficulty leaving.

## Common mistakes

- Treating a high failure rate as evidence that enemies need weaker stats before checking the player's
  understanding.
- Scaling every opponent with the player and obscuring the benefit of learning or progression.
- Replacing assist options with an adaptive system that only reacts after repeated failure.
- Calibrating to an average player and overlooking distinct access barriers or reasons for playing.

## When not to use it

- Use predictable rules in shared competitive or scored contexts where private difficulty changes would
  compromise comparability.
- Allow quiet intervals, reflection, intentional friction, and natural stopping points when the experience calls
  for them.
- For brief utility tasks or tasks with safety-critical interruptions, prioritize accuracy and interruption
  handling over absorption.

## Related

- [Self-determination theory](01-self-determination-theory.md) — diagnose whether a challenge supports
  competence and feels chosen.
- [Progression and pacing](../game-design/systems/02-progression-and-pacing.md) — vary demand and recovery over
  longer arcs.
- [UX and accessibility](../game-design/craft/05-ux-and-accessibility.md) — identify access barriers and design
  adjustable demands.
- [Celeste](../../gallery/games/08-celeste.md) — examine player-controlled assists in a precision game.

## Sources

- Csikszentmihalyi, *Flow: The Psychology of Optimal Experience* (first edition, 1990), Harper & Row — the
  channel and characteristics of optimal experience.
- Chen, *Flow in Games* (MFA thesis, 2006), [author’s thesis site](https://jenovachen.info/abstract) —
  player-directed adjustment through play.
- Chen, *Flow in Games (and Everything Else)* (2007), DOI 10.1145/1232743.1232769, [article
  PDF](https://www.ccs.neu.edu/home/lieber/courses/cs4500/sp09/resources/p31-chen-flow-in-games.pdf#page=4) —
  challenge range and user choice.
- Sweetser and Wyeth, *GameFlow: A Model for Evaluating Player Enjoyment in Games* (2005), DOI
  [10.1145/1077246.1077253](https://doi.org/10.1145/1077246.1077253)
  — expert-review criteria.
- Hunicke, *The Case for Dynamic Difficulty Adjustment in Games* (2005), DOI 10.1145/1178477.1178573, [author’s
  copy](https://www.researchgate.net/publication/220982524_The_case_for_dynamic_difficulty_adjustment_in_games)
  — Hamlet and preliminary evaluation.
- Booth, *The AI Systems of Left 4 Dead* (2009), [Valve talk
  slides](https://cdn.akamai.steamstatic.com/apps/valve/2009/ai_systems_of_l4d_mike_booth.pdf#page=80) —
  adaptive dramatic pacing.
- Supergiant Games, [*Hades* FAQ](https://www.supergiantgames.com/blog/hades-faq/) — behavior of the opt-in God
  Mode, reviewed December 2026.
- *Celeste* developers, [official changelog](https://www.celestegame.com/changelog.html) — Assist Mode and speed
  controls, reviewed December 2026.
- Abuhamdeh, *Investigating the “Flow” Experience: Key Conceptual and Operational Issues* (2020), [DOI
  10.3389/fpsyg.2020.00158](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2020.00158/full)
  — variation in definitions and measurement.
