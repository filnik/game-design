# Skill atoms, loops, and arcs

**Reviewed:** 2026-12-20 · **Applies to:** both · **Level:** practice

> Dan Cook's skill atoms describe how a player learns through action and feedback. Skill chains show how abilities depend on each other, and loops and arcs show what repeats and what makes sense as a bounded experience. Map the point where a learner needs to use a skill on their own and work back to the feedback that makes it possible.

## The idea

Dan Cook introduced skill atoms and chains in *The Chemistry of Game Design* (2007). An atom models a small
learning loop. Its unit of analysis is a player learning a relationship that they can use again.

| Part of the atom in Cook (2007) | What to model |
|---|---|
| Action | The player does something based on their current understanding. |
| Simulation | The game interprets the action and updates its state. This can be a simple rule applying a cost or moving an item. |
| Feedback | The player can observe a consequence of the state change, such as a changed indicator, a sound, or a reaction. |
| Modeling | The player interprets the result and updates their understanding, which informs the next action. |

An individual attempt can end with success by luck or a wrong explanation of the result. Across repeated
attempts, a player can try a prediction and learn where it holds. Model that change as part of the atom, and
look for a demonstration of the skill independent of its first example.

A **skill chain** links atoms in a directed graph. Draw an arrow from an earlier skill to a later one that depends on
it. A node can have several prerequisites, an alternative route, or a starting skill users bring from elsewhere.
That graph describes learning dependencies. The order in which the product offers missions or screens can differ
from the order in which people learn to use their skills.

### Loops and arcs

In *Loops and Arcs* (2012), Cook describes loops as interactions that let the player's updated model inform another
pass. An arc is a bounded sequence with a payoff, such as a scene that tells the player what their choices have meant
or introduces a new situation. An arc can be revisited, and a loop can have a stopping point in a particular session.
Ask which structure accounts for the value the player gets over time. Arcs can introduce or resolve an activity and
can also unfold alongside repeated play. An interest curve describes attention over a sequence, while a loop diagram
describes what the player can do again with a revised understanding.

### Application design

In *Building fun into your software designs* (2006), Cook argues that designers can consider how people learn
and master a tool across tasks. In his *Ribbon Hero* account (2010), he describes applying game design to practice
using Office commands. As a practitioner example, it illustrates choosing practice actions from the work people
actually do. Use this approach when a skill becomes more valuable through practice, then let users apply it in the
real task and leave practice when ready.

## How to apply it

1. **Start from independent performance.** Name an unfamiliar situation in which the player or user should apply the target skill. Describe what would distinguish applying it from following an instruction.
2. **Work back through prerequisites.** Ask what the learner must notice, understand, or be able to do. Mark skills the audience may bring and the points where new learners need another route.
3. **Write an atom for each risky skill.** Describe the action, the system's actual response, the feedback available to the learner, and the understanding you expect them to form. Include a plausible wrong interpretation.
4. **Draw and inspect the arrows.** An arrow means the later skill needs the earlier one. Label alternative routes. Check for circular prerequisites, prerequisites never taught, and clusters of difficulty that arrive together.
5. **Choose repeatable practice and bounded sequences.** Give the learner room to retry with an informative change in context. Use an arc to introduce stakes, show a worked example, or give closure. Mark where the player can stop, skip practice, or resume.
6. **Observe, test transfer, revise.** Begin with the first point where confusion appears. Watch a retry, then show a new state that requires the same skill. Revise feedback or add a preparatory task if necessary, and run the test again.

For each node, record evidence that the learner noticed the option, attempted it, recovered from an error, and
applied it elsewhere. Status is scoped to the task demonstrated and can change with context. If tapping a button is
the only measure, the graph can make repeated attempts look like learning.

## Worked example

**Hypothetical roguelite deckbuilder for PC and mobile.** The player learns to plan a turn using enemy intent and
card costs. One atom is reading a telegraphed attack and choosing whether to defend. The game applies defense
before damage, displays the damage prevented, and lets the player infer how much defense was worth paying for.
Challenge that inference with a different enemy and hand.

```mermaid
flowchart LR
    A["Read the enemy's intent"] --> C["Predict damage after defense"]
    B["Read card costs and available energy"] --> C
    C --> D["Choose when defense is worth its energy"]
    B --> D
```

The combat loop lets the player plan, commit, observe resolution, and replan. A short arc can introduce the enemy
and conclude the encounter. If players can calculate damage yet fail to budget energy, give them a state where
the extra energy visibly preserves another option before creating a more demanding encounter.

**Hypothetical B2B expense-reporting tool used by finance teams.** A reviewer learns to identify a missing receipt
and send the report to the submitter with a useful request. In a sandbox, they open a report and request evidence.
The tool moves the report to a pending state and previews the message. The reviewer can infer what was sent and
who acts next. Test a new case with a valid exception so that reviewing a report requires judgment.

```mermaid
flowchart LR
    A["Locate receipt evidence"] --> C["Distinguish missing evidence from an exception"]
    B["Interpret the applicable policy"] --> C
    C --> D["Choose the appropriate review action"]
    D --> E["Understand the new status and next owner"]
```

A sample case can provide an introductory arc. Optional practice offers repeated feedback, and experienced staff
can proceed directly to the real review queue. Never tie approval authority or access to a score from practice
when the relevant requirement is knowledge of the actual policy.

## Evidence and limits

Cook's articles offer practitioner models and examples. A dependency graph is a hypothesis about what people need
to learn, and differences in prior experience can change where they start. Real work adds constraints that a
training case may omit. Test transfer to a representative task and retain ways to ask for help or correct errors.

A loop can support mastery, routine, or engagement without producing new learning on every pass. A deliberately
authored arc can carry emotional or informational value even when there is little reason to repeat it.

## Common mistakes

- Drawing a feature unlock graph and calling it a skill chain without showing dependencies in understanding.
- Adding confirmation feedback that omits how the action changed the state.
- Treating first success or fast completion as evidence of flexible skill.
- Counting repeated returns instead of checking whether the learner can now act independently.

## When not to use it

- A one-time message or a simple transactional form may only need clear instructions and feedback.
- If an app can remove a needless process step safely, simplify the task instead of designing a way to practice the step.

## Related

- [Koster's theory of fun](03-koster-theory-of-fun.md) gives another account of challenge, mastery, and transfer.
- [Core loops](../systems/01-core-loops.md) examines repeatable play at different timescales.
- [Onboarding and tutorials](../craft/02-onboarding-and-tutorials.md) helps teach prerequisites in context.
- [Gamification for learning and behavior change](../../gamification/09-gamification-for-learning-and-behavior-change.md) examines evidence and application goals.
- [Puzzle design](../genres/03-puzzle.md) charts what must be solved, beside what must be learned.

## Sources

- Daniel Cook, [*The Chemistry of Game Design*](https://www.gamedeveloper.com/design/the-chemistry-of-game-design) (Gamasutra, 2007), original skill atom and skill chain model.
- Daniel Cook, [*Loops and Arcs*](https://lostgarden.com/2012/04/30/loops-and-arcs/) (Lostgarden, 2012), repeatable loops and bounded arcs.
- Daniel Cook, [*Building fun into your software designs*](https://lostgarden.com/2006/12/11/building-fun-into-your-software-designs/) (Lostgarden, 2006), applying player learning to software design.
- Daniel Cook, [*Ribbon Hero turns learning Office into a game*](https://lostgarden.com/2010/01/19/ribbon-hero-turns-learning-office-into-a-game/) (Lostgarden, 2010), firsthand account of designing practice around Office skills.
