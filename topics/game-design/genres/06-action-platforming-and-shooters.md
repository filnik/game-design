# Action, platforming, and shooters

**Reviewed:** 2026-12-20 · **Applies to:** games · **Level:** practice

> An action encounter asks the player to read a situation, commit to a move, and recover in time to act again.
> Prototype the controls, camera, enemy timing, and space together in a short encounter. A failure is useful
> when the player can see what happened and has a credible response to try next.

## The idea

Scott Rogers treats character, camera, and controls as linked design problems in *Level Up!* (second edition,
2014), alongside level and enemy design. Steve Swink's *Game Feel* (2008) explains how immediate control,
simulated space, and feedback shape the sensation of play. A jump or an aimed shot can feel consistent in a
test room and fail in context because the player sees the landing or target too late.

Start with the skill the encounter should ask for. A platforming room can test judging arcs and landing windows.
A shooter encounter can test aiming while moving between positions. A melee encounter can test spacing, reading
an attack, and judging how long it is safe to respond. They share a commitment and recovery cycle. The useful
space, sightlines, and controls follow from the skill the designer wants to exercise.

## How to apply it

### Establish the movement and collision envelope

Write the intended action and what should make it hard. Build a graybox with a floor, ledges or obstacles, and an
immediate reset. Tune acceleration, braking, turning, and control during committed actions. For jumps, distinguish
standing and running starts, short and full jumps, air steering, and the time before movement is available again.
For shooters or close-range action, test strafing, dodging, and changes to movement while aiming or attacking.
Record the comfortable range as well as the longest possible move under ideal conditions.

Draw collision shapes over the avatar, terrain, and hazards. Test edge landings, low ceilings, steps and corners,
moving surfaces, and brief contacts at full speed. Define which surface counts as grounded and which inputs
can queue during recovery. Thorson's *Celeste & Forgiveness* describes coyote time, jump buffering, and corner
correction as techniques used in that game. Tune each allowance against near misses and unintended actions.
Verify that an automatic correction cannot move the player into a hazard they were trying to avoid.

### Frame the decision and verify aiming

- For side-view platforming, mark the last point where the player can still change course. From that position,
  check whether the intended landing, its motion, and the approaching hazard are visible. Test starts in both
  directions, upward and downward travel, and reversals that could make camera lead or smoothing disorienting.
- For first- or third-person aiming, test tracking a moving target, turning to acquire a new one, and aiming
  near an obstacle while moving. Check that the aim indicator communicates expected impact, including spread,
  travel time, or obstruction where relevant. In a third-person view, test the camera and shot origin
  separately at corners.
- Make short-range control and long turns usable on each supported input. Try sensitivity and dead-zone settings
  where they apply. If the reach or accuracy of a shot changes during movement or repeated use, make the change
  visible at the point of aim. Test any aim assist when targets overlap or cross, including attempts to switch targets.
- Recheck visibility at the supported screen sizes and camera settings, with effects reduced and with sound
  muted. A danger that starts outside the frame needs a cue and enough time for a feasible response or a rule
  that keeps it from attacking yet. Keep the relevant action readable without relying on color alone.

### Give each enemy a role, a warning, and a response

Specify for each attack when the warning becomes legible, when the attack commits and can hit, and when the
enemy or hazard recovers. Record what the player can do at each point, including whether movement, interruption,
evasion, or a counterattack is viable. Begin with distinct jobs and combine them only after players can read each
one alone. A moving hazard can fill the same design role as an enemy in a platforming room.

| Role | Pressure it introduces | Response to verify in the room |
|---|---|---|
| Pursuer | Makes staying still costly. | Read the approach, move into open space, and act during the pursuer's recovery. |
| Ranged threat | Makes a particular path or position unsafe during a readable interval. | See where the attack will apply and reach a safe position in time. |
| Guard | Makes a frontal attack ineffective until the situation changes. | See the brief opening, interrupt the guard, or reach a different angle. |

Place an enemy where its warning is visible and the geometry supports its intended counterplay. Test simultaneous
attacks from plausible player positions. Delay or disallow an attack if the combined windows remove every intended
response. Check whether a player can exploit one position indefinitely when the encounter is supposed to reward
movement. Loudy and Campbell's GDC talk on *DOOM* (2018) describes one approach that makes obtaining resources
from enemies part of the reason to advance. Borrow the link between incentives and movement when it fits the fantasy.

### Build a representative room and diagnose failures

Use an entry with room to read the situation, an isolated move, and a short combination that forces a choice.
Thorson's *Designing Celeste* talk (GDC, 2017) describes designing individual stages and assembling the area maps
around them. For the prototype, annotate where the player commits, which route provides a recovery window, and
where control returns after failure. In a shooter, draw lines of sight from the entrance and alternative positions.
Give the player a way to leave the starting position or recover after a missed shot or an exhausted resource.

Set the checkpoint around the decision being learned. Record what position, enemy states, resources, and camera
orientation reset. Compare time from failure to regaining control with time spent replaying the solved approach.
Save an input and state trace for confusing failures. Observe blind first attempts and retries, then ask what the
player saw and would do next. Change the control, framing, encounter cue, or geometry that explains the failure
and replay the same situation before increasing the encounter's intensity.

### Set difficulty modes and targeted assists

A difficulty mode sets the overall challenge. Name the experience each mode offers. For a forgiving mode, try
fewer simultaneous threats and more room to recover. For a demanding mode, combine familiar threats or narrow
the opportunity for a counterattack while retaining consistent cues. A targeted assist changes a specific
barrier. Try slower action for reaction time, wider input windows for timing, aim assistance for tracking, or a reduced failure cost for
repeated execution. Let players discover assistance before getting stuck, preview what each setting changes, and
change it at a safe point. Use [UX and accessibility](../craft/05-ux-and-accessibility.md) for broader input and presentation review.

Test the default, each supported mode, and combinations of assists against the same room and its hardest required
variant. Verify that cues still align with danger, checkpoints preserve chosen settings, and altered motion or
timing leaves a viable path. Supergiant's *Hades* update (2019) documents God Mode, which improves damage
resistance after deaths, and the more demanding Hell Mode. Use the gallery cases to compare how a repeated run
and a short room expose different barriers.

## Worked example

In a hypothetical cozy farming and crafting game, prototype a short workshop challenge in two variants. In the
platforming room, the player crosses mobile trays to reach a seed cabinet. Let them practice boarding at floor
level. Then place a stamping arm over the route to a raised tray. Its lift signals an opening. Frame the arm
and landing before takeoff. Test a standing jump and a running jump, an attempted late jump, and a checkpoint
on the approach side. Offer slower tray motion with the stamp warning and timing still aligned.

In the shooter variant, the player tags moving practice targets with a toy seed launcher. A sweeping foam sprayer
briefly closes the direct route, while a rotating shield makes a target readable and hittable from a side position.
Give the player space to preview the sweep and a second position to aim from. Test whether a miss came from
tracking, a blocked shot, or a warning outside the frame. Retest with sensitivity changes and optional aim
assistance. Keep the workshop reward available through an ordinary crafting task.

## Evidence and limits

The books offer design frameworks. Thorson, id Software, and Supergiant document practitioner decisions and
implemented options. They support hypotheses about readable execution and recovery. Room geometry, input devices,
and player experience determine which settings work in a new game. Compare first attempts and repeated attempts.
A clear rate alone cannot distinguish readable difficulty from repetition or an accidental shortcut.

## Common mistakes

- Place a mandatory jump at the limit of ideal movement before testing ordinary approaches.
- Make an attack legible in isolation and hide its warning behind the camera or other effects in the encounter.
- Increase enemy health when the intended change is a more demanding choice or timing window.
- Put retries before a long solved approach or refill resources in a way that changes the lesson on each retry.

## When not to use it

- Use [puzzle design](03-puzzle.md) when inference is the main skill and execution would obstruct it.
- Use [social systems and multiplayer](../systems/07-social-and-multiplayer.md) when competitive rules, shared
  fairness, or network play determine which controls and encounter assumptions are viable.

## Related

- [Game feel and juice](../craft/03-game-feel-and-juice.md) — tune the response and make key cues legible.
- [Level design](../craft/01-level-design.md) — lock metrics, block out rooms, and [draw players out of the doorway](../craft/01-level-design.md#draw-players-out-of-the-doorway).
- [Opponent AI design](../systems/06-opponent-ai-design.md) — define what enemies observe and how they signal intent.
- [Progression and pacing](../systems/02-progression-and-pacing.md) — schedule recovery and skill demands across encounters.
- [Celeste](../../../gallery/games/08-celeste.md) — examine retries, optional precision, and specific assists.
- [Hades](../../../gallery/games/07-hades.md) — examine recovery and assistance in a repeated action run.

## Sources

- Scott Rogers, [*Level Up! The Guide to Great Video Game Design*](https://www.oreilly.com/library/view/level-up-the/9781118877197/) (second edition, 2014), Wiley — practitioner treatment of character, camera, controls, levels, and enemies.
- Steve Swink, [*Game Feel: A Game Designer's Guide to Virtual Sensation*](https://www.sciencedirect.com/book/monograph/9780123743282/game-feel) (first edition, released 2008, copyright 2009), Morgan Kaufmann — control, space, and feedback.
- Maddy Thorson, [*Designing Celeste*](https://gdcvault.com/play/1024307/) (GDC, 2017) — practitioner account of stages and area layout.
- Maddy Thorson, [*Celeste & Forgiveness*](https://maddymakesgames.com/articles/celeste_and_forgiveness/index.html) (undated, reviewed December 2026) — developer account of movement allowances.
- Kurt Loudy and Jake Campbell, [*Embracing Push Forward Combat in DOOM*](https://www.gdcvault.com/play/1024940/Embracing-Push-Forward-Combat-in) (GDC, 2018) — practitioner account of encounters that encourage forward movement.
- Supergiant Games, [*Hades: The Welcome to Hell Update Patch Notes*](https://www.supergiantgames.com/blog/hades-welcome-to-hell-update-patch-notes/) (2019) — developer documentation of God Mode and Hell Mode.
