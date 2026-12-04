#!/usr/bin/env python3
"""The results page's **Calibration** section: does a forecast of p come true p of the time?

Built by ``scripts/build_page.py`` from its resolved rows, no network. Two plots, each
with the diagonal of perfect calibration:

1. **Binary questions** (a reliability diagram): forecasts grouped by probability, in
   tenths; each group's mean forecast against the share that resolved Yes. A strip
   under the plot counts the forecasts per group (how sharp they are).
2. **Numeric and discrete questions**: for each level q, the share of outcomes below
   the forecast's own q-quantile, against q. An outcome is below it exactly when the
   submitted CDF at the outcome (its PIT, ``build_page.pit``) is at most q, so this is
   the PIT's empirical CDF (Gneiting, Balabdaoui & Raftery 2007). Too narrow
   intervals put too many outcomes in the tails: points above the diagonal at low q
   and below it at high q. Too wide, the reverse; all points below it, forecasts too
   low (outcomes above their medians more often than half the time).

Every point carries a **consistency bar** (Bröcker & Smith 2007): the range its share
would fall in 90 % of the time if the forecaster were calibrated, given the same
forecasts. For a binary group the number of Yes is then a sum of independent
Bernoulli(p_i) draws (a Poisson-binomial count, computed exactly); for a numeric level
q it is Binomial(n, q). A point outside its bar is evidence of miscalibration there;
the bars are pointwise, so with many points one outside is expected now and then.

Inline SVG at a fixed square size (``max-width``), so text stays legible from a phone to
a desktop; each plot has its table under a disclosure.
"""

from __future__ import annotations

import html
from collections.abc import Sequence
from dataclasses import dataclass
from typing import Any

LEVELS = (0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95)
MASS = 0.9  # what a consistency bar covers

# Data in the histograms' violet, references (the diagonal, the bars) in grey: the
# violet always means "what the bot did" in the sections it shares.
CSS = r"""
.cal{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,400px),1fr));gap:12px;
margin:10px 0}
.calcard{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:14px 16px 12px;
min-width:0}
.calcard h3{margin:0 0 4px;font-size:1rem}
.calcard svg{display:block;width:100%;max-width:420px;height:auto;margin:4px auto 0}
.calcard svg text{fill:var(--muted);font-size:11px;font-family:inherit}
.calcard .grid{stroke:var(--grid);stroke-width:1}.calcard .axis{stroke:var(--axis);stroke-width:1}
.calcard .diag{stroke:var(--muted);stroke-width:1.5;stroke-opacity:.7}
.calcard .cbar{fill:var(--fg);fill-opacity:.13}
.calcard .dot{fill:var(--hbar);stroke:var(--card);stroke-width:2;pointer-events:none}
.calcard .strip{fill:var(--muted);fill-opacity:.32}
.calcard .hit{fill:transparent}.calcard .hit:hover+.dot{stroke:var(--fg)}
.ckey{display:flex;flex-wrap:wrap;gap:4px 16px;font-size:.85rem;color:var(--muted);margin:0 0 4px}
.ckey i{display:inline-block;margin-right:6px;vertical-align:-1px}
.ckey .k-dot{width:10px;height:10px;border-radius:50%;background:var(--hbar)}
.ckey .k-bar{width:8px;height:14px;border-radius:4px;background:var(--fg);opacity:.18;vertical-align:-3px}
.ckey .k-diag{width:16px;height:0;border-top:1.5px solid var(--muted);transform:rotate(-40deg);
vertical-align:4px}
.ckey .k-strip{width:10px;height:10px;border-radius:2px;background:var(--muted);opacity:.45}
.calcard details{margin-top:8px;font-size:.85rem}.calcard summary{color:var(--accent)}
.calcard details .wrap{margin-top:6px}
"""


def _e(value: Any) -> str:
    return html.escape(str(value), quote=True)


def _f(x: float) -> str:
    return f"{x:.1f}".rstrip("0").rstrip(".")


def _p(x: float) -> str:
    return f"{x * 100:.0f} %"


# ------------------------------------------------------------------- statistics
def poisson_binomial(ps: Sequence[float]) -> list[float]:
    """P(k successes) for independent Bernoulli(p_i) trials, k = 0..n (exact, O(n^2))."""
    pmf = [1.0]
    for p in ps:
        nxt = [0.0] * (len(pmf) + 1)
        for k, v in enumerate(pmf):
            nxt[k] += v * (1 - p)
            nxt[k + 1] += v * p
        pmf = nxt
    return pmf


def central_range(pmf: Sequence[float], mass: float = MASS) -> tuple[int, int]:
    """The counts from the lower to the upper ``(1 - mass) / 2`` quantile of a pmf.

    Both quantiles are the smallest count whose cumulative probability reaches them, so
    the range holds at least ``mass`` of the distribution (discrete counts rarely hit
    it exactly).
    """
    tail = (1 - mass) / 2
    total, lo = 0.0, None
    for k, v in enumerate(pmf):
        total += v
        if lo is None and total >= tail - 1e-12:
            lo = k
        if total >= 1 - tail - 1e-12:
            return lo if lo is not None else k, k
    return lo or 0, len(pmf) - 1


@dataclass
class Point:
    """One point of a calibration plot: forecast x, observed share y, its bar."""

    x: float
    y: float
    lo: float  # the consistency bar, as shares
    hi: float
    n: int
    hits: int  # resolved Yes, or outcomes below the quantile
    tip: str = ""


def _bin(p: float, bins: int = 10) -> int:
    return min(max(int(p * bins + 1e-9), 0), bins - 1)


def reliability(forecasts: Sequence[tuple[float, bool]], bins: int = 10) -> list[Point]:
    """Binary forecasts ``(p, resolved yes)`` in equal probability bins; empty bins dropped."""
    groups: list[list[tuple[float, bool]]] = [[] for _ in range(bins)]
    for p, yes in forecasts:
        groups[_bin(p, bins)].append((p, yes))
    out = []
    for g in groups:
        if not g:
            continue
        ps = [p for p, _y in g]
        hits = sum(1 for _p, y in g if y)
        lo, hi = central_range(poisson_binomial(ps))
        out.append(Point(sum(ps) / len(ps), hits / len(g), lo / len(g), hi / len(g),
                         len(g), hits))
    return out


def quantile_calibration(pits: Sequence[float], levels: Sequence[float] = LEVELS) -> list[Point]:
    """For each level q: the share of outcomes at or below the forecast's q-quantile."""
    n = len(pits)
    out = []
    for q in levels:
        hits = sum(1 for v in pits if v <= q)
        lo, hi = central_range(poisson_binomial([q] * n))
        out.append(Point(q, hits / n, lo / n, hi / n, n, hits))
    return out


# ------------------------------------------------------------------- the plot
W, L, R, T, P = 340, 46, 14, 26, 280  # width, left/right/top margins, plot side


def _x(v: float) -> float:
    return L + v * P


def _y(v: float) -> float:
    return T + (1 - v) * P


def plot(points: list[Point], xlabel: str, ylabel: str, aria: str,
         strip: list[tuple[float, float, int, str]] | None = None) -> str:
    """A square calibration plot; ``strip`` is ``(x0, x1, count, tip)`` bars under it."""
    strip_h = 28 if strip else 0
    base = T + P  # the plot's bottom edge
    sb = base + 6 + strip_h  # the strip's bottom edge
    height = sb + 40
    out = [f'<svg viewBox="0 0 {W} {height}" role="img" aria-label="{_e(aria)}">']
    for i in range(6):
        v = i / 5
        cls = "axis" if i == 0 else "grid"
        out.append(f'<line class="{cls}" x1="{_f(_x(v))}" x2="{_f(_x(v))}" y1="{T}" y2="{base}"/>')
        out.append(f'<line class="{cls}" x1="{L}" x2="{L + P}" y1="{_f(_y(v))}" y2="{_f(_y(v))}"/>')
        out.append(f'<text x="{L - 6}" y="{_f(_y(v) + 4)}" text-anchor="end">{i * 20} %</text>')
        out.append(f'<text x="{_f(_x(v))}" y="{sb + 15}" text-anchor="middle">{i * 20} %</text>')
    out.append(f'<text x="{L + P / 2}" y="{sb + 33}" text-anchor="middle">{_e(xlabel)}</text>')
    # Above the axis, read across: a rotated title would crowd the tick labels.
    out.append(f'<text x="2" y="{T - 12}">{_e(ylabel)}</text>')
    out.append(f'<line class="diag" x1="{_x(0)}" y1="{_y(0)}" x2="{_x(1)}" y2="{_y(1)}"/>')
    if strip:
        top = max(c for _a, _b, c, _t in strip) or 1
        for a, b, c, tip in strip:
            h = c / top * strip_h
            out.append(f'<rect class="strip" x="{_f(_x(a) + 1)}" y="{_f(sb - h)}" '
                       f'width="{_f(_x(b) - _x(a) - 2)}" height="{_f(h)}" rx="2" '
                       f'data-tip="{_e(tip)}"/>')
        out.append(f'<line class="axis" x1="{L}" x2="{L + P}" y1="{sb}" y2="{sb}"/>')
    for pt in points:
        top, h = _y(pt.hi), _y(pt.lo) - _y(pt.hi)
        if h < 3:  # a bar of no width still shows where it is
            top, h = top - (3 - h) / 2, 3
        out.append(f'<rect class="cbar" x="{_f(_x(pt.x) - 4)}" y="{_f(top)}" '
                   f'width="8" height="{_f(h)}" rx="4"/>')
    for pt in points:
        out.append(f'<circle class="hit" cx="{_f(_x(pt.x))}" cy="{_f(_y(pt.y))}" r="14" '
                   f'data-tip="{_e(pt.tip)}"/>')
        out.append(f'<circle class="dot" cx="{_f(_x(pt.x))}" cy="{_f(_y(pt.y))}" r="5"/>')
    out.append("</svg>")
    return "\n".join(out)


def _key(strip: bool) -> str:
    items = [("k-dot", "observed"), ("k-bar", "90 % range if calibrated"),
             ("k-diag", "perfect calibration")]
    if strip:
        items.append(("k-strip", "forecasts per bin"))
    return '<div class="ckey">' + "".join(
        f'<span><i class="{c}"></i>{_e(t)}</span>' for c, t in items) + "</div>"


def _table(head: Sequence[str], rows: list[Sequence[str]]) -> str:
    return ('<details><summary>Table</summary><div class="wrap"><table><thead><tr>'
            + "".join(f"<th>{_e(h)}</th>" for h in head) + "</tr></thead><tbody>"
            + "".join("<tr>" + "".join(f'<td class="n">{_e(c)}</td>' for c in r) + "</tr>"
                      for r in rows)
            + "</tbody></table></div></details>")


def binary_card(forecasts: Sequence[tuple[float, bool]]) -> str:
    head = ('<h3>Binary questions</h3><p class="hdesc">Resolved binary forecasts in '
            "tenths of probability: each group's mean forecast against the share that "
            "resolved Yes.</p>")
    if not forecasts:
        return head + '<p class="muted">No resolved binary question yet.</p>'
    pts = reliability(forecasts)
    counts = [0] * 10
    for p, _yes in forecasts:
        counts[_bin(p)] += 1
    strip = [(i / 10, (i + 1) / 10, n,
              f"{n} forecast{'s' if n != 1 else ''}\n{i * 10}–{i * 10 + 10} %")
             for i, n in enumerate(counts)]
    for pt in pts:
        pt.tip = (f"{_p(pt.y)} resolved Yes ({pt.hits} of {pt.n})\n"
                  f"mean forecast {pt.x * 100:.1f} %\n"
                  f"if calibrated, 90 % of the time {_p(pt.lo)} – {_p(pt.hi)}")
    ps = [p for p, _y in forecasts]
    yes = sum(1 for _p_, y in forecasts if y)
    lo, hi = central_range(poisson_binomial(ps))
    note = (f"{len(forecasts)} resolved binary questions. The forecasts add up to "
            f"{sum(ps):.1f} expected Yes; {yes} resolved Yes (a calibrated forecaster: "
            f"{lo}–{hi}, 90 % of the time).")
    rows = [(f"{pt.x * 100:.1f} %", pt.n, f"{pt.hits} ({_p(pt.y)})",
             f"{_p(pt.lo)} – {_p(pt.hi)}") for pt in pts]
    aria = (f"Reliability diagram of {len(forecasts)} binary forecasts: {yes} resolved Yes "
            f"against {sum(ps):.1f} expected")
    return (head + _key(True)
            + plot(pts, "forecast probability", "resolved Yes", aria, strip)
            + f'<p class="hnote">{_e(note)}</p>'
            + _table(("Mean forecast", "Forecasts", "Resolved Yes", "If calibrated"), rows))


def numeric_card(pits: Sequence[float]) -> str:
    head = ('<h3>Numeric and discrete questions</h3><p class="hdesc">For each quantile '
            "of the submitted distribution (its 10 %, 20 %, … point): the share of outcomes "
            "that fell below it. Above the diagonal at the left and below it at the "
            "right means intervals too narrow; the reverse, too wide.</p>")
    if not pits:
        return head + '<p class="muted">No resolved numeric or discrete question yet.</p>'
    pts = quantile_calibration(pits)
    for pt in pts:
        pt.tip = (f"{_p(pt.y)} of outcomes below ({pt.hits} of {pt.n})\n"
                  f"the forecast's {pt.x * 100:.0f} % quantile\n"
                  f"if calibrated, 90 % of the time {_p(pt.lo)} – {_p(pt.hi)}")
    n = len(pits)
    cover = []
    for width in (0.5, 0.8):
        a = (1 - width) / 2
        k = sum(1 for v in pits if a < v <= 1 - a)
        lo, hi = central_range(poisson_binomial([width] * n))
        cover.append(f"{_p(k / n)} inside the middle {_p(width)} "
                     f"(calibrated: {_p(lo / n)} – {_p(hi / n)})")
    note = (f"{n} resolved numeric and discrete questions. Outcomes {cover[0]}; "
            f"{cover[1]}.")
    rows = [(f"{pt.x * 100:.0f} %", f"{pt.hits} ({_p(pt.y)})", f"{_p(pt.lo)} – {_p(pt.hi)}")
            for pt in pts]
    aria = f"Quantile calibration of {n} numeric forecasts"
    return (head + _key(False)
            + plot(pts, "quantile of the forecast", "outcomes below it", aria)
            + f'<p class="hnote">{_e(note)}</p>'
            + _table(("Quantile", "Outcomes below", "If calibrated"), rows))


def section(binary: Sequence[tuple[float, bool]], pits: Sequence[float]) -> str:
    """The whole section: ``binary`` is ``(p_yes, resolved yes)``; ``pits`` the PITs."""
    return "\n".join([
        "<details open><summary><h2>Calibration</h2></summary>",
        '<div class="cal">',
        f'<div class="calcard">{binary_card(binary)}</div>',
        f'<div class="calcard">{numeric_card(pits)}</div>',
        "</div></details>",
    ])
