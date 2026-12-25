# Playbook: give a game its best chance to spread

**Reviewed:** 2026-12-25 · **For:** a solo developer or small team with little money · **Level:** practice

> Nobody can promise that a game goes viral. This procedure raises the odds and limits what you lose if it does not:
> check that people stay, choose the one thing they will send, shorten the path for the person who receives it, bring
> the first audience by hand, and be ready for the week it works. Background:
> [how games spread](01-how-games-spread.md).

## 0. Choose your route

Most advice is about one kind of game. Start from yours, so you do not apply Steam advice to a browser game.

| Your game | Main route | Read first | Weak route |
|---|---|---|---|
| Browser, free | A link that plays; a result or a room to send | [2048](games/02-2048.md), [Wordle](games/03-wordle.md), [Gartic Phone](games/10-gartic-phone.md), [Greer](experts/08-emily-greer.md) | Wishlist advice |
| Paid on Steam | Demo, festivals, genre creators | [Balatro](games/13-balatro.md), [Zukowski](experts/01-chris-zukowski.md), [Carless](experts/02-simon-carless.md) | A share button in the menu |
| Group game | One player brings the group | [Among Us](games/06-among-us.md), [Lethal Company](games/08-lethal-company.md) | Launching with public matchmaking only |
| Mobile, free | Turns between friends; your other games; a browser version first | [Draw Something](games/15-draw-something.md), [Greer](experts/08-emily-greer.md), [Seufert](experts/09-eric-seufert.md) | Counting on store featuring or charts |
| Story played once | A video that is a joke or a feeling by itself | [Untitled Goose Game](games/11-untitled-goose-game.md), [Lieu](experts/03-derek-lieu.md) | An open-ended demo |

**Output:** one line, "We spread by ___, to ___, who can play in ___ steps."

## 1. Check that people stay

Attention sent to a game people leave is spent once. [Chen](experts/10-andrew-chen.md) and
[Seufert](experts/09-eric-seufert.md) put retention before growth; [Greer](experts/08-emily-greer.md) adds that a
player who stays has more chances to share.

- Give the build to 10 to 20 strangers. Do they start a second session without being asked?
- For a group game: does the group ask for another round?
- For a story played once: do they finish it, and do they talk about it to someone?
- If not, stop here and work on the [core loop](../topics/game-design/systems/01-core-loops.md).

**Output:** go or stop. There is no universal number: compare with your own previous build, using
[playtesting and metrics](../topics/game-design/craft/06-playtesting-and-metrics.md).

## 2. Find what they already send

1. Watch testers after a session. What do they tell each other, screenshot, or type by hand?
2. Ask five of them to describe the game without its name. The best answer is your sentence for the store page, the
   message and the pitch ([Ismail](experts/07-rami-ismail.md)).
3. Choose one object from the [table of what people pass on](01-how-games-spread.md#what-people-pass-on).
4. Test it on someone who has never played. Show it for five seconds and ask what happened and whether they would open
   it.

| Object | Rule |
|---|---|
| Result | Same challenge for everyone; show the path, hide the answer; readable as plain text |
| Link or room | Opens the game, never the home page or a store, when the platform allows it |
| Turn | The receiver gets something to play, not an advertisement |
| Clip | Cause and consequence in the same shot; works muted |
| Run | The viewer can guess the next choice; there are moments to talk |

**Output:** one mockup of the object, one sentence, and five reactions from strangers.

## 3. Shorten the path for the receiver

Write down every step from the message to the first meaningful action, and time it on a phone that is not yours.

```text
message -> tap -> ______ -> ______ -> first action          steps: __   seconds: __
```

- Remove accounts, tutorials and choices before the first action. Ask for a name only when others will see it.
- A preview card with a picture and a sentence tells the receiver what they are opening.
- The invited person lands with the friend, in the room or on the same challenge, and not on a generic page.
- If the room is full, closed or finished, say so and offer the next thing to do. A dead link wastes the invitation.
- If an install or a purchase is unavoidable, offer a browser demo or a free demo first.
- Limit a demo by content, not by time or number of rounds, so a fan or a streamer can keep playing it. *Balatro*
  changed from the second to the first, and its creator found the new one clearly better.

**Output:** the number of steps before and after.

## 4. Make it safe and legal to show

- **Video permission.** Publish a short page: who may stream and post videos, whether they may earn from it, how to
  credit, and how to reach you. *Suika Game*'s company wrote its rules after the boom had started. The publishers of
  *Balatro* and *Untitled Goose Game* wrote to developers they had just discovered.
- **Music.** Composition and recording are separate rights. Use music that creators can keep in their videos.
- **Name.** Check that it can be searched and that it is free. Register it early if the game starts to move.
- **Moderation.** Filter names, drawings and chat before opening to strangers. Private rooms first when players may be
  young. See [minors and wellbeing](../topics/ethics/04-minors-and-wellbeing.md).
- **Rating.** Anything that looks like gambling can change the age rating even when nothing is staked:
  [Balatro](games/13-balatro.md) was pulled from several console stores in 2024 before an appeal lowered its rating.
- **Origin.** If you adapt someone's idea, change the decisions the player makes, give credit, and ask the author.

**Output:** the page, online, before the first post.

## 5. Bring the first people by hand

Sharing multiplies arrivals, so arrivals come first. Compute what you can expect with `N / (1 - v)`: with 500 people
and an optimistic `v` of 0.2, the total is 625. Write the plan with zero viral players, and count them as a bonus
([Seufert](experts/09-eric-seufert.md)).

1. **One group whose members see each other.** A class, a club, a Discord, a forum on the theme. Invite about 20
   people personally and give them something to do ([Tran](experts/04-victoria-tran.md) aims at 50 active in a month
   and warns that the start can take up to six).
2. **One community, one specific question.** The author of *2048* asked Designer News for comments on the visuals;
   another person then posted the game on Hacker News. Expect less: the *Balatro* creator's own Reddit and Twitter
   posts never gained traction. Say who you are, and follow the community's rules on self-promotion.
3. **Thirty creators who play close games** ([Zukowski](experts/01-chris-zukowski.md)). Smaller ones included. Send a
   build, one sentence, and the reason you chose them ([Ismail](experts/07-rami-ismail.md) has a five-line format).
   Ask their terms; paid videos must be labelled.
4. **Ten short clips, each opening on the strangest thing.** Compare them and repeat the format that worked
   ([Carless](experts/02-simon-carless.md)).
5. **Your older games.** *Gartic Phone*'s studio showed a video of it before the matches of an earlier game. Keep such
   a promotion open and skippable.
6. **Paid store pages only:** demo well before a festival, and wishlists before the festival starts
   ([Zukowski](experts/01-chris-zukowski.md)). For visibility on Steam he ranks featured festivals first, TikTok
   second and streamers third.

**Output:** a table with date, channel, people reached, people who played, people who returned.

## 6. Prepare for the week it works

Write this before launch, because there is no time during.

| Question | Decide now |
|---|---|
| Server load | The maximum number of players, and the message shown above it. A static page needs far less than live rooms |
| Cost | Cost per thousand players, and who pays |
| Copies | Which platform a clone would take first (often phones), and whether you will go there |
| People | Who answers the community, who answers the press, and when they sleep |
| Fixes | How fast you can publish a patch, and how to undo it |
| Abuse | Who removes spam, slurs and cheating, and with which tools |
| Money | What a new player can pay for, if anything |
| Offers | Who reads the first message from a publisher or buyer, and what you will not sign in a hurry |
| Second week | One new thing to do that is already finished |
| Stop rule | What you will not do, however large it gets |

Developers of seven of the fifteen games described
[stress or exhaustion](01-how-games-spread.md#8-the-rise-strained-servers-and-people) during or after the rise. Treat
rest as part of the plan.

## 7. Measure honestly

- **Tag the share link** with an anonymous code for the share and the week. Count: shares per player, opens per share,
  plays per open, returns the next day. Collect no personal data for this; tell players what you record.
- **v** = new players who arrived through a share ÷ all the players of the group they came from, including those who
  shared nothing. Dividing by the sharers alone inflates it. Under about 0.1 it is hard to see in daily noise
  ([Chen](experts/10-andrew-chen.md)).
- **Test a share feature on a random half** of new players, counted when they reach the screen. Comparing people who
  share with people who do not mostly measures enthusiasm ([Aral](experts/13-sinan-aral.md),
  [Greer](experts/08-emily-greer.md)).
- **With a few hundred players, expect no clear answer.** Write it down as unknown.
- **Look at countries and languages every week.** The audience of *Among Us*, *Wordle* and *Suika Game* showed up in
  places the developer had not aimed at. Serve the group that arrives, if you can afford the translation and support.
- **Mark the days** with a video, an article or a store feature, and read them apart.
- **Keep the failures.** A list with only the post that worked teaches the wrong lesson.

| What you see | What it suggests | Next |
|---|---|---|
| Few share | Nothing worth sending, or the button is far from the moment | Step 2 |
| Many share, few open | The message does not explain itself | Preview card and sentence |
| Many open, few play | Too many steps | Step 3 |
| Many play, few return | The game, not the sharing | Step 1 |
| All good, few in total | Too few arrivals | Step 5 |

## 8. Ethics gate

Drop the idea, do not soften it, when any answer is yes:

- Does it send anything the player did not see and approve?
- In a game that can be played alone, does play stop, slow down or get worse for someone who invites nobody?
- Does it punish being away, or use a friend's disappointment as pressure?
- Is the scarcity, the player count or the review invented?
- Would the receiver call it spam?
- Could a child be put in contact with strangers without a filter, a report button and a private option?

Rewards for invitations are not forbidden by this list and need care: give the same to both sides, keep it cosmetic,
and never repeat the prompt after a refusal. Do not count on them either: Chen wrote in 2021
that referral rewards of the kind “give $10, get $10” were no longer fresh. See
[dark patterns](../topics/ethics/01-dark-patterns.md).

## 9. If nothing happens

This is the usual outcome, and it needs a decision too.

- **Keep the game online** if it costs little and works without you. *Suika Game*, *Among Us*, *Flappy Bird* and QWOP
  were found months or years after release. Nobody here counted the games that never were, so do not spend on waiting.
- **Read the table of step 5.** If those who came did not return, the problem is the game. If they returned and were
  few, try one more channel before touching the design.
- **Apply the stop rule** on the date you wrote.
- **Make the next one small.** Several of these creators had released many games before the one that spread. See
  [prototyping and scope](../topics/game-design/craft/08-prototyping-and-scope.md).

**Output:** one page with what you tried, the numbers, and the decision.

## Worked example: a hypothetical roguelite deckbuilder

A two-person team, PC first, a free demo. No figures below are real.

| Step | Decision |
|---|---|
| Route | Paid on Steam. "We spread by run cards, to deckbuilder players, who can play in three steps." |
| Stay | Testers start a second run unprompted; they skip the story. The story is shortened |
| Object | Testers send photos of absurd card combinations. The object becomes a run card: the seed, five cards, the score |
| Path | The card names the seed. In the free demo, typing the seed gives the same run |
| Legal | A page allows monetized videos; the soundtrack is commissioned with that right |
| First people | A deckbuilding Discord, thirty creators who play the genre, ten clips |
| Ready | A cap on daily leaderboard writes, a finished second character for week two |
| Measure | New players who start from a shared seed ÷ all players of the week before |
| Ethics | The run card appears once at the end of the run, with nothing gained or lost by skipping it |
| If nothing happens | The demo stays online; the team stops on the date and at the amount of money set before launch |

What this does not decide is whether anyone with an audience will care.

## Checklist

| # | Item |
|---|---|
| VG-01 | Strangers start a second session without being asked, or finish a game made to be played once |
| VG-02 | One object to send is chosen, and it comes from what testers did |
| VG-03 | A person who never played understands it in five seconds |
| VG-04 | The steps from message to first action are counted and timed on someone else's phone |
| VG-05 | The invited person lands with the friend or on the same challenge |
| VG-06 | A full, closed or expired invitation offers something to do |
| VG-07 | A public page says who may post videos and earn from them, and how to reach the team |
| VG-08 | Music and images can stay in other people's videos |
| VG-09 | Names, drawings and chat are filtered before strangers meet |
| VG-10 | The first group is named, small and connected |
| VG-11 | At least thirty creators who play close games are listed, with the reason for each |
| VG-12 | The plan reaches its minimum with zero viral players |
| VG-13 | Server limit, message at the limit and cost are written down |
| VG-14 | Something new is ready for the second week |
| VG-15 | Share, open, play and return are counted separately, without personal data |
| VG-16 | Every answer in the ethics gate is no |
| VG-17 | A stop rule is written before launch |

VG numbers are stable, like the GAM and GD numbers: add new items at the end and never renumber.

## When not to use it

- The game does not keep testers yet: fix that first.
- The product is not a game people choose freely, such as mandatory training.
- The audience is mainly children: start from the ethics files, not from here.
- You need predictable income by a date. Plan on channels you control, and treat sharing as a bonus.

## Related

- [Indie production and release](../topics/game-design/craft/09-indie-production-and-release.md) — store page, price,
  publisher, patches.
- [Onboarding and tutorials](../topics/game-design/craft/02-onboarding-and-tutorials.md) — the first minute.
- [Social and multiplayer](../topics/game-design/systems/07-social-and-multiplayer.md) — rooms and moderation.
- [Game concept procedure](../playbook/04-game-concept-procedure.md) — before there is a game to spread.
- [Monetization playbook](../game-monetization/02-playbook.md) — what to charge, and whom.
- [Spread and earn](../game-monetization/04-spread-and-earn.md) — keep payment from breaking the invitation.

## Sources

The advice and figures come from the linked expert and case files, which list the sources opened in December 2026. The
order of the steps, the numbers of testers, creators and clips where no name is given, the diagnosis table, the
checklist and the worked example are this file's own synthesis; they have not been tested as a whole.
