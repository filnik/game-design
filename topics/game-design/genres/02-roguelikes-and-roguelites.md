# Roguelikes and roguelites

**Reviewed:** 2026-12-20 · **Applies to:** games · **Level:** practice

> A run-based game asks players to put a temporary build at risk and carry what they learn into the next attempt. Use the format when changing conditions create fresh decisions and failure gives players a reasoned next move. Design the reset, the content generator, and what persists as parts of the same loop.

## The idea

The Berlin Interpretation came out of the International Roguelike Development Conference in 2008 (IRDC participants, 2008). It describes a canon centered on *Rogue* and related games, with high- and low-value characteristics. High-value examples include generated environments, permanent death, turns, grid movement, and systems that support several solutions. Lower-value examples include interface conventions and what sorts of entities the player controls. The original document treats the factors as guides to similarity.

The framework's critics dispute how well resemblance to a narrow set of examples explains an evolving genre. Maria B. Garda (2013) examines how newer games select and rework features from that tradition. James Cartlidge (2024) reads Berlin as an instance of prototype categorization and studies the limits of an approach that starts from central examples. For a design brief, define the features players will experience directly. The labels *roguelike* and *roguelite* signal different things across communities.

A practical distinction is between changes within the run and changes to future runs. Temporary equipment, deck upgrades, and a route are run state. Knowledge, new options, account power, and story flags can persist. Permanent death can apply to the active build even when the game keeps other forms of progress. Choose persistence deliberately and communicate the rules before the first reset.

### What a run can carry forward

| Persistent layer | What it offers | What to watch for |
|---|---|---|
| Player knowledge | Better reading of enemies, costs, and routes. | Losses need enough evidence to teach a reusable rule. |
| Content unlocks | Additional characters, cards, or encounters. | Unlocks can dilute the reward pool or burden players with choices they have yet to learn. |
| Power or assistance | Extra capacity, stronger starting options, or an optional way to lower difficulty. | Early success can feel gated by repetition if the economy assumes mandatory upgrades. |
| Narrative state | Recognition of events, new relationships, and advances in a plot. | Repeat lines, missed prerequisites, and contradictions undermine the sense of continuity. |

Donald X. Vaccarino's [Dominion](../../../gallery/games/14-dominion.md) (Rio Grande Games, 2008) offers a tabletop reference for acquiring cards into a deck you play during the same match. *Slay the Spire* integrates that decision with combat, route choice, shifting offers, and relics in a single-player run (Mega Crit, 2019). A reward changes future draws and may be worth declining if it weakens access to an existing answer.

## How to apply it

### Specify the run and its reset

Write the shortest complete loop: observe state, choose a commitment, resolve, select a reward or recovery, and choose the next risk. Define what ends the attempt and how the player can resume on each platform. Create a reset table for each currency, item, unlock, difficulty setting, and story flag. Explain it at the point where confusion could change a player's decision, such as spending an item or abandoning a run.

Decide what the next attempt should teach. Build an enemy or encounter with a readable warning, a plausible mistake, and several responses. After a loss, let players inspect the last decisive actions and their own build. Preserve the discovery when a player would prefer to try again immediately. Avoid requiring a long, solved opening to retest the same lesson.

### Compose authored parts under constraints

Design room, enemy group, or encounter templates that each serve a purpose. Tag each with entry and exit needs, intensity, economy role, relevant counters, and prerequisites. Generate a route structure first, place mandatory resources and milestones, then select compatible encounters. Reserve handcrafted moments for where precise timing, story, or rule teaching matters. Derek Yu describes the room and path generation approach in *Spelunky* (first edition, 2016).

Write generator checks for reachability, locked access, resource floors, encounter order, repeated hazards, and legal rewards. Keep a reproducible record of build version, seed, content set, and choices on failures. Run large batches to screen for impossible layouts or extreme reward patterns. Play representative and worst-case outputs to see whether a legal route still allows meaningful decisions.

Use the [generator comparison in Level design](../craft/01-level-design.md#worked-example) to check which differences
between legal seeds change a player’s plan.

### Make early and late rewards do different work

Early options should suggest directions the player can pursue. Later options can amplify a direction or fix a weakness that upcoming threats make relevant. Give builds several enablers and several payoffs, and use previewable threats to explain why an immediate defensive pick can beat a speculative combo. Check availability and energy curves as well as damage. Include a way to pass or improve consistency if extra options can make a build worse.

Build a test matrix with run phase, expected character strengths, encounter pressure, and reward archetype. Include early bad offers, an average build with no standout synergy, and a high-roll build. Ask testers when their plan changed and what caused it. Examine pick rate with context such as offered alternatives, timing, resources, and player skill. An option frequently taken by already strong builds can correlate with winning without causing it.

For a deckbuilder, evaluate rewards against the problems the deck must solve next.

| Upcoming problem | Look for in the build | Design lever |
|---|---|---|
| An opening burst | Early defense and a tolerable chance of drawing it in time. | Offer draw control or reliable low-cost answers before high pressure. |
| A long encounter | A way to grow damage, sustain defense, or accelerate the finish. | Make setup costs visible so fast and slow builds can weigh the same offer. |
| An encounter that interrupts a combo | Useful plays when the preferred sequence is broken. | Make fallback cards productive on their own and let route choice manage exposure. |

Check that a reward can be valuable in some decks and expendable in others. If removal or skipping always dominates taking something new, the reward pool may have too few immediate answers or too few ways for decks to change course.

### Put risk where the player can assess it

Show what makes a harder route harder, what it may pay, and what safe option it competes with. Keep early risks recoverable when the player still learns the vocabulary. Use hazards that attack different capabilities and offer more than one credible response. If every strong build takes every bonus fight, ask whether the reward always converts to enough power to cover the loss. If everyone avoids the route, check information, survival margin, and where a reward can be used.

### Integrate meta-progression and story

Test a fresh account and one with extensive unlocks against the same content. If players attribute all survival to upgrades, test moving the reward toward options, difficulty settings, or visible improvements in technique. Check whether a permitted no-purchase or low-power path remains credible given the game's stated challenge.

Supergiant describes repeated escape attempts, returning characters, and permanent upgrades in its *Hades* FAQ (first posted in 2018). Greg Kasavin and Darren Korb's GDC talk (2021) explains how the ongoing story fits the run structure. For a similar structure, tag scenes by prior encounter, failure cause, story beat, and recency. Reserve a priority tier for plot-critical scenes and write short acknowledgments for more common outcomes. Decide when dialogue can wait and what plays if nothing new is eligible. Test streaks of early losses as well as fast clears.

### Plan seeds, replays, and daily runs

Use the seed to reproduce generated inputs under a known version and configuration. Store the action history when player choices affect subsequent draws or generation. Test save and resume, deterministic ordering, and what happens to past seeds after a balance patch. Keep representative seeds that expose real failures.

For comparison play, define which rules are shared, when a day resets, what happens to paused runs, and whether repeat or practice attempts can post a score. On unranked runs, allow friends to share an interesting start without the leaderboard schedule. In its early-access updates for *Slay the Spire*, Mega Crit (2018) described a shared seed for the Daily Climb and announced its global leaderboard in a later update. A daily variant can change the decision problem through modifiers while giving players common starting conditions.

## Worked example

In a hypothetical roguelite deckbuilder for PC and mobile, a courier crosses a flooded region. Encounters ask the player to spend limited energy on movement, protection, and improvised repairs. A route preview marks heavy weather and shelter. Choosing a flooded passage offers more salvage while raising the chance of arriving damaged.

Author encounter kits tagged for visibility, defense pressure, and recovery. Have the generator place a shelter before severe weather and offer routes with different pressures. A repair card that recurs when the player moves can support a light deck. A slower deck might time a large guard instead. Let players skip a new card when it interferes with either strategy.

On failure, the courier loses the temporary deck. The player keeps unlocked alternatives and a short journal note tied to what happened, such as an encounter they exposed but failed to cross. Check whether newcomers can name a different response and whether that response is available without grinding. Reproduce the sessions with logged seeds and test an optional daily route using the same kit.

## Evidence and limits

Berlin is a community document and the cited genre studies analyze classification. The games, their documentation, and their developers' accounts provide examples of design in production. Mega Crit's balancing presentation describes using telemetry and player feedback together (Giovannetti, 2019). Run outcomes in a released game reflect its audience, rules, and incentives, so combine observation with seed-level reproduction and controlled design changes before attributing a result to a mechanic.

Random generation trades precise control over what a player sees for reuse and variation. A solvability check establishes feasibility under its assumptions. Human playtests establish whether players see the options and want to act on them.

## Common mistakes

- Add more rooms, rewards, or modifiers when the available decisions already collapse into one plan.
- Make failure erase the evidence the player needs to learn.
- Tune around advanced account power and leave early players dependent on repeated failure for basic capacity.
- Change generator content and retain the same public seed expectations without versioning.
- Trigger the same dialogue after every loss, independent of recent attempts.
- Use a single average clear rate to evaluate run variety or whether a choice is legible.

## When not to use it

- Use authored progression when exact sequencing and irreversible story beats are the experience the player wants.
- Choose accessible checkpoints or a short retry loop when losing a long session would undermine the product's purpose.
- Avoid a ranked daily when the team cannot maintain comparable configurations and communicate attempt rules.

## Related

- [Randomness and uncertainty](../systems/05-randomness-and-uncertainty.md) — decide when chance enters and what can be forecast.
- [Progression and pacing](../systems/02-progression-and-pacing.md) — separate skill, content, and power progression.
- [Slay the Spire](../../../gallery/games/01-slay-the-spire.md) — study offers, route choice, and build adaptation.
- [Hades](../../../gallery/games/07-hades.md) — study narrative continuity across resets.
- [Complexity and content sets](../systems/09-complexity-and-content-sets.md) — measure how many complex offers a new player meets per run.

## Sources

- International Roguelike Development Conference participants, [*The Berlin Interpretation*](https://groups.google.com/g/rec.games.roguelike.development/c/Orq2_7HhMjI) (2008), posted by Jeff Lait to rec.games.roguelike.development — factors and their intended use.
- Maria B. Garda, [*Neo-rogue and the essence of roguelikeness*](https://www.ptbg.org.pl/wp-content/uploads/2020/05/Maria-B.-GARDA-Neo-rogue-and-the-essence-of-roguelikeness.pdf) (2013), *Homo Ludens* — genre analysis of adaptations of the Rogue tradition.
- James Cartlidge, [*Genre, Prototype Theory and the Berlin Interpretation of Roguelikes*](https://www.gamestudies.org/2403/articles/cartlidge/index.html) (2024), *Game Studies* — peer-reviewed discussion of classification and criticism.
- Donald X. Vaccarino, [*Dominion* first-edition rulebook](https://www.riograndegames.com/wp-content/uploads/2020/03/Dominion-gameRules.pdf) (Rio Grande Games, 2008) — acquisition, discard, and growth of the deck during play.
- Derek Yu, *Spelunky* (first edition, 2016), Boss Fight Books — creator's account of combining handmade room templates with procedural paths.
- Mega Crit, [*Slay the Spire*](https://store.steampowered.com/app/646570/Slay_the_Spire/) (2019), Steam — deck construction, relics, and run variation.
- Mega Crit, [*Daily Climb Changes*](https://store.steampowered.com/news/posts/?appids=646570&enddate=1521157929&feed=steam_community_announcements) (2018), Steam Early Access notes — daily modifiers and separate ranking.
- Anthony Giovannetti, [*Slay the Spire: Metrics Driven Design and Balance*](https://www.gdcvault.com/play/1025731) (GDC, 2019) — developer use of telemetry and feedback.
- Supergiant Games, [*Hades FAQ*](https://www.supergiantgames.com/blog/hades-faq/) (first posted 2018, subsequently updated) — buildup across escape attempts and permanent upgrades.
- Greg Kasavin and Darren Korb, [*Breathing Life into Greek Myth: The Dialogue of Hades*](https://gdcvault.com/play/1027149/Breathing-Life-into-Greek-Myth) (GDC, 2021) — evolving narrative and voice design.
