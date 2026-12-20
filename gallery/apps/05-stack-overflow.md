# Stack Overflow

**Reviewed:** 2026-12-20 · **Kind:** app · **Category:** programming knowledge exchange

> Stack Overflow turns community votes into a portable record within the site and uses that record to grant moderation privileges.
> It illustrates how a badge can steer an action and why a reward system depends on people still needing to contribute.

## Snapshot

Stack Overflow says its public web Q&A service launched in 2008 (company retrospective, 2013).
It serves programmers looking for reusable answers or contributing expertise. As of December 2026,
the public site is free to use and the company markets advertising, data licensing, and business products.

## Design moves

- **Reputation from peer feedback.** Votes on questions and answers change a public reputation
  score under documented rules. The score reflects community response to visible contributions.
  Some useful work, including quiet cleanup and helping with obscure issues, generates fewer votes.
  See [self-determination theory](../../topics/psychology/01-self-determination-theory.md) for competence feedback.
- **Privileges follow reputation.** The site grants capabilities such as voting, editing other
  posts without review, and certain moderation actions as reputation rises. The score therefore
  has operational consequences. Each privilege creates its own supervision and abuse risks.
  See [progression and pacing](../../topics/game-design/systems/02-progression-and-pacing.md).
- **Badges specify actions.** Public badges acknowledge milestones such as making useful edits,
  asking well-received questions, or helping with moderation. The published criteria tell a
  contributor which actions count.
  See the [gamification elements catalog](../../topics/gamification/07-gamification-elements-catalog.md).

## What worked

- **Peer-reviewed behavioral study.** Anderson, Huttenlocher, Kleinberg, and Leskovec (2013,
  DOI 10.1145/2488388.2488398) analyzed Stack Overflow activity around badge thresholds. Actions
  shifted as users approached some badges, with some behavior falling back after acquisition.
  The evidence concerns the timing and allocation of actions. Long-term knowledge quality was
  outside that result.
- **Documented governance.** Reputation-based privileges give a community a way to distribute
  maintenance work. Edits and moderation are specific jobs with observable records. A team adapting
  the design can audit those decisions against the community's rules.

## What backfired or drew criticism

- **Onboarding.** In 2018, Stack Overflow acknowledged that newcomers could find the site
  unwelcoming and that rules could be hard to learn. A close vote may maintain the archive
  and still leave a sincere first-time asker without a route to repair the question.
- **AI substitution.** Del Rio-Chanona, Laurentsyeva, and Wachs (2024, peer-reviewed) found
  that posting activity fell relative to comparison platforms after ChatGPT's introduction,
  including a decline in questions. Their comparison estimates an effect of an outside
  substitute. It does not isolate a contribution from reputation or badge design.
- **Changing mix.** Han et al. (2026, preprint) report that the decline disproportionately affects
  common and easier questions. Raw question volume therefore loses information about which
  knowledge gets published. Treat the newer analysis as provisional and compare topic cohorts.

## Lessons to transfer

- **Apps.** Identify useful contributions that can be reviewed and grant the smallest privilege
  that rewards demonstrated competence. Provide explanations, appeals, and audits for consequential
  moderation. Track how first-time askers recover from rejected submissions.
- **Badge test.** Inspect the quality and mix of contributions before and after the threshold,
  including actions by people who never earn the badge. A spike in qualifying edits can coexist
  with worse edits or less help elsewhere.
- **Games.** Link limited guild roles to relevant cooperative actions. Make a trial role and revoke
  access on clear grounds when the role affects other players.
- **Community comparison.** See [Wikipedia newcomer governance](16-wikipedia-newcomer-governance.md)
  for reversible edits, a contextual explanation after rejection, and human support for newcomers.
- **Boundary.** Reputation transfers poorly as a proxy for employee performance or as a sole
  access control for sensitive actions. A private substitute for asking may require a new reason
  to share public answers.

## Sources

- Stack Overflow, *Five Years Ago, Stack Overflow Launched* (2013). Public web launch. [Company retrospective](https://stackoverflow.blog/2013/09/16/five-years-ago-stack-overflow-launched-then-a-miracle-occurred)
- Stack Overflow, *Reach and Engage Developers* and *Stack Overflow Data Licensing*. Commercial offers as of December 2026. [Advertising](https://stackoverflow.co/advertising/) · [Data licensing](https://stackoverflow.co/data-licensing)
- Stack Overflow Help, *What Is Reputation?* Scoring rules as of December 2026. [Help center](https://stackoverflow.com/help/whats-reputation)
- Stack Overflow Help, *Privileges*. Unlocks as of December 2026. [Help center](https://stackoverflow.com/help/privileges)
- Stack Overflow Help, *Badges*. Badge criteria as of December 2026. [Help center](https://stackoverflow.com/help/badges)
- Anderson et al., *Steering User Behavior with Badges* (2013), DOI 10.1145/2488388.2488398. Peer-reviewed activity analysis. [Conference paper](https://learning.mpi-sws.org/networks-seminar/papers/www13-badges.pdf)
- Jay Hanlon, *Stack Overflow Isn't Very Welcoming. It's Time for That to Change* (2018). Company acknowledgment. [Company blog](https://stackoverflow.blog/2018/04/26/stack-overflow-isnt-very-welcoming-its-time-for-that-to-change/)
- Del Rio-Chanona et al., *Large Language Models Reduce Public Knowledge Sharing on Online Q&A Platforms* (2024), DOI 10.1093/pnasnexus/pgae400. Peer-reviewed comparison. [Article](https://academic.oup.com/pnasnexus/article/3/9/pgae400/7754871)
- Han et al., *The Uneven Decline of Collective Knowledge Production* (2026), DOI 10.48550/arXiv.2609.36069. Preprint on question mix. [Preprint](https://arxiv.org/abs/2609.36069)
