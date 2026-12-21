# Level design

**Reviewed:** 2026-12-20 · **Applies to:** games · **Level:** practice

> Level design arranges objectives, space, and information so players can make the choices the game promises.
> Use it to plan an authored challenge, a 3D combat space, a competitive map, or the rules that generate a map.
> Prototype what players must understand and do alongside the routes they can actually take.

## The idea

In a 2012 interview about Nintendo's *Super Mario 3D Land*, director Koichi Hayashida likens a stage to
kishōtenketsu, a four-part structure used in comics: introduce one idea, develop it, surprise, conclude.

| Beat | What the space does |
| --- | --- |
| Ki, introduction | Makes a mechanic visible and gives the player a low-cost encounter with it. |
| Shō, development | Tests the same mechanic with less guidance or a more demanding setup. |
| Ten, turn | Changes a relationship the player had learned, giving the mechanic a new use. |
| Ketsu, conclusion | Lets the player show what they can now do and resolves the level's main idea. |

**Teach–test–twist** is a useful shorthand for the first three moves. Let the player resolve the twist, so the
level shows what the learning bought them. A tighter timing window only raises difficulty. A turning platform
that now opens an optional route changes how the rule is used.

Joris Dormans's 2010 workshop paper models **missions** as structures of tasks and dependencies and **spaces**
as the geometry and connections that realize them. A key must precede its lock in the mission. The space can
still offer several routes to the key or show the lock first.

Christopher Totten's *An Architectural Approach to Level Design* (second edition, 2019) brings architectural
ideas to game spaces. A landmark can signal where the player is and where they can return. A sightline can
preview a destination, frame a choice, or expose a threat. Both must be visible where the player decides.

In 3D, the player meets the room through a camera and a collision body, so real dimensions mislead. Developers
told GamesRadar+ (2021) that a meeting room modelled to scale made its hero look huge, and that doorways are
oversized to fit the collision capsule and the camera. Whole buildings err the other way: *The Level Design
Book* warns that copying real architecture makes a level sprawl. Enlarge the openings, shorten the plan, and
judge both in play.

## How to apply it

### Author a level

Changes get more expensive at each step, so pass the gate before moving on. Several gates adapt the process
pages of *The Level Design Book*.

1. **Name the experience and the player verb.** Finish *The Level Design Book*'s prompt "In this level, the
   player should…" and list the prerequisites players bring. *Gate:* a playtest could prove the sentence false.
2. **Draw the mission graph.** Mark objectives, dependencies, fail states, and the information each decision
   requires. *Gate:* every key can be reached before its lock, and players can recover from a missed clue.
3. **Lock the metrics.** For real-time play, build the [test map](#lock-the-metrics-in-a-test-map).
   *Gate:* the team agrees to stop changing movement and camera values.
4. **Draw a space graph.** Assign objectives to places and mark routes, travel times, sightlines, and return
   paths. *Gate:* players meet each lock before its key unless you want the surprise, and the main idea fits in
   one sentence.
5. **Block out the sequence.** Begin with a floor, a stand-in for the player, and a wall, and play that much in
   the build before adding rooms. With a fixed or overhead camera, check the crop, zoom, and what the interface
   covers.
   *Gate:* new players finish without help and make the planned decisions where you planned them.
6. **Observe before dressing the space.** Give no hint about where to look. Record routes, hesitations, and
   what players thought a landmark meant. Fix the first misleading cue, then replay from the approach.
   *Gate:* the remaining problems are ones art can solve. Test again after lighting and art, which change what
   reads as a route or cover.

Combat and multiplayer maps need the longest blockout. If gray boxes confuse testers, add rough art to the parts
under test.

### Lock the metrics in a test map

*The Level Design Book* separates **player metrics**, measured in the build, from **building metrics**, the wall,
door, and room sizes a team sets for the experience it wants. Fix the camera first: moving it changes how big
everything feels.

| Measure in the running build | What it decides |
| --- | --- |
| Eye or camera height, field of view, camera distance | Apparent size and speed, what a wall hides, room for a third-person camera |
| Collision body, standing and crouched | Narrowest door and corridor, lowest ceiling, crouch-only gaps |
| Walk, run, and crouch speed | Corridor length in seconds, time from respawn to the next decision |
| Step height, walkable slope, standing and running jump, harmless fall | Stairs, ledges, gaps, one-way drops, and the [margin for ordinary jumps](../genres/06-action-platforming-and-shooters.md) |
| Wall heights that hide a standing or crouched body from each enemy's eye level | Low cover, full cover, window sills |
| Effective range of each weapon and enemy attack | Arena depth, longest sightline, distance between pieces of cover |

Put a station for each row in one map: labeled doors, gaps, ledges, and walls in rising sizes on a grid of
constant world size. With the real controller, record what always works, what never works, and the ambiguous
band between. Keep that band out of levels. In *Uncharted*, the hero reaches ledges up to 3.5 m, so
no climbable edge may sit between 3.25 m and 4 m (Emilia Schatz, 2017).

**No numbers yet?** *The Level Design Book* lists common human-scale sizes for Unity: a player 1.0 m wide and 1.8 m
high with eyes at 1.5 to 1.7 m, halls at least 2 m wide, doors 1.25 × 2.5 m, and walls 3 m high. It advises halls at
least twice the player's width. Put these in the map as placeholders and replace them with what you measure, since
another game's controller and camera change what fits.

Keep the agreed sizes in one shared table or modular kit, so a change is made once. When the controller, camera, or a
weapon range changes, walk the test map first, then recheck only the doors, jumps, and cover it affects.

### Draw players out of the doorway

Andrew Yoder's **door problem** (2019) describes players who shoot from the entrance while enemies file in. The
doorway limits the angles of attack and keeps a retreat open. The arena offers unknown angles and no position
worth holding. Widening the door is not enough, because nothing yet draws the player in.

At the entrance and at each position inside, note what it sees, what can hit it, and where the player can go
next. If the doorway wins on all three, change the space before the enemies' health. Mike Stout, as quoted in
*The Level Design Book*, says the layout starts to matter once ranged enemies join melee ones, so settle
[enemy roles](../genres/06-action-platforming-and-shooters.md) first.

| What players do | Likely cause | Change to test |
| --- | --- | --- |
| Fight from the doorway as enemies file in | No position inside beats it, or players cannot read the room from the door | Add a **foothold**: cover near the entrance that blocks most angles and leads to a second position. If every enemy still chases, keep some on ledges or in zones. If players cannot say what is inside, show the layout before the fight |
| Step in, then fall back | The foothold is exposed or quickly surrounded | Block one angle or delay the flanker |
| Clear the room along one sightline | The doorway sees everyone | Partition the room so no position sees it all, and place ranged enemies off the door's axis |
| Grab the reward and leave | The reward pays for a visit | Put it beside cover, or add an objective that takes time inside |
| Retreat to earlier rooms | The way back is always open | Use a drop or a closing door, and open a new route back afterward |
| Die just after a one-way entry | They committed before they could plan | Show the arena from a safe overlook on the only path in, and put cover at the landing |
| Stay at the first cover throughout | It answers every angle | Open one side to a signaled flank, and place supplies or the objective deeper |
| Report deaths from nowhere | Enemies spawn behind them | Spawn in view or announce it, and keep ambushes easy, since a retry removes the surprise. This matters most on a gamepad, where turning is slow. Horror can break the rule on purpose |

Rows 1 to 5 build on Yoder, rows 6 and 8 on *The Level Design Book*. Row 7 is this file's inference, and so are
these changes: blocking an angle or delaying the flanker, ranged enemies off the door's axis, an objective that
takes time inside, cover at the landing, and spawning in view.

Change one row at a time and replay from the previous room. Rewards and restrained enemies are not enough alone.
A sealed door makes players enter by removing a choice, so try the foothold first.

### Check that players can find the way

Checks 2 and 3, and the note on looking up, adapt *The Level Design Book*'s pages on wayfinding and
[gates](https://book.leveldesignbook.com/process/layout/typology/gates). The rest is this file's own.

1. **Judge each junction from the approach,** moving at eye height. Assume players miss what sits above eye level
   unless something pulls the view there. Give each route a distinct cue or destination, and repeat it in
   another channel if it depends on color or sound. Show a hazard before players commit to the route.
2. **Escalate only on evidence.** Start with the shape of the space, light, and landmarks. If testers miss them,
   add movement, then signs, then a marker. Test cues together, since they can compete.
3. **Check what enemies and gates say.** A guarded exit attracts some players and repels others. Finding a
   key should bring its lock back to mind.

### Lay out a strategy map

| Decision | Inspect in the map and in play |
| --- | --- |
| Chokepoints | Check how a choke is covered, bypassed, or retaken, and the cost of abandoning it. A single dominant pass can make the rest of the map irrelevant. |
| Resource placement | Compare path cost, collection or settlement timing, exposure, and the units needed to secure each resource. |
| Symmetric maps | Mirror geography when comparable openings matter. Verify faction mobility, turn order, camera orientation, and fog rules separately. |
| Asymmetric maps | Compare the strength and counterplay of different openings, such as a defensible crossing against a faster trade route, and the time each takes to pay off. |
| Starting positions | Compare travel time to essentials and contact, safe expansion, initial visibility, and vulnerability to an early rush. Swap players, factions, and turn order to locate persistent positional advantages. |

For a procedural map, set **hard constraints** for playability, such as legal starts, reachable essentials, and
connected objectives. Add **soft objectives** for variation, such as alternate route quality or resource
exposure. Togelius and colleagues' 2010 strategy-map study scores maps on several objectives, among them base
distance, asymmetry, and resource clustering.

Validate the reachable paths for the relevant unit types. Reject or repair failures within a bounded attempt
budget, verify repaired maps again, and keep a known-good fallback. Save the seed and generator version with
each bug report. Sample extreme cases as well as typical maps, and playtest seeds whose scores disagree.

**Produce** a mission graph, a metrics sheet with its test map, an annotated blockout, and a short table of
playtest observations. For competitive or generated maps, add a start-position audit and saved failing seeds.

## Worked example

### A supply map and its generator

**Hypothetical turn-based historical strategy game for mobile.** The scenario teaches supply across rivers.
A guarded crossing keeps a settlement supplied in the introduction. The development offers a choice between
defending it and opening a longer route. For the twist, a forecast flood closes the bridge, and players use a
ford or commit to a detour. The conclusion asks them to keep the settlement supplied while advancing on a
frontier town. The ford and detour differ in travel time and exposure, and a hill fort is visible from both.

The generator should vary whether players defend a nearby crossing or open a longer supply route, with the same
objectives, units, and forecast in each version.

| Approach | What it reveals or costs |
| --- | --- |
| Hand-built reference maps | Make a short exposed ford worth holding in one layout and a sheltered detour worth opening early in another. |
| Composed templates | Combine authored banks and crossings under reachability rules. If every combination favors the ford, vary travel and defense costs before adding scenery. |
| Search-based generation | Keep reachability as a hard constraint and search for trade-offs between travel time and exposure. Score the cost of guarding the route too. |

Use the [seed validation procedure above](#lay-out-a-strategy-map) for both generators. Plot the difference in
travel time between ford and detour against the difference in turns exposed to rivals. Inspect clusters, empty
regions, and extreme seeds, then ask players which opening they chose and why. Choose templates if they already
produce both plans. Try search if a needed opening is absent, and keep it only if playtests confirm the added
decisions and the team can maintain the scoring rules.

### A room played from the door

**Hypothetical cozy farming and crafting game, 3D workshop challenge.** Players tag moving targets with a toy
seed launcher. Testers stand in the doorway, tag every target, and never go in. From the door, all targets are
visible and only the foam sprayer reaches the player. The team adds a workbench just inside that blocks the
sprayer and opens onto two aisles, and turns some targets to face the aisles. The retest passes if players reach
the bench and then choose an aisle. If they settle there, move a target out of the bench's view. The door stays
open, because locking players in would break the game's low-pressure promise.

## Evidence and limits

Most of this file is practitioner experience. Hayashida and Schatz describe their own games.
Hayashida's beats come from linear platformer stages. Open play and strategy maps can spread teaching and payoff
over several places or turns. *The Level Design
Book* is a volunteer project with unfinished pages. Yoder writes about classic single-player shooters with simple
enemies, and the diagnosis table extends his advice with the inferences marked below it. Opponents that flank, throw
explosives, or play as humans change which position is strongest.

Marples, Gledhill, and Carter (2020) had 134 participants solve virtual mazes. Sound and subtle lighting affected
solve times, and cues competed with each other. Mazes leave out combat, story, and familiar places.

Dormans's workshop paper and the study by Togelius and colleagues show ways to model requirements and
evaluate generated layouts. Reachability proves that a route exists. Player tests reveal whether it is
discoverable or useful. Shaker, Smith, and Yannakakis (2016) describe two checks, plotting the range of a
generator's output and testing its content with players. The axes in the example need both.

## Common mistakes

- Changing several unfamiliar rules at the twist, making it hard to see which expectation failed.
- Judging scale by flying the editor camera, or from real floor plans and another game's measurements.
- Spending a landmark on scenery with no navigation decision nearby.

## When not to use it

- Use local encounters and optional guidance in an open exploration game where players set their own routes.
  Remove aids where getting lost is the point.
- Skip the long blockout when scenery and conversation carry the experience. *The Level Design Book* reports that
  the *Firewatch* team tried a blockout first, learned little from it, and moved to a
  [vertical slice](08-prototyping-and-scope.md) with finished art.
- Favor explicit competitive map goals and spawn audits when an authored surprise would create unfair information.
- Delay procedural generation if a hand-built map can answer the current question about the core rules.

## Related

- [Action platforming and shooters](../genres/06-action-platforming-and-shooters.md) for movement, framing, and
  attack windows.
- [Playtesting and metrics](06-playtesting-and-metrics.md) for running the observation sessions.
- [Onboarding and tutorials](02-onboarding-and-tutorials.md) for the first session.
- [Progression and pacing](../systems/02-progression-and-pacing.md) for challenge across levels.
- [Puzzle design](../genres/03-puzzle.md#chart-dependencies-from-the-end-backwards) for charting puzzle
  dependencies and checking for dead ends.
- [Strategy and 4X](../genres/01-strategy-and-4x.md) for openings and expansion.
- [Balance](../systems/04-balance.md) for positional and faction advantages.

## Sources

- Koichi Hayashida, interview by Christian Nutt, [*The Structure of Fun: Learning from Super Mario 3D Land's Director*](https://www.gamedeveloper.com/design/the-structure-of-fun-learning-from-i-super-mario-3d-land-i-s-director) (Gamasutra, 2012) — his stated adaptation of kishōtenketsu.
- Christopher W. Totten, *An Architectural Approach to Level Design* (2nd ed., 2019), CRC Press — landmarks and sightlines.
- Joris Dormans, [*Adventures in Level Design: Generating Missions and Spaces for Action Adventure Games*](https://pcgworkshop.com/archive/dormans2010adventures.pdf) (PCGames workshop, 2010, DOI 10.1145/1814256.1814257) — mission and space as distinct structures.
- Julian Togelius, Mike Preuss, and Georgios N. Yannakakis, [*Towards Multiobjective Procedural Map Generation*](https://www.pcgworkshop.com/archive/togelius2010multiobjective.pdf#page=1) (PCGames workshop, 2010, DOI 10.1145/1814256.1814259) — criteria for generated strategy maps.
- Noor Shaker, Gillian Smith, and Georgios N. Yannakakis, [*Evaluating Content Generators*](https://link.springer.com/chapter/10.1007/978-3-319-42716-4_12), in *Procedural Content Generation in Games* (Springer, 2016) — secondary overview of output range and player evaluation.
- Robert Yang and contributors, [*The Level Design Book*](https://book.leveldesignbook.com/) (in progress, read December 2026) — process, [metrics](https://book.leveldesignbook.com/process/blockout/metrics), [encounters](https://book.leveldesignbook.com/process/combat/encounter), [wayfinding](https://book.leveldesignbook.com/process/blockout/wayfinding), and [enemies](https://book.leveldesignbook.com/process/combat/enemy). Secondary for Stout and *Firewatch*.
- Andrew Yoder, [*The Door Problem of Combat Design*](https://andrewyoderdesign.blog/2019/08/04/the-door-problem-of-combat-design/) (2019) — map control at arena entrances.
- Emilia Schatz, [*Defining Environment Language for Video Games*](https://80.lv/articles/defining-environment-language-for-video-games/) (80 Level, 2017) — usable and forbidden dimensions in *Uncharted*.
- Leon Hurley, [*Why are the doors so big in video games?*](https://www.gamesradar.com/why-are-the-doors-so-big-in-video-games-some-developers-explain) (GamesRadar+, 2021) — secondary, with developer quotations on camera and scale.
- Daryl Marples, Duke Gledhill, and Pelham Carter, [*The Effect of Lighting, Landmarks and Auditory Cues on Human Performance in Navigating a Virtual Maze*](https://doi.org/10.1145/3384382.3384527) (I3D, 2020) — controlled study, abstract consulted.
