---
name: add-book
description: Onboard a new book into the vault from its PDF or publisher catalog — verified metadata, the book's own nested table of contents with printed page numbers, one chapter note per chapter, and a generated hub page. Use when the user adds or uploads a new book.
---

# Add a book

Everything about a book lives in `content/books/<slug>/`. A web post series is onboarded the same way into `content/articles/<slug>/`, with `kind: articles` in its front matter and each post's own section headings in place of page numbers. This skill creates that folder with verified structure only; chapter content comes later via the `write-chapter` skill.

## Steps

1. **Find the source and the page offset.** Prefer the book itself: copy the PDF to `content/books/<slug>/book.pdf` (ignored by git via `content/books/*/*.pdf`). Open any numbered page and note *PDF page − printed page*; that is the `--offset`. Render the cover for the hub page (committed, small):

   ```sh
   pdftoppm -f 1 -l 1 -jpeg -jpegopt quality=85 -scale-to-x 480 -scale-to-y -1 content/books/<slug>/book.pdf content/books/<slug>/cover && mv content/books/<slug>/cover-*.jpg content/books/<slug>/cover.jpg
   ```

2. **Extract the outline and text** (poppler required):

   ```sh
   python3 scripts/pdf.py outline content/books/<slug>/book.pdf --offset N   # nested TOC from the PDF's bookmarks, printed pages
   python3 scripts/pdf.py text content/books/<slug>/book.pdf /tmp/book.txt   # for fact-checking later
   ```

   `python3 scripts/pdf.py figures content/books/<slug> --offset N` lists the figure captions; chapters pick from them later (`add-figures`).

   No bookmarks? Transcribe the printed contents pages instead and say so in *Source*. Never use another edition's TOC or memory.

   **An EPUB instead of a PDF:** copy it to `content/books/<slug>/book.epub` and run `python3 scripts/pdf.py epub content/books/<slug>/book.epub /tmp/book.txt`. It prints the nested outline with printed pages (from the EPUB's print page map) and writes the text with printed page N as chunk N, so the offset is 1. It lists the page runs the map folds together; record them in *Source*, and cite such text with the whole run. Copy figures with `pdf.py figure content/books/<slug> 4.1 --image OEBPS/… --page N` (N = printed page + 1; the `[image …]` marks in the text give the path). The cover is the EPUB's own cover image. If `epub` finds no page map, the book has no printed pages to cite.
3. **Create `content/books/<slug>/README.md`** from [`book.md`](book.md). Slug: full title in kebab-case, no edition unless two editions coexist. Fill only keys you verified; `short_title` is the name used in breadcrumbs; `topic` puts the book on a library shelf (the keys of `TOPICS` in `scripts/build.py`; pick the shelf a reader would look on, and add a shelf there only when none fits). One *Chapters* row per chapter (number, linked title, printed pages). The chapter map is the book's own structure (parts, if any); any grouping of your own must be labelled as such. For a book read in Persian, add `lang: fa` and write the README in Persian as [`persian.md`](../write-chapter/persian.md) describes; the hub page then follows.
4. **Create one note per chapter** at `chapters/NN-title-slug.md` from the `write-chapter` skill's [template](../write-chapter/chapter.md): front matter, navigation line, and the verified outline pasted from step 2. Other sections are added when the chapter is written — never as empty placeholders.
5. **Write the framework once the chapters are written.** Every book gets a `framework.md`: the vault's whole-to-part reading in five levels (map, principles, decision guide, stack, chapter map). Shape and rules: [`framework.md`](framework.md).
6. **Register the book** with a row in the root `README.md` *Books* table (linked title, authors).
7. **Build and validate:**

   ```sh
   python3 scripts/build.py && python3 scripts/validate.py
   ```

## Done when

- Every chapter title and section heading matches the source exactly; pages are printed pages.
- `toc_source`, `toc_verified` and the *Source* section state what was checked and what wasn't, plus the page offset.
- Once the chapters are written, `framework.md` exists in the standard shape and every lesson's last slide links it.
- `index.html` lists the book; the validator passes.
