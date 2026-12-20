# Mechanics, Dynamics, and Aesthetics (MDA)

**Reviewed:** 2026-12-20 · **Applies to:** both · **Level:** foundation

> MDA connects the rules you can change to the patterns of play you can observe and the experience you hope players will have. Use it when a feature sounds good in a brief but the team cannot explain how it will produce the desired experience. Plan from experience toward rules, then test in the direction players actually encounter the design.

## The idea

Robin Hunicke, Marc LeBlanc, and Robert Zubek presented MDA at the AAAI Challenges in Game AI workshop in 2004.
Their framework gives designers, researchers, and critics a common vocabulary for discussing how implementation and
play experience relate.

| Layer | What it describes | Diagnostic question |
|---|---|---|
| Mechanics | Rules, state, actions, and the procedures that update the game. | What exactly does the system permit, change, or reveal? |
| Dynamics | Behavior over time as rules interact with inputs from players and other systems. | What do people repeatedly do in this situation, and what happens around them when they do it? |
| Aesthetics | The felt experience that arises through interaction. | What do players feel, care about, or enjoy in those moments? |

In the designer's direction, implemented mechanics enable dynamics, which can evoke an aesthetic response. The
player encounters the experience from the other end, noticing effects and patterns before necessarily understanding
the rules that produced them. These are perspectives on the same design. A player can read a rule up front, and a
designer can begin with a feeling and work backward.

### The experience vocabulary

The taxonomy in Hunicke, LeBlanc, and Zubek (2004) is open-ended. A game can pursue several of these experiences,
and different players can value different parts of the same session.

| Aesthetic | Experience to look for |
|---|---|
| Sensation | Enjoying a sound, a texture, a movement, or another sensory quality of play. |
| Fantasy | Taking on a role or inhabiting an imagined situation. |
| Narrative | Caring about how events unfold or how a conflict resolves. |
| Challenge | Wanting to overcome a demanding obstacle or demonstrate competence. |
| Fellowship | Enjoying coordination, shared identity, or time spent with other players. |
| Discovery | Wanting to uncover a place, a rule, or a surprising possibility. |
| Expression | Leaving a personal imprint through choices, style, or creation. |
| Submission | Settling into an activity as an agreeable way to spend time. |

## How to apply it

1. **Name an experience in context.** Specify the player, the moment, and what should matter to them. For a card draft, focus the test on whether players discover a useful interaction while choosing a reward.
2. **Describe supporting dynamics.** Write what the player would do or what pattern of interaction would recur. Describe an unwanted pattern too, especially one that the system might reward.
3. **Propose candidate mechanics.** For each desired dynamic, list a small rule change that could support it. State the needed information, the cost of the action, and how other rules might change its value.
4. **Write a prediction.** Record the moment people should notice, what they should do next, and what observation would change your mind. Treat every transition between layers as a hypothesis.
5. **Observe forward.** Let representative players learn the rules through the intended interface. Record actions, ask afterward what they were trying to do and how the moment felt, and compare the accounts with your prediction.
6. **Revise the weak link.** If the rule was invisible, improve feedback. If players understood it and repeatedly chose an easier route, inspect payoffs or alternatives. If the planned behavior occurred without the desired feeling, reconsider how that behavior produces the experience.

Keep the output to an experience goal and a few testable rows. Record the prototype version, player context, rule,
observed pattern, reported experience, and next change. Give related systems a separate row when they could
overwhelm the effect you are trying to isolate.

| During a test | Where to investigate |
|---|---|
| Players never use a legal action. | Can they see that the action exists? Can they pay its cost? Does a better option dominate it? |
| Players use the action, but the predicted play pattern never appears. | Is another rule making the action valuable in a different way? Is the state in the prototype representative? |
| The pattern appears and players describe a different experience. | Does the pattern create the intended stakes for this audience? Do presentation or prior expectations change how they interpret it? |

## Worked example

**Hypothetical roguelite deckbuilder for PC and mobile.** The experience goal is discovery during drafting, with
enough challenge to make evaluating the discovery worthwhile. A player should notice that a modest defensive card
can become useful in a deck that already generates spare energy.

| Design step | Prototype decision |
|---|---|
| Desired dynamics | Players inspect the cards they already own, try the interaction in combat, and change a later draft because of what they learned. |
| Candidate mechanics | Offer a card that converts spare energy into defense alongside cards with immediate, independent effects. Show residual energy and why the conversion triggered. |
| Unwanted dynamic | Players take the converter in every deck because its baseline defense already exceeds its alternatives. |
| Test | Compare draft states with and without a source of spare energy. Ask players to explain their pick and predict when the interaction will be useful again. |

If players miss the interaction, show where the residual energy came from before changing the converter's payoff.
If they discover it and feel forced to use it, adjust what the baseline effect buys and test whether the alternatives
have distinct uses. If they can explain the rule but never use it to predict a new situation, give them a state that
tests whether the discovery transfers.

**Hypothetical language-learning app for adults.** The experience goal is the satisfaction of spotting a pattern
in an unfamiliar sentence. The learning goal is to use that pattern in a new sentence without help. DPE helps make
both goals explicit.

| DPE stage | What to specify |
|---|---|
| Design | Give learners short exchanges with a grammatical contrast and feedback on the feature that changes the meaning. |
| Play | Learners choose responses, compare meanings, and try the same contrast with different words. Observe which cues they use. |
| Experience | Ask what it felt like to spot the distinction, and use a separate unprompted task to see whether learners can apply it. |

## Evidence and limits

MDA is a conceptual workshop framework. Its paper illustrates how interacting rules can produce unexpected play.
The framework gives teams a way to reason about failure, while the actual behavior and experience still need
evidence from the product and its audience. Use separate evidence to make claims about player segments.

- **Design, Dynamics, Experience (DDE).** Walk, Görlich, and Barrett (2017) argue that MDA foregrounds mechanics and gives too little structure to elements such as narrative and interface. They distinguish blueprint, mechanics, and interface within Design and use Experience for the player side. Reach for DDE when a playtest problem could come from the concept, its implementation, or the way it is presented.
- **Design, Play, and Experience (DPE).** Winn (2009) extends this kind of analysis to learning games. It follows learning, storytelling, gameplay, and user experience across design, play, and experience, with technology underlying them. Use the learning layer to distinguish a designed practice task, what learners do, and what they can demonstrate later.

## Common mistakes

- Putting an enemy health value and the resulting defensive play under the same heading.
- Mistaking completion or replay for evidence of the intended emotion.
- Treating the experience vocabulary in Hunicke, LeBlanc, and Zubek (2004) as a feature checklist.
- Describing a polished prototype without making a prediction that a playtest can disconfirm.
- Rewarding an optional route so strongly that the preferred play pattern becomes compulsory.

## When not to use it

- For a narrowly scoped usability defect, reproduce the task and fix the feedback or control first.
- For a mandatory workflow, start with task completion, informed choice, and recovery. Use MDA only where a specific experience helps the user do the work.
- For claims about learning or behavior change, add an outcome measure suited to the claim.

## Related

- [Schell's lenses](02-schell-lenses.md) helps inspect presentation and technology alongside rules.
- [Design pillars and player fantasy](08-pillars-and-player-fantasy.md) turns experience goals into project priorities.
- [Playtesting and metrics](../craft/06-playtesting-and-metrics.md) helps compare predictions with session evidence.

## Sources

- Robin Hunicke, Marc LeBlanc, and Robert Zubek, [*MDA: A Formal Approach to Game Design and Game Research*](https://users.cs.northwestern.edu/~hunicke/MDA.pdf) (AAAI Challenges in Game AI workshop, 2004), original framework, perspectives, and experience vocabulary.
- Wolfgang Walk, Daniel Görlich, and Mark Barrett, [*Design, Dynamics, Experience (DDE): An Advancement of the MDA Framework for Game Design*](https://link.springer.com/chapter/10.1007/978-3-319-53088-8_3) (Springer, 2017, DOI `10.1007/978-3-319-53088-8_3`), critique and conceptual extension.
- Brian M. Winn, [*The Design, Play, and Experience Framework*](https://gel.msu.edu/winn/Winn_DPE_chapter_final.pdf#page=5) (IGI Global, 2009, DOI `10.4018/978-1-59904-808-6.ch058`), original chapter on serious games for learning.
