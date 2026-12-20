# Design documents

**Reviewed:** 2026-12-20 · **Applies to:** games · **Level:** practice

> A design document records decisions that people need to understand, build, and verify a game.
> Use separate artifacts when the reader and the decision differ. Keep design specifications close to the work
> that changes them, and plan a playable test for promises that prose cannot validate.

## The idea

A **game design document** (GDD) describes the intended player experience, rules, content, and relevant
constraints. Tim Ryan's *The Anatomy of a Design Document* (1999) identifies different purposes for design
documentation, starting with the concept and proposal and proceeding to specifications. Ryan also describes
the problem of documents that are ignored or fail to answer their team's questions. His proposed structure
is a starting point for choosing what people need to know.

In *One-Page Designs* (GDC 2010), Stone Librande shows compact visual design artifacts. A map, annotated
screen, or diagram can convey how pieces relate and give collaborators an accessible reference. A one-page
design can cover a single system, a level, or a broad structure. Its best unit of work is a decision or
cluster of related rules that the reader can absorb together.

Mark Cerny's **Method**, presented at D.I.C.E. in 2002 and discussed with Michael John in *Myth vs. Method*
(2002), calls for exploratory preproduction with a playable result that demonstrates the key experience at
a convincing quality. The playable work also informs estimates for production. A modern vertical-slice plan
can use that logic to test both the player experience and the team's ability to build it repeatedly.

## How to apply it

### Match the artifact to the reader

| Artifact | Reader and decision | Content |
| --- | --- | --- |
| Concept document | Team or partner deciding whether to explore the idea. | Player fantasy, audience and platform, core action and loop, pillars, distinctive proposition, explicit scope, key uncertainties. |
| Pitch deck | A prospective partner deciding whether to pursue a conversation or fund a defined milestone. | Playable evidence where available, audience and comparables with a clear basis, team, production plan, and a specific ask. |
| System one-pager | Designer, developer, artist, or tester making or reviewing a particular feature. | Player goal, flow of actions and state changes, annotated visual, key interactions and exceptions, linked detail where needed. |
| Living design reference | People building or changing interconnected systems over time. | Current rules, data sources, examples, ownership, cross-links, open questions, and criteria to verify changes. |
| Vertical-slice plan | Team or partner deciding whether the game and production approach are ready for a larger commitment. | Representative journey, included quality and device targets, hardest dependency, assets and toolchain needed, playtest plan, production observations, and exit criteria. |

### Write the smallest specification someone else can use

1. **Name the reader and their decision.** Identify the question they need to answer, the dependency
   that could surprise them, and the place where they will find the specification during work.
2. **State the player goal and system rules.** For a mechanic, give its start state, legal input,
   validation, resolution, next state, and visible feedback. Cover the material cases such as ties,
   invalid input, interruption, retries, save and resume, and interactions with existing rules where relevant.
3. **Include a representative example.** Show an annotated screen, a state transition, a level sketch,
   or a worked turn. Identify which details are decided and which are placeholders. If the example conflicts
   with the text, settle the underlying rule and revise both.
4. **Identify the source of truth.** Link to the data or implementation that owns values and keep the
   design reference focused on their purpose and interactions. Assign a maintainer. Record the status,
   date, and conditions of unresolved decisions. Link accepted changes to the related work so the docs
   and build can move together.
5. **Add acceptance criteria.** Describe observable outcomes and failure behavior for each critical rule.
   Link a prototype or test result when relevant. Read the spec as if implementing it without the author
   present. Ask a teammate to explain the expected outcome of an edge case.

A wiki can handle many connected decisions through linked pages. A version-controlled Markdown folder can
serve the same purpose. In either case, keep approved behavior and proposals identifiable, use stable page
names, and archive obsolete decisions with a pointer to their replacement. If the same rules appear in a
pitch or an old slide deck, link back to the maintained decision for current production use.

### Scope the slice

Choose a short experience with genuine entry, play, and resolution. Include the hardest representative
dependency, such as a touch interaction, a save path, or a content pipeline. Define the quality required
where it materially affects the test. Record how long content actually took to make and which risks remain.

Use testable exit criteria, such as whether players independently complete the loop and whether the team can
produce another encounter with the same workflow. Set the decision in advance. The slice can support a
commitment to production, another focused round of testing, a smaller project, or cancellation.

**Produce** a concept page, the current build and decision log, and short specs for systems that need coordination.
For a solo developer, this may fit in a single maintained document and a few linked sketches until one of
the systems warrants its own page.

## Worked example

**Hypothetical roguelite deckbuilder for PC and mobile.** The concept page states the fantasy of improvising
with an evolving deck and identifies visible enemy intent as a pillar. The combat one-pager depicts the
sequence from selecting a card through preview, commitment, resolution, and the next decision. Its linked
spec defines who owns simultaneous damage and status ordering, how illegal targets are signaled, and what
happens when a device pauses during resolution.

The slice plan asks whether a new player understands intent and whether the developer can build another
encounter using the same tooling. It runs from entry through a finished encounter and its reward, with a
touch-first preview and a real save-and-resume path. Card values live in a single data table. The decision log
links player observations and records when a changed targeting rule supersedes the earlier one. The pitch
uses the playable encounter to show the premise and names the milestone that outside help would fund.

## Evidence and limits

Ryan, Librande, Cerny, and John describe practitioner methods. Their publishing and team contexts differ.
A usable reference can reduce ambiguity around rules and responsibilities. A readable page cannot resolve an
untested player experience or forecast how fast every asset category will scale.

One-page diagrams trade depth for visibility. Detailed specifications become valuable when systems
interact, when details carry accessibility or persistence requirements, or when several people must make
compatible choices. A wiki can grow into a navigation problem without maintenance, and a polished slice can
overstate throughput if the team relied on throwaway work or hand-built exceptions.

## Common mistakes

- Writing every possible feature before testing the core loop.
- Keeping the same values in code, design tables, and slides with no authoritative source.
- Using a one-page design as the only description of complicated state and error handling.
- Mixing promises for partners with unapproved implementation ideas.
- Declaring a slice successful because it looked representative while leaving the expensive pipeline untested.

## When not to use it

- Skip a long initial GDD during discovery if a concept page and playable experiment answer the immediate questions.
- Skip a pitch deck when the audience only needs the working design and has no funding or approval decision.
- Keep the documentation with the build while its readers can find and maintain the decisions there.

## Related

- [Pillars and player fantasy](../foundations/08-pillars-and-player-fantasy.md) for the concept's decision criteria.
- [Prototyping and scope](08-prototyping-and-scope.md) for prototype and slice exit decisions.
- [Core loops](../systems/01-core-loops.md) for describing the repeatable player experience.
- [Playtesting and metrics](06-playtesting-and-metrics.md) for documenting evidence behind revisions.

## Sources

- Tim Ryan, [*The Anatomy of a Design Document, Part 1: Documentation Guidelines for the Game Concept and Proposal*](https://www.gamedeveloper.com/design/the-anatomy-of-a-design-document-part-1-documentation-guidelines-for-the-game-concept-and-proposal) (Gamasutra, 1999) — the purpose, common failures, and stages of game-design documentation.
- Tim Ryan, [*The Anatomy of a Design Document, Part 2: Documentation Guidelines for the Functional and Technical Specifications*](https://wou.edu/las/cs/csclasses/cs125/tutorials/GameDesign.pdf#page=1) (Gamasutra, 1999, copy hosted by Western Oregon University) — the functional specification and the technical implementation plan.
- Stone Librande, [*One-Page Designs*](https://gdcvault.com/play/1012785/One-Page) (GDC, 2010) — visual specifications that convey design relationships on a single page.
- Mark Cerny, [*Planning, Scheduling and Other Bad Habits of Game Development*](https://www.youtube.com/watch?v=QOAW9ioWAvE) (D.I.C.E. Summit, 2002) — Cerny's presentation of the Method.
- Mark Cerny and Michael John, [*Myth vs. Method*](https://media.gdcvault.com/GD_Mag_Archives/GDM_June_2002.pdf#page=19) (*Game Developer*, 2002) — preproduction, the publishable first playable, and production risk.
