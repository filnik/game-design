# Flappy Bird

**Reviewed:** 2026-12-25 · **Spread through:** score comparison among friends, then charts and press · **Team and budget:** one developer, two to three days of programming (TechCrunch, 2014), no paid promotion (creator)

> A free one-tap game drew little notice for months, reached number one on the US App Store in January 2014 and was
> removed by its creator weeks later. The copyable part is a short, readable run with a score people want to beat. The
> timing of the surge has no confirmed explanation.

## Snapshot

| Item | Fact |
|---|---|
| Creator | Dong Nguyen, Hanoi, publishing as .GEARS |
| Release and price | iOS 24 May 2013, Android 30 January 2014 (Wikipedia); free with ads |
| A session | Tap to flap between pipes; one hit ends the run; the score is pipes passed |
| Downloads | 2 to 3 million a day around 1 February 2014 (creator, TechCrunch); over 50 million (CBS News, 2014) |
| Reviews | Over 47,000 on the App Store (MacRumors, February 2014) |
| Revenue | About $50,000 a day from ads at the peak (creator to The Verge, via CBS News, 2014); not audited |

## Timeline

| Date | Event |
|---|---|
| 24 May 2013 | iOS release (Wikipedia); the creator says he used no promotion methods (MacRumors, 2014, secondary) |
| June to October 2013 | Quiet period |
| 16 November 2013 | Starts gaining traction in the US family chart (Distimo data, PocketGamer.biz 2014) |
| 13 December 2013 | Enters the US iPhone top free chart (Distimo) |
| 13 January 2014 | Downloads up 136% in a day (Distimo) |
| 17 January 2014 | Number one free app on the US iPhone chart (Distimo) |
| 27 January 2014 | PewDiePie posts a video of it (Wikipedia) |
| 1 February 2014 | Number one in 53 countries (Distimo); the creator says luck may explain it (TechCrunch) |
| 8 February 2014 | Creator announces removal within 22 hours (CBS News) |
| 9 or 10 February 2014 | Removed from both stores; TechCrunch and CBS News differ by a day |
| 2024 | Trademark has passed to Gametech Holdings; a revival by others is announced, and Nguyen disowns it |

## How it spread

**What people passed on.** A score and a complaint. The creator explained that classmates can easily play and compete,
since the game is "simple to learn, but you need skill to get a high score" (IBTimes, 2014, quoting an earlier
interview). The app had rate and share buttons (TechCrunch, 2014), and an app developer, Elaine Heney, described a contest
to write the best review (TechCrunch and MacRumors, February 2014).

**Who amplified it, in order.** Scattered players in November and December; the charts themselves in January;
PewDiePie on 27 January; then the general press, drawn by the revenue figure and the removal. About 10 million people
downloaded it in the last 22 hours before it was pulled (CBS News, 2014, secondary).

**The newcomer's steps.** Install a free app, open it, tap. No account, tutorial or text to read. The first death came
within seconds and the restart was immediate.

**The popular story that does not hold.** PewDiePie did not start the surge. The game was already number one in the US
ten days before the video. Wikipedia credits his review with a massive influx; it may have widened the peak outside
the US (inference: US and Canada were 97% of downloads up to 26 January and 82% by 1 February, per Distimo).

**Chance.** Months of little notice, then a surge that the creator did not explain. He told Chocolate Lab Apps: "The
popularity could be my luck" (quoted by TechCrunch, 2014). No opened source shows what changed in November or on 13
January.

## Design moves

- **One verb, instant failure, instant retry.** The whole game is one input, so a watcher understands it at once. See
  [core loops](../../topics/game-design/systems/01-core-loops.md) and
  [onboarding](../../topics/game-design/craft/02-onboarding-and-tutorials.md).
- **A small integer as the result.** A score of 3 or 27 compares without explanation and invites one more try.
- **Difficulty tightened on purpose.** The creator said an easier first version bored him (Wikipedia). See
  [challenge and flow](../../topics/psychology/02-flow-and-challenge.md).
- **Skill as the only progression.** Nothing unlocks; a better score is the whole reward. See [progression and
  pacing](../../topics/game-design/systems/02-progression-and-pacing.md).

## What worked

| Point | Kind of evidence |
|---|---|
| Difficulty plus simplicity made people compete | Creator's explanation, via a secondary report |
| Free with ads turned volume into revenue | Creator's figure as reported, not audited |
| Joke reviews and complaints worked as free promotion | Press interpretation |
| Large creator video during the peak | Dated video and press account; effect not isolated |

## What backfired or drew criticism

- **Accusations of bots.** Marketer Carter Thomas suspected bots (Wikipedia). TechCrunch (February 2014) reports
  scepticism and Nguyen's denial of paid promotion. No proof was found either way.
- **Borrowed look.** Kotaku criticised the art as lifted from Mario games, then published a correction saying the
  green pipe was a new, if unoriginal, drawing (Wikipedia).
- **Harm and pressure.** Messages described broken phones, lost jobs and strained families, the creator worried that
  the game was too addictive, and local paparazzi besieged his parents' home (MacRumors, March 2014, secondary).
  Announcing the removal he wrote: "I am sorry 'Flappy Bird' users, 22 hours from now, I will take 'Flappy Bird' down.
  I cannot take this anymore." He added that legal issues were not the reason (CBS News, 2014). He had meant the game
  for a few relaxed minutes (MacRumors, February 2014, citing Forbes).
- **Clones.** Wikipedia reports over 60 a day on the App Store. On 10 February clones held places 1, 2, 5 and 20 on
  iTunes, and by 15 February developers reported that Apple and Google were rejecting titles with *Flappy* in them
  (TechCrunch).
- **Losing the name.** The trademark passed to Gametech Holdings, and a group that acquired the rights from it
  announced a revival. A researcher found a hidden crypto reference on the group's site, and Nguyen wrote that he does
  not support crypto (TechCrunch, 2024).

The top of the chart lasted about three weeks, from 17 January to the removal.

## Lessons to transfer

- Make the result of one run a number or an image that needs no explanation to a friend.
- Let a stranger play within seconds of installing, and restart within one tap.
- Leave a released game available. A long quiet period is not proof of failure, and it is not a reason to expect a
  surge.
- Register and keep the trademark of anything that starts to work, even if you stop working on it.
- Decide in advance how much attention you can take, and what you would change if players reported harm. See [minors
  and wellbeing](../../topics/ethics/04-minors-and-wellbeing.md) and [dark
  patterns](../../topics/ethics/01-dark-patterns.md).

**Does not transfer when** the game needs teaching, a session is long, or the income depends on a predictable launch.
Ad revenue at this level came with tens of millions of downloads. The copyable parts are the readable run and the
score. The eight-month delay, the chart surge and the news cycle around the removal cannot be planned.

See also [how games spread](../01-how-games-spread.md), [the playbook](../02-playbook.md) and [Duncan Watts on
unpredictable hits](../experts/12-duncan-watts.md).

## Sources

- Sarah Perez, [Developer says he just got lucky](https://techcrunch.com/?p=950892), TechCrunch (2014), primary,
  email interview with the creator — development time, daily downloads, no paid promotion, luck quote.
- PocketGamer.biz, [Short flight](https://www.pocketgamer.biz/short-flight-the-dramatic-rise-and-fall-of-flappy-bird/)
  (2014), secondary with Distimo data — chart timeline and country shares.
- CBS News, [Creator yanks viral game](https://www.cbsnews.com/amp/news/flappy-bird-creator-yanks-viral-mobile-game)
  and [Creator finally speaks](https://www.cbsnews.com/amp/news/flappy-bird-creator-finally-speaks) (2014), secondary —
  removal posts, total downloads, revenue, final 22 hours.
- MacRumors, [social sharing](https://www.macrumors.com/2014/02/03/social-sharing-flappy-bird/),
  [removal](https://www.macrumors.com/2014/02/11/flappy-bird-pulled-addictive-product/) and [reasons
  given](https://www.macrumors.com/2014/03/11/flappy-bird-dong-nguyen-interview) (2014), secondary — reviews, harm,
  press pressure.
- IBTimes, [Rise and fall](https://ibtimes.com/flappy-bird-game-deleted-rise-fall-most-addictive-mobile-game-years-1555635)
  (2014), secondary — creator on why people competed.
- TechCrunch, [Clones](https://techcrunch.com/2014/02/10/gone-but-not-forgotten-flappy-bird-clones-fill-the-app-stores-top-charts)
  and [rejected titles](https://techcrunch.com/2014/02/15/apple-google-begin-rejecting-games-with-flappy-in-the-title/) (2014).
- TechCrunch, [Creator disavows the new
  version](https://techcrunch.com/2024/09/15/flappy-birds-creator-disavows-official-new-version-of-the-game/) (2024),
  secondary — trademark and revival.
- Wikipedia, [Flappy Bird](https://en.wikipedia.org/wiki/Flappy_Bird) and
  [PewDiePie videography](https://en.wikipedia.org/wiki/PewDiePie_videography), secondary — release dates, difficulty,
  art criticism, bot allegation, video date.
