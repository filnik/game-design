# Eric Seufert

**Reviewed:** 2026-12-25 · **Speaks from:** mobile app marketing and analytics · **Kind of evidence:** data analyst

> Seufert writes Mobile Dev Memo on how mobile apps and games get users. The idea to take: do not budget on
> virality; treat it as a discount on the cost of the users you bring in, and expect it to shrink.

## Who they are
- According to his [About page](https://mobiledevmemo.com/about/) (read in 2026): media strategist, quantitative
  marketer, author and investor; earlier roles at Skype, Wooga and Rovio; founder of the early-stage fund
  Heracles Capital; author of *Freemium Economics* (2014).
- Mobile Dev Memo sells subscriptions, and its subject is paid marketing and ad technology. His view starts from
  companies that can buy users. A developer with no budget is not the typical reader (my inference).

## What they advise
1. **Do not make virality the plan** ([2023][launch]). Of four launch approaches, seeding through press or
   influencers and invite-only waiting lists are cheap and hard to control; cross-promotion and performance
   marketing are the others. His words: “Virality, firstly, is not a business strategy; it's a commercial form of
   hope.” Argument, not data.
2. **Soft launch and fix retention first** (same article). A wave of attention can arrive before the product can
   keep people, and later cohorts tend to be worse as the most interested users are used up. He calls the Threads
   launch, 100 million users in a week, something others cannot repeat.
3. **Measure the k-factor from the top** ([2018][limits]): organic installs divided by paid installs, only where
   attribution works and no large promotion or store feature is running. In [2013][define] he argued that invited
   and organic users look the same in analytics, and used the number to discount campaign cost and to compare
   versions of a feature by the change in k, not its value.
4. **Never project a fixed k forward** ([2018][limits]). Early exponential growth comes from enthusiasts telling
   small circles and does not last. Put a ceiling in the model so viral installs slow down as they approach it.
5. **Distrust growth-loop stories told afterwards** ([2021][loops]). They leave out press for being first, network
   effects, paid advertising (he cites 1 billion US dollars spent by ByteDance in the US on TikTok in 2018) and
   retention. He reports seeing awkward viral features impair an app's growth.
6. **Social buttons are not enough** ([2015][trivia]). *Trivia Crack* pushed share and request prompts hard, yet
   many games do the same and almost none spread. His explanation: questions written by users, tied to their
   country, which travelled with personal ties (Argentina first in 2013, the US in November 2014). Interpretation.
7. **If you have several games, promote across them** ([2016][port]). Paid channels deliver a limited number of
   installs per day; an owned audience adds volume at launch, which he says can itself produce virality.
8. **Recheck channels when the platform changes.** With Apple's tracking prompt mandatory from April 2021, he
   expected ad performance to degrade ([2021][att]) and later linked it to the ad slowdown
   ([2023][recession]). In 2024 iOS 18
   [restricted access to contacts][contacts] (only the introduction is free), a base of many invite flows.

## How to apply it
1. Write the launch plan with zero viral installs. Output: a player target you can reach by means you control.
2. Count, for each week: paid or promoted arrivals, all other arrivals, invitations sent. Output: a top-down ratio
   when you have paid traffic; without it, only the trend of invitations per active player.
3. Treat every promotion, feature or creator video as a flag on that week, and leave flagged weeks out of the ratio.
4. Soft launch in a small market or a small community. Output: day 1, day 7 and day 30 retention before the push.
5. In the forecast, shrink the viral share each period and set a maximum audience. Output: a low and a high case.

## Evidence and limits
- These are essays from industry experience. The graphs are models, and no dataset is published.
- The position changed. In [2012][track] he preferred estimating conversion of counted invitations and said he
  would not count all organic installs as viral because that inflates k; in 2013 he recommended the top-down count.
- The top-down ratio assumes organics are caused by earlier paid installs. Press, search, store browsing and old
  reputation also create organics, so a small team with no ads cannot use it and should not call organics viral.
- Scope is mobile free-to-play and apps, mostly 2013 to 2023; premium PC games on Steam behave differently.
- *Trivia Crack* is one winner explained afterwards, the pattern he criticises in 2021. Its sharing prompts were
  aggressive by his own description; see [dark patterns](../../topics/ethics/01-dark-patterns.md).

## Where others disagree
- [Andrew Chen](10-andrew-chen.md) computes the viral factor by following invited cohorts through tagged links, and
  calls retention the force behind it; both reject projecting a high factor for long.
- [Emily Greer](08-emily-greer.md) reported organic installs on one game drifting away from paid installs, which
  weakens a fixed paid-to-organic ratio.
- [Sinan Aral](13-sinan-aral.md) measured with a randomized trial that viral features do raise adoption, though by
  less than one new user per user in that app.

## Related
- [Monetization and live ops](../../topics/game-design/systems/08-monetization-and-live-ops.md)
- [Playtesting and metrics](../../topics/game-design/craft/06-playtesting-and-metrics.md)
- [Social and multiplayer](../../topics/game-design/systems/07-social-and-multiplayer.md)

## Sources
- Mobile Dev Memo by Seufert (primary): [launching a consumer app][launch] (2023), [limits to app virality][limits]
  (2018), [defining viral growth][define] (2013), [k-factor with unknown conversions][track] (2012), [the problem
  with growth loops][loops] (2021), [Trivia Crack][trivia] (2015), [app portfolios][port] (2016), [ATT and
  advertising][att] (2021), [the ATT recession][recession] (2023), [contact sharing][contacts] (2024)
- [About Mobile Dev Memo](https://mobiledevmemo.com/about/) (primary)

[launch]: https://mobiledevmemo.com/how-to-methodologically-launch-a-consumer-app/
[limits]: https://mobiledevmemo.com/understanding-the-limits-to-app-virality/
[define]: https://mobiledevmemo.com/defining-viral-growth-mobile-apps/
[track]: https://mobiledevmemo.com/how-to-track-k-factor-when-conversions-are-unknown/
[loops]: https://mobiledevmemo.com/the-problem-with-growth-loops/
[trivia]: https://mobiledevmemo.com/trivia-crack-case-study-virality/
[port]: https://mobiledevmemo.com/app-portfolios-a-cross-promotion/
[att]: https://mobiledevmemo.com/how-has-att-impacted-mobile-advertising/
[recession]: https://mobiledevmemo.com/the-att-recession/
[contacts]: https://mobiledevmemo.com/apples-contact-sharing-crackdown/
