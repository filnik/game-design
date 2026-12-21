# Interesting choices

**Reviewed:** 2026-12-20 · **Applies to:** both · **Level:** foundation

> Interesting decisions give players reasons to weigh alternatives and let the consequences matter later. Use a decision audit when turns feel repetitive, a strategy crowds out alternatives, or players cannot explain their choices. Test what players can know before committing and what they learn afterward.

## The idea

In his GDC talk *Interesting Decisions* (2012), Sid Meier uses the phrase “a series of interesting decisions” as a
way to analyze gameplay. He studies the types of decisions, when they arrive, and what information and feedback
support them. In his memoir (2020), Meier recalls his 1993 CGDC talk as the likely earliest public paraphrase and
describes a 1990 guide foreword as an earlier sign of his interest in decisions. The contemporary *Computer
Gaming World* report (1993) describes his emphasis on the information players need to make meaningful decisions.
The exact wording and date of the first use remain uncertain.

### What changes the value of an option

| Quality | What to look for |
|---|---|
| Trade-off | Choosing one benefit commits a resource, accepts a risk, or gives up another opportunity. |
| Situational value | A different position, opponent, objective, or hand can change which option looks best. |
| Persistence | The outcome can matter in the next decision or further along, for instance by changing a resource or relationship. |
| Expression | The player can act on a preferred style, priority, or role in a way that the game reflects. |
| Enough information | The player can estimate the relevant stakes and compare options before committing. |

A **strictly dominant strategy** does better than each alternative against every strategy the opposition could
choose. A **weakly dominant strategy** matches or beats each alternative against every opposing strategy and
beats each alternative against at least one.
During an audit, also flag choices that win across the states players actually encounter, even if rare
counterexamples exist. A **no-brainer** has an obvious best answer
in this particular state and can be acceptable when it confirms mastery or moves play along. A **false choice**
offers nominal alternatives whose outcomes converge before a difference matters. A **blind choice** withholds the
information needed to form a preference about the intended stakes.

### Ambiguity, value, and information

Keith Burgun argues for choices whose merits remain ambiguous in *Clockwork Game Design* (2015). Several options can
be legible and have defensible advantages when their total value cannot be settled at a glance. **Endogenous
meaning**, a concept articulated by Greg Costikyan (2002), concerns significance that the system creates. A scarce order can matter because it lets you redirect a
unit before a rival moves. That significance comes from where orders are used and which opportunities they open.
Burgun's approach is a design stance particularly suited to strategy games.

In a game of **perfect information**, the acting player knows the history of play, including previous actions
and resolved chance events, when they decide. Future play can still be hard to predict. **Imperfect information**
hides some realized state or actions, such as a rival's hand or a choice made simultaneously. Chance can also add uncertainty about events that have yet
to occur. In both formats, show players what they are allowed to know so they can plan around genuine uncertainty.

### Incentives and differentiated options

Soren Johnson's *Water Finds a Crack* (2011) describes how safe, repetitive tactics can reward players for trading
their time for advantage. He gives the example of micromanaging production to avoid wasting progress and describes
carrying excess progress forward as a way to remove that incentive. Test what a player trying hard to win will do,
including repetition, delaying, or avoiding the exciting move. Some shortcuts can be welcome when they preserve
alternative play styles and support access.

Harvey Smith's GDC 2003 talk on orthogonal unit differentiation distinguishes units by function. His slides compare
variants of the same archer with the more distinct roles of an archer and a transport. In practice, build actions
that address different problems and then test how the needs of the situation make each action valuable.

## How to apply it

1. **Record a representative turn or session.** Log each commitment that uses a resource, alters a future option, or expresses a preference. Note its timing and whether the player can undo it.
2. **List actual options and information.** For each choice, write the legal alternatives and the facts the player sees before acting. Record the hidden state and how the player can infer or learn about it.
3. **Trace divergent outcomes.** Follow each plausible option into the next relevant decision. Write the benefit, opportunity cost, later consequence, and who cares about it.
4. **Look for a policy that crowds out alternatives.** Try a simple rule such as always selecting the safest action. Replay it in early and late states, in a weak and a strong position, and with a rival prepared to respond.
5. **Check the sequence.** Look for stretches of upkeep and clusters of costly commitments. Move or combine choices when spacing keeps the effect of each choice readable.
6. **Change and retest.** Improve cues for blind choices, make consequences diverge for false choices, and vary costs or applicability for options that dominate. Observe choices and ask players to explain what would make them choose differently.

Record the decision, visible cues, rejected alternative, reason for rejection, observed outcome, and follow-up
change. Hesitation alone is ambiguous. A player might be computing a trade-off, looking for a hidden control, or
confused about what the labels mean.

## Worked example

**Hypothetical turn-based historical strategy game for mobile.** The player spends a scarce order on scouting a pass,
protecting a supply route, or preparing an advance. The order sheet shows terrain and supply status. A rival's
exact location remains hidden, while sightings provide evidence that the player can use.

| Audit item | Observation to test |
|---|---|
| Situational choice | Scout when a new sighting makes the pass suspicious. Protect the route when supplies are already low. |
| Blind choice | If there is no clue to where the rival might be, test a stale sighting and label how old it is. |
| Dominance | If scouting reveals the entire area without delay, try a tighter reveal and test whether players can justify other orders in some states. |
| Persistence | The scout's report changes which route can be planned with confidence in the following turn. |
| Pacing | When several turns contain upkeep with the same answer, combine the resolved upkeep and stop at the next consequential order. |

Run the same starting situation with altered supply pressure and compare the reasoning in each playthrough. If the
player repeats the same decision, find out whether it was a deliberate expression of style, a rational response
to incentives, or a button they selected without reading the state.

## Evidence and limits

Meier, Burgun, Smith, and Johnson provide practitioner accounts and design theories. Their examples help identify
problems to test. Player observation can show when particular choices become automatic, when hidden information
supports deduction, and when the UI makes the comparison harder. Choice quality depends on experience, stakes,
and the surrounding rhythm. Easy decisions can give novices practice, and decisive choices can express a role
even without equally efficient outcomes.

## Common mistakes

- Adding options with slightly different numbers when they all serve the same purpose.
- Treating more deliberation time as proof of deeper play.
- Hiding relevant facts to manufacture uncertainty and then surprising the player with an irreversible outcome.
- Rewarding laborious upkeep and relying on players to ignore the reward.
- Removing clear consequences in the name of making every move equally valid.

## When not to use it

- For routine app actions such as saving a draft, prioritize a clear path and predictable recovery.
- For an execution-focused or reflective moment, check whether added deliberation serves the experience before turning it into a strategic decision.

## Related

- [Meaningful play](05-rules-of-play-meaningful-play.md) tests whether an outcome is discernable and integrated.
- [Balance](../systems/04-balance.md) examines costs, incentives, and strategies across states.
- [Randomness and uncertainty](../systems/05-randomness-and-uncertainty.md) helps situate chance and hidden information around the decision.
- [Complexity and content sets](../systems/09-complexity-and-content-sets.md) adds depth without raising the reading load.

## Sources

- Sid Meier, [*Interesting Decisions*](https://www.gdcvault.com/play/1015756/Do-Say-The-Right-Thing) (GDC, 2012), talk and session description on decision types, pacing, information, and feedback.
- Sid Meier with Jennifer Lee Noonan, *Sid Meier's Memoir!: A Life in Computer Games* (first edition, 2020), W. W. Norton, chapter 16 recounts the expression's early history.
- *Computer Gaming World*, [issue 108, conference report on *How I Almost Screwed Up Civilization*](https://www.cgwmuseum.org/galleries/issues/cgw_108.pdf#page=38) (1993), contemporary secondary account of the talk.
- Keith Burgun, [*Clockwork Game Design*](https://books.google.com/books?id=7IBhCQAAQBAJ) (first edition, 2015), Focal Press, strategic ambiguity and value generated within game systems.
- Greg Costikyan, [*I Have No Words & I Must Design: Toward a Critical Vocabulary for Games*](https://dl.digra.org/index.php/dl/article/view/29) (Computer Games and Digital Cultures Conference proceedings, 2002, DOI `10.26503/dl.v2002i1.29`), original discussion of endogenous meaning.
- Soren Johnson, [*Water Finds a Crack*](https://www.designer-notes.com/game-developer-column-17-water-finds-a-crack/) (Game Developer, 2011), designer's account of incentive-driven play and shortcuts.
- Harvey Smith, [*Orthogonal Unit Design*](https://www.gdcvault.com/play/1022697/Orthogonal-Unit) (GDC, 2003), with a copy of the author's [*Orthogonal Unit Differentiation* slides](https://slidetodoc.com/orthogonal-unit-differentiation-harvey-smith-witchboyionstorm-com-intro/), on functional differences and contrasting unit roles.
- Vincent Conitzer and Tuomas Sandholm, [*Complexity of (Iterated) Dominance*](https://www.cs.cmu.edu/~conitzer/dominanceEC05.pdf#page=2) (ACM EC, 2005, DOI `10.1145/1064009.1064019`), definitions of strict and weak dominance.
