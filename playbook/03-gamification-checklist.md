# Gamification checklist

Apply the checks to a named product kind, audience, phase, workflow, and version. For each item record **met**, **gap**, **unknown**, or **inapplicable** and cite a code/config location, screen and state, data slice, or research observation. Mark a gap only if the expected behavior or protection is missing or fails in the inspected scope. Use source coverage and reproducible paths to support an absence finding. [Player journey](../topics/gamification/02-player-journey-and-game-thinking.md)

Derive priority from the [proportion matrix](01-proportion-matrix.md) for the applicable kind. Treat a missing essential function as a gap even when its usual implementation is replaceable. Report a recommended absence when it addresses a diagnosed barrier. For checks with no mechanic column, use the rating of the affected mechanic or the criticality of the user task when the issue is about the underlying workflow. Consider affected users, frequency, consequence, and evidence. Gate failures block the mechanic at any fit rating. Use the same evidence standard when auditing something present or proposing an addition. [Elements catalog](../topics/gamification/07-gamification-elements-catalog.md) · [Ethical gamification](../topics/ethics/02-ethical-gamification.md)

## Objectives and behaviors

| ID | Check | Why it matters | Verify | Topic |
| --- | --- | --- | --- | --- |
| GAM-01 | Link the business objective to a participant-endorsed outcome. | The game layer needs a benefit the participant can recognize. | Compare the product brief and success dashboard with interview goals and actual task outputs. | [6D](../topics/gamification/04-werbach-6d-and-player-centered-design.md) |
| GAM-02 | Define each behavior by actor, action, opportunity, and observable success. | A precise behavior lets the team test a change where it matters. | Trace the task's eligibility and completion rules and check how the event fires. | [Fogg B=MAP](../topics/gamification/06-fogg-behavior-model.md) |
| GAM-03 | Give credit only for behavior that meets a quality condition. | A score can reward work that undermines the objective. | Replay duplicate, trivial, aborted, and low-quality actions against the award rule and inspect samples of actual work. | [Meaningful gamification](../topics/gamification/08-meaningful-gamification-and-critiques.md) |
| GAM-04 | Diagnose motivation, ability, and prompt for each target behavior. | Each barrier calls for a different intervention. | Observe an eligible attempt, compare a simpler action or better cue, and inspect where completion fails. | [Fogg B=MAP](../topics/gamification/06-fogg-behavior-model.md) |
| GAM-05 | Tie each added mechanic to a specific barrier and an existing plain-flow comparison. | This keeps the intervention proportionate and testable. | Trace the mechanic to its behavioral hypothesis and compare both paths with equivalent core functionality. | [6D](../topics/gamification/04-werbach-6d-and-player-centered-design.md) |

## Users and motivation

| ID | Check | Why it matters | Verify | Topic |
| --- | --- | --- | --- | --- |
| GAM-06 | Ground HEXAD motive hypotheses in actual goals, roles, and choices. | People can pursue several motives and shift between them. | Compare stated hypotheses with interviews or observed choices across feasible alternatives. | [HEXAD](../topics/gamification/03-hexad-user-types.md) |
| GAM-07 | Give users control over their goals, cadence, and participation. | Choice helps a person act for reasons they endorse. | Change a goal, slow the cadence, and complete the task with the game layer declined. | [Self-Determination Theory](../topics/psychology/01-self-determination-theory.md) |
| GAM-08 | Let users recognize real improvement and choose whether to seek support. | Competence and relatedness can sustain involvement when a reward fades. | Compare feedback after a retry and the solo and supported paths. Ask users what they improved. | [Self-Determination Theory](../topics/psychology/01-self-determination-theory.md) |
| GAM-09 | Check Octalysis drives and both balances by journey phase. | Pressure or an acquisition incentive can crowd out ongoing value. | Trace phase-specific features to the scorecard and check motives against observed actions and what users report. | [Octalysis](../topics/gamification/01-octalysis.md) |

## Journey

| ID | Check | Why it matters | Verify | Topic |
| --- | --- | --- | --- | --- |
| GAM-10 | Match the Discovery promise to the actual first useful action. | Users can judge fit before committing effort or data. | Compare the listing or landing page with first-run steps, actual paywalls, and optional permissions. | [Player journey](../topics/gamification/02-player-journey-and-game-thinking.md) |
| GAM-11 | Make the first win a useful result in the user's own task. | A completed tutorial or account setup can obscure whether someone got value. | Observe a newcomer and confirm the success event matches a completed core action. | [Player journey](../topics/gamification/02-player-journey-and-game-thinking.md) |
| GAM-12 | Remove unnecessary setup and give newcomers a recoverable first attempt. | Early barriers can prevent users from experiencing the core benefit. | Start with a fresh account, decline optional inputs, make an error, and try again using the feedback. | [Onboarding and tutorials](../topics/game-design/craft/02-onboarding-and-tutorials.md) |
| GAM-13 | Close a repeatable learning loop around an actual recurring need. | Feedback and practice make another useful action worthwhile. | Trace cue, choice, action, result, feedback, and next eligible occasion on successive attempts. | [Player journey](../topics/gamification/02-player-journey-and-game-thinking.md) |
| GAM-14 | Match scaffolding to skill and remove it when users can act independently. | Challenges can build competence as ability grows. | Compare novice and experienced paths, available hints, retries, and independent performance in a new situation. | [Flow and challenge](../topics/psychology/02-flow-and-challenge.md) |
| GAM-15 | Give experienced users optional depth or clear closure. | Mastery or finishing the job can satisfy the original need. | Use an advanced account and inspect self-directed goals, contribution paths, and how completion is communicated. | [Player journey](../topics/gamification/02-player-journey-and-game-thinking.md) |
| GAM-16 | Make return after a break legible and voluntary. | Resumption depends on knowing where to start and what still counts. | Miss a cycle, reopen the flow, and check saved work, changed rules, and the next suitable action. | [Ethical gamification](../topics/ethics/02-ethical-gamification.md) |

## Mechanics · points, recognition, and progression

| ID | Check | Why it matters | Verify | Topic |
| --- | --- | --- | --- | --- |
| GAM-17 | Explain what points or XP represent and when they are credited. | A score informs progress only when its rules and meaning are legible. | Compare the label with award conditions. Replay a request after reconnecting and check for duplicate credit and duplicate tracking events. | [Elements catalog](../topics/gamification/07-gamification-elements-catalog.md) · [Economy and retries](../topics/game-design/systems/03-economy-design.md#how-to-apply-it) · [Event integrity](../topics/game-design/craft/06-playtesting-and-metrics.md#define-events-funnels-and-retention) |
| GAM-18 | Attach badges to achievements users value and let users control visibility. | Recognition can record accomplishment or create unwanted exposure. | Inspect badge criteria, public views, profile controls, and the path to hide a badge. | [Elements catalog](../topics/gamification/07-gamification-elements-catalog.md) |
| GAM-19 | Set level thresholds around useful milestones and justify each unlock. | Gates should signal readiness or increase meaningful options. | Read threshold and unlock rules. Compare progression through ordinary use, grinding, and an experienced user's first visit. | [Progression and pacing](../topics/game-design/systems/02-progression-and-pacing.md) |
| GAM-20 | Use a progress meter with a truthful endpoint and actionable next step. | A bounded, legible goal helps users plan. | Check the denominator, skipped and optional steps, text alternatives, and what completion actually demonstrates. | [Elements catalog](../topics/gamification/07-gamification-elements-catalog.md) |

## Mechanics · goals, streaks, and time limits

| ID | Check | Why it matters | Verify | Topic |
| --- | --- | --- | --- | --- |
| GAM-21 | Give each quest or challenge a meaningful goal, choice, and finish. | A bounded activity can turn an overwhelming task into feasible practice. | Walk a normal attempt and a failure. Check the criteria, challenge range, retry, and alternative path. | [Elements catalog](../topics/gamification/07-gamification-elements-catalog.md) |
| GAM-22 | Let streaks follow a chosen cadence with a clear way to resume. | Rigid streaks can undermine rest, recovery, and voluntary return. | Test planned breaks, missed opportunities, rest days, time zones, and settings. Inspect whether history survives. | [Elements catalog](../topics/gamification/07-gamification-elements-catalog.md#progress-and-recognition) · [Cadence and interruption tests](../topics/ethics/02-ethical-gamification.md#how-to-apply-it) |
| GAM-23 | Use timers and scarcity only for real constraints or optional challenges. | A countdown can distort a decision when the constraint is artificial or unclear. | Compare offer or task timing with authoritative rules and restart the flow. Check that speed belongs to the skill in a timed mode. Try untimed play, extension, or pause where applicable. | [Dark patterns](../topics/ethics/01-dark-patterns.md) · [Elements catalog on timers](../topics/gamification/07-gamification-elements-catalog.md#goals-access-and-rewards) · [Casual mobile and quiz timing](../topics/game-design/genres/04-casual-mobile-idle-and-quiz.md) |
| GAM-24 | Bound loss mechanics and preserve earned work and essential access. | Threatened loss can coerce return or payment. | Simulate absence, failure, and declining a paid recovery. Check state, public visibility, and access on return. | [Ethical gamification](../topics/ethics/02-ethical-gamification.md) |

## Mechanics · currency, collections, and variable rewards

| ID | Check | Why it matters | Verify | Topic |
| --- | --- | --- | --- | --- |
| GAM-25 | Make earn, spend, conversion, expiry, and refunds legible for each currency. | Users need to understand balances and real costs before committing. | Reconcile grants and spends, then trace cash cost from an empty wallet and after a refund. | [Economy design](../topics/game-design/systems/03-economy-design.md) |
| GAM-26 | Give a collection clear ways to obtain items and a viable choice to leave it incomplete. | Discovery is easier to enjoy when missing items carry limited costs. | Inspect duplicate rules, gated items, expiry, and any reward for completing the full set. | [Elements catalog](../topics/gamification/07-gamification-elements-catalog.md) |
| GAM-27 | Bound mystery rewards and make the useful result predictable. | Optional surprise can coexist with a clear stopping point. | Trace the reward table through repeated disappointing outcomes, including the cost and any barriers to stopping. | [Variable rewards](../topics/psychology/03-reinforcement-and-variable-rewards.md) |

## Mechanics · narrative and expression

| ID | Check | Why it matters | Verify | Topic |
| --- | --- | --- | --- | --- |
| GAM-28 | Connect narrative or theme to the activity's actual purpose. | Context can explain why choices matter or burden a simple workflow. | Try the task with the story and through the fast path. Ask users what the framing helped them understand. | [Meaningful gamification](../topics/gamification/08-meaningful-gamification-and-critiques.md) |
| GAM-29 | Keep avatars and customization expressive, optional, and controllable. | People need useful defaults and control over their appearance and audience. | Skip setup, edit a choice, preview a public view, and verify core access when using defaults. | [Elements catalog](../topics/gamification/07-gamification-elements-catalog.md) |

## Feedback and prompts

| ID | Check | Why it matters | Verify | Topic |
| --- | --- | --- | --- | --- |
| GAM-30 | Give timely feedback that explains the result and the next viable action. | Users learn by connecting what they did to a visible outcome. | Trigger success, partial success, and error states. Ask a user to explain the result and recover. | [Skill atoms](../topics/game-design/foundations/07-skill-atoms-loops-and-arcs.md) |
| GAM-31 | Keep feedback legible when celebrations, animation, or audio are disabled. | Essential information must survive settings and different access needs. | Use reduced motion, mute, and supported assistive technology through a first win and a failure. | [UX and accessibility](../topics/game-design/craft/05-ux-and-accessibility.md) |
| GAM-46 | Provide equivalent ways to take part, earn credit, and recover across disability, device, language, and schedule differences. | A legible interface can still deny people a fair chance to progress. | Walk entry, scoring, and retry or dispute with users on supported devices and assistive technology, including a screen reader and reduced motion. Check that visual rewards have a text equivalent and that adjustable or untimed, asynchronous, or private routes give equivalent credit when speed or public display is optional. Compare access across languages, connection quality, and shifts. Use WCAG for web conformance and test equivalent participation in the product. | [W3C WCAG 2.2 (2023)](https://www.w3.org/TR/2023/REC-WCAG22-20231005/) · [UX and accessibility](../topics/game-design/craft/05-ux-and-accessibility.md) |
| GAM-32 | Deliver reminders at eligible moments and honor mute, quiet hours, and withdrawal. | A prompt needs to arrive when the user can act and wants the cue. | Test enabled, denied, muted, inactive, withdrawn, and resumed accounts, including a queued prompt crossing into quiet hours. Check delivery and destination. | [Fogg B=MAP](../topics/gamification/06-fogg-behavior-model.md) · [Hook Model on quiet hours](../topics/gamification/05-hook-model.md#indistractable) · [Participant control](../topics/ethics/02-ethical-gamification.md#how-to-apply-it) |

## Social

| ID | Check | Why it matters | Verify | Topic |
| --- | --- | --- | --- | --- |
| GAM-33 | Define comparable terms and opt-in visibility for global leaderboards. | An absolute rank can hide unequal opportunities and discourage newcomers. | Check score windows, eligibility, exposure, privacy, and performance among new and low-ranked users. | [Elements catalog](../topics/gamification/07-gamification-elements-catalog.md) |
| GAM-34 | Compare friends or cohorts only on fair, understandable terms. | Useful reference groups need comparable opportunities and consensual sharing. | Check invitations, cohort entry, resets, private use, and what the grouping exposes. | [Elements catalog](../topics/gamification/07-gamification-elements-catalog.md) |
| GAM-35 | Give teams and peer features a genuine collaborative benefit. | Users need a reason to cooperate and a viable path during absence. | Walk a shared task, an unanswered invitation, and a member leaving. Check recognition and workload. | [Social systems](../topics/game-design/systems/07-social-and-multiplayer.md) |
| GAM-36 | Make consent, block, report, moderation, and exit work where interaction occurs. | People need control at the point of unwanted contact or disclosure. | Test both sides of blocked contact and reports, and inspect moderator access, escalation, and response. | [Social systems](../topics/game-design/systems/07-social-and-multiplayer.md) |

## Ethics and law

| ID | Check | Why it matters | Verify | Topic |
| --- | --- | --- | --- | --- |
| GAM-37 | Make accepting, refusing, and reversing consequential choices clear. | Informed decisions require visible costs and real control. | Compare defaults, steps, re-prompts, confirmation, and recovery after an error on both paths. | [Dark patterns](../topics/ethics/01-dark-patterns.md) |
| GAM-38 | Minimize visibility and preserve meaningful consent in required workflows and finance. | Data exposure or incentives can turn compliance or transactions into a contest. | Compare user, coworker, and supervisor views. For finance, trace any cue or reward to what the user pays, discloses, or risks. | [Workplace consent](../topics/ethics/02-ethical-gamification.md#workplace-participation-and-surveillance) · [Finance fit](01-proportion-matrix.md#apps) · [Robinhood transaction incentives](../gallery/apps/07-robinhood.md) · [Dark-pattern audit](../topics/ethics/01-dark-patterns.md) |
| GAM-39 | Bound black-hat pressure and make continuation and stopping voluntary. | Urgency, uncertainty, and threatened loss can push use beyond intent. | Review pressure after lapses, repeated offers, and declining to return. Check guardrails and owner. | [Ethical gamification](../topics/ethics/02-ethical-gamification.md) |
| GAM-40 | Apply age-appropriate protections wherever minors can reach the mechanic. | Age, family devices, and contact routes change the effect of defaults and offers. | Walk child and age-unknown profiles, shared-device switch, profiles, invitations, purchase controls, and immediate exit. | [Minors and wellbeing](../topics/ethics/04-minors-and-wellbeing.md) |
| GAM-41 | Review paid chance and simulated gambling for every market and store. | The offer determines disclosure requirements, and a free simulation can still affect classification. | Apply the dated rules to the actual mechanic, including free simulations without cash-out. | [Loot-box law](../topics/ethics/03-loot-boxes-and-monetization-law.md) |

## Measurement

| ID | Check | Why it matters | Verify | Topic |
| --- | --- | --- | --- | --- |
| GAM-42 | Define a primary outcome, baseline, eligible denominator, and observation window. | A metric is interpretable when the counted behavior and opportunity are explicit. | Check the event schema, sample traces, duplicate and offline handling, and reporting query. | [Playtesting and metrics](../topics/game-design/craft/06-playtesting-and-metrics.md) |
| GAM-43 | Use a credible comparison that holds core functionality constant. | Design changes and exposure can explain an apparent mechanic effect. | Inspect assignment, a comparable control or baseline, equivalent instrumentation, and confounders. | [Gamification evidence](../topics/psychology/06-gamification-evidence.md) |
| GAM-44 | Compare early performance, recurring task cycles, and follow-up. | Novelty can raise short-term activity while the desired outcome fades. | Check early and later estimates on comparable windows, attrition, and outcomes after the incentive ends where feasible. | [Gamification evidence](../topics/psychology/06-gamification-evidence.md) |
| GAM-45 | Monitor harms and define when to revise, pause, or remove the mechanic. | Task quality, autonomy, and wellbeing matter alongside participation. | Inspect guardrail definitions, segments, complaint and opt-out reporting, thresholds, and the owner's action plan. | [Ethical gamification](../topics/ethics/02-ethical-gamification.md) · [Guardrails and attrition](../topics/psychology/06-gamification-evidence.md#measure-time-value-and-harm) |
