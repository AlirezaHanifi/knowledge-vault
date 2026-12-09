#!/usr/bin/env python3
"""Company and period pages for the financial reports in `content/reports/<sector>/<company>/`.

A book is read chapter by chapter; a company's reports are not. Each company has two layers:
the company page says what every metric means, how the metrics fit together (the metric tree)
and where the definitions trap you; each period page (one per report) gives that report's
figures, charts, the report's own figures and what moved them, whole to parts.

    content/reports/<sector>/README.md                     the sector hub: shared tree, definitions side by side
    content/reports/<sector>/series.tsv                    cross-company series; a cell `@company:metric` is that
                                                   company's figure in its latest period
    content/reports/<sector>/<company>/README.md           the company layer (Persian): tree, definitions, traps
    content/reports/<sector>/<company>/<period>/README.md  one report (Persian): kpis, cards, charts, figures
    content/reports/<sector>/<company>/<period>/metrics.tsv  point figures, with page and an optional formula
    content/reports/<sector>/<company>/<period>/series.tsv   series for the charts, with per-period formula checks
    content/reports/<sector>/<company>/<period>/figures/     the report's own figures, cropped with scripts/pdf.py
    content/reports/<sector>/<company>/<period>/sources/     the report PDFs (gitignored)

Blocks a period README may use besides the vault's Markdown:

    ```kpi                 metric cards: `id | prior_id | down` (prior and `down` optional;
    revenue | revenue_ly   `down` means a fall is the good direction)
    ```

    ```chart               a chart from series.tsv. type: bar | stack | line | waterfall;
    type: stack            series: ids, in drawing order; from/to: a period range;
    series: a, b           title: the caption; unit: overrides the first series' unit.
    title: …               A waterfall has one series: totals first and last (and any named
    ```                    in `totals:`), signed steps between; the build checks each total.

The company README holds the metric tree under «درخت متریک‌ها» as a ```tree block: two spaces
per level, an operator (+ − × ÷ = > ~), a metric id or a "quoted label", and an optional
#anchor of the card that explains it. Every metric of every period must sit in the tree (an
earlier period's copy, `revenue_q1_25` beside `revenue`, is shown as the change instead).
Paragraphs that open with a field label («**تعریف:**», «**سلامت:**» …) are laid out as fields;
«سلامت» and «دام» are the vault's reading and are labelled so.

    python3 scripts/reports.py content/reports/neobanks/chime     # check the latest period's figures
"""
from __future__ import annotations

import ast
import csv
import re
import sys
from pathlib import Path

if "build" not in sys.modules:  # run as a script: share build.py's Markdown renderer
    sys.path.insert(0, str(Path(__file__).resolve().parent))
import build  # noqa: E402
from build import esc, inline, md, num, page, sections, slugify, split_front_matter  # noqa: E402

ROOT = build.ROOT
REPORTS = ROOT / "content" / "reports"


def up(folder: Path) -> str:
    """The relative path from a page's folder back to the vault root."""
    return "../" * len(folder.relative_to(ROOT).parts)

# ---------------------------------------------------------------- numbers

UNITS = {"$M": "میلیون دلار", "$B": "میلیارد دلار", "$": "دلار", "M": "میلیون", "k": "هزار",
         "£m": "میلیون پوند", "£bn": "میلیارد پوند", "£": "پوند", "%": "٪", "x": "×", "pp": "واحد درصد",
         "$bn": "میلیارد دلار", "$m": "میلیون دلار", "£tn": "تریلیون پوند", "£k": "هزار پوند",
         "€m": "میلیون یورو", "€bn": "میلیارد یورو", "€": "یورو",
         "R$m": "میلیون رئال", "R$bn": "میلیارد رئال", "R$": "رئال", "bp": "واحد پایه",
         "days": "روز", "quarters": "فصل", "years": "سال", "FTE": "نفر", "pt": "امتیاز",
         "p": "پنی", "count": "", "": ""}
FIELDS = {"تعریف": "def", "رابطه": "rel", "عدد": "num", "روند": "trend", "پشت عدد": "why",
          "سلامت": "health", "دام": "trap", "در داده‌ی شما": "data"}
VAULT_FIELDS = {"سلامت", "دام", "در داده‌ی شما"}
TREE_H2 = "درخت متریک‌ها"
SOURCES_H2 = "منبع‌ها"


def fa_number(x: float, places: int) -> str:
    """12345.6 → ۱۲٬۳۴۵٫۶ with a real minus sign."""
    s = f"{abs(x):,.{places}f}".replace(",", "٬").replace(".", "٫").translate(build.FA_DIGITS)
    return ("−" if x < 0 and round(abs(x), places) else "") + s


def decimals(text: str) -> int:
    text = text.strip()
    return len(text.split(".")[1]) if "." in text else 0


def page_ref(pages: str) -> str:
    """'12' → 'p. 12'; '17–18' or '12, 30' → 'pp. …'."""
    return ("pp. " if re.search(r"[–,-]", pages) else "p. ") + pages


def with_unit(value: str, unit: str) -> str:
    if unit == "%":
        return value + "٪"
    if unit == "x":
        return value + "×"
    u = UNITS.get(unit, unit)
    return f"{value} {u}".strip()


OPS = {ast.Add: lambda a, b: a + b, ast.Sub: lambda a, b: a - b,
       ast.Mult: lambda a, b: a * b, ast.Div: lambda a, b: a / b}


def evaluate(expr: str, env, prev=None) -> float:
    """+, -, *, / over numbers and ids; `prev(id, k)` is the value k periods earlier (series only)."""
    def ev(node):
        if isinstance(node, ast.Expression):
            return ev(node.body)
        if isinstance(node, ast.BinOp) and type(node.op) in OPS:
            return OPS[type(node.op)](ev(node.left), ev(node.right))
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
            return -ev(node.operand)
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return float(node.value)
        if isinstance(node, ast.Name):
            if node.id not in env:
                raise ValueError(f"unknown id '{node.id}'")
            v = env[node.id]
            if v is None:
                raise LookupError(node.id)
            return v
        if (isinstance(node, ast.Call) and getattr(node.func, "id", "") == "prev" and prev
                and len(node.args) == 2 and isinstance(node.args[0], ast.Name)):
            v = prev(node.args[0].id, int(ev(node.args[1])))
            if v is None:
                raise LookupError(node.args[0].id)
            return v
        raise ValueError(f"unsupported expression '{ast.unparse(node)}'")
    return ev(ast.parse(expr, mode="eval"))


# ---------------------------------------------------------------- metrics.tsv

M_COLUMNS = ["id", "label", "value", "unit", "page", "formula", "tol"]


def read_tsv(path: Path):
    with path.open(encoding="utf-8") as fh:
        for n, rec in enumerate(csv.reader(fh, delimiter="\t", quoting=csv.QUOTE_NONE), 1):
            if rec and rec[0].strip() and not rec[0].startswith("#"):
                yield n, [c.strip() for c in rec]


def load_metrics(path: Path) -> dict[str, dict]:
    """metrics.tsv: one point figure per row. `tol` '-' marks the vault's own estimate (shown with ≈).
    Raises ValueError on a malformed file; a formula that misses its value sets ok=False."""
    rows: dict[str, dict] = {}
    if not path.exists():
        return rows
    for n, rec in read_tsv(path):
        if rec[0] == "id":
            continue
        rec += [""] * (len(M_COLUMNS) - len(rec))
        r = dict(zip(M_COLUMNS, rec))
        if r["id"] in rows:
            raise ValueError(f"{path}:{n}: duplicate id '{r['id']}'")
        try:
            r["num"] = float(r["value"].replace(",", ""))
        except ValueError:
            raise ValueError(f"{path}:{n}: value '{r['value']}' is not a number")
        r.update(line=n, estimate=r["tol"] == "-", ok=True, computed=None)
        r["display"] = with_unit(fa_number(r["num"], decimals(r["value"])), r["unit"])
        rows[r["id"]] = r
    env = {k: r["num"] for k, r in rows.items()}
    for r in rows.values():
        if not r["formula"]:
            continue
        try:
            got = evaluate(r["formula"], env)
        except (ValueError, SyntaxError, ZeroDivisionError, LookupError) as e:
            raise ValueError(f"{path}:{r['line']}: {r['id']}: {e}")
        places = decimals(r["value"])
        tol = 0.5 * 10 ** -places if r["tol"] in ("", "-") else float(r["tol"])
        r["computed"] = got
        r["ok"] = r["estimate"] or abs(got - r["num"]) <= tol + 1e-9
    return rows


# ---------------------------------------------------------------- series.tsv

S_FIXED = ["id", "label", "unit", "page", "formula", "tol"]


def parse_cell(text: str):
    """'' → None; '757~767' → (757, 767), a guided range; else a float."""
    text = text.replace(",", "").strip()
    if not text:
        return None
    if "~" in text:
        lo, hi = text.split("~")
        return (float(lo), float(hi))
    return float(text)


def load_series(path: Path, resolve=None) -> dict[str, dict]:
    """series.tsv: a header row `id label unit page formula tol <period>…` and one row per series.
    A later header row starts a new group with its own periods (annual next to quarterly)."""
    out: dict[str, dict] = {}
    if not path.exists():
        return out
    periods: list[str] = []
    for n, rec in read_tsv(path):
        if rec[0] == "id":
            periods = rec[len(S_FIXED):]
            continue
        if not periods:
            raise ValueError(f"{path}:{n}: series row before a header row")
        rec += [""] * (len(S_FIXED) + len(periods) - len(rec))
        r = dict(zip(S_FIXED, rec[:len(S_FIXED)]))
        if r["id"] in out:
            raise ValueError(f"{path}:{n}: duplicate series '{r['id']}'")
        raw = rec[len(S_FIXED):len(S_FIXED) + len(periods)]
        r["refs"] = any(c.startswith("@") for c in raw)  # its pages are on the company pages
        if resolve:  # the sector's comparison: `@company:metric` is that company's printed figure
            try:
                raw = [resolve(c)["value"] if c.startswith("@") else c for c in raw]
            except ValueError as e:
                raise ValueError(f"{path}:{n}: {r['id']}: {e}")
        try:
            vals = [parse_cell(c) for c in raw]
        except ValueError:
            raise ValueError(f"{path}:{n}: {r['id']}: a value is not a number")
        r.update(line=n, periods=list(periods), raw=raw, values=vals,
                 places=max((decimals(c.split("~")[0]) for c in raw if c), default=0))
        out[r["id"]] = r
    return out


def check_series(series: dict[str, dict]) -> list[str]:
    """Each series formula, recomputed period by period from the other series of the same periods."""
    problems = []
    for s in series.values():
        if not s["formula"]:
            continue
        idx = {p: i for i, p in enumerate(s["periods"])}
        for i, p in enumerate(s["periods"]):
            v = s["values"][i]
            if v is None or isinstance(v, tuple):
                continue
            env = {}
            for k, o in series.items():
                j = {q: m for m, q in enumerate(o["periods"])}.get(p)
                val = o["values"][j] if j is not None else None
                env[k] = None if isinstance(val, tuple) else val

            def prev(k, lag, p=p):
                o = series.get(k)
                if not o or p not in o["periods"]:
                    return None
                j = o["periods"].index(p) - lag
                val = o["values"][j] if j >= 0 else None
                return None if isinstance(val, tuple) else val
            if s["tol"] == "-":
                break  # the vault's own estimate: computed in the label, never a mismatch
            try:
                got = evaluate(s["formula"], env, prev)
            except LookupError:
                continue  # an input is missing for this period (the first year of a growth rate)
            except (ValueError, SyntaxError, ZeroDivisionError) as e:
                problems.append(f"line {s['line']}: {s['id']}: {e}")
                break
            tol = float(s["tol"]) if s["tol"] else 0.5 * 10 ** -decimals(s["raw"][i])
            if abs(got - v) > tol + 1e-9:
                problems.append(f"line {s['line']}: {s['id']} {p} = {s['formula']} gives {got:.2f}, "
                                f"the report prints {s['raw'][i]} (p. {s['page']})")
        del idx
    return problems


# ---------------------------------------------------------------- charts

def chart_spec(text: str) -> dict:
    spec = {}
    for line in text.strip().split("\n"):
        k, _, v = line.partition(":")
        spec[k.strip()] = v.strip()
    spec["ids"] = [x.strip() for x in spec.get("series", "").split(",") if x.strip()]
    return spec


def chart_periods(spec: dict, series: dict) -> list[str]:
    first = series[spec["ids"][0]]
    ps = [p for p in first["periods"]
          if any(series[i]["values"][series[i]["periods"].index(p)] is not None
                 for i in spec["ids"] if p in series[i]["periods"])]
    if spec.get("from") in ps:
        ps = ps[ps.index(spec["from"]):]
    if spec.get("to") in ps:
        ps = ps[:ps.index(spec["to"]) + 1]
    return ps


def value_at(s: dict, p: str):
    return s["values"][s["periods"].index(p)] if p in s["periods"] else None


def label_text(v, places: int, unit: str) -> str:
    if isinstance(v, tuple):
        return f"{fa_number(v[0], places)}–{fa_number(v[1], places)}"
    t = fa_number(v, places)
    return t + "٪" if unit == "%" else t


def wrap_label(text: str, slot: float) -> list[str]:
    """A category label wider than its slot breaks into two lines at the space nearest its middle."""
    if len(text) * 6.2 <= slot - 6 or " " not in text:
        return [text]
    spaces = [i for i, ch in enumerate(text) if ch == " "]
    cut = min(spaces, key=lambda i: abs(i - len(text) / 2))
    return [text[:cut], text[cut + 1:]]


CHART_TYPES = ("bar", "stack", "line", "waterfall")


def waterfall_totals(spec: dict, periods: list[str]) -> set[str]:
    """A bridge's totals: the first and last step, and any step named in `totals:`."""
    named = {x.strip() for x in spec.get("totals", "").split(",") if x.strip()}
    return named | ({periods[0], periods[-1]} if periods else set())


def check_waterfall(spec: dict, series: dict) -> list[str]:
    """Each total in a bridge must equal the total before it plus the steps between them."""
    s = series[spec["ids"][0]]
    periods = chart_periods(spec, series)
    totals = waterfall_totals(spec, periods)
    tol = float(s["tol"]) if s["tol"] not in ("", "-") else 0.5 * 10 ** -s["places"] * len(periods)
    run, out = None, []
    for p in periods:
        v = value_at(s, p)
        if p in totals:
            if run is not None and abs(run - v) > tol + 1e-9:
                out.append(f"waterfall {s['id']}: steps up to {p} add to {run:.2f}, the total is {v}")
            run = v
        else:
            run = (run or 0) + v
    return out


def render_waterfall(spec: dict, series: dict, n: int) -> str:
    """A bridge from one total to the next: rising steps in one colour, falling in another."""
    s = series[spec["ids"][0]]
    unit = spec.get("unit", s["unit"])
    periods = chart_periods(spec, series)
    totals = waterfall_totals(spec, periods)
    W, H, top, bottom, side = 640, 290, 28, 34, 8
    slot = (W - 2 * side) / max(len(periods), 1)
    bars, run = [], 0.0
    for p in periods:
        v = value_at(s, p)
        if p in totals:
            bars.append((p, 0.0, v, "total", v))
            run = v
        else:
            bars.append((p, run, run + v, "up" if v >= 0 else "down", v))
            run += v
    hi_v = max([max(a, b) for _, a, b, _, _ in bars] + [0])
    lo_v = min([min(a, b) for _, a, b, _, _ in bars] + [0])
    if lo_v < 0:
        lo_v -= (hi_v - lo_v) * 0.1
    rng = (hi_v - lo_v) or 1
    lines = [wrap_label(p, slot) for p in periods]
    if any(len(l) > 1 for l in lines):
        bottom += 14
    plot_h = H - top - bottom
    y = lambda v: top + (hi_v - v) / rng * plot_h  # noqa: E731
    parts = [f'<line class="ch-base" x1="{side}" x2="{W - side}" y1="{y(0):.1f}" y2="{y(0):.1f}"/>']
    bw = slot * 0.62
    for i, (p, a, b, kind, v) in enumerate(bars):
        cx = side + slot * (i + .5)
        y0, y1 = sorted((y(a), y(b)))
        parts.append(f'<rect class="wf-{kind}" x="{cx - bw / 2:.1f}" y="{y0:.1f}" width="{bw:.1f}" '
                     f'height="{max(y1 - y0, .8):.1f}" rx="2"/>')
        if i < len(bars) - 1:  # the connector carries the running total to the next bar
            nx = side + slot * (i + 1.5) - bw / 2
            parts.append(f'<line class="wf-link" x1="{cx + bw / 2:.1f}" x2="{nx:.1f}" y1="{y(b):.1f}" y2="{y(b):.1f}"/>')
        sign = "" if kind == "total" else ("+" if v > 0 else "")
        txt = sign + label_text(v, s["places"], unit)
        ty = y0 - 6 if (kind != "down" and b >= 0) or kind == "total" and v >= 0 else y1 + 15
        last = " last" if kind == "total" else ""
        parts.append(f'<text class="ch-v{last}" x="{cx:.1f}" y="{ty:.1f}">{txt}</text>')
        rows = lines[i]
        y_text = H - 10 - 14 * (len(rows) - 1)
        tspans = "".join(f'<tspan x="{cx:.1f}" dy="{0 if j == 0 else 14}">{esc(r)}</tspan>' for j, r in enumerate(rows))
        parts.append(f'<text class="ch-x{last}" x="{cx:.1f}" y="{y_text}">{tspans}</text>')
    title = spec.get("title", "")
    ref = build.pages_label(page_ref(s["page"]), "fa") if s["page"] else ""
    unit_name = UNITS.get(unit, unit) if unit not in ("%", "") else ""
    legend = ('<li><span class="sw wf-up" aria-hidden="true"></span>افزایش</li>'
              '<li><span class="sw wf-down" aria-hidden="true"></span>کاهش</li>'
              '<li><span class="sw wf-total" aria-hidden="true"></span>جمع</li>')
    rows = "".join(f'<tr><th scope="row">{esc(p)}</th><td>{label_text(v, s["places"], s["unit"])}</td></tr>'
                   for p, _, _, _, v in bars)
    aria = f"{title}. " + "؛ ".join(f"{p} {label_text(v, s['places'], s['unit'])}" for p, _, _, _, v in bars)
    return (f'<figure class="chart waterfall" id="chart-{n}">'
            f'<figcaption><span class="ch-title">{inline(title, lambda u: u)}</span>'
            f'{f" <span class=ch-unit>· {esc(unit_name)}</span>" if unit_name else ""}'
            f'{f" <span class=pref>({ref})</span>" if ref else ""}</figcaption>'
            f'<div class="ch-scroll"><svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(aria)}">{"".join(parts)}</svg></div>'
            f'<ul class="ch-legend">{legend}</ul>'
            f'<details class="ch-data"><summary>عددها</summary><div class="table-wrap"><table class="data">'
            f'<tbody>{rows}</tbody></table></div></details></figure>')


def render_chart(spec: dict, series: dict, n: int) -> str:
    kind = spec.get("type", "bar")
    if kind == "waterfall":
        return render_waterfall(spec, series, n)
    ids = spec["ids"]
    ss = [series[i] for i in ids]
    unit = spec.get("unit", ss[0]["unit"])
    periods = chart_periods(spec, series)
    W, H, top, bottom, side = 640, 270, 28, 34, 8
    slot = (W - 2 * side) / max(len(periods), 1)
    mid = lambda v: (v[0] + v[1]) / 2 if isinstance(v, tuple) else v  # noqa: E731

    def num_of(v):
        return 0.0 if v is None else mid(v)
    if kind == "stack":
        totals = [sum(num_of(value_at(s, p)) for s in ss) for p in periods]
        hi_v, lo_v = max(totals + [0]), 0.0
    else:
        vals = [num_of(value_at(s, p)) for s in ss for p in periods if value_at(s, p) is not None]
        tops = [v[1] if isinstance(v, tuple) else v for s in ss for p in periods
                for v in [value_at(s, p)] if v is not None]
        hi_v, lo_v = max(tops + [0]), min(vals + [0])
        if kind == "line":  # a line chart zooms in on its range instead of starting at zero
            lo_all = min(vals)
            span = (max(tops) - lo_all) or abs(lo_all) or 1
            hi_v, lo_v = max(tops) + span * 0.18, lo_all - span * 0.35
    if kind != "line" and lo_v < 0:  # room under the lowest bar for its label
        lo_v -= (hi_v - lo_v) * 0.12
    rng = (hi_v - lo_v) or 1
    lines = [wrap_label(p, slot) for p in periods]
    if any(len(l) > 1 for l in lines):
        bottom += 14
    plot_h = H - top - bottom
    y = lambda v: top + (hi_v - v) / rng * plot_h  # noqa: E731
    parts = []
    if kind != "line" or lo_v < 0 < hi_v:
        parts.append(f'<line class="ch-base" x1="{side}" x2="{W - side}" y1="{y(0):.1f}" y2="{y(0):.1f}"/>')
    for i, p in enumerate(periods):
        cx = side + slot * (i + .5)
        last = " last" if i == len(periods) - 1 else ""
        rows = lines[i]
        y_text = H - 10 - 14 * (len(rows) - 1)
        tspans = "".join(f'<tspan x="{cx:.1f}" dy="{0 if j == 0 else 14}">{esc(r)}</tspan>' for j, r in enumerate(rows))
        parts.append(f'<text class="ch-x{last}" x="{cx:.1f}" y="{y_text}">{tspans}</text>')
        if kind == "line":
            continue
        bw = slot * (0.62 if kind == "stack" or len(ss) == 1 else 0.8 / len(ss))
        if kind == "stack":
            base = 0.0
            total = 0.0
            for k, s in enumerate(ss):
                v = value_at(s, p)
                if v is None:
                    continue
                guide = isinstance(v, tuple)
                h = mid(v)
                y0, y1 = y(base + h), y(base)
                parts.append(f'<rect class="ch-s{k + 1}{" guide" if guide else ""}" x="{cx - bw / 2:.1f}" y="{y0:.1f}" '
                             f'width="{bw:.1f}" height="{max(y1 - y0, 0):.1f}" rx="2"/>')
                # the top segment's label sits under the total, so it needs more room
                if y1 - y0 > (22 if k == len(ss) - 1 else 15) and len(ss) > 1:
                    parts.append(f'<text class="ch-in" x="{cx:.1f}" y="{(y0 + y1) / 2 + 4:.1f}">'
                                 f'{label_text(v, s["places"], "")}</text>')
                base += h
                total += h
            tot_raw = [value_at(s, p) for s in ss]
            tot_txt = (label_text(tot_raw[0], ss[0]["places"], unit) if len(ss) == 1 else
                       label_text(total, max(s["places"] for s in ss), unit))
            parts.append(f'<text class="ch-v{last}" x="{cx:.1f}" y="{y(base) - 6:.1f}">{tot_txt}</text>')
        else:
            for k, s in enumerate(ss):
                v = value_at(s, p)
                if v is None:
                    continue
                guide = isinstance(v, tuple)
                h = mid(v)
                x0 = cx - bw * len(ss) / 2 + bw * k
                y0, y1 = sorted((y(h), y(0)))
                parts.append(f'<rect class="ch-s{k + 1}{" guide" if guide else ""}" x="{x0:.1f}" y="{y0:.1f}" '
                             f'width="{bw - 1:.1f}" height="{max(y1 - y0, .5):.1f}" rx="2"/>')
                ty = y0 - 6 if h >= 0 else y1 + 15
                parts.append(f'<text class="ch-v{last}" x="{x0 + bw / 2:.1f}" y="{ty:.1f}">'
                             f'{label_text(v, s["places"], unit)}</text>')
    if kind == "line":
        for k, s in enumerate(ss):
            pts = [(side + slot * (i + .5), value_at(s, p), p) for i, p in enumerate(periods)]
            pts = [(x, v, p) for x, v, p in pts if v is not None]
            path = " ".join(f"{'M' if j == 0 else 'L'}{x:.1f},{y(mid(v)):.1f}" for j, (x, v, _) in enumerate(pts))
            parts.append(f'<path class="ch-l{k + 1}" d="{path}"/>')
            for j, (x, v, p) in enumerate(pts):
                shape = (f'<circle class="ch-p{k + 1}" cx="{x:.1f}" cy="{y(mid(v)):.1f}" r="3.5"/>' if k % 2 == 0 else
                         f'<rect class="ch-p{k + 1}" x="{x - 3.2:.1f}" y="{y(mid(v)) - 3.2:.1f}" width="6.4" height="6.4"/>')
                parts.append(shape)
                if len(ss) <= 2:
                    # with two lines, the higher point's label goes above and the lower one's below
                    other = value_at(ss[1 - k], p) if len(ss) == 2 else None
                    above = other is None or mid(v) > mid(other) or (mid(v) == mid(other) and k == 0)
                    ty = y(mid(v)) - 9 if above else y(mid(v)) + 18
                    last = " last" if j == len(pts) - 1 else ""
                    parts.append(f'<text class="ch-v{last}" x="{x:.1f}" y="{ty:.1f}">{label_text(v, s["places"], unit)}</text>')
    title = spec.get("title", "")
    pages = sorted({s["page"] for s in ss if s["page"]}, key=lambda x: (int(re.sub(r"\D.*", "", x) or 0), x))
    ref = build.pages_label(page_ref(", ".join(pages)), "fa") if pages else ""
    legend = "".join(
        f'<li><span class="sw ch-s{k + 1}{" line" if kind == "line" else ""}" aria-hidden="true"></span>{inline(s["label"], lambda u: u)}</li>'
        for k, s in enumerate(ss)) if len(ss) > 1 else ""
    has_guide = any(isinstance(value_at(s, p), tuple) for s in ss for p in periods)
    guide_note = '<li><span class="sw guide" aria-hidden="true"></span>بازه‌ی راهنمای شرکت</li>' if has_guide else ""
    unit_name = UNITS.get(unit, unit) if unit not in ("%", "") else ""
    head = "".join(f"<th>{esc(p)}</th>" for p in periods)
    rows = "".join(
        f'<tr><th scope="row">{inline(s["label"], lambda u: u)}</th>'
        + "".join(f'<td>{label_text(value_at(s, p), s["places"], s["unit"]) if value_at(s, p) is not None else "—"}</td>'
                  for p in periods) + "</tr>" for s in ss)
    aria = f'{title}. ' + "؛ ".join(
        f'{re.sub(r"[`*]", "", s["label"])}: ' + "، ".join(
            f'{p} {label_text(value_at(s, p), s["places"], s["unit"])}' for p in periods if value_at(s, p) is not None)
        for s in ss)
    return (f'<figure class="chart" id="chart-{n}">'
            f'<figcaption><span class="ch-title">{inline(title, lambda u: u)}</span>'
            f'{f" <span class=ch-unit>· {esc(unit_name)}</span>" if unit_name else ""}'
            f'{f" <span class=pref>({ref})</span>" if ref else ""}</figcaption>'
            f'<div class="ch-scroll"><svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(aria)}">{"".join(parts)}</svg></div>'
            f'{f"<ul class=ch-legend>{legend}{guide_note}</ul>" if legend or guide_note else ""}'
            f'<details class="ch-data"><summary>عددها</summary><div class="table-wrap"><table class="data">'
            f'<thead><tr><th></th>{head}</tr></thead><tbody>{rows}</tbody></table></div></details></figure>')


# ---------------------------------------------------------------- metric cards

def delta_of(m: dict, prior: dict, metrics: dict, mid: str, down: bool = False):
    """(change, text, class) of a figure against its prior, or None when it can't be read as a change."""
    if not prior:
        return None
    if m["unit"] == "%":
        d = m["num"] - prior["num"]
        txt = f'{fa_number(abs(d), max(decimals(m["value"]), decimals(prior["value"])))} واحد درصد'
    elif prior["num"] <= 0 or m["num"] < 0:
        # a percent change across or below zero means nothing: show the change itself
        d = m["num"] - prior["num"]
        txt = with_unit(fa_number(abs(d), max(decimals(m["value"]), decimals(prior["value"]))), m["unit"])
    else:
        # the report's own growth figure, when there is one, beats a ratio of rounded values
        stated = metrics.get(mid + "_growth")
        d = (stated["num"] if stated and stated["unit"] == "%" and not stated["estimate"]
             else (m["num"] / prior["num"] - 1) * 100)
        txt = f"{fa_number(abs(d), 0)}٪"
    good = (d < 0) if down else (d > 0)
    arrow = "▲" if d > 0 else "▼" if d < 0 else "■"
    cls = "flat" if abs(d) < 1e-9 else ("good" if good else "bad")
    return d, f'{"+" if d > 0 else "−" if d < 0 else ""}{txt}', cls, arrow


def kpi_value(display: str) -> str:
    """'۱٬۸۷۷٫۷ میلیون دلار' → the number large and unbroken, its unit smaller beside it."""
    m = re.match(r"^([-+−]?[0-9۰-۹٬٫,.]+[٪×]?)\s*(.*)$", display)
    if not m or not m.group(2):
        return f'<span class="kpi-num">{esc(display)}</span>'
    return f'<span class="kpi-num">{esc(m.group(1))}</span> <span class="kpi-unit">{esc(m.group(2))}</span>'


def render_kpis(text: str, metrics: dict) -> str:
    cards = []
    for line in text.strip().split("\n"):
        parts = [x.strip() for x in line.split("|")]
        m = metrics[parts[0]]
        prior = metrics.get(parts[1]) if len(parts) > 1 and parts[1] else None
        down = len(parts) > 2 and parts[2] == "down"
        delta = ""
        got = delta_of(m, prior, metrics, parts[0], down)
        if got:
            _, txt, cls, arrow = got
            delta = (f'<span class="kpi-delta {cls}"><span aria-hidden="true">{arrow}</span> {txt}'
                     f' <span class="kpi-vs">در برابر {inline(prior["label"], lambda u: u)}</span></span>')
        est = '<span class="kpi-est" title="برآورد خود vault">≈ </span>' if m["estimate"] else ""
        cards.append(f'<li class="kpi"><span class="kpi-label">{inline(m["label"], lambda u: u)}</span>'
                     f'<span class="kpi-value">{est}{kpi_value(m["display"])}</span>{delta}'
                     f'<span class="kpi-page pref">({build.pages_label(page_ref(m["page"]), "fa")})</span></li>')
    return f'<ul class="kpis">{"".join(cards)}</ul>'


# ---------------------------------------------------------------- the metric tree

TREE_RE = re.compile(r"^```tree\n(.*?)\n```$", re.S | re.M)
TREE_OPS = {"+": ("+", "جمع می‌شود"), "-": ("−", "کم می‌شود"), "−": ("−", "کم می‌شود"),
            "*": ("×", "ضرب می‌شود"), "×": ("×", "ضرب می‌شود"), "/": ("÷", "تقسیم می‌شود"),
            "÷": ("÷", "تقسیم می‌شود"), "=": ("=", "همان عدد از راهی دیگر"),
            ">": ("↳", "از این شاخه ساخته می‌شود: نسبت، رشد یا سهم"), "~": ("~", "محرک یا عدد مرتبط، بی فرمول")}
TREE_LINE = re.compile(r"^(?P<ind> *)(?:(?P<op>[-+*/=>~−×÷]) )?(?:(?P<id>[a-z0-9_]+)|\"(?P<label>[^\"]+)\")"
                       r"(?: #(?P<anchor>\S+))?\s*$")


def parse_tree(text: str) -> list[dict]:
    """```tree lines: two spaces per level, an optional operator (+ − × ÷ = > ~), a metric id or a
    "quoted label", and an optional #anchor of the card that explains it (children inherit it)."""
    roots: list[dict] = []
    stack: list[tuple[int, dict]] = []
    for n, line in enumerate(text.split("\n"), 1):
        if not line.strip():
            continue
        m = TREE_LINE.match(line)
        if not m or len(m.group("ind")) % 2:
            raise ValueError(f"tree line {n}: cannot read '{line.strip()}'")
        depth = len(m.group("ind")) // 2
        node = {"op": m.group("op"), "id": m.group("id"), "label": m.group("label"),
                "anchor": m.group("anchor"), "kids": [], "line": n}
        while stack and stack[-1][0] >= depth:
            stack.pop()
        if stack:
            if depth != stack[-1][0] + 1:
                raise ValueError(f"tree line {n}: indented two levels at once")
            node["anchor"] = node["anchor"] or stack[-1][1]["anchor"]
            stack[-1][1]["kids"].append(node)
        elif depth:
            raise ValueError(f"tree line {n}: indented with no parent")
        else:
            roots.append(node)
        stack.append((depth, node))
    return roots


def tree_ids(nodes: list[dict]) -> list[str]:
    out = []
    for nd in nodes:
        if nd["id"]:
            out.append(nd["id"])
        out += tree_ids(nd["kids"])
    return out


def render_tree(roots: list[dict], metrics: dict, prior: str, href, period: str = "") -> str:
    """The metric tree as nested boxes: operator, name, value and change against the prior period.
    `href(anchor)` turns a card's anchor into a link that works from the page being drawn. A tree of
    quoted labels only (the sector hub's shared tree) draws every label as a node, not a group."""
    shared = not tree_ids(roots)

    def box(nd, depth, neg=False):
        m = metrics.get(nd["id"]) if nd["id"] else None
        op = ""
        if nd["op"]:
            sym, title = TREE_OPS[nd["op"]]
            op = f'<span class="mt-op" title="{esc(title)}" aria-label="{esc(title)}">{sym}</span>'
        if nd["id"]:
            label = m["label"] if m else ""
            if period:  # every figure here is this period's: «… در Q1'26» says it twice
                label = re.sub(r"(?:\s+در|،(?:\s*پایان)?)\s+" + re.escape(period) + r"$", "", label)
            name = inline(label, lambda u: u) if m else f'<code>{esc(nd["id"])}</code>'
            val = (f'<span class="mt-val">{"≈ " if m["estimate"] else ""}{esc(m["display"])}</span>' if m
                   else '<span class="mt-val mt-none">—</span>')
            delta = ""
            if m and prior:
                # a cost (subtracted in its parent) is better when it falls
                got = delta_of(m, metrics.get(nd["id"] + prior), metrics, nd["id"], down=neg)
                if got:
                    delta = f'<span class="mt-d {got[2]}"><span aria-hidden="true">{got[3]}</span> {got[1]}</span>'
            page_ = f'<span class="mt-p">{build.pages_label(page_ref(m["page"]), "fa")}</span>' if m else ""
        else:
            name, val, delta, page_ = esc(nd["label"]), "", "", ""
        link = href(nd["anchor"]) if nd["anchor"] else None
        name = f'<a class="mt-name" href="{esc(link)}">{name}</a>' if link else f'<span class="mt-name">{name}</span>'
        cls = "mt-box" + ("" if nd["id"] or shared else " mt-group") + (" mt-est" if m and m["estimate"] else "")
        kids = len(nd["kids"]) if shared else len(tree_ids(nd["kids"]))
        count = f'<span class="mt-count">{num(kids, "fa")} زیرشاخه</span>' if kids else ""
        return f'<span class="{cls}">{op}{name}{val}{delta}{page_}{count}</span>'

    def walk(nodes, depth, neg=False):
        """`neg`: the branch is a cost, so a rise in it (or in its parts and ratios) is the bad way."""
        items = []
        for k, nd in enumerate(nodes):
            cost = neg ^ (nd["op"] in ("-", "−")) if nd["op"] not in ("*", "×", "/", "÷") else False
            branch = f" mt-b{k % 5 + 1}" if depth == 0 else ""
            if nd["kids"]:
                opened = " open" if depth < 3 and not (depth and nd["op"] in (">", "~")) else ""
                items.append(f'<li class="mt-node{branch}"><details{opened}><summary>{box(nd, depth, cost)}</summary>'
                             f'{walk(nd["kids"], depth + 1, cost)}</details></li>')
            else:
                items.append(f'<li class="mt-node mt-leaf{branch}">{box(nd, depth, cost)}</li>')
        return f'<ul>{"".join(items)}</ul>'
    legend = "".join(f'<li><span class="mt-op">{sym}</span>{esc(t)}</li>'
                     for k, (sym, t) in TREE_OPS.items() if k in "+-*/=>~")
    def count(nodes):
        return sum(1 + count(nd["kids"]) for nd in nodes)
    total = f'{num(count(roots), "fa")} گره' if shared else f'{num(len(set(tree_ids(roots))), "fa")} متریک'
    return (f'<div class="mtree"><div class="mt-tools">'
            f'<span class="mt-total">{total}</span>'
            f'<button type="button" class="btn" data-mtree="open">باز کردن همه</button>'
            f'<button type="button" class="btn" data-mtree="close">بستن همه</button></div>'
            f'{walk(roots, 0)}<ul class="mt-legend">{legend}</ul></div>')


# ---------------------------------------------------------------- pages

FENCE_RE = re.compile(r"^```(kpi|chart)\n(.*?)\n```$", re.S | re.M)
PRIORISH = re.compile(r"_(?:q\d_\d\d|h\d_\d\d|fy\d\d|\d\d|\d{4}|ly|py)$")


def link_for(lang: str = "fa"):
    """Links are written for GitHub; on the site a README is its folder's index.html."""
    def link(u: str) -> str:
        if re.match(r"^[a-z]+:", u) or u.startswith("#"):
            return u
        u = re.sub(r"(^|/)README\.md(?=$|#)", r"\1index.html", u)
        return re.sub(r"(chapters/\d\d-[a-z0-9-]+)\.md", r"\1.html", u)
    link.lang, link.ui = lang, build.UI[lang]
    return link


def heading_slugs(text: str) -> set[str]:
    out, fence = set(), False
    for line in text.split("\n"):
        if line.startswith("```"):
            fence = not fence
        elif not fence and re.match(r"^#{2,4} ", line):
            out.add(slugify(re.sub(r"^#+ ", "", line)))
    return out


def nav_and_sections(page_, body: str, link, special: dict) -> tuple[str, str]:
    """The `##` sections of a page as branches, and the map that lists them with their `###` cards.
    `special[h2]` renders a section's content itself; `page_.card_extra(slug)` adds a card's cross-link."""
    parts, nav = [], []
    for h2, content in sections(body, 2):
        if not h2:
            continue
        sid = slugify(h2)
        subs = sections(content, 3)
        sub_nav = "".join(f'<li><a href="#{slugify(h)}">{inline(h, link)}</a></li>' for h, _ in subs if h)
        nav.append(f'<li><a href="#{sid}">{inline(h2, link)}</a>{f"<ul>{sub_nav}</ul>" if sub_nav else ""}</li>')
        if h2 in special:
            inner = special[h2](content)
        else:
            inner = page_.render_md(subs[0][1], link) if subs[0][1].strip() else ""
            for h3, body_ in subs[1:]:
                slug = slugify(h3)
                inner += (f'<article class="node" id="{slug}"><h3>{inline(h3, link)}{page_.card_extra(slug)}</h3>'
                          f'{page_.render_md(body_, link)}</article>')
        parts.append(f'<section class="branch" aria-labelledby="{sid}"><h2 id="{sid}">{inline(h2, link)}</h2>{inner}</section>')
    return "".join(nav), "".join(parts)


def grid(nav: str, parts: str) -> str:
    return (f'<div class="report-grid"><nav class="report-nav" aria-label="نقشه‌ی صفحه"><details open>'
            f'<summary>نقشه‌ی صفحه</summary><ul>{nav}</ul></details></nav>'
            f'<div class="report-body">{parts}</div></div>')


class Renderer:
    """Markdown with kpi and chart blocks and card fields, over one set of figures."""
    metrics: dict = {}
    series: dict = {}

    def card_extra(self, slug: str) -> str:
        return ""

    def blocks(self, text: str) -> tuple[str, list[str]]:
        """Swap kpi and chart fences for placeholders that md() leaves alone."""
        out: list[str] = []

        def sub(m):
            kind, inner = m.group(1), m.group(2)
            if kind == "kpi":
                out.append(render_kpis(inner, self.metrics))
            else:
                out.append(render_chart(chart_spec(inner), self.series, len(self.charts)))
                self.charts.append(inner)
            return f"\x01{len(out) - 1}\x01"
        return FENCE_RE.sub(sub, text), out

    def render_md(self, text: str, link) -> str:
        text, blocks = self.blocks(text)
        out = md(text, link)
        out = re.sub(r"<p>\x01(\d+)\x01</p>", lambda m: blocks[int(m.group(1))], out)

        def field(m):
            name = m.group(1)
            cls = FIELDS[name]
            vault = ' data-vault="برداشت vault"' if name in VAULT_FIELDS else ""
            return f'<div class="field f-{cls}"{vault}><span class="field-name">{name}</span><p>'
        out = re.sub(r"<p><strong>(" + "|".join(map(re.escape, FIELDS)) + r"):</strong>\s*", field, out)
        # a field paragraph opened a div: close it after its paragraph
        out = re.sub(r'(<div class="field [^"]*"[^>]*><span class="field-name">[^<]*</span><p>.*?</p>)',
                     r"\1</div>", out, flags=re.S)
        return out


ORIGINALS = "گزارش‌های اصلی"
URL_RE = re.compile(r"^https://[^\s\"'<>]+$")
ORIGINALS_NOTE = ("هر عدد این صفحه‌ها از گزارشی آمده که خود شرکت منتشر کرده است. نسخه‌ی اصلی هر گزارش روی سایت "
                  "investor relations همان شرکت است و شماره‌ی صفحه‌ها به همان نسخه برمی‌گردد.")


def source_buttons(p: "Period", c: "Company") -> str:
    """The period hero's links to the report it reads and to the company's investor pages."""
    out = []
    if p.source_url:
        out.append(f'<a class="btn primary" href="{esc(p.source_url)}" rel="noopener">گزارش اصلی ↗</a>')
    if c.meta.get("ir_url"):
        out.append(f'<a class="btn" href="{esc(c.meta["ir_url"])}" rel="noopener">investor relations ↗</a>')
    return f'<p class="row report-links">{"".join(out)}</p>' if out else ""


class Period(Renderer):
    """One report: `content/reports/<sector>/<company>/<period>/` with its README, figures and data."""

    def __init__(self, folder: Path, company: "Company"):
        self.folder, self.company, self.slug = folder, company, folder.name
        self.meta, self.body = split_front_matter((folder / "README.md").read_text(encoding="utf-8"))
        self.label = str(self.meta.get("period") or self.slug)
        self.end = str(self.meta.get("period_end") or "")
        self.prior = str(self.meta.get("prior") or "")
        self.metrics = load_metrics(folder / "metrics.tsv")
        self.series = load_series(folder / "series.tsv")
        self.slugs = heading_slugs(self.body)
        self.source_title = str(self.meta.get("source_title") or "")
        self.source_url = str(self.meta.get("source_url") or "")

    def card_extra(self, slug: str) -> str:
        if slug in self.company.slugs:
            return f'<a class="cross" href="../index.html#{esc(slug)}">تعریف ←</a>'
        return ""

    def tree_href(self, anchor: str) -> str:
        if anchor in self.slugs:
            return f"#{anchor}"
        return f"../index.html#{anchor}"

    def render(self) -> str:
        link = link_for("fa")
        self.charts: list[str] = []
        c, m = self.company, self.meta
        intro = self.render_md("\n".join(l for l in (sections(self.body, 2)[0][1]).split("\n")
                                         if not l.startswith("# ")), link)
        body = self.body
        if c.tree:  # the company's tree, with this period's figures, right after the overview
            note = (f"درخت همه‌ی متریک‌های {c.name} با عددهای {self.label}. ساختار درخت در "
                    f"[صفحه‌ی {c.name}](../README.md#{slugify(TREE_H2)}) نوشته شده و برای همه‌ی دوره‌ها یکی است.")
            body = re.sub(r"^(## (?!در یک نگاه).+)$", f"## {TREE_H2}\n\n{note}\n\n\\1", body, count=1, flags=re.M)
        special = {TREE_H2: lambda content: self.render_md(content, link)
                   + render_tree(c.tree, self.metrics, self.prior, self.tree_href, self.label)}
        nav, parts = nav_and_sections(self, body, link, special)
        others = [p for p in c.periods if p is not self]
        other_links = "".join(f'<a class="chip" href="../{p.slug}/index.html">{esc(p.label)}</a>' for p in others)
        main = f"""<main class="page report" id="main">
  <section class="hero report-hero">
    <p class="eyebrow"><a href="../index.html">{esc(c.name)}</a> · {esc(c.sector.title)}</p>
    <h1><span lang="en" dir="ltr">{esc(c.name)}</span> <span class="period-tag" lang="en" dir="ltr">{esc(self.label)}</span></h1>
    <p class="lede">{inline(m.get("lede", ""), link)}</p>
    <div class="hero-blurb">{intro}</div>
    {source_buttons(self, c)}
    {f'<p class="periods-inline">دوره‌های دیگر: {other_links}</p>' if other_links else ""}
  </section>
  {grid(nav, parts)}
  <p class="footer">هر عدد با ارجاع به صفحه‌ی گزارش {esc(self.label)} آمده و فرمول‌های <code>metrics.tsv</code> و <code>series.tsv</code> هنگام ساخت دوباره حساب می‌شوند. تعریف هر متریک در <a href="../index.html">صفحه‌ی {esc(c.name)}</a> است. بخش‌های «سلامت» و «دام» و یادداشت‌های vault برداشت خود vault است، نه متن گزارش. منبع: <a href="README.md">README.md</a>.</p>
</main>"""
        return page(title=f"{c.name} {self.label} · {c.sector.title}", description=m.get("description", c.name),
                    root=up(self.folder),
                    crumbs=[("کتابخانه", up(self.folder) + "index.html"), (c.sector.title, "../../index.html"),
                            (c.name, "../index.html"), (self.label, None)],
                    body=main, src=f"{self.folder.relative_to(ROOT).as_posix()}/README.md",
                    body_class="report-page", mermaid="```mermaid" in self.body, lang="fa")


class Company(Renderer):
    """The company layer: what each metric means, how they fit together, and its reports by period."""

    def __init__(self, folder: Path, sector: "Sector"):
        self.folder, self.sector, self.slug = folder, sector, folder.name
        self.meta, self.body = split_front_matter((folder / "README.md").read_text(encoding="utf-8"))
        self.name = self.meta.get("name") or self.slug
        self.slugs = heading_slugs(self.body)
        self.periods = sorted((Period(p.parent, self) for p in folder.glob("*/README.md")), key=lambda p: p.end)
        self.latest = self.periods[-1] if self.periods else None
        t = TREE_RE.search(self.body)
        self.tree = parse_tree(t.group(1)) if t else []
        self.bad_anchors = []
        every = self.slugs | set().union(set(), *(p.slugs for p in self.periods))
        for nd in walk_tree(self.tree):  # `#سپرده` is short for the one heading slug that starts so
            a = nd["anchor"]
            if a and a not in every:
                hits = sorted(x for x in every if x.startswith(a))
                if len(hits) == 1:
                    nd["anchor"] = hits[0]
                elif nd.get("own", True):
                    self.bad_anchors.append(f"#{a} matches {len(hits)} headings")
        self.metrics = self.latest.metrics if self.latest else {}
        self.series = {}

    def card_extra(self, slug: str) -> str:
        p = self.latest
        if p and slug in p.slugs:
            return f'<a class="cross" href="{p.slug}/index.html#{esc(slug)}">عددهای {esc(p.label)} ←</a>'
        return ""

    def tree_href(self, anchor: str) -> str:
        if anchor in self.slugs or not self.latest:
            return f"#{anchor}"
        return f"{self.latest.slug}/index.html#{anchor}"

    def period_cards(self) -> str:
        cards = []
        for p in reversed(self.periods):
            stats = [(len(p.metrics), "متریک"),
                     (sum(len([v for v in s["values"] if v is not None]) for s in p.series.values()), "داده‌ی سری"),
                     (len(list((p.folder / "figures").glob("*.png"))), "تصویر گزارش")]
            stat_html = "".join(f'<span class="book-stat"><b>{num(n, "fa")}</b> {label}</span>' for n, label in stats if n)
            cover = p.meta.get("cover")
            cards.append(f'<li><a class="card book-card" href="{p.slug}/index.html">'
                         + (f'<span class="cover-frame"><img class="cover" src="{p.slug}/{esc(cover)}" alt="" width="120" loading="lazy"></span>' if cover else "")
                         + f'<span class="book-info"><span class="card-ch" lang="en">{esc(self.name)}</span>'
                         f'<span class="card-title" lang="en">{esc(p.label)}</span>'
                         f'<span class="book-facts">{esc(p.meta.get("lede_short", ""))}</span></span>'
                         f'<span class="book-stats">{stat_html}</span></a></li>')
        return f'<ul class="cards library">{"".join(cards)}</ul>'

    def render(self) -> str:
        link = link_for("fa")
        self.charts = []
        intro = self.render_md("\n".join(l for l in sections(self.body, 2)[0][1].split("\n")
                                         if not l.startswith("# ")), link)
        p = self.latest

        def tree_section(content):
            text = TREE_RE.sub("", content)
            return self.render_md(text, link) + (render_tree(self.tree, self.metrics, p.prior if p else "", self.tree_href, p.label if p else "")
                                                 if self.tree else self.list_tree(content, link))
        nav, parts = nav_and_sections(self, self.body, link, {TREE_H2: tree_section})
        m = self.meta
        src_note = (f'شماره‌ی صفحه‌ها در این صفحه به گزارش {esc(self.period_of_pages().label)} است.'
                    if self.period_of_pages() else "")
        main = f"""<main class="page report" id="main">
  <section class="hero report-hero">
    <p class="eyebrow">{esc(self.sector.title)}</p>
    <h1><span lang="en" dir="ltr">{esc(m.get("company", self.name))}</span></h1>
    <p class="lede">{inline(m.get("lede", ""), link)}</p>
    <div class="hero-blurb">{intro}</div>
    <h2 class="periods-h">گزارش‌ها، دوره به دوره</h2>
    {self.period_cards()}
    {self.source_line()}
  </section>
  {grid(nav, parts)}
  <p class="footer">این صفحه لایه‌ی ثابت {esc(self.name)} است: تعریف هر متریک، رابطه‌ی متریک‌ها با هم و دام‌های تعریف. عددهای هر دوره در صفحه‌ی همان دوره‌اند. {src_note} «دام» برداشت خود vault است. منبع: <a href="README.md">README.md</a>.</p>
</main>"""
        return page(title=f"{self.name} · {self.sector.title}", description=m.get("description", self.name), root=up(self.folder),
                    crumbs=[("کتابخانه", up(self.folder) + "index.html"), (self.sector.title, "../index.html"), (self.name, None)],
                    body=main, src=f"{self.folder.relative_to(ROOT).as_posix()}/README.md", body_class="report-page",
                    mermaid="```mermaid" in self.body, lang="fa")

    def source_line(self) -> str:
        """Where each original report lives on the company's own site."""
        links = [f'<a href="{esc(p.source_url)}" rel="noopener"><span lang="en" dir="ltr">{esc(p.source_title or p.label)}</span> ↗</a>'
                 for p in reversed(self.periods) if p.source_url]
        ir = self.meta.get("ir_url")
        if ir:
            links.append(f'<a href="{esc(ir)}" rel="noopener">صفحه‌ی investor relations ↗</a>')
        return f'<p class="report-sources">{ORIGINALS}: {" · ".join(links)}</p>' if links else ""

    def period_of_pages(self):
        want = str(self.meta.get("pages_from") or "")
        return next((p for p in self.periods if p.slug == want), None)

    def list_tree(self, text: str, link) -> str:
        """The older tree: a nested list whose backticked ids show the latest figures."""
        html = md(text, link)

        def badge(m):
            r = self.metrics.get(m.group(1))
            if not r:
                return m.group(0)
            est = "≈ " if r["estimate"] else ""
            return f'<span class="tv" title="{esc(re.sub(r"[`*]", "", r["label"]))}">{est}{esc(r["display"])}</span>'
        html = re.sub(r"<code>([a-z0-9_]+)</code>", badge, html)
        return html.replace("<ul>", '<ul class="tree">', 1)


class Sector(Renderer):
    def __init__(self, folder: Path):
        self.folder, self.slug = folder, folder.name
        self.meta, self.body = split_front_matter((folder / "README.md").read_text(encoding="utf-8"))
        self.title = self.meta.get("title") or self.slug
        self.companies = [Company(p.parent, self) for p in sorted(folder.glob("*/README.md"))]
        self.metrics = {}
        by_slug = {c.slug: c for c in self.companies}

        def resolve(ref: str):
            """`@chime:arpam` is that company's figure in its latest period."""
            slug, _, mid = ref[1:].partition(":")
            c = by_slug.get(slug)
            r = c.metrics.get(mid) if c else None
            if not r:
                raise ValueError(f"unknown figure {ref}")
            return r
        self.series = load_series(folder / "series.tsv", resolve)

    def md_with_trees(self, content: str, link) -> str:
        """A section's Markdown with each ```tree fence drawn as the shared tree; its #anchors are
        this page's headings."""
        out, pos = [], 0
        for m in TREE_RE.finditer(content):
            out.append(self.render_md(content[pos:m.start()], link))
            out.append(render_tree(parse_tree(m.group(1)), {}, "", lambda a: "#" + a))
            pos = m.end()
        return "".join(out) + self.render_md(content[pos:], link)

    def render(self) -> str:
        link = link_for("fa")
        self.charts = []
        intro = self.render_md("\n".join(l for l in sections(self.body, 2)[0][1].split("\n")
                                         if not l.startswith("# ")), link)
        parts, nav = [], []
        for h2, content in sections(self.body, 2):
            if not h2:
                continue
            sid = slugify(h2)
            nav.append(f'<li><a href="#{sid}">{inline(h2, link)}</a></li>')
            parts.append(f'<section class="branch" aria-labelledby="{sid}"><h2 id="{sid}">{inline(h2, link)}</h2>'
                         f'{self.md_with_trees(content, link)}</section>')
        def ext(url: str, text: str) -> str:
            return f'<a href="{esc(url)}" rel="noopener">{text} ↗</a>' if url else ""
        rows = "".join(
            f'<tr><td><a href="{c.slug}/index.html" lang="en">{esc(c.name)}</a></td>'
            f'<td><a href="{c.slug}/{p.slug}/index.html" lang="en" dir="ltr">{esc(p.label)}</a></td>'
            f'<td lang="en" dir="ltr">{esc(p.source_title)}</td>'
            f'<td class="num">{num(int(p.meta["pages"]), "fa") if p.meta.get("pages") else ""}</td>'
            f'<td>{ext(p.source_url, "گزارش")}</td><td>{ext(str(c.meta.get("ir_url") or ""), "IR")}</td></tr>'
            for c in self.companies for p in reversed(c.periods))
        if rows:
            sid = slugify(ORIGINALS)
            nav.append(f'<li><a href="#{sid}">{ORIGINALS}</a></li>')
            parts.append(f'<section class="branch" aria-labelledby="{sid}"><h2 id="{sid}">{ORIGINALS}</h2>'
                         f'<p>{ORIGINALS_NOTE}</p><div class="table-wrap"><table class="sources-table"><thead><tr><th>شرکت</th><th>دوره</th>'
                         f'<th>گزارش</th><th>صفحه</th><th>نسخه‌ی اصلی</th><th>investor relations</th></tr></thead><tbody>{rows}</tbody></table></div></section>')
        cards = "".join(company_card(c, "") for c in self.companies)
        body = f"""<main class="page report" id="main">
  <section class="hero report-hero">
    <p class="eyebrow">گزارش‌های مالی</p>
    <h1>{esc(self.title)}</h1>
    <div class="hero-blurb">{intro}</div>
    <ul class="cards library">{cards}</ul>
  </section>
  {grid("".join(nav), "".join(parts))}
</main>"""
        return page(title=self.title, description=self.meta.get("description", self.title), root=up(self.folder),
                    crumbs=[("کتابخانه", up(self.folder) + "index.html"), (self.title, None)], body=body,
                    src=f"{self.folder.relative_to(ROOT).as_posix()}/README.md", body_class="report-page", mermaid="```mermaid" in self.body, lang="fa")


def company_card(c: Company, prefix: str) -> str:
    m, p = c.meta, c.latest
    periods = "، ".join(x.label for x in reversed(c.periods))
    stats = [(len(c.periods), "دوره"), (len(p.metrics) if p else 0, "متریک در آخرین دوره"),
             (len(c.tree and set(tree_ids(c.tree)) or []), "گره درخت")]
    stat_html = "".join(f'<span class="book-stat"><b>{num(n, "fa")}</b> {label}</span>' for n, label in stats if n)
    cover = p.meta.get("cover") if p else None
    return (f'<li><a class="card book-card" href="{prefix}{c.slug}/index.html">'
            + (f'<span class="cover-frame"><img class="cover" src="{prefix}{c.slug}/{p.slug}/{esc(cover)}" alt="" width="120" loading="lazy"></span>' if cover else "")
            + f'<span class="book-info"><span class="card-ch" lang="en">{esc(m.get("company", ""))}</span>'
            f'<span class="card-title" lang="en">{esc(c.name)}</span>'
            f'<span class="book-facts">دوره‌ها: <span lang="en" dir="ltr">{esc(periods)}</span></span></span>'
            f'<span class="book-stats">{stat_html}</span></a></li>')


def sectors() -> list[Sector]:
    return [Sector(p.parent) for p in sorted(REPORTS.glob("*/README.md"))] if REPORTS.exists() else []


def outputs() -> dict[Path, str]:
    out: dict[Path, str] = {}
    for s in sectors():
        out[s.folder / "index.html"] = s.render()
        for c in s.companies:
            out[c.folder / "index.html"] = c.render()
            for p in c.periods:
                out[p.folder / "index.html"] = p.render()
    return out


def search_entries() -> list[list[str]]:
    """Rows for the vault-wide search index (build.search_index): each page, its `##`/`###` sections,
    and every figure of every period, linked to the card that explains it."""
    items: list[list[str]] = []

    def add(kind: str, title: str, ctx: str, url: str, text: str = "") -> None:
        items.append([kind, build.plain(inline(title, lambda u: u)), ctx, url, build.plain(text)[:180]])

    def headings(r, body: str, ctx: str, url: str) -> None:
        for h2, content in sections(body, 2):
            if not h2:
                continue
            subs = sections(content, 3)
            add("report", h2, ctx, f"{url}#{slugify(h2)}", md(subs[0][1]))
            for h3, text in subs[1:]:
                add("report", h3, f"{ctx} · {build.plain(inline(h2, lambda u: u))}", f"{url}#{slugify(h3)}", md(text))

    for sec in sectors():
        srel = sec.folder.relative_to(ROOT).as_posix()
        add("report", sec.title, "گزارش‌های مالی", f"{srel}/index.html", sec.meta.get("description", ""))
        headings(sec, sec.body, sec.title, f"{srel}/index.html")
        for c in sec.companies:
            crel = c.folder.relative_to(ROOT).as_posix()
            add("report", c.name, f"{sec.title} · {c.meta.get('company', '')}", f"{crel}/index.html", c.meta.get("lede", ""))
            headings(c, c.body, c.name, f"{crel}/index.html")
            anchors = {nd["id"]: nd["anchor"] for nd in walk_tree(c.tree) if nd["id"] and nd["anchor"]}
            for per in c.periods:
                prel = per.folder.relative_to(ROOT).as_posix()
                ctx = f"{c.name} · {per.label}"
                add("report", f"{c.name} {per.label}", sec.title, f"{prel}/index.html", per.meta.get("lede", ""))
                for mid, m in per.metrics.items():
                    if is_prior(mid, per.metrics):
                        continue
                    a = anchors.get(mid)
                    href = per.tree_href(a) if a else ""
                    url = (f"{prel}/index.html{href}" if href.startswith("#")
                           else f"{crel}/index.html#{a}" if a else f"{prel}/index.html")
                    value = ("≈ " if m["estimate"] else "") + m["display"]
                    add("metric", m["label"], ctx, url, f"{value} · {build.pages_label(page_ref(m['page']), 'fa')}" if m.get("page") else value)
    return items


def library_groups() -> list[dict]:
    """The library page's groups for the reports: one per sector, a card per company, and the hub link."""
    groups = []
    for s in sectors():
        rel = s.folder.relative_to(ROOT).as_posix()
        groups.append({"title": s.title, "count": len(s.companies),
                       "note": f'{inline(s.meta.get("library_note", ""), link_for("fa"))} '
                               f'<a href="{rel}/index.html">صفحه‌ی {esc(s.title)} ←</a>',
                       "cards": "".join(company_card(c, f"{rel}/") for c in s.companies)})
    return groups


# ---------------------------------------------------------------- checks

COMPANY_FM = ("company", "name", "lang", "currency", "verified")
PERIOD_FM = ("period", "period_end", "lang", "pages", "verified")


def is_prior(mid: str, metrics: dict) -> bool:
    """`revenue_q1_25` next to `revenue` is the same metric in an earlier period."""
    m = PRIORISH.search(mid)
    return bool(m) and mid[:m.start()] in metrics


def check_links(path: Path, text: str, rel: Path, errors: list[str]) -> None:
    """Every `](#x)` and `](…/README.md#x)` lands on a heading."""
    here = heading_slugs(text)
    for target, anchor in re.findall(r"\]\(([^)#\s]*)#([^)\s]+)\)", text):
        if target.startswith(("http:", "https:")):
            continue
        f = path.parent / target if target else path
        if not f.exists() or f.suffix != ".md":
            if target and not f.exists():
                errors.append(f"{rel}: link to missing file {target}")
            continue
        slugs = here if not target else heading_slugs(f.read_text(encoding="utf-8"))
        if f.resolve() == (path.parent / "README.md").resolve() and target:
            pass
        if anchor not in slugs and not (f.name == "README.md" and anchor == slugify(TREE_H2)):
            errors.append(f"{rel}: link #{anchor}{f' in {target}' if target else ''} has no heading")


def check_data(rel: Path, r: Renderer, body: str, errors: list[str]) -> None:
    for x in r.metrics.values():
        if not x["ok"]:
            errors.append(f"{rel}/metrics.tsv:{x['line']}: {x['id']} = {x['formula']} gives "
                          f"{x['computed']:.2f}, the report prints {x['value']} (p. {x['page']})")
        if not x["page"]:
            errors.append(f"{rel}/metrics.tsv:{x['line']}: {x['id']} has no page")
    for p in check_series(r.series):
        errors.append(f"{rel}/series.tsv: {p}")
    for s_ in r.series.values():
        if not s_["page"] and not s_["refs"]:
            errors.append(f"{rel}/series.tsv:{s_['line']}: {s_['id']} has no page")
    for kind, inner in FENCE_RE.findall(body):
        if kind == "kpi":
            for line in inner.strip().split("\n"):
                for mid in [x.strip() for x in line.split("|")[:2] if x.strip()]:
                    if mid not in r.metrics:
                        errors.append(f"{rel}/README.md: kpi names unknown metric '{mid}'")
        else:
            spec = chart_spec(inner)
            if spec.get("type", "bar") not in CHART_TYPES:
                errors.append(f"{rel}/README.md: chart type must be one of {', '.join(CHART_TYPES)}")
            for sid in spec["ids"] or ["(none)"]:
                if sid not in r.series:
                    errors.append(f"{rel}/README.md: chart names unknown series '{sid}'")
            if not spec.get("title"):
                errors.append(f"{rel}/README.md: a chart needs a title")
            if spec.get("type") == "waterfall" and all(i in r.series for i in spec["ids"]):
                errors += [f"{rel}/README.md: {e}" for e in check_waterfall(spec, r.series)]


def check_pages(rel: Path, body: str, pages: int, errors: list[str]) -> None:
    for ref in re.findall(r"\(pp?\. ([^)]+)\)", body):
        for n in re.findall(r"\d+", ref):
            if pages and int(n) > pages:
                errors.append(f"{rel}/README.md: page reference (p. {n}) is past the report's {pages} pages")


def check() -> tuple[list[str], list[str]]:
    """Errors and warnings for scripts/validate.py."""
    errors, warnings = [], []
    if not REPORTS.exists():
        return errors, warnings
    for sp in sorted(REPORTS.glob("*/README.md")):
        try:
            s = Sector(sp.parent)
        except ValueError as e:
            errors.append(str(e))
            continue
        srel = s.folder.relative_to(ROOT)
        check_links(sp, sp.read_text(encoding="utf-8"), srel / "README.md", errors)
        check_data(srel, s, s.body, errors)
        for c in s.companies:
            rel = c.folder.relative_to(ROOT)
            missing = [k for k in COMPANY_FM if not c.meta.get(k)]
            if missing:
                errors.append(f"{rel}/README.md: missing front matter keys: {', '.join(missing)}")
            if not c.periods:
                errors.append(f"{rel}: no period folder (<period>/README.md)")
                continue
            check_links(c.folder / "README.md", (c.folder / "README.md").read_text(encoding="utf-8"), rel / "README.md", errors)
            src = c.period_of_pages()
            if not src:
                errors.append(f"{rel}/README.md: pages_from must name a period folder")
            else:
                check_pages(rel, c.body, int(src.meta.get("pages") or 0), errors)
            if FENCE_RE.search(c.body):
                errors.append(f"{rel}/README.md: kpi and chart blocks belong on a period page")
            if c.meta.get("ir_url") and not URL_RE.match(str(c.meta["ir_url"])):
                errors.append(f"{rel}/README.md: ir_url must be an https:// address")
            all_slugs = c.slugs | set().union(*(p.slugs for p in c.periods))
            for b in sorted(set(c.bad_anchors)):
                errors.append(f"{rel}/README.md: tree anchor {b}")
            del all_slugs
            for p in c.periods:
                prel = p.folder.relative_to(ROOT)
                missing = [k for k in PERIOD_FM if not p.meta.get(k)]
                if missing:
                    errors.append(f"{prel}/README.md: missing front matter keys: {', '.join(missing)}")
                check_links(p.folder / "README.md", (p.folder / "README.md").read_text(encoding="utf-8"),
                            prel / "README.md", errors)
                check_data(prel, p, p.body, errors)
                check_pages(prel, p.body, int(p.meta.get("pages") or 0), errors)
                if p.source_url:  # the report's own address: shown on the period page and the sector hub
                    if not URL_RE.match(p.source_url):
                        errors.append(f"{prel}/README.md: source_url must be an https:// address")
                    if not p.source_title:
                        errors.append(f"{prel}/README.md: source_url needs source_title, the report's own name")
                    if p.source_url not in p.body:
                        errors.append(f"{prel}/README.md: link source_url from the sources table")
                for f in (p.folder / "figures").glob("*.png"):
                    if f"figures/{f.name})" not in p.body:
                        errors.append(f"{prel}/figures/{f.name}: not shown on the period page")
                if c.tree:
                    ids = set(tree_ids(c.tree))
                    for mid in ids - set(p.metrics):
                        (errors if p is c.latest else warnings).append(
                            f"{prel}: the metric tree names '{mid}', which metrics.tsv lacks")
                    left = [k for k in p.metrics if k not in ids and not is_prior(k, p.metrics)]
                    if left:
                        errors.append(f"{prel}/metrics.tsv: not in the metric tree: {', '.join(left)}")
    return errors, warnings


def walk_tree(nodes):
    for nd in nodes:
        yield nd
        yield from walk_tree(nd["kids"])


def main(argv: list[str]) -> int:
    folder = Path(argv[0]) if argv else None
    if not folder:
        print(__doc__.strip().splitlines()[-1].strip())
        return 2
    if not (folder / "metrics.tsv").exists():  # a company folder: check its latest period
        periods = sorted(p.parent for p in folder.glob("*/metrics.tsv"))
        if not periods:
            print(f"{folder}: no metrics.tsv here or in a period folder")
            return 2
        folder = periods[-1]
    metrics = load_metrics(folder / "metrics.tsv")
    series = load_series(folder / "series.tsv")
    bad = 0
    for r in metrics.values():
        mark = "" if not r["formula"] else ("≈" if r["estimate"] else ("ok" if r["ok"] else "MISMATCH"))
        got = f"{r['computed']:,.2f}" if r["computed"] is not None else ""
        print(f"{r['id']:<26}{r['value']:>12} {r['unit']:<4} p.{r['page']:<5} {r['formula']:<48} {got:>12} {mark}")
        bad += not r["ok"]
    problems = check_series(series)
    for p in problems:
        print("series:", p)
    print(f"\n{folder}: {len(metrics)} metrics ({sum(1 for r in metrics.values() if r['formula'])} recomputed, {bad} mismatches); "
          f"{len(series)} series ({sum(1 for s in series.values() if s['formula'])} with formulas, {len(problems)} mismatches)")
    return 1 if bad or problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
