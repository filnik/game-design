# Duncan Watts

**Reviewed:** 2026-12-25 · **Speaks from:** network experiments and data · **Kind of evidence:** researcher

> Watts studies how things spread through networks. The idea to take: which product becomes a hit is partly
> unpredictable, most sharing chains are tiny, and a large first audience is more dependable than a viral dream.

## Who they are
- A sociologist; professor at Columbia in the 2006 and 2007 papers, then at Yahoo! Research and Microsoft Research
  in the later ones; author of *Six Degrees* (2003).
- One paper below is written with Jonah Peretti (Huffington Post, BuzzFeed) and Michael Frumin, designer of the
  campaign tool whose results it reports: an interest in the answer.

## What the studies measured
- **Music experiment** (Salganik, Dodds and Watts, [2006][mus]): 14,341 participants, mostly from a site for
  teenagers, 48 unknown songs, some seeing download counts, in eight separate worlds. Social influence raised both
  inequality and unpredictability. The best songs rarely did poorly and the worst rarely well; anything else could
  happen. A [2009 follow-up][mus9] with 2,930 other people gave similar results.
- **Structural virality** (Goel, Anderson, Hofman and Watts, [2016][sv]): about a billion diffusion events on
  Twitter, July 2011 to June 2012. The average cascade had 1.3 adopters: three further adoptions per ten
  introductions. About 99% of adoptions were the original posters or their direct followers. Only 0.025% of cascades
  reached 100 people.
- **Influence on Twitter** (Bakshy, Hofman, Mason and Watts, [2011][bak]): 1.6 million users, 74 million events.
  Past success and follower count helped on average, but individual predictions were poor.
- **Simulations** (Watts and Dodds, [2007][inf]): under most conditions large cascades depended on a critical mass
  of easily influenced people more than on influentials.

## What they advise
1. **Do not count on predicting a hit** (2006, [2007][big]). Experts fail at it; after the fact an explanation is
   easy to tell. In a contest, experts could not forecast which of 60 websites would draw the most views.
2. **Separate broadcast from person-to-person spread** (2016). Most popularity came from the size of the largest
   single broadcast. Big events showed every mix, so a large number says little about how it was reached.
3. **Plan a big seed with a factor below one** (2007). Final reach is about `N / (1 - R)` for a seed of N people and
   R further people per person. Their campaigns ran from R 0.04 (Tide: 960,954 to 1,001,633) through 0.58 (Tom's
   Petition: 22,582 to 54,172) to 0.77 (Oxygen: 7,064 to 30,608). None of the campaigns with their tool went viral.
4. **Do not stake the launch on a few influencers** (2011). Ordinary accounts, of average or lower influence, were
   often the more cost-effective choice under the cost assumptions tested. The authors call these observational
   results, not causal proof.
5. **Test many things and keep the ones that move** (my reading of 1 to 3). Unpredictability favours several small,
   cheap releases or posts over one large bet. The papers do not test this.

## How to apply it
1. Estimate the seed you can actually reach (mailing list, creator videos, festival traffic). Output: N.
2. Compute `N / (1 - R)` for R of 0.1, 0.3 and 0.5. With N = 2,000 (hypothetical) the results are about 2,200,
   2,900 and 4,000. Output: proof that with a small seed, sharing cannot carry the launch.
3. Contact many creators who play your genre rather than one large one. Output: a list with replies and results.
4. Publish several short clips or prototypes; keep what draws response. Output: a record of attempts, including
   the failures, so the successful one is not read as a method.

## Evidence and limits
- Strongest point: the experiment controls social information and repeats the market eight times. Its authors note
  it is unlike real markets: no marketing, no word of mouth beyond counts, free downloads, young participants.
- Twitter link sharing in 2011 and 2012 is not game adoption; the authors limit their claims to Twitter.
- The paper's introduction puts moderately popular events at about one in a thousand, while its filter of at least
  100 adopters kept one in about 4,000. Both figures mean very rare.
- The big-seed figures are campaigns backed by causes, large brands or bought ad space, told by people involved. The
  advice assumes a company with a large list or budget; a multiple of a tiny seed stays tiny (my inference).
- The simulations are models, not observations, and do not say influentials never matter.
- None of these studies covers games, where friends often play together and return (my note).

## Where others disagree
- [Jonah Berger](11-jonah-berger.md) argues that features of the content raise the odds of sharing. The two can
  both hold: odds move while single outcomes stay uncertain (my inference).
- [Andrew Chen](10-andrew-chen.md) stresses retention, which lets people share many times; a one-time retweet
  chain does not capture that.
- [Sinan Aral](13-sinan-aral.md) shows that who influences whom can be measured by experiment, and finds
  influential people clustered together.
- [Ryan Clark](05-ryan-clark.md) holds that hooks can be rated before building. The music results suggest quality
  narrows the range of outcomes without fixing them.

## Related
- [Randomness and uncertainty](../../topics/game-design/systems/05-randomness-and-uncertainty.md)
- [Prototyping and scope](../../topics/game-design/craft/08-prototyping-and-scope.md)
- [Social and multiplayer](../../topics/game-design/systems/07-social-and-multiplayer.md)

## Sources
- Salganik, Dodds and Watts, [Experimental study of inequality and unpredictability][mus], Science 311, 2006
- Salganik and Watts, [Web-based experiments for the study of collective social dynamics][mus9], 2009
- Goel et al., [The structural virality of online diffusion][sv], Management Science 62(1), 2016
- Bakshy et al., [Everyone's an influencer][bak], WSDM 2011
- Watts and Dodds, [Influentials, networks, and public opinion formation][inf], Journal of Consumer Research, 2007
- Watts, Peretti and Frumin, [Viral marketing for the real world][big], long version, 2007

[mus]: https://www.cs.toronto.edu/~bor/303s19/docs/salganik_dodds_watts.pdf
[mus9]: https://www.princeton.edu/~mjs3/salganik_watts09.pdf
[sv]: https://5harad.com/papers/twiral.pdf
[bak]: https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/b_h_m_w_WSDM_11.pdf
[inf]: https://pdodds.w3.uvm.edu/research/papers/years/2007/watts2007a.pdf
[big]: https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/Viral_Marketing_Long.doc
