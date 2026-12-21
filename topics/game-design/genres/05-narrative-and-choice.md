# Narrative and choice

**Reviewed:** 2026-12-20 · **Applies to:** games · **Level:** practice

> A narrative choice lets a player commit to an intent, a relationship, or a course of action and see the world respond. Use state and callbacks to carry consequences through shared scenes. Spend unique branches where the difference in experience justifies writing, implementation, localization, and testing.

## The idea

Choice-driven games can vary what happens, how it happens, who accompanies the player, what the player knows, and what the protagonist becomes. These are different promises of agency. An option can matter through an immediate response, a durable change, or a scene the player earns or gives up. Write the consequence that fits the promise made by its wording and presentation.

| Design reference | What changes | What to adapt |
|---|---|---|
| inkle's *80 Days* | Routes, circumstances, encounters, and opportunities change with the journey the player takes (inkle, 2014). | Give a story a navigable structure, such as a transport network with deadlines, that makes choices about where and when to go do narrative work. |
| Choice of Games and ChoiceScript | Options can set attributes or world state that affect later scenes, alongside choices that lead to different passages (Fabulich, 2010). | Attach a downstream use to a variable before writing many scenes around it. |
| Telltale's *The Walking Dead* | Its developers describe choices built around character and empathy (Rodkin and Vanaman, GDC, 2013). | Establish relationships before putting them under stress. A shared plot beat can play differently if the people involved remember credible commitments. |
| Nerial's *Reigns* | A swipe selects between responses to a request and changes the kingdom's balance (Nerial and Devolver, 2016). | Use a compact input when the situation and impacts give it weight. Preview the affected interests if players need that information to judge intent. |
| ZA/UM's *Disco Elysium* | Skills have voices within the detective's inner monologue and participate in how the world is interpreted (ZA/UM writers interviewed by Articy, 2021). | Give a skill a perspective with recognizable strengths and blind spots. Use its voice to color the same encounter for different builds. |

### Consequence and the illusion of choice

Distinguish expressive agency from a promise of control over events. A player can choose to comfort or confront someone, and get a direct response, even if an external crisis proceeds in both paths. If the scene frames the choice as deciding whether the crisis happens, the shared result can produce an illusion of choice. Track what players think they are deciding as well as what the script changes. A delayed reaction should be traceable to the earlier commitment where that relationship matters.

## How to apply it

### Name the player's intent and the scope of its effect

For each consequential choice, write the situation, the player's plausible motives, the information available, the cost, immediate response, and downstream effect. Give options distinct reasons to be chosen. Match the menu text to the spoken line or action so the selected tone and target survive execution. When the character is taking a risk, make the risk inferable through dialogue or context. Keep any result the player should discover uncertain.

Give refusal, retreat, and failure an intelligible continuation where the fiction permits them. When both paths end at the same event, preserve a difference that matters to the choice. This might be an ally refusing help, the protagonist having better information, or a relationship developing a different meaning. Remove optional questions whose responses the game has no way to acknowledge.

### Select a structure that fits the choice budget

| Structure | Use when | What to implement |
|---|---|---|
| Fork to distinct scenes | Each outcome needs different circumstances or characters. | Independent content, exit conditions, and test coverage for each route. |
| Diverge then reconnect | The story has a common anchor and the lead-up should vary. | Shared entry assumptions plus variations for relationships, resources, or knowledge. |
| Hub or itinerary | Order and access are a substantial part of agency. | Preconditions, travel or time costs, and fallback scenes for missed content. |
| Eligible encounter pool | Short scenes should react to changing state, as in card-driven narrative. | Tags, weights, cooldowns, priorities, and a valid response when a critical scene is unavailable. |

For every exclusive branch, list the additional scenes, art, voices, localization, and tests it needs. Review how much can be seen in a playthrough and what replay offers. Agree with the team on a budget before expanding the graph. Use distinctive scene-level consequences for common choices and reserve large path splits for commitments the game is built to support.

Carry the choice forward at the scale the story needs.

| The player commits to | First response | A later use worth planning |
|---|---|---|
| A position or tone | An acknowledgment that fits the exchange. | A different reading of a recurring relationship, if the game signals that tone will be remembered. |
| A promise or use of resources | Someone accepts, refuses, or changes plans. | A request comes due, an action is available, or a future cost changes. |
| A route or allegiance | A different itinerary, ally, or obligation. | A distinct encounter, a change of access, or a different resolution. |

Make a short ledger of the promises a scene makes to the player. Pair each promised later payoff with a scene that can deliver it and a fallback if the player takes another route. If a commitment can be broken, define whose knowledge changes and when the consequences become visible.

### Write a state model that the team can inspect

Group state around what the fiction can refer to, such as promises, current relationships, facts known by particular actors, possessions, skills, time, and world events. Define the writer and reader for each variable, its possible values, default, lifetime, and what happens when variables conflict. Derive conditions from existing facts when that preserves consistency. Keep actor knowledge separate from objective state so a character can react only to facts they could know.

In ink, the documentation describes named sections, choices, diverts to other content, and gathers that reconnect paths (inkle, documentation reviewed December 2026). Use those concepts to write each scene with explicit inputs and outputs. A gather can lead to common plot text after branches set different state. Use conditional lines to reflect that difference later. ChoiceScript supports authoring options and tracking state in much the same design role, with its own syntax and testing tools (Choice of Games, documentation reviewed December 2026).

Before reconnection, inspect the variables the incoming branches can leave behind. Write a shared fact all paths guarantee and condition each line that assumes anything else. If several optional callbacks compete for the same dialogue slot, pick a priority based on current stakes and recency. Reserve a place to acknowledge major promises that lose that priority contest.

### Prototype the presentation and the feedback

For binary input, write the meaning of each action and keep enough context visible to read what the response commits to. A compact action works when the dilemma is readable without a paragraph per option. Use additional input methods for players who cannot swipe. Check whether the player can distinguish declining an offer from opposing the person who made it.

For a voice attached to a skill, write how it notices clues, which inferences it tends to make, where it misreads, and when its advice conflicts with another voice. Give the player context to decide whether to listen. Keep the important facts available in the interface or dialogue record if a voice reveals them only once.

### Test combinations and players' interpretations

- Write fixtures for a default route, each rare state, contradictory obligations, and missed prerequisites. Trace the expected path and preserve failing combinations for retests.
- Use reachability checks and automated traversal to find dead ends, invalid variables, unavailable options, and unreachable content. Choice of Games documents Quicktest and Randomtest as complementary tools for its format (documentation reviewed December 2026).
- Test save and resume at choices and reconnect points. Check for expired events that still fire, memories attached to the wrong actors, and delayed consequences that can occur twice.
- Test short localized labels against actions. A choice can overpromise because a translation or accessibility label changes its implied meaning.
- Observe players on a blind run and ask after the decision what they thought they had chosen and which later events they attribute to it. When they replay, ask what they expected could change. Use discrepancies to improve wording, callbacks, or the underlying effect.

## Worked example

In a hypothetical cozy farming and crafting game, a bridge is closed after a storm. A carpenter asks the player to lend a reserve of timber to the village or keep it for their own greenhouse. The player knows who needs the bridge and what delaying the greenhouse costs. The village will begin a repair effort either way, so the option text promises a contribution rather than control of whether the bridge reopens.

Immediately show who received the lumber and which project now lacks it. Store whether the player contributed and whether the carpenter saw or heard about it. At a shared reopening scene, the person who received help remembers the contribution. If the player kept the lumber, another villager explains how the town found it elsewhere. The greenhouse schedule still reflects the resource choice. Each path gives the player a later opportunity that follows from the commitment.

Write a scene fixture for each choice and another in which the player has allied with the carpenter but never received the request. That route needs a neutral greeting. After testing, ask players to explain which outcomes followed their timber decision. If they believe the village could never repair the bridge without them, rewrite the setup or make the repair genuinely dependent on the gift.

## Evidence and limits

These are authoring patterns and practitioner accounts. The cited GDC talk describes Telltale's character-centered goals. The ink and ChoiceScript documentation documents behavior and testing tools. ZA/UM's writers describe the coordination and playtest effort behind responsive dialogue. Together they suggest what to prototype and what to budget. Player observations are needed to determine which consequences an audience notices and values.

The amount of unique content is an incomplete measure of agency. Measure whether players can identify intentions, act on the information the game shares, and connect selected decisions to outcomes. Automated traversal can expose invalid paths. Human readers still need to judge whether each valid path makes emotional and factual sense.

## Common mistakes

- Promise a far-reaching consequence with dramatic choice wording and implement only a generic acknowledgment.
- Track a state change without any downstream reader.
- Add a unique branch for every declared preference and leave common scenes thinly tested.
- Reconnect scenes while allowing contradictory knowledge or absent characters to slip into shared dialogue.
- Give players voice-heavy or timed choices without readable controls, captions, or an opportunity to review information.

## When not to use it

- Use authored scenes when a fixed point of view and sequence are central to the experience and there is no meaningful action for the player at a scene.
- Use systemic simulation when the sought variation is a consequence of rules operating across many actors and authoring every combination would be impractical.
- Avoid timed or binary choice as the default when deliberation or accessibility requires a richer composition of options.

## Related

- [Narrative design](../craft/04-narrative-design.md) — connect embedded story, emergence, and mechanics.
- [Interesting choices](../foundations/06-interesting-choices.md) — test the trade-off and the information available.
- [UX and accessibility](../craft/05-ux-and-accessibility.md) — present dialogue choices reliably across inputs.
- [Reigns](../../../gallery/games/12-reigns.md) — study how binary input interacts with state across decisions.
- [Puzzle design](03-puzzle.md#set-how-many-puzzles-are-open) — see which facts are guaranteed when puzzles can be solved in any order.

## Sources

- inkle, [*So what is 80 Days?*](https://www.inklestudios.com/2014/04/15/so-what-is-eighty-days) (2014) — developer account of route structure and varied encounters.
- inkle, [*Writing with ink*](https://github.com/inkle/ink/blob/master/Documentation/WritingWithInk.md) (live documentation, reviewed December 2026) — choices, diverts, gathers, and conditional state.
- Dan Fabulich, [*5 Rules for Writing Interesting Choices in Multiple-Choice Games*](https://www.choiceofgames.com/2010/03/5-rules-for-writing-interesting-choices-in-multiple-choice-games/) (Choice of Games, 2010) — downstream state and expressive options.
- Choice of Games, [*Testing ChoiceScript Games Automatically*](https://www.choiceofgames.com/make-your-own-games/testing-choicescript-games-automatically/) (live documentation, reviewed December 2026) — Quicktest, Randomtest, and their limits.
- Jake Rodkin and Sean Vanaman, [*Saving Doug: Empathy, Character, and Choice in The Walking Dead*](https://gdcvault.com/play/1017807/Saving-Doug-Empathy-Character-and) (GDC, 2013) — developer account of character-centered choice.
- Nerial and Devolver Digital, [*Reigns*](https://store.steampowered.com/app/474750/Reigns/) (2016), Steam — binary swipe and faction balance.
- Helen Hindpere and Cash DeCuir, [*Disco Elysium*](https://www.articy.com/en/showcase/disco-elysium/) (Articy interview on *The Final Cut*, 2021) — primary developer account of voice, skills, and writing for reactivity.
