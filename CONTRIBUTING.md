# Contributing

Corrections and new files are welcome. The knowledge base is only useful if what it says is true, so the bar is
sources, not opinions.

The project has one maintainer, who aims to answer issues and pull requests within 14 days. Security problems
(instructions hidden in a file or a skill, a committed secret) go through [SECURITY.md](SECURITY.md), not a public
issue.

## Reporting an error

Open a **Source correction** issue; the form asks for:

- the file and the statement that is wrong;
- what is correct, with a source you have opened (a paper, a book with the page, an official page, a regulator's
  document);
- for a legal statement, the jurisdiction and the date of the source.

## Changing or adding a file

1. For a new file, open a **New file proposal** issue first with the proposed path and three sources, so work is
   not duplicated.
2. Follow the [authoring guide](docs/authoring-guide.md): the template, English, plain language, sources you have
   opened, quotations of at most 25 words and at most three per file, no invented statistics.
3. Follow [Maintaining the knowledge base](docs/developers/maintaining.md) for the map, the synthesis and the index.
4. Run the check and fix what it reports (CI runs the same check on every pull request):

   ```sh
   python3 scripts/check_kb.py
   ```

5. Open a pull request that says what changed and why, with the sources.

## What is not accepted

- Claims without a source, or sources you have not read.
- Long passages copied or closely paraphrased from books and articles.
- Material about a private product: keep it in `workspace/`, which git ignores.
- Promotion of a product or a consultancy.

## License

By contributing you agree that your contribution is released under the [MIT License](LICENSE).
