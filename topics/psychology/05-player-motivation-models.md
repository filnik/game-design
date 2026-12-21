# Player motivation models

**Reviewed:** 2026-12-20 · **Applies to:** both · **Level:** practice

> Motivation models give designers vocabulary for why someone chooses an activity and what experience it
> delivers. Choose a model suited to the decision at hand. A preference is a hypothesis to test with players or
> app users, and the same person can pursue several motives in one session.

## The idea

Types compress a pattern of behavior into a memorable archetype. Trait or dimension models let each person score
along multiple axes. Experience frameworks describe what happened during play, such as a turn that felt tense or
a discovery that felt surprising. These models answer different questions. A survey response can suggest an
interview prompt. Observed behavior in a playtest can show what an opportunity afforded that person at that
moment.

### Bartle's MUD interests

Richard Bartle (1996) drew on discussion among players and administrators of text-based multi-user dungeons
(MUDs). His axes contrast an emphasis on acting or interacting and a focus on people or the world.

| Orientation | Toward the world | Toward other players |
|---|---|---|
| Acting | Achievers pursue success the game recognizes. | Killers assert influence over others, including through conflict. |
| Interacting | Explorers investigate the world's workings and possibilities. | Socialisers use the space to develop interactions and relationships. |

Bartle's own account allows players to shift emphasis and describes the population model as imprecise. He
acknowledges outside forces such as fandom, teaching, and role-play that can change the dynamics, and limits his
claims to the MUDs under discussion. For multiplayer design, use the axes to ask what players can do to, for,
and with one another, and what one activity does to another group's experience.

### Nick Yee's motivations for online play

Yee (2006) used factor analysis of an online survey of MMORPG players to identify overlapping dimensions. The
broader components were only weakly correlated in that sample.

| Component | Subcomponents and design questions |
|---|---|
| Achievement | Advancement, mechanics, competition. Do players want progress, system understanding, or a contest? |
| Social | Socializing, relationship, teamwork. Do they want casual contact, durable ties, or the coordination of a shared task? |
| Immersion | Discovery, role-playing, customization, escapism. Do they want to explore, inhabit a role, personalize things, or take a break from ordinary demands? |

Yee's results give a way to ask why superficially similar actions occur. Players can optimize a build for its
own intellectual interest, for a rank, or to contribute to their group. Use questions about recent choices to
distinguish those possibilities.

### Quantic Foundry's Gamer Motivation Model

Quantic Foundry's 2015 method notes describe opt-in responses to its online Gamer Motivation Profile, a tool
that returns personal scores to respondents. It tested survey items, used factor analysis to identify
motivations, and mapped relationships among them with hierarchical clustering and multidimensional scaling. This
is company research using self-reported preferences.

| Pair category in Quantic Foundry's model (2015) | Motivation dimensions |
|---|---|
| Action | Destruction and Excitement |
| Social | Competition and Community |
| Mastery | Challenge and Strategy |
| Achievement | Completion and Power |
| Immersion | Fantasy and Story |
| Creativity | Design and Discovery |

The company's 2015 map groups motivations into the broader Action–Social, Mastery–Achievement, and
Immersion–Creativity clusters. It identifies Discovery and Power as bridges. These clusters describe
relationships among reported motivations. Use the paired dimensions to specify a design hypothesis, such as
strategy through planning versus challenge through execution. Validate any audience estimate with recruitment
suitable for the decision.

### Lazzaro, LeBlanc, and BrainHex

| Model | What it describes | How to use it |
|---|---|---|
| Nicole Lazzaro's Four Keys to Fun (GDC, 2004) | Hard Fun is the satisfaction of overcoming challenge. Easy Fun comes from curiosity and exploration. The 2004 report calls the remaining keys Internal Experience and the People Factor. Lazzaro's later overview calls them Serious Fun (changes in what players feel or think) and People Fun (social interaction). | Observe an encounter, record where emotion changed, and identify what action or interaction preceded it. The original report is practitioner observation across games. |
| Marc LeBlanc's kinds of fun in MDA (Hunicke, LeBlanc, and Zubek, 2004) | Sensation, Fantasy, Narrative, Challenge, Fellowship, Discovery, Expression, and Submission. Submission covers play as a pastime. | Choose intended experiences and trace each one back through dynamics to mechanics. Compare the intended experience with what players describe after play. |
| BrainHex (Nacke, Bateman, and Mandryk, 2014) | Seeker explores, Survivor enjoys fear and relief, Daredevil seeks risk and excitement, Mastermind solves and plans, Conqueror overcomes opposition, Socialiser values people, and Achiever completes goals. | Use the archetypes as prompts for varied experiences. The survey measured reported preferences. The neurobiological inspiration gives a hypothesis, with no neural measurement of the individual respondent. |

## How to apply it

1. Name the decision and moment. Choose a demo pillar, investigate a decision during play, or find a way to make
   progress more visible in an app. Write down what people already need from the task.
2. Pick the smallest model that answers the question. Use MDA or Lazzaro to specify an experience, Bartle to
   inspect an interaction between multiplayer activities, Yee or Quantic Foundry to formulate competing
   explanations for preferences, and BrainHex for brainstorming different angles on a prototype.
3. Use a model meant for the context. For an app, start with the user's job and the motivational needs in SDT.
   Use HEXAD to generate hypotheses about how people might respond to support, progress, or optional
   interaction. Check the [proportion matrix](../../playbook/01-proportion-matrix.md) before introducing a
   mechanic.
4. Translate a proposed motivation into a scene or task. Name the opportunity, the hypothesized experience, the
   behavior or description that supports it, and evidence that would change your mind.
5. Observe what people choose when both options are viable. Ask what they wanted, when that changed, and what
   the task cost them. Compare descriptions and behavior across contexts. Offer routes people can choose or
   change when the preferences conflict.

The output is a design brief with the intended audience and task, an experience hypothesis, a proposed
affordance, and a test. Keep any feedback about access barriers alongside motivation reports. Difficulty
reaching an option can look like a lack of interest in it.

## Worked example

### Roguelite deckbuilder for PC and mobile

A hypothetical deckbuilder aims for Challenge and Discovery in MDA. Map Challenge to a fight that asks players
to infer a counter from visible enemy intent. Map Discovery to occasional encounters that invite players to test
a new interaction between cards. Watch whether people describe a tactical insight or a novel interaction they
chose to investigate.

If people replay the encounter to find a stronger opening, ask whether they liked solving the problem or needed
to repeat it to earn a reward. Tune the feedback and reward separately. A player can prefer rapid battles in one
session and experimentation in another.

### B2B expense-reporting tool used by finance teams

In a hypothetical expense tool, the job is to submit accurate reports and resolve exceptions. Use SDT competence
to ask how a submitter learns to correct a category error. Use HEXAD as a prompt to test whether an optional
example written by a colleague helps with the exception.

Keep the example within the existing task, avoid public counts of contribution, and observe time to correct a
report and repeat error frequency. Offer a way to complete the report without reading peer content. The
usefulness of help and the privacy of submission matter more than a type score.

## Evidence and limits

- **Observational and design frameworks.** Bartle (1996) describes a particular multiplayer ecology. Lazzaro
  (2004) reports facilitated observations and interviews. Hunicke, LeBlanc, and Zubek (2004) offer a design
  vocabulary. Use these to interpret a concrete play experience and test the resulting design.
- **Survey models.** Yee (2006) and Nacke, Bateman, and Mandryk (2014) report survey results. Quantic Foundry's
  2015 model was built from volunteer profile data. Factor or cluster structure describes patterns in measured
  variables and depends on the questions, respondents, and method. Establish stability and predictive value
  separately before relying on a measure.
- **Transfer.** A self-reported preference can coexist with avoidance when an implementation feels unfair,
  social exposure feels unsafe, or learning the interface is too costly. An optional route can test preference
  with fewer stakes than fixed segmentation.

## Common mistakes

- Assigning an exclusive identity from one quiz response or one interaction.
- Equating names across models, such as Bartle's Achiever and the Quantic Foundry pair labeled Achievement.
- Using a popularity claim from an opt-in sample to predict market share.
- Designing a leaderboard for anyone who likes progress and overlooking solitary mastery.
- Inferring a social preference from activity that was required for rewards or progression.

## When not to use it

Use direct observation and usability work when the immediate problem is task failure, an inaccessible route, or
a conflict with job requirements. If a motivation label would control access, rewards, or customer treatment,
require evidence that it is valid for that consequential decision and that users can change the relevant
preference.

## Related

- [HEXAD user types](../gamification/03-hexad-user-types.md) — hypotheses about preferences in gamified systems.
- [MDA](../game-design/foundations/01-mda.md) — connect desired experiences with mechanics and dynamics.
- [Pillars and player fantasy](../game-design/foundations/08-pillars-and-player-fantasy.md) — choose which
  experiences the game promises.
- [Self-determination theory](01-self-determination-theory.md) — distinguish context-dependent preferences from
  psychological needs.
- [Complexity and content sets](../game-design/systems/09-complexity-and-content-sets.md) — Rosewater's psychographics, a
  practitioner's prompt for item design.

## Sources

- Bartle, *Hearts, Clubs, Diamonds, Spades: Players Who Suit MUDs* (1996), [author’s
  copy](https://mud.co.uk/richard/hcds.htm) — axes, origins, and limits of MUD typology.
- Yee, *Motivations for Play in Online Games* (2006), DOI 10.1089/cpb.2006.9.772, [author’s
  copy](https://www.nickyee.com/pubs/Yee%20-%20Motivations%20%282006%29.pdf#page=1) — factor analysis of MMORPG
  motives.
- Quantic Foundry, [*How We Developed the Gamer Motivation Profile
  v2*](https://quanticfoundry.com/2015/07/20/how-we-developed-the-gamer-motivation-profile-v2/) (2015) —
  volunteer profile data, method, and pair categories.
- Quantic Foundry, [*Gaming Motivations Group Into 3 High-Level
  Clusters*](https://quanticfoundry.com/2015/12/21/map-of-gaming-motivations/) (2015) — company report on
  broader patterns and bridge dimensions.
- Lazzaro, *Why We Play Games: Four Keys to More Emotion in Player Experiences* (2004), [GDC
  report](https://media.gdcvault.com/gdc04/slides/why_we_play_games.pdf#page=1) — observations and initial key
  names.
- Lazzaro, [*The 4 Keys 2 Fun*](https://www.nicolelazzaro.com/the4-keys-to-fun/) — author's later naming of the
  2004 framework.
- Hunicke, LeBlanc, and Zubek, *MDA: A Formal Approach to Game Design and Game Research* (2004),
  [paper](https://users.cs.northwestern.edu/~hunicke/pubs/MDA.pdf#page=1) — desirable aesthetics.
- Nacke, Bateman, and Mandryk, *BrainHex: A Neurobiological Gamer Typology Survey* (2014), DOI
  10.1016/j.entcom.2013.06.002, [university
  record](https://ub-ir.bolton.ac.uk/esploro/outputs/journalArticle/BrainHex-A-neurobiological-gamer-typology-survey/9911971008841)
  — archetypes and survey.
