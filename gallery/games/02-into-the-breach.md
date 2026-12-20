# Into the Breach

**Reviewed:** 2026-12-20 · **Kind:** game · **Category:** turn-based tactics roguelite

> Into the Breach asks players to save buildings by predicting and reshaping the next enemy turn. It shows how
> a small board and visible threats can support hard trade-offs while keeping their outcomes explainable.

## Snapshot

Subset Games launched the premium single-player game on PC in 2018, according to its Steam listing. It suits
players who enjoy spatial planning, short tactical encounters, and replaying with different mech squads.
The campaign varies mission conditions on handcrafted maps, as the developers described in a 2018 Game
Developer interview.

## Design moves

**Reveal the pending attack.** Enemies commit to their attacks before the player acts. The player can inspect
targets and attack types, then use positioning, displacement, or damage to alter the outcome. The postmortem
describes combat without hit-or-miss rolls, with Grid Defense as a chance for buildings to resist damage.
Later missions and enemy moves still introduce
[uncertainty](../../topics/game-design/systems/05-randomness-and-uncertainty.md).

**Make the board fit on one screen.** The 8-by-8 grid Davis describes in the 2018 Game Developer interview
keeps attack paths, threatened structures, and displacement destinations in view. In his GDC postmortem,
Davis describes restricting attack geometry so the interface could communicate types and targets clearly. This is a joint
[level design](../../topics/game-design/craft/01-level-design.md) and
[UX](../../topics/game-design/craft/05-ux-and-accessibility.md) constraint.

**Give displacement defensive value.** A mech can push a threat away from a building, redirect a blow into
another enemy, or put the player in a worse position on the following turn. The mission clock rewards surviving
the encounter. Spending an action to protect a structure can therefore be more valuable than getting a kill.
These [interesting choices](../../topics/game-design/foundations/06-interesting-choices.md) follow from the
objectives as much as from the weapons.

**Let local losses matter to the campaign.** Losing a civilian building can deplete the shared Power Grid, whose
remaining charge carries into later missions. Give the player enough information to choose the trade and
enough room to recover.
A loss that the player can explain can become part of a run's story.

## What worked

In his 2019 GDC postmortem, Subset co-founder Matthew Davis reports that the team found short defensive battles
and enemy manipulation promising during development. The slides trace a sequence from telegraphed attacks to
defensive objectives, a turn limit, and a shared failure condition. This is evidence from the developers'
iterations on the same game.

The release illustrates how limited actions create depth when the board shares targets and consequences.
A single push can change which building survives, which unit takes damage, and which escape route remains.
The value comes from interactions a player can read in the current state.

## What backfired or drew criticism

Davis's 2019 slides describe scrapped strategy prototypes in which chasing enemies was dull or players had
little reason to care about cities. Research and other campaign features added complexity while contributing
little to the tactical choices. The released campaign's island structure gave clearer rewards and stakes.

The same postmortem reports that putting randomness into a deterministic power-grid design annoyed players.
It also describes a difficulty cliff where an overly constrained turn starts to feel unsolvable. Those are
internal playtest observations. Test several distinct positions before treating a difficulty change as sound.

## Lessons to transfer

- **Games:** Prototype on a board that fits the player's field of view. Ask testers to point to every threat and
  predict attacks after a move. Fix the preview before adding more weapon types.
- **Games:** Author a scenario where control, damage, and sacrificing an objective are all plausible. Observe
  whether players can explain the cost they accepted. Use the
  [playtest guidance](../../topics/game-design/craft/06-playtesting-and-metrics.md) to diagnose unreadable losses.
- **Apps:** A finance review queue can preview which dependent invoices, owners, or deadlines an action affects.
  Show committed effects directly and label downstream effects whose outcome depends on another person.
- **Transfer limit:** Games built around bluffing need private information. Reveal the rules of the interaction
  and reserve concealed information for decisions where inference is the intended skill.

## Sources

- Subset Games, [Into the Breach Steam listing](https://store.steampowered.com/app/590380/Into_the_Breach/) (2018 release) — platforms, core objectives, and telegraphed attacks.
- Matthew Davis, [Into the Breach Design Postmortem, GDC](https://www.gdcvault.com/play/1025772/) (2019) — designer's account of development and balance.
- Matthew Davis, [Design postmortem slides](https://media.gdcvault.com/gdc2019/presentations/Into%20the%20Breach%20Postmortem%20Final.pdf) (2019) — deterministic turns, interface constraints, and iterations.
- Alex Wiltshire, [Game Developer interview with Subset Games](https://www.gamedeveloper.com/design/reimagining-failure-in-strategy-game-design-in-i-into-the-breach-i-) (2018) — developer testimony on board dimensions, mission variation, and the Power Grid.
