"""Bridge model: member-state PPI (domestic) -> euro area aggregate, November 2026."""
import numpy as np
from scipy.optimize import minimize

C = "DE IT FR ES NL BE AT IE FI PT GR SK SI HR LT LV EE LU CY BG".split()
# judgemental prior weights (%), pulled towards the data by the fit below
W0 = np.array([30, 19.5, 17, 12, 5, 3.6, 3, 1.7, 1.8, 1.8, 1.7, 1.1, .5, .6, .5, .3, .25, .2, .1, .7])
# m/m, Jul-Dec 2025 (4 Feb 2026 release), Jan-Apr 2026 (5 Aug), May-Oct 2026 (3 Dec)
M = {
 "DE": [-.1,-.3,-.1,.2,.0,-.3,-.6,-.5,2.5,1.2,.2,-.3,1.1,1.1,2.0,1.4],
 "IT": [.6,-.7,.2,-.4,1.3,-.9,2.0,-.8,5.9,.1,-.5,.0,3.0,3.1,3.6,2.3],
 "FR": [.5,-.3,-.1,.1,2.8,.2,.6,-.3,1.9,-2.0,-.2,-.5,1.4,1.0,1.8,1.3],
 "ES": [.9,-.6,-.5,.5,-.4,.3,.6,-3.0,6.2,2.0,1.0,.1,3.1,3.0,4.2,1.7],
 "NL": [1.0,-.9,.0,.3,.3,-1.1,1.6,-.3,2.4,2.0,1.9,-1.7,.0,1.7,1.7,1.7],
 "BE": [.3,.4,.2,-.2,.8,.4,1.7,.3,2.1,2.4,.7,-1.2,.9,1.9,1.7,2.1],
 "AT": [.5,-.8,.1,.2,.5,-.5,.0,.1,1.8,.5,.2,-.1,.6,1.3,1.7,2.0],
 "IE": [1.3,-.7,-.3,1.4,4.4,-2.8,4.0,-2.6,5.0,.4,2.8,-1.5,4.3,1.3,2.1,4.0],
 "FI": [.4,1.9,-.7,.7,.3,-1.6,6.9,2.7,-5.3,2.2,.8,-1.0,-1.6,2.6,2.6,-.8],
 "PT": [.4,-.7,-.4,.3,-.4,.5,-.2,-1.7,3.0,2.1,.8,.4,1.2,1.1,2.2,1.2],
 "GR": [.0,-.1,.0,-.2,1.6,-1.0,.0,1.5,5.2,.3,-.2,-1.3,1.1,1.7,3.9,4.7],
 "SK": [2.8,1.3,-.3,-1.0,-.9,.3,-.6,.2,-1.0,2.1,-.4,1.1,1.8,2.1,1.5,-.5],
 "SI": [-.1,.5,-.4,.2,.8,.2,.3,.4,.1,.3,.4,.6,.4,.3,.5,.2],
 "HR": [.6,.3,.2,-.1,.6,-.4,-.2,3.8,.9,2.7,-2.1,-.1,-.1,1.7,3.1,.3],
 "LT": [.5,-.5,.3,.4,1.1,-.8,1.3,1.5,7.1,1.2,.7,-1.7,1.8,1.1,4.2,1.1],
 "LV": [-.1,1.0,.0,1.5,.4,-.9,3.2,.3,-3.9,-.1,1.9,.7,-1.1,1.0,2.2,1.4],
 "EE": [-1.0,5.4,.7,1.3,.4,-3.0,13.7,.1,-12.3,-.8,1.8,.9,-3.3,3.3,2.3,1.2],
 "LU": [1.5,.1,.1,-.2,-.2,.0,-3.5,.4,.4,.5,.9,-.2,5.3,.3,.0,-.3],
 "CY": [-.2,-.1,.2,-.2,-.6,.2,-.6,.0,-.6,.3,3.2,.3,1.6,.2,2.4,.4],
 "BG": [5.7,-.5,-.7,4.6,1.6,1.4,7.1,.2,-2.5,1.2,.4,-1.3,.6,3.3,4.6,3.6],
}
EA = np.array([.5,-.4,-.1,.1,.8,-.3,.7,-.6,3.4,.6,.2,-.3,1.7,1.9,2.6,1.7])
# y/y May-Oct 2026
Y = {
 "DE": [2.3,1.9,3.1,4.6,6.7,8.1], "IT": [9.1,6.8,9.3,13.5,17.4,20.6], "FR": [3.1,2.7,3.6,5.0,6.9,8.2],
 "ES": [10.5,7.0,9.4,13.2,18.5,20.0], "NL": [8.1,5.6,4.5,7.3,9.1,10.6], "BE": [9.0,8.3,8.8,10.5,12.2,14.8],
 "AT": [2.3,2.4,2.4,4.7,6.4,8.3], "IE": [10.0,11.4,14.8,17.1,19.9,23.0], "FI": [8.2,7.1,4.9,5.7,9.2,7.6],
 "PT": [5.5,4.2,5.0,6.7,9.5,10.5], "GR": [7.7,5.8,7.0,8.9,13.2,18.8], "SK": [2.9,3.7,2.7,3.5,5.3,5.9],
 "SI": [2.9,3.3,3.9,3.7,4.6,4.7], "HR": [7.8,6.4,5.6,7.1,10.1,10.5], "LT": [13.0,11.4,12.9,14.6,19.0,19.8],
 "LV": [1.4,3.4,2.3,2.3,4.6,4.4], "EE": [.7,5.6,3.1,1.0,2.6,2.5], "LU": [-6.2,-6.5,-3.1,-3.0,-3.1,-.1],
 "CY": [2.0,2.0,3.8,4.0,6.3,7.0], "BG": [19.3,18.2,12.5,16.8,22.9,21.8],
}
EY = np.array([5.9,4.6,5.9,8.3,11.2,13.1])
m = np.array([M[c] for c in C]).T
y = np.array([Y[c] for c in C]).T
# levels relative to Oct 2025 (index of month before each m/m observation); obs 3 = Oct 2025
lev = np.vstack([np.ones(len(C)), np.cumprod(1 + m / 100, axis=0)])
lev = lev / lev[4]


def pred_m(w: np.ndarray) -> np.ndarray:
    x = w * lev[:-1]
    return (x * m).sum(1) / x.sum(1)


def pred_y(w: np.ndarray) -> np.ndarray:
    base = w * lev[11 - 0 - 11 + 0] * 0 + w  # weights at Oct-2025 prices
    return (base * y).sum(1) / base.sum()


def loss(lw: np.ndarray, lam: float) -> float:
    w = np.exp(lw)
    return (((pred_m(w) - EA) / .06) ** 2).sum() + (((pred_y(w) - EY) / .10) ** 2).sum() \
        + lam * (((lw - np.log(W0)) / .2) ** 2).sum()


# November 2026 m/m inputs (mean, sd); sd reflects published vs guessed
N = {"DE": (.4, .05), "IT": (.3, .06), "FR": (2.6, .05), "ES": (-.9, .1), "NL": (.6, 1.2), "BE": (.1, .3),
     "AT": (.7, .7), "IE": (13, 4), "FI": (.6, 1.0), "PT": (-.3, .3), "GR": (0, 2.0), "SK": (.9, .6),
     "SI": (.8, .3), "HR": (.6, .4), "LT": (.5, 1.2), "LV": (1.5, .4), "EE": (4.3, 1.5), "LU": (0, 1),
     "CY": (0, 1), "BG": (1.5, 2)}
nm = np.array([N[c][0] for c in C])
ns = np.array([N[c][1] for c in C])
b25 = np.array([M[c][4] for c in C])
rng = np.random.default_rng(1)
# leave-one-month-out backtest of the m/m bridge (complete country data, revised vintage)
lab = "7/25 8 9 10 11 12 1/26 2 3 4 5 6 7 8 9 10".split()


def loss_m(lw: np.ndarray, k: int) -> float:
    e = np.delete(pred_m(np.exp(lw)) - EA, k)
    return ((e / .06) ** 2).sum() + (((lw - np.log(W0)) / .2) ** 2).sum()


loo = []
for k in range(len(EA)):
    ww = np.exp(minimize(loss_m, np.log(W0), args=(k,), method="L-BFGS-B", options={"maxfun": 200000}).x)
    loo.append((lab[k], float(EA[k]), round(float(pred_m(ww)[k]), 2)))
print("LOO (month, actual, predicted):", loo)
print("LOO RMSE", np.sqrt(np.mean([(a - p) ** 2 for _, a, p in loo])).round(3))
for lam in (.3, 1, 5, 1e4):
    r = minimize(loss, np.log(W0), args=(lam,), method="L-BFGS-B", options={"maxfun": 200000})
    w = np.exp(r.x)
    w = w / w.sum()
    print("lam", lam, dict(zip(C, (100 * w).round(1))))
    print(" m/m resid", (EA - pred_m(w)).round(2), "sd", (EA - pred_m(w)).std().round(3))
    print(" y/y resid", (EY - pred_y(w)).round(2))
    s = nm + ns * rng.standard_normal((40000, len(C)))
    a = w * (1 + y[-1] / 100)
    mm = (a * s).sum(1) / a.sum()
    # route 1: chain from the published 13.1 with the euro area base month (+0.8 EA21)
    y1 = 100 * (1.131 * (1 + mm / 100) / 1.008 - 1)
    # route 2: change in weighted country y/y added to 13.1
    yn = 100 * ((1 + y[-1] / 100) * (1 + s / 100) / (1 + b25 / 100) - 1)
    wn = w * (1 + b25 / 100)
    y2 = 13.1 + (wn * yn).sum(1) / wn.sum() - pred_y(w)[-1]
    q = [5, 10, 25, 50, 75, 90, 95]
    print(" m/m", np.percentile(mm, q).round(2), "\n y1", np.percentile(y1, q).round(2),
          "\n y2", np.percentile(y2, q).round(2))
