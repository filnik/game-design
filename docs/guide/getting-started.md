# Getting started

## Install

You need [Claude Code](https://code.claude.com/docs) and git.

```sh
git clone https://github.com/filnik/game-design.git
cd game-design
claude
```

The skills are local to this repository: they appear only when Claude Code runs in this folder. To work on a product
that lives elsewhere, stay here and pass its path.

## The first question

Ask in plain words, in any language. Claude answers in your language; the files are in English.

```text
/game-design what is the difference between a core loop and a compulsion loop?
```

Claude opens the [decision matrix](../../synthesis/decision-matrix.md), reads the files it points to, and answers with
the evidence strength and the files it read. You can also skip the slash command and just ask: the skill's
description tells Claude when to use it.

## The first design

For an app:

```text
/gamify ../my-habit-app
```

For a game:

```text
/game-concept a cozy fishing game where every lake has a story, PC, two-person team, premium
```

Both skills start by reading what you gave them, then ask at most five questions about what they cannot infer: the
objective, the users, the constraints. Answer them, or say "go on with assumptions": the assumptions are listed in
the result.

## Where results go

To `workspace/<product-slug>/` in this repository. Git ignores everything in `workspace/` except its README, so a
brief about your unreleased product never ends up in a commit. To write into the product's own repository instead,
say so, or pass `--out PATH`.

## Next

- [The skills in depth](skills.md)
- [Reading the knowledge base without the skills](reading-the-knowledge-base.md)
