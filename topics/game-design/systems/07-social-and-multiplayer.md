# Social systems and multiplayer

**Reviewed:** 2026-12-20 · **Applies to:** both · **Level:** practice

> Add a social system when another person improves the decision, experience, or support available to the user.
> Decide how players depend on one another, when they must be present, and how they can withdraw.
> Matchmaking, moderation, and privacy are part of the design of that relationship.

## The idea

Cooperative mechanics give players a shared outcome and opportunities to help or divide work. Competitive
mechanics resolve conflicting outcomes or compare performance. Team competition combines them, so teammates
may need both collective incentives and protection from internal blame. Ian Bogost's analysis of asynchronous
multiplayer (2011) treats sequential interaction as an alternative to simultaneous play. Mia Consalvo's
analysis of social games (2011) describes design elements such as gifts, visits, challenges, and communication.

| Pattern | When it serves the experience | Failure to test |
|---|---|---|
| Cooperation | Different contributions can solve a shared problem. | An expert plays for the group, or the least available member blocks success. |
| Competition | Comparing decisions under agreed conditions is part of the appeal. | Rubber-stamping a rank or a winner hides unequal access, expertise, or power. |
| Asynchronous play | Players can leave a turn, a replay, or a contribution that matters to someone later. | An absent player stalls the match. Notifications or deadlines create a demand for constant availability. |
| Guild or clan | A persistent group can coordinate, recognize contributions, and build shared identity. | Officers inherit administrative work, attendance becomes mandatory, or leaving destroys earned benefits. |
| Gifting and reciprocity | A useful, expressive contribution gives another person a reason to respond. | Auto-requests, reward farming, unsolicited contact, and social debt overwhelm the gesture. |

Design both ends of a social loop. For a gift, the sender chooses a person and an occasion, the receiver
understands what was sent and can accept or decline, then may acknowledge it or contribute later. A friendly
gesture can end with acknowledgment. An immediate reciprocal obligation changes its meaning.

### Rating and matchmaking

A rating estimates skill from results. A matchmaker uses that estimate alongside practical constraints such
as network latency, party composition, mode, input type, and estimated queue time. A progression rank can serve
a different purpose, such as marking a season milestone. Name what a visible rank measures and how it relates
to lobby strength.

| Model | What it stores and how it updates | When to consider it |
|---|---|---|
| Elo (Elo, 1978) | A point estimate. The update multiplies the difference between actual and expected score by a sensitivity factor. Opponent rating affects the expectation. | An interpretable baseline for recurring head-to-head matches. Choose draw handling, initialization, and update size. |
| Glicko and Glicko-2 (Glickman, 2022 specification) | A rating and its deviation, which reflects uncertainty. Glicko-2 adds volatility to model how much the rating is expected to fluctuate. | Head-to-head games with irregular play and provisional ratings that should respond to new evidence. |
| TrueSkill (Herbrich, Minka, and Graepel, 2006) | A Bayesian skill estimate with uncertainty. The system can use draws and team results to update individual estimates. | Games with teams or multiple competitors where attribution from outcomes alone is otherwise difficult. |

## How to apply it

1. **Name the useful interaction.** Identify who benefits when another person arrives, what they bring, and
   whether the target experience still works with low participation. Prototype the action with manual partners
   before adding a social graph or public feed.
2. **Choose synchronization and absence rules.** For live play, handle reconnection, leaving, and replacements.
   For turn-based play, set deadline expectations in the lobby and specify what a timeout does. Consider pause
   agreements, predictable auto-pass, or a graceful loss when it protects competitive fairness. Let people
   schedule and mute notifications.
3. **Design dependence and membership.** Make complementary contributions visible without forcing attendance.
   Give guilds a clear purpose, roles, succession, leave paths, and control over discovery and invitations.
   Test whether players with fewer friends or less free time have a credible way to play.
4. **Calibrate ratings and queue rules.** Define what counts as a result, when provisional ratings stabilize,
   and what happens after an absence. Simulate low-population and high-latency hours. Apply hard connectivity
   and safety constraints, then test how to relax skill criteria gradually within a documented queue policy.
   Compare predicted win chances to observed outcomes by mode and skill band. Inspect queue times, rematches,
   party-size imbalances, early quits, and their distribution.
5. **Design moderation before opening interaction.** Identify abuse surfaces including handles, guild names,
   direct messages, invites, voice, gifts, and reports. Provide accessible block, mute, and report controls where
   incidents happen. Define evidence retention and access, review and escalation paths, feedback to reporters,
   and appeals. Restrict contact or discovery where the product serves minors.
6. **Playtest awkward cases.** Ask what happens when nobody replies, someone refuses a gift, a guild leader
   leaves, a newcomer enters a veteran queue, or a rival sends abuse. Assess how the affected user regains control.
   Revisit the design if the labor of playing or moderating exceeds the benefit.

### Applying social patterns in apps

Use kudos for acknowledgment, accountability partners for mutually chosen support, and a team feature where
there is an actual shared goal. Give both partners control of what progress is shared, when reminders can be
sent, and whether to end the arrangement. As of December 2026, Strava's help center documents kudos as a way
to acknowledge another person's activity or post. Use it as an example of a compact interaction, with
privacy and social pressure evaluated for the product at hand.

In workplace apps, competition can turn sensitive performance or confidential activity into public status.
Use explicit permission boundaries. Protect individual access to the underlying task regardless of social
participation, and avoid using participation as a proxy for job performance.

## Worked example

A hypothetical turn-based historical strategy game for mobile uses asynchronous ranked matches for players
who want to plan around their own schedules. Players agree on a turn window before accepting. A recap of
changes and any deadline appeal is available through the match interface. Set provisional Glicko ratings for
new players, compare queue fit by availability as well as skill, and decide how to rate resignations and
expired matches before opening ranked play. Invite-only unranked games can support friends with a different
tolerance for pauses. Simulate an empty queue, check how the system communicates delays, and cap repeated
pairings that would make rating manipulation or unwanted contact easy.

In a hypothetical habit-tracking app for daily exercise, invited partners share a weekly plan and choose when
encouragement is welcome. Completion and rest count as choices the user can explain on their own terms.
Private logs remain private unless the user selects an item to share. Either person can leave or mute the
partnership, and a user still has access to their own plan. Test whether partners help plan sustainable activity
and whether people feel comfortable declining an invitation or choosing rest.

## Evidence and limits

Bogost and Consalvo analyze particular social play patterns. Their accounts can guide hypotheses about reciprocity
and timing. The TrueSkill paper evaluates a statistical estimator with results from Xbox Live. It
provides no guarantee that a given queue policy will feel fair to another game's audience. The industry and
civil society harm framework supplies categories and operating practices. Track prevalence and severity with
qualitative follow-ups alongside reports. Changes in reporting ease can change report counts without a
corresponding change in harm.

## Common mistakes

- Designing cooperation that simply makes players responsible for one another's missed sessions.
- Ranking users by activity while presenting the result as skill or progress.
- Hiding poor network quality behind a good rating comparison.
- Requiring direct contact before players can obtain the core benefit of an app.
- Treating moderation as a launch-day backlog item after chat and guild discovery are public.

## When not to use it

Keep the experience solo when privacy, calm, autonomy, or limited moderation capacity makes direct contact
a poor fit. Asynchronous solo challenges and private progress can serve players who prefer their own pace.

## Related

- [Core loops](01-core-loops.md) — connect reciprocal actions to decisions and visible feedback.
- [Balance](04-balance.md) — test asymmetric matchups and skill bands.
- [Minors and wellbeing](../../ethics/04-minors-and-wellbeing.md) — design age-appropriate contact and controls.
- [Strava](../../../gallery/apps/02-strava.md) — examine acknowledgment and comparison in a fitness app.

## Sources

- Ian Bogost, [*Revisiting Asynchronous Multiplayer Games*](https://www.gamedeveloper.com/design/revisiting-asynchronous-multiplayer-games) (2011) — sequential play and social interaction.
- Mia Consalvo, [*Using Your Friends: Social Mechanics in Social Games*](https://scispace.com/pdf/using-your-friends-social-mechanics-in-social-games-k2190grf4b.pdf#page=1) (FDG, 2011, DOI 10.1145/2159365.2159391, paper mirrored by SciSpace) — analysis of gifting, visiting, and other social mechanics.
- Arpad E. Elo, *The Rating of Chessplayers, Past and Present* (first edition, 1978), Batsford — expected performance and rating updates.
- Mark E. Glickman, [*Example of the Glicko-2 System*](https://www.glicko.net/glicko/glicko2.pdf) (2022 specification) — rating deviation, volatility, and updates.
- Ralf Herbrich, Tom Minka, and Thore Graepel, [*TrueSkill: A Bayesian Skill Rating System*](https://papers.neurips.cc/paper_files/paper/2006/file/f44ee263952e65b3610b8ba51229d1f9-Paper.pdf#page=1) (NeurIPS, 2006) — uncertain estimates, team outcomes, and draws.
- Microsoft Research, [*TrueMatch Matchmaking System*](https://www.microsoft.com/en-us/research/project/truematch/) (undated, reviewed 2026) — queue-time, skill, and latency trade-offs.
- Fair Play Alliance and ADL Center for Technology and Society, [*Disruption and Harms in Online Gaming Framework*](https://thrivingingames.org/disruption-and-harms-in-gaming-framework/) (framework published 2020, resource reviewed 2026) — harm assessment, reporting, and moderation.
- Strava, [*What Is Kudos?*](https://support.strava.com/en-us/articles/15402054-what-is-kudos) (help center reviewed 2026) — product documentation for acknowledgment.
