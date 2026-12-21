# Playtesting and metrics

**Reviewed:** 2026-12-20 · **Applies to:** both · **Level:** practice

> Playtesting observes people using a build to answer a design question. Telemetry measures behavior across
> sessions and helps locate problems worth observing. Pick a method based on the decision it needs to inform,
> and define what evidence will make you change the design.

## The idea

*Games User Research* (2018), edited by Anders Drachen, Pejman Mirza-Babaei, and Lennart E. Nacke, covers
methods for studying players and translating findings into production decisions. Usability, balance, and
enjoyment are different questions. A player can enjoy an unbalanced match, and a legible interface can
support an uninteresting decision.

| Research goal | Ask and observe | Useful supporting evidence |
| --- | --- | --- |
| Usability | Can players complete the intended task unaided? Observe their path, errors, expectations, and recovery. | Completion with or without help, retries, and observed friction points. |
| Balance | Do options produce distinct viable outcomes under the intended conditions? Compare positions, skill levels, and practiced strategies. | Replays, choice and outcome data, matchup and start-position comparisons. |
| Enjoyment | Which moments deliver the intended experience? Let players play at their own pace and ask about concrete highs, lows, and reasons. | Voluntary replay or continuation, open responses, and a short post-session survey. |

Internal tests are good for build stability, reproducible scenarios, and rapid checks among people who already
know the rules. Friends and family can help rehearse logistics and surface obvious problems. Their
relationship with the developer and familiarity with the project can affect their feedback. External tests
with target players are essential when prior knowledge, genre experience, or access needs matter.

## How to apply it

### Observe play without giving away the answer

1. **Write a decision and a research question.** Decide whether you need to change a specific cue, rule,
   or scenario. Write what you expect to see, evidence that would challenge the expectation, and what you
   will compare in the next build.
2. **Choose participants and conditions.** Recruit for the relevant genre knowledge, device, and access
   needs. Record the build and starting state. Ask for consent before recording, minimize retained
   personal data, and give participants a way to stop.
3. **Give a goal in neutral terms.** Describe the situation without naming the controls or the expected
   solution. For a usability task, invite participants to think aloud about what they notice and expect.
   When pacing, pressure, or enjoyment is central, let them play uninterrupted and ask about specific moments
   afterward.
4. **Watch how they recover.** Use neutral prompts such as asking what they expected to happen. Intervene
   only at the agreed stopping point or when the session requires it. Record every assist. Keep direct
   observations separate from possible causes and suggested fixes.
5. **Ask a short, consistent survey.** Tie items to the study goal, label the response scale, and give
   participants room to describe a moment in their own words. Discuss confusing terms. Compare responses
   from comparable tasks and use small samples to generate hypotheses for further study.
6. **Make a decision and retest.** Prioritize blocked paths and recurring failures. Verify a fix with fresh
   participants when learning the previous version would change the result. Keep the notes linked to the
   exact build and task.

### Define events, funnels, and retention

Write an event dictionary with trigger, player or session identifier, build, permitted properties, and
eligible population. Check for duplicate, missing, and out-of-order events. Use an authoritative outcome
for completion where possible. Test offline recovery and reinstalls when they affect identity or timing.
Limit event collection to what answers the study questions.

A funnel follows an eligible cohort through ordered milestones, such as a match becoming available,
starting, resolving, and a later independent match starting. Pick the completion window, show the count at
each step, and specify whether the denominator is the first step or the previous step. For tutorial skips
and resumptions, define the valid alternate path so it is counted deliberately.

For exact-day retention, choose the cohort entry event and a day boundary. Each rate divides eligible
cohort members who returned on the specified day by the number of cohort members old enough to have reached
it. D1, D7, and D30 commonly mean returns on days one, seven, and thirty after entry, as illustrated in
GameAnalytics' 2026 report. Define what qualifies as a return. Report rolling retention, which can count
returns on that day or later under a defined observation window, as a separate metric. Label calendar-day
and elapsed-time windows, acquisition segments, and platform changes.

As of December 2026, these published mobile-game figures illustrate how different vendor samples can produce
different reference points. Set release targets using the behavior and business model of your own game.

| Source and observation window | D1 | D7 | D30 |
| --- | ---: | ---: | ---: |
| GameAnalytics, 2026 report, 2025 global mobile data, approximate median game | 22% | Just under 4% | 0.68–0.79% |
| Adjust, 2026 report, 2025 global gaming-app sample, all games line | 27% | 13% | 5% |

Compare your own cohorts first. Match the return definition, window, acquisition mix, region, platform,
genre, and aggregation method before using an external figure. A finite premium game can deliver its
intended experience and have a very different pattern from a game designed around frequent returns.

### Run experiments when traffic and design allow

Randomly assign eligible players to stable variants. Assign at a larger shared unit, such as a party, when
one person's variant would affect another's experience. Define the outcome, guardrails, smallest effect worth
acting on, sample size, observation window and stopping rule before starting. Use a valid sequential method
if routine interim decisions are needed.

Check assignment, event parity, actual exposure, and sample ratio mismatch. A mismatch between observed and planned
assignment proportions can expose bugs or selective missing data, as documented by Fabijan and colleagues (2019).
Pair event traces with observations of what users do and understand. Vary one component when the decision requires
attributing its effect. Report uncertainty and account for multiple comparisons.

For app interventions, use [Gamification evidence](../../psychology/06-gamification-evidence.md#how-to-apply-it)
to choose a comparable core task, interpret early and later effects, and account for attrition and
post-incentive follow-up.

### Keep the process small

A solo developer can start with one build, a defined task, local logs, a simple observation sheet, and a
small round of external play. Follow with a targeted revision and another round. Use event counts and
session traces to locate problems before adding a dashboard. If traffic cannot support the planned
experiment, combine replays, think-aloud sessions, and a before/after cohort comparison described as
observational. Preserve a brief record of the decision and the evidence.

**Produce** a test plan, a dated issue log, and any metric definitions needed to reproduce the conclusion.

## Worked example

**Hypothetical roguelite deckbuilder for PC and mobile.** Players often stall before their first useful
decision, so the team tests whether enemy intent is legible. The task is to get through a fight. The
moderator watches what players inspect before choosing a card and whether they predict the enemy's action.
Afterward, players explain a specific turn. The team records which players received help and whether they
use the same information on a later unaided turn.

The build logs first encounter ready, first card committed, encounter resolved, and the next encounter
started, with an explicit opportunity to skip guidance. If players see the intent but misunderstand its
consequence, revise the cue and check it in an external session. To investigate balance, separately compare
card choices and outcomes by encounter and experience level. The same completion drop could reflect a
confusing cue, difficult combat, a crash, or loss of interest. The team checks those possibilities with
observations and diagnostics before choosing what to change.

## Evidence and limits

The research handbook provides methods and cases for planning studies, recruiting, and interpreting
results. Think-aloud helps reveal reasoning in a usability task but can change the pace and experience of
play. Survey responses reflect what participants are willing and able to report. Telemetry can show a
pattern without revealing what motivated it.

Vendor benchmarks are observational aggregates of their respective samples. Few sessions can reveal concrete
barriers. Estimating how common a barrier is, measuring a small effect, or attributing a change to a design
requires suitable data and a study design fit for that inference.

## Common mistakes

- Playing coach during a test and recording the resulting success as unaided.
- Recruiting only experienced colleagues for a first-session study.
- Treating downloads, accounts, installs, and eligible players as interchangeable denominators.
- Declaring a winner after repeated unplanned peeks or inspecting only a favorable segment.
- Optimizing session length or returns when the intended outcome is meaningful completion.

## When not to use it

- Avoid moderated narration during tests of fear, timing, or absorption when talking would disrupt the experience.
- Skip a live A/B test when traffic is insufficient or one variant could deny a necessary access feature.
- Use direct task observation before broad telemetry when the build is unstable or the diagnostic question is narrow.

## Related

- [Onboarding and tutorials](02-onboarding-and-tutorials.md) for first-session funnels and transfer checks.
- [Balance](../systems/04-balance.md) for reading choices and outcomes by matchup.
- [UX and accessibility](05-ux-and-accessibility.md) for testing barriers across full player journeys.
- [Prototyping and scope](08-prototyping-and-scope.md) for deciding what a test needs to contain.
- [Level design](01-level-design.md#check-that-players-can-find-the-way) for wayfinding checks and blockout gates.

## Sources

- Anders Drachen, Pejman Mirza-Babaei, and Lennart E. Nacke, eds., [*Games User Research*](https://academic.oup.com/book/26677) (1st ed., Oxford University Press, 2018, DOI 10.1093/oso/9780198794844.001.0001) — research methods, production use, and affordable research for small teams.
- Kate Moran, [*Usability Testing 101*](https://www.nngroup.com/articles/usability-testing-101/) (Nielsen Norman Group, 2019) — tasks, moderation, and observing participants.
- Tomas Hubka, [*2026 Mobile & PC Gaming Benchmarks*](https://www.gameanalytics.com/reports/2026-mobile-pc-gaming-benchmarks) (GameAnalytics, 2026) — vendor benchmarks based on 2025 telemetry.
- Adjust, [*Mobile App Trends: 2026 Edition*](https://a.storyblok.com/f/47007/x/8e101e06f9/mobile-app-trends-2026.pdf#page=21) (2026) — global gaming-app retention from Adjust's sample.
- Aleksander Fabijan et al., [*Diagnosing Sample Ratio Mismatch in Online Controlled Experiments*](https://exp-platform.com/Documents/2019_KDDFabijanGupchupFuptaOmhoverVermeerDmitriev.pdf#page=1) (KDD, 2019, DOI 10.1145/3292500.3330722) — diagnosing unexpected assignment proportions.
- Iavor Bojinov and Somit Gupta, [*Online Experimentation: Benefits, Operational and Methodological Challenges, and Scaling Guide*](https://hdsr.mitpress.mit.edu/pub/aj31wj81/release/1) (*Harvard Data Science Review*, 2022, DOI 10.1162/99608f92.a579756e) — experiment design, implementation, and interpretation pitfalls.
