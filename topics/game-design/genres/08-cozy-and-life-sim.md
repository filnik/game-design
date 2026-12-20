# Cozy games and life simulation

**Reviewed:** 2026-12-20 · **Applies to:** games · **Level:** practice

> Cozy design makes familiar routines, expression, and relationships inviting at a pace the player can choose.
> A life sim models how daily activities, seasons, and characters change over time. Prototype an ordinary day
> and a return after an absence to see whether the world offers opportunities the player can take up comfortably.

## The idea

Project Horseshoe's *Coziness in Games* report (2017) gives a practitioner account centered on safety, abundance,
and softness. Translate those qualities into decisions. Let the player take a break without losing their footing,
keep basic needs manageable, and use sound, motion, and presentation to support the intended mood. Different
activities can have different stakes if players can anticipate and choose them.

Agata Waszkiewicz and Martyna Bakun (2020) examine how cozy aesthetics can align with a game's rules, conflict
with them, or appear in particular situations. Life simulation supplies tools for modeling a place that changes,
such as seasonal resources, routines, and relationships. Coziness depends on how those tools feel in use. A
friendly-looking calendar can still make a player feel late every time they return.

## How to apply it

### Start with a satisfying routine and room for a different day

Write what an ordinary visit lets the player do for its own sake, such as tend a garden, make something,
or check on a neighbor. Prototype a small loop with a visible result and a natural stopping point. Put a
simple starting suggestion within reach for a newcomer. Offer a low-cost change of plan once the familiar task
is done, such as an unplanned visit, a small improvement to a room, or a pause until next time.

Mark each repeated task as essential to the experience, optional, or eligible for batching. Test an early visit
and a later save where the same routine has grown in scale. Keep the actions that still let the player choose
or enjoy making something. Batch repetitive maintenance where that frees time for the goals the player values.
Allow pause and save at a clear point and show the unfinished activity on return. Use
[progression and pacing](../systems/02-progression-and-pacing.md) to plan when tools and options arrive.

### Give time a purpose and make setbacks recoverable

Choose which clocks advance through player actions, play time, or real time. For each window, record when it
opens, what changes, how the player will know, and what they can do if they miss it. In Nintendo's *Iwata Asks*
interview for *Animal Crossing: New Leaf*, the developers describe keeping a shared real-world rhythm while
letting players adjust shop hours through ordinances. Test whether the time model fits the schedules of the
people you expect to play.

| Time scale | A way to give it meaning | Recovery to test |
|---|---|---|
| An ordinary day | Regular character whereabouts, a protected morning task, or a choice of when to finish. | Leave mid-task and return to a readable state with a useful next action. |
| A season | Rotating recipes, resources, or places to meet a neighbor. | Preview the change. Let unfinished work wait, shift to a substitute, or resume in a returning season. |
| A festival or special visit | An optional shared moment with distinct activities. | Miss the event. Give essential items or story progress another route and show when the event returns. |

Test a player who ignores the calendar, a player who plans ahead, and a player who returns just after a
transition. List lost time, lost resources, lost access, and any new obligations. Keep the costs proportionate
to the promised experience. A season can change what is worth doing today while leaving a neglected project
possible tomorrow.

### Support self-set goals and collection

Give players material and spaces they can combine in different ways. A seed journal, photo album, or display
shelf can hold a collection and suggest next steps. Let people mark a target, see where items might be found,
store progress, and display part of the collection before it is complete. Decide how seasonal entries return
or can be traded. Make the collection satisfying for someone who focuses on a favorite theme as well as a
completionist. Keep the project list light enough to leave or clear without nagging.

Set a clear default direction and give players space to act on their curiosity along the way. Adam Robinson-Yu's
*A Short Hike* postmortem (GDC, 2020) discusses building a small open world and setting expectations for how
people approach it. Test whether a player can name a goal of their own after the first visit and resume it
later from world cues or the journal. If players pursue a task only because it tops a reward list, revisit
the activity and rewards.

### Simulate a small community the player can read

Give each character a routine, a desire independent of the player, and a way to become familiar over time.
Specify what changes for weather, events, and relationship moments. Provide a clue to where characters go and
a fallback when an expected meeting is missed. Prototype a greeting, a shared activity, a reciprocal gesture,
and a response to declining an invitation. Let other characters continue with their plans on days the player
chooses to do something else.

Record which interactions the character remembers and what those memories change. Test a visit in a routine
state, a return after a long break, and a scene where an expected character is somewhere else. Give the player
consensual ways to deepen or leave a relationship and keep essential services accessible independently of
intimacy. See [narrative design](../craft/04-narrative-design.md) for conditional scenes and
[UX and accessibility](../craft/05-ux-and-accessibility.md) for schedules and prompts players can read.

### Check whether revenue or events take control of the pace

Walk through the shop and calendar from the perspective of a player who skips a season, dismisses an offer,
or spends nothing. List what becomes unavailable, which actions now take longer, and what messages appear
at a moment of loss. Check the baseline with the store disabled. If ordinary pacing relies on paid speed-ups,
revise the wait. Keep permanent paid additions clear in price and contents, and avoid using expiring collections,
streak recovery, or character guilt to drive purchases. Make prompts easy to dismiss and notifications optional.
Use [monetization and live operations](../systems/08-monetization-and-live-ops.md) and
[dark patterns](../../ethics/01-dark-patterns.md) to review the actual offer and refusal path.

## Worked example

In a hypothetical cozy farming and crafting game, a player can start the day by drying seeds and checking
the village noticeboard. The noticeboard suggests a shared seed library. One player chooses to assemble a
shelf of dye plants, while another makes labeled jars for the library and leaves the garden small. Each can
display their work in stages. The season changes available seeds, and the journal shows the next growing
window as well as an exchange where previously harvested seeds can be obtained.

A neighbor who is cataloging orchard varieties usually sorts seeds at the library and moves to the potting
shed in the rain. They can set aside a requested variety after a shared sorting activity. Declining a session
leaves the relationship intact and the player can meet them later. After a missed seed fair, the exchange
still offers an ordinary route to the varieties the player needs.

Test a mid-project stop, a change of season, and a return after the fair with no purchases and no reminders.
Check whether players can find their stored seeds, locate the neighbor, and name a next action they want to
take. If players feel they must complete the routine before doing anything else, let more work wait safely
and make the closest alternative visible on return.

## Evidence and limits

Waszkiewicz and Bakun offer an academic analysis of aesthetics and functionality. Project Horseshoe is a
practitioner framework, and the developer accounts describe choices in particular games. Evidence for
mental-health or retention effects would require separate outcome studies. In playtests, ask what players felt
free to leave unfinished and what they returned to because it mattered to them. Tolerance for time pressure and
repetition can vary across audiences.

## Common mistakes

- Turn optional routines into an expanding checklist of required chores.
- Put an essential collectible or character moment behind a window that players cannot reasonably revisit.
- Reduce relationships to a predictable exchange of gifts for progress.
- Sell relief from pressure that the same design added to an otherwise comfortable routine.

## When not to use it

- Use a broader simulation brief when scarcity, social conflict, or irreversible responsibility is central
  to the intended play. Use cozy activities for respite where they serve that design.
- Use a short authored exploration game when a daily simulation would add routine with little value.

## Related

- [Core loops](../systems/01-core-loops.md) — define a complete visit and a safe stopping point.
- [Progression and pacing](../systems/02-progression-and-pacing.md) — pace seasonal opportunities and upgrades.
- [Self-determination theory](../../psychology/01-self-determination-theory.md) — examine autonomy and relatedness.
- [Proportion matrix](../../../playbook/01-proportion-matrix.md#games) — check whether commercial mechanics fit the cozy promise.
- [Stardew Valley](../../../gallery/games/06-stardew-valley.md) — examine farming routines, seasonal pacing, and recoverable setbacks.

## Sources

- Project Horseshoe, [*Coziness in Games: An Exploration of Safety, Softness, and Satisfied Needs*](https://projecthorseshoe.com/reports/featured/ph17r3.htm) (2017) — practitioner report on voluntary rituals, character relationships, and commercial pressure.
- Agata Waszkiewicz and Martyna Bakun, [*Towards the aesthetics of cozy video games*](https://intellectdiscover.com/content/journals/10.1386/jgvw_00017_1) (2020), *Journal of Gaming & Virtual Worlds*, DOI 10.1386/jgvw_00017_1 — academic analysis of how cozy aesthetics relate to functionality.
- Nintendo, [*Iwata Asks: Animal Crossing: New Leaf — Being the Mayor*](https://iwataasks.nintendo.com/interviews/3ds/animalcrossing-newleaf/0/1/) (undated archive, reviewed December 2026) — developers on real-world time, seasons, and flexible shop hours.
- Adam Robinson-Yu, [*Crafting A Tiny Open World: A Short Hike Postmortem*](https://gdcvault.com/play/1028679/) (original talk, GDC, 2020) — practitioner account of scope and setting player expectations.
