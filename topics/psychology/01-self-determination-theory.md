# Self-determination theory

**Reviewed:** 2026-12-20 · **Applies to:** both · **Level:** foundation

> Self-determination theory (SDT) explains how the conditions around an activity shape people's reasons for
> doing it. Use it when players give up despite clear rewards, or when an app gets compliance without voluntary
> return. Improve the experience of choosing, making progress, and belonging before adding an incentive.

## The idea

Edward Deci and Richard Ryan formulated SDT in *Intrinsic Motivation and Self-Determination in Human Behavior*
(1985). Ryan and Deci summarized the theory in *American Psychologist* (2000) and developed its component
theories in their 2017 book.

| Basic need in SDT (Ryan and Deci, 2000, 2017) | Satisfaction | Frustration |
|---|---|---|
| Autonomy | I endorse what I am doing. I can agree to a shared plan and still act autonomously. | I feel pressured, manipulated, or forced into a choice. |
| Competence | I can act effectively and see myself improving. | I feel incapable or repeatedly thwarted, for example when I cannot tell why an action failed. |
| Relatedness | I feel cared for and connected to people who matter in this setting. | I feel excluded, rejected, or unwelcome. |

Low satisfaction can reflect a lack of opportunity, such as a solitary task with little occasion for connection.
Frustration involves active experiences such as exclusion. Chen et al. (2015) measured satisfaction and
frustration separately and found distinct associations with well-being and ill-being across samples.

### Cognitive Evaluation Theory

Cognitive Evaluation Theory (CET) asks how an event changes intrinsic motivation, the interest or enjoyment of
doing the activity itself. The same event can convey useful information about skill or pressure the person to
produce a result. Specific, credible feedback can support competence when the player still feels in charge.
Praise can become controlling if it makes approval conditional on compliance. An announced prize for doing an
already-interesting task can shift attention toward qualifying for the prize.

### Organismic Integration Theory

Organismic Integration Theory (OIT) explains internalization, the process by which people take up reasons for an
activity that serves some separable outcome. The continuum in Ryan and Deci (2000) describes the degree of
self-endorsement.

| Motivation or regulation | Example reason for practicing a language |
|---|---|
| Amotivation | I see little point or doubt that practice will help. |
| External regulation | I practice to collect a reward or avoid a penalty. |
| Introjected regulation | I practice to avoid guilt or prove my worth. |
| Identified regulation | I value being able to talk with my relatives. |
| Integrated regulation | Learning fits how I choose to live and what else I value. |
| Intrinsic motivation | I enjoy working out how the language fits together. |

External through integrated regulation are forms of extrinsic motivation. Integrated practice can feel fully
chosen and still serve an instrumental goal. People can have several reasons at once. The continuum gives a way
to ask about those reasons, with no prescribed sequence for a particular player.

### Applying SDT to play

Ryan, Rigby, and Przybylski (2006) applied SDT to play and developed the Player Experience of Need Satisfaction
measure (PENS). It asks about autonomy, competence, and relatedness in play, alongside dimensions such as
intuitive controls and presence. Rigby and Ryan translate the account into design examples in *Glued to Games*
(2011). Use ratings to investigate a particular experience and follow up on what the player was doing when the
rating took shape.

## How to apply it

1. Name the activity and the reason a person might choose it. In a game, name the experience the activity should
   afford. In an app, name the real outcome outside the interface.
2. Observe the activity from entry to exit. Capture examples of choice, recovery after errors, and contact with
   other people. Ask what the user thought would happen and why they continued or stopped.
3. Identify the unmet need and ask whether the design allows little satisfaction or actively frustrates it. If
   users lack a reason to do the task, examine its value before diagnosing its presentation.
4. Prototype one change using the checklist. Specify the feature, the experience it should change, and the
   behavior that would count as success.
5. Test the task itself, including after any short-term incentive ends. Pair observed behavior with a prompt
   about the relevant need and a chance to describe unwanted pressure.

| Need | Game checklist | App checklist |
|---|---|---|
| Autonomy | Offer strategies that produce different consequences. Explain constraints and let players decline optional challenges or social participation. | Let users choose a goal, adjust cadence, pause reminders, and leave an optional program. Give the reason for requirements they cannot change. |
| Competence | Teach a skill before testing it. Make failure legible and retries useful. Check controls, readability, and accessibility before tuning challenge. | Show what the user learned or accomplished. Give actionable error recovery, practice near their level, and a way to revisit difficult material. |
| Relatedness | Give players a useful way to help each other. Check voice and chat controls, moderation, and entry barriers for newcomers. | Let users choose whether and with whom to share. Start with supportive feedback or cooperation. Check how a returning or low-performing user experiences the group. |

An evaluation brief should name the need, include a concrete observation behind the diagnosis, show the proposed
change, and identify a behavioral outcome and a guardrail. For competence, pair successful independent attempts
with a report of what the person understood. For autonomy, look for voluntary continuation alongside comfort
with pausing. For relatedness, ask about belonging alongside evidence of unwanted contact or exclusion.

## Worked example

A hypothetical language-learning app for adults sees learners quit during pronunciation practice. Observing the
task shows that learners can repeat the exercise but cannot tell which sound the app is asking them to change.

- **Competence.** Offer an audible example and specific feedback on the sound to try again. Let learners replay
  the example and compare the next attempt. Include an alternative practice route if speech recognition is
  unreliable.
- **Autonomy.** Let learners select a topic tied to a conversation they want to have, choose their practice
  cadence, and skip speaking in public settings.
- **Relatedness.** Offer optional practice with a consenting partner and a private route with equivalent
  curriculum access.

Test improved feedback against the existing task with identical access to practice. Check performance on
unfamiliar prompts, self-reported effectiveness, and voluntary return after practice prompts stop. Ask whose
speech the interface still misreads before attributing remaining drop-off to low motivation.

## Evidence and limits

- **Rewards and interest.** In their experimental meta-analysis, Deci, Koestner, and Ryan (1999) found lower
  subsequent free-choice engagement for several expected tangible reward contingencies and higher interest and
  free-choice engagement after positive feedback. Effects varied by contingency and outcome. The contrast is
  especially useful for an already-interesting activity with an announced, contingent reward. Measure behavior
  during the incentive and interest or free choice after removal separately.
- **Disagreement over scope.** Cameron, Banko, and Pierce (2001) reached more qualified conclusions in a
  competing meta-analysis, including differences by initial task interest and how rewards related to
  performance. A salary, an unexpected thank-you, diagnostic feedback, and a prize for logging in carry
  different contingencies. A finding about one should guide a specific test of the others.
- **Games.** Ryan, Rigby, and Przybylski (2006) found that need satisfaction in play predicted outcomes
  including enjoyment or preference across several studies. Their results support measuring these experiences.
  They cannot establish that a specific feature will improve retention in another title.
- **Competence frustration.** Przybylski et al. (2014) found short-term increases in several indicators of
  aggression when play impeded competence, using manipulations such as difficulty and control demands alongside
  other study designs. These findings concern proximal feelings, thoughts, and experimental behaviors. Treat
  them as a reason to test whether players can recover from setbacks. Long-term harm would require separate
  evidence.

## Common mistakes

- Counting nominal options when only one route works or an option is hard to exit.
- Making every encounter easy in the name of competence. Include attainable challenge and a way to learn.
- Inferring relatedness from friend counts, rank, or the presence of chat.
- Reading rapid repeat behavior under incentives as an increase in intrinsic interest.
- Assuming chosen, necessary work has to become intrinsically enjoyable.

## When not to use it

Fix a broken control, unreliable workflow, or inaccessible interface directly. When a user needs to finish a
required task and move on, prioritize task completion and reduce unnecessary friction. Use SDT to check how the
design treats the user where meaningful choices remain.

## Related

- [Flow and challenge](02-flow-and-challenge.md) — match the challenge to the skills the activity asks for.
- [Reinforcement and variable rewards](03-reinforcement-and-variable-rewards.md) — distinguish repeat behavior
  under a contingency from interest after it ends.
- [Meaningful gamification and critiques](../gamification/08-meaningful-gamification-and-critiques.md) — connect
  design to goals people value.
- [Ethical gamification](../ethics/02-ethical-gamification.md) — audit pressure, voluntariness, and exits.

## Sources

- Deci and Ryan, *Intrinsic Motivation and Self-Determination in Human Behavior* (first edition, 1985),
  [Springer](https://link.springer.com/book/10.1007/978-1-4899-2271-7) — original formulation, CET and OIT.
- Ryan and Deci, *Self-Determination Theory and the Facilitation of Intrinsic Motivation, Social Development,
  and Well-Being* (2000), DOI 10.1037/0003-066X.55.1.68,
  [paper](https://selfdeterminationtheory.org/SDT/documents/2000_RyanDeci_SDT.pdf?1f4bf81d_page=1#page=1) —
  needs and the regulation continuum.
- Ryan and Deci, *Self-Determination Theory: Basic Psychological Needs in Motivation, Development, and Wellness*
  (first edition, 2017), [Guilford
  Press](https://www.guilford.com/books/Self-Determination-Theory/Ryan-Deci/9781462528769) — component theories
  and need frustration.
- Chen et al., *Basic Psychological Need Satisfaction, Need Frustration, and Need Strength Across Four Cultures*
  (2015), DOI 10.1007/s11031-014-9450-1, [Ghent University](https://biblio.ugent.be/publication/5815011) —
  evidence for measuring frustration separately.
- Deci, Koestner, and Ryan, *A Meta-Analytic Review of Experiments Examining the Effects of Extrinsic Rewards on
  Intrinsic Motivation* (1999), DOI 10.1037/0033-2909.125.6.627,
  [paper](https://selfdeterminationtheory.org/wp-content/uploads/2014/04/1999_DeciKoestnerRyan_Meta.pdf#page=1)
  — expected rewards, contingencies, and feedback.
- Cameron, Banko, and Pierce, *Pervasive Negative Effects of Rewards on Intrinsic Motivation: The Myth
  Continues* (2001), DOI 10.1007/BF03392017, [paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC2731358/) —
  competing reward meta-analysis.
- Ryan, Rigby, and Przybylski, *The Motivational Pull of Video Games: A Self-Determination Theory Approach*
  (2006), [DOI 10.1007/s11031-006-9051-8](https://link.springer.com/article/10.1007/s11031-006-9051-8) — studies
  underlying PENS.
- Center for Self-Determination Theory, [Player Experience of Need
  Satisfaction](https://selfdeterminationtheory.org/player-experience-of-needs-satisfaction-pens/) — measure
  documentation accompanying Ryan, Rigby, and Przybylski (2006).
- Rigby and Ryan, *Glued to Games: How Video Games Draw Us In and Hold Us Spellbound* (first edition, 2011),
  [Praeger](https://www.bloomsbury.com/us/glued-to-games-9780313362255/) — book-length application to games.
- Przybylski, Deci, Rigby, and Ryan, *Competence-Impeding Electronic Games and Players’ Aggressive Feelings,
  Thoughts, and Behaviors* (2014), DOI 10.1037/a0034820, [corrected
  paper](https://www.selfdeterminationtheory.org/wp-content/uploads/2015/01/2014_PrzyDeciRigbyRyan_JPSP.pdf#page=1)
  — competence frustration studies.
