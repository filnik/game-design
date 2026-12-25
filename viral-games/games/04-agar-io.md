# Agar.io

**Reviewed:** 2026-12-25 · **Spread through:** a no-sign-up browser link, 4chan, then streamers and YouTubers · **Team and budget:** one developer, a few days for the first version

> A 19-year-old posted a browser arena to 4chan in April 2015; within weeks it had a large audience and then a
> publisher. A match is instantly joinable and produces stories worth filming. *Slither.io* repeated the pattern a
> year later.

## Snapshot

| Item | Fact |
|---|---|
| Creator | Matheus Valadares, a Brazilian developer; publisher Miniclip from 2015 |
| Release and price | Browser 28 April 2015, Android 7 July, iOS 8 July (Wikipedia); free with ads |
| A session | Steer a cell, eat smaller ones, avoid larger ones; eaten means restart |
| Early figures | Over 1 million users in a day for the first time on 11 May 2015 (creator); 10 million mobile downloads in week one (Pocket Gamer, 2015) |
| Later figures | 113 million mobile downloads and 30 million monthly players, possibly counting the browser (publisher and its CEO, PocketGamer.biz, 2016) |

## Timeline

| Date | Event |
|---|---|
| By 2015 | Valadares had made other games, among them *Cursors.io* and *FlappMMO*, a multiplayer *Flappy Bird* (Vice) |
| 27 April 2015 | Announced on 4chan after playtesting there and on development forums (Wikipedia) |
| About a week later | The Vinesauce channel posts gameplay |
| 11 May 2015 | Over 1 million users in one day for the first time (creator, interview published 13 May) |
| Late May 2015 | Popular on Twitch (PC Gamer); used as a stage for Turkish election rivalry (Wikipedia) |
| 30 May 2015 | PewDiePie posts the first of nine videos |
| 7 and 8 July 2015 | Android and iOS apps; number one app in the US, UK and 32 other countries |
| Late July 2015 | Seventh overall in the US (AndroidPIT) |

There was almost no quiet period for this game. Its creator had earlier releases that did not reach this size.

## How it spread

**What people passed on.** The address, videos of dramatic escapes and absorptions, and screenshots of the arena.
Player names became messages: countries, memes, parties and insults. Some names called up a skin, so people performed
for whoever was watching.

**Who amplified it, in order.** 4chan users, who formed *cartels* to top the leaderboard; YouTube channels and Twitch
streamers; PewDiePie from 30 May; mobile charts; news about political use. Miniclip's chief commercial officer, Saad
Choudri, named Twitch, YouTubers, word of mouth, promotion inside Miniclip's other apps and, as one key reason, a core
community on Reddit. Pocket Gamer (2015) wrote that the first week used no traditional paid user acquisition.

**The newcomer's steps.** Open the page, type a name or none, press play, move the mouse. No account or download.

**The creator's account.** "I didn't really do any marketing," Valadares told Vice; he had shared it once on 4chan.
Which community would take the link was chance (inference).

## Design moves

- **Zero setup, join a running match.** See
  [onboarding](../../topics/game-design/craft/02-onboarding-and-tutorials.md).
- **Size is the score.** A watcher sees who is winning with no interface knowledge. See
  [MDA](../../topics/game-design/foundations/01-mda.md).
- **Growth slows you.** A feedback loop that lets small players escape and large ones fall. See
  [balance](../../topics/game-design/systems/04-balance.md).
- **Split and feed.** Two verbs that allow betrayal and informal teams without a team system. See [social and
  multiplayer](../../topics/game-design/systems/07-social-and-multiplayer.md).
- **Names on every player.** Self-expression that becomes the content of videos. See [player
  motivation](../../topics/psychology/05-player-motivation-models.md).

## What worked

| Point | Kind of evidence |
|---|---|
| Free browser play lowered entry to almost nothing | Press interpretation |
| Streamers and YouTubers showed it at scale | Dated videos; effect not isolated |
| Emergent alliances made each match a story | Press observation |
| A core community formed around it on Reddit | Publisher's explanation |
| Mobile apps reached number one in July 2015 | Publisher-backed launch and chart rank; cause not isolated |

## The comparison: Slither.io

Steven Howse had the idea years earlier and returned to it when WebSockets made it practical (Pocket Gamer, 2016).
Wikipedia calls the game similar in concept to *Agar.io* and reports six months of development before the March 2016
release, at a time when Howse had money problems. In his account the promotion was one halfhearted post on a gaming
forum; within days large YouTubers were posting videos (Pocket Gamer, 2016), PewDiePie among them (Wikipedia).

TheGamer (2019, secondary) reports over $100,000 of ad revenue a day in summer 2016, $15,000 a month for servers and
more than 100 million Android downloads. Wikipedia gives over 68 million mobile downloads by September 2017; the two
counts differ in date and source. One change of rule makes it play differently: a snake dies when its head hits another
body, and the rule does not refer to size, so a small snake can bring down a large one (inference from Wikipedia).

No opened source measures how the other imitators fared.

## What backfired or drew criticism

- **Offensive names and skins.** Entering Nazi or Hitler as a name produced a swastika or a moustache (PC Gamer,
  2015). Miniclip later removed the swastika (Wikipedia). A young audience was likely; no age data was found.
- **Repetition.** Reviewers faulted it, and one called the mobile controls floaty (Wikipedia).
- **Running cost.** Every concurrent player needs server capacity; before the sale, ads covered it (Vice).

## Lessons to transfer

- Offer a playable link that drops a stranger into action, with moderation decided before launch. See [minors and
  wellbeing](../../topics/ethics/04-minors-and-wellbeing.md).
- Make the state of the match readable to someone watching a video.
- Allow informal cooperation and betrayal, which produce stories the designer does not have to write.
- Ask what a creator can film: a ten-second reversal is worth more than a long build (inference).
- Budget for servers growing overnight, and set a cap with a clear message when full.
- A variant of a hit needs a rule that changes decisions, not only a new skin (inference).
- Never fill names, chat or skins from free text without a filter.

**Does not transfer when** there are too few concurrent players to fill a match, when the game needs matchmaking by
skill, or when server cost per player is high relative to ad income. A new arena can use bots to hide an empty room;
say so to players. The 2015 and 2016 rush to browser arenas belonged to its market; Wikipedia describes a later
decline.

See also [how games spread](../01-how-games-spread.md), [the playbook](../02-playbook.md), [Flappy
Bird](01-flappy-bird.md) and [Among Us](06-among-us.md).

## Sources

- KafaKutu, [interview with the
  developer](https://web.archive.org/web/20150515112428/http://kafakutu.com/2015/05/13/efsane-oyunun-gelistiricisi-ile-kisa-bir-soylesi-yaptik/)
  (2015, Turkish), primary — age, days of work, 1 million users, ads (archived copy, original gone).
- Vice, [Agar.io got googled more than Fallout
  4](https://www.vice.com/en/article/a-browser-game-called-agario-got-googled-more-in-2015-than-fallout-4/) (2015),
  with creator quotes — 4chan, earlier games, sale.
- Pocket Gamer, [How Agar.io conquered the App
  Store](https://www.pocketgamer.com/agar-io/how-agari-io-conquered-the-app-store-without-spending-a-penny) (2015),
  publisher statements — first week downloads, Reddit community.
- PocketGamer.biz, [113 million downloads](https://www.pocketgamer.biz/agario-113-million-downloads/) (2016),
  publisher figures.
- PC Gamer, [Agario is a hit on
  Twitch](https://www.pcgamer.com/agario-the-dot-gobbling-browser-game-thats-a-hit-on-twitch/) (2015) — names, skins.
- AndroidPIT, [Can the top game keep
  growing?](https://web.archive.org/web/20150907220650/https://www.androidpit.com/agario-interview-will-the-play-store-s-top-game-eat-the-world)
  (2015) — mobile rank (archived copy, original gone).
- Pocket Gamer, [interview with Steven
  Howse](https://www.pocketgamer.com/articles/070063/interview-the-future-of-slither-io-and-tips-direct-from-the-developer/)
  (2016), primary — idea, forum post, YouTubers.
- TheGamer, [Where Slither.io came from](https://www.thegamer.com/slitherio-history-success-guide-strategy/) (2019),
  secondary — revenue, server cost, Android downloads.
- Wikipedia, [Agar.io](https://en.wikipedia.org/wiki/Agar.io), [Slither.io](https://en.wikipedia.org/wiki/Slither.io)
  and [.io games](https://en.wikipedia.org/wiki/.io_games), secondary — dates, videos, rules, election use.
