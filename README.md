# Knowledge Vault

Technical books turned into interactive lessons, and companies' financial reports turned into metric pages. For each book there is one folder with faithful chapter notes (page-referenced, with the book's own figures and diagrams), a slide-by-slide lesson generated from each note, hand-built simulations of the mechanisms the book describes, and small experiments you can run. Plain Markdown, dependency-free HTML and standard-library Python — nothing to install, works offline from disk.

**Start here: open [`index.html`](index.html) in a browser.**

## Books

| Book | Authors |
|---|---|
| [Designing Data-Intensive Applications, 2nd Edition](content/books/designing-data-intensive-applications/README.md) | Martin Kleppmann, Chris Riccomini |
| [Data Engineering Design Patterns](content/books/data-engineering-design-patterns/README.md) | Bartosz Konieczny |
| [Data-Oriented Programming](content/books/data-oriented-programming/README.md) | Yehonathan Sharvit |
| [The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling, 3rd Edition](content/books/the-data-warehouse-toolkit/README.md) | Ralph Kimball, Margy Ross |
| [Database Internals](content/books/database-internals/README.md) | Alex Petrov |
| [Think Distributed Systems](content/books/think-distributed-systems/README.md) | Dominik Tornow |
| [The Pragmatic Programmer](content/books/the-pragmatic-programmer/README.md) | David Thomas, Andrew Hunt |
| [A Philosophy of Software Design, 2nd Edition](content/books/a-philosophy-of-software-design/README.md) | John Ousterhout |
| [The Manager's Path](content/books/the-managers-path/README.md) | Camille Fournier |
| [Engineering Leadership: The Hard Parts](content/books/engineering-leadership-the-hard-parts/README.md) | Juan Pablo Buriticá, James Turnbull |
| [Machine Learning Platform Engineering](content/books/machine-learning-platform-engineering/README.md) | Benjamin Tan Wei Hao, Shanoop Padmanabhan, Varun Mallya |
| [Lean Analytics](content/books/lean-analytics/README.md) | Alistair Croll, Benjamin Yoskovitz |

## Articles

Post series rather than books, in `content/articles/` (`kind: articles` in the front matter); the library page lists them in their own group.

| Series | Author |
|---|---|
| [Paul Levchuk on Medium](content/articles/paul-levchuk-medium-posts/README.md) | Paul Levchuk |

## Reports

Annual reports and results decks, one Persian page per company with its metric tree, every figure with its page, charts and definition traps, and a sector page that sets the companies' definitions side by side: [neobanks](content/reports/neobanks/README.md) (Chime, Monzo, Nubank, Revolut, Starling, Wise).

## Layout

```text
index.html                    library page (generated)
concepts.html                 ideas the books share and where they differ (generated)
review.html                   five questions mixed from different books (generated)
practice/problems/            work problems answered from several books
practice/lab/                 a broken warehouse to repair, with checks
practice/reference-stack.md   the generic data platform the examples use
content/                      everything the vault teaches, one folder per kind
content/concepts.md           the notes behind concepts.html
content/books/<book>/
  README.md                   metadata, chapter list and map, key concepts
  index.html                  book hub (generated)
  cover.jpg                   cover, rendered from the PDF
  book.pdf                    source PDF for fact-checking (gitignored)
  chapters/NN-*.md            chapter notes — the source of truth
  chapters/NN-*.html          interactive lesson for each note (generated)
  figures/NN-MM.png           the book's own figures, cropped from the PDF (figures.tsv records each crop)
  widgets/NN-*.html           simulations, embedded in the lessons
  lab/NN-*/                   runnable experiments with expected output
content/articles/<series>/    a web post series, laid out like a book (posts in chapters/)
content/reports/<sector>/
  README.md                   sector hub: shared metric tree, definitions and comparisons side by side
  <company>/README.md         company page (Persian): metric tree, definitions, traps
  <company>/<period>/         one report: its page, metrics.tsv and series.tsv, figures, sources (PDFs gitignored)
assets/                       shared design kit (kit.css/js), site styles, vendored Mermaid
scripts/                      build.py · reports.py · validate.py · pdf.py
.claude/skills/               playbooks for recurring work (add a book, write a chapter, …)
```

## Working on the vault

```sh
python3 scripts/build.py       # regenerate the HTML from the Markdown
python3 scripts/validate.py    # links, front matter, structure, stale pages
python3 -m http.server 8765    # optional: browse at http://localhost:8765
```

Rules and workflows are in [`AGENTS.md`](AGENTS.md) — for people and AI agents alike. Commit messages use `area: summary`, e.g. `ddia: ch8 notes`, `ddia: fencing widget`, `site: lesson navigation`.
