---
name: add-experiment
description: Add a runnable, deterministic Python experiment (standard library only) that measures a claim from a book chapter, with its README and real expected output, and link it from the chapter. Use when a mechanism is best understood by running code and looking at numbers.
---

# Add a lab experiment

An experiment lives in `content/books/<slug>/lab/NN-slug/` (NN = the chapter): one script and a `README.md`. Choose an experiment over a widget when the insight is in numbers — counts, sizes, distributions, amplification — or when "the algorithm does X" is best proved by running it.

## Steps

1. **Script:** Python 3.10+, standard library only, no network, seeded randomness, writes nothing outside a temp directory. Print a compact, labelled report.
2. **README**, in this order (the book hub reads the title, the first paragraph and the first command under *Run*):
   - `# Title`, then one paragraph saying what it demonstrates.
   - `*Illustrates <Book>, “<Section>”, pp. a–b. The implementation is the vault’s own.*`
   - `## Run` with a `sh` code block: `python3 script.py`
   - `## Expected output` — pasted from a real run, never typed by hand.
   - `## What to look for` — 3–5 bullets tying numbers to the book's claims.
   - `## Related` — the chapter lesson (`../../chapters/NN-slug.md`) and any widget (`../../widgets/NN-slug.html`).
   - For a Persian book, the README is Persian (`## اجرا`, `## خروجی مورد انتظار`, `## به چه چیزی نگاه کنید`, `## پیوندها`) with a line saying the output stays English for the terminal; see [`write-chapter/persian.md`](../write-chapter/persian.md).
3. **Link it** from the chapter note's *Connections* as `**Run it:**` (the lesson shows the command automatically).
4. **Verify:** run it twice — the output must be identical and match the README — then `python3 scripts/build.py && python3 scripts/validate.py`.

## A coding exercise in a lab

When the mechanism fits in one or two functions of 5–25 lines, let the reader write it. `03-dedup-window` in Data Engineering Design Patterns is the model; the lab gets a *coding exercise* mark on the hub and in the lesson.

1. **`exercise.py`:** everything around the function is given, its docstring holds every rule the checks rely on, and the body raises `NotImplementedError`. Nothing in it gives the answer away.
2. **`check.py`:** 4–7 checks from the easiest to the classic mistake. A failure prints the symptom (input, what came out, what was expected), never the fix. `--solution` checks the answer it holds. Exit 0 only when all pass; an unwritten function gets a friendly line and exit 1.
3. **README:** a `## تمرین: …` section (`## Exercise: …` in English) with the command, the output before writing, how to reset with `git checkout`, and 2–3 hints in `<details>`, from a nudge to nearly the idea.
4. **Prove the checker:** run at least four plausible wrong implementations from a scratch folder, each must fail; then solve it from the docstring alone in a different style, which must pass. Commit the exercise unsolved: the validator fails otherwise.

SQL exercises follow `05-scd-three-steps` in The Data Warehouse Toolkit: a `steps/` folder for the reader, a `solution/` folder and one `run.py`, with less help at each step.

## Done when

- A fresh run matches *Expected output* exactly.
- Book numbers the script reproduces were checked with the `fact-check` skill.
