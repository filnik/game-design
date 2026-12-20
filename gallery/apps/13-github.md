# GitHub

**Reviewed:** 2026-12-20 · **Kind:** app · **Category:** software collaboration

> GitHub hosts software projects and shows a calendar of qualifying contributions on developer profiles.
> Its removal of the streak counters shows how a public activity signal can change when people contribute
> and why the visible record gives an incomplete picture of the work.

## Snapshot

GitHub opened its web service to the public in April 2008, according to its 2009 company retrospective.
It serves open-source contributors and software teams. As of December 2026, GitHub's pricing page
lists free repository hosting and paid plans for teams and enterprises.

## Design moves

- **A calendar of activity.** As of December 2026, GitHub's profile reference lists qualifying
  commits, issues, pull requests, and submitted pull request reviews among the actions that can
  count. The calendar makes the timing and volume of eligible activity visible. A review can
  earn credit, but a square gives little context about what the reviewer caught or helped fix.
  See the [gamification elements catalog](../../topics/gamification/07-gamification-elements-catalog.md).
- **Streak counters removed.** Profiles used to display the current and longest runs of consecutive
  contribution days, as documented by Moldon, Strohmaier, and Wachs (2021). GitHub removed the
  counters in May 2016 and kept the calendar, according to its announcement. The change removed
  the explicit display of continuity while leaving days with activity visible.
  See [behavioral economics for engagement](../../topics/psychology/04-behavioral-economics-for-engagement.md).
- **Control over visibility.** The same GitHub announcement (2016) added the option to include
  anonymized private-repository activity. As of December 2026, GitHub's docs say viewers without
  repository access see daily totals for private contributions if the user shares them. Users
  can also make their profile private and hide activity.
  See [ethical gamification](../../topics/ethics/02-ethical-gamification.md).

## What worked

- **The counters gave some developers a goal.** In a peer-reviewed natural experiment at ICSE,
  Moldon, Strohmaier, and Wachs (2021) found that long streaks became less common after the
  counters disappeared. Some developers who had publicly set a daily contribution goal
  abandoned it. The result shows that the display mattered to some participants.
- **The redesign kept a record people could inspect.** GitHub's announcement (2016) documents
  that contributors could keep showing their activity, including private totals by choice.
  This supports the feasibility of retaining activity history after removing a continuity reward.
  The announcement describes the design. Its effects on discovery and collaboration remain open.

## What backfired or drew criticism

- **Weekend and minimal contributions.** Moldon, Strohmaier, and Wachs (2021) found a small drop
  in the share of recorded contributions made on weekends after the change. Days with a single
  contribution also became less common within long streaks. These behavior patterns are
  consistent with people making the minimum contribution needed to extend a run.
- **The signal leaves out important work.** A maintainer can prevent a regression through one
  careful review or spend time reproducing an issue and mentoring a contributor. A calendar
  square reflects eligible events and says little about their value. The study measured
  recorded activity, so effects on merged code quality, unlogged work, and recovery time
  remain unknown. The graph stayed in place and the private-count option arrived in the
  same update, which limits what the study can tell us about other display changes.

## Lessons to transfer

- **Apps.** Give contributors an optional public view with audience controls and a private
  history they can keep. Let them highlight a substantive review, a resolved issue, or a
  maintenance milestone. Acknowledge release preparation, triage, and mentoring through
  project records or credited examples when the activity log misses them.
- **Evaluation.** Compare an optional calendar with a profile that highlights selected work.
  Track activity timing and days with minimal input. Sample merged changes for defects or
  rework, check whether reviews resolve problems, and check whether maintenance gets done.
  Ask contributors whether the display creates pressure to work outside their chosen hours.
- **Games.** For a community that shares maps or mods, credit testing, documentation, and
  updates that keep published work usable. Test whether creators can take a break without
  losing recognition for finished work.
- **Boundary.** Keep public activity out of hiring, employee scoring, and automated privilege
  decisions. Roles, time zones, and work done outside the platform change what is visible.

## Sources

- Scott Chacon, *Only the Beginning* (2009). GitHub's launch retrospective. [GitHub Blog](https://github.blog/news-insights/the-library/only-the-beginning/)
- GitHub, *Plans and Pricing* (reviewed December 2026). Free and paid tiers. [Pricing](https://github.com/pricing)
- Sarah Vessels, *More Contributions on Your Profile* (2016). Removal of code streaks and opt-in private counts. [GitHub Blog](https://github.blog/news-insights/product-news/more-contributions-on-your-profile/)
- GitHub Docs, *Profile Contributions Reference* (reviewed December 2026). Eligibility and visibility. [Documentation](https://docs.github.com/en/account-and-profile/reference/profile-contributions-reference)
- GitHub Docs, *Setting Your Profile to Private* (reviewed December 2026). Profile privacy controls. [Documentation](https://docs.github.com/en/account-and-profile/how-tos/profile-customization/setting-your-profile-to-private)
- Lukas Moldon, Markus Strohmaier, and Johannes Wachs, *How Gamification Affects Software Developers: Cautionary Evidence from a Natural Experiment on GitHub* (ICSE, 2021), DOI 10.1109/ICSE43902.2021.00058. Peer-reviewed activity analysis. [Author manuscript](https://arxiv.org/abs/2006.02371)
