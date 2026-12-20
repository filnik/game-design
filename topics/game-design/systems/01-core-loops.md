# Core loops

**Reviewed:** 2026-12-20 · **Applies to:** both · **Level:** foundation

> A core loop is a recurring sequence of decisions, actions, and feedback that delivers the main experience.
> Map it when a design has plenty of features but the reason to take the next turn or open the app again is unclear.
> The result of each pass should inform a consequential choice, including the choice to stop.

## The idea

Daniel Cook's *The Chemistry of Game Design* (2007) models a skill atom as an action, a simulation, perceivable
feedback, and an update to the player's understanding. His *Loops and Arcs* (2012) distinguishes repeatable
structures from authored sequences that move toward an endpoint. A game can use a recurring decision loop inside
a campaign with a definitive ending. The core loop describes the play that expresses the design promise most often.

| Scale | What changes across a pass | Design question |
|---|---|---|
| Moment-to-moment | Position, resources, threat, or the player's understanding of a rule | Which new information changes the next action? |
| Session, match, or run | Objectives, team composition, approach, or a portfolio of short-term trade-offs | What can the player accomplish in a sitting, and where can they stop? |
| Meta, across sessions | Available scenarios, tools, relationships, or long-term goals | What does the player bring to the next session, and how will it change the play? |

Draw the scales as nested when an inner result feeds a longer decision. A tactical turn changes the state of a
campaign. The campaign's outcome may unlock a new starting condition, which changes how the next turn plays.
A meta loop can carry knowledge or story memories even when every game state resets. Side loops such as trading
or crafting can feed the core without appearing on every pass.

For apps, Werbach and Hunter's *For the Win* (2012) calls the micro cycle an **engagement loop**. Motivation
leads to action, feedback updates the person's understanding, and the result can motivate a further action.
Their **progression stairs** describe how goals and challenges change over the longer journey. Both are part of
[activity cycles in the 6D framework](../../gamification/04-werbach-6d-and-player-centered-design.md).

### Engagement and compulsion

Here, *compulsion loop* names a design criticism. A cycle can make continued participation feel obligatory
when players fear forfeiting work, disappointing teammates, or missing an unpredictable reward. The same
sequence of prompt, action, and feedback can support a chosen goal or exert pressure. Inspect the cost of
skipping, the ease of leaving, and the value a person receives when they participate. Shokrizade's 2013 account
of coercive monetization describes how the threatened loss of invested effort can make spending feel necessary.

## How to apply it

1. Write down the experience in the player's words and the behavior that serves it. For an app, identify a
   benefit the person can recognize outside the interface.
2. Start the diagram where the person has enough information to choose. Label the options, their trade-offs,
   and what the person can reasonably know before acting.
3. Draw the resolution and feedback separately. Record the new state, what part the person sees, and when they
   see it. Include a failed attempt and a branch for doing nothing or leaving.
4. Close the loop only where the changed state gives a reason to consider a new decision. Label each arrow
   with what it carries, such as a tool, a learned rule, or a newly exposed problem.
5. Connect adjacent time scales. Mark which resources and goals persist, expire, or reset. Make the exit,
   save, or resume path visible at each reasonable stopping point.
6. Play through success, failure, and a return after an absence. On every pass circle a **decision** with
   distinguishable consequences. Where clicking has a foregone outcome, combine or automate bookkeeping.
   Where a player is merely waiting, shorten the wait or put meaningful play alongside it.
7. Test a paper or screen prototype. Ask what changed, what choices it opened, and why the player might
   continue. Fix missing feedback before adding another reward.

A simple diagram can go directly into a design document.

```text
Read state → Choose action → Resolve
   ↑                           ↓
New opportunity ← Interpret visible result
                       └────→ Bank progress and stop
```

Name feedback in the same terms as the decision. If the choice is between a fast march and a safe march,
show arrival times, exposure, and the change in supply. A generic victory animation leaves that reasoning
unanswered. If the best action is forced by the tutorial, show the next real decision before calling the
whole sequence a loop.

### Audit the return path

| Look for | Test |
|---|---|
| Value on each pass | Try the same loop with points hidden. Observe whether pursuing the goal and reading the result still matter. |
| An end state | Let someone reach a useful milestone and see if they can leave with clear progress and no unexpected loss. |
| A return after an absence | Resume without reminders. Check whether the player understands the state and can pick a sensible next action. |
| Pressure | Ask privately why they continued. Record obligation, regret, and loss aversion alongside voluntary reasons to return. |
| Conflicting incentives | Check whether repeating a low-value task beats engaging with the product's actual goal. |

## Worked example

In a hypothetical turn-based historical strategy game for mobile, the turn starts with a readable map of
supply and rival movement. A player can escort supplies to an exposed town or send the same unit to secure a
river crossing. The result changes where reinforcements can reach, and the next turn starts with a new
defensive choice. Committing to the crossing matters even when there is no immediate combat.

The session ends at a saved campaign milestone. The player reviews which frontier held and picks their next
objective. Between campaigns the player unlocks alternative opening scenarios with different border pressures.
Save and exit work during a campaign. The game gives the returning player a short state recap with orders and
known threats. The loop stays centered on the frontier decisions when the meta unlocks are disabled in a test.

In a hypothetical habit-tracking app for daily exercise, the person picks an activity that suits their energy
and schedule, acts, and can record what felt manageable. Their history can help them plan a rest day or adjust
the next workout. The weekly review presents patterns across deliberate activity, rest, and missed plans.
The user can change their goal, pause reminders, and return after a break. Evaluate whether this helps users
make better exercise plans at their chosen cadence.

## Evidence and limits

Cook and Werbach and Hunter offer practitioner frameworks for finding missing choices or feedback. The
diagram makes assumptions testable. It does not establish that a given loop will improve retention, enjoyment,
or the user's outcome. Shokrizade's account is practitioner analysis of monetization, without an estimate of
how common loss-driven behavior is. A long voluntary session and continued use under pressure can look
identical in event logs. Pair telemetry with observation and private reports of control and regret.

## Common mistakes

- Drawing feature screens with arrows instead of decisions and resulting state changes.
- Giving rewards that buy efficiency in a peripheral activity while the core play stalls.
- Calling every return visit a success when people return chiefly to avoid a penalty.
- Repeating the same solution after the player understands it. Change the situation or retire the exercise.

## When not to use it

Keep an authored ending or a one-off administrative task finite. Give the user a clear completion state and
use a recurring loop only where there is an independently recurring need.

## Related

- [Skill atoms, loops, and arcs](../foundations/07-skill-atoms-loops-and-arcs.md) — diagnose the learning and authored beats inside the loop.
- [Interesting choices](../foundations/06-interesting-choices.md) — check whether a pass contains a trade-off.
- [Progression and pacing](02-progression-and-pacing.md) — space changes across longer loops.
- [Ethical gamification](../../ethics/02-ethical-gamification.md) — audit pressure, control, and exits.

## Sources

- Daniel Cook, [*The Chemistry of Game Design*](https://www.gamedeveloper.com/design/the-chemistry-of-game-design) (2007) — skill atoms and feedback.
- Daniel Cook, [*Loops and Arcs*](https://lostgarden.com/2012/04/30/loops-and-arcs/) (2012) — repeated play and authored sequences.
- Kevin Werbach and Dan Hunter, *For the Win: How Game Thinking Can Revolutionize Your Business* (first edition, 2012), Wharton Digital Press — engagement loops and progression stairs.
- Kevin Werbach and Dan Hunter, [*Gamification Is Changing How We Work — and Succeed*](https://knowledge.wharton.upenn.edu/podcast/knowledge-at-wharton-podcast/for-the-win/) (2020), Knowledge at Wharton interview — activity cycles in the design process.
- Ramin Shokrizade, [*The Top F2P Monetization Tricks*](https://www.gamedeveloper.com/business/the-top-f2p-monetization-tricks) (2013) — practitioner critique of pressure through threatened loss.
