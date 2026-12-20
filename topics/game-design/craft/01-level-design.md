# Level design

**Reviewed:** 2026-12-20 · **Applies to:** games · **Level:** practice

> Level design arranges objectives, space, and information so players can make the choices the game promises.
> Use it to plan an authored challenge, a competitive map, or the rules that generate a map.
> Prototype what players must understand and do alongside the routes they can actually take.

## The idea

In a 2012 interview about Nintendo's *Super Mario 3D Land*, director Koichi Hayashida likens a stage's
development to kishōtenketsu, a structure used in four-panel comics. He describes developing a single idea through an introduction, an elaboration, a surprise, and a conclusion.
The table turns those beats into actions a player can practice and demonstrate.

| Beat | What the space does |
| --- | --- |
| Ki, introduction | Makes a mechanic visible and gives the player a low-cost encounter with it. |
| Shō, development | Tests the same mechanic with less guidance or a more demanding setup. |
| Ten, turn | Changes a relationship the player had learned, giving the mechanic a new use. |
| Ketsu, conclusion | Lets the player show what they can now do and resolves the level's main idea. |

**Teach–test–twist** is a useful shorthand for planning the first three moves. Give the player a chance to
resolve the twist so the level shows what the learning bought them. A tighter timing window raises difficulty.
A turning platform that now lets the player reach an optional route changes how they can use the rule.

Joris Dormans's 2010 workshop paper models **missions** as structures of tasks and dependencies and **spaces**
as the geometry and connections that realize them. A key must precede its lock in the mission, for example.
The space can still give players different routes to the key or a view of the lock before they can open it.

Christopher Totten's *An Architectural Approach to Level Design* (second edition, 2019) brings architectural
ideas to game spaces. A landmark can signal where the player is and where they can return. A sightline can
preview a destination, frame a choice, or expose a threat. Both depend on the player's viewpoint and moment
of decision. An attractive object hidden from the approach does little to orient someone at the junction.

## How to apply it

### Author a level

1. **Name the experience and the player verb.** Write what the player should learn, decide, or feel and the
   action that will express it. List the prerequisites the player can reasonably bring into the level.
2. **Draw the mission graph.** Mark required and optional objectives, dependencies, fail states, and recovery
   points. Label the information each decision requires. Check how a player who misses a clue can recover.
3. **Draw a space graph.** Assign the objectives to places and mark routes, travel costs, sightlines, and
   return paths. Walk it at the real movement speed and view height. With a fixed or overhead camera, check
   the actual crop, zoom, and what the interface covers.
4. **Block out the sequence.** Place the first use where a mistake is cheap. Ask the player to use the rule
   unaided before changing its context. Give the final encounter room to show the result and end the level.
5. **Make navigation choices legible.** Give an important junction a visible reference and each route a
   distinct cue or destination. Preview hazards before commitment when the decision should be informed.
   Add a cue in another channel if recognition depends on color, sound, or a distant detail.
6. **Observe before dressing the space.** Ask players to start without instructions about where to look.
   Record the route they took, where they hesitated, and what they thought a landmark meant. Change the
   first misleading cue or dependency and replay the problem from the approach.

### Lay out a strategy map

| Decision | Inspect in the map and in play |
| --- | --- |
| Chokepoints | How is a choke covered, bypassed, or retaken? Check alternate approaches and the cost of abandoning a defense. A single dominant pass can make control of the rest of the map irrelevant. |
| Resource placement | Compare path cost, collection or settlement timing, exposure, and the units needed to secure each resource. Early essentials support a viable opening. An optional contested resource can reward a deliberate commitment. |
| Symmetric maps | Mirror geography when comparable openings matter. Verify faction mobility, turn order, camera orientation, and fog rules separately. Equal geometry can yield unequal opportunities. |
| Asymmetric maps | Compare the strength and counterplay of different openings. A defensible crossing and a faster trade route can play different roles. Evaluate the time to benefit and the opportunity cost on each side. |
| Starting positions | Compare travel time to essentials and contact, safe expansion, initial visibility, and vulnerability to an early rush. Swap players, factions, and turn order to locate persistent positional advantages. |

For a procedural map, set **hard constraints** for playability, such as legal starts, reachable essentials, and
connected objectives. Add **soft objectives** for variation, such as alternate route quality or resource
exposure. Togelius and colleagues' 2010 strategy-map study uses multiple objectives to evaluate generated
maps. A team can start with simpler reachability checks and several soft scores before choosing a generator.

Validate the reachable paths for the relevant unit types. Reject or repair failures within a bounded attempt
budget, verify repaired maps again, and keep a known-good fallback. Save the seed and generator version with
each bug report. Sample extreme cases as well as typical maps. Playtest seeds whose scores disagree to find
where automated checks miss a meaningful distinction.

**Produce** a mission graph, a blockout with annotated approaches and sightlines, and a short table of
playtest observations. For competitive or generated maps, add a start-position audit and saved failing seeds.

## Worked example

**Hypothetical turn-based historical strategy game for mobile.** The scenario teaches supply across rivers.
A guarded crossing keeps a nearby settlement supplied in the introduction. The development gives players a
choice between defending a nearby crossing and opening a longer route. For the twist, a flood closes the
bridge after a visible forecast. Players can use a ford or commit to a detour. The concluding objective
requires keeping the settlement supplied while moving toward a frontier town.

The mission graph requires a functioning supply route before the frontier town can sustain expansion. The
space graph gives the ford and detour different travel times and exposure. A hill fort visible from both
approaches anchors the map. A route preview shows the likely break before players commit to crossing, and the
supply panel repeats the information in text.

For a competitive version, start by swapping spawn sides, factions, and first turn. If one faction always
reaches the common ford before a rival can affect it, move the ford, change the approach cost, or add another
viable opening. For generated variants, check that each start can reach its own essentials without depending
on that ford. Review playtests for when players identify the trade-off. The forecast should give them time
to act before their supply fails.

The generator brief is to vary whether players defend a nearby crossing or open a longer supply route.
Use the same objectives, units, and forecast in each version.

| Approach | What it reveals or costs |
| --- | --- |
| Hand-built reference maps | Make a short exposed ford worth holding in one layout and a sheltered detour worth opening early in another. Use both as reference decisions. |
| Composed templates | Combine authored banks and crossings under reachability rules. If every legal combination still favors the ford, vary the relative travel and defense costs before adding more scenery. |
| Search-based generation | Keep reachability as a hard constraint and search for different trade-offs between travel time and exposure. Include the cost of guarding the route so a short crossing cannot score well on speed alone. |

Use the [seed validation procedure above](#lay-out-a-strategy-map) for both generators. Plot the difference in
travel time between ford and detour against the difference in turns exposed to rivals. Inspect dense clusters,
empty regions, and extreme seeds. Replay representative and extreme layouts from each start with the same unit
roster. Ask which opening players chose, whether the forecast changed their plan, and why. If valid templates
already produce both plans for the intended reasons, choose templates. Try search if template tuning still leaves
a needed opening absent, then keep it only if playtests confirm the additional decisions and the team can maintain
the scoring rules.

## Evidence and limits

Hayashida's interview and Totten's book provide practitioner methods grounded in platformer design and
architectural analysis. Free exploration, open-ended play, and strategic maps can distribute teaching and
payoff across several places or turns.

Dormans's workshop paper and the study by Togelius and colleagues show ways to model requirements and
evaluate generated layouts. Their objectives depend on the rules they model. Reachability verifies that a
route exists. Player tests reveal whether the route is discoverable, useful, or varied enough to sustain play.
Shaker, Smith, and Yannakakis (2016) describe mapping a generator's range of output and checking its effects
with players. The axes in the example are proxies for decisions and need that human check.

## Common mistakes

- Changing several unfamiliar rules at the twist, making it hard to see which expectation failed.
- Building a beautiful route before checking traversal time, camera visibility, or recovery after a mistake.
- Spending a landmark on scenery with no navigation decision nearby.
- Checking starting resources by tile count while ignoring path cost, scouting, and first-move advantage.
- Sampling favorable generator seeds while leaving dead ends and positional advantages unexplained.

## When not to use it

- Use local encounters and optional guidance in an open exploration game where players set their own routes.
- Favor explicit competitive map goals and spawn audits when an authored surprise would create unfair information.
- Delay procedural generation if a hand-built map can answer the current question about the core rules.

## Related

- [Onboarding and tutorials](02-onboarding-and-tutorials.md) for staging skills across the first session.
- [Progression and pacing](../systems/02-progression-and-pacing.md) for sequencing challenges across levels.
- [Strategy and 4X](../genres/01-strategy-and-4x.md) for openings, expansion, and contested geography.
- [Balance](../systems/04-balance.md) for measuring positional and faction advantages.

## Sources

- Koichi Hayashida, interview by Christian Nutt, [*The Structure of Fun: Learning from Super Mario 3D Land's Director*](https://www.gamedeveloper.com/design/the-structure-of-fun-learning-from-i-super-mario-3d-land-i-s-director) (Gamasutra, 2012) — his stated adaptation of kishōtenketsu.
- Christopher W. Totten, *An Architectural Approach to Level Design* (2nd ed., 2019), CRC Press — applying architectural principles to navigation, composition, and play.
- Joris Dormans, [*Adventures in Level Design: Generating Missions and Spaces for Action Adventure Games*](https://pcgworkshop.com/archive/dormans2010adventures.pdf) (PCGames workshop, 2010, DOI 10.1145/1814256.1814257) — mission and space as distinct structures.
- Julian Togelius, Mike Preuss, and Georgios N. Yannakakis, [*Towards Multiobjective Procedural Map Generation*](https://www.pcgworkshop.com/archive/togelius2010multiobjective.pdf#page=1) (PCGames workshop, 2010, DOI 10.1145/1814256.1814259) — criteria and trade-offs for generating strategy maps.
- Noor Shaker, Gillian Smith, and Georgios N. Yannakakis, [*Evaluating Content Generators*](https://link.springer.com/chapter/10.1007/978-3-319-42716-4_12), in *Procedural Content Generation in Games* (Springer, 2016) — secondary methodological overview of output range and player evaluation.
