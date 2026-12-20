# Puzzle design

**Reviewed:** 2026-12-20 · **Applies to:** games · **Level:** practice

> Puzzle design shapes what players can infer from a rule, an arrangement, and the result of an attempt. Reach for a single-insight puzzle to teach or test a particular relationship, or for a replayable board when reacting to changing state is the skill. Decide what the player should understand after a good attempt and give them evidence they can use.

## The idea

Jonathan Blow and Marc ten Bosch's *Designing to Reveal the Nature of the Universe* (IndieCade, 2011) presents a design aesthetic based on exploring a system and arranging situations that reveal its properties. The work starts by testing what the rules imply. An unexpected but consistent interaction can become the insight a player discovers through a level.

A single-insight puzzle has a central change in the player's understanding. It may still allow several solutions. Minimalism reduces irrelevant cues or repeated operations around that insight. Keep enough contrast to distinguish the relevant rule from a plausible wrong interpretation. The smallest useful puzzle is the one that lets a suitable player form and test a hypothesis.

An insight can come from combining familiar rules. Test what a combination reveals by holding one rule fixed and changing the starting conditions of the other. When the added component only makes the player track more cases, decide whether the experience calls for that planning burden. Keep combinations that change an inference the player can use again.

Replayable casual puzzles can ask a different question. Match-3 commonly constrains moves, places blockers, and uses replenishing pieces. The player reads the emerging board and adapts a plan as new information arrives. Author the opening and target objective, then account for the range of boards the rules can produce.

## How to apply it

### Find the insight before authoring the level

1. Write a sentence that the player should be able to explain after solving. Use a rule relationship, such as “shifting the gate changes where the counterweight lands.”
2. Make a tiny sandbox for that rule. Try reversing the relationship, combining it with a known rule, and setting up cases where the usual move fails. Collect the interactions that surprise you for a reason you can explain.
3. Pick one interaction and sketch the initial state, legal moves, misleading but reasonable strategy, evidence that corrects it, and completion criterion. List alternative solutions. Preserve those that require a worthwhile inference, and revise the setup when an accidental shortcut bypasses the intended lesson.
4. Remove actions and objects that have no role in the insight, feedback, or accessibility. Give a fast reset, useful undo, or nearby checkpoint if an experiment can fail. The player should be able to repeat the inference without replaying solved work.

### Build a difficulty ramp from prerequisites

Separate the required inference from the number of moves, working-memory load, visual search, and dexterity. These can make the same idea harder for different reasons. Give each new rule a readable introduction with little interference, then ask for independent use, a transfer to a different arrangement, and a combination with something already known. Require unfamiliar combinations only after their parts are available to learn.

In Kim Swift's *Portal* postmortem (2008), the team gave playtesters practice with a single redirection before asking them to chain redirections. Players picked up the final puzzle more quickly after that change. Use this method when players fail to establish a prerequisite model. Rework the teaching sequence before increasing prompts or reducing the difficulty of the final interaction.

| What the player does | Diagnose | Prototype change |
|---|---|---|
| Overlooks the relevant object or action. | Salience, input affordance, or accessibility. | Change placement, contrast, language, or control feedback. |
| Repeats an action with an incorrect prediction. | The causal rule is unclear. | Expose state before and after the action, or show a contrasting case. |
| Explains the solution but cannot execute it. | Motor demand, route length, or retry cost. | Add a better reset, reduce repetition, or provide an input alternative. |
| Solves by guessing and cannot predict the result in a new layout. | Feedback or a shortcut masked the insight. | Ask for transfer in a fresh board and check what information the original gave them. |

### Make hints optional and state-aware

Write a hint ladder for likely misconceptions. Start by pointing to the relevant area or changed state. Follow with the rule relationship, then suggest an action. Offer a partial demonstration or explicit answer only on request. Check each hint against alternate paths and after the player changes the board. Never rely on color, sound, or a timed prompt alone for required information.

During tests, record where players ask for help, the hint rung they reach, and whether they can use the idea in the next puzzle. A hint that advances completion without improving transfer may be revealing the move before the relationship. Track abandoned puzzles alongside solved ones so that players who leave are visible in the evidence.

### Author a match-3 level as a distribution of boards

- Specify the objective, board geometry, blockers, available piece types, refill rules, and the role of special pieces. Decide whether the opening should teach a specific interaction or let players choose among different plans.
- Place an actionable opening with visible progress toward the goal. Test whether blockers split the board into regions that the player can influence. Ensure the refill and shuffle rules can recover from a board with no legal moves.
- Simulate many refills with candidate policies and keep notable seeds. Look for boards where cascades trivialize the goal, objectives become unreachable within the move budget, or the right move is consistently hidden. A solver or bot tests properties under its policy. Observe players to learn which opportunities they actually notice.
- Tune the move budget after reviewing which decisions consume moves. A failure at the cap can mean an understandable trade-off, a poor opening, misleading feedback, or random starvation. These call for different changes.
- Retest after changing boosters, refill weights, or the opening board. Each can alter the effective challenge and which strategies appear viable.

### Keep attempts, help, and purchases legible

As of December 2026, King's *Candy Crush Saga* support describes lives spent on failed levels, time-based refills or other ways to obtain lives, and boosters obtainable through play or with Gold Bars (King, reviewed December 2026). Lives limit access to attempts. Boosters change a board, its resources, or the move budget. Treat these as separate decisions in the level economy.

Test a fresh account with free access and no consumables before tuning the paid path. Set a viable baseline and publish clear prices, effects, and retry terms before commitment. Keep learning hints and accessibility controls available when the player is out of paid items. In a monetized game, review whether harder levels concentrate spending by relying on opaque odds, forced failures, or urgent purchase prompts. Use loss traces and user interviews to check whether players understand available choices and can exit the purchase path easily.

Audit boosters at the point they take effect. For a starting booster, preview what it changes before the player attempts the board. For a mid-board booster, show the targetable area and resulting action. For an extension, show what remains to be done and whether extra moves change a currently blocked objective. Test the retry screen with a failed paid attempt and with insufficient currency. The price and effect should remain visible without requiring payment to resume regular play.

### Prepare a level record for review

| Record | Question it answers |
|---|---|
| Learning objective and prerequisites | What should a player already know, and what should they be able to predict afterward? |
| Intended reasoning and valid alternatives | Which solutions demonstrate the rule, and which pass through an unintended shortcut? |
| Reset and hint states | Can a player recover after an early error, and does each hint remain accurate? |
| Board constraints and test starts | Which conditions are authored, and which can change after a refill or restart? |
| Revision criterion | What observed action or explanation would justify keeping, simplifying, or moving the puzzle? |

Use the level record during handoff and revisit it when editing earlier tutorials or global mechanics. A puzzle that worked in isolation can become redundant after an earlier level teaches its insight. A puzzle may need new feedback if a global rule changes the result of a move.

## Worked example

In a hypothetical cozy farming and crafting game, a small workshop puzzle uses reversible water gates to irrigate beds with a shared channel. The player first opens a gate beside a dry bed and sees the flow change. In the next arrangement, opening the gate sends water past the target because a downstream gate releases it. The intended insight is that redirecting flow can require closing a gate elsewhere.

Make the flow observable through channel animation and a visible water state. Allow undo after each gate change. Draft a hint ladder that points to the still-flowing outlet, then describes its effect, then suggests closing it. Test a new layout where the outlet is elsewhere and ask players to predict which bed will fill. Keep the final configuration open to alternate routes that use the same rule.

If the prototype uses a casual tile board for an optional seed-sorting activity, start with a visible match that clears an adjacent blocker. The goal can ask players to clear a path through blocked cells while watching how refills change opportunities. Test whether the path stays attainable across a range of generated boards and whether players can explain why a board failed. Keep the activity replayable without consumables during the test so the retry economy cannot mask an unfair opening.

## Evidence and limits

Blow and ten Bosch describe a design philosophy grounded in practitioner examples. Swift's account provides observations and changes from one production team. Treat both as hypotheses about a target audience. Validate comprehension in first attempts, transfer in new layouts, and usability with the intended inputs and accessibility settings.

For random boards, report the range of outcomes and the policy used in simulations. For authored puzzles, combine time to solve with observations, unexpected solutions, restarts, hint use, and what players can explain. King's support documents describe product mechanics. Evaluate satisfaction and learning in your own tests.

## Common mistakes

- Stack a new rule, unfamiliar controls, and a distracting presentation in the same first task.
- Treat an alternate solution as a defect before checking what reasoning it uses.
- Add complexity through repeated moves after the player understands the trick.
- Give a full answer before the player can request a smaller hint.
- Balance using a best-case board or a solver's performance alone.
- Make unclear failures and paid retries work together as a purchase funnel.

## When not to use it

- Choose a skill challenge when timing, accuracy, or execution is the main pleasure.
- Avoid hiding essential rules behind puzzles in a utility or accessibility flow.
- Use a more open system when experimenting with several interacting rules is the goal and a prescribed insight would narrow the experience.

## Related

- [Level design](../craft/01-level-design.md) — arrange teaching, testing, and variation across levels.
- [Onboarding and tutorials](../craft/02-onboarding-and-tutorials.md) — introduce rules through action and feedback.
- [UX and accessibility](../craft/05-ux-and-accessibility.md) — separate inference from presentation and input barriers.
- [Dark patterns](../../ethics/01-dark-patterns.md) — review failure, retry, and purchase flows.

## Sources

- Jonathan Blow and Marc ten Bosch, [*Designing to Reveal the Nature of the Universe*](https://marctenbosch.com/news/2011/11/designing-to-reveal-the-nature-of-the-universe/) (IndieCade, 2011) — co-presenter's account of designing puzzles that expose systemic relationships.
- Kim Swift, [*Thinking With Portals: Creating Valve's New IP*](https://www.gamedeveloper.com/design/thinking-with-portals-creating-valve-s-new-ip) (*Game Developer*, 2008) — Valve's playtest process and energy-ball tutorial revision.
- King, [*How do lives work?*](https://candycrush.zendesk.com/hc/en-us/articles/360000750878-How-do-lives-work) (live support article, reviewed December 2026) — retry and refill rules in *Candy Crush Saga*.
- King, [*What are Boosters?*](https://candycrush.zendesk.com/hc/en-us/articles/360000750998-What-are-Boosters) (live support article, reviewed December 2026) — boosters and Gold Bars.
