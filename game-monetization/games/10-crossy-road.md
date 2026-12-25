# Crossy Road

**Reviewed:** 2026-12-25 · **Earns through:** opt-in rewarded video ads and cheap character purchases ·
**Who pays:** advertisers, then a few players

> A free arcade game that never forces an ad and earned about US$10 million in its first 90 days, mostly from videos
> players chose to watch. The money needed tens of millions of downloads.

## Snapshot

| Item | Fact |
|---|---|
| Maker | Hipster Whale (Matt Hall, Andy Sum; art by Ben Weatherall), Australia |
| Release | 20 November 2014, iOS; Android by January 2015 |
| Audience | 160 million downloads (Hall, 2017); over 340 million (company, 2026) |
| US price, 25 December 2026 | Free, with ads; characters US$0.99 to US$1.99 in the listed purchases; rated 9+ |
| Best revenue figure | About US$10 million in the first 90 days (maker, 2015 talk; gross or net not stated) |
| Later figure | US$8.28 million for the whole studio, year to 31 January 2026 (buyer's release, unaudited) |

## Timeline

| Date | Money event (source) |
|---|---|
| November 2014 | Free launch with rewarded video (Unity Ads) and character purchases |
| January 2015 | Over US$1 million from video ads since launch (MCV, citing Unity) |
| March 2015 | About US$10 million grossed in 90 days (developers); US$3 million through Unity Ads (Unity) |
| April 2015 | Top grossing rank 113 on US iPhone, after a peak of 48 in February; ads not counted (Seufert) |
| 2017 | Hall: ads are still the major source; 160 million downloads |
| March 2020 | The spin-off Disney Crossy Road is shut down (Wikipedia) |
| June 2026 | Atari agrees to buy Hipster Whale: US$29.3 million, plus up to US$10 million tied to performance |

## How it earns

- **Rewarded video.** After some deaths the game offers a video for coins, always 20 in the version Hall described.
  Nothing forces it. After one ad the next offer waits a few minutes, and people who rarely tap see it less (Hall,
  2017).
- **Characters.** Named characters can be bought outright. Most change looks and sometimes scenery; one, the Piggy
  Bank, raises coin income from gifts and ads (Wikipedia).
- **The prize machine.** 100 coins give a random character, and duplicates happen. Coins come from play, free gifts
  and ads. A 2015 Game Developer article says real money could buy them too, which would make the draw paid chance;
  a PocketGamer.biz article of the same year says all purchases are characters, and in a PocketGamer.biz interview
  Hall said they did not feel comfortable selling coins. The listed purchases today are characters.
- **Merchandise,** added later; no figure.

Of the first US$10 million, US$7 million (70%) came from rewarded video (Hall, 2017). The rest is not broken down.

**Figures that do not match.** PocketGamer.biz wrote of over US$6 million from video ads in the same 90 days. Unity's
US$3 million counts its own network only; Hall says the team started with two (my reading of why they differ).

## What the makers said

> "I don't really care about grinding the maximum amount of money per player." Matt Hall, PocketGamer.biz, 2015.

> "We aimed to design something that would be appealing to everyone, rather than a system that only a small
> percentage would contribute to." Andy Sum, Game Developer, 2015.

> "without rewarded video, Andy and I never would have created Crossy Road." Matt Hall, talk, 2017.

Hall says purchases were kept small and permanent, spending was capped, and no A/B test ran before launch.

## Design moves

- **An ad is an offer, not a toll.** It arrives between runs, buys something visible and can be ignored. See
  [monetization and live ops](../../topics/game-design/systems/08-monetization-and-live-ops.md).
- **A collection gives the coins a purpose.** With one character there was no reason to return (Hall). See
  [core loops](../../topics/game-design/systems/01-core-loops.md).
- **Free gifts on a timer** bring players back. This is an appointment mechanic; see
  [dark patterns](../../topics/ethics/01-dark-patterns.md) for where it turns into pressure.
- **Sharing before selling:** fair high scores, a picture of the death to post, characters worth showing.

## What worked

| Point | Kind of evidence |
|---|---|
| Opt-in ads can be most of a hit's income | Maker's figures, two occasions; no audit |
| Players asked for more ads when they ran out | Maker's account |
| No paid acquisition at launch, store feature, chart position | Maker's account; Seufert's rank data |
| The studio's EBITDA is positive twelve years on | Buyer's release: US$4.63 million EBITDA on US$8.28 million |

## What backfired or drew criticism

- **The peak did not last.** The top grossing rank fell from 48 to 113 in about two months (it omits ads). No yearly
  revenue series for Crossy Road is public. The studio's US$8.28 million in the year to January 2026 covers all its
  games, so it cannot be set against the launch quarter as a decline rate.
- **Ad supply ran dry.** Players complained when no videos were left (Hall). A store review says there are none
  offline, which makes a duplicate draw sting more.
- **Chance and children.** The talk advises appeal to all ages, the store rates the game 9+, and coins buy a random
  draw. See [loot boxes and the law](../../topics/ethics/03-loot-boxes-and-monetization-law.md) and
  [minors and wellbeing](../../topics/ethics/04-minors-and-wellbeing.md).
- **Tracking.** The listing declares data used to track players, for third-party advertising.

## Effect on spread

A newcomer pays nothing, sees no login and is not made to watch. Advertisers and a minority of buyers pay for the
rest. That probably helped sharing (inference; no test without ads exists). Apple featured the game and it was the
most downloaded one that Christmas (Hall), so featuring and novelty worked together with the model.

## Lessons to transfer

1. **Count income per download before choosing ads.** US$10 million over more than 50 million downloads is at most
   about US$0.20 each (my division; launch peak, featured). At that rate 10,000 players bring about US$2,000. Does
   not transfer to small audiences: Hall says rewarded video needs a lot of people.
2. **Let the player start the ad,** and give it something to buy. Does not transfer without a collection or another
   sink: see [economy design](../../topics/game-design/systems/03-economy-design.md).
3. **Sell the thing itself at a fixed low price.** Keep money out of random draws.
4. **Space out offers and back off for people who refuse them,** as Hall did.
5. **Plan for after the spike.** The studio went on to licensed spin-offs and Apple Arcade titles.

**What had to be true:** a general-audience arcade game, the wake of Flappy Bird, a store feature, rewarded video
while it was new, and downloads in the tens of millions. See
[the proportion matrix](../../playbook/01-proportion-matrix.md).

## Sources

- Matt Hall, [Please sir, I want some more ads](https://www.slideshare.net/jessicatams1/please-sir-i-want-some-more-ads-matthew-hall)
  (talk, Casual Connect Asia, 2017, primary).
- PocketGamer.biz, [Making of Crossy Road](https://www.pocketgamer.biz/making-of-crossy-road/) and
  [interview on sharing and retention](https://www.pocketgamer.biz/crossy-road-sharing-retention/) (2015).
- Game Developer, [US$1 million from video ads](https://www.gamedeveloper.com/business/how-i-crossy-road-i-made-1-million-from-video-ads)
  (2015); PocketGamer.biz, [US$3 million with Unity Ads](https://www.pocketgamer.biz/news/60900/crossy-road-3-million-unity-ads/)
  (2015).
- MCV/Develop, [US$1 million in ad revenue](https://mcvuk.com/business-news/mobile/crossy-road-has-generated-1m-in-game-ad-revenue/)
  and Kotaku, [Matt Hall's rules](https://kotaku.com/the-five-rules-of-a-very-successful-indie-game-creator-1732710794)
  (2015, secondary; over 50 million downloads).
- Eric Seufert, [case study of Crossy Road](https://mdm.co/crossy-road-a-case-study-in-mobile-ad-monetization/) (2015).
- Atari, [acquisition release](https://www.actusnews.com/en/atari/pr/2026/06/01/atari-acquires-mobile-developer-hipster-whale-studio-behind-popular-crossy-road-franchise)
  (1 June 2026, primary) and [annual results](https://www.actusnews.com/en/atari/pr/2026/08/03/atari-fiscal-year-2025-26-results)
  (3 August 2026, primary).
- [Wikipedia, Crossy Road](https://en.wikipedia.org/wiki/Crossy_Road) (secondary) and the
  [US App Store listing](https://apps.apple.com/us/app/crossy-road/id924373886) (read 25 December 2026).
