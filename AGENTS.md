# AGENTS.md — how this vault works

A knowledge vault turns technical books and article series into interactive lessons, and companies' financial reports into metric pages. All content lives under `content/`, one folder per kind: a book in `content/books/<slug>/`, an article series in `content/articles/<slug>/` (the same format as a book, with `kind: articles`), a company in `content/reports/<sector>/<company>/`; shared code lives in `assets/` and `scripts/`. This file is the single set of rules; the skills in `.claude/skills/` are the step-by-step workflows.

## Layout

| Path | Contents |
|---|---|
| `content/books/<slug>/`, `content/articles/<slug>/` | One source each; an article series has every file a book has, and `kind: articles` (the validator checks the folder matches) |
| `content/books/<slug>/README.md` | Front matter (metadata), *About*, chapter map, *Chapters* table, *Key concepts* glossary, optional *Companion resources* (outside talks, readings, courses), *Source* |
| `content/books/<slug>/book.pdf`, `cover.jpg` | Source PDF (gitignored, local only) and its cover image (committed) |
| `content/books/<slug>/chapters/NN-*.md` | Chapter notes — **the source of truth** |
| `content/books/<slug>/chapters/NN-*.html` | Lessons, generated from the notes |
| `content/books/<slug>/figures/NN-MM.png`, `figures.tsv` | The book's own figures, cropped from the PDF (Figure N-M → `NN-MM.png`); the TSV records each crop's PDF page and box so it can be re-rendered |
| `content/books/<slug>/widgets/NN-*.html` | Hand-built simulations (NN = chapter illustrated), embedded in lessons |
| `content/books/<slug>/lab/NN-*/` | Experiments: one script + README with expected output |
| `content/books/<slug>/framework.md` | Cross-chapter synthesis, one per book once its chapters are written: the vault's own whole-to-part framework (map → principles → decision guide → stack → chapter map, see [`add-book/framework.md`](.claude/skills/add-book/framework.md)), rendered to `framework.html` as a slide deck and linked from the hub and from each lesson's last slide |
| `content/books/<slug>/index.html`, `review.html` | Book hub, and a page that shows five of the book's quiz questions at random (nothing stored); both generated |
| `index.html`, `concepts.html`, `search-index.js` | Generated: the library, shelved by `topic` with the reports after; every book's *Key concepts* on one page, each idea once with each book's definition; the index behind the search dialog (`/` or Ctrl/⌘+K on every page) |
| `content/reports/<sector>/README.md`, `series.tsv` | Sector hub (Persian): the shared metric tree, each company's definitions side by side (active, revenue, gross profit, adjusted figures, efficiency, cost to serve, rate dependence) and the vault's comparison charts, whose `@company:metric` cells read each company's latest period |
| `content/reports/<sector>/<company>/README.md` | Company layer (Persian, `lang: fa`): a ```` ```tree ```` of every metric from profit down, the company's definition of each node, definition traps |
| `content/reports/<sector>/<company>/<period>/README.md` | Period layer, one folder per report (`fy2025`, `2026-q1`): KPI cards, six health questions, one card per metric with charts (bar, stack, line, waterfall) and the report's own figures, product decisions, open questions, sources |
| `content/reports/<sector>/<company>/<period>/metrics.tsv`, `series.tsv` | Every figure with its printed page and an optional formula the build recomputes; `tol` `-` marks a vault estimate |
| `content/reports/<sector>/<company>/<period>/sources/*.pdf`, `cover.jpg`, `figures/` | Report PDFs (gitignored), first-page cover, the report's own charts cropped with `pdf.py figure --pdf` (`figures.tsv` records each crop) |
| `content/concepts.md` | Ideas several books share: per `##` heading, a «کتاب‌ها:» line naming each book's *Key concepts* row (`short title «term»`, separated by «؛»), a paragraph on where their views differ, a **پرسش:** and its `*Answer:*`. Definitions stay in the books' READMEs; `concepts.html` joins the two |
| `review.html`, `review-data.js` | Generated: the mixed review, five questions drawn from different books, filterable by book and kind of question in the URL hash (nothing stored) |
| `practice/problems/*.md`, `practice/index.html` | Work problems (Persian, the vault's own): symptoms, what each book offers, how to choose, links to the chapters; front matter `title`, `description`, `order`. Pages and index are generated |
| `practice/lab/<name>/` | A lab that crosses books: `run.py` checks the reader's repair of broken models, `run.py --solution` must pass (the validator runs it), README in Persian with hints folded away |
| `practice/reference-stack.md` | The reference stack: a generic data-team platform that *In practice* callouts are written against |
| `assets/` | `kit.css`/`kit.js` (design tokens, controls, simulation helpers), `site.css`/`site.js` (lessons and hubs), `vendor/mermaid.min.js` |
| `scripts/` | `build.py` (Markdown → HTML), `reports.py` (report pages and their formula checks; `python3 scripts/reports.py content/reports/<sector>/<company>` prints them), `validate.py` (the gatekeeper; CI runs it), `pdf.py` (outline, text and page search in a source PDF), `fa_terms.py` + `fa_terms.tsv` (Persian checks: banned coined terms, Latin-first lines, stock openers; `--fix` rewrites terms), `check_widgets.py` (drives every widget's tour and drawer in a headless browser at 1280×800 and fails on errors, overlapping labels or a scrolling picture; needs Playwright, so CI runs it) |

## Skills

| Task | Skill |
|---|---|
| Onboard a new book, and write its framework | [`add-book`](.claude/skills/add-book/SKILL.md) |
| Write or improve a chapter note and its quiz | [`write-chapter`](.claude/skills/write-chapter/SKILL.md) |
| Verify claims and page numbers against the PDF | [`fact-check`](.claude/skills/fact-check/SKILL.md) |
| Show the book's own figures in a chapter | [`add-figures`](.claude/skills/add-figures/SKILL.md) |
| Build an interactive simulation | [`build-widget`](.claude/skills/build-widget/SKILL.md) |
| Add a runnable experiment | [`add-experiment`](.claude/skills/add-experiment/SKILL.md) |
| Tie a chapter to day-to-day data work | [`in-practice`](.claude/skills/in-practice/SKILL.md) |
| Turn a company's financial report into a metric page | [`add-report`](.claude/skills/add-report/SKILL.md) |
| Rebuild and verify before finishing | [`check-site`](.claude/skills/check-site/SKILL.md) |
| Study a chapter: explain it in chat, get it checked, solve a new scenario | [`study`](.claude/skills/study/SKILL.md) |

## Rules

1. **Never fabricate book content.** Titles, outlines, page numbers, examples, figures and quotations come from the source named in the book's front matter, and carry printed page references. If you can't verify something, leave it out. Quotations are rare, word-for-word and under ~15 words.
2. **Keep the author's content and the vault's apart.** In a chapter note, everything above *Beyond the book* restates the book; outside material and interpretation go below it or in a `> **Vault note:**` callout; links to everyday data work go in a `> **In practice:**` callout (with a `**Your turn:**` question and `*Answer:*`) written against `practice/reference-stack.md`, which stays generic — this repository is public, so no company, partner, internal system or private figure is named. Quiz questions, simulations and experiments are the vault's own and say so, with the pages they illustrate. Book figures are the author's content: each carries its label and printed page.
3. **Markdown is the source; HTML is generated.** Edit chapter notes and book READMEs, then run `scripts/build.py`. Never hand-edit generated pages (they start with a "Generated by" comment). Widgets are the only hand-written HTML. Figures are cropped with `scripts/pdf.py figure`, never edited by hand.
4. **One fact, one home.** Metadata lives in front matter; the chapter list lives in the book README's *Chapters* table; ideas that recur across chapters get one row in the book's *Key concepts* glossary, not separate files.
5. **Everything is connected.** Every widget is embedded in at least one chapter with a `> **Try it:**` line; every experiment is linked from a chapter's *Connections* as `**Run it:**`.
6. **Chapter notes keep a fixed shape** (the lesson generator depends on these headings): *Summary* → *Key takeaways* → *Section outline* → *Notes* (optional chapter introduction, then `###` per book section and `####` per subsection — each becomes a slide; show the book's own figure where it explains a mechanism better than words, and prefer tables and Mermaid diagrams to long prose) → *Trade-offs at a glance* → *Beyond the book* → *Connections* → *Check yourself* (each question's answer cites its pages, so the lesson can also show it at the end of the section it tests; wrong options are plausible and as long as the right one, no answer refers to an option by position, and at least one question sets a new situation). Template: [`chapter.md`](.claude/skills/write-chapter/chapter.md).
7. **Offline and dependency-free.** Pages use only `assets/` (classic scripts, no CDNs, no modules, no build tools beyond `scripts/build.py`); they must work from `file://`. Experiments use the Python standard library with seeded randomness.
8. **Accessible and themable.** Native labelled controls, `aria-live` logs for state changes, meaning never by colour alone, colours only from kit tokens (light and dark), reduced motion respected.
9. **Small and real.** No empty folders, stubs or placeholders; create a file with its first real content. Prefer extending an existing note, widget or kit helper over adding a new one.
10. **Reports are pages of figures, not lessons.** A company page (definitions, a tree of every metric, traps) and its period pages (one per report) have no slides, quiz or widgets, but they keep the report's own charts that teach, cohort curves first. Every figure sits in the period's `metrics.tsv` or `series.tsv` with its printed page; every figure the report derives carries a formula, and the build fails on a mismatch. A vault estimate has `tol` `-`, shows as ≈ and says «(برآورد vault)». Only the company's own documents are sources: summary decks, NotebookLM briefings and articles are not cited. A definition comes from the report's glossary or KPI notes, and where the company's meaning differs from another company's, the sector hub records it. Workflow: [`add-report`](.claude/skills/add-report/SKILL.md).
11. **Done means checked.** `python3 scripts/build.py && python3 scripts/validate.py` pass, and `scripts/check_widgets.py` for changed widgets or kit code; experiments match their README output; changed pages were opened in a browser with a clean console (see `check-site`).

## Names and vocabularies

- Slugs: lowercase `a–z`, `0–9`, hyphens. Book folder = full title, no edition unless two coexist. Chapter note = `NN-title-slug.md`.
- Book front matter: `title`, `edition`, `authors`, `publisher`, `year`, `toc_source`, `toc_verified` required; `topic` required; `short_title`, `published`, `pages`, `isbn_print`, `isbn_online`, `source_file`, `cover`, `lang`, `kind` optional. `topic` is the library shelf, one of the keys of `TOPICS` in `scripts/build.py` (`data-systems`, `data-engineering`, `analytics`, `software`, `leadership`); a new shelf is added there, not invented in front matter. `kind` is `book` (the default) or `articles` for a web post series; an article series is marked on its library card, and cites each post's own section headings instead of page numbers.
- Framework front matter (`framework.md`): `book`, `title` required; `lang` and `post_map` (the `##` heading of its chapter-map section, which lessons link to) optional. Everything in it is the vault's reading, so every claim links the chapters it rests on; its widgets are numbered `00-`.
- Report front matter: a company sets `ir_url`, a period `source_title` (the report's own name) and `source_url` (where the company publishes it), each opened and checked on the company's own site before it is written; if a site cannot be checked, leave the address out. The sector hub lists every original report, and the period's *Sources* table links the same address.
- Chapter front matter: `book` (= folder), `chapter` (= NN), `title` required; `pages` recommended; an `articles` post also sets `source_url`, the post's own address, which its lesson links to on the first and last slides.
- Lesson language: a chapter note may set `lang: fa` to be written in Persian, with `translated_title` for the chapter title (`title` stays the book's own). Its lesson is laid out right to left with Persian labels and the bundled Vazirmatn font (`assets/fonts/`). Everything a reader sees is Persian, including the `##` headings (the Persian names in `H2_ALIASES` in `scripts/build.py`), the book's section titles, outline items and *Try it*/*Run it* link titles, and prose numbers use Persian digits. English stays only for technical terms (written in English whenever practitioners say them in English: cloud, replica, leader, cache, process, concurrency, immutable — never a coined Persian equivalent, never both forms; `scripts/fa_terms.tsv` lists the banned calques and the validator enforces it), code, Mermaid diagrams in chapter notes, terminal output and the vault's inline markers (`**In practice:**`, `**Your turn:**`, `*Answer:*`, `**Try it:**`, `**Run it:**`, `*Figure N-M (p. X):*`) and page references `(p. N)`, which the validator reads; the lesson shows markers, page references and figure labels in Persian. No Persian line starts with a Latin word (it would render left to right on GitHub). A Persian book's widgets are Persian too (`<html lang="fa" dir="rtl">`; the kit supplies the font, control labels and Persian digits), and so are its lab READMEs, except the terminal output. Parentheses are kept for page references and real asides, not for glosses or examples. The book README of a Persian book sets `lang: fa` too: it is written in Persian with the Persian `##` names in `BOOK_H2_ALIASES` (`scripts/build.py`), and its hub page is Persian; only the book's title, the authors' names and the publisher stay English, and the reading-map diagram is Persian with every label opening with a Persian word. The full guide is [`write-chapter/persian.md`](.claude/skills/write-chapter/persian.md). Every other file in the repository stays English.
- No reading progress, status or reader history is tracked — not in files, not in the browser. Lessons always open at the slide in the URL (or the first).

## Why it is built this way

- **One `content/` folder per kind** (books, articles, reports) keeps sources apart from the code that renders them; a new kind of source gets its own folder there.
- **Per-book folders** keep a book's notes, lessons, simulations and experiments together; adding a book never touches another book's files.
- **Generated lessons** give a polished, interactive reading experience without duplicating content: the notes stay readable on GitHub and remain the only thing to maintain.
- **Concept notes were folded** into each book's glossary: they mostly repeated chapter material and needed constant cross-linking.
- **Simulations are separate pages** embedded by iframe, so each one also works on its own and can be reused by several lessons.
- **Report pages are whole-to-part, not chronological.** A company's reports are sources, not chapters. What a number means lives once on the company page; what it was lives on one period page per report, so a new report is a new period folder and the company page changes only when a definition does. Formulas in the data files catch misread digits; the sector hub keeps definitions comparable.
- **Mermaid is vendored** (one file in `assets/vendor/`) so diagrams render offline; GitHub renders the same diagrams natively.

## Source PDFs

Each book's PDF sits at `content/books/<slug>/book.pdf` and stays out of git (`.gitignore`: `content/books/*/*.pdf`, and the same for articles and report sources). With poppler installed, `scripts/pdf.py` prints the bookmark outline with printed page numbers, extracts the text, finds the printed pages on which phrases occur, lists figure captions and crops figures into `figures/` — see the `add-book`, `fact-check` and `add-figures` skills.

A book bought as an EPUB sits at `content/books/<slug>/book.epub` (also gitignored). If it carries the print edition's page map, `python3 scripts/pdf.py epub book.epub OUT.txt` prints the outline with printed pages and writes the text split at the printed page breaks (`find` then takes `--offset 1`), and `pdf.py figure … --image PATH --page N` copies a figure out of the EPUB uncropped. Without a page map, cite section headings as an article series does.
