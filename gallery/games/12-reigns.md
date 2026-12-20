# Reigns

**Reviewed:** 2026-12-20 · **Kind:** game · **Category:** mobile-first narrative strategy

> Reigns turns a monarch's reign into a series of short decisions whose consequences accumulate. The swipe
> keeps each interaction light while shared meters and recurring characters give the choices a longer life.

## Snapshot

Nerial developed the premium game and Devolver Digital published it. The Steam listing dates the PC edition
to 2016, and the App Store lists an iOS edition. François Alliot's 2016 development account describes the
touch-first swipe interface, which also works with desktop input. The game suits players who want short narrative interactions with strategic trade-offs.

## Design moves

**Commit a binary choice with a swipe.** A petitioner makes a short request. The player leans toward a response
and commits to it, then another card arrives. Keeping the input consistent gives each card room to introduce a
different political decision. The gesture needs a readable preview and a clear point of commitment.
See [UX and accessibility](../../topics/game-design/craft/05-ux-and-accessibility.md).

**Make balance matter more than accumulation.** The four dimensions described by Alliot in 2016 are the
church, the people, the military, and the treasury. A choice can help one and harm another. Hitting an
extreme can end the reign, so the state of the kingdom changes the value of the next answer.
See [interesting choices](../../topics/game-design/foundations/06-interesting-choices.md).

**Use state to select the next card.** Alliot describes mixing authored events with conditional availability
and probability. A decision can change which later situations are possible. The resulting narrative advances
through compact requests while retaining room for surprises. See
[narrative design](../../topics/game-design/craft/04-narrative-design.md).

**Keep successive reigns connected.** A reign ends, another monarch takes over, and the player brings
knowledge of the kingdom into another sequence. Goals and follow-up cards give the player reasons to try
different answers on a new reign. The reset keeps a defeat short and the broader story moving.

## What worked

In his 2016 developer essay, Alliot describes the first swipe prototype as briefly entertaining and explains
how giving decisions consequences across the meters made the interaction worth developing. His 2017 GDC talk
describes the team using the interface and tone as constraints while iterating on the writing. These are
practitioner accounts of the relationship between interface and narrative structure.

A short card makes it inexpensive to sample a consequence and try another reign. A story system can reuse the
interaction without repeating the same kind of compromise, as long as character context and state change the stakes.

## What backfired or drew criticism

Alliot's 2016 essay describes a practical writing problem in sustaining interest beyond the initial gesture.
A card can repeat or arrive out of a satisfying sequence. Test both a fresh game and one with many prior outcomes
so eligibility rules keep consequences coherent across reigns. Alliot's 2016 essay describes filtering out
cards incompatible with the current kingdom state before selecting the next one.

A visible shift in a meter can still feel arbitrary when a card's wording gives no reason for it. Decide which
consequences the player could infer from the fiction and preview the ones necessary for an informed choice.
A surprise outcome works best when the player can later reconstruct why it happened.

## Lessons to transfer

- **Games:** Write a request, two plausible commitments, and their immediate costs. Test the same request in
  two kingdom states to see whether it can produce a different informed decision.
- **Games:** Attach a consequence that carries into later content. Log which cards are eligible and which
  appear, then check whether a player can trace follow-ups to earlier decisions. See
  [playtesting and metrics](../../topics/game-design/craft/06-playtesting-and-metrics.md).
- **Apps:** Use binary input for reversible triage, such as sorting practice prompts into ready and review
  queues. Provide a visible label, a button alternative, and an easy way to undo a slip.
- **Transfer limit:** A swipe suits quick, compact choices. Expense approvals may need supporting documents,
  comments, and a decision to defer. Preserve those options before accepting an affirmative or negative answer.

## Sources

- Nerial and Devolver Digital, [Reigns Steam listing](https://store.steampowered.com/app/474750/Reigns/) (2016 release) — release, commercial model, and design premise.
- François Alliot, [Creating an adaptive narrative in Reigns](https://www.gamedeveloper.com/design/game-design-deep-dive-creating-an-adaptive-narrative-in-i-reigns-i-) (2016) — primary developer essay on gestures, meters, and card selection.
- François Alliot, [The Casual (but Regal) Swipe, GDC](https://www.gdcvault.com/play/1024278/The-Casual-%28but-Regal%29-Swipe) (2017) — designer talk on constraints and iteration.
- Devolver Digital, [Reigns App Store listing](https://apps.apple.com/us/app/reigns/id1114127463) (checked 2026) — iOS availability and mobile input.
