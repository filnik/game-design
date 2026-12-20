# UX and accessibility

**Reviewed:** 2026-12-20 · **Applies to:** both · **Level:** practice

> Use UX design to make a task or game system understandable, operable, and recoverable.
> Accessibility work asks which people would still encounter barriers on the complete path, including settings,
> play, and recovery. Keep intentional difficulty in the decisions or skills the experience is built around.

## The idea

Celia Hodent's *The Gamer's Brain* (2017) describes two complementary concerns in game UX. **Usability** is
how readily people understand and operate the game. **Engage-ability** concerns the conditions that support
engagement, including motivation, emotion, and game flow. A system can be usable and still give players few
reasons to care about its outcomes.

Perception depends on the salience and discriminability of cues. Attention can be occupied by an immediate
task, so a message shown during a demanding action may be missed. Memory has limits, especially when people
must keep several unfamiliar rules in mind while deciding. Put relevant information near the decision, keep
its presentation consistent, and let players retrieve it when they need it.

| Usability pillar in Hodent's framework (2017) | Review question |
| --- | --- |
| Signs and feedback | Can a player see an available action and tell that it took effect? |
| Clarity | Does the cue convey a specific meaning under realistic play conditions? |
| Form follows function | Do the shape, name, or behavior of a control suggest what it does? |
| Consistency | Do related controls, states, and rules behave in familiar ways across the game? |
| Minimum workload | Can players inspect and execute the intended action with manageable physical and mental effort? |
| Error prevention and recovery | Can players see the consequences before committing and recover when possible? |
| Flexibility | Can players adapt controls and presentation to their needs? |

## How to apply it

1. **Define the critical journey.** Include launch, setup, how to start, core decisions, failure, pause,
   save, resume, and completion. For each step, list what people need to perceive, understand, and do.
2. **Set a clear information hierarchy.** Keep time-critical status and the current objective findable.
   Show decision-specific details when the player selects the relevant unit or item. Move reference material
   to an inspectable panel and preserve access to it while deciding.
3. **Prototype the smallest supported view.** Check actual devices, orientation, text scaling, safe
   areas, and hand positions. Keep selected objects and important map information visible when a panel
   opens. Test longer localized labels and large text before locking the layout.
4. **Give essential actions equivalent input and output paths.** Pair color with text, shape, or position.
   Caption meaningful speech and sound cues. Offer remapping, alternatives to sustained or rapid input
   where useful, and reduced motion or adjustable intensity without losing state information.
5. **Make settings available early.** Provide a route to access settings before the first timed interaction.
   Expose accessible defaults and let people adjust individual options. Check that controls, prompts,
   settings, and save data all respect those choices.
6. **Test full tasks with disabled players.** Recruit across relevant access needs and configurations.
   Observe first-use setup and a full task on participants' chosen equipment where feasible. Record the
   barrier, relevant settings, its impact on progress, and the verification step for a fix.

### HUD and touch targets

The heads-up display (HUD) should support the next decision at a glance. A turn-based strategy game might
keep turn ownership and an unresolved threat visible, show terrain and attack details for the selected unit,
and put historical context in a reference panel. Maintain focus when a panel expands, closes, or returns
from an interrupted interaction. Show the difference between selecting, inspecting, and committing an action.

As of December 2026, the platform recommendations below refer to the **interactive area**, including hit
padding where supported. The visible icon can be smaller. Check spacing and overlapping expanded hit areas
on the device.

| Platform guidance | Recommended sizing |
| --- | --- |
| Apple Human Interface Guidelines, Accessibility (reviewed December 2026) | Aim for the default iOS and iPadOS control size of 44 × 44 pt. |
| Google Android Developers, Material accessibility defaults (reviewed December 2026) | Use at least 48 × 48 dp for touch targets. |

### Choose a review reference

- **Game Accessibility Guidelines** organizes practical recommendations into basic, intermediate, and advanced
  guidance. Use it at concept and prototype time to identify avoidable barriers and budget them into the build.
- **Xbox Accessibility Guidelines** gives criteria and examples for evaluating game features, including
  input, text, navigation, and motion. Use the relevant criteria to turn a fix into a testable requirement.
- **AbleGamers' Accessible Player Experiences (APX)** offers design patterns for access to the game and its
  intended challenges. Use the patterns to generate options, then test them with players affected by the barriers.

**Produce** a HUD hierarchy and an accessibility test sheet. Each row should link a task and barrier to the
supported equivalent path, the relevant setting, and a way to verify that progress remains possible.

## Worked example

**Hypothetical turn-based historical strategy game for mobile.** At the smallest layout, keep the current
turn, the selected unit, and a clear end-turn action visible. Tapping a unit reveals route cost and supply
status in an inspectable panel, with more detailed terrain rules available on demand. Route overlays use a
pattern as well as color, and a list lets players inspect and select destinations through named controls.

An open move preview should return focus to the selected unit when closed. A lost supply line shows a lasting
status and an optional cue, so users can inspect what happened after the effect. The game prevents a stray
tap from ending a turn with pending orders by showing the consequence and offering an explicit confirmation.

Test a player path from launch through finishing a turn with large text, reduced motion, and the intended
assistive input. Tap around the edges of enlarged targets and verify that each activates its intended action.
With animation reduced, check that changes in unit position, route, and supply remain visible.

## Evidence and limits

Hodent's book is a practitioner synthesis of cognitive science and game UX. The guidelines are access
references. They help teams form requirements and test cases. The ability to complete a task depends on
the actual interactions, combinations of settings, and players' circumstances.

Naughty Dog documented launch accessibility in *The Last of Us Part II* in 2020, including vision, hearing,
and motor presets, text-to-speech, navigation assistance, and changing repeated presses to holds. Xbox
documented *Forza Motorsport* in 2023 with screen narration, one-touch driving, and Blind Driving Assists
that provide supplemental track cues. These publisher accounts establish what the teams shipped. Verify
whether an adaptation improves access by testing the tasks and settings that matter to the intended players.

## Common mistakes

- Treating a bare minimum target size as proof that controls work for people with limited dexterity.
- Teaching an input before the player can change it, or leaving prompts on the default binding after remapping.
- Compressing a desktop HUD onto a phone and putting essential text behind a tiny target.
- Providing a color-blind preset while leaving crucial states distinguishable only by color.
- Testing individual settings while missing a blocked save, menu, or gameplay path when settings are combined.

## When not to use it

- Avoid a dense permanent HUD when focused, persistent task cues and an inspectable reference will suffice.
- Skip decorative motion on repeated controls if it slows decisions or makes a state harder to read.
- Scale the audit to the product. A small project can begin with its critical path and the barriers most likely to block it.

## Related

- [Onboarding and tutorials](02-onboarding-and-tutorials.md) for early settings and independent learning.
- [Game feel and juice](03-game-feel-and-juice.md) for feedback when motion, sound, or haptics are reduced.
- [Playtesting and metrics](06-playtesting-and-metrics.md) for observing whether an interface supports the task.
- [Flow and challenge](../../psychology/02-flow-and-challenge.md) for choosing where the game should demand skill.

## Sources

- Celia Hodent, *The Gamer's Brain: How Neuroscience and UX Can Impact Video Game Design* (1st ed., 2017), CRC Press — cognitive principles, usability pillars, and engage-ability.
- Apple, [*Accessibility*](https://developer.apple.com/design/human-interface-guidelines/accessibility) (Human Interface Guidelines, reviewed December 2026) — default iOS and iPadOS control sizes.
- Google, [*Accessibility Defaults in Compose*](https://developer.android.com/develop/ui/compose/accessibility/api-defaults) (Android Developers, reviewed December 2026) — Material components and minimum touch target behavior.
- Game Accessibility Guidelines, [*Game Accessibility Guidelines*](https://gameaccessibilityguidelines.com/) (reviewed December 2026) — design guidance grouped by implementation level.
- Microsoft, [*Xbox Accessibility Guidelines*](https://learn.microsoft.com/en-us/xbox/accessibility/guidelines) (reviewed December 2026) — game accessibility criteria and examples.
- AbleGamers, [*Accessible Player Experiences*](https://accessible.games/accessible-player-experiences/) (reviewed December 2026) — design patterns for access to games and their challenges.
- Naughty Dog, [*The Last of Us Part II: Accessibility Features Detailed*](https://blog.playstation.com/2020/06/09/the-last-of-us-part-ii-accessibility-features-detailed/) (PlayStation Blog, 2020) — publisher documentation for presets and individual settings.
- Xbox, [*Xbox Continues to Champion the Gaming & Disability Community with New Accessibility Updates*](https://news.xbox.com/en-us/2023/10/17/xbox-new-accessibility-updates/) (Xbox Wire, 2023) — released *Forza Motorsport* accessibility features.
