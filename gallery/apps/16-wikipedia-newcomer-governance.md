# Wikipedia newcomer governance

**Reviewed:** 2026-12-20 · **Kind:** app · **Category:** collaborative encyclopedia

> English Wikipedia relies on volunteers to improve articles and undo harmful changes.
> Its experience with reverts and the Teahouse shows how a community can enforce
> standards and give good-faith newcomers a way to learn what to do next.

## Snapshot

Wikipedia launched as a web encyclopedia in 2001, according to the Wikimedia Foundation's
2026 retrospective. Volunteer editors serve a general readership. The Foundation hosts
the free encyclopedia and says individual contributions provide most of its funding.
The moderation rules and studies in this case concern English Wikipedia.

## Design moves

- **Open editing with reversible changes.** As of December 2026, editors can change
  unprotected articles, and a revert can undo all or part of an edit. English Wikipedia's
  reverting guide asks editors to consider improving a contribution and to explain
  reverts in the edit summary or on the talk page. That gives the contributor context
  about the decision and a place to discuss it.
  See [social systems and multiplayer](../../topics/game-design/systems/07-social-and-multiplayer.md).
- **Permissions for specific jobs.** [Stack Overflow](05-stack-overflow.md) grants
  privileges at reputation thresholds. As of December 2026, English Wikipedia documents
  some automatic thresholds based on tenure and edits, as well as requested permissions.
  An administrator can grant the separate rollback permission for quickly undoing an
  editor's consecutive revisions. Ordinary editing and discussion give newcomers a way
  to contribute before they hold such permissions.
  See [progression and pacing](../../topics/game-design/systems/02-progression-and-pacing.md).
- **A place to ask for help.** As of December 2026, the Teahouse is a public forum where
  newcomers can bring editing questions to volunteers. Hosts can explain a decision in
  the context of a particular page or edit and point the editor toward a next step.
  See [onboarding and tutorials](../../topics/game-design/craft/02-onboarding-and-tutorials.md).

## What worked

- **Reverts protect the article.** In their peer-reviewed analysis, Halfaker, Kittur,
  and Riedl (2011) estimated a net gain in useful work from reverts under their
  edit-survival measure, despite the loss of some contributors. Edit survival is
  an indirect measure of quality.
- **Context at the point of moderation.** Halfaker, Song, Stuart, Kittur, and Riedl (2011)
  tested an interface on live Wikipedia that could tell reverting editors they were
  dealing with a newcomer and make direct messaging easier. Newcomers were less likely
  to reduce their editing after a revert when the reverting editor saw the newcomer cue.
  This is evidence from one interface experiment on subsequent editing.
- **An invitation to human support.** In Morgan and Halfaker's controlled field experiment
  (2018), 8.6% of invitees and 7.4% of controls made at least five edits between two and
  six months after registration. Some retention comparisons were statistically significant.
  The intervention bundled a welcome signed by an editor with a route to help. It leaves
  open how much direct participation contributed and how article quality changed.

## What backfired or drew criticism

- **Quality control also rejected good-faith effort.** In a peer-reviewed historical
  analysis, Halfaker, Geiger, Morgan, and Riedl (2013) found rising rejection of first
  edits by good-faith newcomers and falling newcomer retention as English Wikipedia
  moved from growth to decline. The authors implicated increasingly restrictive quality
  control and automated or assisted reverts. The analysis supports these mechanisms as
  contributors to the decline. It cannot isolate every concurrent change.
- **A quick decision can leave a slow recovery.** Halfaker, Kittur, and Riedl (2011)
  found the loss of future work was especially acute when much more experienced editors
  reverted newcomers. An unexplained undo can leave a good-faith contributor guessing
  whether to fix a citation, change the wording, or discuss the edit.

## Lessons to transfer

- **Apps.** Keep a fast path for vandalism and a repair path for good-faith mistakes.
  Show the rejected change, give the specific reason, and let the newcomer revise,
  ask a human, or appeal. Test whether the revised contribution survives review.
- **Governance.** Grant the smallest permission for the job and record its use. Audit
  a sample of accepted and rejected edits, abusive incidents, appeals and their outcomes,
  and moderator workload. Track who returns after a rejection and who makes a useful repair.
- **Games.** For a community that shares levels, pair clear submission standards with a
  small review role and a place to ask what would make a rejected level publishable.
  Check whether newcomers resubmit successfully and whether the review queue stays manageable.
- **Boundary.** Base review and permissions on local harms, review capacity, and the
  reversibility of decisions. In high-risk areas, require qualified review before publication.

## Sources

- Wikimedia Foundation, *Celebrate Wikipedia's 25th Birthday* (2026). Launch, volunteers, and funding. [Foundation retrospective](https://wikimediafoundation.org/wikipedia25/)
- English Wikipedia, *Help: Reverting* (reviewed December 2026). Revert options and guidance on explanations. [Community documentation](https://en.wikipedia.org/wiki/Help:Reverting)
- English Wikipedia, *User Groups* (reviewed December 2026). Editing access and permission groups. [Community documentation](https://en.wikipedia.org/wiki/Wikipedia:User_access_levels)
- English Wikipedia, *Teahouse* (reviewed December 2026). Newcomer help forum. [Community forum](https://en.wikipedia.org/wiki/Wikipedia:Teahouse)
- Aaron Halfaker, R. Stuart Geiger, Jonathan T. Morgan, and John Riedl, *The Rise and Decline of an Open Collaboration System: How Wikipedia's Reaction to Popularity Is Causing Its Decline* (2013), DOI 10.1177/0002764212469365. Peer-reviewed historical analysis. [Publisher article](https://journals.sagepub.com/doi/abs/10.1177/0002764212469365)
- Aaron Halfaker, Aniket Kittur, and John Riedl, *Don't Bite the Newbies: How Reverts Affect the Quantity and Quality of Wikipedia Work* (WikiSym, 2011), DOI 10.1145/2038558.2038585. Peer-reviewed analysis of reverts. [GroupLens author manuscript](https://files.grouplens.org/papers/halfaker11bite.personal.pdf)
- Aaron Halfaker, Bryan Song, D. Alex Stuart, Aniket Kittur, and John Riedl, *NICE: Social Translucence through UI Intervention* (WikiSym, 2011), DOI 10.1145/2038558.2038575. Peer-reviewed revert interface experiment. [GroupLens author manuscript](https://files.grouplens.org/papers/halfaker11nice.personal.pdf)
- Jonathan T. Morgan and Aaron Halfaker, *Evaluating the Impact of the Wikipedia Teahouse on Newcomer Socialization and Retention* (OpenSym, 2018), DOI 10.1145/3233391.3233544. Peer-reviewed field experiment. [Conference paper](https://www.opensym.org/wp-content/uploads/2018/07/OpenSym2018_paper_15-1.pdf)
