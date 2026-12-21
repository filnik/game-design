# Puzzle design

**Reviewed:** 2026-12-20 · **Applies to:** games · **Level:** practice

> Puzzle design shapes what players can infer from a rule, an arrangement, and the result of an attempt. Reach for a single-insight puzzle to teach or test a relationship, or for a replayable board when reacting to changing state is the skill. Decide what the player should understand after a good attempt and give them usable evidence. When puzzles feed each other, chart their dependencies so that a stuck player has something else to try and no state is unwinnable.

## The idea

Jonathan Blow and Marc ten Bosch's *Designing to Reveal the Nature of the Universe* (IndieCade, 2011) presents a design aesthetic of exploring a system and arranging situations that reveal its properties. An unexpected but consistent interaction can become the insight of a level.

A single-insight puzzle has a central change in the player's understanding. It may still allow several solutions. Minimalism removes irrelevant cues and repeated operations around that insight. Keep enough contrast to distinguish the relevant rule from a plausible wrong interpretation.

An insight can come from combining familiar rules. Hold one rule fixed and change the starting conditions of the other. Keep combinations that change a reusable inference, and question those that only add cases to track.

Adventures, story chapters, and escape rooms add a structure above the single puzzle: solving one yields what another needs. Ron Gilbert's **puzzle dependency chart**, developed at Lucasfilm Games with David Fox and Noah Falstein, draws it. Each node is a puzzle or a step of one, and each link says what must be solved first (Gilbert, 2014).

Replayable casual puzzles ask a different question. Match-3 commonly constrains moves, places blockers, and replenishes pieces, so the player adapts a plan as the board changes. Author the opening and target objective, then account for the range of boards the rules can produce.

## How to apply it

### Find the insight before authoring the level

1. Write what the player should be able to explain after solving, as a rule relationship such as “shifting the gate changes where the counterweight lands.”
2. Make a tiny sandbox for that rule. Reverse it, combine it with a known rule, and set up cases where the usual move fails. Collect the surprises you can explain.
3. Pick one interaction and sketch the initial state, legal moves, misleading but reasonable strategy, evidence that corrects it, and completion criterion. Preserve alternative solutions that require a worthwhile inference, and revise the setup when a shortcut bypasses the intended lesson.
4. Remove actions and objects that have no role in the insight, feedback, or accessibility. Give a fast reset, useful undo, or nearby checkpoint so that a failed experiment never means replaying solved work.

### Build a difficulty ramp from prerequisites

Separate the required inference from the number of moves, working-memory load, visual search, and dexterity. Give each new rule a readable introduction with little interference, then ask for independent use, a transfer to a different arrangement, and a combination with something already known.

In Kim Swift's *Portal* postmortem (2008), playtesters picked up a puzzle that chained redirections more quickly after the team added practice with a single one. When players lack a prerequisite model, rework the teaching sequence before adding prompts or easing the final interaction.

| What the player does | Diagnose | Prototype change |
|---|---|---|
| Overlooks the relevant object or action. | Salience, input affordance, or accessibility. | Change placement, contrast, language, or control feedback. |
| Repeats an action with an incorrect prediction. | The causal rule is unclear. | Expose state before and after the action, or show a contrasting case. |
| Explains the solution but cannot execute it. | Motor demand, route length, or retry cost. | Add a better reset, reduce repetition, or provide an input alternative. |
| Solves by guessing and cannot predict the result in a new layout. | Feedback or a shortcut masked the insight. | Ask for transfer in a fresh board and check what information the original gave them. |

### Chart dependencies from the end backwards

1. Write the goal that closes the chapter as something the player must do.
2. Add a node for each thing that goal needs, and repeat until you reach what the player has at the start. Falstein starts from the climax (Cifaldi, 2013), Gilbert from the end of each puzzle chain (2014).
3. Link two nodes only when one is impossible without the other, whatever order you expect. Leave out story beats that no puzzle needs.
4. Keep the chart as a table: puzzle, needs, where the problem and its clue are seen. To see the shape, turn each need into a Mermaid arrow from the prerequisite to the puzzle that needs it (`A --> B` when B needs A).
5. Mark optional nodes. List alternative solutions separately and rerun the checks with each swapped in.

The mission graph in [level design](../craft/01-level-design.md) applies the same logic to every task in a level. Place the charted puzzles with its space graph.

### Set how many puzzles are open

A puzzle is **open** when everything it needs is solved and its clue is within reach. The number open at once is the chart's width. Count it: Gilbert's *Thimbleweed Park* drawing showed many puzzles in Act 1 that could wait until Act 2 (2015).

- **Default to a diamond per act.** Start narrow, spread into parallel work, then converge. In Gilbert's rule of thumb, a solve opens two or three puzzles before they converge (2014).
- **Converge where the story needs everyone at one point.** Retire old items there (Gilbert, 2014). Nobody can work around a bottleneck, so give it the clearest clue.
- **Keep single chains short.** A player stuck in one is idle, as Falstein warned (Cifaldi, 2013). For pace, Gilbert also wanted the last act shortest (2015).

For each puzzle, list those that neither lead to it nor depend on it. A player stuck there can turn only to these, so an empty list should be a bottleneck you chose. Dialogue can assume only the puzzles upstream (Weinberg, 2016); make other references [conditional](05-narrative-and-choice.md).

### Find dead ends before players do

A **stuck** player has a way forward and cannot see it. An **unwinnable** state has none, and the player may never know. Playtests reveal the first. Audit the design for the second:

- **Loops.** A key locked in its own box is unreachable (Weinberg, 2016). The script below stops on loops and missing prerequisites.
- **Losses.** If nothing can be lost, a chart without loops or gaps can always be finished. Dead ends come from what the links omit: items spent elsewhere, one-way exits, departing characters, deadlines, exclusive choices. For each, list what is needed afterwards. Give it a required use before the exit (Gilbert's 1989 remedy for forgotten items), make it obtainable again, or keep the way back open. If the game's state is small enough, search every reachable state and check that the ending can still be reached from each.
- **Hidden prerequisites.** If a clue or item sits behind a puzzle missing from the needs column, add that puzzle and recount.
- **Backwards puzzles.** These do not block the game, but check them in the same pass. Let players meet the obstacle before its solution, so the item answers a question they already have (Gilbert, 1989).

By hand, cross off one open puzzle at a time and rewrite the open list. This script tries every order. Run it per act, since states multiply with width. Delete needs already met in earlier acts, or the script reports them as missing, and add puzzles still open from those acts.

```python
needs = {'A': [], 'B': ['A'], 'C': ['A'], 'D': ['A'],
         'E': ['C'], 'F': ['D'], 'G': ['B', 'E'], 'H': ['F', 'G']}

def open_now(solved):
    return [p for p in needs if p not in solved and set(needs[p]) <= solved]

def before(p):
    return set(needs[p]).union(*(before(q) for q in needs[p]))

states = {frozenset()}
for n in range(len(needs)):
    widths = [len(open_now(s)) for s in states]
    assert widths and max(widths), 'loop or missing prerequisite'
    print(n, 'solved:', min(widths), 'to', max(widths), 'open')
    states = {s | {p} for s in states for p in open_now(s)}
for p in needs:
    print('stuck on', p, 'can try', [q for q in needs
          if q not in before(p) | {p} and p not in before(q)])
```

Let playtests choose the repair. The first and last draw on Falstein's 2013 talk, as reported by Cifaldi.

- **Stalled with nothing else open:** add a parallel branch or an alternative solution, or remove a prerequisite so another puzzle opens sooner.
- **Stalled on one puzzle whose goal they can name:** repair the clue or add a hint.
- **Wandering without a goal:** state the subgoal, then hold a branch behind a prerequisite.
- **Through too quickly:** split the key into parts, if each part needs its own inference.

### Make hints optional and state-aware

Offer hints by goal, for open puzzles only. *Thimbleweed Park*'s first hint design had players pick an object, and failed because stuck players often did not know which one mattered (Gilbert, 2017). For each puzzle, write a hint ladder for likely misconceptions: point to the relevant area or changed state, give the rule relationship, then suggest an action. Give the answer only on request. Check each hint against alternate paths and changed boards. Never rely on color, sound, or a timed prompt alone for required information.

During tests, record where players ask for help, the hint rung they reach, where they quit, and whether they can use the idea in the next puzzle. A hint that helps completion but not transfer may reveal the move before the relationship.

### Author a match-3 level as a distribution of boards

- Specify the objective, board geometry, blockers, piece types, refill rules, and special pieces. Decide whether the opening teaches an interaction or offers different plans.
- Place an actionable opening with visible progress toward the goal. Test whether blockers cut off regions the player cannot influence, and whether refill and shuffle rules recover from a board with no legal moves.
- Simulate many refills with candidate policies and keep notable seeds. Look for cascades that trivialize the goal, objectives unreachable within the move budget, or a right move that is consistently hidden. A bot tests properties under its policy. Observe which opportunities players notice.
- Tune the move budget after reviewing what consumes moves. A failure at the cap can mean an understandable trade-off, a poor opening, misleading feedback, or random starvation.
- Retest after changing boosters, refill weights, or the opening board.

### Keep attempts, help, and purchases legible

As of December 2026, King's *Candy Crush Saga* support describes lives spent on failed levels and refilled over time or by other means, and boosters obtainable through play or with Gold Bars. Lives limit attempts, while boosters change a board, its resources, or the move budget. Decide them separately.

Test a fresh account without consumables before tuning the paid path. Show prices, effects, and retry terms before commitment. When selling extra moves, show what remains to be done, and say so if those moves cannot reach the objective. Show where a booster will act before it is spent. Test the retry screen after a failed paid attempt. Keep hints and accessibility controls available without paid items. Check whether harder levels concentrate spending through opaque odds, forced failures, or urgent prompts, and whether regular play resumes without payment.

### Prepare a level record for review

For each puzzle or level, record:

- the learning objective, its prerequisites, and what the player should predict afterward;
- the intended reasoning, the valid alternatives, and the shortcuts to close;
- reset and hint states, checked for accuracy after an early error;
- which board conditions are authored and which can change after a refill or restart;
- the observed action or explanation that would justify keeping, simplifying, or moving it.

Revisit the record when earlier tutorials or global rules change.

## Worked example

In a hypothetical cozy farming and crafting game, a small puzzle uses reversible water gates to irrigate beds from a shared channel. The player first opens a gate beside a dry bed and sees the flow change. In the next arrangement, the water runs past the target because a downstream gate releases it. The intended insight is that redirecting flow can require closing a gate elsewhere.

Animate the flow and allow undo after each gate change. The hint ladder points to the still-flowing outlet, describes its effect, then suggests closing it. To test transfer, move the outlet and ask players to predict which bed will fill.

The same rule returns as puzzle B in a chapter about reopening the old mill. The script encodes this chart, drawn back from the first flour.

| Puzzle | Needs | Problem and clue seen |
|---|---|---|
| A. Free the mill door | none | Outside the mill |
| B. Route the water | A | Dry channel and gate sketch, in the mill |
| C. Relight the forge | A | Smithy, where the smith asks for the mill's broken axle |
| D. Rig the hoist | A | Loose ropes in the mill |
| E. Mend the axle | C | Empty axle mount in the mill |
| F. Seat the millstone | D | Stone on the mill floor |
| G. Turn the wheel | B, E | Still wheel outside |
| H. Grind the first flour | F, G | The baker's order |

One puzzle is open at the start and three after A. After four solves, one or two are open, depending on the order. A player stuck on the forge can try B, D, and F, and with those done only the forge is open. One stuck on the wheel has just D and F. A and H, the entrance and the finale, have no alternatives, so write their hint ladders first.

Suppose the gate sketch hung in a room that opens once the forge is lit. B would then need C: only two puzzles would open after A, and a player stuck on the forge would lose B. Moving the sketch into the mill restores the third branch.

Mending the axle takes the valley's only iron ingot, which the crafting menu also accepts for a watering can. The chart passes, yet a player who crafts one can never finish. Make iron renewable or reserve the ingot.

## Evidence and limits

Blow and ten Bosch describe a design philosophy, and Swift reports observations from one production team. Treat both as hypotheses and validate comprehension in first attempts, transfer in new layouts, and usability with the intended inputs and accessibility settings.

Dependency charts also rest on practitioner experience, mostly from point-and-click adventures. Gilbert says *Maniac Mansion* was made without one and that a chart would have solved most of its dead ends and bottlenecks. The rule that an open puzzle needs its clue in reach, the list of what a stuck player can try, the checks for losses and hidden prerequisites, and the script are this file's own reasoning from the chart. So are removing a prerequisite and requiring an inference from each part of a split key. The GDC listing dates the technique to that same game. No source here measures a best width. The script proves that a chart can be finished if nothing is lost. Only players show whether a solution makes sense.

For random boards, report the range of outcomes and the policy used in simulations. For authored puzzles, combine time to solve with observations, unexpected solutions, restarts, hint use, and what players can explain. King's support documents describe product mechanics only.

## Common mistakes

- Stack a new rule, unfamiliar controls, and a distracting presentation in the same first task.
- Treat an alternate solution as a defect before checking what reasoning it uses.
- Add complexity through repeated moves after the player understands the trick.
- Give a full answer before the player can request a smaller hint.
- Chart one walkthrough and miss the other orders players can take.
- Balance using a best-case board or a solver's performance alone.
- Make unclear failures and paid retries work together as a purchase funnel.

## When not to use it

- Choose a skill challenge when timing, accuracy, or execution is the main pleasure.
- Avoid hiding essential rules behind puzzles in a utility or accessibility flow.
- Skip the dependency chart for independent levels in a fixed order. The difficulty ramp is enough.
- Use a more open system when the goal is experimenting with several interacting rules.

## Related

- [Level design](../craft/01-level-design.md) — place charted puzzles in a space and arrange teaching, testing, and variation.
- [Narrative and choice](05-narrative-and-choice.md) — track story state when players choose the order.
- [Skill atoms and skill chains](../foundations/07-skill-atoms-loops-and-arcs.md) — chart what players must learn, alongside what they must solve.
- [Onboarding and tutorials](../craft/02-onboarding-and-tutorials.md) — introduce rules through action and feedback.
- [UX and accessibility](../craft/05-ux-and-accessibility.md) — separate inference from presentation and input barriers.
- [Dark patterns](../../ethics/01-dark-patterns.md) — review failure, retry, and purchase flows.

## Sources

- Jonathan Blow and Marc ten Bosch, [*Designing to Reveal the Nature of the Universe*](https://marctenbosch.com/news/2011/11/designing-to-reveal-the-nature-of-the-universe/) (IndieCade, 2011) — co-presenter's account of puzzles that expose systemic relationships.
- Kim Swift, [*Thinking With Portals: Creating Valve's New IP*](https://www.gamedeveloper.com/design/thinking-with-portals-creating-valve-s-new-ip) (*Game Developer*, 2008) — Valve's playtest process and energy-ball tutorial revision.
- Ron Gilbert, [*Puzzle Dependency Charts*](https://grumpygamer.com/puzzle_dependency_charts/) (Grumpy Gamer, 2014) — method, shape, and acts.
- Ron Gilbert, [*Why Adventure Games Suck*](https://grumpygamer.com/why_adventure_games_suck/) (1989, posted in 2004 with doubts about parts of it) — backwards puzzles.
- Ron Gilbert, *Thimbleweed Park* development blog: [*Pass One Of Act 2 Puzzles*](https://blog.thimbleweedpark.com/act_2_puzzles.html), [*Act 1, 2 and 3 Combined Puzzles*](https://blog.thimbleweedpark.com/act_123_puzzles.html) (2015), and [*Dialogs, Hints and more...*](https://blog.thimbleweedpark.com/hints_and_dialogs.html) (2017) — act length, chart layout, hint design.
- Noah Falstein, [*The Arcane Art of Puzzle Dependency Diagrams*](https://gdcvault.com/play/1017978/The-Arcane-Art-of-Puzzle) (GDC, 2013) — session listing only: origin.
- Frank Cifaldi, [*The technique LucasArts used to design its classic adventure games*](https://www.gamedeveloper.com/design/the-technique-lucasarts-used-to-design-its-classic-adventure-games) (*Game Developer*, 2013) — secondary report of Falstein's talk.
- Joshua Weinberg, [*Puzzle Dependency Graph Primer*](https://www.gamedeveloper.com/design/puzzle-dependency-graph-primer) (*Game Developer* community blog, 2016) — another practitioner's account of loops and what upstream puzzles guarantee.
- King, [*How do lives work?*](https://candycrush.zendesk.com/hc/en-us/articles/360000750878-How-do-lives-work) and [*What are Boosters?*](https://candycrush.zendesk.com/hc/en-us/articles/360000750998-What-are-Boosters) (live support articles, reviewed December 2026) — lives, boosters, and Gold Bars in *Candy Crush Saga*.
