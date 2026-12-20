# Narrative design

**Reviewed:** 2026-12-20 · **Applies to:** games · **Level:** practice

> Narrative design shapes the stories players encounter, enact, and construct from play.
> Choose how a story beat will reach the player, what they can affect, and which consequences the game remembers.
> Check the meaning carried by objectives, rewards, and outcomes alongside the written story.

## The idea

In *Game Design as Narrative Architecture* (2004), Henry Jenkins describes ways game spaces support storytelling.
A project can use several in the same scene or system.

| Form | What carries the story |
| --- | --- |
| Evoked | A place draws on conventions or a world the player already recognizes. A sea gate and customs house can evoke a trading port before any explanation. |
| Enacted | The player performs actions that stage a scene, such as escorting a group through a dangerous crossing. |
| Embedded | Information about prior events is distributed through the environment and assembled by the player. |
| Emergent | Rules, entities, and player choices produce events that can form a story during play. |

Harvey Smith and Matthias Worch's 2010 GDC talk *What Happened Here?* treats environments as places where
players can infer events from the evidence they encounter. A clue gains meaning from its relationship to
other clues. An overturned table might indicate damage. A barricade placed from the inside and abandoned
supplies can make the player's interpretation more specific.

Clint Hocking's 2007 essay on *BioShock* uses **ludonarrative dissonance** to describe a tension between the
priorities implied by its systems and the actions required by its plot. Use the term to ask what a game
rewards, requires, or forbids and what the fiction says those actions mean. Deliberate tension can work when
the player can recognize and interpret it.

## How to apply it

### Pick a delivery method and design consequences

1. **State the intended takeaway.** Write what the player should understand or feel, when they need it,
   and what they can change. Mark facts required to act and facts that reward optional discovery.
2. **Choose the delivery by role.** Put required information where players must encounter it or can recover
   it. Use a room, routine, or trace of earlier events for discoveries players can piece together. When an
   event asks the player to act, make its goal and available choices readable before commitment.
3. **Audit the mechanics and fiction together.** List the actions the story praises or condemns, the routes
   the rules allow, and the resources those actions earn or cost. Check whether a player who follows the
   story's stated values has a viable action with a visible outcome.
4. **Write a state contract for branching.** For every consequential choice, record the prerequisite, state
   change, immediate feedback, later payoff, and merge point. Define a default for skipped encounters and
   test save, reload, and out-of-order access. Preview the nature of the commitment without spoiling outcomes
   the player is meant to discover.
5. **Test comprehension and causality.** Ask players what happened, why, and what they believe they caused.
   Note the clues they recall and what they infer from the reward structure. Test each supported route into
   shared scenes so critical history survives a merge.

### Choose a branching structure

Sam Kabo Ashwell's 2015 taxonomy is a vocabulary for recurring patterns. Use the shape that supports the
desired agency and the content the team can write, implement, localize, and verify.

| Pattern | When it helps | Cost to plan for |
| --- | --- | --- |
| Time Cave | Routes diverge widely, supporting substantial variation and replay. | Many scenes may remain unseen on a given path. Budget writing and testing across diverging routes. |
| Branch and Bottleneck | Different decisions rejoin at shared milestones with state carried forward. | Write and test distinct consequences after convergence so earlier choices remain visible. |
| Quest | Interconnected locations or episodes let players choose routes through the story. | Test which episodes can be skipped, reordered, or reached with missing context. |
| Sorting Hat | A profile or early choice steers the player toward a sustained route. | Make the basis of an important assignment legible, and decide whether it can be revisited. |
| Floating Modules | Encounters can stand on their own and enter play when the game state makes them eligible. | Define priorities, repetition rules, exclusions, and fallback scenes for incompatible combinations. |

### Build systems that produce tellable events

Tynan Sylvester's *Designing Games* (2013) discusses narrative and emergence. *RimWorld* provides a practitioner
example of a storyteller system whose event selection shapes the rhythm of a colony's systemic outcomes.
The rules and player decisions determine how those events unfold in a particular colony.

Make actors and relationships persistent enough for consequences to matter. Give each event eligibility rules,
cooldowns, and ways to recover from setbacks. Surface the causal history in dialogue, a journal, or a readable
event log. Test for contradictory events and repeating beats, and save the seed and recent event state when
a sequence fails.

For short reactive lines, or barks, give each speaker a voice note with what they notice first, their register,
and their sentence rhythm. Write the same event for different speakers and check whether a reader can attribute
the lines with the names hidden. Attach the speaker, trigger and prerequisites, intent, priority, repeat limit,
interrupt behavior, and fallback to a stable string key. Give translators the scene, voice note, term glossary,
and the meaning of each placeholder. Use complete messages with locale-aware plural forms where counts appear.

### Work with historical settings

Decide which historical facts constrain the game, which models compress the period, and which outcomes are
counterfactual. Keep a source record for contested details and explain important abstractions where players
will encounter them. Shortening travel for a mobile session has different representational stakes from
turning a real group into a homogeneous enemy or making coerced labor a frictionless bonus.

Review sensitive history with relevant historians and people who know the represented communities. Walk
through the mechanics, terminology, framing, and incentives with them. Give players enough context to
understand perspective and uncertainty. Use content notes and presentation controls where appropriate, and
budget for changes that a review identifies. The consultant-authored account by Slingluff and colleagues
(published online in 2025) describes work on the representation of Islamicate history in a commercial game.

**Produce** a story-beat table with delivery, dependencies, state changes, and payoffs, plus a review note
for important historical departures and sensitive material.

## Worked example

**Hypothetical turn-based historical strategy game for mobile.** A flood damages a trading district. Players
can infer which routes broke from silt marks, displaced carts, and closed stalls. Because knowing the route
is required for the next order, a district status panel also reports it. The player enacts a response by
choosing where to allocate repair crews.

The story reconverges at a council meeting. A player who reopens a public crossing hears from merchants and
sees trade return. A player who first reinforces a supply route sees a different council response and
stronger logistics. The branches share a meeting and carry forward distinct conditions. In later turns, a
shortage becomes eligible only if reserve supplies actually run low. The journal records which decisions
and events led to the shortage.

When a flood closes a supply route, the quartermaster reports consequences in short clauses. The council liaison
starts with people and speaks in requests. Both barks use the same trigger and can name the ford only when it is open.

| Key and speaker | Line and intent |
| --- | --- |
| `flood.route.quartermaster` · quartermaster | *{crossing} is closed. Route supplies through the ford.* Report the closure and propose the viable route. |
| `flood.route.liaison` · council liaison | *The district is waiting. With {crossing} closed, could we send wagons through the ford?* Ask for the same reroute. |
| `flood.route.quartermaster.fallback` / `flood.route.liaison.fallback` | *Supply route blocked. Check the map.* / *The district needs another route. Can we check the map?* Use the speaker's fallback when the map cannot name the crossing or confirm the ford. |

Allow one completed delivery across both speakers per closure, even after reload or reselecting a unit. If an
urgent warning interrupts, retry once at the next quiet turn boundary if the closure still applies. Keep the
route status on the map throughout. Give translators the displayed crossing name and a clip of the closure. In
each localized build, replay the named and fallback lines, repeated selection, interruption, and reload. Check
longest names, plural forms in lines with counts, and right-to-left layout where supported. Verify subtitle fit
and synchronization, and that localized voice finishes before the next cue. If a translation implies that
supplies have run out, revise it and check that players can still distinguish a blocked route from an empty stockpile.

Before authoring the council dialogue, the team checks historic titles, jurisdiction, and who could speak at
such a gathering. It documents the accelerated repair schedule as a gameplay abstraction. If protecting the
district is meant to matter, test that the rules support a viable defense of civilian needs and communicate
the consequences of ignoring them.

## Evidence and limits

Jenkins offers a critical model, Hocking analyzes a specific game, and Ashwell describes observed patterns in
choice-based works. Smith and Worch and Sylvester offer practitioner design cases. Use these accounts to
choose what to prototype, then observe whether players understand and experience the intended consequences.
Kasavin and Korb's talk is a production case for writing and voicing a cast. Microsoft's localization guidance
describes the context a translation team needs. Check voice and meaning with players in the localized build.

Environmental details can be missed, state callbacks can fail in unusual orderings, and emergent events can
feel arbitrary when the player cannot trace a cause. Check required comprehension directly. If a design claims
to teach historical understanding, evaluate what players infer separately from whether they enjoy the scenario.

## Common mistakes

- Making a clue essential while leaving it on a route that can be skipped.
- Treating all lines of dialogue as substantial branches while failing to follow through on consequential choices.
- Hiding system causes and expecting players to infer a coherent emergent story.
- Rewarding an action in the economy while the fiction condemns it without acknowledging the tension.
- Giving historic art and terminology a review while leaving rules and incentives outside that review.

## When not to use it

- Skip deep branching when a small cast and a few durable state changes can support the desired agency.
- Use explicit guidance for facts needed for an immediate decision when environmental clues can be missed.
- Keep story systems simple when the player fantasy rests on short, easily resumed sessions.

## Related

- [Narrative and choice games](../genres/05-narrative-and-choice.md) for genre expectations around agency.
- [Level design](01-level-design.md) for planning clue locations, paths, and mandatory discovery.
- [Meaningful play](../foundations/05-rules-of-play-meaningful-play.md) for making consequences visible and connected.
- [Pillars and player fantasy](../foundations/08-pillars-and-player-fantasy.md) for checking what the game promises.

## Sources

- Henry Jenkins, *Game Design as Narrative Architecture*, in [*First Person: New Media as Story, Performance, and Game*](https://mitpress.mit.edu/9780262232326/first-person/) (MIT Press, 2004), pp. 118–130 — narrative functions of game space.
- Clint Hocking, [*Ludonarrative Dissonance in Bioshock*](https://clicknothing.com/2007/10/07/ludonarrative-d/) (2007) — analysis of the tension between the plot and incentives.
- Harvey Smith and Matthias Worch, [*What Happened Here? Environmental Storytelling*](https://www.worch.com/files/gdc/What_Happened_Here_Web_Notes_Small.pdf) (GDC, 2010) — environmental clues and player inference.
- Sam Kabo Ashwell, [*Standard Patterns in Choice-Based Games*](https://heterogenoustasks.wordpress.com/2015/01/26/standard-patterns-in-choice-based-games/) (2015) — branching structures and state-tracking trade-offs.
- Tynan Sylvester, [*Designing Games: A Guide to Engineering Experiences*](https://www.oreilly.com/library/view/designing-games/9781449338015/index.html) (1st ed., O'Reilly Media, 2013) — narrative and rule-driven emergence.
- Ludeon Studios, [*RimWorld*](https://rimworldgame.com/) (official product description, reviewed December 2026) — the storyteller's role in selecting colony events.
- Sarah Slingluff, Deniz Vural, Glaire D. Anderson, and Dara Etefaghi, [*The 200-Million Student Classroom: Teaching Islamicate History, One Video Game at a Time?*](https://www.cambridge.org/core/journals/international-journal-of-middle-east-studies/article/200million-student-classroom-teaching-islamicate-history-one-video-game-at-a-time/8F4DB03AEA109C3F5AF21226C3F026BC) (*International Journal of Middle East Studies*, 2024 issue, published online 2025, DOI 10.1017/S0020743824000795) — historical consultants' account of representation choices.
- Greg Kasavin and Darren Korb, [*Breathing Life into Greek Myth: The Dialogue of Hades*](https://gdcvault.com/play/1026975/Breathing-Life-into-Greek-Myth) (GDC, 2021, session overview) — practitioner account of developing distinct voices and producing dialogue.
- Microsoft, [*Localize Games*](https://learn.microsoft.com/en-us/globalization/localization/localize-games) (2023) — production guidance on character briefs, performance, and localized review.
