# Strava

**Reviewed:** 2026-12-20 · **Kind:** app · **Category:** fitness tracking and social sport

> Strava turns recorded workouts into asynchronous contests and occasions for social feedback.
> The case shows how a leaderboard can change behavior in shared physical spaces and how publishing an aggregate can expose sensitive information.

## Snapshot

Strava dates its start to 2009 in its company history. As of December 2026, athletes use the mobile
app, web service, and compatible recording devices to log and share activities. Free access and
subscriptions coexist, with features such as some Live Segments experiences depending on entitlement.

## Design moves

- **Segments.** Strava records elapsed times for defined parts of an activity route. Subscribers
  can compare their times with previous efforts and with those of other athletes. The fastest
  athlete on the overall leaderboard earns a crown, such as King or Queen of the Mountain
  (KOM/QOM) or Course Record (CR).
  See [social and multiplayer design](../../topics/game-design/systems/07-social-and-multiplayer.md).
- **Kudos.** A quick acknowledgment can reward someone's everyday activity, milestone, or post.
  This lets a club notice participation even when its fastest riders dominate the standings.
  See [self-determination theory](../../topics/psychology/01-self-determination-theory.md) for relatedness.
- **Challenges.** Time-bounded objectives give people a reason to record qualifying workouts.
  Rules specify eligible activities and goals, and some challenges award a digital trophy.
  See the [gamification elements catalog](../../topics/gamification/07-gamification-elements-catalog.md).
- **Year in Sport.** The December 2026 personal recap uses an eligible subscriber's activity history to
  create shareable highlights. The company also publishes an annual Year in Sport Trend Report based on
  population-level data from its own sources. The personal recap gives past work a second use.
  See [progression and pacing](../../topics/game-design/systems/02-progression-and-pacing.md).

## What worked

- **Documented product behavior.** Existing routes become repeatable challenges without scheduling
  a race. Paris riders on different days can compare the same climb, while a newcomer can use a
  previous result as a benchmark. These are capabilities established by the segment documentation.
- **Company evidence.** The 2026 Year in Sport materials demonstrate how recorded history can
  become a personal recap and a report. A fitness app can use its records to remind a member of
  activities they may have forgotten. Strava's own data describes its audience and collection
  methods. It cannot establish how the features affect fitness or long-term retention.

## What backfired or drew criticism

- **Heatmap exposure.** In 2018, the public heatmap revealed patterns around sensitive military
  locations. Australian Defence records identify the Strava incident. A 2023 US Department of
  Defense Inspector General advisory documents the exposure and the ensuing 2018 US memo on
  geolocation in operational areas. A data release can expose sensitive places even with names removed.
- **Physical incentives.** A time target may draw attention away from traffic or trail conditions.
  As of December 2026, help documentation describes hazardous-segment flags and restrictions,
  including withholding downhill segments from device sync for Live Segments. These are safeguards
  aimed at a foreseeable risk. They do not measure how often competition causes unsafe behavior.

## Lessons to transfer

- **Apps.** Prototype a private personal best, optional friend acknowledgment, and opt-in
  competition as distinct features. Ask participants which feedback changed the workout, which
  encouraged overshooting, and what they assumed other people could see.
- **Location products.** Review each release of routes, rankings, and recaps with the privacy team.
  Include sparse regions, repeated visits, and screenshots in that review. Put safety above a rank
  when choosing where to publish courses and when to display live prompts.
- **Games.** An asynchronous time trial can make an authored course reusable. Check whether
  times are comparable across control schemes, difficulty modifiers, and versions of the course.
- **Boundary.** Ranking people against a common benchmark depends on a fair comparison and
  voluntary participation. It transfers poorly to mandatory work or heterogeneous fitness goals.

## Sources

- Strava, *About Us*. Origin and audience, consulted December 2026. [Company history](https://www.strava.com/about?hl=en-GB)
- Strava Support, *What's a Segment?* Segment matching and crowns, as of December 2026. [Help center](https://support.strava.com/en-us/articles/15402042-what-s-a-segment?mobile_site=true)
- Strava Support, *What Is Kudos?* Social acknowledgment, as of December 2026. [Help center](https://support.strava.com/en-us/articles/15402054-what-is-kudos)
- Strava Support, *Strava Challenges*. Goals and eligibility, as of December 2026. [Help center](https://support.strava.com/en-us/articles/15401916-strava-challenges)
- Strava Support, *How Do I View My Year in Sport?* Personal recap rules for 2026. [Help center](https://support.strava.com/en-us/articles/15401959-how-do-i-view-my-year-in-sport)
- Strava, *Year in Sport Trend Report* announcement (2026). Company report, scope, and methods. [Press release](https://press.strava.com/en-gb/articles/fads-out-future-proofing-in-stravas-13th-year-in-sport-trend-report-reveals-strength-training-is-booming-as-gen-z-focuses-on-long-term-health)
- Australian Department of Defence, FOI 277/17/18 (2018). Contemporary records on the Strava heatmap. [Release](https://www.defence.gov.au/sites/default/files/foi/277_1718_Documents.pdf#page=8)
- US Department of Defense Inspector General, *The DoD's Use of Mobile Applications* (2023). Exposure and historical policy response. [Advisory](https://media.defense.gov/2023/Mar/30/2003190058/-1/-1/1/REVISED_DODIG-2023-041.PDF#page=16)
- Strava Support, *How Do I Flag a Segment as Hazardous?* Leaderboard rules, as of December 2026. [Help center](https://support.strava.com/en-us/articles/15402025-how-do-i-flag-a-segment-as-hazardous-on-strava)
- Strava Support, *How Do Live Segments Work?* Downhill sync restriction and subscription differences, as of December 2026. [Help center](https://support.strava.com/en-us/articles/15402065-how-do-live-segments-work-on-strava)
