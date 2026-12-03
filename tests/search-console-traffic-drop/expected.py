#!/usr/bin/env python3
"""Recalculate the numbers of expected.md from the files in input/.

Standard library only. Run from any directory:

    python3 -I tests/search-console-traffic-drop/expected.py

Each line prints the computed value, the value written in expected.md and OK or MISMATCH.
Exit code 1 if any number does not match. Rules: skills/search-console-traffic-drop/SKILL.md, Step 4.
"""
import csv
import sys
from datetime import date, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
IN = HERE / "input"
SITE = "https://www.northtrail.example"
BRAND = ("northtrail", "north trail")
results = []
LC, PC, LI, PI = "Last 3 months Clicks", "Previous 3 months Clicks", "Last 3 months Impressions", "Previous 3 months Impressions"
LP, PP = "Last 3 months Position", "Previous 3 months Position"


def read(rel):
    with open(IN / rel, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check(label, computed, expected):
    ok = computed == expected
    results.append(ok)
    print(f"{'OK      ' if ok else 'MISMATCH'}  {label}: computed {computed}, expected {expected}")


clicks = {date.fromisoformat(r["Date"]): int(r["Clicks"]) for r in read("gsc-performance/Dates.csv")}
ga = {date(int(r["Date"][:4]), int(r["Date"][4:6]), int(r["Date"][6:])): int(r["Sessions"]) for r in read("ga4-organic-sessions-daily.csv")}
first, last = min(clicks), max(clicks)


def mean(series, a, n):
    return sum(series[a + timedelta(days=k)] for k in range(n)) / n


def total(series, a, b):
    return sum(series[a + timedelta(days=k)] for k in range((b - a).days + 1))


# ---- Layer 1: start dates ----
steps = []
d = first + timedelta(days=28)
while d + timedelta(days=13) <= last:
    base = mean(clicks, d - timedelta(days=28), 28)
    if mean(clicks, d, 7) <= 0.9 * base and mean(clicks, d + timedelta(days=7), 7) <= 0.9 * base:
        steps.append((d.isoformat(), round(base, 1), round(mean(clicks, d, 7), 1), round(mean(clicks, d + timedelta(days=7), 7), 1)))
        d += timedelta(days=28)
    else:
        d += timedelta(days=1)
for s in steps:
    print("   step", s)
check("step start dates", [s[0] for s in steps], ["2026-09-10", "2026-10-17"])

# main step = the one the user named (mid-October)
start = date.fromisoformat(steps[-1][0])
b0, b1 = start - timedelta(days=28), start - timedelta(days=1)
a1 = last
a0 = a1 - timedelta(days=27)
cb, ca = total(clicks, b0, b1), total(clicks, a0, a1)
gb, gaa = total(ga, b0, b1), total(ga, a0, a1)
check("windows before / after", (b0.isoformat(), b1.isoformat(), a0.isoformat(), a1.isoformat()),
      ("2026-09-19", "2026-10-16", "2026-10-30", "2026-11-26"))
check("Search Console clicks before / after / change %", (cb, ca, round(100 * (ca / cb - 1), 1)), (4235, 3449, -18.6))
check("GA4 organic sessions before / after / change %", (gb, gaa, round(100 * (gaa / gb - 1), 1)), (4530, 3696, -18.4))
gap = round(100 * (ca / cb - 1) - 100 * (gaa / gb - 1), 1)
check("gap in percentage points (over 10 = suspect tracking)", abs(gap) <= 10, True)
y = timedelta(days=364)
lb, la = total(clicks, b0 - y, b1 - y), total(clicks, a0 - y, a1 - y)
check("same windows last year: before / after / change %", (lb, la, round(100 * (la / lb - 1), 1)), (4463, 4451, -0.3))
unexpl = round(100 * (ca / cb - 1) - 100 * (la / lb - 1), 1)
check("unexplained change after season, points", unexpl, -18.3)
print("   L1", cb, ca, round(100 * (ca / cb - 1), 1), gb, gaa, round(100 * (gaa / gb - 1), 1), "gap", gap, "LY", lb, la, round(100 * (la / lb - 1), 1), "unexpl", unexpl)

# first step (September) on its own windows
s0 = date.fromisoformat(steps[0][0])
c1b = total(clicks, s0 - timedelta(days=28), s0 - timedelta(days=1))
c1a = total(clicks, s0 + timedelta(days=7), s0 + timedelta(days=34))
print("   step 1: 28 days before", c1b, "28 days from day 8", c1a, round(100 * (c1a / c1b - 1), 1))
l1b = total(clicks, s0 - timedelta(days=28) - y, s0 - timedelta(days=1) - y)
l1a = total(clicks, s0 + timedelta(days=7) - y, s0 + timedelta(days=34) - y)
print("   step 1 last year", l1b, l1a, round(100 * (l1a / l1b - 1), 1))
check("step 1: clicks 28 days before / 28 days from day 8 / change %", (c1b, c1a, round(100 * (c1a / c1b - 1), 1)), (4793, 4238, -11.6))
check("step 1 same windows last year / change %", (l1b, l1a, round(100 * (l1a / l1b - 1), 1)), (4448, 4466, 0.4))

# ---- Layer 2: segments (3-month compare) ----
pages = read("gsc-performance/Pages.csv")
siteL = sum(int(r[LC]) for r in pages)
siteP = sum(int(r[PC]) for r in pages)
site_ch = siteL / siteP - 1
check("site clicks from Pages.csv last / previous / %", (siteL, siteP, round(100 * site_ch, 1)), (13120, 15899, -17.5))
lost = siteP - siteL
sec = {}
for r in pages:
    path = r["Top pages"].replace(SITE, "")
    s = "/" if path == "/" else "/" + path.strip("/").split("/")[0] + "/"
    a = sec.setdefault(s, [0, 0])
    a[0] += int(r[LC]); a[1] += int(r[PC])
seg = []
for s, (l, p) in sorted(sec.items(), key=lambda kv: kv[1][0] - kv[1][1]):
    share_lost = (p - l) / lost
    share_before = p / siteP
    carries = (p - l) >= 20 and share_lost >= 1.5 * share_before
    seg.append((s, p, l, round(100 * (l / p - 1), 1), round(100 * share_lost, 1), round(100 * share_before, 1), carries))
for x in seg:
    print("   section", x)
check("sections that carry the drop", [x[0] for x in seg if x[6]], ["/blog/", "/products/"])
for name, f in (("Country", "gsc-performance/Countries.csv"), ("Device", "gsc-performance/Devices.csv")):
    rows = read(f)
    moves = all(abs(100 * (int(r[LC]) / int(r[PC]) - 1) - 100 * site_ch) <= 5 for r in rows)
    print("  ", name, [(r[name], round(100 * (int(r[LC]) / int(r[PC]) - 1), 1)) for r in rows])
    check(f"every {name.lower()} moves with the site (within 5 points)", moves, True)
q = read("gsc-performance/Queries.csv")
bL = sum(int(r[LC]) for r in q if any(b in r["Top queries"] for b in BRAND))
bP = sum(int(r[PC]) for r in q if any(b in r["Top queries"] for b in BRAND))
nL = sum(int(r[LC]) for r in q) - bL
nP = sum(int(r[PC]) for r in q) - bP
check("brand change % / non-brand change %", (round(100 * (bL / bP - 1), 1), round(100 * (nL / nP - 1), 1)), (4.5, -27.5))

# ---- Layer 3: losers ----
thr = max(20, 0.01 * siteP)
noidx = {r["URL"] for r in read("gsc-indexing/noindex.csv")}
nf = {r["URL"] for r in read("gsc-indexing/not-found-404.csv")}
losers = []
for r in pages:
    lc, pc = int(r[LC]), int(r[PC])
    if pc and pc - lc >= thr and lc / pc - 1 <= -0.30:
        li, pi, lp, pp = int(r[LI]), int(r[PI]), float(r[LP]), float(r[PP])
        u = r["Top pages"]
        if u in noidx or u in nf:
            reading = "needs_validation"
        elif lp - pp > 1:
            reading = "rankings lost"
        elif li / pi - 1 <= -0.30 and abs(lp - pp) <= 1:
            reading = "demand fell"
        else:
            reading = "CTR fell"
        losers.append((u.replace(SITE, ""), pc, lc, round(100 * (lc / pc - 1)), round(100 * (li / pi - 1)), pp, lp, reading))
losers.sort(key=lambda x: x[2] - x[1])
for x in losers:
    print("   loser", x)
check("losers and readings", [(x[0], x[7]) for x in losers], [
    ("/products/trekking-poles-carbon", "rankings lost"), ("/blog/how-to-layer-for-hiking", "CTR fell"),
    ("/collections/hiking-sandals", "demand fell"), ("/blog/day-hike-packing-list", "needs_validation"),
    ("/blog/hiking-boot-sizing-guide", "needs_validation"), ("/blog/old-tent-guide", "needs_validation")])
blog_noidx = sorted(u.replace(SITE, "") for u in noidx if "/blog/" in u)
check("noindexed blog pages", len(blog_noidx), 6)
ni_P = sum(int(r[PC]) for r in pages if r["Top pages"] in noidx)
ni_L = sum(int(r[LC]) for r in pages if r["Top pages"] in noidx)
check("noindexed blog pages clicks previous / last", (ni_P, ni_L), (2699, 1713))

print()
print(f"{sum(results)} of {len(results)} numbers match")
sys.exit(0 if all(results) else 1)
