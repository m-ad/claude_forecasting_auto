"""Project 7 Jan 2027 all-India max demand from known Dec 2026 days via four past winters.

Values (GW) are the India:MaximumDemand column of R. Andrew's Grid-India compilation.
"""
import datetime as dt

import numpy as np

W = {
    2022: "186.105 186.106 188.893 189.554 185.904 193.394 191.821 197.495 199.071 200.443 200.239 193.642 196.582 200.999 201.523 202.624 203.629 205.031 195.090 201.159 205.253 203.708 205.676 203.593 203.656 201.494 205.154 205.291 206.839 205.996 204.646 202.900",
    2023: "200.564 202.697 199.275 194.911 203.058 204.239 207.427 206.140 209.760 206.815 201.253 206.421 210.024 212.097 211.417 213.620 209.381 205.249 207.953 209.524 210.785 208.037 210.777 211.224 203.047 204.828 207.039 212.121 215.228 219.800 217.645 207.217",
    2024: "210.497 205.080 212.807 217.258 217.753 219.721 224.169 218.790 211.807 216.168 218.812 220.225 218.593 210.819 197.742 199.497 210.780 214.787 214.654 215.044 221.646 219.312 213.661 223.964 228.072 227.199 226.967 230.846 226.006 214.043 220.650 215.557",
    2025: "214.183 220.255 224.344 226.989 227.084 230.406 229.251 226.534 230.405 231.308 236.096 236.036 239.059 232.606 226.172 236.595 239.690 241.201 232.792 236.304 235.487 227.444 236.715 239.195 238.321 238.817 245.416 239.438 231.726 240.682 243.313 237.882",
}
# Day-of-week factor: Sat about -1 %, Sun about -3.5 %, Mon about -0.5 % against Tue-Fri.
DOW = [0.995, 1, 1, 1, 1, 0.99, 0.965]


def adj(d: dt.date, v: float) -> float:
    """Return the value on a Tue-Fri basis."""
    return v / DOW[d.weekday()]


cur = {16: 246.428, 18: 253.068, 19: 250.258, 25: 250.758, 26: 247.432}
cur_a = {k: adj(dt.date(2026, 12, k), v) for k, v in cur.items()}
all5 = np.mean(list(cur_a.values()))
last2 = np.mean([cur_a[25], cur_a[26]])
print("current level, weekday basis: 5 days %.1f, last two %.1f" % (all5, last2))
r5, r2, r10 = [], [], []
for y, s in W.items():
    vals = [float(x) for x in s.split()]
    ser = {}
    for i, v in enumerate(vals):
        d = dt.date(y, 12, 14) + dt.timedelta(i)
        ser[d] = adj(d, v)
    b5 = np.mean([ser[dt.date(y, 12, k)] for k in cur])
    b2 = np.mean([ser[dt.date(y, 12, k)] for k in (25, 26)])
    tgt = [ser[dt.date(y + 1, 1, k)] for k in range(5, 11)]
    r5.append([t / b5 for t in tgt])
    r2.append([t / b2 for t in tgt])
    print(y, "5-day ratio 7 Jan %.3f, mean 5-10 Jan %.3f | 25-26 Dec ratio 7 Jan %.3f, mean %.3f"
          % (r5[-1][2], np.mean(r5[-1]), r2[-1][2], np.mean(r2[-1])))
    # 12-day-ahead persistence errors from every two-day base in the winter
    ks = sorted(ser)
    for i in range(1, len(ks) - 12):
        r10.append(ser[ks[i + 12]] / np.mean([ser[ks[i]], ser[ks[i - 1]]]))
p5, p2 = np.ravel(r5) * all5, np.ravel(r2) * last2
q = [5, 10, 25, 50, 75, 90, 95]
print("5-day base ", np.percentile(p5, q).round(1))
print("25-26 base ", np.percentile(p2, q).round(1))
print("pooled     ", np.percentile(np.r_[p5, p2], q).round(1))
print("12-day-ahead ratios", np.percentile(r10, q).round(3))
for k in cur:
    d = dt.date(2025, 12, 14) + dt.timedelta(k - 14)
    v25 = adj(d, float(W[2025].split()[k - 14]))
    print("yoy", k, "%.1f %%" % (100 * (cur_a[k] / v25 - 1)))
