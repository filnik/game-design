# Maintaining the knowledge base

## Structure

| Path | What | Written by hand or generated |
|---|---|---|
| `CLAUDE.md` | Rules for agents and the file map | By hand; update the map with every new file |
| `AGENTS.md` | Pointer to `CLAUDE.md` for other agents | By hand |
| `synthesis/` | Domain maps, learning paths, decision matrix | By hand, from the topic files |
| `topics/` | One file per framework or system | By hand, on the topic template |
| `topics/resource-index.md` | Every file with its review date and source count, shared bibliography | Rebuilt after content changes |
| `gallery/` | Case studies of apps and games | By hand, on the case study template |
| `viral-games/` | How games spread: 15 cases, 13 experts, a synthesis, a playbook | By hand, on the viral games templates |
| `game-monetization/` | How games earn: 12 cases, 10 experts, a synthesis, a playbook, channels, spread and earn | By hand, on the game monetization templates |
| `playbook/` | Proportion matrix, procedures, checklists, templates | By hand |
| `.claude/skills/` | The three skills | By hand |
| `scripts/check_kb.py` | Structure, link and quotation checks | By hand |
| `.github/` | CI that runs `check_kb.py`, Dependabot for the action, issue forms | By hand |
| `workspace/` | Skill output on users' own products | Ignored by git |

## Adding a topic or a case study

1. Read the [authoring guide](../authoring-guide.md) and copy the right template.
2. Pick the folder and the next number. Use a short kebab-case name.
3. Write it with primary sources you have opened. Mark what you could not verify, or leave it out.
4. Link it from at least two existing files, and link at least two from it.
5. Add it to the file map in `CLAUDE.md`, to the competency map in the right synthesis file, to the decision matrix
   if it answers a new symptom, and to the resource index.
6. Run the check:

   ```sh
   python3 scripts/check_kb.py
   ```

## Adding a checklist item

GAM, GD, VG and MO numbers are stable: other files and past audits cite them. GAM and GD live in `playbook/`, VG in
`viral-games/02-playbook.md`, MO in `game-monetization/02-playbook.md`. Add new items at the end of their group with the next free number, and never renumber. A
retired item keeps its number with the word "Retired" and the reason.

## The review cycle

Every file has a `**Reviewed:**` date. Facts that change get "as of" that date. Review in this order:

1. `topics/ethics/03-loot-boxes-and-monetization-law.md` and `topics/ethics/04-minors-and-wellbeing.md`: every six
   months, and whenever a regulator acts. Check each legal status against the official source.
2. `gallery/`: yearly. Products change their mechanics; record what changed rather than rewriting history.
3. `viral-games/`: every six months for what ages quickly, that is store and social platform rules, wishlist ratios,
   player counts and prices; yearly for the rest. When a case changes, check the comparisons in
   `viral-games/01-how-games-spread.md` that use it.
4. `game-monetization/03-channels-fees-and-rules.md` ages fastest: fees, store and portal terms and consumer law.
   Review it every three months and before quoting a fee, and check the dates in its "What changes soon" table. Then
   redo the amounts copied from it in `game-monetization/02-playbook.md` and `04-spread-and-earn.md`. The rest of
   `game-monetization/`: prices and revenue every six months, the rest yearly; when a case changes, check
   `game-monetization/01-how-games-earn.md`.
5. Other topic files: yearly, or when a major new study or meta-analysis appears.

Update the review date only after checking the whole file, not after a one-line edit.

## Testing the skills

A skill is a description that decides when it fires, plus a procedure. Test both after any change:

- **Activation.** In a fresh session in this repository, try prompts that should fire each skill ("gamify my notes
  app", "ho un'idea per un gioco") and prompts that should not ("fix this CSS bug", "what is Octalysis" should fire
  `/game-design`, not `/gamify`).
- **Output.** Run each skill on one of the shared hypothetical products and check the result against its checklist:
  the kind of product on the first line, B=MAP before rewards, the ethics gate applied, sources from the files read.
- **Baseline.** Ask the same question without the skill. The skill should add proportion, evidence and ethics checks
  that the baseline misses; if it does not, the procedure needs work.
