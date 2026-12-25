# How games spread

**Reviewed:** 2026-12-25 · **Built from:** the 15 cases and 13 experts in this folder · **Level:** foundation

> A game spreads when a player has something to show or send, the receiver can try it in a few steps, and somebody
> with an audience happens to pick it up. The first two can be designed. The third can be made more likely and cannot
> be ordered. Read this file to understand the mechanism, then use the [playbook](02-playbook.md) to plan.

## Read this before the patterns

All fifteen games here are known because they spread. A pattern found in winners says what success looked like; it
does not say how often the same choices fail. Three checks keep the reading honest:

- **Hits are partly unpredictable.** In a controlled experiment with 14,341 people and eight separate copies of the
  same music market, the best songs rarely did badly and the worst rarely did well, and anything else could happen
  (Salganik, Dodds and Watts, 2006; see [Duncan Watts](experts/12-duncan-watts.md)).
- **The same game had two lives.** *Suika Game* sold about 2,300 Switch downloads in about two years, then 4 million
  within two months (company interview, 2024). The company puts the jump down to streamers; no opened source reports a
  design change before it. Exposure and timing are the likely difference (inference).
- **No experiment on games was found.** The studies cited here measure songs, news articles, tweets, consumer
  products, a messaging network and a film app. Applying them to games is an inference.

## Two ways to spread, usually mixed

| | Broadcast | Person to person |
|---|---|---|
| What happens | One source reaches many people at once | Each player brings the next |
| Examples | A creator's video, a front page, a chart, a subscription deal | A room link, a turn, a score sent to a friend |
| Seen in | Vampire Survivors, Suika Game, 2048, Fall Guys | Draw Something, Gartic Phone, Wordle's first weeks |
| Limit | Stops when the source stops | Fades, because each group brings a smaller one |

In at least eight of the fifteen cases the big jump coincides with a broadcast: *2048*, *Suika Game*, *Among Us*,
*Fall Guys*, *Getting Over It*, *Untitled Goose Game*, *Vampire Survivors* and *Balatro*. *Draw Something* and *Lethal
Company* are the clearest exceptions: turns between friends in the first, word of mouth with no single takeoff event
in the second. Research on another medium points to broadcast too: across about a billion sharing events on Twitter in
2011 and 2012, about 99% of adoptions were the original poster or a direct follower, and 0.025% of chains reached 100
people (Goel and colleagues, 2016).

**The arithmetic.** If each player brings `v` new players, and `v` stays the same and below 1, then `N` arrivals
become `N / (1 - v)`. A `v` of 0.2 turns 1,000 arrivals into 1,250; 0.5 turns them into 2,000. With no new arrivals
the chain stops. What was measured:

| Where | v | Source |
|---|---|---|
| A free film app on Facebook, two trials | about 0.10 and 0.13 | Aral and Walker, 2011 (division made for this folder) and 2012 |
| Campaigns backed by causes, large brands or bought ads | 0.04 to 0.77 | Watts, Peretti and Frumin, 2007 |

The formula and its limits are explained in [Andrew Chen](experts/10-andrew-chen.md).

Two consequences for a small team:

1. Sharing multiplies an audience. It does not replace finding one.
2. A game with a good way to share and nobody arriving looks the same, from outside, as a game with no way to share.

## What people pass on

Each case is listed under its main object. Several carry two: *Gartic Phone* has a room link and a final replay,
*Agar.io* a link and videos. Decide which one your game has before designing a share button.

| Object | Why it travels | Cases | What it needs |
|---|---|---|---|
| **A result** | Compares at a glance and shows skill | [Wordle](games/03-wordle.md), [Flappy Bird](games/01-flappy-bird.md) | The same challenge for everybody; no spoiler |
| **A link that plays** | The message is the game | [2048](games/02-2048.md), [Agar.io](games/04-agar-io.md) | Browser, no account, play in seconds |
| **A turn or a room** | The other person is needed | [Draw Something](games/15-draw-something.md), [Gartic Phone](games/10-gartic-phone.md) | A game that is better with a friend |
| **A clip of a reaction** | A stranger gets it without knowing the rules | [Untitled Goose Game](games/11-untitled-goose-game.md), [Lethal Company](games/08-lethal-company.md), [Fall Guys](games/07-fall-guys.md), [Getting Over It](games/09-getting-over-it.md), [Among Us](games/06-among-us.md) | A visible cause and a visible consequence |
| **A run to watch** | Each run differs and the viewer judges the choices | [Balatro](games/13-balatro.md), [Vampire Survivors](games/12-vampire-survivors.md), [Suika Game](games/05-suika-game.md) | A readable screen and moments to talk |
| **A request** | The sender gains from it | [FarmVille](games/14-farmville.md) | Do not copy: see [growth to refuse](#growth-to-refuse) |

*Wordle*'s grid was invented by a player typing emoji by hand, and the creator then automated it.

## What the cases have in common

### 1. A stranger understands it in seconds

One verb in *Flappy Bird*, one input in *Vampire Survivors*, a goose being rude, a man in a pot falling down a
mountain. The practitioners agree from different angles: [Simon Carless](experts/02-simon-carless.md) judges the
first 5 to 10 seconds, [Derek Lieu](experts/03-derek-lieu.md) orders a trailer genre, hook, content, and [Ryan
Clark](experts/05-ryan-clark.md) looks for the information that makes someone try or discuss the game. Carless also
passes on Lieu's order, so these are not three separate confirmations. This rests on practitioner judgement; no
controlled test was found. It is about the first impression, not the whole game: *Among Us* players learned their
roles during the first round.

### 2. Few steps from seeing to playing

| Steps for the newcomer | Cases |
|---|---|
| Open a web page and play | 2048, Agar.io, Wordle, Gartic Phone, the browser build of Vampire Survivors |
| Click a friend's post and grant access to an account | FarmVille |
| Install something free and play | Flappy Bird, Draw Something, Among Us on mobile |
| Buy for a small price | Suika Game (240 yen), Vampire Survivors (US$3 in early access), Among Us on PC (US$4.99), Getting Over It (US$8), Lethal Company (US$10) |
| Pay more, or already subscribe | Balatro (US$14.99, with a free demo), Untitled Goose Game (US$19.99), Fall Guys (about US$20, or PS Plus) |

A higher price did not prevent the spread. The two dearest games without a subscription deal gave people something to
watch or try first: a video, a demo.

A free browser build was not enough by itself. *Vampire Survivors* had one for nine months and little discussion came
from it.

### 3. The game was ready, and kept going, before anyone looked

Four of the fifteen were public for many months before they took off.

| Game | Public from | Took off | Quiet period |
|---|---|---|---|
| Among Us | June 2018 | July 2020 | about 25 months, with smaller waves in Korea, Brazil and Europe |
| Suika Game (Switch) | December 2021 | September 2023 | about 21 months |
| Vampire Survivors | March 2021 (browser) | January 2022 | about 9 months |
| Flappy Bird | May 2013 | January 2014 | about 8 months, with a slow climb from November |

*Wordle* looks similar and is different: it was private at first, then shared with family and friends, and it started
to spread in October 2021, nine months after going on the web. QWOP, an earlier game by the author of *Getting Over
It*, waited two years for the video that made it famous.

Most of the others had years of work or an audience behind them. *Lethal Company* was its creator's twentieth game,
OMGPOP had made more than 20 without a major hit before *Draw Something*, Mediatonic about 130 before *Fall Guys*, and
Gartic Phone's studio had run drawing games since 2008. *2048* is the clearest exception: a few days of work, a front
page the day after release, and a design that *Threes* had just shown to work.

A long silence does not rule out a later rise. These files hold no count of games that stayed silent for good, so it
is not a good sign either.

### 4. One identifiable group came first

New Zealand players on Twitter for *Wordle*, Korean and then Brazilian players for *Among Us*, 4chan for *Agar.io*,
Hacker News for *2048*, the players of an older game for *Gartic Phone*. In a group whose members see each other
often, one result or clip is met several times (inference). The developers of *Among Us*, *Wordle* and *2048* had not
chosen the group that carried the game: they had to notice it. *Suika Game* also drew players abroad before it was
sold there.

### 5. Creators sometimes start the rise and sometimes arrive late

| Creator came first | Rise came first |
|---|---|
| *Vampire Survivors*: from 14 to 1,143 concurrent players after one video (VICE, 2022) | *Flappy Bird*: number one in the US ten days before PewDiePie's video |
| *Suika Game*: streamers in September 2023, then first on the Japanese eShop the same month | *Agar.io*: over a million users in one day before PewDiePie's first video |
| *Balatro*: 183 wishlists on 10 June 2023, 2,440 at the end of the month, after a stream by Dan Gheesling | |

In each case on the left the creator found something to play at once. Group games may have an extra property: a
streamer needs other people to play, so one brings the next. *Among Us* co-founder Forest Willard describes such a
chain and calls it a theory.

### 6. The peak was short

| Game | From | To | Source |
|---|---|---|---|
| Fall Guys | 124,479 average on Steam, August 2020 | 12,793, November 2020 | SteamCharts |
| Among Us | 438,524 peak on Steam, September 2020 | 28,242, May 2021 | SteamCharts |
| Lethal Company | 239,369 peak on Steam, December 2023 | 72,517, March 2024 | SteamCharts |
| Getting Over It | 1,899 average on Steam, December 2017 | 623, February 2018 | SteamCharts |
| Draw Something | 14.6 million daily players, spring 2012 | 9.1 million, early May 2012 | AppData, via TechCrunch; its CEO disputed how such counts were made |

Averages and peaks are different measures: compare within a row only. No usable series was found for *2048*, *Suika
Game*, *Gartic Phone* or *Untitled Goose Game*. *2048*'s creator recalls that interest took a couple of weeks to a
month to start cooling (2024).

Two cases went differently. *Balatro* reached its highest Steam peak in January 2025, eleven months after launch.
*Wordle* was still played 4.8 billion times in 2023 (Wikipedia, secondary), after the surge of early 2022; it has one
short puzzle a day, a natural end and no notifications.

For a paid game a short peak can be a complete success. For a game that needs a full lobby or income from returning
players it is a danger to plan for.

### 7. Copies follow, usually where the original is missing

*2048*, *Flappy Bird*, *Wordle*, *Suika Game*, *Vampire Survivors* and *Fall Guys* were all copied, most of them
within weeks or months of the rise. In five of the six, the copies appeared on phones while the original was on the
web, a computer or a console; *Flappy Bird* is the exception. *Stumble Guys*, a mobile game in the style of *Fall
Guys*, passed 225 million downloads (mobilegamer.biz, 2022).

Many hits adapt something themselves. *2048* reworks *Threes* through two intermediate copies, *Suika Game* a Chinese
browser game, *FarmVille* looked like *Farm Town*, *Vampire Survivors* followed *Magic Survival*, and *Getting Over
It* is an open homage to *Sexy Hiking*. The cases differ in credit given and in how much the decisions changed.

### 8. The rise strained servers and people

*Fall Guys* switched matchmaking off on launch day, *Among Us* had struggling servers, and one video kept crashing the
server of QWOP. Static pages coped: *2048* had no hosting cost and *Wordle* paid about US$100 a month
(TIME, 2022; unverified).

Developers of *Among Us*, *Balatro*, *2048*, *Flappy Bird*, *Vampire Survivors*, *Wordle* and *Untitled Goose Game*
all described stress, exhaustion or pressure during or after the rise.

Offers came early: publishers wrote to the makers of *Balatro* and *Untitled Goose Game* soon after the first
attention, *Agar.io* had a publisher within months, and *Wordle* and *Draw Something* were sold near their peak.

## Popular stories that do not hold

| Story | What the sources show |
|---|---|
| "PewDiePie made *Flappy Bird*" | It was already number one in the US ten days before the video |
| "*Among Us* was an overnight success" | Two years on the stores, and waves in other countries before Twitch |
| "*Wordle*'s creator designed the viral grid" | A player invented the grid; he automated it and chose not to add a link |
| "*FarmVille* grew without advertising" | Its developer said it was never promoted before a million daily players on day four; TechCrunch says Zynga raised its ad spending at launch. The two accounts do not agree, and Zynga did buy Facebook ads for games that were growing |
| "Zynga killed *Draw Something*" | The fall began within weeks of the sale; the data do not separate owner from fad |
| "*2048* came from nowhere" | *Threes* took 14 months to design, and two copies came between |
| "*Gartic Phone* was a lockdown accident" | Its studio advertised it to the players of a game it already ran |
| "The *Goose Game* video had two million views on Twitter in a week" | The source Wikipedia cites for it does not mention the game |

## Growth to refuse

- **Posting to a player's friends by default.** *FarmVille*'s posts and notifications advertised it to the people
  around each player, including friends who did not play. Facebook restricted those channels in 2010, and Zynga's own
  filing links the change to falling player numbers.
- **Progress that needs recruited friends.** It turns a player into unpaid advertising.
- **A penalty for being away.** *FarmVille*'s crops withered if the player came back too late. A design blogger calls
  this the strongest form of appointment (Greg Pollock, 2013); no figure on its effect was found.
- **Fake scarcity, fake players, bought votes.** On a news site, a false first up-vote raised final ratings by 25% on
  average (Muchnik, Aral and Taylor, 2013). It works, and it is manipulation.
- **Near copies of a living developer's game.** The authors of *Threes* objected in public to the copies of theirs.
- **Open rooms and free text with no moderation.** *Agar.io* had Nazi names and skins, and *Among Us* had a spam
  attack with threats in its chats. Both probably reached young players.

Run any idea through [dark patterns](../topics/ethics/01-dark-patterns.md),
[ethical gamification](../topics/ethics/02-ethical-gamification.md) and
[minors and wellbeing](../topics/ethics/04-minors-and-wellbeing.md).

## Where the experts disagree

| Question | One side | Other side | What to do |
|---|---|---|---|
| Can you predict a hit? | [Clark](experts/05-ryan-clark.md): rate hooks before building | [Watts](experts/12-duncan-watts.md), [Ismail](experts/07-rami-ismail.md): largely not | Use hook tests to drop weak ideas, not to forecast sales |
| Follow the market's genres? | [Zukowski](experts/01-chris-zukowski.md): yes, on Steam | [Ismail](experts/07-rami-ismail.md): do not chase | Check demand, then ask whether you can still make it well |
| When to open the store page? | Zukowski: at least six months before release | [Rose](experts/06-mike-rose.md): announce four to six months before, with the page | Open when you have a trailer and three places to show; six months satisfies both |
| Does short video sell? | [Carless](experts/02-simon-carless.md): 130,000 installs in one case, with 2,300 full purchases | [Tran](experts/04-victoria-tran.md): no sales could be traced | It can find strangers; do not assume they pay, track it |
| Few big creators or many small? | Case stories praise one big name | Watts and colleagues (2011): on Twitter, ordinary accounts were often better value | Contact many who play your genre |
| Automatic notices or chosen sharing? | [Aral](experts/13-sinan-aral.md): automatic notices brought most of the added adoption in a trial | [Chen](experts/10-andrew-chen.md): prefers sharing that is part of using the product; forced, spam-like invites wear out | Chosen sharing: automatic posts speak for people who did not agree |
| How to measure virality? | Chen: tag links, follow cohorts | [Seufert](experts/09-eric-seufert.md): from the top, organic against paid | Without paid traffic, use tagged links |
| Do emotions make things spread? | [Berger](experts/11-jonah-berger.md): awe and anger were shared more | A 2024 replication failed for arousal unrelated to the content | Aim for a clear feeling; do not manufacture outrage |

Three points come back from people who work in different markets. Keeping players comes before attention (Chen,
Seufert; Greer adds that players who stay have more chances to share). Sharing is an amplifier and cannot be the
plan (Seufert, Chen, Watts). People should be able to play something before the launch (Zukowski, Clark, Rose,
Greer).

## How strong the evidence is

| Claim | Strength |
|---|---|
| Success is partly unpredictable; social proof increases inequality | Controlled experiment, repeated; not on games |
| Most sharing chains are very short | Very large observational data; Twitter, 2011 to 2012 |
| A sharing feature adds adoptions, below one per user | Randomized trials; one film app |
| Few steps and a readable clip help | Consistent across cases and practitioners; not tested |
| A quiet period can come before a rise | Four dated cases; no count of games that stayed quiet |
| A creator can start a climb | Dated player counts, chart positions or wishlists in three cases; no control |
| Friends' similar choices prove contagion | Contradicted: earlier methods overstated influence by 300 to 700% (Aral and colleagues, 2009) |

## Related

- [Playbook](02-playbook.md) — the steps, the tests and the checklist.
- [Core loops](../topics/game-design/systems/01-core-loops.md) — the reason to stay that sharing depends on.
- [Social and multiplayer](../topics/game-design/systems/07-social-and-multiplayer.md) — designing for groups.
- [Playtesting and metrics](../topics/game-design/craft/06-playtesting-and-metrics.md) — retention and experiments.
- [Hook model](../topics/gamification/05-hook-model.md) — and its manipulation test.

## Sources

Every figure comes from the case or expert file of the game or person named, where the original source is listed and
was opened in December 2026. The comparisons across cases, the grouping by object and the quiet-period table are this
file's own reading.
