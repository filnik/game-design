# Duolingo

**Reviewed:** 2026-12-20 · **Kind:** app · **Category:** language learning

> Duolingo combines short language lessons with a daily return loop and optional social competition.
> The case shows why a team should measure practice frequency, proficiency, and pressure separately.

## Snapshot

Duolingo launched publicly in 2012, according to its 2025 annual report filed in 2026.
As of December 2026, the self-directed learning service runs on mobile and web.
Its freemium business includes paid subscriptions, advertising, and in-app purchases, per the annual report.

## Design moves

- **Streak and Streak Freeze.** Finishing a lesson records a practice day. Duolingo's 2021 engineering
  account describes a Freeze equipped before the missed day to protect continuity. When a streak has
  already broken, offer a fresh start and preserve completed work. See the [streak options in the
  elements catalog](../../topics/gamification/07-gamification-elements-catalog.md#progress-and-recognition)
  and [fresh starts](../../topics/psychology/04-behavioral-economics-for-engagement.md#progress-investment-and-restarting).
- **XP and leagues.** Activities earn experience points, and relative XP places learners on a league
  leaderboard. Learners can move up through leagues. This gives practice an immediate payoff
  and a short competitive horizon. Learners can also optimize the score through activities that
  contribute little to their own language goal.
  See the [gamification elements catalog](../../topics/gamification/07-gamification-elements-catalog.md).
- **Duo and notifications.** The owl gives reminders a recognizable voice and can make missed practice
  feel like a social obligation. Duolingo's 2020 engineering account describes testing and selecting
  reminder messages based on learner response.
  See the [Fogg Behavior Model](../../topics/gamification/06-fogg-behavior-model.md).
- **Experiment culture.** Duolingo's 2020 engineering account describes exposing a subset of learners
  to a variant and comparing them with learners using the existing product. The choice of outcomes
  determines what the team learns. An open, a lesson completion, and delayed recall answer different questions.
  See [playtesting and metrics](../../topics/game-design/craft/06-playtesting-and-metrics.md).

## What worked

- **Company experiment.** Duolingo's 2017 write-up reports that offering the historical Weekend Amulet,
  which protected the streak through the weekend, made learners 4% more likely to return a week later.
  The result measures return for that offer and experiment population. Distress and proficiency need
  their own measures.
- **Company growth.** Duolingo's Q3 2026 shareholder letter reports average daily active users rising
  from 50.5 million in Q3 2025 to 64.9 million in Q3 2026. These are aggregate figures for the product.
  The letter provides no estimate of the growth attributable to streaks, leagues, or notifications.
- **Company-linked research.** Duolingo's 2020 report and Jiang et al.'s peer-reviewed paper
  (Winter 2021 issue, online January 2022, DOI 10.1111/flan.12600) found that selected beginner-level
  French and Spanish course completers scored comparably to fourth-semester university students
  on reading and listening tests. The comparison used existing university data. All the paper's
  authors except Luke Plonsky were affiliated with Duolingo.
- **Earlier company-funded evaluation.** Vesselinov and Grego (2012) assessed adult Spanish
  learners before and after a period of practice on Duolingo's website. It was an early pre/post assessment with
  a placement test and attrition. It gives limited evidence about how much the app itself
  contributed to the change in scores.

## What backfired or drew criticism

- **Learning claims can outrun the test.** Jiang et al. assessed reading and listening.
  The historical comparison and selection of completers leave open what a typical new user learns,
  what they retain after stopping, and how well they speak or write.
- **The reminder can feel punitive.** El País documented the passive-aggressive messaging style in
  2024. That reporting illustrates the criticism. Its prevalence and the welfare effects of specific
  messages remain uncertain.
- **The incentives can interfere.** A learner who needs conversation practice may choose a familiar
  drill to keep a streak or defend a rank. The design should surface this divergence when reviewing
  league changes, even when total lesson counts rise.

## Lessons to transfer

- **Apps.** Pick the smallest action worth repeating. In a hypothetical language-learning app for
  adults, count a short, substantive practice session and track delayed recall and speaking separately.
  Offer advance protection before a break and a free restart after a lapse. Test whether learners return
  after each path, how they describe pressure, and which practice activities they choose.
- **Games.** Use optional leagues for repeatable challenges with a real skill component. Test whether
  players repeat trivial content for score and whether the mode still works for players who skip days.
- **Boundary.** Daily continuity fits frequent practice. It transfers poorly to irregular tasks,
  mandatory workplace software, or activities where downtime and recovery are part of the goal.

## Sources

- Duolingo, *2025 Annual Report* (filed 2026). Launch, platforms, and business model. [Annual report](https://investors.duolingo.com/static-files/f19d76fb-dee4-4f13-96ae-138ebfd0f2d3#page=89)
- Duolingo, *Q3 2026 Shareholder Letter* (2026). Comparative active-user figures. [Shareholder letter](https://investors.duolingo.com/static-files/e1ee336e-b024-486f-875c-afd722653067)
- Duolingo, *Protecting Streaks from Site Issues* (2021). Practice-day counting and Freeze behavior. [Engineering blog](https://blog.duolingo.com/protecting-streaks-from-site-issues/)
- Duolingo, *How to Stay Motivated When Learning a New Language* (2026). XP and leagues. [Product blog](https://blog.duolingo.com/sticking-with-it-tips-for-staying-motivated/)
- Duolingo, *Improving Duolingo, One Experiment at a Time* (2020). Experiment design. [Engineering blog](https://blog.duolingo.com/improving-duolingo-one-experiment-at-a-time/)
- Duolingo, *How the Duolingo Owl Decides What Notification to Send* (2020). Reminder experiments. [Engineering blog](https://blog.duolingo.com/hi-its-duo-the-ai-behind-the-meme/)
- Duolingo, *How Streaks Keep Duolingo Learners Committed to Their Language Goals* (2017). Historical streak experiments. [Product blog](https://blog.duolingo.com/how-streaks-keep-duolingo-learners-committed-to-their-language-goals/)
- Roumen Vesselinov and John Grego, *Duolingo Effectiveness Study* (2012). Company-funded evaluation with independently conducted data collection and analysis. [Study report, hosted by Language Zen](https://app.languagezen.com/pt/about/english/Duolingo_Efficacy_Study.pdf#page=1)
- Jiang et al., *Duolingo Efficacy Study* (2020). Company-funded reading and listening report. [White paper](https://duolingo-papers.s3.amazonaws.com/reports/duolingo-efficacy-whitepaper.pdf#page=6)
- Jiang et al., *Evaluating the Reading and Listening Outcomes of Beginning-Level Duolingo Courses* (Winter 2021 issue, online January 2022), DOI 10.1111/flan.12600. Peer-reviewed methods and limits. [Publisher article](https://onlinelibrary.wiley.com/doi/full/10.1111/flan.12600)
- El País, *Duolingo's Passive-Aggressive Strategy for Keeping Users Hooked* (2024). Secondary reporting on reminder tone and criticism. [Article](https://english.elpais.com/lifestyle/2024-12-22/we-havent-seen-you-in-a-while-duolingos-passive-aggressive-strategy-for-keeping-users-hooked.html)
