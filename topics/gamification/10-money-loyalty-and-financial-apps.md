# Money, loyalty, and financial apps

**Reviewed:** 2026-12-20 · **Applies to:** apps · **Level:** advanced

> Earn-and-burn loyalty gives customers a balance they can exchange for benefits. Financial apps can
> make a goal or decision easier to understand, but a reward or prompt can also drive spending,
> borrowing, or trading that the customer would otherwise avoid. Name the customer benefit and trace
> the consequences of acting, waiting, and declining before choosing a mechanic.

## The idea

Spendable points represent a claim on a program's reward catalog. Status tracks eligibility for a
set of privileges over a qualification period. A savings goal measures progress toward a customer
objective. Give each a distinct unit and explain what changes it. Kivetz, Urminsky, and Zheng's
2006 loyalty research gives a reason to test whether a visible threshold changes purchase timing.
Use [behavioral economics for engagement](../psychology/04-behavioral-economics-for-engagement.md) to
choose and test a progress cue. [Original study](https://business.columbia.edu/sites/default/files-efs/pubfiles/1200/goalgradient.pdf)

In financial services, regulators use *digital engagement practices* for techniques such as
behavioral prompts, personalization, and game-like feedback. The SEC's August 2021 request for
comment used the term for broker-dealers and investment advisers. Record both the customer outcome
and what the firm earns from the action, such as a fee, interest, or transaction revenue.
[SEC request](https://www.sec.gov/rules-regulations/2021/08/request-information-comments-broker-dealer-investment-adviser-digital-engagement-practices-related)

## How to apply it

### Design an earn-and-burn loyalty program

1. **Write the offer around a customer benefit.** Choose a behavior to test and a useful reward a member
   can earn through ordinary purchases. For each offer, specify qualifying purchases and channels, the
   earn rule after discounts and returns, when points become available, the redemption threshold, eligible
   inventory, exclusions, and any minimum spend or remaining cash due. Compare a small, attainable
   reward with a higher-value option. Show the real price and the value a member can use on the intended
   purchase. Test whether occasional members can reach a useful reward without making extra purchases.
2. **Trace the ledger and status separately.** Start with [redeemable points in economy design](../game-design/systems/03-economy-design.md#redeemable-points-in-apps).
   Give spendable points and tier qualification separate balances and clocks. Write the tier threshold,
   window, privileges, and downgrade and requalification rules. Walk a partial return after earned
   points were spent, a canceled order paid partly with points, an expired balance, and an unavailable
   reward. Specify which entries reverse, when tender or points are restored, what happens to tier
   eligibility, and how the member can challenge an error.
3. **Forecast fulfillment and breakage by issue cohort.** Breakage is the share of issued points ultimately
   expected to go unredeemed. Track redemption, expiry, reversals, and still-open balances separately.
   Estimate breakage from cohorts with enough time to redeem. Model fulfillment cost using the likely
   reward mix and the actual cost of each item or discount. Forecast support and partner costs, and test
   higher redemption, a shift to expensive rewards, and a surge before expiry. Inspect long-lived balances
   by visit frequency and investigate whether stock, access, or confusing terms block redemption.
   Reconcile the operating forecast with the finance owner's liability model.
4. **Estimate incremental margin against a holdout.** Randomly assign eligible customers to the proposed
   offer or current experience. If customers share offers within stores, consider assignment by store.
   Compare contribution margin per eligible customer over ordinary purchase cycles and after the offer
   ends. Deduct fulfillment, servicing, and offer costs, counting discounts once if margin already reflects
   them. Use pre-offer purchase cadence to examine occasional and habitual customers. Check whether
   the offer moved purchases earlier or shifted them from full-price items. Track reachable redemption,
   returns, complaints, and pressure to spend by segment. Redemption totals alone cannot identify lift.
5. **Publish expiry and changes where members act.** Show the amount expiring, the date and applicable
   time zone, what triggers expiry, and how members can redeem. Place the terms at enrollment, earning,
   and redemption. Before a change, compare what identical balances can buy under both versions, by tier
   and visit frequency. State the effective date, treatment of earned points and status, and remedy for
   failed redemptions. Consider honoring existing terms for accrued points or offering a usable redemption
   window. Test whether occasional members can use that window without another purchase.

### Apply the money checks to financial decisions

1. **Set the fit and flags for the feature.** Use the [proportion matrix](../../playbook/01-proportion-matrix.md#detect-the-product-kind).
   Start with Marketplace and e-commerce for ordinary retail rewards. Apply **F** wherever a cue can
   influence a consequential decision about spending, payments, borrowing, savings, or assets, including
   retail checkout that presents credit and reimbursement in a B2B workflow. Use the Fintech and trading
   row when handling money or assets is the feature's primary job. Apply **M** when minors can reach it
   and **G** when paid chance or simulated gambling is involved.
2. **Audit the decision from cue to recovery.** List each default, ranking, reward, prompt, and confirmation
   in order. Record who sees it, what action it favors, how the firm benefits, and what happens if a
   customer waits or declines. Check the market and entity, applicable suitability or appropriateness
   requirements, fees or repayment costs, risk, and the final amount. Follow refusal, pause, reversal or
   correction, and support through the [dark-pattern audit](../ethics/01-dark-patterns.md#how-to-apply-it).
3. **Choose feedback for the customer's job.** Start with progress, receipts, and useful reminders that
   leave the customer in control. Inspect the combined flow when cues stack.

   | Feature | Design to test | What to check |
   | --- | --- | --- |
   | Savings goals and purchase round-ups | Show private progress toward a chosen goal. Explain the round-up rule, preview the transfer, and offer opt-in, a cap, and an easy pause. Give members a contribution path independent of purchases. | Check net savings after withdrawals, failed transfers, overdraft or cash shortfalls, and recovery after a pause. A progress meter can show that a goal is already funded. |
   | Investing and trading | Show order status with a neutral receipt. Offer user-set alerts with controls for timing and frequency. Default to omitting trade confetti, transaction streaks, and trader rankings. Review a popularity list and the push prompt leading to it together. | Check whether a customer treats rank or an alert as advice, understands order costs and risks, and can dismiss the cue without trading. Review disproportionate changes in turnover, concentration, or exposure to risky products. |
   | Credit and buy now, pay later | Show the full purchase price, total repayment, due dates, fees, and consequences of missed payments before choice. Keep the pay-in-full option visible and use factual reminders for existing obligations. | Check whether a preselected installment option, credit unlock, or bonus for borrowing encourages debt. Test understanding of overlapping repayments and what happens to both the refund and the payment schedule after a return. |
   | Crypto rewards | Inventory referral, deposit, and trading incentives. Identify the token, what the customer must do to receive it, who funds it, and any holding or transfer restrictions. Route promotional rewards for market-specific review. | Check volatility, fees, lockups, ability to withdraw, and whether a displayed token amount obscures a changing cash value. Apply the relevant chance and age checks to draws. |

4. **Set a release decision.** Compare with a plain flow on tasks such as explaining the price or choosing to
   wait. Record the intended customer outcome, guardrail, evidence, and owner for each cue. Include people
   with different financial literacy, budgets, or experience. Test potentially harmful variants in a simulation
   first. Agree with the compliance owner on when to block or remove a cue before a live test. Treat increased
   volume as a possible harm when it comes with worse decisions or financial outcomes.

## Worked example

In a hypothetical B2B expense-reporting tool, a finance team considers a status tier for employees who use
the corporate card. The employee's job is to submit a valid claim and receive the correct reimbursement.
Use the B2B row for claim handling and apply F to the payment and correction paths. A card-use tier would
favor a payment method even when another route better serves the employee or the expense policy.

Test a private checklist for missing evidence and a status display for submitted, approved, and paid claims.
Show the reimbursement amount and where to dispute a short payment. Walk a refunded card expense through
the correction path and a declined card payment through manual reimbursement. Compare valid claims paid
correctly and on time against the plain workflow. Check missed claims, duplicate reimbursements, support
requests, and delays for people who cannot use the corporate card.

## Evidence and limits

- **Retail behavior.** The peer-reviewed café research by Kivetz, Urminsky, and Zheng (2006) found that
  customers bought more frequently as a reward approached. Purchase acceleration can change the timing
  of an existing purchase. Use a holdout and follow-up to estimate lasting lift and net margin for the
  actual offer. [Original study](https://business.columbia.edu/sites/default/files-efs/pubfiles/1200/goalgradient.pdf)
- **Reward failures.** The CFPB's May 2024 analysis of credit-card complaints documents unexpected
  conditions, devaluation, redemption problems, and revocation. Use these reports to identify failure
  paths for retail testing and use the retailer's own data to estimate how often they occur there.
  [CFPB issue spotlight](https://files.consumerfinance.gov/f/documents/cfpb_credit-card-rewards_issue-spotlight_2024-05.pdf)
- **Trading outcomes.** The FCA's June 2024 online experiment found that some tested features, including
  push notifications and points with a prize draw, could increase trading frequency and risk-taking
  in the simulated environment. The FCA's April 2025 analysis of real trading records linked use of
  apps with more engagement practices to worse returns and more large losses. It measures an association
  and cannot isolate the effect of an individual cue. [FCA experiment](https://www.fca.org.uk/publications/fca-research/research-note-digital-engagement-practices-trading-apps-experiment) · [FCA observational study](https://www.fca.org.uk/publications/occasional-papers/66-behavioural-data-analysis-digital-engagement-practices-investment-outcomes)

### Regulatory references as of December 2026

- **US SEC.** The August 27, 2021 request sought information on digital engagement practices used by
  broker-dealers and investment advisers. The July 26, 2023 predictive data analytics proposal addressed
  conflicts of interest arising from firms' use of such technologies in investor interactions.
  The SEC withdrew the proposal effective June 17, 2025. Review the applicable existing requirements
  for the feature. [2021 request](https://www.sec.gov/rules-regulations/2021/08/request-information-comments-broker-dealer-investment-adviser-digital-engagement-practices-related) · [2023 proposal and 2025 withdrawal](https://www.sec.gov/rules-regulations/2025/06/s7-12-23)
- **US FINRA.** Rule 2210 sets fair and balanced content standards for member communications.
  The March 8, 2022 notice on complex products and options reminds members of sales practice
  obligations and cites the question of when digital prompts could amount to a recommendation
  under Regulation Best Interest. Have compliance evaluate the actual prompt and audience.
  [Communications rule](https://www.finra.org/rules-guidance/rulebooks/finra-rules/2210) · [Regulatory notice](https://www.finra.org/rules-guidance/notices/22-08)
- **Massachusetts.** The Securities Division's December 16, 2020 administrative complaint against
  Robinhood alleged that its engagement practices encouraged frequent trading. The January 18, 2024
  consent order restricts specified features for Robinhood's Massachusetts customers, including
  celebratory imagery tied to trade frequency. See [Robinhood](../../gallery/apps/07-robinhood.md) for
  the case and scope of settlement. [Complaint](https://www.sec.state.ma.us/divisions/securities/download/MSD-Robinhood-Financial-LLC-Complaint-E-2020-0047.pdf) · [Consent order](https://www.sec.state.ma.us/divisions/securities/download/RH-Consent-Order.pdf)
- **UK FCA.** The Consumer Duty, set out in the FCA's July 2022 final rules and guidance, requires
  in-scope firms to act to deliver good retail customer outcomes and avoid causing foreseeable harm.
  Its consumer-understanding outcome covers communications that support informed decisions. The FCA's
  April 11, 2025 trading-app review connects engagement practices to the Duty and calls for firms to
  monitor customer outcomes. [Handbook rules](https://api-handbook.fca.org.uk/files/sourcebook/PRIN.pdf) · [Multi-firm review](https://www.fca.org.uk/publications/multi-firm-reviews/trading-apps-high-level-observations)
- **UK credit and crypto.** The FCA's February 2026 final rules brought third-party lenders offering
  covered deferred payment credit within regulation from July 15, 2026. A merchant offering its own
  deferred payment credit directly falls outside that change. The FCA's cryptoasset financial
  promotions instrument took effect on October 8, 2023 and restricts monetary and non-monetary
  incentives to invest in retail promotions for qualifying cryptoassets. Check the promotion, the
  benefit, and applicable exceptions before launch.
  [Deferred payment credit](https://www.fca.org.uk/publications/policy-statements/ps26-1-regulation-deferred-payment-credit) · [Cryptoasset financial promotions instrument](https://api-handbook.fca.org.uk/files/instrument/2023/FCA_2023_27.pdf)
- **EU ESMA.** The August 3, 2023 MiFID II product-governance guidelines call on distributors to assess
  whether gamification used in distribution serves the interests of the intended client group.
  The December 14, 2023 digitalisation discussion paper explores how practices can favor short-term trades
  or costlier products and proposes focusing on long-term investor outcomes. The European Parliament
  rejected the provisional agreement on the separate retail investor protection directive on
  November 12, 2026. [ESMA guidelines](https://www.esma.europa.eu/sites/default/files/2023-08/ESMA35-43-3448_Guidelines_on_product_governance.pdf) · [ESMA discussion paper](https://www.esma.europa.eu/sites/default/files/2023-12/ESMA35-43-3682_Discussion_Paper_on_MiFID_II_investor_protection_topics_linked_to_digitalisation.pdf) · [Parliament plenary record](https://research.europarl.europa.eu/EPRS_ATA(2026)797036)

## Common mistakes

- Counting points issued, engagement, or gross sales as evidence of incremental profit.
- Turning tier expiry into pressure to buy and modeling inaccessible redemption as healthy breakage.
- Measuring round-up transfers as savings without accounting for withdrawals or new cash shortfalls.
- Hiding a financing cost or asset risk behind a reward, progress cue, or installment amount.
- Assuming a compliance decision for one jurisdiction, product, or audience transfers to another.

## When not to use it

- Fix a confusing price, unreliable refund, or broken transfer path before adding rewards or progress.
- Leave out transaction incentives when the outcome depends on customers spending, borrowing, or
  trading beyond their own plans. Use a clear receipt, factual reminder, or educational task where it fits.

## Related

- [Economy design](../game-design/systems/03-economy-design.md#redeemable-points-in-apps) explains ledger and cost modeling.
- [Behavioral economics for engagement](../psychology/04-behavioral-economics-for-engagement.md#progress-investment-and-restarting) covers goal proximity and framing.
- [Dark patterns in games and apps](../ethics/01-dark-patterns.md) supplies a decision audit for pressure, refusal, and recovery.
- [Proportion matrix](../../playbook/01-proportion-matrix.md#apps) rates mechanics by product kind and defines the F flag.
- [Robinhood](../../gallery/apps/07-robinhood.md) documents trade feedback and the Massachusetts enforcement action.
- [Starbucks Rewards](../../gallery/apps/15-starbucks-rewards.md) shows how a redesign changes attainable rewards, tier qualification, and expiry.

## Sources

- Ran Kivetz, Oleg Urminsky, and Yuhuang Zheng, *The Goal-Gradient Hypothesis Resurrected* (2006), DOI 10.1509/jmkr.43.1.39. Peer-reviewed research on progress and purchase timing. [Published article hosted by Columbia Business School](https://business.columbia.edu/sites/default/files-efs/pubfiles/1200/goalgradient.pdf)
- US Consumer Financial Protection Bureau, *Credit Card Rewards Issue Spotlight* (May 2024). Complaint analysis on reward administration. [Report](https://files.consumerfinance.gov/f/documents/cfpb_credit-card-rewards_issue-spotlight_2024-05.pdf)
- US Securities and Exchange Commission, *Request for Information and Comments on Digital Engagement Practices* (August 27, 2021). Scope and purpose of the inquiry. [Official request](https://www.sec.gov/rules-regulations/2021/08/request-information-comments-broker-dealer-investment-adviser-digital-engagement-practices-related)
- US Securities and Exchange Commission, *Conflicts of Interest Associated with the Use of Predictive Data Analytics* (July 26, 2023, withdrawn June 17, 2025). Proposal and withdrawal history. [Official docket](https://www.sec.gov/rules-regulations/2025/06/s7-12-23)
- FINRA, *Communications with the Public*, Rule 2210 (as of December 2026). Content standards for member communications. [Rulebook](https://www.finra.org/rules-guidance/rulebooks/finra-rules/2210)
- FINRA, *Regulatory Notice 22-08* (March 8, 2022). Sales practice obligations for complex products and discussion of digital engagement and Regulation Best Interest. [Notice](https://www.finra.org/rules-guidance/notices/22-08)
- Massachusetts Securities Division, *Administrative Complaint, Robinhood Financial, LLC* (December 16, 2020). Original allegations. [Complaint](https://www.sec.state.ma.us/divisions/securities/download/MSD-Robinhood-Financial-LLC-Complaint-E-2020-0047.pdf)
- Massachusetts Securities Division, *Robinhood Financial, LLC Consent Order* (January 18, 2024). Settlement and restrictions for Massachusetts customers. [Order](https://www.sec.state.ma.us/divisions/securities/download/RH-Consent-Order.pdf)
- UK Financial Conduct Authority, *Principles for Businesses*, Consumer Duty rules (issued July 2022, sourcebook updated June 2026). Foreseeable harm and customer outcomes. [Handbook rules](https://api-handbook.fca.org.uk/files/sourcebook/PRIN.pdf)
- UK Financial Conduct Authority, *Digital Engagement Practices: A Trading Apps Experiment* (June 20, 2024). Effects of tested cues in a simulated market. [Research note](https://www.fca.org.uk/publications/fca-research/research-note-digital-engagement-practices-trading-apps-experiment)
- UK Financial Conduct Authority, *Playing the Market* (April 11, 2025). Observational analysis linking trading records to financial outcomes. [Occasional paper](https://www.fca.org.uk/publications/occasional-papers/66-behavioural-data-analysis-digital-engagement-practices-investment-outcomes)
- UK Financial Conduct Authority, *Multi-Firm Review of Trading Apps* (April 11, 2025). Supervisory observations on design and monitoring customer outcomes. [Review](https://www.fca.org.uk/publications/multi-firm-reviews/trading-apps-high-level-observations)
- UK Financial Conduct Authority, *Regulation of Deferred Payment Credit* (February 11, 2026). Scope and implementation date of final rules. [Policy statement](https://www.fca.org.uk/publications/policy-statements/ps26-1-regulation-deferred-payment-credit)
- UK Financial Conduct Authority, *Cryptoasset Financial Promotions Instrument 2023* (June 29, 2023, effective October 8, 2023). Restrictions on incentives in qualifying cryptoasset promotions. [Final instrument](https://api-handbook.fca.org.uk/files/instrument/2023/FCA_2023_27.pdf)
- European Securities and Markets Authority, *Guidelines on MiFID II Product Governance Requirements* (August 3, 2023). Assessment of distribution techniques for intended client groups. [Guidelines](https://www.esma.europa.eu/sites/default/files/2023-08/ESMA35-43-3448_Guidelines_on_product_governance.pdf)
- European Securities and Markets Authority, *Discussion Paper on MiFID II Investor Protection Topics Linked to Digitalisation* (December 14, 2023). Supervisory concerns and proposals for engagement practices. [Discussion paper](https://www.esma.europa.eu/sites/default/files/2023-12/ESMA35-43-3682_Discussion_Paper_on_MiFID_II_investor_protection_topics_linked_to_digitalisation.pdf)
- European Parliamentary Research Service, *Plenary Round-up – November I 2026* (November 13, 2026). Official account of the November 12 vote on the provisional directive agreement. [Plenary round-up](https://research.europarl.europa.eu/EPRS_ATA(2026)797036)
