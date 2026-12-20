# FAQ

## Using it

### The skills do not appear when I type `/`

The skills live in this repository's `.claude/skills/`, so Claude Code sees them only when it runs in this folder.

**Solution:** `cd` into the repository and start `claude` there. To work on a product in another folder, pass its path
to the skill.

### Can I use it on my own app or game without sharing its details?

Yes. The skills write to `workspace/`, and git ignores everything there except its README.

**Solution:** keep the default output folder. Use `--out PATH` only to write into your product's own repository.
Before you contribute back, run `git status` and check that nothing from `workspace/` is staged.

### The answer is in English but I asked in Italian

The files are in English, but Claude should answer in your language.

**Solution:** say "answer in Italian" once. The skills write their result files in the language you write in, unless
you ask otherwise.

### It asked me five questions before doing anything

The skills ask only what changes the design: the objective, the users, the constraints. A design built on wrong
guesses costs more than the questions.

**Solution:** answer what you know and say "go on with assumptions" for the rest. Every assumption is listed in the
result, so you can correct it later.

### It refused a mechanic I asked for

A mechanic that fails the ethics gate (for example a paid random reward aimed at minors, or a streak that punishes a
missed day with lost progress) is dropped or redesigned, not shipped with a warning.

**Solution:** read the reason in the result. It links the file in `topics/ethics/` that explains the problem, and
usually proposes a version that keeps the motivation without the harm.

### It told me not to add badges at all

For many behaviors the missing piece is ability (the action is too hard) or the prompt (nothing reminds the user at
the right moment), not motivation. A reward does not fix either.

**Solution:** look at the B=MAP diagnosis in the brief. Fix ability or the prompt first, measure, then decide whether a
reward is still needed.

## Trusting it

### How current is the legal information?

Each file has a review date, and legal statements say "as of" that date. Laws on loot boxes, minors and dark patterns
change often.

**Solution:** check the date in the file header. For a launch, confirm with a lawyer in each market: this knowledge
base is design guidance, not legal advice.

### Where do the numbers come from?

From the sources listed at the end of each file, opened when the file was written. Claims that could not be checked
are marked "(unverified)" or were left out.

**Solution:** follow the link in the Sources section. If a number is wrong or a link is dead, open an issue with the
correct source.

### Are the frameworks scientifically proven?

Not equally. Self-Determination Theory and reinforcement research have decades of studies; Octalysis and HEXAD are
practitioner frameworks with limited validation; many industry claims have none.

**Solution:** each topic file has an "Evidence and limits" section, and `/game-design` gives the evidence strength
with every answer. The summary is in `topics/psychology/06-gamification-evidence.md`.

### Does it copy existing games?

No. Case studies describe what a game or app did and what transfers; the concept procedure borrows mechanics and
patterns and says where they come from. It does not recreate a specific game's name, characters, art or levels.

## Contributing

### I found an error

**Solution:** open an issue with the file, the wrong statement and the source that corrects it, or send a pull request
that follows the [authoring guide](authoring-guide.md). See [CONTRIBUTING.md](../CONTRIBUTING.md).

### Can I add a topic, a genre or a case study?

Yes, if it has primary sources and fits the file map.

**Solution:** open an issue first with the proposed file name and three sources, so two people do not write the same
file. Then follow [Maintaining the knowledge base](developers/maintaining.md).
