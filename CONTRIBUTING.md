**English** · [Português (Brasil)](CONTRIBUTING.pt-BR.md)

# Contributing

Thanks for helping keep this list accurate. Corrections, broken links,
new official sources and changes of license or update frequency are
welcome through [GitHub Issues](https://github.com/LucasFerrazSEO/dados-abertos-por-nicho/issues)
or a pull request.

## Inclusion criteria

A source enters the list only if all of this is true:

1. It is published by a **Brazilian official body**: a government body, a
   regulator, the judiciary, a public research institute or a body created
   by law. A private publisher enters only when the publication is public
   and free, and the row says so.
2. It can be **opened on the body's own website**, without payment and
   without a restrictive registration.
3. What it publishes, the update frequency and the license or terms come
   **from the source's own page**. When the page states no frequency or no
   license, the row says so.

Blog posts, news stories, agency sites and course material are not
accepted as the source of a row.

## How to suggest a change

Open an issue or a pull request with:

- the niche and the source;
- the link to the official page;
- what changed (new address, license, frequency, format, or the source
  was discontinued) and since when.

## Pull requests

1. Edit only `data/fontes.json`. The README tables and the CSV are
   generated.
2. Use a new kebab-case `id` for a new source. Existing ids do not
   change.
3. Write every text in all three languages (`pt`, `en`, `es`), with no
   `|` character.
4. Update `checked` with the date you opened the page.
5. Run `python scripts/build.py` and commit the files it changes.

## Rules for notes

- Say what the source publishes, with no opinion on its quality.
- Do not promise rankings, AI citation or any other result.
- No affiliate, agency or consultant links.
