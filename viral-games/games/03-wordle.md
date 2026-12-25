# Wordle

**Reviewed:** 2026-12-25 · **Spread through:** a spoiler-free emoji result grid posted on Twitter · **Team and budget:** one developer with a partner's help on the word list; hosting about $100 a month (TIME, 2022; unverified)

> A free daily word puzzle went from 90 players to millions in about ten weeks at the turn of 2022. A player invented
> the way of sharing results, and the creator built it in without a link. Copy the shared daily puzzle and the result
> that tells a story; the creator's background and the moment were unusual.

## Snapshot

| Item | Fact |
|---|---|
| Creator | Josh Wardle, software engineer in Brooklyn; earlier made Reddit's *The Button* (2015) and *r/place* (2017) |
| Platform and price | Website, free, no ads; later run by The New York Times |
| Release | On the web in January 2021, private at first; it starts to spread in October 2021 (creator) |
| A session | Six guesses at one five-letter word, the same for everyone, once a day |
| Growth | 90 players on 1 November 2021, about 300,000 by the end of December (TIME, 2022) |
| Peak | Over 10 million daily players in January 2022 (creator, Syntax podcast; TIME) |
| Sale | January 2022, to The New York Times for a price in the low seven figures (TIME, 2022) |

## Timeline

| Date | Event |
|---|---|
| 2013 | Prototype with endless play and about 13,000 words; set aside |
| January 2021 | Daily web version, played by Wardle and his partner Palak Shah |
| About June 2021 | Shared with family and friends (creator) |
| October 2021 | Starts to spread (creator) |
| 16 November 2021 | Andy Baio links it on waxy.org as the new game by the maker of *r/place* |
| Before the grid existed | A New York Times newsletter mentions it (creator, date not given) |
| Late November 2021 | A New Zealand Twitter thread starts daily result posts (BuzzFeed News, 2022) |
| Late 2021 | A New Zealand player types results as emoji; Wardle adds a share function |
| 23 December 2021 | Guardian Australia writes about it (BuzzFeed News) |
| 3 January 2022 | New York Times article on the game |
| 1 to 13 January 2022 | 1.2 million result grids tweeted (Twitter data, BuzzFeed News) |
| January 2022 | Store clones appear and Apple removes them |
| 31 January 2022 | Sale to The New York Times announced |
| March 2024 | The Times's takedown notices against clone code on GitHub are reported (Wikipedia, citing The Verge) |

The quiet period was long: nine months from web release to the first public spread, and eight years from prototype.

## How it spread

**What people passed on.** A header such as the puzzle number and the number of tries, then rows of grey, yellow and
green squares. It shows how the solve went and reveals no letters. There was no URL.

**Who invented it.** Not Wardle. Players first wrote only the number of tries; a woman the creator calls Elizabeth S.
began building the grid with the emoji keyboard, others copied her, and he automated it. BuzzFeed News identifies her
group as New Zealand players who also used a shared hashtag.

**Why they shared.** Everyone had the same puzzle, so a result could be compared. Wardle called the grid a way to
share the story of the solve. He also told of his sister-in-law's family
group chat, which had gone quiet and revived around the game.

**Why no link.** Wardle said at GDC 2022 that a link looked ugly and that he disliked the motive: "Am I encouraging
them because they want to do it? Or am I encouraging because it's good for the game."

**Who amplified it, in order.** Family and friends; tech readers (Baio, a Times newsletter); a tightly connected New
Zealand Twitter community; Australian journalists; national press; Twitter at large; TikTok accounts.

**The newcomer's steps.** See unexplained squares, search for the name, open the website, type a word. No account.

**Chance.** A pandemic that had the creator playing word games, a small and interconnected Twitter community that he
did not choose, journalists who played, and, probably, readers who already knew him for *r/place* (inference).

## Design moves

- **One puzzle a day, the same for all.** Borrowed from the Times's *Spelling Bee* and crossword. It creates a common
  topic and a stopping point. See [core loops](../../topics/game-design/systems/01-core-loops.md).
- **A result that is a story and not a spoiler.** See [social
  play](../../topics/game-design/systems/07-social-and-multiplayer.md).
- **A curated answer list.** Shah sorted words by familiarity, cutting about 13,000 to about 2,000
  (Wikipedia), so a loss feels fair. See
  [puzzle](../../topics/game-design/genres/03-puzzle.md).
- **Known language as the interface.** Wardle argued that players already understand words. The flip animation was
  added care. See [game feel](../../topics/game-design/craft/03-game-feel-and-juice.md).
- **No ads, notifications or account.** See [Self-Determination
  Theory](../../topics/psychology/01-self-determination-theory.md).

## What worked

| Point | Kind of evidence |
|---|---|
| The shareable grid drove discovery | Creator account and Twitter counts; no controlled test |
| Scarcity of one a day sustained return | Creator's and press interpretation |
| Small dense community as first ignition | Creator, an early player quoted by BuzzFeed News |
| Press coverage multiplied it | Timeline of articles and search spikes (BuzzFeed News) |

## What backfired or drew criticism

- **Clones.** One developer copied it as a paid app at $30 a year, apologised, and Apple removed it with other copies
  (NBC News, 2022). Wardle said on Syntax that seeing
  ad-laden copies was draining and was much of his motivation to sell. Game Developer's report of his GDC talk says
  clones were not the reason, though selling let him walk away from them.
- **Load on one person.** He described relief at handing it over; he had no wish to run a games business.
- **Change of owner.** Players feared a paywall; some saved the page. Some reported lost streaks after the move
  (Wikipedia). The Times's later takedowns reached many derivative games.
- **Spoilers.** A bot replied to shared results with the next day's answer, and Twitter blocked it (Wikipedia). All answers
  sat in the page's code.
- **Accidental winner.** An older, unrelated app named *Wordle!* got over 200,000 downloads in a week from the
  confusion; its developer and Wardle donated $50,000 from it to a tutoring charity (Wikipedia).

Play continued well after the 2022 surge: Wikipedia reports 4.8 billion plays in 2023.

## Lessons to transfer

- Give every player the same daily challenge when the result can be compared.
- Design the share object to show the path, hide the answer and fit in a message.
- Watch what players already copy out by hand, and then automate that.
- Offer sharing without nagging. See [dark patterns](../../topics/ethics/01-dark-patterns.md) and the [Hook
  model](../../topics/gamification/05-hook-model.md) for the manipulation test.
- Seed one group whose members see each other often.
- Curate content so that a first-time player feels the answer was fair.

**Does not transfer when** content cannot be shared by everyone on the same day, results depend on purchases or grind,
or the game needs revenue from the first month. A link-free share works when the name is easy to search and nobody
else owns it. A copy of the grid today reads as a Wordle derivative.

See also [how games spread](../01-how-games-spread.md), [the playbook](../02-playbook.md) and [Jonah Berger on why
people share](../experts/11-jonah-berger.md).

## Sources

- Syntax, [episode 430 with Josh Wardle](https://syntax.fm/show/430/creator-of-wordle-josh-wardle/transcript) (2022),
  primary, automatic transcript — timeline, emoji grid, New Zealand, clones, sale.
- Game Developer, [Wardle's GDC 2022
  talk](https://www.gamedeveloper.com/marketing/josh-wardle-reflects-on-the-the-unconventional-road-to-wordle-s-success)
  (2022), report of a primary talk — prototype, word list, daily limit, no link.
- TIME, [Wardle interview](https://time.com/6143715/wordle-sale-josh-wardle-interview/) (2022), primary interview —
  daily players, sale price, costs, relief.
- BuzzFeed News, [How Wordle went
  viral](https://www.buzzfeednews.com/article/stefficao/how-wordle-went-viral-strategy) (2022), secondary — New
  Zealand, press sequence, Twitter data.
- Andy Baio, [link post](https://waxy.org/2021/11/wordle-2/) (16 November 2021) — early mention.
- NBC News, [Copycat creator
  apologises](https://www.nbcnews.com/pop-culture/pop-culture-news/creator-wordle-copycat-app-says-crossed-line-backlash-rcna11903)
  (2022), secondary — clone.
- [Wikipedia, Wordle](https://en.wikipedia.org/wiki/Wordle) and [Josh
  Wardle](https://en.wikipedia.org/wiki/Josh_Wardle), secondary — history, later events, earlier projects.
