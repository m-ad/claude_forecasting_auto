#!/usr/bin/env python3
"""The results page's **Per-question distributions**: histograms in a tabbed box.

Built by ``scripts/build_page.py`` from its question rows, no network. One histogram is
visible at a time; tabs switch between them:

1. **Peer score**: the official Metaculus spot peer score of each resolved question,
   with a line at 0 (the other forecasters' average).
2. **Brier score**, with a second toggle by kind: binary, numeric (the ranked
   probability score) and multiple choice. They are three different scores on two
   scales, so they are never pooled into one histogram or one median.
3. **Calibration** of numeric and discrete forecasts: the probability integral
   transform (PIT), the submitted CDF at the outcome. Calibrated forecasts give a flat
   histogram, drawn as a dotted line (Dawid 1984; Gneiting, Balabdaoui & Raftery 2007):
   a U shape means intervals too narrow, a hump too wide, a slope a biased median.
4. **Turns** and 5. **Web searches** per question, summed over its served sessions.
6. **Cost**: the API-equivalent cost per question.

Each carries a solid line at the median, dashed lines at the quartiles and a wash
between them (the interquartile range, IQR: the middle half of the questions).

The charts are plain HTML and CSS, not SVG: bars are percent-sized boxes, so a chart
fills any width and its text keeps its size on a phone, where a scaled SVG would
shrink it. On a narrow screen the tab bar scrolls sideways, its cut edge faded. Without
JavaScript every panel is shown, one under the other.

Binning: the Freedman-Diaconis width ``2 IQR n^(-1/3)`` (Freedman & Diaconis 1981),
snapped down to 1, 2, 2.5 or 5 times a power of ten (whole numbers for counts; down,
because the rule is coarse for the skewed samples here) and held between ``MIN_BINS``
and ``MAX_BINS`` bins; a non-negative measure's axis starts at 0. A tail of an
unbounded measure reaching past Tukey's "far out" fences (``Q1 - 3 IQR``,
``Q3 + 3 IQR``) is pooled in one hatched end bar, so a few outliers do not squeeze the
bulk into two bars. Brier scores are bounded and never pooled; the PIT has fixed tenths.
Quartiles interpolate linearly between order statistics (Hyndman & Fan 1996 type 7,
numpy's default).
"""

from __future__ import annotations

import html
import math
from collections.abc import Callable, Sequence
from dataclasses import dataclass
from typing import Any

MIN_BINS, MAX_BINS = 5, 24
ALT = ' class="alt"'
FAR_OUT = 3.0  # Tukey's fences for "far out", in IQRs beyond the quartiles

# The bars take the violet of the page palette (light / dark steps), which no other
# chart on the page uses, so no colour there means a model here.
CSS = r"""
:root{--hbar:#6250d6;--hband:rgba(29,29,27,.07)}
@media (prefers-color-scheme:dark){:root{--hbar:#9085e9;--hband:rgba(236,235,230,.08)}}
.hbox{background:var(--card);border:1px solid var(--line);border-radius:8px;margin:10px 0}
.tabs,.seg{display:none}html.js .tabs{display:flex}html.js .seg{display:inline-flex}
html.js .tabpanel:not(.on){display:none}html.js .nojs{display:none}
.tabs{gap:4px;padding:0 8px;border-bottom:1px solid var(--line);overflow-x:auto;
scrollbar-width:none}.tabs::-webkit-scrollbar{display:none}
.tabs.more-r{-webkit-mask-image:linear-gradient(to left,transparent,#000 48px);
mask-image:linear-gradient(to left,transparent,#000 48px)}
.tabs.more-l{-webkit-mask-image:linear-gradient(to right,transparent,#000 48px);
mask-image:linear-gradient(to right,transparent,#000 48px)}
.tabs.more-l.more-r{-webkit-mask-image:linear-gradient(to right,transparent,#000 48px,
#000 calc(100% - 48px),transparent);mask-image:linear-gradient(to right,transparent,
#000 48px,#000 calc(100% - 48px),transparent)}
.tabs [role=tab],.seg [role=tab]{appearance:none;font:inherit;cursor:pointer;
color:var(--muted);background:none;border:0;white-space:nowrap}
.tabs [role=tab]{padding:12px 14px 10px;min-height:44px;font-weight:500;
border-bottom:2px solid transparent;margin-bottom:-1px}
.tabs [role=tab]:hover,.seg [role=tab]:hover{color:var(--fg)}
.tabs [role=tab][aria-selected=true]{color:var(--fg);border-bottom-color:var(--accent)}
.seg{flex-wrap:wrap;gap:2px;padding:3px;margin:0 0 12px;background:var(--head);
border-radius:8px}
.seg [role=tab]{padding:6px 12px;min-height:34px;border-radius:6px;font-size:.88rem}
.seg [role=tab][aria-selected=true]{color:var(--fg);background:var(--card);
box-shadow:0 1px 2px rgba(0,0,0,.14)}
[role=tab]:focus-visible{outline:2px solid var(--accent);outline-offset:-3px;border-radius:6px}
[role=tab],.hb{-webkit-tap-highlight-color:transparent}
.tabpanel{padding:14px 16px 12px}.tabpanel .tabpanel{padding:0}
.tabpanel:focus-visible{outline:2px solid var(--accent);outline-offset:-2px}
.hdesc{margin:0 0 10px;color:var(--muted);font-size:.88rem}
.hkey{display:flex;flex-wrap:wrap;gap:4px 18px;margin:0 0 10px;font-size:.88rem}
.hkey b{font-variant-numeric:tabular-nums}
.hkey i{display:inline-block;width:12px;height:12px;margin-right:6px;vertical-align:-1px}
.hkey i.m{width:2px;margin:0 11px 0 5px;background:var(--fg)}
.hkey i.q{width:18px;background:var(--hband);border:0 dashed var(--fg);border-width:0 2px}
.hkey i.u{width:18px;height:0;border-top:2px dotted var(--fg);vertical-align:3px}
.hplot{--hh:220px;display:grid;grid-template-columns:2.6em minmax(0,1fr);
grid-template-rows:auto var(--hh) auto;font-size:.8rem;color:var(--muted);
padding-right:12px}
.hyt{grid-column:1/3;margin:0 0 8px}
.hy{position:relative}
.hy span{position:absolute;right:8px;transform:translateY(50%);
font-variant-numeric:tabular-nums}
.harea{position:relative;border-bottom:1px solid var(--axis)}
.harea>*{position:absolute}
.hg{left:0;right:0;border-top:1px solid var(--grid)}
.hz{top:0;bottom:0;margin-left:-.5px;border-left:1px solid var(--axis)}
.hiqr{top:0;bottom:0;background:var(--hband)}
.hbins{inset:0;display:flex;align-items:flex-end}
.hb{flex:1 1 0;height:100%;padding:0 1px;display:flex;align-items:flex-end}
.hb i{display:block;width:100%;background:var(--hbar);border-radius:4px 4px 0 0}
.hb.pool i{background:repeating-linear-gradient(135deg,var(--hbar) 0 2px,transparent 2px 5px);
box-shadow:inset 0 0 0 1.5px var(--hbar)}
.hb:hover i{opacity:.75}
.hl,.hu{pointer-events:none}
.hl{top:0;bottom:0;width:0;margin-left:-1px;border-left:2px solid var(--fg)}
.hl.q{border-left-style:dashed;opacity:.8}
.hu{left:0;right:0;margin-bottom:-1px;border-top:2px dotted var(--fg)}
.hx{grid-column:2;position:relative;height:2.1em}
.hx span{position:absolute;top:7px;transform:translateX(-50%);white-space:nowrap;
font-variant-numeric:tabular-nums}
.hx span::before{content:"";position:absolute;left:50%;top:-7px;height:4px;
border-left:1px solid var(--axis)}
.hnote{margin:4px 0 0;color:var(--muted);font-size:.82rem}.xs{display:none}
@media (max-width:560px){.tabs [role=tab]{flex:1 0 auto;padding:12px 10px 10px}
.xl,.hx .alt{display:none}.xs{display:inline}.tabpanel{padding:12px 12px 10px}.hplot{--hh:170px}}
"""

# Tabs per the WAI-ARIA authoring practices: arrow keys, Home and End move between the
# tabs of one list, selection follows focus. Nested lists work alike, each on its own.
# A tab bar wider than the screen scrolls; the faded edge says which way there is more.
# The leading semicolon: this follows another script that ends in a call.
TAB_JS = r"""
;(function(){document.querySelectorAll("[role=tablist]").forEach(function(list){
var tabs=Array.prototype.filter.call(list.children,function(t){return t.getAttribute("role")==="tab"});
function edges(){list.classList.toggle("more-l",list.scrollLeft>1);
list.classList.toggle("more-r",list.scrollLeft+list.clientWidth<list.scrollWidth-1)}
function pick(t,focus){tabs.forEach(function(o){var on=o===t;o.setAttribute("aria-selected",on?"true":"false");
o.tabIndex=on?0:-1;document.getElementById(o.getAttribute("aria-controls")).classList.toggle("on",on)});
if(focus){t.focus()}var a=t.offsetLeft,b=a+t.offsetWidth;
if(a<list.scrollLeft){list.scrollLeft=a-48}else if(b>list.scrollLeft+list.clientWidth){
list.scrollLeft=b-list.clientWidth+48}}
tabs.forEach(function(t,i){t.addEventListener("click",function(){pick(t,false)});
t.addEventListener("keydown",function(e){
var k={ArrowRight:i+1,ArrowLeft:i-1,Home:0,End:tabs.length-1}[e.key];
if(k===undefined){return}e.preventDefault();pick(tabs[(k+tabs.length)%tabs.length],true)})});
list.addEventListener("scroll",edges,{passive:true});window.addEventListener("resize",edges);
edges()})})();
"""

# Set in <head>, before anything renders: the tab CSS applies only with JavaScript on,
# so a page without it shows every panel instead of a dead tab bar.
HEAD_JS = 'document.documentElement.className+=" js"'


def _e(value: Any) -> str:
    return html.escape(str(value), quote=True)


def _pct(x: float) -> str:
    return f"{x:.3f}".rstrip("0").rstrip(".")


# ------------------------------------------------------------------- statistics
def quantile(sorted_values: Sequence[float], q: float) -> float:
    """Linear interpolation between order statistics (type 7, numpy's default)."""
    pos = (len(sorted_values) - 1) * q
    i = math.floor(pos)
    j = min(i + 1, len(sorted_values) - 1)
    return sorted_values[i] + (sorted_values[j] - sorted_values[i]) * (pos - i)


@dataclass
class Summary:
    n: int
    q1: float
    median: float
    q3: float
    mean: float
    lo: float
    hi: float


def summarize(values: Sequence[float]) -> Summary:
    """Quartiles, mean and range of a non-empty sample."""
    v = sorted(values)
    return Summary(len(v), quantile(v, 0.25), quantile(v, 0.5), quantile(v, 0.75),
                   sum(v) / len(v), v[0], v[-1])


@dataclass
class Bins:
    """Bins ``[lo + i step, lo + (i + 1) step)``, the last closed, between pooled tails."""

    lo: float
    step: float
    counts: list[int]
    over: int = 0  # values >= cap, drawn as one more bar on the right
    under: int = 0  # values < lo, drawn as one more bar on the left

    @property
    def cap(self) -> float:
        return self.lo + self.step * len(self.counts)

    @property
    def slots(self) -> int:
        return len(self.counts) + (1 if self.over else 0) + (1 if self.under else 0)

    def slot(self, v: float) -> float:
        """Where a value sits, in bar widths from the left edge of the plot."""
        return min(max((v - self.lo) / self.step, 0), len(self.counts)) + (
            1 if self.under else 0
        )


def _steps(integer: bool) -> list[float]:
    """Every candidate bin width, ascending: 1, 2, 2.5, 5 times a power of ten."""
    out = [f * 10.0**e for e in range(-4, 7) for f in (1, 2, 2.5, 5)]
    return [s for s in out if not integer or (s >= 1 and s == int(s))]


def bin_values(values: Sequence[float], *, integer: bool = False, bounded: bool = False,
               fixed: tuple[float, float, float] | None = None) -> Bins:
    """Histogram bins for a non-empty sample (rules in the module docstring).

    ``fixed`` is ``(lo, hi, step)``: those bins exactly, every value clamped into them.
    """
    if fixed:
        lo, hi, step = fixed
        n = round((hi - lo) / step)
        counts = [0] * n
        for v in values:
            counts[min(max(int((v - lo) / step + 1e-9), 0), n - 1)] += 1
        return Bins(lo, step, counts)
    one = 1 if integer else 0  # whole numbers: the maximum needs a bin of its own
    s = summarize(values)
    iqr = s.q3 - s.q1
    hi_fence, lo_fence = s.q3 + FAR_OUT * iqr, s.q1 - FAR_OUT * iqr
    pool_hi = not bounded and s.hi > hi_fence
    pool_lo = not bounded and s.lo < 0 and s.lo < lo_fence
    top = hi_fence if pool_hi else s.hi
    start = 0.0 if s.lo >= 0 else lo_fence if pool_lo else s.lo
    span = max(top + one - start, 1e-9)

    raw = 2 * iqr * s.n ** (-1 / 3) or span / 10
    steps = _steps(integer)
    k = max([i for i, st in enumerate(steps) if st <= raw * (1 + 1e-9)] or [0])
    while k + 1 < len(steps) and span / steps[k] > MAX_BINS:
        k += 1
    while k > 0 and span / steps[k - 1] <= MAX_BINS and span / steps[k] < MIN_BINS:
        k -= 1
    step = steps[k]

    def edge(v: float) -> float:  # the bin edge at or below v
        return math.floor(v / step + 1e-9) * step

    lo = edge(start)
    under = sum(1 for v in values if v < lo) if pool_lo else 0
    if pool_lo and not under:  # the fence fell in the first bin: nothing left to pool
        lo = edge(s.lo)
    n = max(1, math.ceil((top + one - lo) / step - 1e-9))
    over = sum(1 for v in values if v >= lo + n * step) if pool_hi else 0
    if pool_hi and not over:
        n = max(1, math.ceil((s.hi + one - lo) / step - 1e-9))
    cap = lo + n * step
    counts = [0] * n
    for v in values:
        if (under and v < lo) or (over and v >= cap):
            continue
        counts[min(max(int((v - lo) / step + 1e-9), 0), n - 1)] += 1
    return Bins(lo, step, counts, over, under)


def _ystep(peak: float) -> int:
    """A whole-number gridline step giving at most four intervals above 0."""
    for m in (1, 2, 5, 10, 20, 25, 50, 100, 200, 250, 500, 1000):
        if peak / m <= 4:
            return m
    return math.ceil(peak / 4)


# ------------------------------------------------------------------- rendering
@dataclass
class Metric:
    """One histogram: what is counted, and how its values read."""

    name: str  # what the chart's accessible name says it counts
    values: list[float]
    describe: str  # the line above the chart
    population: str  # "resolved binary questions" etc., after the count
    fmt: Callable[[float], str]  # a statistic: median, quartiles, mean, range
    tick: Callable[[float, int], str]  # an axis label, with its decimals
    integer: bool = False
    bounded: bool = False
    unit: str = ""  # after a whole-number range in a tooltip: "25–29 turns"
    fixed: tuple[float, float, float] | None = None  # (lo, hi, step), see bin_values
    uniform: bool = False  # draw the flat line a calibrated sample would follow


def _decimals(step: float) -> int:
    return next(d for d in range(4) if abs(round(step, d) - step) < 1e-9 or d == 3)


def _x_labels(b: Bins, m: Metric) -> list[tuple[float, str, bool]]:
    """``(percent from the left, text, alt)``: alt labels are dropped on a phone."""
    # Every k-th edge, at most seven intervals, preferring a round spacing (1, 2 or 5
    # times a power of ten: 0.1 rather than 0.125), and on multiples of it, so 0 is one.
    fits = [k for k in (1, 2, 4, 5, 10, 20, 40, 50, 100) if len(b.counts) / k <= 7] or [100]

    def round_(k: int) -> bool:
        lead = k * b.step / 10 ** math.floor(math.log10(k * b.step))
        return any(abs(lead - r) < 1e-6 for r in (1, 2, 5, 10))

    per = next((k for k in fits if round_(k)), fits[0])
    d = _decimals(per * b.step)
    first = round(b.lo / b.step)
    out = []
    for i in range(len(b.counts) + 1):
        if (first + i) % per or (b.over and i == len(b.counts)) or (b.under and i == 0):
            continue  # off the spacing, or where a pooled bar's own label stands
        v = b.lo + i * b.step
        # On a phone every other label goes, keeping 0 and its even multiples.
        out.append((b.slot(v) / b.slots * 100, m.tick(v, d), round(v / b.step / per) % 2 == 1))
    if len(out) <= 4:
        out = [(x, t, False) for x, t, _a in out]
    if b.under:
        out.insert(0, (0.5 / b.slots * 100, "< " + m.tick(b.lo, d), False))
    if b.over:
        out.append(((b.slots - 0.5) / b.slots * 100, "≥ " + m.tick(b.cap, d), False))
    return out


def _bin_text(b: Bins, i: int, m: Metric, s: Summary) -> str:
    """What bar ``i`` (counting a pooled low bar as 0) holds, for its tooltip."""
    d = _decimals(b.step)
    if b.under and i == 0:
        return f"below {m.tick(b.lo, d)} (down to {m.fmt(s.lo)})"
    i -= 1 if b.under else 0
    if i == len(b.counts):
        return f"{m.tick(b.cap, d)} or more (up to {m.fmt(s.hi)})"
    a = b.lo + i * b.step
    if m.integer:
        first, last = round(a), round(a + b.step - 1)
        span = f"{first}" if last == first else f"{first}–{last}"
        return f"{span} {m.unit}".strip()
    end = "to" if i == len(b.counts) - 1 and not b.over else "to under"
    return f"{m.fmt(a)} {end} {m.fmt(a + b.step)}"


def histogram(m: Metric) -> str:
    """One histogram with its key and note, or a line saying there is nothing yet."""
    if not m.values:
        return f'<p class="hdesc">{_e(m.describe)}</p><p class="muted">No {_e(m.population)} yet.</p>'
    s = summarize(m.values)
    b = bin_values(m.values, integer=m.integer, bounded=m.bounded, fixed=m.fixed)
    counts = [*([b.under] if b.under else []), *b.counts, *([b.over] if b.over else [])]
    flat = s.n / len(b.counts)
    peak = max(*counts, flat if m.uniform else 0)
    ystep = _ystep(peak)
    ytop = ystep * math.ceil(peak / ystep)

    def x(v: float) -> str:
        return _pct(b.slot(v) / b.slots * 100)

    label = (f"Histogram of {m.name}: {s.n} {m.population}, median {m.fmt(s.median)}, "
             f"interquartile range {m.fmt(s.q1)} to {m.fmt(s.q3)}")
    key = [
        f'<span><i class="m"></i>median <b>{_e(m.fmt(s.median))}</b></span>',
        (f'<span><i class="q"></i>quartiles <b>{_e(m.fmt(s.q1))} – {_e(m.fmt(s.q3))}</b>'
         ' <span class="muted">(middle half)</span></span>'),
    ]
    if m.uniform:
        key.append(f'<span><i class="u"></i>if calibrated <b>{flat:.1f}</b> per bar</span>')
    out = [
        f'<p class="hdesc">{_e(m.describe)}</p>',
        '<div class="hkey">', *key, "</div>",
        f'<div class="hplot" role="img" aria-label="{_e(label)}">',
        '<div class="hyt">questions</div><div class="hy">',
        *(f'<span style="bottom:{_pct(t / ytop * 100)}%">{t}</span>'
          for t in range(0, ytop + 1, ystep)),
        '</div><div class="harea">',
        *(f'<i class="hg" style="bottom:{_pct(t / ytop * 100)}%"></i>'
          for t in range(ystep, ytop + 1, ystep)),
    ]
    if b.lo < 0 < b.cap:  # the line every peer score is measured from
        out.append(f'<i class="hz" style="left:{x(0)}%"></i>')
    out += [
        (f'<i class="hiqr" style="left:{x(s.q1)}%;'
         f'width:{_pct(float(x(s.q3)) - float(x(s.q1)))}%"></i>'),
        '<div class="hbins">',
    ]
    for i, c in enumerate(counts):
        share = f"{c / s.n * 100:.0f} %"
        tip = f"{c} question{'s' if c != 1 else ''} · {share}\n{_bin_text(b, i, m, s)}"
        pooled = (b.under and i == 0) or (b.over and i == len(counts) - 1)
        out.append(f'<span class="{"hb pool" if pooled else "hb"}" data-tip="{_e(tip)}">'
                   f'<i style="height:{_pct(c / ytop * 100)}%"></i></span>')
    out.append("</div>")
    if m.uniform:
        out.append(f'<i class="hu" style="bottom:{_pct(flat / ytop * 100)}%"></i>')
    out += [
        f'<i class="hl q" style="left:{x(s.q1)}%"></i>',
        f'<i class="hl q" style="left:{x(s.q3)}%"></i>',
        f'<i class="hl" style="left:{x(s.median)}%"></i>',
        '</div><div class="hx">',
        *(f'<span{ALT if alt else ""} style="left:{_pct(p)}%">{_e(t)}</span>'
          for p, t, alt in _x_labels(b, m)),
        "</div></div>",
    ]
    note = (f"{s.n} {m.population}. Mean {m.fmt(s.mean)}, "
            f"range {m.fmt(s.lo)} – {m.fmt(s.hi)}.")
    d = _decimals(b.step)
    tails = [t for t in (f"the {b.under} below {m.tick(b.lo, d)}" if b.under else "",
                         f"the {b.over} at or above {m.tick(b.cap, d)}" if b.over else "")
             if t]
    if tails:
        bars = "bars pool" if len(tails) == 2 else "bar pools"
        far = "tails" if len(tails) == 2 else "tail"
        note += (f" The hatched {bars} {' and '.join(tails)} "
                 f"(the far {far}, past the quartiles ± {FAR_OUT:g} IQR).")
    out.append(f'<p class="hnote">{_e(note)}</p>')
    return "\n".join(out)


def tabs(group: str, label: str, items: Sequence[tuple[str, str, str]],
         seg: bool = False) -> str:
    """A tab list and its panels, the first selected; ``items`` is ``(key, tab, body)``.

    A tab's text may carry markup (``xl`` spans are dropped on a phone, ``xs`` spans
    shown only there); a panel repeats it as a heading only for a page without
    JavaScript, which shows every panel.
    """
    out = [f'<div class="{"seg" if seg else "tabs"}" role="tablist" aria-label="{_e(label)}">']
    for i, (key, tab, _body) in enumerate(items):
        out.append(
            f'<button type="button" role="tab" id="t-{group}-{key}" '
            f'aria-controls="p-{group}-{key}" aria-selected="{"true" if i == 0 else "false"}" '
            f'tabindex="{0 if i == 0 else -1}">{tab}</button>'
        )
    out.append("</div>")
    for i, (key, tab, body) in enumerate(items):
        out.append(
            f'<div class="tabpanel{" on" if i == 0 else ""}" role="tabpanel" '
            f'id="p-{group}-{key}" aria-labelledby="t-{group}-{key}" tabindex="0">'
            f'<h3 class="nojs">{tab}</h3>{body}</div>'
        )
    return "\n".join(out)


def _brier(v: float, d: int = 3) -> str:
    return f"{v:.{d}f}"


def _peer(v: float, d: int = 1) -> str:
    text = f"{v:+.{d}f}"
    return "0" if float(text) == 0 else text.replace("-", "−")


def _count(v: float, d: int = 0) -> str:
    return f"{v:,.0f}" if float(v).is_integer() else f"{v:,.1f}"


def _usd(v: float, d: int = 2) -> str:
    return f"${v:,.{2 if d else 0}f}"


def section(brier: dict[str, list[float]], turns: list[float], searches: list[float],
            cost: list[float], peer: Sequence[float] = (),
            pit: Sequence[float] = ()) -> str:
    """The whole section: ``brier`` maps ``binary``/``ranked``/``multi-class`` to scores."""
    used = "closed or resolved questions with recorded usage"
    kinds = [
        ("binary", "Binary", "resolved binary questions",
         "Binary questions: (p − y)², from 0 (certain and right) to 1."),
        ("ranked", "Numeric", "resolved numeric and discrete questions",
         ("Numeric and discrete questions: the ranked probability score, the mean Brier "
          "score of the thresholds “value ≤ x” over the submitted CDF, 0 to 1.")),
        ("multi-class", "Multiple choice", "resolved multiple-choice questions",
         "Multiple-choice questions: Σ(pₖ − yₖ)² over the options, 0 to 2."),
    ]
    sub = tabs("brier", "Brier score by question type", [
        (key.replace("-", ""), tab, histogram(Metric(
            f"the Brier score, {tab.lower()} questions", brier.get(key, []), desc, pop,
            _brier, _brier, bounded=True)))
        for key, tab, pop, desc in kinds
    ], seg=True)
    brier_body = (
        '<p class="hdesc">Brier score of the submitted forecast; lower is better. The '
        "three kinds are different scores, so each has its own histogram.</p>" + sub
    )
    items = [
        ("peer", 'Peer<span class="xl"> score</span>', histogram(Metric(
            "the peer score", list(peer),
            ("Official Metaculus spot peer score per resolved question: a log score "
             "relative to the other forecasters on it, so 0 (the grey line) is their "
             "average; higher is better."),
            "resolved questions with an official score", _peer, _peer))),
        ("brier", 'Brier<span class="xl"> score</span>', brier_body),
        ("pit", "Calibration", histogram(Metric(
            "the PIT of numeric forecasts", list(pit),
            ("Numeric and discrete questions: the submitted CDF at the outcome (the "
             "probability integral transform, PIT). Calibrated forecasts spread evenly, "
             "along the dotted line, with quartiles near 0.25 and 0.75. A U shape means "
             "intervals too narrow; a hump, too wide; a slope, a biased median."),
            "resolved numeric and discrete questions with a submitted CDF", _brier,
            _brier, bounded=True, fixed=(0.0, 1.0, 0.1), uniform=True))),
        ("turns", "Turns", histogram(Metric(
            "turns per question", turns, "Agent turns per question, summed over its served "
            "Claude Code sessions.", used, _count, _count, integer=True, unit="turns"))),
        ("searches", '<span class="xl">Web searches</span><span class="xs">Searches</span>',
         histogram(Metric(
            "web searches per question", searches, "Web searches per question, summed over "
            "its served Claude Code sessions.", used, _count, _count, integer=True,
            unit="searches"))),
        ("cost", "Cost", histogram(Metric(
            "API-equivalent cost per question", cost, "API-equivalent cost per question "
            "(USD), summed over its Claude Code sessions.", used, _usd, _usd))),
    ]
    return "\n".join([
        "<details open><summary><h2>Per-question distributions</h2></summary>",
        '<div class="hbox">',
        tabs("hist", "Per-question distributions", items),
        "</div></details>",
    ])
