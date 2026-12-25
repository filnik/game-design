# Game Design & Gamification KB

## What is this project

An open-source knowledge base that turns Claude Code into a game design and gamification consultant. It serves two
jobs: structuring video games (concept, core loop, systems, balance, playtesting) and gamifying ordinary applications
(habit, learning, fitness, B2B tools) with Octalysis, Self-Determination Theory, the Fogg Behavior Model, HEXAD and
related frameworks, with ethics checked at every step.

The repository is public. Never put private project material in tracked files: work on a user's own product goes to
`workspace/` (gitignored) unless the user asks to write it into that product's repository.

## Core rules

1. **Read before answering.** Start from `synthesis/` and the decision matrix, then read the topic files the question
   needs. Never answer from memory alone.
2. **Proportion.** Rate every recommendation against the kind of product with `playbook/01-proportion-matrix.md`: a
   B2B tool does not need leaderboards, a cozy game does not need a battle pass.
3. **Motivation before mechanics.** Name the behavior or experience the design serves, and the player or user need
   behind it, before proposing points, badges or loops.
4. **Ethics is part of the design.** Run the black-hat and dark-pattern checks in `topics/ethics/` on every proposal,
   and say plainly when a mechanic exploits users, targets minors or touches loot-box law.
5. **Evidence over folklore.** Say how strong the evidence is. Never invent a statistic, a study or a company result.
6. **Write in English** in the knowledge-base files of this repository. Answer the user in their own language, and
   write skill output (in `workspace/` or in the user's repository) in that language too, unless the user asks otherwise.

## Skills

Three local skills in `.claude/skills/` run the playbook. They work from this repository: pass the path or the
description of the product or game.

| Skill | What it does | Procedure |
|---|---|---|
| `/game-design [question]` | Answers one question from the knowledge base, with sources and evidence strength | `synthesis/decision-matrix.md` |
| `/gamify [product] [--audit]` | Designs or audits the gamification of a non-game product, including an app with a playable part | `playbook/02-gamify-procedure.md` |
| `/game-concept [idea] [--review]` | Develops or reviews a playable experience, including a minigame inside an app | `playbook/04-game-concept-procedure.md` |

Their output goes to `workspace/<product-slug>/` (gitignored), or to the product's own repository when the user asks.

## Writing new content

Follow `docs/authoring-guide.md`: templates, sourcing rules, quotation limits, the shared hypothetical examples.

## File map

```
synthesis/
  game-design.md                      # Learning paths and map of the game design topics
  gamification.md                     # Learning paths and map of the gamification topics
  decision-matrix.md                  # "I need X" → which file to read

topics/
  gamification/
    01-octalysis.md                   # Yu-kai Chou: 8 Core Drives, white/black hat, left/right brain, levels
    02-player-journey-and-game-thinking.md  # Discovery→Endgame phases, Amy Jo Kim's Game Thinking
    03-hexad-user-types.md            # Marczewski: HEXAD, RAMP, periodic table of elements
    04-werbach-6d-and-player-centered-design.md  # Werbach & Hunter DMC and 6D, Kumar's Player Centered Design
    05-hook-model.md                  # Nir Eyal: trigger, action, variable reward, investment; manipulation matrix
    06-fogg-behavior-model.md         # BJ Fogg: B=MAP, prompts, Tiny Habits, Behavior Grid
    07-gamification-elements-catalog.md  # Points, badges, leaderboards, streaks, quests, levels… when each works
    08-meaningful-gamification-and-critiques.md  # Nicholson's RECIPE, Deterding, Bogost, overjustification critics
    09-gamification-for-learning-and-behavior-change.md  # Kapp, McGonigal, Landers, serious games, health
    10-money-loyalty-and-financial-apps.md  # Retail rewards, financial incentives, digital engagement practices
  psychology/
    01-self-determination-theory.md   # Deci & Ryan, CET, PENS (Rigby)
    02-flow-and-challenge.md          # Csikszentmihalyi, flow channel, dynamic difficulty
    03-reinforcement-and-variable-rewards.md  # Schedules, reward prediction error, compulsion
    04-behavioral-economics-for-engagement.md  # Endowed progress, goal gradient, loss aversion, fresh start…
    05-player-motivation-models.md    # Bartle, Yee, Quantic Foundry, Lazzaro, LeBlanc's kinds of fun
    06-gamification-evidence.md       # Meta-analyses: what works, for whom, novelty effects
  game-design/
    foundations/
      01-mda.md                       # Mechanics-Dynamics-Aesthetics and its critiques
      02-schell-lenses.md             # The Art of Game Design: tetrad, key lenses
      03-koster-theory-of-fun.md      # Fun as learning, grammar of gameplay
      04-fullerton-playcentric-design.md  # Formal and dramatic elements, iterative process
      05-rules-of-play-meaningful-play.md  # Salen & Zimmerman, magic circle, Suits
      06-interesting-choices.md       # Sid Meier, Burgun, decision quality, dominant strategies
      07-skill-atoms-loops-and-arcs.md  # Dan Cook: skill atoms, loops and arcs
      08-pillars-and-player-fantasy.md  # Design pillars, player fantasy, vision statements
    systems/
      01-core-loops.md                # Loops at every time scale, compulsion-loop critique
      02-progression-and-pacing.md    # Power, skill, content progression; difficulty curves; meta-progression
      03-economy-design.md            # Sources and sinks, currencies, Machinations
      04-balance.md                   # Expected value and spread, cost curves, conditional pricing, simulation, feedback loops
      05-randomness-and-uncertainty.md  # Input vs output randomness, Costikyan, displayed probabilities
      06-opponent-ai-design.md        # Designing AI opponents and personalities for players, not for winning
      07-social-and-multiplayer.md    # Cooperation, competition, guilds, asynchronous play
      08-monetization-and-live-ops.md # Premium, F2P, battle passes, ads, live events
      09-complexity-and-content-sets.md  # Complexity budget, exposure tiers, set skeletons, lenticular items
    craft/
      01-level-design.md              # Kishōtenketsu, teach-test-twist, 3D metrics, blockout, combat spaces, maps
      02-onboarding-and-tutorials.md  # Teaching through play, first session, app parallels
      03-game-feel-and-juice.md       # Swink, juice, feedback
      04-narrative-design.md          # Embedded and emergent narrative, ludonarrative dissonance
      05-ux-and-accessibility.md      # Hodent's Gamer's Brain, game accessibility guidelines
      06-playtesting-and-metrics.md   # Playtest methods, telemetry, retention metrics
      07-design-documents.md          # GDD, one-page designs, pitch docs
      08-prototyping-and-scope.md     # Paper prototypes, vertical slice, finding the fun, finishing
      09-indie-production-and-release.md  # Audience research, publishing, storefronts, launch, patches
    genres/
      01-strategy-and-4x.md           # 4X, grand strategy, turn-based tactics
      02-roguelikes-and-roguelites.md
      03-puzzle.md                    # Single insight, puzzle dependency charts, dead ends, match-3 boards
      04-casual-mobile-idle-and-quiz.md
      05-narrative-and-choice.md
      06-action-platforming-and-shooters.md  # Movement, framing, aim, attack windows, difficulty, assists
      07-role-playing-games.md        # Persistent builds, encounters, skill gates, loot, respec
      08-cozy-and-life-sim.md          # Low-pressure routines, seasons, collections, relationships
  ethics/
    01-dark-patterns.md               # Dark patterns in games and apps, regulators' definitions
    02-ethical-gamification.md        # White/black hat limits, autonomy, exits, streak anxiety
    03-loot-boxes-and-monetization-law.md  # Rules by jurisdiction, dated
    04-minors-and-wellbeing.md        # Age-appropriate design, gaming disorder, healthy engagement
  resource-index.md                   # Every file and source with its review date

gallery/
  apps/                               # 16 app case studies
    01-duolingo.md  02-strava.md  03-habitica.md  04-forest.md  05-stack-overflow.md
    06-foursquare-and-swarm.md  07-robinhood.md  08-khan-academy.md  09-apple-fitness-activity-rings.md
    10-linkedin-profile-strength.md  11-zombies-run.md  12-salesforce-trailhead.md
    13-github.md  14-snapchat-streaks.md  15-starbucks-rewards.md  16-wikipedia-newcomer-governance.md
  games/                              # 15 game case studies
    01-slay-the-spire.md  02-into-the-breach.md  03-civilization.md  04-crusader-kings.md  05-polytopia.md
    06-stardew-valley.md  07-hades.md  08-celeste.md  09-clash-royale.md  10-pokemon-go.md  11-balatro.md
    12-reigns.md  13-factorio.md  14-dominion.md  15-among-us.md

viral-games/                          # How games spread: cases, experts, and a playbook for a small team
  README.md                           # Index of the folder: one line per game and expert
  01-how-games-spread.md              # What the cases share, what people pass on, where the experts disagree
  02-playbook.md                      # Steps from route to measurement, ethics gate, VG-01…: checklist
  games/                              # 15 cases of how a game spread
    01-flappy-bird.md  02-2048.md  03-wordle.md  04-agar-io.md  05-suika-game.md  06-among-us.md
    07-fall-guys.md  08-lethal-company.md  09-getting-over-it.md  10-gartic-phone.md
    11-untitled-goose-game.md  12-vampire-survivors.md  13-balatro.md  14-farmville.md  15-draw-something.md
  experts/                            # 13 people: what they advise, on what evidence, who disagrees
    01-chris-zukowski.md  02-simon-carless.md  03-derek-lieu.md  04-victoria-tran.md  05-ryan-clark.md
    06-mike-rose.md  07-rami-ismail.md  08-emily-greer.md  09-eric-seufert.md  10-andrew-chen.md
    11-jonah-berger.md  12-duncan-watts.md  13-sinan-aral.md

game-monetization/                    # How games earn: cases, experts, a playbook, and what earning does to spread
  README.md                           # Index of the folder: one line per game and expert
  01-how-games-earn.md                # What the cases share, money per player, wrong stories, expert disagreements
  02-playbook.md                      # Steps from income needed to stop rule, ethics gate, MO-01…: checklist
  03-channels-fees-and-rules.md       # Payment channels, store and portal terms, EU rules (ages fastest)
  04-spread-and-earn.md               # What each way of earning does to invitations, timing, cost of a free crowd
  games/                              # 12 cases of how a game earned
    01-jackbox-party-packs.md  02-board-game-arena.md  03-geoguessr.md  04-chess-com-and-lichess.md
    05-ludo-king.md  06-monopoly-go.md  07-among-us.md  08-vampire-survivors.md  09-threes-and-2048.md
    10-crossy-road.md  11-wordle.md  12-dwarf-fortress.md
  experts/                            # 10 people: what they advise, on what evidence, who disagrees
    01-nicholas-lovell.md  02-will-luton.md  03-ramin-shokrizade.md  04-michail-katkoff.md
    05-joost-van-dreunen.md  06-jake-birkett.md  07-torulf-jernstrom.md  08-daniel-cook.md
    09-david-zendle.md  10-vineet-kumar.md

playbook/
  01-proportion-matrix.md             # Product kind → essential, recommended, overkill, avoid
  02-gamify-procedure.md              # Steps of a gamification design
  03-gamification-checklist.md        # GAM-01…: audit items
  04-game-concept-procedure.md        # Steps from idea to concept document
  05-game-design-checklist.md         # GD-01…: review items
  templates/                          # Gamification brief, Octalysis scorecard, one-page design, concept doc,
                                      # playtest plan

docs/
  authoring-guide.md                  # How files are written
  README.md                           # Index of the user guide and the developer docs
  guide/                              # getting-started, skills, reading-the-knowledge-base
  developers/maintaining.md           # Structure, adding files, review cycle, testing the skills
  FAQ.md

scripts/check_kb.py                   # Template, link and quotation checks: run before every commit
.github/                              # CI running check_kb.py, Dependabot, issue forms
SECURITY.md                           # Private reporting of prompt injection or committed secrets

workspace/                            # Gitignored: output of the skills on the user's own products

.claude/skills/                       # game-design, gamify, game-concept
```
