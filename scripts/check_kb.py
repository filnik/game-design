#!/usr/bin/env python3
"""Check the knowledge base: template sections, review date, relative links, quotation length.

Run from the repository root:  python3 scripts/check_kb.py
Exit code 1 when a problem is found. Standard library only.
"""
import glob
import os
import re
import sys

TOPIC_SECTIONS = ["The idea", "How to apply it", "Worked example", "Evidence and limits",
                  "Common mistakes", "When not to use it", "Related", "Sources"]
CASE_SECTIONS = ["Snapshot", "Design moves", "What worked", "What backfired or drew criticism",
                 "Lessons to transfer", "Sources"]
VIRAL_GAME_SECTIONS = ["Snapshot", "Timeline", "How it spread", "Design moves", "What worked",
                       "What backfired or drew criticism", "Lessons to transfer", "Sources"]
VIRAL_EXPERT_SECTIONS = ["Who they are", "What they advise", "How to apply it", "Evidence and limits",
                         "Where others disagree", "Related", "Sources"]
MONEY_GAME_SECTIONS = ["Snapshot", "Timeline", "How it earns|How they earn|How they earned", "Design moves",
                       "What worked", "What backfired or drew criticism", "Effect on spread",
                       "Lessons to transfer", "Sources"]
MONEY_EXPERT_SECTIONS = ["Who they are", "What they advise|What the research says", "How to apply it",
                         "Evidence and limits", "Where others disagree", "Related", "Sources"]
# Path prefix → required sections, with "|" between accepted headings. A file that matches no prefix needs only the review date.
TEMPLATES = [("topics/", TOPIC_SECTIONS), ("gallery/", CASE_SECTIONS),
             ("viral-games/games/", VIRAL_GAME_SECTIONS), ("viral-games/experts/", VIRAL_EXPERT_SECTIONS),
             ("game-monetization/games/", MONEY_GAME_SECTIONS),
             ("game-monetization/experts/", MONEY_EXPERT_SECTIONS)]
CONTENT_FOLDERS = ["topics", "gallery", "viral-games", "game-monetization"]
LINK = re.compile(r"\]\(([^)\s#]+)(#[^)]*)?\)")
QUOTE = re.compile(r"“([^”]+)”|\"([^\"]{20,})\"")
MAX_QUOTE_WORDS = 25


def sections(text):
    return [line[3:].strip() for line in text.splitlines() if line.startswith("## ")]


def check_template(path, text, problems):
    if path.endswith("resource-index.md"):
        return
    expected = next((names for prefix, names in TEMPLATES if path.startswith(prefix)), [])
    found = sections(text)
    missing = [s for s in expected if not any(name in found for name in s.split("|"))]
    if missing:
        problems.append(f"{path}: missing sections: {', '.join(missing)}")
    if "**Reviewed:**" not in "\n".join(text.splitlines()[:5]):
        problems.append(f"{path}: no '**Reviewed:**' date in the header")


def check_links(path, text, problems):
    for match in LINK.finditer(text):
        target = match.group(1)
        if re.match(r"^[a-z]+:", target):
            continue
        resolved = os.path.normpath(os.path.join(os.path.dirname(path), target))
        if not os.path.exists(resolved):
            problems.append(f"{path}: broken link {target}")


def check_quotes(path, text, problems):
    for match in QUOTE.finditer(text):
        quote = match.group(1) or match.group(2)
        if len(quote.split()) > MAX_QUOTE_WORDS:
            problems.append(f"{path}: quotation over {MAX_QUOTE_WORDS} words: {quote[:50]}...")


def main():
    problems = []
    content = [p for folder in CONTENT_FOLDERS for p in glob.glob(f"{folder}/**/*.md", recursive=True)]
    # glob skips hidden folders, so the local skills are added by name.
    every_md = [p for p in glob.glob("**/*.md", recursive=True) if not p.startswith("workspace/")]
    every_md += glob.glob(".claude/skills/**/*.md", recursive=True)
    for path in sorted(every_md):
        with open(path, encoding="utf-8") as handle:
            text = handle.read()
        check_links(path, text, problems)
        if path in content:
            check_template(path, text, problems)
            check_quotes(path, text, problems)
    for problem in problems:
        print(problem)
    print(f"{len(every_md)} files checked, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
