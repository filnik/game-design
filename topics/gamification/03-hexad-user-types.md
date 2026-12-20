# HEXAD gamification user types

**Reviewed:** 2026-12-20 · **Applies to:** both · **Level:** practice

> Andrzej Marczewski's HEXAD describes motives people may bring to a gameful system. Use it to generate and test different ways of supporting the same core activity. Someone may score highly on several motives, and which one matters can depend on the task and context.

## The idea

Marczewski describes the model in *Even Ninja Monkeys Like to Play* (2015). RAMP groups the motives he calls
intrinsic: **Relatedness**, or connection with others, **Autonomy**, or room to choose and create,
**Mastery**, or growing skill, and **Purpose**, or contributing to something that matters. RAMP overlaps
with [Self-Determination Theory](../psychology/01-self-determination-theory.md). In that theory, autonomy,
competence, and relatedness are basic psychological needs. A person can personally endorse a meaningful
goal and still pursue it for its outcome, so RAMP's Purpose can include internalized extrinsic motivation
in SDT terms.

| Type in Marczewski (2015) | Motive | Design options to test |
| --- | --- | --- |
| Philanthropist | Purpose through helping others without expecting a payoff | Give a helpful explanation, volunteer to mentor, or contribute to a shared resource. |
| Socialiser | Relatedness and connection | Make it easy to participate in an opt-in group, find a partner, or exchange encouragement. |
| Free Spirit | Autonomy, exploration, or expression | Choose among viable strategies, create a variant, or customize a workspace. |
| Achiever | Mastery through learning and overcoming challenges | Offer calibrated practice, informative feedback, and milestones that reflect demonstrated skill. |
| Player | Extrinsic rewards such as points, prizes, or status signals | Use clear criteria for modest rewards, and tie credit to the quality of the target behavior. |
| Disruptor | Changing or influencing the system | Offer suggestions, voting, or a bounded space to propose and test changes. Moderate behavior that harms others. |

The Disruptor can change a system constructively or undermine it. Marczewski distinguishes this change-oriented
motive from the Player's pursuit of rewards. An Achiever and a Player can both earn a badge. One might value
the skill it records and the other the benefits it unlocks. Ask what the feature is providing in practice.

### Periodic Table of Gamification Elements

Marczewski's 2017 poster organizes elements as numbered, color-coded tiles, each with a short symbol and a
name. The legend groups patterns under **Reward Schedule**, **General**, and the type-linked categories
**Socialiser**, **Achiever**, **Free Spirit**, **Philanthropist**, **Player**, and **Disruptor**.
The author's catalog expands the tiles with brief implementations. Use the categories to find candidates
for a specific need.

| Group | Examples from the poster and how to interpret them |
| --- | --- |
| Reward Schedule | Fixed, random, or time-dependent reward delivery. Choose a schedule whose incentives and risks fit the task. |
| General | Onboarding, signposting, and progress feedback help people understand the system and their next action. |
| Socialiser and Philanthropist | Teams organize interaction. Knowledge sharing gives people a way to help. |
| Achiever and Free Spirit | Challenges test skill. Branching choices and customization give users room to direct their experience. |
| Player and Disruptor | Points and prizes offer external incentives. Voting and tools for proposing changes give users influence. |

Treat each category as a design prompt. A shared challenge can support relatedness or mastery depending on
the rules, scoring, and people involved. The chart supplies vocabulary for the discussion. Assess the
effect on the specific audience.

### GAME design framework

Marczewski's GAME process (2014) can guide an iteration around the user types.

| Step | What to produce |
| --- | --- |
| Gather | A brief with the user goal, target behavior, current barriers, audience, and measure of success. |
| Act | A prototype that makes the desired action useful and tests a concrete motivational hypothesis with users. |
| Measure | Observations on task quality, reported experience, and unwanted effects, alongside usage and outcome data. |
| Enrich | Improvements to feedback, challenge, or choices based on what you learned. Repeat the cycle as user needs change. |

## How to apply it

1. **Start with the task and lived context.** Ask what users already want to accomplish and where they
   struggle. Watch them use the core feature. Record what works for solo users and people with less time,
   experience, or access.
2. **Generate options through HEXAD.** For the same behavior, ask how users might learn, choose, connect,
   contribute, earn recognition, or improve the system. Write each option as a motive, feature, and
   observable benefit. Prioritize options that address actual observations.
3. **Choose options within a shared experience.** Start with a useful default and offer opt-in paths where
   preferences meaningfully differ. Let users change their choices. Use explicit preferences or observed
   needs to guide testing. Avoid predicting a type from age, job role, or a single click.
4. **Use a questionnaire when it answers a research question.** Tondello et al. (2016) used a 24-item
   self-report instrument with four items per motive. Krath et al. (2023) validated Hexad-12, a 12-item
   version with two per motive. Use published wording and scoring instructions for the chosen version
   and language. Keep a score for each motive, preserve ties, and treat small differences with caution.
   Explain the purpose of collecting profiles and limit access to the data.
5. **Validate the design hypothesis.** Observe actual choices and outcomes as users try the features. To
   test personalization, compare tailored suggestions with the same options users can select themselves
   or with a useful default. Measure retention only where return serves the user, and track access,
   perceived pressure, and quality. Remove segments that do not change a design decision.

When testing personalization, specify who chooses the option and when it can change. Nahum-Shani et al.
(2018) describe just-in-time adaptive interventions in terms of decision points, inputs, available actions,
and rules. Use those terms to document the policy alongside its intended user outcome.

| Approach | Decision policy for the language-learning example |
| --- | --- |
| User settings | Learners choose a scenario and whether and when to see a practice prompt. Keep choices editable and default to a private, manual retry. |
| Behavior-based rule | With adaptation enabled, suggest a retry variant at the lesson summary when a recent attempt shows a defined error. Use the manual path when there is no relevant attempt or when the signal is missing. |
| Model-assisted suggestion | At the same eligible moment, let a versioned model rank approved variants using recent task errors and chosen goals. Use the manual path when inputs are missing, the model is unavailable, or no suggestion meets the quality criteria. |

Apply opt-in and quiet periods before showing any adaptive prompt. Explain why a variant appeared, and
let the learner dismiss it, choose another, or switch off adaptation. Record the policy or model version,
permitted input signals, reason, output, and override in a restricted log with a retention limit. Avoid
storing raw conversations for this audit. Give an owner a way to suspend suggestions and restore manual
choices. These are practical controls informed by the NIST AI RMF (Tabassi, 2023).

## Worked example

A hypothetical language-learning app for adults wants learners to practice a difficult conversation again
after feedback. Interviews suggest that some learners want to test their speaking skills, some want to choose
a more relevant scenario, and some would like to help their peers.

- **Gather.** Observe what happens after an initial exchange. Find out whether learners understand the
  correction and have a reason to retry. Track successful reuse of a phrase in a new conversation.
- **Act.** Give everyone a private retry with an explanation and a chance to improve. Offer a choice of
  scenario for autonomy and a harder variant for mastery. Test optional, moderated prompt sharing for
  learners who want to contribute. Give learners access to all these paths.
- **Measure.** Compare the improved retry with the previous experience. Check who uses the options and
  whether learners can transfer what they practiced. Review whether sharing introduces pressure or leaves
  useful material inaccessible to solo learners.
- **Test adaptation.** Compare each suggestion policy with the same variants available manually. Use
  transfer to a new conversation as the outcome. Replay missing signals, ignored suggestions, quiet
  periods, and overrides. Check for wrong-level suggestions, repeated pressure, or loss of access across
  proficiency levels, supported languages, and device or connectivity conditions. Set harm thresholds in
  advance and suspend a policy when it breaches them.
- **Enrich.** Add scenario variants when learners ask for greater relevance. If sharing is rarely useful,
  investigate barriers through interviews and simplify or remove it if the contribution path fails to help.

## Evidence and limits

- **Initial validation.** Tondello et al. (2016), in the full CHI PLAY proceedings, used reliability and
  exploratory factor analyses, including a test–retest assessment. The study also related subscale scores to
  stated game-element preferences. Its initial sample of 133 participants limits generalization.
- **Broader validation.** Tondello et al. (2019) found structural support in English and Spanish using
  larger samples and confirmatory factor analyses. They identified room for improvement, particularly in
  the Achiever and Free Spirit subscales.
- **Short version.** Krath et al. (2023) selected items using data from two previous studies and confirmed
  the shorter instrument in a new sample. They reported improved model fit, reliability, and convergent and
  discriminant validity compared with the original scale in their analyses.
- **Replication in new populations.** Santos et al. (2023) reported problems with the Disruptor subscale
  in Brazilian Portuguese adolescents. In Hong Kong, Fong et al. (2025, published online 2024) found a
  better fit for the short version than the original among young gamers. Some subscales still showed
  weaker reliability.

These studies support HEXAD as a self-report instrument, with strength varying by version, subscale, and
population. Reported preferences and observed behavior answer different questions. Matching a feature to a
score is a product hypothesis that requires its own test.

Hallifax et al. (2019) used a crowdsourced study of game-element scenarios. Responses varied with the
implementation and reported preferences extended beyond a single dominant type. This supports testing
options in context. The study leaves open whether automatic tailoring improves skill or long-term use.

## Common mistakes

- Making separate products for every type before confirming meaningful preference differences.
- Assigning each user a fixed identity based on their highest score.
- Equating a preference for helping with a willingness to do unpaid moderation or mentoring.
- Assuming a mechanic has the same effect wherever its tile appears.
- Calling people Disruptors because they report defects, criticize a policy, or need an exception.

## When not to use it

- For straightforward tasks, fix friction and test the default workflow before adding motivational variants.
- When sample size or local translation quality makes subscale comparisons unreliable, use the motives as
  interview and ideation prompts.
- Keep HEXAD profiles out of employment, eligibility, or access decisions.

## Related

- [Self-Determination Theory](../psychology/01-self-determination-theory.md) — distinguishes need support from types of motivation.
- [Player motivation models](../psychology/05-player-motivation-models.md) — compare audience research lenses.
- [Gamification elements](07-gamification-elements-catalog.md) — reviews elements and their trade-offs.

## Sources

- Andrzej Marczewski, *Even Ninja Monkeys Like to Play: Gamification, Game Thinking & Motivational Design* (first edition, 2015), CreateSpace Independent Publishing Platform — HEXAD, RAMP, and mechanics.
- Andrzej Marczewski, [*HEXAD: A Player Type Framework for Gamification Design*](https://www.gamified.uk/user-types/amp/?noamp=mobile) (2024 update), Gamified UK — types and motives.
- Andrzej Marczewski, [*The Periodic Table of Gamification Elements*](https://www.gamified.uk/2017/04/03/periodic-table-gamification-elements/) (2017), Gamified UK — poster and grouping of elements.
- Andrzej Marczewski, [*52 Gamification Mechanics and Elements*](https://www.gamified.uk/user-types/gamification-mechanics-elements/) (undated catalog), Gamified UK — explanations and examples of the elements.
- Andrzej Marczewski, [*GAME: A Design Process Framework*](https://www.gamified.uk/2014/05/07/game-design-process-framework/) (2014), Gamified UK — Gather, Act, Measure, Enrich.
- Gustavo F. Tondello et al., [*The Gamification User Types Hexad Scale*](https://www.gamefulbits.com/wp-content/uploads/2016/09/2016-The-Gamification-User-Types-Hexad-Scale.pdf#page=1) (2016), CHI PLAY, DOI 10.1145/2967934.2968082 — original instrument and validation.
- Gustavo F. Tondello et al., [*Empirical Validation of the Gamification User Types Hexad Scale in English and Spanish*](https://www.sciencedirect.com/science/article/pii/S1071581918306001) (2019), *International Journal of Human–Computer Studies*, DOI 10.1016/j.ijhcs.2018.10.002 — cross-language structural validation.
- Jeanine Krath et al., [*Hexad-12: Developing and Validating a Short Version of the Gamification User Types Hexad Scale*](https://www.gamefulbits.com/wp-content/uploads/2023/04/2023-Hexad-12.pdf#page=3) (2023), CHI, DOI 10.1145/3544548.3580968 — short form and validation.
- Ana Cláudia Guimarães Santos et al., [*Psychometric Investigation of the Gamification Hexad User Types Scale with Brazilian Portuguese Adolescents Speakers*](https://www.nature.com/articles/s41598-023-45544-y) (2023), *Scientific Reports*, DOI 10.1038/s41598-023-45544-y — replication and subscale limitations.
- Ted C. T. Fong et al., [*Validation of the 12-item Gamification User Types Hexad Scale in 1,610 Hong Kong Young Gamers*](https://link.springer.com/article/10.1007/s11469-024-01367-0) (2025, published online 2024), *International Journal of Mental Health and Addiction*, DOI 10.1007/s11469-024-01367-0 — comparison of short and full forms in another population.
- Stuart Hallifax, Audrey Serna, Jean-Charles Marty, Guillaume Lavoué and Elise Lavoué, [*Factors to Consider for Tailored Gamification*](https://doi.org/10.1145/3311350.3347167) (2019, CHI PLAY) — how element implementations and user profiles relate to stated preferences.
- Inbal Nahum-Shani et al., [*Just-in-Time Adaptive Interventions (JITAIs) in Mobile Health*](https://doi.org/10.1007/s12160-016-9830-8) (2018, *Annals of Behavioral Medicine*) — components and design principles for adaptive delivery.
- Elham Tabassi, [*Artificial Intelligence Risk Management Framework (AI RMF 1.0)*](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-ai-rmf-10) (2023, NIST) — voluntary framework for governing, measuring, and managing AI risks.
