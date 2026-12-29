"""Empirical frequency of >=1 counted eruption day in d+9..d+11, conditional on recent activity.

Day lists come from JMA's yearly eruption tables (2021-2026). A few Showa days are included.
Aug-Oct 2026 is treated as censored (after 31 Jul) because it was a sustained active phase.
"""
from datetime import date, timedelta

import numpy as np

D = {
    2021: "1:4,11,12,13,15,17,18,20,25,26,28,30,31;2:2,4,5,6,7,8,10,11,14,15,16,21,24,25,28;3:1,5,6,7,9,10,12,13,14,15,17,20,23,25,26,27,29,30;4:4,5,7,9,10,11,12,13,14,15,17,18,19,20,21,22,23,24,25,26,27,28,30;5:1,2,3,4,5,6;6:29;7:28;9:19,23,24,26;10:8;11:2,18,19,25;12:2,10,21,22,28",
    2022: "1:1,7,18,28;2:13,15;5:3,15,17;6:27,28,29;7:17,22,23,24,25,26,27,28,30,31;8:1,2,3,4,5,7,8,9,10,11,12,13,14,15,22;9:7,8,9,10,11,13,14,15,16,18,21,23,24,27,29,30;10:1,2,3,5,6,8,9,10,11,12,15,16,17,18,19,20,23,24,27;11:2,3,4,6,10,15,16,17,19,20,21;12:2,3,5,7,8,9,10,14,17,21,22,24,27,29",
    2023: "1:2,3,8,9,14,18,19,21,24,28;2:3,7,8,9,11,12,14,15,16,17,19,20,21,22,26,27,28;3:1,3,4,5,6,7,8,10,11,14,18,19,20,21,22,27,28,29;4:17;5:2,3,7,8,9,11,12,14,17,18,22,24,25,26,28;6:4,5,7,16,17,22;7:11,13,16,17,25;8:4,9,13,31;9:9,11,13;10:4,11,12,13,14,15,16,17,18,19,20,21,24,25,30,31;11:1,2,11,13,17,20,21,22;12:10",
    2024: "1:9,18,27;2:8,14,16,17,24,27;3:2,3,9,10,11,13,15,16,18;4:10;5:5,15,18,20,22,24;6:20;7:2,4,8,10,14,20,23,27,28,29;8:3,6,7,8,9,12,18,21;9:1,16,26;10:11,13,15,18;11:1,18,20,23;12:20,21,22,23,27,29,30,31",
    2025: "1:1,2,3,4,5,6,7,8,12,15,17,19,20,21,22,23,24,25,26,27,30,31;2:3,4,6,8,9,11,15,16,21,23,24,27;3:2,4,6,7,8,9,10,11,13,16,22,23,25,27,30;4:1,2,3,4,5,7,13,21,29;5:15,16,17,18,19,20,21,22,23,29,30;6:1,2;7:6,7,9,10,13,17,18,27,28,29,30;8:2,22,23,24,25,26,27,28,30;10:2,6;11:8,10,16,17,18,19,21,24,27,28,30;12:2,3,4,5,6,7,8,9,10,11,13",
    2026: "1:6,16,18,19;2:25;4:9,10,11,12,13,18,19,20,21;5:5,8,22,29,30,31;6:7,8,11,21;7:12,13,21,23,24,25,26,27,28,29,31",
}
days = {date(y, int(m.split(":")[0]), int(x)) for y, s in D.items()
        for m in s.split(";") for x in m.split(":")[1].split(",")}
start, end = date(2021, 1, 1), date(2026, 7, 31)
allday = [start + timedelta(i) for i in range((end - start).days + 1)]


def hit(d: date) -> bool:
    """True when any eruption day falls 9-11 days after d."""
    return any(d + timedelta(k) in days for k in (9, 10, 11))


def before(d: date, n: int) -> int:
    """Eruption days in the n days before d (exclusive)."""
    return sum(d - timedelta(k) in days for k in range(1, n + 1))


ok = [d for d in allday if d + timedelta(11) <= end]
print("unconditional", np.mean([hit(d) for d in ok]), len(ok))
e = [d for d in ok if d in days]
print("after eruption day", np.mean([hit(d) for d in e]), len(e))
for n in (10, 14, 18, 21, 27):
    c = [d for d in e if d - timedelta(n) >= start and before(d, n) == 0]
    print("eruption after quiet >=", n, sum(hit(d) for d in c), len(c),
          [(str(d), int(hit(d))) for d in c] if n >= 14 else "")
c = [d for d in e if d - timedelta(28) >= start and before(d, 28) <= 2]
print("eruption day, <=2 eruption days in prior 28", sum(hit(d) for d in c), len(c))
# any window position 5-15 days after, to use more of the sparse conditional sample
c = [d for d in e if d - timedelta(18) >= start and before(d, 18) == 0]
print("quiet>=18, windows starting d+6..d+13", np.mean(
    [any(d + timedelta(s + k) in days for k in range(3)) for d in c for s in range(6, 14)]))
