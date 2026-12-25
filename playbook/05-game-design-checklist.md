# Game design checklist

Apply the checks to a named build or design revision, intended audience, and review scope. Record **met**, **gap**, **unknown**, or **inapplicable**. Give a document section, file and line, screen and game state, or reproducible rule trace. Distinguish design intent from observed behavior. When there is no playable build, assess the specification and mark experience claims for playtest. [Playcentric design](../topics/game-design/foundations/04-fullerton-playcentric-design.md) · [Playtesting and metrics](../topics/game-design/craft/06-playtesting-and-metrics.md)

Derive priority from the [proportion matrix](01-proportion-matrix.md) for mechanics it covers and from the affected player experience for the remaining checks. Check essential functions for simpler equivalents. Skip optional systems absent from the intended experience. Rank verified gaps by impact on access, safety, fantasy and core decisions, then by reach and frequency. Gate failures block the mechanic. [Design pillars](../topics/game-design/foundations/08-pillars-and-player-fantasy.md) · [Ethical gamification](../topics/ethics/02-ethical-gamification.md)

## Vision · fantasy, pillars, audience

| ID | Check | Why it matters | Verify | Topic |
| --- | --- | --- | --- | --- |
| GD-01 | Express the player fantasy through an action, obstacle, and consequence. | A playable fantasy can guide system and content choices. | Match the vision to a representative turn or scene and identify what the player actually controls. | [Design pillars](../topics/game-design/foundations/08-pillars-and-player-fantasy.md) |
| GD-02 | Tie target aesthetics to rules and expected play. | The intended experience needs a plausible, testable cause. | Trace one rule through player behavior to an experience claim and compare with a playtest account. | [MDA](../topics/game-design/foundations/01-mda.md) |
| GD-03 | Use pillars to resolve concrete trade-offs. | Priorities guide scope only when they help the team decide what to protect or cut. | Check a disputed feature against the pillars and ask which design choice they determine. | [Design pillars](../topics/game-design/foundations/08-pillars-and-player-fantasy.md) |
| GD-04 | Define the intended audience by motives, play context, and access needs. | The same rule can serve experienced players and obstruct newcomers. | Check recruiting criteria, platform and settings, observed preferences, and the intended first-session demands. | [Player motivation models](../topics/psychology/05-player-motivation-models.md) · [UX and accessibility](../topics/game-design/craft/05-ux-and-accessibility.md) · [Playtest recruitment](../topics/game-design/craft/06-playtesting-and-metrics.md#observe-play-without-giving-away-the-answer) |

## Core loop

| ID | Check | Why it matters | Verify | Topic |
| --- | --- | --- | --- | --- |
| GD-05 | Trace the core action from state and choice through resolution and feedback. | The next decision depends on knowing what changed and why. | Replay a representative action and compare rule resolution, state update, and what the player can perceive. | [Core loops](../topics/game-design/systems/01-core-loops.md) |
| GD-06 | Connect immediate action, session, and longer progression or closure. | State carried across scales gives local choices continuing meaning. | Follow an encounter outcome through session resolution and a later objective, or through the ending of a finite arc. | [Core loops](../topics/game-design/systems/01-core-loops.md) |
| GD-07 | Make failure, retry, stopping, and resumption understandable. | Players need to know their next option and what persists when they stop. | Try loss, voluntary exit, and re-entry. Compare the saved state, carried resources, and displayed expectations. | [Core loops](../topics/game-design/systems/01-core-loops.md) |
| GD-08 | Test whether waiting or upkeep crowds out the intended play. | Repeated low-stakes work can dilute a satisfying decision cycle. | Time decisions, orders, resolution, and waiting in a representative session. Review work players routinely repeat. | [Core loops](../topics/game-design/systems/01-core-loops.md) |

## Decisions

| ID | Check | Why it matters | Verify | Topic |
| --- | --- | --- | --- | --- |
| GD-09 | Give consequential choices credible alternatives with different costs. | Players need a reason to consider more than one action. | Hold the starting state fixed, replay alternatives, and inspect immediate and downstream consequences. | [Interesting choices](../topics/game-design/foundations/06-interesting-choices.md) |
| GD-10 | Reveal enough information for a reasoned choice at commitment. | Intended uncertainty leaves room for inference and response. | Compare what players can see or learn before acting with the conditions the resolver uses. | [Interesting choices](../topics/game-design/foundations/06-interesting-choices.md) |
| GD-11 | Make consequences discernible and carry them into later play. | Players learn which actions matter by observing meaningful effects. | Trace a state change to feedback and a later option. Ask a tester what the original action changed. | [Meaningful play](../topics/game-design/foundations/05-rules-of-play-meaningful-play.md) |
| GD-12 | Test simple strategies for dominance across relevant states. | A reliable shortcut can collapse apparent variety. | Try the same rule of thumb across opening, middle, late, strong, and weak states and compare counterplay. | [Interesting choices](../topics/game-design/foundations/06-interesting-choices.md) |
| GD-51 | Before a commit point, surface foreseeable consequences the player can still prevent. | A loss the player could have read but was never shown feels arbitrary, not earned. | Set up a state where an order leaves a key holding undefended or a pending revolt or deadline ends the session. Check that the warning appears before the commit, names the cause, and leaves the choice to the player. | [Interesting choices](../topics/game-design/foundations/06-interesting-choices.md) · [UX and accessibility](../topics/game-design/craft/05-ux-and-accessibility.md) |

## Progression and pacing

| ID | Check | Why it matters | Verify | Topic |
| --- | --- | --- | --- | --- |
| GD-13 | Name what each milestone adds in mastery, options, power, or content. | Advancing should change what players understand or can do. | Compare milestone and unlock data with choices immediately before and afterward. | [Progression and pacing](../topics/game-design/systems/02-progression-and-pacing.md) |
| GD-14 | Teach skills before combining them under pressure. | Clustered prerequisites can make an otherwise fair challenge opaque. | Trace the prerequisite chain and test independent use of each skill in a new situation. | [Skill atoms](../topics/game-design/foundations/07-skill-atoms-loops-and-arcs.md) |
| GD-15 | Give each gate a purpose and a legible path forward. | An opaque gate obscures whether players need skill, resources, or access. | Approach the gate underprepared, well-prepared, and returning. Check requirements, alternatives, and time to progress. | [Progression and pacing](../topics/game-design/systems/02-progression-and-pacing.md) |
| GD-16 | Pace challenge, novelty, recovery, and closing beats deliberately. | Sustained high demand or long stretches after the outcome is settled can break the intended rhythm. | Compare early, middle, and late sessions and prepared saves. Time rest, meaningful choices, and time to closure. | [Progression and pacing](../topics/game-design/systems/02-progression-and-pacing.md) |
| GD-17 | Explain what survives resets and what gives return play new value. | Returning players need clear expectations and a distinct reason for another run or session. | Compare fresh, failed, advanced, and returning saves for retained state, newly available decisions, and recovery. | [Progression and pacing](../topics/game-design/systems/02-progression-and-pacing.md) |

## Economy

| ID | Check | Why it matters | Verify | Topic |
| --- | --- | --- | --- | --- |
| GD-18 | Document the decision served by each resource and currency. | Resource complexity should create a useful choice. | Match currencies to required and optional spends, competing uses, and the cost of waiting. | [Economy design](../topics/game-design/systems/03-economy-design.md) |
| GD-19 | Reconcile sources, sinks, conversions, trades, caps, and refunds. | An inconsistent ledger can create accidental inflation or losses. | Trace an earn/spend sequence and retry, interruption, or refund. Reconcile balances and look for repeatable positive cycles. | [Economy design](../topics/game-design/systems/03-economy-design.md) |
| GD-20 | Check time to a useful spend and access to essentials under stress. | Average income can hide an early deficit or severe drought. | Model new and experienced saves, alternate spending policies, event surges, and scarce inputs. | [Economy design](../topics/game-design/systems/03-economy-design.md) |
| GD-21 | Verify the effect of changes on existing balances and purchases. | A price, cap, or migration can change the value of previously earned resources. | Run the proposed change against old saves, a refund, tall balances, and discontinued reward items. | [Economy design](../topics/game-design/systems/03-economy-design.md) |

## Balance and multiplayer

| ID | Check | Why it matters | Verify | Topic |
| --- | --- | --- | --- | --- |
| GD-22 | Define viable strategies and accessible counterplay across relevant modes. | Distinct options need situations in which they are worth choosing. | Compare costs, access, and results across matchups, maps, builds, and starting states. | [Balance](../topics/game-design/systems/04-balance.md) |
| GD-23 | Contain snowballing that removes meaningful responses too early. | An early lead can decide a long game if its benefits compound unchecked. | Replay a small lead and a losing position. Trace income, initiative, and when credible comeback choices disappear. | [Balance](../topics/game-design/systems/04-balance.md) |
| GD-24 | Compare balance data in like contexts. | Aggregate pick or win rates can obscure matchup, skill, or availability effects. | Inspect version, mode, map, offered options, skill, and outcome by relevant cohort and replay outliers. | [Balance](../topics/game-design/systems/04-balance.md) |
| GD-25 | Define matchmaking or team rules for low population, absence, and return. | Opponent availability and session reliability shape fairness and access. | Trace rating entry and updates, party or queue composition, disconnects, timeouts, successors, and re-entry. | [Social systems](../topics/game-design/systems/07-social-and-multiplayer.md) |

## Randomness

| ID | Check | Why it matters | Verify | Topic |
| --- | --- | --- | --- | --- |
| GD-26 | Place uncertainty where players can infer, choose, or mitigate. | Randomness can create adaptation or erase the effect of a decision. | Mark inputs drawn before choosing and outputs drawn afterward. Replay a bad outcome and identify a viable response. | [Randomness and uncertainty](../topics/game-design/systems/05-randomness-and-uncertainty.md) |
| GD-27 | Keep forecasts aligned with the actual resolver. | Players need accurate conditional information about consequential outcomes. | Compare displayed odds, bounds, and guarantee conditions with the live rules and sampled outcomes. | [Randomness and uncertainty](../topics/game-design/systems/05-randomness-and-uncertainty.md) |
| GD-28 | Reproduce and inspect extreme seeds and generator edge cases. | Rare combinations can create impossible paths or arbitrary losses. | Save build, config, seed and actions. Replay low-resource starts, unreachable goals, and extreme reward draws. | [Roguelikes and roguelites](../topics/game-design/genres/02-roguelikes-and-roguelites.md) |

## Opponent AI

| ID | Check | Why it matters | Verify | Topic |
| --- | --- | --- | --- | --- |
| GD-29 | Specify what the opponent does for the player experience. | A strong policy alone may yield poor pacing or unreadable threats. | Match the AI's observed priorities and actions to the opponent brief and intended counterplay. | [Opponent AI design](../topics/game-design/systems/06-opponent-ai-design.md) |
| GD-30 | Keep opponent knowledge, bonuses, and telegraphs consistent with the rules. | Players need stable expectations about visible intent and fair asymmetry. | Compare visibility and decisions in replays, verify cues against resolved orders, and inspect difficulty disclosures. | [Opponent AI design](../topics/game-design/systems/06-opponent-ai-design.md) |
| GD-31 | Test opponent policy and difficulty levers independently in fixed states. | Bonuses can mask weak decisions and confuse the cause of defeat. | Run the same save with changed policy, resources, or starting position. Inspect idle turns, illegal moves, loops, and diplomacy. | [Opponent AI design](../topics/game-design/systems/06-opponent-ai-design.md) |

## Onboarding

| ID | Check | Why it matters | Verify | Topic |
| --- | --- | --- | --- | --- |
| GD-32 | Reach the first meaningful decision and payoff with minimal setup. | Early success demonstrates the fantasy and gives a reason to continue. | Observe first launch and count gameplay prerequisites, interruptions, and the point of first independent action. | [Onboarding and tutorials](../topics/game-design/craft/02-onboarding-and-tutorials.md) |
| GD-33 | Teach through safe action, informative failure, and a transfer task. | Following instructions can conceal a weak understanding of the rule. | Watch a first attempt, a retry, and independent use of the same skill in a changed context. | [Onboarding and tutorials](../topics/game-design/craft/02-onboarding-and-tutorials.md) |
| GD-34 | Provide useful hints, an appropriate skip, and a refresher or resume route. | Players bring different skills and may return after long gaps. | Test a new player, a player who skips, and a returning save at a difficult point. | [Onboarding and tutorials](../topics/game-design/craft/02-onboarding-and-tutorials.md) |

## Feel, UX, and accessibility

| ID | Check | Why it matters | Verify | Topic |
| --- | --- | --- | --- | --- |
| GD-35 | Make core inputs responsive and their outcomes recognizable. | Players need to distinguish execution errors from unclear controls. | Inspect input-to-result timing on target hardware and compare success, rejection, and interrupted input feedback. | [Game feel and juice](../topics/game-design/craft/03-game-feel-and-juice.md) |
| GD-36 | Keep the HUD and effect hierarchy readable under load. | Important state and warnings can get lost in decorative feedback. | Test a dense encounter on the smallest supported view with long localized labels and reduced effects. | [UX and accessibility](../topics/game-design/craft/05-ux-and-accessibility.md) |
| GD-37 | Provide equivalent ways to perceive and execute essential actions. | Players use different sensory, motor, and cognitive access paths. | Complete a full task with remapping or supported input alternatives, captions, and non-color state cues. | [UX and accessibility](../topics/game-design/craft/05-ux-and-accessibility.md) |
| GD-38 | Make settings and relevant assists available before the first barrier. | A player must reach the setting before it can help. | Start a fresh save and test settings before timed or demanding input. Change them and confirm the choice survives restart. | [UX and accessibility](../topics/game-design/craft/05-ux-and-accessibility.md) |
| GD-39 | Test difficulty and access barriers as distinct causes of failure. | Tuning an enemy cannot fix unreadable information or unusable inputs. | Compare a stable encounter with a targeted assist and clearer cues. Ask players to explain the blocker. | [Flow and challenge](../topics/psychology/02-flow-and-challenge.md) |

## Narrative

| ID | Check | Why it matters | Verify | Topic |
| --- | --- | --- | --- | --- |
| GD-40 | Align story claims with the behavior the rules encourage. | The narrative promise can lose force when rewarded actions contradict it. | Compare a representative story beat with optimal or repeated play and ask players how they interpret it. | [Narrative design](../topics/game-design/craft/04-narrative-design.md) |
| GD-41 | Carry narrative commitments into readable later consequences. | A choice can matter through relationships, information, or state after branches reconnect. | Trace contrasting choices, rare states, missing prerequisites, and save/resume through the next shared scene. | [Narrative and choice](../topics/game-design/genres/05-narrative-and-choice.md) |

## Monetization and ethics

| ID | Check | Why it matters | Verify | Topic |
| --- | --- | --- | --- | --- |
| GD-42 | Keep the revenue model compatible with promised access and fair play. | Energy gates, ads, or purchasable power can undermine the core experience. | Compare paid and unpaid paths, visible prices and terms, play after depleted energy, and competitive tool access. | [Monetization and live ops](../topics/game-design/systems/08-monetization-and-live-ops.md) · [Monetization playbook](../game-monetization/02-playbook.md) |
| GD-43 | Make declining, taking a break, and returning safe and easy. | Live rewards or social obligations can pressure attendance and spending. | Miss an event, leave a group, dismiss a purchase, and return after a break. Check losses, prompts, and muting or reporting paths. | [Participant control](../topics/ethics/02-ethical-gamification.md#how-to-apply-it) · [Dark patterns](../topics/ethics/01-dark-patterns.md) · [Social moderation](../topics/game-design/systems/07-social-and-multiplayer.md#how-to-apply-it) |
| GD-44 | Audit paid chance and simulated gambling across payment, age, market, and store. | Paid offers and free simulations can trigger different checks. | Apply the paid-offer disclosure checks to the live offer, and verify classification for simulated gambling even without payment or cash-out. | [Loot-box law](../topics/ethics/03-loot-boxes-and-monetization-law.md) |
| GD-45 | Protect minors at contact, data sharing, spending, and stopping points. | Shared devices and invitations can expose features despite intended age restrictions. | Exercise child and age-unknown profiles, guardian settings, block and report, checkout, and immediate exit at a time limit. | [Minors and wellbeing](../topics/ethics/04-minors-and-wellbeing.md) |
| GD-52 | Verify the age rating and storefront review for the release build. | Content and interactive features affect declarations and release decisions. | For each market and storefront, check baseline content, interactive features, ratings, review status, and who will reassess after changes. | [Release check](04-game-concept-procedure.md#release-check) |

## Scope and production

| ID | Check | Why it matters | Verify | Topic |
| --- | --- | --- | --- | --- |
| GD-46 | Check that differentiation survives in the smallest playable scope. | An expensive content promise can obscure the distinctive decision worth testing. | Trace the main differentiator to a playable scenario, a relevant genre convention, and its necessary dependencies. | [Prototyping and scope](../topics/game-design/craft/08-prototyping-and-scope.md) |
| GD-47 | Budget delivery and upkeep against the team's capacity and timeline. | Localization, accessibility, balancing, moderation, and live content compete for the same resources. | Check owners, estimates, recurring costs, dependencies, and what can be cut while keeping the pillars. | [Prototyping and scope](../topics/game-design/craft/08-prototyping-and-scope.md) |
| GD-48 | Plan the cheapest valid test for each major risk and document the rules a teammate needs. | Small tests resolve design uncertainty before scope or production spending increases. | Inspect the risk list, test order, required fidelity, representative trace, responsible owner, and pass/revise/stop criteria. | [Prototyping and scope](../topics/game-design/craft/08-prototyping-and-scope.md) · [Prototype planning](04-game-concept-procedure.md#8-prioritize-risks-and-prototypes) · [Design documents](../topics/game-design/craft/07-design-documents.md) |
| GD-53 | In a 3D game, derive level dimensions from metrics measured in the running build. | Later camera or movement changes silently break jumps, cover, and doorways. | Walk the metrics test map on the current build and compare it with the metrics sheet. | [Level design](../topics/game-design/craft/01-level-design.md#lock-the-metrics-in-a-test-map) |

## Playtesting

| ID | Check | Why it matters | Verify | Topic |
| --- | --- | --- | --- | --- |
| GD-49 | Observe representative players on a specified build and neutral tasks. | Recruitment and coaching affect the play patterns the test can reveal. | Check participant criteria, settings and starting state, consent, moderator script, interventions, and recorded observations. | [Playtesting and metrics](../topics/game-design/craft/06-playtesting-and-metrics.md) |
| GD-50 | Tie observations and metrics to a revision decision and retest. | Evidence matters when the team can act on it and check the effect. | Match each test question to a metric definition, evidence threshold, planned decision, and comparable follow-up. | [Playtesting and metrics](../topics/game-design/craft/06-playtesting-and-metrics.md) |
