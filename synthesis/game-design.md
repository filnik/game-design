# Game design

Start with the role players inhabit, the decisions they make, and the experience those decisions should create. Write pillars that settle trade-offs, build the smallest playable version of the core loop, and observe whether it delivers the intended experience. Add systems and content when they serve that loop, a pillar, or a production constraint.

Use the [decision matrix](decision-matrix.md) for a specific design problem and the [proportion matrix](../playbook/01-proportion-matrix.md) to check which mechanics fit the genre, business model, and audience.

Check player control and pressure in the [ethics gate](../playbook/04-game-concept-procedure.md#7-fit-monetization-and-run-the-ethics-gate) and review content and interactive features for each planned storefront in the [release check](../playbook/04-game-concept-procedure.md#release-check). For the non-game workflow in a hybrid product, see the [gamification map](gamification.md).

## Which framework answers which question?

| Question | Framework and file | What to produce |
| --- | --- | --- |
| Which rules could make players feel or act a particular way? | [Hunicke, LeBlanc, and Zubek's MDA](../topics/game-design/foundations/01-mda.md) | A prediction linking mechanics, observable dynamics, and intended aesthetics. |
| Where does the design need to change across mechanics, story, aesthetics, and technology? | [Jesse Schell's tetrad and lenses](../topics/game-design/foundations/02-schell-lenses.md) | A review from the perspectives that affect the decision, with changes to test. |
| What patterns are players learning, and why does play become routine? | [Raph Koster's theory of fun](../topics/game-design/foundations/03-koster-theory-of-fun.md) | A pattern to teach, a variation that makes it worth revisiting, and a test of transfer. |
| How can we develop the experience through successive prototypes? | [Tracy Fullerton's playcentric design](../topics/game-design/foundations/04-fullerton-playcentric-design.md) | Formal and dramatic elements for a representative scenario, observations, and a revision. |
| Do players understand how their action mattered? | [Salen and Zimmerman's meaningful play](../topics/game-design/foundations/05-rules-of-play-meaningful-play.md) | A trace from action to perceptible outcome and its consequences later in play. |
| Which alternatives make this choice worth making? | [Interesting choices](../topics/game-design/foundations/06-interesting-choices.md) | A comparison of options, costs, information, and situations where each option is viable. |
| How does the player acquire a skill and use it independently? | [Dan Cook's skill atoms](../topics/game-design/foundations/07-skill-atoms-loops-and-arcs.md) | A sequence of actions and feedback, with prerequisites and a transfer test. |

## Competency map

### Foundations

| Topic | File | Key concept |
| --- | --- | --- |
| From rules to experience | [Mechanics, Dynamics, and Aesthetics](../topics/game-design/foundations/01-mda.md) | Design backward from the experience and test forward from the rules. |
| Design review | [Schell's lenses](../topics/game-design/foundations/02-schell-lenses.md) | Review the elemental tetrad and use lenses that bear on a decision. |
| Fun and mastery | [Koster's theory of fun](../topics/game-design/foundations/03-koster-theory-of-fun.md) | Give players a pattern they can learn, vary, and apply. |
| Iterative design | [Fullerton's playcentric design](../topics/game-design/foundations/04-fullerton-playcentric-design.md) | Test formal rules, dramatic stakes, and resulting play together. |
| Action and consequence | [Rules of Play and meaningful play](../topics/game-design/foundations/05-rules-of-play-meaningful-play.md) | Make the result discernible and carry its effect into the rest of play. |
| Decision quality | [Interesting choices](../topics/game-design/foundations/06-interesting-choices.md) | Give alternatives distinct costs and advantages under different conditions. |
| Learning through play | [Skill atoms, loops, and arcs](../topics/game-design/foundations/07-skill-atoms-loops-and-arcs.md) | Map action, feedback, and skill dependencies within recurring or bounded play. |
| Concept and priorities | [Design pillars and player fantasy](../topics/game-design/foundations/08-pillars-and-player-fantasy.md) | Express the role through action and consequence, then use pillars to decide what to protect or cut. |

### Motivation, challenge, and autonomy

| Topic | File | Key concept |
| --- | --- | --- |
| Motivation and audience | [Player motivation models](../topics/psychology/05-player-motivation-models.md) | Use observed choices to test motives for the intended play context. |
| Motivation quality | [Self-Determination Theory](../topics/psychology/01-self-determination-theory.md) | Examine whether rules support player choice, competence, and connection. |
| Challenge and attention | [Flow and challenge](../topics/psychology/02-flow-and-challenge.md) | Test challenge, skill, feedback, and accessibility separately where they explain failure. |
| Autonomy and pressure | [Ethical gamification](../topics/ethics/02-ethical-gamification.md) | Check what players keep and can do when they decline an offer, take a break, or return. |

### Systems

| Topic | File | Key concept |
| --- | --- | --- |
| Repeated activity | [Core loops](../topics/game-design/systems/01-core-loops.md) | Connect the decision, resolution, feedback, and next choice at each time scale. |
| Growth and rhythm | [Progression and pacing](../topics/game-design/systems/02-progression-and-pacing.md) | Plan the time and decisions between changes in skill, options, power, or content. |
| Resources and spending | [Economy design](../topics/game-design/systems/03-economy-design.md) | Reconcile stocks, sources, sinks, and transfers. Trace delayed costs and access to essentials under competing policies. |
| Trade-offs and counters | [Balance](../topics/game-design/systems/04-balance.md) | Compute a first price from expected value, spread, and a cost curve, then test viable alternatives and feedback in representative states. |
| Chance and information | [Randomness and uncertainty](../topics/game-design/systems/05-randomness-and-uncertainty.md) | Decide when the draw occurs and what players can anticipate or mitigate. |
| Computer opponents | [Opponent AI design](../topics/game-design/systems/06-opponent-ai-design.md) | Specify the opponent's role, knowledge, policy, readable intent, and difficulty levers. |
| Relationships and competition | [Social systems and multiplayer](../topics/game-design/systems/07-social-and-multiplayer.md) | Design dependence, matchmaking, moderation, and withdrawal. Plan how user-made content reaches players and what happens to existing saves at removal. |
| Revenue and operations | [Monetization and live operations](../topics/game-design/systems/08-monetization-and-live-ops.md) | Match price and cadence to the play promise. Review event exposure, ordinary play, return, and player pressure before repeating an event. |
| Complexity across a content set | [Complexity and content sets](../topics/game-design/systems/09-complexity-and-content-sets.md) | Budget complexity by what newcomers meet first, plan slots before items, and write items that read simply and play deeply. |

### Craft

| Topic | File | Key concept |
| --- | --- | --- |
| Spaces and encounters | [Level design](../topics/game-design/craft/01-level-design.md) | Arrange routes, cues, and obstacles. Lock 3D metrics in a test map, block out before art, and draw players into combat spaces. Check whether generated maps give players different viable decisions. |
| First session | [Onboarding and tutorials](../topics/game-design/craft/02-onboarding-and-tutorials.md) | Teach through safe action, useful feedback, and independent use. |
| Controls and feedback | [Game feel and juice](../topics/game-design/craft/03-game-feel-and-juice.md) | Tune core response and verify cue priority when threats, cosmetics, and sound compete. |
| Story in play | [Narrative design](../topics/game-design/craft/04-narrative-design.md) | Choose delivery, state, and consequences. Write distinct voices and verify contextual lines in localized builds. |
| Usability and access | [UX and accessibility](../topics/game-design/craft/05-ux-and-accessibility.md) | Test settings, controls, perception, play, and recovery on the complete path. |
| Observation and telemetry | [Playtesting and metrics](../topics/game-design/craft/06-playtesting-and-metrics.md) | Pair a design question with a neutral task, evidence threshold, and revision decision. |
| Documentation | [Design documents](../topics/game-design/craft/07-design-documents.md) | Match the artifact to its reader and keep an authoritative record of buildable rules. |
| Feasibility and cuts | [Prototyping and scope](../topics/game-design/craft/08-prototyping-and-scope.md) | Test the riskiest uncertainty cheaply and use a representative slice to test the pipeline. |
| Commercial release | [Indie production and release](../topics/game-design/craft/09-indie-production-and-release.md) | Validate the audience, choose a publishing path, and assign owners to the store, launch, and patches. |

### How games spread

| Topic | File | Key concept |
| --- | --- | --- |
| Reach and sharing | [How games spread](../viral-games/01-how-games-spread.md) | Separate the object players pass on and the steps to play, which you can design, from the pickup by someone with an audience, which you cannot order. |
| Plan for a small team | [Viral games playbook](../viral-games/02-playbook.md) | Check retention, shorten the receiver's path, bring the first players by hand, and prepare for a sudden rise. |
| Cases and experts | [Viral games index](../viral-games/README.md) | Compare 15 dated cases and 13 advisers, with luck, counter-evidence, and the market each one speaks from. |

### How games earn

| Topic | File | Key concept |
| --- | --- | --- |
| Models and figures | [How games earn](../game-monetization/01-how-games-earn.md) | Who pays changes what must be designed; keep filings, company claims and estimates apart. |
| Plan for a small team | [Monetization playbook](../game-monetization/02-playbook.md) | Start from the income needed, choose one payer, keep a stated part free, test one real sale, set a stop rule. |
| Earning and invitations | [Spread and earn](../game-monetization/04-spread-and-earn.md) | Keep the price away from the invited player's first play; no case measured the effect on invitations. |
| Cases and experts | [Game monetization index](../game-monetization/README.md) | Compare 12 dated cases and 10 advisers, plus fees and rules by channel. |

### Genres

| Topic | File | Key concept |
| --- | --- | --- |
| Strategy and tactics | [Strategy and 4X](../topics/game-design/genres/01-strategy-and-4x.md) | Test a contested opening, decision load across turns, and a playable ending. Specify [who knows what](../topics/game-design/genres/01-strategy-and-4x.md#what-the-league-knows-about-a-crossing) and [what a treaty commits each side to](../topics/game-design/genres/01-strategy-and-4x.md#a-safe-passage-treaty). |
| Run-based play | [Roguelikes and roguelites](../topics/game-design/genres/02-roguelikes-and-roguelites.md) | Design the run, generator, reset, and persistence together. |
| Puzzles and match-3 | [Puzzle design](../topics/game-design/genres/03-puzzle.md) | Specify the intended insight, use a prerequisite ramp and state-aware hints, chart how puzzles depend on each other, or test a board distribution. |
| Short and interrupted sessions | [Casual mobile, idle, and quiz games](../topics/game-design/genres/04-casual-mobile-idle-and-quiz.md) | Plan safe stopping, idle production and prestige, or a sustainable question pipeline. |
| Consequential story choices | [Narrative and choice](../topics/game-design/genres/05-narrative-and-choice.md) | Use state and callbacks to sustain consequences within a branch budget. |
| Movement, aiming, and action encounters | [Action, platforming, and shooters](../topics/game-design/genres/06-action-platforming-and-shooters.md) | Test controls, framing, and attack windows together, then tune difficulty and assists. |
| Persistent character builds | [Role-playing games](../topics/game-design/genres/07-role-playing-games.md) | Play the same episode with different builds and trace gates, reward replacement, and respec. |
| Cozy routines and life simulation | [Cozy games and life simulation](../topics/game-design/genres/08-cozy-and-life-sim.md) | Test an ordinary day and a return after absence, with self-set goals and recoverable setbacks. |

### Game case studies

| Topic | File | Key concept |
| --- | --- | --- |
| Deckbuilding and tuning | [Slay the Spire](../gallery/games/01-slay-the-spire.md) | Review offers and picks in context and preserve room for distinct builds. |
| Tactical information | [Into the Breach](../gallery/games/02-into-the-breach.md) | Visible enemy intent makes redirection, damage, and objective sacrifice comparable. |
| Turn and campaign pacing | [Sid Meier's Civilization](../gallery/games/03-civilization.md) | Projects at different time scales keep decisions connected across turns. |
| Systemic histories | [Crusader Kings III](../gallery/games/04-crusader-kings.md) | Stress, relationships, and succession carry role-playing decisions forward. |
| Compact strategy | [The Battle of Polytopia](../gallery/games/05-polytopia.md) | Map and turn limits shape session length, while asymmetric tribes shape matchups. |
| Cozy routine | [Stardew Valley](../gallery/games/06-stardew-valley.md) | Daily and seasonal rhythms support self-directed planning with recoverable setbacks. |
| Story across retries | [Hades](../gallery/games/07-hades.md) | Failed runs can generate story and relationship changes alongside skill and upgrades. |
| Optional challenge and assists | [Celeste](../gallery/games/08-celeste.md) | Offer distinct ways to adjust barriers and pursue optional precision challenges. |
| Competitive progression | [Clash Royale](../gallery/games/09-clash-royale.md) | Evaluate card upgrades, reward changes, and matchmaking from different accounts and modes. |
| Location-based play | [Pokémon GO](../gallery/games/10-pokemon-go.md) | Test offline behavior, access, and safety across places and populations. |
| Synergy and score growth | [Balatro](../gallery/games/11-balatro.md) | A familiar action supports experimentation with modifiers, shop choices, and rising targets. |
| Light input, lasting consequences | [Reigns](../gallery/games/12-reigns.md) | A binary choice can carry effects through shared resources and later cards. |
| Factory diagnosis and throughput | [Factorio](../gallery/games/13-factorio.md) | A shortage suggests the next project, and local signals and production graphs show the result. |
| Deckbuilding and scoring tempo | [Dominion](../gallery/games/14-dominion.md) | The shared Supply and end trigger make taking points a choice about future draws and time left. |
| Social deduction and public chat | [Among Us](../gallery/games/15-among-us.md) | Task cover and partial sightings feed a timed vote. Chat choices shape what players can convey. |

## Learning paths

Read each path from left to right.

| Goal | Read in order | Produce |
| --- | --- | --- |
| My first game concept | [Concept procedure](../playbook/04-game-concept-procedure.md#concept-mode) → [Pillars and player fantasy](../topics/game-design/foundations/08-pillars-and-player-fantasy.md) → [Core loops](../topics/game-design/systems/01-core-loops.md) → [One-page design](../playbook/templates/one-page-design.md) → [Concept document](../playbook/templates/game-concept-doc.md) | A fantasy, pillars, representative decision, scope, and prototype plan. |
| Design a turn-based strategy game | [Strategy and 4X](../topics/game-design/genres/01-strategy-and-4x.md) → [Interesting choices](../topics/game-design/foundations/06-interesting-choices.md) → [Into the Breach](../gallery/games/02-into-the-breach.md) for tactics or [Civilization](../gallery/games/03-civilization.md) for a campaign → [Concept procedure](../playbook/04-game-concept-procedure.md#concept-mode) | A contested turn, time and information budgets, and an opening and late-game test. |
| Design a roguelite | [Roguelikes and roguelites](../topics/game-design/genres/02-roguelikes-and-roguelites.md) → [Randomness and uncertainty](../topics/game-design/systems/05-randomness-and-uncertainty.md) → [Slay the Spire](../gallery/games/01-slay-the-spire.md) for build decisions or [Hades](../gallery/games/07-hades.md) for narrative persistence → [Concept procedure](../playbook/04-game-concept-procedure.md#concept-mode) | A run loop with seeded test cases, explicit reset rules, and a reasoned next attempt. |
| Prototype an action encounter | [Action, platforming, and shooters](../topics/game-design/genres/06-action-platforming-and-shooters.md) → [Game feel and juice](../topics/game-design/craft/03-game-feel-and-juice.md) → [Celeste](../gallery/games/08-celeste.md) | A test of movement, attack windows, framing, and assists in one encounter. |
| Test persistent builds and quest choices | [Role-playing games](../topics/game-design/genres/07-role-playing-games.md) → [Narrative and choice](../topics/game-design/genres/05-narrative-and-choice.md) | A playable episode with distinct build paths, rewards, and consequences. |
| Plan a cozy game’s routine | [Cozy games and life simulation](../topics/game-design/genres/08-cozy-and-life-sim.md) → [Stardew Valley](../gallery/games/06-stardew-valley.md) | A test of an ordinary day, a seasonal change, and a return after absence. |
| Design a competitive deckbuilder | [Dominion](../gallery/games/14-dominion.md) → [Interesting choices](../topics/game-design/foundations/06-interesting-choices.md) | A playtest of when players switch from building to scoring. |
| Design a social deduction round | [Among Us](../gallery/games/15-among-us.md) → [Social systems and multiplayer](../topics/game-design/systems/07-social-and-multiplayer.md) | A round test that covers sharing partial evidence, voting, and lobby controls. |
| Balance an economy or a combat system | [Economy design](../topics/game-design/systems/03-economy-design.md) for resource flows or [Interesting choices](../topics/game-design/foundations/06-interesting-choices.md) for combat options → [Balance](../topics/game-design/systems/04-balance.md) → [Game design checklist](../playbook/05-game-design-checklist.md) → [Playtest plan](../playbook/templates/playtest-plan.md) | A resource model or encounter table, viable alternatives, and tests for outliers and feedback loops. |
| Make a production bottleneck readable | [Factorio](../gallery/games/13-factorio.md) → [Economy design](../topics/game-design/systems/03-economy-design.md) | A production-chain test that checks whether players can identify a constraint and verify a change. |
| Prepare a playtest | [Playcentric design](../topics/game-design/foundations/04-fullerton-playcentric-design.md) → [Playtesting and metrics](../topics/game-design/craft/06-playtesting-and-metrics.md) → [Playtest procedure](../playbook/04-game-concept-procedure.md#9-plan-playtests) → [Playtest plan](../playbook/templates/playtest-plan.md) | Questions, participant criteria, neutral tasks, observation rules, and decisions tied to evidence. |
| Monetize without exploiting players | [Monetization and live ops](../topics/game-design/systems/08-monetization-and-live-ops.md) → [Proportion matrix](../playbook/01-proportion-matrix.md) → [Monetization and ethics gate](../playbook/04-game-concept-procedure.md#7-fit-monetization-and-run-the-ethics-gate) → [Ethical gamification](../topics/ethics/02-ethical-gamification.md) and [Dark patterns](../topics/ethics/01-dark-patterns.md) → [Minors and wellbeing](../topics/ethics/04-minors-and-wellbeing.md) and [Loot-box law](../topics/ethics/03-loot-boxes-and-monetization-law.md) where applicable | A revenue model and capacity budget with a trace of spending, refusal, and fair access. |
| Earn from a small game without losing its players | [Spread and earn](../game-monetization/04-spread-and-earn.md) → one close case in the [game monetization index](../game-monetization/README.md) → [Monetization playbook](../game-monetization/02-playbook.md) → [Channels, fees and rules](../game-monetization/03-channels-fees-and-rules.md) | A payer, a price with the amount left, a public list of what stays free, one test sale, and a stop rule. |
| Prepare a commercial release | [Indie production and release](../topics/game-design/craft/09-indie-production-and-release.md) → [Release check](../playbook/04-game-concept-procedure.md#release-check) | An audience hypothesis, publishing decision, storefront milestones, and a plan for support and patches. |
| Give a finished game its best chance to spread | [How games spread](../viral-games/01-how-games-spread.md) → one close case in the [viral games index](../viral-games/README.md) → [Viral games playbook](../viral-games/02-playbook.md) → [Dark patterns](../topics/ethics/01-dark-patterns.md) | One object to send, a counted path to the first action, a list of first players, and a plan for the week it works. |

For a review of a build or document, follow the [review procedure](../playbook/04-game-concept-procedure.md#review-mode) with the [game design checklist](../playbook/05-game-design-checklist.md).

## Common mistakes

1. **Using a genre label or a feature list as the vision.** State the fantasy as a role with an action and stakes, then make each pillar resolve a real trade-off. [Pillars and player fantasy](../topics/game-design/foundations/08-pillars-and-player-fantasy.md)
2. **Adding content to a repetitive decision.** Trace the loop and test whether each option has a credible use under different states. [Core loops](../topics/game-design/systems/01-core-loops.md) · [Interesting choices](../topics/game-design/foundations/06-interesting-choices.md)
3. **Tuning from averages alone.** Inspect map, build, matchup, starting state, and extreme outcomes before changing costs or probabilities. [Balance](../topics/game-design/systems/04-balance.md) · [Randomness and uncertainty](../topics/game-design/systems/05-randomness-and-uncertainty.md)
4. **Counting a tutorial dismissal as mastery.** Watch new players use the skill in another situation, and record where they needed help. [Onboarding](../topics/game-design/craft/02-onboarding-and-tutorials.md) · [Playtesting and metrics](../topics/game-design/craft/06-playtesting-and-metrics.md)
5. **Polishing or specifying a large scope before testing the core experience.** Isolate the riskiest assumption and build the cheapest playable test that can answer it. [Prototyping and scope](../topics/game-design/craft/08-prototyping-and-scope.md) · [Design documents](../topics/game-design/craft/07-design-documents.md)
6. **Bolting on a revenue loop that changes the play promise.** Check free and paid paths, access to viable tools, clear costs, and the ability to stop. [Monetization and live ops](../topics/game-design/systems/08-monetization-and-live-ops.md) · [Ethics gate](../playbook/04-game-concept-procedure.md#7-fit-monetization-and-run-the-ethics-gate)
