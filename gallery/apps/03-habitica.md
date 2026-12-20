# Habitica

**Reviewed:** 2026-12-20 · **Kind:** app · **Category:** habit tracking and task management

> Habitica puts a fantasy role-playing game over a self-reported task list.
> Its party quests show how shared stakes can turn personal routines into cooperation and make one person's interruption matter to everyone.

## Snapshot

Habitica grew out of Tyler Renelle's HabitRPG, documented in his 2013 Kickstarter campaign.
As of December 2026, it runs on web, iOS, and Android. The base app is free, with optional purchases
and subscriptions. It serves people who want to track habits and manage recurring or one-off tasks.

## Design moves

- **Different task rules.** Habits can record repeated desirable or undesirable actions, Dailies have a
  schedule, and To-Dos describe finite jobs. A missed scheduled Daily can cost avatar health.
  Start by deciding whether the real activity repeats, has a due date, or has a defined endpoint.
  See [player-centered design](../../topics/gamification/04-werbach-6d-and-player-centered-design.md).
- **RPG progression.** Task completion feeds experience, gold, equipment, and avatar customization.
  The layer gives players a visible place to accumulate progress even when their tasks differ
  from one day to the next.
  See [progression and pacing](../../topics/game-design/systems/02-progression-and-pacing.md).
- **Parties and shared damage.** In boss quests, personal task completions help fight the boss.
  Missed Dailies can trigger damage shared by participating party members. The party therefore
  coordinates a common objective even though each participant defines their own real-world tasks.
  See [social and multiplayer design](../../topics/game-design/systems/07-social-and-multiplayer.md).
- **Rewards people can define.** Custom rewards give players an outlet for earned gold alongside
  the built-in collection goals. This gives the player a choice about what a completed job earns.
  See [self-determination theory](../../topics/psychology/01-self-determination-theory.md).

## What worked

- **Product evidence.** One task list feeds avatar progression, solo collection, and group quests.
  A player can choose activities relevant to their own circumstances while contributing to a shared
  objective. The product demonstrates this design without establishing a change in productivity.
- **Useful design affordance.** Different schedules can coexist in one party. A person with alternating
  shifts can set a different routine from someone working weekdays. When testing the mechanic,
  ask whether members understand what their own schedule contributes to the outcome.

## What backfired or drew criticism

- **Peer-reviewed product study.** Diefenbach and Müssig (2019) began with an in-depth interview
  with one user and followed up with a survey of Habitica users. They identified ways the system
  could undermine the intended activity, including doing trivial work for rewards, misreporting
  completions, and spending time administering the tool. The method surfaces failure modes.
  It cannot establish a causal productivity effect or how common the problems are across all users.
- **Party pressure.** An unavoidable absence can feel like letting friends down. The cost of the
  same game rule changes with party dynamics and the flexibility of everyone's schedule.
- **Incentive mismatch.** Self-reported completion is appropriate for a personal planning tool.
  Turning it into group performance can discourage honest reporting if the reward depends on
  everyone logging success.

## Lessons to transfer

- **Apps.** In a hypothetical habit tracker for daily exercise, reward checking in on an agreed
  plan and let each person schedule recovery. If adding a shared goal, start with contributions
  that can help the group and test a private pause before adding penalties.
- **Audit the task list.** Compare checked items with meaningful work. Interview people who left,
  overscheduled, or checked tasks they did not complete. Ask what they would do on a sick day.
- **Games.** Shared consequences fit a voluntary cooperative challenge where everyone understands
  the rules, stakes, and ability to rejoin. Give parties a way to recover when someone is unavailable.
- **Boundary.** Avoid shared loss for compulsory work, health goals constrained by illness, and
  groups where an employer or teacher can turn voluntary participation into assessment.

## Sources

- Tyler Renelle, *HabitRPG* Kickstarter (2013). Origin and early scope. [Campaign](https://www.kickstarter.com/projects/lefnire/habitrpg-mobile)
- HabitRPG, *Habitica* repository. Web and mobile implementations, consulted December 2026. [Project repository](https://github.com/HabitRPG/habitica)
- Habitica, *Habitica: Gamified Taskmanager*. Product description and purchasing model, as of December 2026. [App Store listing](https://apps.apple.com/us/app/habitica-gamified-taskmanager/id994882113)
- HabitRPG, *Habitica Scheduled Task Processing*. Primary implementation of scheduled Dailies and missed-Daily boss damage, consulted December 2026. [Project source](https://raw.githubusercontent.com/HabitRPG/habitica/develop/website/server/libs/cron.js)
- Sarah Diefenbach and Annemarie Müssig, *Counterproductive Effects of Gamification: An Analysis on the Example of the Gamified Task Manager Habitica* (2019), DOI 10.1016/j.ijhcs.2018.09.004. Peer-reviewed Habitica interview and survey. [Publisher record](https://www.sciencedirect.com/science/article/abs/pii/S1071581918305135)
