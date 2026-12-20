# Reinforcement and variable rewards

**Reviewed:** 2026-12-20 · **Applies to:** both · **Level:** foundation

> Reinforcement describes a consequence that makes a behavior more likely to recur. Schedules describe when that
> consequence follows a response. Use them to audit what behavior a design encourages and where uncertainty
> obscures cost, creates pressure to keep trying, or makes stopping difficult.

## The idea

In operant conditioning, behavior changes as a function of its consequences. A consequence qualifies as a
reinforcer when the behavior increases under that contingency. A designed reward can fail this test or reinforce
a different action, such as repeating a claim screen instead of practicing a skill. Positive reinforcement adds
a consequence and negative reinforcement removes one. Both increase the behavior. Punishment, in the technical
sense, decreases it.

Ferster and Skinner (1957) studied how the terms on which a response earns reinforcement change its pattern.
Ratio schedules depend on response count. Interval schedules deliver reinforcement for the first qualifying
response after an interval elapses.

| Schedule (Ferster and Skinner, 1957) | Contingency | Pattern observed under controlled schedules | Design audit example |
|---|---|---|---|
| Fixed ratio (FR) | A known number of responses. | A pause may follow reinforcement, then responses can occur in a steady run. Reinforcing every response is the simplest special case. | A known number of valid actions earns a milestone. Check whether users rush or repeat low-quality actions to complete it. |
| Variable ratio (VR) | A varying number of responses with some long-run average. | Often sustained, relatively high response rates with fewer predictable pauses. | A spin pays only on some attempts. The number of attempts before a payout varies. |
| Fixed interval (FI) | The first response after a predictable interval. | Under some conditions, responding pauses after reinforcement and increases as the interval elapses. | After a known cooldown, the next qualifying action collects an available benefit. Delivery at a fixed time with no response required differs from FI. |
| Variable interval (VI) | The first response after a varying interval. | Often steadier responding than under FI, as there is no predictable deadline to approach. | A resource becomes available at changing intervals and checking collects it. Count the checks separately from the time until availability. |

These are patterns observed under controlled contingencies. Effort, reward value, alternative activities, prior
learning, and visible cues matter in products. Unpredictable flavor text with the same benefit on every response
varies the outcome's presentation while preserving continuous delivery of that benefit. It helps to name the
specific outcome and action before assigning a schedule.

### Prediction error and near misses

Schultz, Dayan, and Montague (1997) compared activity of midbrain dopamine neurons in conditioning experiments
to a reward prediction error signal. An unexpected reward can increase the signal. Once a cue reliably predicts
it, a response can shift to that cue. Omitting an expected reward can produce a decrease at the expected time.
The account concerns updating predictions. Tracking opens, session duration, or delight in a product gives no
direct measure of neural activity.

A near miss is a loss that appears close to success. In Clark et al.'s (2009) simplified slot task, near misses
were rated less pleasant than full misses. They increased reported motivation to continue when participants
chose the symbol themselves. A review by Barton et al. (2017) found variation across measures and study
designs. In a skill task, coming close can provide genuine information about what to change.
In an independent chance draw, visual proximity to a win gives no evidence that the next attempt is more likely
to pay.

### Slots, loot boxes, and difficulty stopping

For a slot payout or a desired loot-box item with independent per-attempt odds, each new attempt is another
chance and the response count before that outcome varies. A box can always contain something while the rare
outcome follows a variable ratio. Guaranteed thresholds, changing pools, and odds that change with prior draws
modify this simple schedule. Audit what players actually value, whether attempts exhaust currency, and whether a
desirable outcome has a deterministic route.

Natasha Dow Schüll's *Addiction by Design* (2012) uses ethnographic fieldwork on electronic gambling to describe
how machine design, venues, and players' circumstances interact. The account includes rapid, continuous play and
the pursuit of absorption. Variability is one part of that experience. Financial stakes, the cost of a repeat
attempt, and the absence of a natural break can all change the consequences of repeating.

## How to apply it

1. Write down the response, outcome, and contingency. Specify what a user pays in time, money, attention, or
   missed opportunities and whether any progress can be lost.
2. Name the user benefit. For a useful action, preserve reliable feedback and progress. Consider surprise in
   presentation, exploration, or cosmetic variety after the benefit is secured.
3. Walk through a disappointing session from the user's perspective. Check repeated attempts, hidden costs,
   misleading near misses, interrupted tasks, and blocked exits. Include the experience of people who would
   rather stop, including young players if they can access the feature.
4. Prototype a bounded version. Use clear end points and explicit costs, allow skip and pause, keep required
   progress predictable, and provide a deterministic way to obtain important items. Remove paid random draws
   where the intended value can be served without them.
5. Test quality of the underlying activity and the ability to stop. Track repeated claims without meaningful
   progress, unusually long sequences, perceived pressure, and, where applicable, concentrated spend or refunds.
   Ask users after play whether continuing matched what they intended to do. Specify which signals trigger
   removal or revision.

| Varied design | Benefit to test | Reasons to remove or revise |
|---|---|---|
| Occasional optional cosmetic variation after normal play | Discovery and delight in something already enjoyable. | Users repeat low-value actions to chase an outcome or feel that ignoring it costs progress. |
| Random challenges with legible rules | Practice in choosing among changing situations. | A bad draw blocks essential progress without a meaningful response or recovery path. |
| Paid repeated draws with a rare desirable prize | The same desired content can be tested with direct access or a predictable earn path. | Repeating carries real cost, rare outcomes dominate attention, or users report chasing losses. |

## Worked example

In a hypothetical cozy farming and crafting game, the design goal is to make the world feel responsive to the
player. A first proposal makes a needed crafting ingredient drop at random from each repeated harvest.

Start with a predictable harvest yield for recipes. Vary harmless ambient details, such as which animal visits
the farm after chores. Let players learn where to encounter an animal during ordinary exploration. Skip scarcity
windows and paid repeat attempts. Close the day with a clear summary and a save point. During playtests, ask
what players expected to get from another harvest and whether they could comfortably stop once their plan was
complete.

In a hypothetical habit-tracking app for daily exercise, reliably show the completed activity and what it
contributes to the user's goal. An occasional new post-workout reflection prompt can add variety. Make it
dismissible and keep the data and next plan accessible. Evaluate usefulness and sustainable exercise alongside
taps and opens.

## Evidence and limits

- **Schedule evidence.** Ferster and Skinner (1957) provide controlled evidence for the schedule patterns.
  Transfer to apps with changing goals and multiple competing rewards is a product hypothesis. People can return
  for friends, practice, curiosity, or an external deadline.
- **Neural evidence.** Schultz, Dayan, and Montague (1997) link learned prediction to recorded neuronal
  responses. That finding cannot establish a dopamine response or addictive effect for an individual feature.
- **Gambling risk.** Zendle and Cairns (2018, 2019) found and replicated a survey association between loot-box
  spending and problem gambling severity. The designs leave direction of causation open. Schüll's (2012)
  fieldwork gives evidence about lived experience and the surrounding machine design. It does not estimate
  prevalence across games.
- **Near misses.** Clark et al. (2009) and the Barton et al. review (2017) support taking misleading
  feedback seriously. A brief laboratory increase in reported urge and a persistent pattern of real-world harm
  are different outcomes.

## Common mistakes

- Calling any unpredictable event a variable-ratio schedule without specifying the response and target outcome.
- Inferring satisfaction from repetition while ignoring the cost or value of the repeated action.
- Treating a near miss in a random draw as progress toward the next success.
- Using a reveal animation to conceal a loss or make an outcome with negative net value look like a win.
- Testing only with users who kept playing and overlooking users who quit or had trouble stopping.

## When not to use it

Keep required outcomes predictable in workplace, learning, and other essential tasks. In designs for minors,
avoid paid random rewards and features that pressure repeated attempts. Where risk already comes from monetary
stakes or repeated spending, evaluate compensation, exits, and direct alternatives using the ethics guidance.

## Related

- [Dark patterns](../ethics/01-dark-patterns.md) — identify misleading feedback, pressure, and obscured costs.
- [Ethical gamification](../ethics/02-ethical-gamification.md) — assess autonomy, viable exits, and proportion.
- [Loot boxes and monetization law](../ethics/03-loot-boxes-and-monetization-law.md) — check the dated
  jurisdiction-specific rules before release.
- [Minors and wellbeing](../ethics/04-minors-and-wellbeing.md) — incorporate age-appropriate design and
  guardrails.
- [Randomness and uncertainty](../game-design/systems/05-randomness-and-uncertainty.md) — preserve decision
  quality when introducing chance.

## Sources

- Ferster and Skinner, *Schedules of Reinforcement* (first edition, 1957), Appleton-Century-Crofts, [B. F. Skinner
  Foundation
  copy](https://www.bfskinner.org/wp-content/uploads/2015/05/Schedules_of_Reinforcement_PDF.pdf#page=3) —
  foundational experiments and schedule definitions.
- Schultz, Dayan, and Montague, *A Neural Substrate of Prediction and Reward* (1997), DOI
  10.1126/science.275.5306.1593, [paper](https://www.gatsby.ucl.ac.uk/~dayan/papers/sdm97.pdf#page=1) —
  prediction error and neuronal activity.
- Clark, Lawrence, Astley-Jones, and Gray, *Gambling Near-Misses Enhance Motivation to Gamble and Recruit
  Win-Related Brain Circuitry* (2009), DOI 10.1016/j.neuron.2008.12.031,
  [paper](https://motivation.site.wesleyan.edu/files/2016/06/Clark-2009-Neuron1.pdf#page=1) — laboratory
  near-miss experiment.
- Barton et al., *The Effect of Losses Disguised as Wins and Near Misses in Electronic Gaming Machines: A
  Systematic Review* (2017), DOI 10.1007/s10899-017-9688-0, [Bournemouth University
  copy](https://eprints.bournemouth.ac.uk/35502/1/Barton%20et%20al.%202017.pdf#page=1) — review of behavioral
  and psychological outcomes.
- Schüll, *Addiction by Design: Machine Gambling in Las Vegas* (first edition, 2012), [Princeton University
  Press](https://press.princeton.edu/books/ebook/9781400834655/addiction-by-design) — ethnography of electronic
  gambling.
- Zendle and Cairns, *Video Game Loot Boxes Are Linked to Problem Gambling: Results of a Large-Scale Survey*
  (2018), DOI 10.1371/journal.pone.0206767, [PLOS
  ONE](https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0206767) — cross-sectional
  association.
- Zendle and Cairns, *Loot Boxes Are Again Linked to Problem Gambling: Results of a Replication Study* (2019),
  DOI 10.1371/journal.pone.0213194, [PLOS
  ONE](https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0213194) — replication in another
  sample.
