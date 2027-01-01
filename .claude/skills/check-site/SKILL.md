---
name: check-site
description: Rebuild and verify the vault before finishing any change — regenerate HTML, run the validator, re-run experiments, and check the affected lessons and widgets in a browser (console, phone width, dark mode, embedding). Use before saying a vault change is done.
---

# Check the site

## 1. Build and validate

```sh
python3 scripts/build.py      # regenerate lessons, hubs and the library page
python3 scripts/validate.py   # links, anchors, front matter, structure, stale HTML
```

Both must succeed. The validator fails if generated HTML is out of date, so never edit `chapters/*.html`, `content/books/*/index.html` or the root `index.html` by hand.

## 2. Experiments you touched

Run each from its folder and compare with its README's *Expected output*; they must match exactly.

## 3. Browser

Serve the repo (`python3 -m http.server 8765`, or the `vault` entry in `.claude/launch.json`) and open the affected pages. For each:

- **Console** is free of errors.
- **Lesson:** step through every slide with <kbd>→</kbd>; diagrams render; each embedded widget loads and sizes itself; quizzes mark answers; the last slide links to the next chapter.
- **Figures:** each loads, is legible at slide width, sits on its paper card in dark mode and opens full size on click.
- **Widget:** the page opens paused on step 1, and every step's caption matches the picture; play, the speed slider (0.5×–2×), the step dots, <kbd>←</kbd>/<kbd>→</kbd> and every drawer control work on the page itself and inside the lesson. Opening the drawer mid-tour stops playback, and the lesson's frame settles at one height (measure the iframe a few times over two seconds: it must not keep growing).
- **Automated pass:** `python3 scripts/check_widgets.py <widget path or book slug>` visits every tour step and works every drawer control at 1280 × 800, and reports exceptions, console errors, overlapping SVG labels and a scrolling picture (errors) and clipped text (warnings). It needs Playwright (`pip install playwright && python -m playwright install chromium`; add `--chrome` to use the installed Chrome instead) and `--shots DIR` saves a screenshot of each error. CI runs it on every widget. It does not replace looking at the screenshots below: it cannot tell a caption that disagrees with its picture.
- **Fit at 1280 × 800:** for every tour step, with the drawer closed and open, `.stage-scene` has no vertical or horizontal overflow (`scrollHeight <= clientHeight`), the bar under it is one row (≤ 45 px) and no labels overlap in a screenshot. A long table may scroll inside its own box; the scene may not.
- **Links between pages:** a changed cross-link opens the slide that holds the idea, and that slide lists the page under «کجا به کار می‌آید» or «همین ایده در کتاب‌های دیگر».
- **Phone width (375 px):** no horizontal page scroll; a widget shows its caption and step controls together; the lesson's *Contents* drawer opens and closes.
- **Dark mode:** toggle the theme; text, diagrams and embedded widgets follow it.
- **Offline:** pages load nothing from the network (`file://` works too).

## 4. Report

Say what was checked and what wasn't (e.g. a browser you didn't test), with any failures quoted.
