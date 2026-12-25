# Sinan Aral

**Reviewed:** 2026-12-25 · **Speaks from:** randomized experiments on networks · **Kind of evidence:** researcher

> Aral tests whether people cause their friends to adopt a product or merely resemble them. The idea to take:
> viral features add adoptions, far fewer than one per user in the trials, and a raw count overstates the effect.

## Who they are
- David Austin Professor of Management at MIT, directing the MIT Initiative on the Digital Economy; author of *The
  Hype Machine* (2020) ([MIT page][mit], read in 2026).
- He is a founding partner of two venture firms and was chief scientist at SocialAmp, a social commerce analytics
  company (same page). The app in the 2011 and 2012 trials came from a commercial partner.

## What the studies measured
- **Product design trial** (Aral and Walker, [2011][design]): a free Facebook app about films, 9,687 users over 44
  days, randomly given no viral features (405), automatic notices (4,600) or notices plus invitations (4,682). Outcome:
  adoption by their 1.4 million friends. Automatic notices raised peer adoption by 246% over the baseline; personal
  invitations added only a further 98%. Per message, invitations worked better; they were used less often.
  In total there were 992 peer adoptions, about 0.10 per user across all groups (my calculation).
- **Who influences whom** (Aral and Walker, [2012][who]): 7,730 adopters, 41,686 automatic notices sent to randomly
  chosen friends, 976 peer adoptions: demand 13% above the initial adopters. Susceptible people were less often
  influential, and influential people clustered.
- **Influence against similarity** (Aral, Muchnik and Sundararajan, [2009][homo]): 27.4 million Yahoo messaging
  users and the adoption of a mobile service. Earlier methods overstated peer influence by 300 to 700%, and
  similarity between friends explained more than half of what looked like contagion. Observational, matched sample.
- **Ratings herding** (Muchnik, Aral and Taylor, 2013, [university press report][herd]): on a news site, a random
  first up-vote on 101,281 comments raised the next viewer's chance of up-voting by 32% and final ratings by 25%
  on average; false down-votes were largely corrected.

## What they advise
1. **Design the spreading into the product** (2011). The features changed peer adoption in a randomized trial.
2. **Automatic, visible activity reaches further** because it needs no effort (2011). See the ethics note below.
3. **Personal invitations convert better each but are sent less** (2011). Choose by the product of rate and volume.
4. **Personal invitations went with more use of the app** (2011), an association they report beside the trial.
5. **Do not read friends' similar choices as influence** (2009). Randomize who receives the message.
6. **Work on the senders first** (2012). In that app more people scored high on influence than on being easily
   influenced, so the authors suggest rewarding current adopters for influencing peers. Influential users
   clustered, but the authors say the net effect of seeding them is hard to predict.
7. **Watch the social cost** (2011). The authors warn that bombarding users with messages from peers may make the
   product worse to use.

## How to apply it
1. Pick one sharing feature. Give it to a random half of new players and record installs that come through their
   links, for a fixed number of weeks. Output: added installs per player, with and without the feature.
2. Compare that with what the feature cost and with other work. Output: keep, change or remove.
3. With too few players for a clear difference, report "unknown". Do not fall back on comparing sharers with
   non-sharers, which measures similarity and enthusiasm together (the 2009 problem).
4. Ask the invited player, not only the sender, whether the message was welcome. Output: complaints and blocks.

## Evidence and limits
- Randomization is the strength; the trials measure peer adoption rather than guess it.
- Both trials use one free film app on Facebook at that period. Games, paid products and today's platform rules
  may differ (my note).
- The baseline group was small because the developer limited it, and percentage lifts over a small base look large.
- The 246% figure is a relative lift, not growth of the whole user base.
- The studies do not show that the invited people stayed or paid.
- Ethics: automatic notices post on behalf of users who did not choose each message. Today, ask first and show what
  will be sent; see [dark patterns](../../topics/ethics/01-dark-patterns.md). The herding result also means seeded
  fake votes can move ratings: buying or faking them is manipulation.

## Where others disagree
- [Duncan Watts](12-duncan-watts.md) and Dodds found in simulations that large cascades mostly depend on many
  easily influenced people rather than on influentials.
- [Andrew Chen](10-andrew-chen.md) advises against forced and spam-like invites because response decays and the
  growth does not last.
- [Jonah Berger](11-jonah-berger.md) studies why content is passed on; Aral's trials study what a feature causes.

## Related
- [Social and multiplayer](../../topics/game-design/systems/07-social-and-multiplayer.md)
- [Gamification elements catalog](../../topics/gamification/07-gamification-elements-catalog.md)
- [Gamification evidence](../../topics/psychology/06-gamification-evidence.md)

## Sources
- Aral and Walker, [Creating social contagion through viral product design][design], Management Science 57(9), 2011
- Aral and Walker, [Identifying influential and susceptible members of social networks][who], Science 337, 2012
- Aral, Muchnik and Sundararajan, [Distinguishing influence-based contagion from homophily][homo], PNAS 106(51),
  2009
- [Sinan Aral, MIT Sloan faculty page][mit] (primary)
- [Social influence on ratings][herd], ScienceDaily from MIT material, August 2013 (secondary)

[design]: https://pdodds.w3.uvm.edu/teaching/courses/2009-08UVM-300/docs/others/2011/aral2011a.pdf
[who]: https://static1.squarespace.com/static/5e680023bf798b61525c7831/t/5ed0fc2daa179d0d0a3bf5ed/1590754350409/identifying-influential-and-susceptible-members-of-social-networks.pdf
[homo]: https://marketing.wharton.upenn.edu/wp-content/uploads/2020/07/Distinguishing-influence-based-contagion-fromhomophily-driven-diffusion-in-dynamic-network.pdf
[herd]: https://www.sciencedaily.com/releases/2013/08/130808142136.htm
[mit]: https://mitsloan.mit.edu/faculty/directory/sinan-kayhan-aral
