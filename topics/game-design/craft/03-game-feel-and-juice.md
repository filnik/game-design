# Game feel and juice

**Reviewed:** 2026-12-20 · **Applies to:** both · **Level:** practice

> Game feel is the experience of controlling and interacting with a game, shaped by how the system reacts and
> how it presents that reaction. Juice is expressive feedback layered onto an interaction.
> Tune the response to the action and the result the player needs to perceive, then test how it holds up in repeated play.

## The idea

Steve Swink's *Game Feel* (first edition released in 2008, copyright 2009) examines the sensation produced
by real-time control, simulated space, and polish. Input and motion parameters already contribute to the feel.
Changing acceleration, input buffering, or collision response changes what the player can do. Changing a
sound or animation can change what that action communicates.

Martin Jonasson and Petri Purho's *Juice It or Lose It* (2012) uses a simple brick-breaking game to demonstrate
what happens when feedback is layered onto an existing action. In *The Art of Screenshake* (INDIGO Classes,
2013), Jan Willem Nijman uses a small action-game demonstration to show how details such as recoil, impact,
and camera response change the perceived force of an interaction. Both are practitioner demonstrations.

A turn-based game often gives more weight to the links between choosing, committing, and reading the result.
A strong cue can emphasize a decisive event. A fast, predictable cadence matters for actions that repeat
across a whole turn. In *Microinteractions* (2013), Dan Saffer describes a focused interaction through its
trigger, rules, feedback, and loops and modes. This structure helps specify what will occur after repeated
use or when an action fails.

## How to apply it

### Diagnose before adding effects

1. **Name what should feel different.** Specify the player action and the intended sensation or information.
   For a heavy strike, ask how the player will tell a hit from a block. For a save button, ask how the user
   knows the change is safely stored.
2. **Trace the raw response.** Check input timing, acceptance and rejection, control while an animation is
   running, and the moment state actually changes. Inspect the base interaction with effects reduced.
   Fix unclear targeting, misregistered gestures, or uncertain outcomes at the source.
3. **Map the action in time.** Preview the result where possible, acknowledge input immediately, emphasize
   the moment of contact or confirmation, then let the interface settle. Name what a person can interrupt
   and what the system must finish or recover after interruption.
4. **Give effects a hierarchy.** Prioritize success, failure, and urgent state changes. Use overlapping sound,
   motion, and haptics only when the combination helps communicate. Provide equivalent cues when a channel
   is unavailable or disabled.
5. **Compare variants in actual use.** Try a quiet baseline and stronger alternatives with the same rules.
   Observe whether players identify the outcome, whether repeated cues become tiring, and whether they
   can make the next decision in time. Test reduced motion, muted audio, low frame rates, and rapid input.

### Choose techniques by what they communicate

| Technique | Useful application | What to check |
| --- | --- | --- |
| Anticipation | A brief preparatory pose, change in silhouette, or sound signals what is about to happen. An enemy wind-up can give a player time to react. | A wind-up on the player's own action affects input feel and possibly balance. Acknowledge the input promptly and make any commitment clear. |
| Hit-stop | Briefly hold visible motion at contact to give the impact a distinct beat. Strong or decisive hits can earn a more prominent beat. | Decide which animations, clocks, and inputs are affected. In networked play, keep a cosmetic pause local when feasible so the shared simulation can advance on schedule. |
| Easing | Change motion speed across an animation. A quick start and gentle settle can make a panel track intent while keeping the result readable. | A slow start can feel like input lag. Check reversal, cancellation, and what happens when the user gives another command before the first animation ends. |
| Camera shake, sound, and haptics | Give exceptional events a distinct signature. On a static screen, localized movement or a brief sound may carry the same information. | Limit simultaneous effects, expose motion and intensity controls where relevant, and keep the outcome legible with those effects reduced or off. |
| Persistent state change | Update the health, inventory, board, or saved status so the result remains available after the moment passes. | Ensure previews, event text, and final state agree. People can miss even a well-timed transient cue. |

In a turn-based game, prioritize turn ownership, the selected target, action resolution, and the decision
that follows. Let players accelerate or skip repeated sequences when they can still inspect the result.
Preserve causality in a combat log or equivalent summary when resolving a batch of effects.

In a game menu or an app, give hover, focus, selection, pending, success, and error states distinct feedback.
For a network request, confirmation belongs to the confirmed result. A pending state can acknowledge the action
while a retry or undo gives the user a meaningful recovery path.

**Produce** a feedback specification for the most important actions. Record the triggering state, cues and
their timing, priority, interruption behavior, and equivalent cues under accessibility settings. Across a whole
encounter, assign priority from the next decision and its deadline. Specify which visual layers stay legible,
which sounds can attenuate or drop, and when normal presentation resumes. Review every cosmetic against the same
specification.

## Worked example

**Hypothetical roguelite deckbuilder for PC and mobile.** Selecting a card highlights legal targets and shows
the predicted damage. Committing the card acknowledges input and locks the resolved action while the effect
plays. An ordinary hit gives the target a brief flinch and visible health change. A finishing blow can earn a
more emphatic impact beat followed by removal from the board. In fast mode, the animation can resolve
immediately while the damage, block, and defeated unit remain readable in the board state and combat log.

Use a turn where a finishing hit triggers a reward flourish just as surviving enemies reveal their next actions.
Repeat the brief across the preview, resolution, and next player choice.

| Priority | On the board | In the mix |
| --- | --- | --- |
| Threats the next choice can avert | Keep each enemy's identifying silhouette and wind-up across skins. Draw persistent source, target, and action-order markers above particles. Use shape and text so order survives reduced motion and muted audio. | Play a distinct warning at reveal. When warnings overlap, cue the one that resolves first and retain both on the board. Lower music and reward sounds until the warning clears. |
| Action and outcome | Keep the selected target, health change, and block result visible through hit effects and animation skips. Record the sequence in the combat log. | Keep an impact cue short and lower it under the warning. Restore the normal mix for the next quiet selection. |
| Atmosphere and cosmetics | Keep the reward flourish behind the board markers and cut it when it would obscure a unit. | Let music change with encounter state. Fade in a victory accent once further threats have cleared. |

Replay that turn with simultaneous threats, the largest effect chain, and the smallest supported view. Compare
the base and an alternate skin at normal speed and with fast mode, reduced motion, and muted sound. Before the
next card is committed, ask players which enemy acts first, who each enemy threatens, and what the last card
changed. Replay with music and effects loud to check the warning remains identifiable. If a cue fails, adjust
the occluding layer or competing sound and replay the same turn.

**Hypothetical B2B expense-reporting tool used by finance teams.** Submitting an expense puts the form into a
visible pending state and guards against duplicate submissions. Confirmation updates the row to submitted
and provides a status message assistive technology can announce. A recoverable error keeps the form input and
offers a retry. The frequent action gets a lightweight acknowledgment and a durable status users can verify
later.

## Evidence and limits

Swink and Saffer offer design frameworks for different types of interaction. The talks show changes to
specific prototypes. Hicks and colleagues (2018) derive a framework from a survey of 17 game developers and
refine it by applying it to two commercial games. Their work helps identify candidate qualities to test.
Evaluating an individual embellishment calls for a comparison in the intended game.
Riot's clarity article and the *Overwatch* sound team's GDC session are practitioner accounts of prioritizing
gameplay cues. Use them to draft a hierarchy, then test that hierarchy in the target encounter.

Look for trade-offs between emphasis and clarity, especially with high repetition or overlapping effects.
A polished response can make an action easier to understand while leaving issues with the underlying decision
or control scheme untouched. Test the specific effect on the target device and with the intended audience.

## Common mistakes

- Masking input lag, unpredictable movement, or a missed state update with a bigger animation.
- Reusing the same loud or bright cue for routine and exceptional outcomes.
- Tying game-state changes to cosmetic animation completion, creating failures when someone skips or interrupts it.
- Keeping essential information in audio, motion, or haptics alone.
- Judging effects from a highlight clip without experiencing a full session of repeated use.

## When not to use it

- Keep feedback low-key for frequent, sensitive, or time-critical tasks where a flourish draws attention away from the work.
- Defer visual polish when the unresolved question is whether a rule produces interesting choices.
- Disable or replace intense motion, flash, or sound when it interferes with access or comfort.

## Related

- [UX and accessibility](05-ux-and-accessibility.md) for perceivable, adjustable feedback.
- [Core loops](../systems/01-core-loops.md) for deciding which repeated actions deserve feedback.
- [Playtesting and metrics](06-playtesting-and-metrics.md) for verifying cause and effect in actual play.
- [Gamification elements catalog](../../gamification/07-gamification-elements-catalog.md) for separating task feedback from added reward mechanics.
- [Action, platforming, and shooters](../genres/06-action-platforming-and-shooters.md) — test control, camera,
  attack windows, and layout in the same encounter.

## Sources

- Steve Swink, *Game Feel: A Game Designer's Guide to Virtual Sensation* (1st ed., released 2008, copyright 2009), Morgan Kaufmann — real-time control, simulated space, and polish.
- Martin Jonasson and Petri Purho, [*Juice It or Lose It*](https://www.youtube.com/watch?v=Fy0aCDmgnxg) (speaker's recording, 2012) — layering feedback on a brick-breaking prototype. [GDC Europe session](https://gdcvault.com/play/1016789/Juice-It-or-Lose).
- Jan Willem Nijman, [*The Art of Screenshake*](https://www.youtube.com/watch?v=AJdEqssNZ-U) (INDIGO Classes, 2013) — demonstration of timing, recoil, and audiovisual impact.
- Dan Saffer, [*Microinteractions: Designing with Details*](https://www.oreilly.com/library/view/microinteractions/9781449342760/) (1st ed., O'Reilly Media, 2013) — trigger, rules, feedback, and loops and modes.
- Kieran Hicks, Patrick Dickinson, Jussi Holopainen, and Kathrin Gerling, [*Good Game Feel: An Empirically Grounded Framework for Juicy Design*](https://dl.digra.org/index.php/dl/article/view/936/) (DiGRA, 2018, DOI 10.26503/dl.v2018i1.936) — empirical characterization of juicy design.
- Riot Games, [*Clarity in League*](https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/) (2021) — cue hierarchy, character silhouettes, and readability across skins.
- Scott Lawlor and Tomas Neumann, [*Overwatch – The Elusive Goal: Play by Sound*](https://www.gdcvault.com/play/1023010) (GDC, 2016, session overview) — practitioner account of coordinating music, sound effects, and dialogue around gameplay cues.
