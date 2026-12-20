# Schell's lenses

**Reviewed:** 2026-12-20 · **Applies to:** both · **Level:** foundation

> Jesse Schell's lenses are sets of questions for looking at a design from different perspectives. Choose lenses that bear on a decision and use their answers to plan what to change or observe. The design is the artifact the team builds, and the experience that occurs in play is the goal.

## The idea

Jesse Schell presents the lenses in *The Art of Game Design: A Book of Lenses* (third edition, 2019). A lens changes
where the team directs its attention. A mechanic that passes a fairness review can still present a problem through
the Lens of the Player if people cannot read the situation before acting.

### The elemental tetrad

Schell (2019) describes four interdependent elements. Review their fit at the level of a particular player action or
scene so that each discipline can see what it contributes.

| Element | What to inspect | Example question |
|---|---|---|
| Mechanics | Legal actions, goals, rules, and outcomes. | What does the player repeatedly do? |
| Story | Events and context, whether authored or arising in play. | What gives that repeated action stakes for the player? |
| Aesthetics | Sensory presentation, including visuals, sounds, and tactile qualities. | Which cues communicate the state and set the tone? |
| Technology | The physical or digital medium and its affordances. | Can the actual input and display make this action feel the way we intend? |

Here aesthetics describes sensory qualities of the artifact. In MDA, the term refers to the player's felt response.

### The interest curve

An interest curve sketches the intensity of a player's interest over time. Schell (2019) describes an opening that
catches attention, changes in intensity along the way, and a prominent peak toward the end as a useful pattern.
A turn, mission, and campaign can each have an interest curve. A quieter moment can let a player reflect, plan, or
anticipate the next event. High interest can come from the player caring about a small choice, with little action on
screen.

Draw an intended curve by naming the beats that should change interest. After play, ask participants to mark where
their attention rose, dropped, or changed character and what happened there. Align each account with its session
timeline. A sketch records the shape of the experience as the player remembers it. The team can also record
observations during play, such as when a player stops exploring, to find points worth discussing.

### Lenses for a design review

These twenty lenses from Schell's third edition (2019) are a working selection. The questions are adapted for
reviews and prototype planning.

| Lens | Questions for the team |
|---|---|
| Emotion | What feeling should this moment evoke? What action or event could bring it about? |
| Essential Experience | Which moment best expresses the experience? What needs to survive a low-fidelity prototype? |
| Venue | Where and under what conditions will people play? What changes if they are interrupted? |
| Surprise | What can defy expectation while making sense once it happens? |
| Fun | Which interaction do players choose to repeat when they have an alternative? |
| Curiosity | What can players find out by taking an action they choose themselves? |
| Endogenous Value | What changes in play when the player gains this item? Why would they protect or spend it? |
| Problem Solving | What problem does the player recognize? Which approaches could they invent? |
| Elemental Tetrad | Do mechanics, story, aesthetics, and technology support the same moment? Which element works against it? |
| Unification | Which details reinforce the theme during play? Where could a change make it clearer? |
| Problem Statement | Which player problem are we trying to solve? Can several designs plausibly solve it? |
| Risk Mitigation | Which assumption would be most costly to discover late? What can we test separately? |
| Toy | Before suggesting an objective, what can the player manipulate and enjoy exploring? |
| Player | Who will use this version, and what are they likely to know, prefer, or find difficult? |
| Pleasure | Which kinds of pleasure do players find here, and where does the pacing give them space? |
| Flow | Is the next action clear, and does its difficulty fit the skill available at that point? |
| Needs | What need might the player be meeting in this scene? Where could the design frustrate it? |
| Motivation | What reason does the player have to act at this point? Does that reason still hold later? |
| Judgment | What is the game assessing, and can the player understand how that assessment was made? |
| Interest Curve | Where should interest rise or ease? Which beat did players actually remember? |

## How to apply it

1. **Frame the decision.** Name the affected audience, segment of play, and pending choice. Bring a build, storyboard, or observed session to review.
2. **Select the lenses around the risk.** Use Essential Experience to identify the intended moment, a lens that addresses the suspected failure, and a lens that might reveal a constraint the team missed.
3. **Answer from specifics.** Point to a particular screen, input, choice, or transition. If answers depend on how people will feel or behave, write them as hypotheses.
4. **Inspect the tetrad.** Identify how each element supports or weakens that moment. Use the interest curve when the question concerns sequence or timing.
5. **Compare small changes.** Choose a prototype that preserves the essential experience and makes the competing explanations visible in play.
6. **Record and revisit.** Write down the lens, what prompted the change, and what the next session should show. Keep questions that changed the decision available for the next review.

## Worked example

**Hypothetical cozy farming and crafting game.** The opening aims to make the player feel capable of caring for a
plot of land. Players reach the garden but some continue searching menus instead of planting.

| Lens | What to test |
|---|---|
| Essential Experience | Can the player choose a seed, plant it, and see an immediate change in the soil even in a rough prototype? |
| Elemental Tetrad | The plot rule permits planting, the story gives the plot a personal purpose, a visible ground mark confirms the action, and the actual controls allow precise targeting. |
| Judgment | Can the player tell the difference between an unsuitable tile and a missed input? |
| Interest Curve | Sketch arrival, first planting, a rest beat, and a visible change on returning. Ask where players first cared about the plot and what preceded that moment. |

Compare a version that delays the inventory explanation until after planting with a version that keeps the
explanation and improves the plot's cues. Observe whether players find a viable tile, predict the result, and
express a plan for what to grow next. Discuss spots where the sketch and the player's account diverge.

## Evidence and limits

The book is a practitioner reference. The lenses supply prompts for diagnosis and ideation. They do not establish
the cause of a playtest result or predict the shape of every player's interest curve. A quiet stretch can be welcome
in a cozy game, or read as a stall when the player has lost track of the next action. Observe behavior and ask about
the moment before changing the pacing.

Answers depend on who is in the room. Include the people responsible for presentation and implementation when those
elements shape a decision. When a review concerns access or usability, involve affected players and test with the
relevant controls and settings.

## Common mistakes

- Reading the deck sequentially and collecting answers that change no decision.
- Asking leading questions in a playtest, such as whether the intended climax was exciting.
- Assuming that a technically feasible implementation supports the desired feel on the target device.
- Trying to remove every low point from an interest curve, including planned recovery and reflection.

## When not to use it

- A reproducible rule error or inaccessible interaction usually calls for a focused fix and verification.
- In an ordinary app, use relevant lenses such as Player, Venue, or Judgment where they clarify an actual task. A dramatic peak may add friction to routine work.

## Related

- [MDA](01-mda.md) traces rules through observed play to the player's felt response.
- [Playcentric design](04-fullerton-playcentric-design.md) gives a process for testing what the lenses uncover.
- [Game feel](../craft/03-game-feel-and-juice.md) goes deeper on sensory response and input.

## Sources

- Jesse Schell, [*The Art of Game Design: A Book of Lenses*](https://www.oreilly.com/library/view/the-art-of/9781351803632/xhtml/C02a_toc.xhtml) (third edition, 2019), A K Peters/CRC Press. The [third-edition table of lenses](https://www.oreilly.com/library/view/the-art-of/9781351803632/xhtml/C02b_tol.xhtml) accompanies the same book and supports the lens names. The book supports the tetrad, interest curve, and review method.
