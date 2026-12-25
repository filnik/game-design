# Andrew Chen

**Reviewed:** 2026-12-25 · **Speaks from:** consumer app growth and investing · **Kind of evidence:** practitioner

> Chen is a venture investor and the author of *The Cold Start Problem*, formerly head of rider growth at Uber.
> The idea to take: a viral factor below one does not grow by itself, but it multiplies every other source, and
> it lasts only where people keep coming back.

## Who they are
- General partner at Andreessen Horowitz, investing in consumer and software startups ([his essay][ret], 2021).
  He sells the book his essays draw on, and as an investor has an interest in the growth of such companies.
- His material is mostly consumer and workplace apps, not research on games.

## The viral factor
`v = new users brought in by a group of users / number of users in that group`

While v stays the same and below 1, N starting users become `N / (1 - v)` in total, because each new group brings a
smaller one: N, then N x v, then N x v x v.

Hypothetical example, a roguelite deckbuilder (invented numbers): 1,000 players arrive from a festival; 40% share
a run link; each link is seen by 5 people; 10% of viewers play. v = 0.4 x 5 x 0.1 = 0.2. The festival players
bring 200, those bring 40, then 8, for about 1,250 in total: 250 players the developer did not have to find. At a
v of 0.5 the total would be 2,000; at 0.1, about 1,111. With zero new arrivals the chain stops.

Why below one still helps: it raises the yield of every video, festival, feature or ad. Chen's table of
multipliers ([2025][brain]): 0.1 gives 1.11x, 0.25 gives 1.33x, 0.5 gives 2x, 0.9 gives 10x.

## What they advise
1. **Measure by cohort, not by multiplying averages** ([2025][brain]). Put the sharer's ID in the shared link and
   store it at sign-up; then compare each invited generation with the one before. Leave out the first, organic
   group, whose behaviour is different. His example of a shortcut that rewards spam is multiplying invitations
   by conversion rate.
2. **Treat virality as an amplifier** ([2021][ret]). A factor above 1.0 is in his words unrealistic; word of mouth,
   search and content bring people and viral features multiply them.
3. **Retention comes first** (both essays). Each return is another chance to share, so the factor accumulates over
   weeks. His rule of thumb ([2025][brain]), with no dataset shown: about half is generated in the first session.
4. **Prefer sharing that is part of using the product to invite prompts** ([2021][ret]). His examples are folder
   sharing in Dropbox and shared content in Instagram. Referral rewards of the kind “give $10, get $10”, he writes,
   were no longer fresh.
5. **Do not force invites.** Address-book imports and accidental mass emails produced quick growth for products
   that mostly did not last, and users learned to ignore them. Chain letters collapse when new recipients run out.
6. **Expect every channel to decay** ([Law of Shitty Clickthroughs][law], about 2012). Banner click rates fell from
   78% on HotWired in 1994 to 0.05% for Facebook ads in 2011 (figures he cites, for different formats). Novelty
   fades, competitors copy, and later audiences are less interested.
7. **Discount early figures for novelty** ([2025][brain]). A new kind of content gets shared more at first; his
   summary: “novelty effect creates higher metrics early, worse metrics late”.
8. **Start with one small group where the product already works** ([2021 podcast][pod]). For networked products he
   calls this an atomic network, and watches whether it is retained before adding more people.

## How to apply it
1. Choose the one thing a player would send anyway: a level code, a daily result, a replay, a room link. Output:
   one share action placed where the moment happens, skippable, sending nothing without a tap.
2. Tag the link with the sharer and log view, play and a second-day return. Output: v for invited players only.
3. Run it on a single group (one community, one class of friends) for two weeks. Output: v by week and whether
   invited players come back.
4. If v is under about 0.1, the multiplier is near 1.1 and hard to see in daily noise (his warning). Spend the next
   month on the game or on finding new arrivals rather than on the share screen.

## Evidence and limits
- The essays rest on experience and arithmetic; thresholds and the first-session half are unsupported by data.
- The formula assumes a constant v and unlimited fresh people. Real values fall with saturation and platform rules.
- The 2025 essay is uneven: it says values under 0.5 are almost not worth it and also that 0.2 is valuable; it
  says 0.2 gives 1,000 users 200 free, which is the first generation only (the full chain gives 250); and one
  funnel formula lists factors that do not match its own steps.
- Games with a single purchase and short play may have little time to accumulate shares (my inference).
- Measured values from research are small: about 0.13 in [Aral and Walker's trial](13-sinan-aral.md) (2012).

## Where others disagree
- [Eric Seufert](09-eric-seufert.md) says invited users often cannot be told apart from organic ones on mobile and
  measures from the top instead.
- [Duncan Watts](12-duncan-watts.md) and co-authors advise buying or borrowing a large first audience and accepting
  a factor below one, without trying to predict a viral hit.

## Related
- [Core loops](../../topics/game-design/systems/01-core-loops.md)
- [Hook model](../../topics/gamification/05-hook-model.md)
- [Dark patterns](../../topics/ethics/01-dark-patterns.md)

## Sources
- Chen, [Braindump on viral loops][brain], November 2025 (primary)
- Chen, [Why the best way to drive viral growth is to increase retention and engagement][ret], November 2021
- Chen, [The Law of Shitty Clickthroughs][law], undated (primary)
- Chen, [Viral coefficient: what it does and does not measure](https://andrewchen.com/viral-coefficient-what-it-does-and-does-not-measure), undated (primary)
- [Andrew Chen on growth with network effects][pod], Intercom podcast, December 2021 (interview)

[brain]: https://andrewchen.substack.com/p/braindump-on-viral-loops
[ret]: https://andrewchen.com/more-retention-more-viral-growth/amp/
[law]: https://andrewchen.com/the-law-of-shitty-clickthroughs/
[pod]: https://www.intercom.com/blog/podcasts/andrew-chen-on-growth-with-network-effects
