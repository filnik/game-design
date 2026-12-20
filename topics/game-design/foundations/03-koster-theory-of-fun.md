# Koster's theory of fun

**Reviewed:** 2026-12-20 · **Applies to:** both · **Level:** foundation

> Raph Koster describes one source of fun as learning to recognize and use patterns. Use his theory to investigate boredom after mastery and frustration before the player sees enough of the pattern to improve. Test whether a player can use what they learned in a new situation.

## The idea

Raph Koster developed the argument in *A Theory of Fun for Game Design* (first published in 2004 by Paraglyph Press
and revised for the 2013 tenth-anniversary edition from O'Reilly). A repeated challenge can be engaging while it
gives the player something to figure out. With practice, players can recognize recurring situations and compress
several steps into a familiar response. Repetition can become boring once the same response resolves every
variation that matters. At the other extreme, a player who cannot connect an action to its outcome has little
basis for improvement.

A pattern can involve timing, positioning, social inference, or relationships among resources. It can be learned
through action, including by players who struggle to explain it verbally. Familiarity also has uses, such as a
rest beat between demanding encounters or an opportunity to enjoy fluent execution.

### A grammar of gameplay

In *A Grammar of Gameplay* at GDC 2005, Koster explored breaking games into small challenge structures and
describing how they fit together. His essay *An atomic theory of fun game design*, drafted in 2004 and published
on his site in 2012, shows the early version of that thinking. It breaks a challenge into parts including
preparation, a space in which the problem occurs, the mechanics or skills brought to it, and how the outcome
affects what follows. He describes atoms as linked and nested, and flags that this essay represents an earlier
stage of his thinking.

For a design review, name the smallest challenge at which the player can reuse something they learned. Describe
what they can notice, what they can try, how the game resolves the attempt, and what the outcome allows them to
do later. An encounter can contain several such challenges. A success or failure can change which challenge
comes next or which tools the player has.

## How to apply it

1. **Name what is learned.** Use a prediction or action the player could demonstrate, such as recognizing when to change a plan. Identify any skills the player must already have.
2. **Trace the challenge.** Describe the preparatory choice, cues in the problem space, possible actions, and the resolution. Identify what feedback would let a player revise their understanding after a failed attempt.
3. **Observe first contact.** Let players try with the intended onboarding. Note which patterns they see, what they try, and what they infer from the result.
4. **Observe practice.** Present the same relationship in a few states. Watch whether attempts become more purposeful or whether the player repeats guesses because the clues are missing.
5. **Test transfer.** Change the context while preserving the underlying relationship. See whether the player recognizes when the old response applies and when it needs adjusting.
6. **Locate the plateau.** Once experienced players settle on a reliable response, test a variation that gives it a new cost, countermove, or combination. Keep familiar beats when they serve pacing or support another experience.

Record the intended insight, the earliest clue, the likely wrong interpretation, the useful failure, and the
transfer task. Keep what the player did distinct from any explanation they gave afterward. A player can succeed
through luck, and a player who predicts the outcome can still miss a timing input.

| Test | What to watch for | Design response |
|---|---|---|
| Prediction | Before acting, can players indicate what they think will happen and why? | If they lack a basis for prediction, make the relevant state visible. |
| Recovery | After an error, do they try a reasoned alternative or repeat the same guess? | Isolate the source of the outcome and make another attempt available. |
| Transfer | Do they apply the relationship in an unfamiliar state? | If only the practiced sequence works, vary cues and contexts during practice. |
| Repetition | Do experienced players still weigh options when the stakes or context change? | Combine rules or change context before adding a new rule to memorize. |

### Vary the challenge after mastery

Keep the skill in play while changing the conditions under which it pays off.

| Change to test | What the player must learn |
|---|---|
| Give the familiar response a cost it previously avoided. | Decide when the payoff is worth the cost. |
| Combine two skills that were previously practiced by themselves. | Decide how to coordinate them when both need the same resource. |
| Give the learner a visible counterexample. | Recognize the cue that marks an exception to the familiar pattern. |
| Put a familiar challenge between new ones. | Use a practiced skill fluently and recover attention for the next demand. |

## Worked example

**Hypothetical roguelite deckbuilder for PC and mobile.** The learning goal is to recognize when defense now buys
a stronger action later. An early enemy telegraphs a heavy attack. The player can make a defensive play before
choosing how to spend the resources it preserves for the next turn.

- **Prepare.** Offer a defensive card and a card that spends the same resource for immediate damage. Let players see why each would be useful.
- **Try and read.** Show the prevented damage and the resources available on the following turn. Ask the player what changed because of the earlier choice.
- **Transfer.** Introduce an enemy that builds pressure when left alone. Some opening hands now favor taking the risk and attacking. See whether players weigh the future attack against the opening opportunity.
- **Revise.** If players always block because the first example trained a script, introduce a low-cost contrast earlier. If they fail because the attack cue is unclear, change the cue before making the enemy easier.

**Hypothetical language-learning app for adults.** A learner practices distinguishing two uses of a familiar verb
in a sentence. Have them try the distinction with new vocabulary or a spoken prompt, with accessibility settings
available. If they only recognize the repeated example, vary the practice and give feedback on the grammatical
cue. A learner who transfers the distinction can move on without repeating the drill for a reward.

## Evidence and limits

Koster offers a designer's theory and analytical examples. The procedure above derives playtest hypotheses from
the theory. A transfer test can show whether someone uses a pattern in a new game state. Establishing durable
learning or transfer to a real-world task requires separate assessment suited to that outcome.

Pattern learning explains a useful part of challenge design. People can also replay for expression, social contact,
sensory pleasure, emotional attachment, or fluent performance. A designer who sees repetition as a problem should
first find out what experienced players value in the repeated activity.

## Common mistakes

- Equating novelty with adding content when the very same decision still resolves every encounter.
- Calling a challenge deep because players are confused about the interface.
- Using success on the same exercise to infer transfer.
- Raising execution difficulty when the intended learning is about making a better choice.
- Removing relaxing repetition that supports the intended experience.

## When not to use it

- For a scene driven by reflection or relationships, start with the experience it promises and use pattern learning where it matters.
- For a routine app task, stop adding practice when users can complete the work competently and recover from errors.

## Related

- [Skill atoms, loops, and arcs](07-skill-atoms-loops-and-arcs.md) offers Cook's separate method for mapping skill dependencies.
- [Interesting choices](06-interesting-choices.md) helps diagnose a strategy that stays best after players understand the system.
- [Onboarding and tutorials](../craft/02-onboarding-and-tutorials.md) helps design the first opportunities to practice.

## Sources

- Raph Koster, *A Theory of Fun for Game Design* (first edition, 2004), Paraglyph Press, original argument.
- Raph Koster, [*A Theory of Fun for Game Design*](https://www.oreilly.com/library/view/theory-of-fun/9781449363208/) (second edition, 2013, tenth-anniversary edition), O'Reilly Media, pattern learning and mastery.
- Raph Koster, [*A Grammar of Gameplay*](https://www.raphkoster.com/games/presentations/a-grammar-of-gameplay/) (GDC, 2005), slides on analyzing game atoms. GDC Vault catalogs the session as [*Game Design Atoms: Can Game Designs Be Diagrammed?*](https://www.gdcvault.com/play/1019985/Game-Design-Atoms-Can-Game).
- Raph Koster, [*An atomic theory of fun game design*](https://www.raphkoster.com/2012/01/24/an-atomic-theory-of-fun-game-design/) (drafted 2004, published 2012), early challenge decomposition and linked or nested atoms.
