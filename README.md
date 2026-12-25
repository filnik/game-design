# Game Design & Gamification KB

A Markdown knowledge base that turns Claude Code into a game design and gamification consultant. Use it to shape a
game concept, gamify an app, or audit either, with sources and ethics checks.

```text
> /gamify a habit tracker for daily exercise; users sign up and stop after a week

Product kind — Habit and health · consumer app, adults
1. Diagnosis: the drop at day 7 is an ability problem, not a motivation one: logging a workout takes six taps.
   Cut it to one before adding any reward.
2. Streaks: keep them, with a freeze and a weekly goal instead of a daily one (streak anxiety, topics/ethics/02).
3. Leaderboards: friends only, opt-in; a global board is rated "avoid" for this kind of product.
...
Brief written to workspace/habit-tracker/gamification-brief-2026-12-20.md
```

<sub>An illustrative example of the output's shape, not a recorded run.</sub>

## Quick start

You need [Claude Code](https://code.claude.com/docs).

```sh
git clone https://github.com/filnik/game-design.git
cd game-design
claude
```

Then ask a question, or run one of the three skills:

```text
/game-design is a leaderboard a good idea for a B2B expense tool?
/gamify path/to/your/app/repo
/game-concept a turn-based strategy game set in Renaissance Italy, for mobile, solo developer
```

The skills read your product from a description, a repository path, a store page or a design document. Their results
go to `workspace/`, which git ignores, so your product's details stay on your machine.

## What it does

| Skill | Use it to | Writes |
|---|---|---|
| `/game-design [question]` | Get one answer from the knowledge base, with the evidence strength and the files it read | Nothing: answers in chat |
| `/gamify [product]` | Design the gamification of a non-game product: target behaviors, a Fogg B=MAP diagnosis, Octalysis drives for each journey phase, mechanics rated for the kind of product, an ethics gate, a measurement plan | A gamification brief and an Octalysis scorecard |
| `/gamify [product] --audit` | Score the gamification a product already has, against the GAM checklist | An audit report, grouped by what is missing, harmful or overkill |
| `/game-concept [idea]` | Turn a game idea into a concept: fantasy, pillars, core loop, key systems, genre conventions, monetization fit, risks, a prototype plan | A one-page design and a concept document |
| `/game-concept [design] --review` | Review a design document or a game repository against the GD checklist | A design review ordered by impact on the player |

Every answer starts from the kind of product. A B2B tool does not get leaderboards, a cozy game does not get a battle
pass, and a mechanic that fails the ethics checks is dropped, not shipped with a warning.

## What's inside

| Area | Covers | Start at |
|---|---|---|
| Gamification | Octalysis, the player journey, HEXAD, Werbach's 6D, the Hook Model, Fogg's Behavior Model, an elements catalog, critiques, learning, behavior change, retail loyalty, financial apps | [synthesis/gamification.md](synthesis/gamification.md) |
| Psychology | Self-Determination Theory, flow, reinforcement schedules, behavioral economics, player motivation models, what the evidence on gamification shows | [synthesis/gamification.md](synthesis/gamification.md) |
| Game design | Foundations (MDA, Schell, Koster, Fullerton, interesting choices, pillars), systems (loops, progression, economy, balance, randomness, opponent AI, multiplayer, monetization), craft (levels, onboarding, game feel, narrative, accessibility, playtesting, documents, scope, indie release), eight genre guides (strategy and 4X, roguelikes, puzzle, casual mobile, narrative and choice, action and shooters, RPGs, cozy and life sim) | [synthesis/game-design.md](synthesis/game-design.md) |
| Ethics | Dark patterns, ethical gamification, loot-box and monetization law by jurisdiction, minors and wellbeing | [topics/ethics/](topics/ethics/) |
| Case studies | 16 apps (including Duolingo, Strava, GitHub, Snapchat Streaks, Starbucks Rewards, and Wikipedia newcomer governance) and 15 games (including Slay the Spire, Stardew Valley, Factorio, Dominion, and Among Us) | [gallery/](gallery/) |
| Viral games | How 15 games spread (including Wordle, Among Us, Vampire Survivors, and FarmVille as a warning), what 13 practitioners and researchers advise, and a playbook for a small team with the VG checklist | [viral-games/](viral-games/README.md) |
| Game monetization | How 12 games earned (including Jackbox, Board Game Arena, Among Us, Wordle, and Monopoly Go as a warning), what 10 practitioners and researchers advise, fees and rules by channel, what earning does to invitations, and a playbook with the MO checklist | [game-monetization/](game-monetization/README.md) |
| Playbook | Proportion matrix by kind of product, the two procedures, the GAM and GD checklists, templates | [playbook/](playbook/) |

Not sure where to look? The [decision matrix](synthesis/decision-matrix.md) maps a symptom ("users drop at day 3",
"the late game snowballs", "is my loot box legal in Belgium") to the files that answer it.

## How the answers are kept honest

- Every file cites primary sources and says how strong the evidence is. No statistic is quoted without one.
- Laws and live products change: each file carries a review date, and legal statements say "as of" that date.
- The ethics files are part of every procedure, not an appendix.
- This is design guidance, not legal advice. For a product that touches gambling-like mechanics, finance or children,
  check the law with a lawyer in each market.

## Without Claude Code

The files are plain Markdown and read fine on GitHub. Other coding agents find their instructions in
[AGENTS.md](AGENTS.md), which points to [CLAUDE.md](CLAUDE.md). The procedures in [playbook/](playbook/) work by hand
too.

## Documentation

- [User guide](docs/README.md): the skills in depth, reading the knowledge base, where the output goes
- [FAQ](docs/FAQ.md)
- [Authoring guide](docs/authoring-guide.md): how files are written and sourced
- [Contributing](CONTRIBUTING.md) and [Security](SECURITY.md)

One maintainer. Legal and minors' topics are reviewed every six months, the rest yearly; every file shows its review
date.

## License

[MIT](LICENSE). Quotations from books and papers are short and credited; game and product names belong to their
owners and appear only as case studies.
