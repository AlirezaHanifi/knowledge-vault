---
name: add-report
description: Turn a company's annual report, results deck or earnings presentation into a Persian company page under content/reports/<sector>/<company>/ — every metric with its definition, page reference, formula check and chart, a metric tree from profit down, the product decisions behind the numbers, and the definition traps — and update the sector hub. Use when the user adds a financial report or asks to learn a company's metrics.
---

# Add a company report

A company has two layers. The **company page** says what each number means: the metric tree from profit down, the company's own definition of every node, and the definition traps; it changes only when a definition does. The **period page** says what the numbers were in one report: KPIs, the six health questions, one card per node with the figure, its printed page, its chart and the report's own figure, what moved it and what it says about health. No narrative, no slides, no quiz, no widgets. Both are Persian (`lang: fa`) and follow every rule in [`write-chapter/persian.md`](../write-chapter/persian.md).

The finished pages in `content/reports/neobanks/` are the reference: copy the shape of [`starling/README.md`](../../../reports/neobanks/starling/README.md) and [`starling/fy2025/README.md`](../../../reports/neobanks/starling/fy2025/README.md).

## 1. Source

```text
content/reports/<sector>/<company>/
  README.md                     company page: tree, definitions, traps; index.html is generated
  <period>/                     one folder per report: fy2025, 2026-q1, …
    README.md                   period page: KPIs, health, cards, charts, figures
    sources/<year>-<kind>.pdf   the report itself (gitignored)
    cover.jpg                   first page, rendered once
    metrics.tsv  series.tsv     every figure, with page and formula
    figures/NN-01.png           the report's own charts; figures/figures.tsv records each crop
```

A new report of a company already in the vault is a new period folder: copy the last period's README and data files, replace the figures, and update the company page only where a definition changed. The company page's tree always shows the latest period's values.

- Move the PDF into `sources/` and leave nothing in the repository root.
- **Only the company's own documents are sources:** the annual report, the results deck and the investor letter. A summary deck, a NotebookLM briefing or a press article is *derived*, so never cite it. If the user supplies one, check it against the report and list its errors in a section of the page, as Starling's page does.
- Find the page offset first. Printed page = PDF page − offset, and it differs between reports (Wise: 2; Starling: 0). Every `(p. N)` is the *printed* page, so open the page and read its footer before trusting a number.
- Extract the text with `pdftotext -layout` and read the KPI pages, the APM or non-GAAP reconciliation, the glossary and the notes to the accounts. The glossary decides every definition; the reconciliation decides every "adjusted" number.

## 2. Data files

`metrics.tsv` holds one figure per row, its columns separated by tabs; lines starting with `#` are comments:

| id | label | value | unit | page | formula | tol |
|---|---|---|---|---|---|---|
| revenue | درآمد | 1,211.9 | £m | 126, 133 |   |   |
| underlying_income | درآمد زیربنایی | 1,362.3 | £m | 31, 163 | `revenue + underlying_interest` | 0.15 |
| vpc_est | حجم سالانه‌ی هر مشتری فعال | 9,308 | £ | 29, 30 | `volume * 1000000 / (active * 1000)` | - |

- `formula` recomputes the value from other ids, and the build fails if the result differs by more than `tol`. Write a formula for every figure the report derives (totals, growth, ratios, margins). That is how misread digits get caught.
- Set `tol` to `-` for a **vault estimate**: the page shows it with ≈ and the text marks it «(برآورد vault)».
- Units come from `UNITS` in `scripts/reports.py`. Add a unit there rather than writing one in the label.
- Name prior periods `_24`, `_q3_25` and so on, so a `kpi` line can pair `id | prior_id`.

`series.tsv` holds groups of series that share periods. Each group opens with a header row:

| id | label | unit | page | formula | tol | FY2023 | FY2024 | FY2025 |
|---|---|---|---|---|---|---|---|---|
| volume_h | حجم فرامرزی | £bn | 29 |   |   | 104.5 | 118.5 | 145.2 |
| vpc_h | حجم هر مشتری | £k | 29, 30 | `volume_h / active_h` | - | 10.5 | 9.3 | 9.3 |

- Periods can be categories in Persian (regions, cost lines) for bar charts by category.
- `prev(id,1)` refers to the previous period.
- All series in one chart must come from the same group.
- A **waterfall** (a bridge from one total to another, such as revenue down to profit) is one series whose first and last periods are totals and whose other cells are the steps, negative for a cost. The build checks that every total equals the sum before it. Build one from the income statement wherever the report shows only a table: it is the vault's own chart, so say so in the paragraph under it.

Run `python3 scripts/reports.py content/reports/<sector>/<company>` until it prints `0 mismatches`.

## 3. The page

**Company page.** Front matter: `company`, `name`, `lang: fa`, `currency`, `ir_url` (the company's investor-relations page, opened and checked), `verified`, `lede`, `description`. Sections:

1. **Intro paragraph:** what the company earns from and the one thing that makes its numbers different.
2. **`## درخت متریک‌ها`:** a short paragraph naming the roots and the operators, then a ```` ```tree ```` fence with **every live metric** of the latest period (the build fails on one left out):

   ```text
   net_profit #سود-ناخالص
     + gross_profit
       + revenue #درآمد
         > revenue_growth
       − credit_loss
   "مشتری"
     ~ customers #مشتری
   ```

   Two spaces per level; then an operator, `+ − × ÷` for the arithmetic, `=` for the same figure another way, `>` for a ratio, growth or share built from the parent, `~` for a related figure with no formula; then a metric id or a `"quoted label"` for a group; then an optional `#anchor`, a heading slug on the period page (a unique prefix is enough; children inherit it). Each box shows the value, its change against the prior period and its page.
3. **Topical `##` sections with one `###` card per node:** **تعریف:** from the glossary or KPI notes, and **دام:** where the definition misleads.
4. **`## دام‌های تعریف`:** one bold-label list item per trap.

**Period page** (`<period>/README.md`). Front matter: `period` (`"FY2025"`, `"Q1'26"`), `period_end`, `prior` (the suffix of prior-period ids, `_24`), `lang: fa`, `pages` (the last printed page; the validator rejects page references past it), `source_title` (the report's own name) and `source_url` (the report on the company's own site: the PDF when its size matches the local copy, else the results page that lists it; open it before writing it, and leave it out if the site cannot be checked), `verified`, `cover`, `lede`, `lede_short`, `description`. Sections in this order:

1. **Intro paragraph:** the page offset, the fiscal year and what this report changed.
2. **`## در یک نگاه`:** a ```` ```kpi ```` block (`id | prior_id | down`), then `### شش پرسش سلامت` as a table with ▲ ◆ ▼ (Does it grow? Where does growth come from? How much does it depend on rates or credit? Unit price and cost? Operating leverage? Profit and cash?), a **سلامت:** paragraph, and `### تازه‌های این گزارش`.
3. **Topical `##` sections with one `###` card per node,** the same headings as the company page, so the tree's anchors land on them. A card uses the field labels it needs, in this order: **عدد:** **رابطه:** **روند:** **پشت عدد:** **سلامت:**, plus a chart where a series exists and the report's own figure where it has one. «سلامت» is the vault's reading. Open the profit section with the P&L waterfall.
4. **`## محصول و متریک`:** a table of product decisions × the branches they moved, each with its pages.
5. **`## پرسش‌های باز`:** what the report leaves out that you would need.
6. **`## منبع‌ها`:** a table of the source files, the report's name linked to `source_url`, then the line on `metrics.tsv` and `series.tsv`.

Add four or five `> **In practice:**` callouts, each with `**Your turn:**` and `*Answer:*`. Write them for a generic data team, and never name an employer, a partner or an internal system (the repository is public).

Charts (```` ```chart ```` with `type: bar|stack|line|waterfall`, `series:` and `title:`; a waterfall may add `totals:` naming middle columns that are subtotals):

- Keep grouped bars to two series with few categories.
- When labels collide, split the chart: for example, levels in one chart and growth in another.

**The report's own figures are part of the page.** Cohort curves, unit-economics bridges, market maps, staging matrices and service charts teach what a table can't, so go through every chart page of the deck or report and keep each one that shows something the page's series don't. Drop only true duplicates of a chart the page already draws. Place each in the card it explains: `![…](figures/NN-01.png)` with Persian alt text, then `*Figure N-1 (p. N): …*`, the printed page and what to look at. Every crop in `figures/figures.tsv` must be shown. Crop with the **PDF** page in `--page` (the label is the printed page):

```sh
python3 scripts/pdf.py figure content/reports/<sector>/<company>/<period> N-1 --page <pdf page> --box x,y,W,H --pdf content/reports/<sector>/<company>/<period>/sources/<file>.pdf
```

Render the page at low resolution first and measure the box on it; recrop until the panel titles and axes are inside and the body text is out.

## 4. Definition traps to check in every report

The sector hub ([`content/reports/neobanks/README.md`](../../../reports/neobanks/README.md)) sets these side by side, under a shared ```` ```tree ```` of quoted labels whose anchors are the hub's own headings. Answer each one for the new company, then add its row there.

The hub's comparison charts read `content/reports/<sector>/series.tsv`, where a cell `@company:metric` is that company's figure in its latest period (its page is on the period page). Where a company doesn't print a comparable figure, add a vault estimate to its `metrics.tsv` under `# --- Sector comparison` and put it in its tree. Under each chart, say that it is the vault's comparison and how the definitions and periods differ.

- **Active:**
  - Which event counts: a transaction, revenue, or any balance change?
  - Which window: a week, a month, the last month of the quarter, or a year?
  - Do system events such as interest count?
- **Customer vs account:** is the headline count open accounts, customers, or actives?
- **Revenue gross or net:**
  - Where does interest expense sit?
  - Where does fee expense sit?
  - Does interest count as revenue at all? It doesn't for Wise or Chime.
- **Gross profit:** is the credit loss above the line or below it?
- **Adjusted numbers:** what does each APM or non-GAAP figure take out, and by how much? Rebuild it from the reconciliation.
- **Denominators:**
  - average or period-end?
  - Is quarterly ×4 annualised?
  - Is ARPU on all customers or on actives?
- **Efficiency ratios:** which costs are left out of the numerator (growth, SBC, special items), and is the denominator revenue, net revenue or gross profit?
- **Cost to serve:** which cost lines are in and which are out (central staff, credit losses, fraud)?
- **Periods:**
  - restated prior year
  - 13-month years
  - constant currency next to reported currency
- **Two figures for one thing:** the same metric printed with different values on two pages. Record both and say which page.
- **Capital regime:** banking (CET1, LCR, MREL) or not (safeguarding, investment-firm rules). These can't be compared across regimes.

## 5. Check

```sh
python3 scripts/reports.py content/reports/<sector>/<company>/<period>
python3 scripts/build.py && python3 scripts/validate.py
python3 scripts/fa_terms.py
```

- **Anchors:** every `](#…)` in the README must match a heading slug. `build.slugify` drops `٪` and other symbols, so test the links.
- **Browser:**
  - Open the page and check that the console is clean.
  - Check that no two SVG `text` boxes overlap in any chart.
  - Check that `scrollWidth <= innerWidth` at desktop and at phone width.
  - Check dark mode.
- **Self-check:**
  - Reread every **رابطه:** and every growth figure against `metrics.tsv`.
  - Recompute every percentage you wrote in prose. Wrong growth rates and multiples are the usual errors.
- Update the sector hub's tables for the new company, and the comparison rows.
