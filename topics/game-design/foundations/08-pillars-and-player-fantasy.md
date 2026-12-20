# Design pillars and player fantasy

**Reviewed:** 2026-12-20 · **Applies to:** both · **Level:** practice

> A vision states what the product is trying to deliver, and pillars turn that vision into priorities the team can use. Player fantasy describes the role or capabilities the player gets to inhabit, and experience goals describe how particular moments should feel. Use pillars to decide what to protect, revise, or cut under a real constraint.

## The idea

In a 2017 GDC *Rules of the Game* session, Richard Rouse III uses *vision statement*, *one-liner*, and
*X statement* for a short account of a game's core identity. Ruth Tomandl's 2015 GDC talk on prioritization
describes actionable, specific pillars that let teams judge whether work supports the project. Her 2017 GDC
talk recommends choosing three to five defining aspects. This range is a practitioner convention that helps
focus conversation about scope.

| Tool | What to write | How to use it |
|---|---|---|
| Player fantasy | A role or capability the player gets to inhabit, with actions that fulfill it. | Check whether ordinary play lets a person act out that promise. |
| Experience goal | A hoped-for response at a particular point in play for an intended audience. | Predict what players may do, notice, or report. |
| Vision statement | A short account of the product's identity, audience, and central experience. | Keep decisions across disciplines pointed toward the same product. |
| X statement | A concise formulation of the distinctive play at the center of the vision, usable as its one-line form. | Ask whether a person can picture what the player does and how it matters. |
| Design pillar | A priority that supports the vision and gives a reason to commit or decline work. | Decide how to spend a shared budget or resolve a conflict between features. |

A setting can suggest a fantasy. The repeated verbs and their consequences are how players experience it. A farming
game can offer the role of a skilled neighbor by letting players adapt what they grow to local needs and see the
effects in later encounters. Experience goals then describe a moment, such as the satisfaction of recognizing
that a plot layout can provide something a neighbor has asked for.

### A shipped example

In a GDC 2022 talk on *HoloVista*, lead designer Scott Jon Siegel describes the team's thematic pillars of
agency, immersion, and community. The shipped experience used a fictional social feed and a camera to frame the
player's role as Carmen, a newly hired junior architect. Players photographed objects and matched captions to images,
then saw posts and messages that developed relationships in the story. Siegel describes the final narrative as
linear and identifies taking photos as a remaining avenue for expression. This is a firsthand account of how a
team realized some aspects of its original ambitions under production constraints.

## How to apply it

1. **Start from a representative moment.** Ask who the player is, what they can do, what stands in their way, and what makes the result matter. For a tool, translate the role into the useful capability a person gains during real work.
2. **Write the vision and try the X statement.** Write a sentence that includes an action and a consequence distinctive enough to guide a decision. Ask teammates what they would expect to do in the first session and which feature sounds extraneous.
3. **Choose three to five pillars, following Tomandl's GDC guidance (2017).** Give each a short name and a clear instruction about the experience or behavior it prioritizes. Include the trade-off it resolves and an observation that could show it working.
4. **Stress-test against live decisions.** Score features qualitatively by which pillar they support, how directly they support it, what they cost, and what they jeopardize. Treat required capabilities such as accessible controls or saving progress as design constraints that deserve their own budget.
5. **Resolve collisions explicitly.** Preserve the core experience goal at the affected moment, or time-box a prototype to compare designs. If two features produce the same effect, test the one the team can validate and maintain within its budget.
6. **Record and revisit.** Document the decision, the player effect being protected, any dependencies of cut work, and the evidence that would justify reconsideration. Revisit the vision when several credible tests contradict it or the project deliberately changes direction.

| Feature review outcome | Use when |
|---|---|
| Keep | The feature demonstrably supports a priority or enables work the product requires. Capture the smallest version that does so. |
| Revise | It serves one pillar but undermines another, or its cost is high relative to its effect. Find a version that keeps the player benefit. |
| Prototype | The proposed benefit matters, and the team lacks evidence that this implementation can deliver it. Set the observation that would justify investment. |
| Defer or cut | The benefit is peripheral or duplicates existing work. Record any affected dependencies and the reason. |

A pillar should have implications outside the feature that inspired it. Test it against an ordering decision
in production, a content decision, and a user interface decision. If it only protects one proposed feature,
ask which player benefit the feature is meant to provide. For example, a pillar about noticing changes in a
place can direct level layout, environment art, and when progress feedback appears.

Use a short decision record with the feature under review, the priority it serves, the conflict or dependency
it introduces, the decision, and what would justify revisiting it. A trade-off has been resolved when the
record makes clear what work the team can now stop or start.

## Worked example

**Hypothetical cozy farming and crafting game.** The player fantasy is being a capable caretaker who makes a
neglected place livable. The experience goal for the first visit back to a plot is to recognize a visible improvement
and have a small project in mind for the next visit.

**X statement.** Restore an overgrown homestead at your pace and see neighbors benefit from what you grow and build.

| Pillar | Priority and evidence |
|---|---|
| Visible repair | Make care leave a visible change in the place. In a playtest, see whether players can point to what their last action changed. |
| Progress at your pace | Give the player useful work after a break. Test whether a returning player can resume comfortably. |
| Neighbors respond to care | Connect contributions to specific people and needs. Check whether players recognize which person benefited and why. |

Keep a restored path that visibly changes where a neighbor can walk. Revise a request board that imposes tight
deadlines so it helps players plan around seasonal needs and gives them another route after a break. Cut a global
seasonal leaderboard whose ranking would put a timer on relaxed play and use development time needed for the
neighbor reactions. Test the remaining version by observing where returning players go first and asking what
they expect their next project to change.

For a **hypothetical B2B expense-reporting tool used by finance teams**, a useful vision could be to resolve an
exception with clear evidence and a traceable decision. Frame pillars around reliable review and recovery. Reject
a speed ranking if it would incentivize closing cases before the evidence has been checked.

## Evidence and limits

Pillars and X statements are practitioner tools for coordination and prioritization. They can make disagreements
specific and let teams reason about scope using shared commitments. They do not predict player response, prove
market demand, or validate an implementation. Test the player promise in a playable slice and the production
assumptions with the people who will build and maintain it.

Projects can change their priorities. Revising a pillar in light of evidence is useful when the team can trace what
else must change. Dating and recording the revision helps avoid applying incompatible versions of the vision to
different parts of the product.

## Common mistakes

- Writing goals such as quality or fun that permit every proposal.
- Treating a genre reference as a full account of the intended actions and stakes.
- Using a specific implementation as a pillar when the player benefit could survive several implementations.
- Counting how many pillars a feature touches while overlooking a serious conflict or an essential dependency.
- Treating scope cuts as enough evidence that the remaining prototype delivers the intended experience.

## When not to use it

- For a small prototype, a single experience goal and the next test can provide enough direction.
- For a known defect or compliance requirement, apply the relevant acceptance criteria. Use the pillars where the team has room to choose how to meet them.

## Related

- [MDA](01-mda.md) traces an intended experience through observable play and the rules that enable it.
- [Playcentric design](04-fullerton-playcentric-design.md) helps turn the vision into playable experiments.
- [Design documents](../craft/07-design-documents.md) gives vision and decision records a usable home.
- [Prototyping and scope](../craft/08-prototyping-and-scope.md) helps protect the most important parts of the experience.

## Sources

- Richard Rouse III, [*Rules of the Game* presentation](https://media.gdcvault.com/gdc2017/Presentations/Rouse_Richard_Rules_of_the_Game.pdf#page=39) (GDC, 2017), explains core identity, X statements, and pillars.
- Ruth Tomandl, [*How to Prioritize When Everything is Pri 1*](https://media.gdcvault.com/gdc2015/presentations/Tomandl_Ruth_how_to_prioritize.pdf#page=17) (GDC, 2015), actionable pillars as a screen for features and work.
- Ruth Tomandl, [*Embracing Ambiguity* presentation](https://media.gdcvault.com/gdc2017/Presentations/Tomandl_Ruth_Embracing%20Ambiguity.pdf#page=20) (GDC, 2017), recommends a small set of pillars and applying them to minor feature decisions.
- Scott Jon Siegel, [*The Shape of HoloVista: Crafting Mechanics for Immersive Storytelling*](https://media.gdcvault.com/GDC%2B2022/Speaker%2BSlides/TheDesignOf_Siegel_Scott.pdf#page=22) (GDC, 2022), lead designer's account of thematic pillars and the shipped design.
