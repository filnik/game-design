# Foursquare and Swarm

**Reviewed:** 2026-12-20 · **Kind:** app · **Category:** location check-ins and local discovery

> Foursquare made checking in at a place a way to earn recognition, collect badges, and tell friends where you had been.
> The later split into two apps shows how changing the social context can weaken an otherwise familiar mechanic.

## Snapshot

Foursquare traces its origins to 2009 in its company history. The original consumer app combined
mobile check-ins and local discovery. Foursquare moved check-ins into Swarm in 2014, separating
that audience and use case from venue discovery in City Guide, as described in Crowley's 2015
retrospective. As of December 2026, Swarm is a consumer check-in app and Foursquare's company
business offers location data and technology. City Guide was retired separately.

## Design moves

- **Mayorships.** People competed to hold a venue title through repeat check-ins. A title gave
  regulars recognition at a place they already cared about. A rolling eligibility window lets
  newer participants challenge long-standing holders.
  See [social and multiplayer design](../../topics/game-design/systems/07-social-and-multiplayer.md).
- **Badges and stickers.** The early badges rewarded patterns of visits. Swarm later made
  unlockable stickers usable in check-ins or messages, allowing the collection to contribute
  to expression and conversation.
  See the [gamification elements catalog](../../topics/gamification/07-gamification-elements-catalog.md).
- **Check-in as memory.** Swarm gives a visit a destination in the personal location history.
  This can keep the action worthwhile when a friend is offline or the nearest venue has little
  competition.
  See [meaningful gamification](../../topics/gamification/08-meaningful-gamification-and-critiques.md).
- **Scope of competition.** Swarm initially switched mayorships to friend-only contests. In
  the 2015 redesign, public mayorships returned. The smaller pool can make a title attainable
  and also leave venues with too few rivals.

## What worked

- **Independent user research.** In interviews and surveys for CHI (2011), Lindqvist et al. found
  overlapping reasons to check in, including collecting badges, coordinating with friends,
  exploring, and keeping a record of places visited. This is self-reported evidence from
  early adopters of the combined app, before the move to Swarm.
- **Firsthand product retrospective.** Crowley (2015) describes early check-ins that surprised
  people with a badge or prompted them to dethrone a friend. The action had a chance to prompt
  conversation because the venue and the people were already relevant to participants.
- **Product evidence.** The newer sticker design gives a reward a follow-on action when a
  user annotates a check-in. Current Swarm documentation lists coins, mayorships, collectibles,
  and stickers. Some of the original design survived the change in app and audience.

## What backfired or drew criticism

- **Initial Swarm launch.** Crowley's 2015 company account acknowledges that the first Swarm
  version set aside much of the earlier game. Friend-only mayorships also reduced exposure to
  rivals. The redesign brought those elements back after the split had already changed how users
  reached them.
- **Selective sharing.** Lindqvist et al. (2011) found that some participants skipped check-ins at
  their own or other people's homes, and some limited which visits reached other social networks.
  Others checked in at homes to compete for mayorships. The same venue could be a sensitive
  place to one user and an opportunity for recognition to another.
- **Other ways to share places.** In a 2019 interview, cofounder Dennis Crowley recalled that
  sharing on services such as Instagram made dedicated check-ins less relevant, while separate
  audiences still wanted search and check-ins. This is the founder's retrospective account.
- **Costs of splitting use cases.** A traveler who opens a discovery app once may have little
  reason to install a second app to claim a title. A local regular may check in for memory or
  friends even if discovery has moved elsewhere. These are plausible explanations for why the
  original combined loop lost salience, with no causal measurement of the split's effect.
- **Sunset.** In its 2024 notice, Foursquare said it would retire the City Guide app that
  December and focus its efforts on Swarm. The notice scheduled web access to continue into early 2025.
  The sunset provides no measure of the decline in check-in participation or an industry-wide conclusion.

## Lessons to transfer

- **Apps.** Give the first check-in an immediate private purpose, such as a log the user can
  review. Offer social sharing by choice. Test venue density, friend density, and repeat visits
  separately before adding a competitive prize.
- **Migrations.** When splitting a product, map where people first encounter the action and what
  they lose at migration. Check whether existing groups, personal history, and progress remain
  accessible and whether users can find the new entry point. Test a stand-alone check-in log
  among people with few friends or eligible venues nearby as well as among users with active
  local networks. Observe who returns to their history, shares a visit, or competes for a title.
- **Games.** Local titles can make a map feel inhabited. Compare turnover and participation by
  location, and tune the eligibility window if incumbents hold every location indefinitely.
- **Boundary.** Public venue status is a poor fit for sensitive places or people who cannot safely
  disclose movements. Keep access controls for the personal record independent of rewards.

## Sources

- Foursquare, *Who We Are*. Company origin and location technology business, as of December 2026. [Company history](https://foursquare.com/company/who-we-are/)
- J. Crowley, *Swarm 3.0: Bring Back the Fun!* (2015). Firsthand account of the early loop, migration, and return of public mayorships. [Foursquare blog](https://medium.com/foursquare-direct/swarm-3-0-bring-back-the-fun-90f648d86111)
- Dennis Crowley, interview with Harry McCracken, *Foursquare's First Decade* (2019). Firsthand account of the product split and competing forms of sharing. [Fast Company interview](https://www.fastcompany.com/90318329/foursquares-first-decade-from-viral-hit-to-real-business-and-beyond)
- Foursquare Support, *Fun with Swarm*. Current reward mechanics, as of December 2026. [Help center](https://support.foursquare.com/hc/en-us/articles/21163361393948-Fun-with-Swarm-Coins-Mayorship-Collectibles-and-Stickers)
- Foursquare Support, *City Guide Sunset* (2024). Retirement dates and stated focus on Swarm. [Announcement](https://support.foursquare.com/hc/en-us/articles/17402902423708-City-Guide-Sunset)
- Janne Lindqvist et al., *I'm the Mayor of My House: Examining Why People Use Foursquare – a Social-Driven Location Sharing Application* (CHI 2011). Peer-reviewed interviews and surveys about motivations and selective sharing. [ACM DOI](https://doi.org/10.1145/1978942.1979295) · [Open copy from co-author Jason Wiese](https://users.cs.utah.edu/~wiese/publications/chi2011-foursquare.pdf)
