# Robinhood

**Reviewed:** 2026-12-20 · **Kind:** app · **Category:** retail brokerage

> Robinhood used celebratory and game-like feedback in a product where repeated actions can have financial consequences.
> The case links interface incentives to consumer outcomes and distinguishes a state enforcement action from a withdrawn federal proposal.

## Snapshot

Robinhood publicly opened its commission-free brokerage app in 2015, per its launch announcement.
It targeted retail investors, including people opening their first brokerage account. As of December
2026, the latest quarterly filing describes a retail financial platform earning transaction-based
revenue, net interest, and other revenue including Gold subscriptions. The engagement features
below refer to the period covered by the Massachusetts proceedings.

## Design moves

- **Confetti as immediate feedback.** The Massachusetts consent order describes confetti following a
  first trade and in the free-stock flow. The animation attaches a positive signal to an action
  before anyone knows how the underlying investment will turn out.
  See [reinforcement and variable rewards](../../topics/psychology/03-reinforcement-and-variable-rewards.md).
- **Stock rewards and scratch gestures.** The order describes a free-stock offer and an interface
  that resembled scratching a ticket to reveal the award. The stock and the reveal added an
  uncertain payoff to onboarding or referral actions.
  See [dark patterns](../../topics/ethics/01-dark-patterns.md).
- **Salient prompts and popularity cues.** The order describes push notifications that directed
  customers to a most-popular list. The prompt makes it easy to go from noticing an alert to
  seeing a candidate trade. Popularity can function as an implicit recommendation.
  See the [Fogg Behavior Model](../../topics/gamification/06-fogg-behavior-model.md).

## What worked

- **Documented product behavior.** The interface could convey that a milestone occurred and
  make the next step highly visible. The consent order documents the designs. It supplies
  no controlled estimate of how the confetti affected Robinhood customers' financial returns.
- **Regulator experiment in a simulated market.** The UK Financial Conduct Authority's
  2024 study found that some tested features, including push alerts and a points-based prize
  draw, could increase trade frequency or risk taking. This is evidence about similar mechanics
  in an experiment, with no direct measurement of Robinhood account outcomes.

## What backfired or drew criticism

- **Massachusetts proceedings.** The Massachusetts Securities Division filed an administrative
  complaint in 2020 and amended it in 2021. It challenged digital engagement and other practices.
  The 2024 consent order resolved those proceedings plus a separate data-security investigation,
  imposed a $7.5 million administrative fine, and restricted future use of certain engagement
  features for Massachusetts customers.
  Robinhood neither admitted nor denied the complaint's specified factual allegations or legal
  violations and admitted the specified data-security facts, as stated in the order. The order
  also records the removal of the confetti and scratch-ticket animation in 2021.
- **Federal track as of December 2026.** The US Securities and Exchange Commission requested
  information and comment on digital engagement practices in 2021. In 2023 it proposed rules
  covering conflicts of interest associated with predictive data analytics and similar
  technologies. The SEC withdrew that proposal effective June 17, 2025, according to its rule
  docket. The comment process and the withdrawn proposal are distinct from the Massachusetts order.
- **Metric conflict.** More trades may look like engagement even when they fail to serve an
  investor's stated goals. Celebrate actions with a clear benefit to the user and examine who
  bears the cost of a prompt-driven decision.

## Lessons to transfer

- **Apps.** Inventory every prompt, reward, default, and recommendation on the path to a
  consequential action. Record the user goal, the action the cue encourages, and any revenue
  incentive that can diverge from the user's interest. Review suitability and customer
  outcomes with the relevant legal and compliance team for the jurisdiction. Use the
  [financial decision checks](../../topics/gamification/10-money-loyalty-and-financial-apps.md#apply-the-money-checks-to-financial-decisions)
  for design and audit.
- **Feedback.** Give a neutral, intelligible receipt for submitted orders. For a simulation or
  training product, attach feedback to comparing information or spotting risk, then test
  comprehension and decision quality separately from use frequency.
- **Games.** A celebratory reward can improve the readability of a fictional achievement. A
  purchase, cash-out, or real-money decision needs its own review when game cues carry over.

## Sources

- Robinhood, *Start Investing. Stop Paying* (2015). Public launch, audience, and pricing proposition. [Company announcement](https://robinhood.com/us/en/newsroom/start-investing-stop-paying/)
- Robinhood Markets, *Quarterly Report for September 2026*. Business model and revenue categories. [SEC filing](https://www.sec.gov/Archives/edgar/data/1783879/000178387926000167/hood-20260930.htm)
- Massachusetts Securities Division, *Robinhood Financial LLC Consent Order* (2024). Allegations, admissions, fine, and remedies. [Official order](https://www.sec.state.ma.us/divisions/securities/download/RH-Consent-Order.pdf)
- Massachusetts Secretary of the Commonwealth, settlement announcement (2024). Original complaint date and digital engagement changes. [Enforcement news](https://www.sec.state.ma.us/divisions/news/enforcement-news.htm)
- US SEC, *Request for Information and Comments on Digital Engagement Practices* (2021). Scope of the inquiry. [Official request](https://www.sec.gov/rules-regulations/2021/08/request-information-comments-broker-dealer-investment-adviser-digital-engagement-practices-related)
- US SEC, *Conflicts of Interest Associated with the Use of Predictive Data Analytics* (2023 proposal, withdrawn 2025). Rulemaking history. [Official docket](https://www.sec.gov/rules-regulations/2025/06/s7-12-23)
- UK Financial Conduct Authority, *Digital Engagement Practices: A Trading Apps Experiment* (2024). Experimental evidence and limits. [Research note](https://www.fca.org.uk/publications/fca-research/research-note-digital-engagement-practices-trading-apps-experiment)
