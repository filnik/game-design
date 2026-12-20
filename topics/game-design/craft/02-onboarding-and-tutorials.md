# Onboarding and tutorials

**Reviewed:** 2026-12-20 · **Applies to:** both · **Level:** practice

> Onboarding helps people perform a meaningful first action and understand what happened.
> Teach through a small, safe use of the real system, then ask for independent use.
> Build the first session around the player's or user's goal and put advanced instruction where it becomes relevant.

## The idea

A tutorial teaches a particular skill. Onboarding covers the path from arrival to enough understanding and
confidence to continue. A tutorial can be part of it, alongside controls, accessibility settings, sign-in when
needed, and the first meaningful result. Start by naming what someone came to do.

In Nintendo's *Iwata Asks* interview (2009), Shigeru Miyamoto describes how the opening of *Super Mario Bros.*
makes jumping useful right away. Landing on the Goomba reveals how to defeat it. The game teaches the
power-up by letting the mushroom rebound toward Mario, so a player who tries to avoid it can still see
Mario grow on contact. Miyamoto revisits the design of World 1-1 in
Eurogamer's 2015 video interview. The placement of objects and their reactions carry the lesson.

In the 2007 *Portal* developer commentary, Kim Swift recalls that seeing the player character through a
portal helped playtesters grasp what a portal does. Kerry Davis describes a room where the player has to enter
an orange portal, correcting the assumption that orange portals are always exits. Chris Chin describes
adding earlier chambers when an energy-ball puzzle introduced too many concepts together. These are examples
of testing a particular misconception and changing the playable setup to address it.

## How to apply it

### Plan the first session

1. **Define the first win.** Write a result the person would recognize as progress. It could be winning a
   fight using a deliberate card choice, recalling a phrase in a new context, or seeing a saved expense ready
   for review. Decide which project-specific skill makes that result possible.
2. **Map prerequisites.** Identify the controls, concepts, permission, and prior knowledge for each action.
   Assign each essential concept a place to learn it. Defer account setup, preferences, and advanced systems
   that can safely wait. Surface access needs before the first task, including readable text and control options.
3. **Teach one new mechanic at a time.** Give a goal, let the person act, and show a readable consequence.
   Keep the cost of failure low and shorten the retry path. A new mechanic can combine with familiar ones once
   you know those prerequisites are understood.
4. **Ask for transfer.** Change the context and see whether the person uses the mechanic without the original
   prompt. Use the same icon, label, and control as the rest of the product. Record how you will distinguish
   independent success, a lucky outcome, and success after a hint.
5. **End at a useful stopping point.** Save progress, make the next step visible, and let users leave. Test
   that resuming after an interruption restores the current task and any partially entered data.

### Supply help where the decision happens

| Situation | Design response |
| --- | --- |
| The player has yet to find a relevant control | Start with a visible affordance and a nearby example. Add a contextual prompt when the action is available and the player has a reason to take it. |
| The player is repeating an ineffective attempt | Offer an optional hint that directs attention to the relevant state. Reveal the exact action or a worked example if the player asks for more help. |
| The player has demonstrated the skill or wants to skip | Offer Skip or a short competence check. Preserve access to replay, help, and settings. Route skipped users to a safe next step with recoverable guidance. |
| The app has an empty state | Explain what belongs there and give an action that can create a real first item. If the state is empty because a filter, access setting, or error is involved, explain that cause and offer recovery. |
| The app has advanced settings or permissions | Use progressive disclosure. Put the everyday choice up front and make advanced controls discoverable. Explain a needed permission at the point of use and offer available alternatives if declined. |

A hint can interrupt someone who is exploring or using assistive input. Trigger it from task context and
repeated evidence of a blocker when possible. Let the player dismiss, pause, or request it. Avoid using time
alone as a proxy for confusion.

### Instrument and observe

Outline a funnel such as **first task available → first attempt → success → independent transfer**. Define
the eligible cohort and the time window, then show both the count at each step and the conversion from the
previous step. Record skipped, resumed, and assisted paths so their effects remain visible. Distinguish an
explicit exit from a session with missing events, interrupted network access, or a crash.

Use time to the first win, retries, and hint use as diagnostic signals. Look at failure reasons and the first
point where a player loses track of the goal. Compare relevant cohorts such as newcomers and returning players
or touch and controller input. A drop in time to completion can coexist with weaker unaided transfer, so
review both before calling a tutorial change successful.

**Produce** a first-session flow, a skill-to-practice table, a plan for hints and skipping, and an event
specification with the cohort, step meanings, and transfer check.

## Worked example

**Hypothetical roguelite deckbuilder for PC and mobile.** The first fight teaches the player to read enemy
intent and spend energy on defense or attack. A starting hand gives them a useful response and the threat
displays its consequence before the turn ends. The opponent then changes intent on a later turn. The test is
whether a new player adjusts their choice without a card highlight. If they keep attacking, a hint points to
the intent preview and can then show what playing a defense card would change. Returning players can skip
instruction and reopen it in the encounter help.

**Hypothetical language-learning app for adults.** An empty practice screen offers a short everyday phrase
task before preferences and optional reminders. The app plays the phrase with a readable transcript, lets the
learner respond, and shows what their response means. Later in the same session, a new context checks
recognition. If microphone access is declined, the learner can continue with listening and text. Measure
whether learners reach a usable practice result and can recognize the phrase unaided. Opening a welcome card
and enabling notifications are separate events.

## Evidence and limits

Nintendo's interview and Valve's commentary document decisions that those teams made. The stories help
generate hypotheses about how to teach through space and feedback. Test each hypothesis with the intended
game, input method, and audience.

The Nielsen Norman Group articles are practitioner guidance on presenting complex choices and making
an empty interface actionable. Usability observations can identify what a person misunderstood. Funnel
events locate points worth observing, while a transfer task provides evidence about learning. Retention can
change with substantial factors outside the tutorial, including acquisition mix and technical performance.

## Common mistakes

- Counting dismissed instruction panels as learned skills.
- Presenting vocabulary and exceptions before the person has a task that needs them.
- Following guided success with a much harder task that tests several new things together.
- Blocking experienced users in a replayed tutorial or hiding help after they skip.
- Treating time spent on a screen as confusion without observing what people were doing.

## When not to use it

- Skip a mandatory walkthrough when the interface is familiar and the first action is reversible.
- Use explicit instructions and a safe practice environment when discovery could cause real loss,
  expose private information, or trigger an irreversible action.
- Let curiosity lead when discovery is part of the promised play, with optional help for genuine stalls.

## Related

- [Level design](01-level-design.md) for building teaching into space and challenge.
- [UX and accessibility](05-ux-and-accessibility.md) for sensory, input, and cognitive access before play starts.
- [Playtesting and metrics](06-playtesting-and-metrics.md) for observation, event definitions, and funnels.
- [Player journey and game thinking](../../gamification/02-player-journey-and-game-thinking.md) for deciding what belongs in the first session.

## Sources

- Satoru Iwata and Shigeru Miyamoto, [*Letting Everyone Know It Was a Good Mushroom*](https://iwataasks.nintendo.com/interviews/wii/nsmb/0/3/) (*Iwata Asks*, Nintendo, 2009) — Miyamoto on how the opening encounter and mushroom teach through play.
- Shigeru Miyamoto, [*Miyamoto on World 1-1: How Nintendo Made Mario's Most Iconic Level*](https://www.youtube.com/watch?v=zRGRJRUWafY) (Eurogamer interview, 2015) — a look back at the opening level's design.
- Valve, [*Portal* developer commentary](https://theportalwiki.com/wiki/Portal_developer_commentary) (2007, community-hosted transcript of the primary commentary) — Swift, Davis, and Chin on tutorial revisions based on playtest observations.
- Jakob Nielsen, [*Progressive Disclosure*](https://www.nngroup.com/articles/progressive-disclosure/) (Nielsen Norman Group, 2006) — staging advanced controls and information.
- Kate Kaplan, [*Designing Empty States in Complex Applications: 3 Guidelines*](https://www.nngroup.com/articles/empty-state-interface-design/) (Nielsen Norman Group, 2021) — explaining empty states and providing a way forward.
