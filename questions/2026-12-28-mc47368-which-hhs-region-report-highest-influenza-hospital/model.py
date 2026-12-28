"""Monte Carlo: which HHS region has the top flu admission rate in MMWR week 52 (ending 2027-01-02).

Relative two-week growth over the holidays is regressed on last-week momentum plus a shrunken
region effect, from the four seasons with NHSN regional data. Only relative growth matters for
an argmax, so everything is demeaned within season.
"""
import numpy as np

R = [f"R{i}" for i in range(1, 11)]
# admissions: (momentum start, base week ~Dec 17-21, week ending ~Jan 2)
S = {
    2022: ([1219, 2298, 2193, 3140, 4154, 3715, 1436, 553, 3675, 1589],
           [1407, 2365, 1832, 2496, 4051, 3067, 1455, 596, 2515, 1763],
           [1469, 1827, 1847, 2636, 3613, 2773, 1285, 681, 2294, 1011]),
    2023: ([266, 709, 545, 1889, 862, 1171, 231, 244, 1366, 186],
           [416, 1104, 805, 2453, 1199, 1624, 259, 357, 1822, 225],
           [915, 2125, 2261, 5621, 2818, 2913, 612, 734, 3138, 525]),
    2024: ([217, 1076, 602, 1910, 864, 1163, 220, 271, 2698, 567],
           [258, 1624, 1049, 3213, 1728, 1976, 490, 409, 4348, 1020],
           [1206, 4930, 3637, 8186, 5699, 4174, 1581, 1438, 7386, 1386]),
    2025: ([596, 2735, 1242, 2355, 1383, 1417, 206, 422, 631, 147],
           [1233, 4504, 2233, 4823, 3041, 2520, 524, 796, 1063, 320],
           [2863, 5907, 5829, 9487, 7976, 3966, 1873, 1568, 2292, 758]),
}
prev = np.array([5.14, 6.91, 7.44, 7.04, 6.30, 7.28, 4.40, 5.52, 5.34, 4.05])
now = np.array([4.65, 6.91, 7.41, 6.30, 6.20, 8.30, 5.06, 6.48, 6.79, 3.80])
# Region 1 is depressed by 42 % reporting in Massachusetts; put MA back near its Dec 12 rate.
now[0] = 5.4

X, Y = [], []
for a, b, c in S.values():
    m = np.log(np.array(b) / np.array(a))
    g = np.log(np.array(c) / np.array(b))
    X.append(m - m.mean())
    Y.append(g - g.mean())
X, Y = np.array(X), np.array(Y)
print("relative 2-week log growth by season\n", R, "\n", Y.round(2))
rng = np.random.default_rng(1)
m0 = np.log(now / prev)
m0 -= m0.mean()
for shrink in (0.3, 0.6, 0.8):
    for beta in (0.0, 0.5, 1.0):
        resid = Y - beta * X
        eff = shrink * resid.mean(0)
        sd = (resid - eff).std()
        mu = np.log(now) + beta * m0 + eff
        for s in (0.15, sd):
            z = mu + s * rng.standard_t(5, size=(200000, 10)) / np.sqrt(5 / 3)
            p = np.bincount(z.argmax(1), minlength=10) / 200000
            print(shrink, beta, round(s, 2), dict(zip(R, p.round(3))))
