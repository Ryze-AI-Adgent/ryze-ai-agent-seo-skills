#!/usr/bin/env python3
"""Recalculate the numbers of expected.md from the files in input/.

Standard library only. Run from any directory:

    python3 -I tests/search-console-seo-audit/expected.py

Each line prints the value computed from the data, the value written in expected.md and OK or
MISMATCH. The exit code is 1 if any number does not match. The rules are the ones in
skills/search-console-seo-audit/SKILL.md (Step 4, checks A to H).
"""
import csv
import statistics
import sys
from datetime import date, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
IN = HERE / "input"
SITE = "https://www.northtrail.example"
BRAND = ("northtrail", "north trail")
L0, L1 = date(2026, 8, 27), date(2026, 11, 26)
P0, P1 = date(2026, 5, 27), date(2026, 8, 26)
results = []


def read(rel):
    with open(IN / rel, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check(label, computed, expected):
    ok = computed == expected
    results.append(ok)
    print(f"{'OK      ' if ok else 'MISMATCH'}  {label}: computed {computed}, expected {expected}")


def pct(s):
    return float(s.rstrip("%")) / 100


LC, PC, LI, PI = "Last 3 months Clicks", "Previous 3 months Clicks", "Last 3 months Impressions", "Previous 3 months Impressions"
LP, PP = "Last 3 months Position", "Previous 3 months Position"

# ---- totals ----
dates = {r["Date"]: int(r["Clicks"]) for r in read("gsc-performance/Dates.csv")}
def total(a, b):
    t, d = 0, a
    while d <= b:
        t += dates[d.isoformat()]
        d += timedelta(days=1)
    return t
site_L, site_P = total(L0, L1), total(P0, P1)
check("site clicks last 3 months (Dates.csv)", site_L, 13120)
check("site clicks previous 3 months", site_P, 15899)
check("site change %", round(100 * (site_L / site_P - 1), 1), -17.5)
queries = read("gsc-performance/Queries.csv")
q_L = sum(int(r[LC]) for r in queries)
check("share of clicks covered by query rows %", round(100 * q_L / site_L), 79)
brand = [r for r in queries if any(b in r["Top queries"] for b in BRAND)]
nonbrand = [r for r in queries if r not in brand]
bL, bP = sum(int(r[LC]) for r in brand), sum(int(r[PC]) for r in brand)
check("brand clicks last / previous", (bL, bP), (4090, 3915))

# ---- A. indexing ----
reasons = {r["Reason"]: int(r["Pages"]) for r in read("gsc-indexing/Critical issues.csv")}
check("not indexed URLs, all reasons", sum(reasons.values()), 689)
pages = {r["Top pages"]: r for r in read("gsc-performance/Pages.csv")}
sitemap = {r["URL"] for r in read("sitemap-urls.csv")}
noidx = [r["URL"] for r in read("gsc-indexing/noindex.csv")]
crit_noidx = [u for u in noidx if (u in pages and int(pages[u][PC]) > 0) or u in sitemap]
check("noindex URLs that had clicks or are in the sitemap", len(crit_noidx), 6)
check("previous-period clicks of those noindex pages", sum(int(pages[u][PC]) for u in crit_noidx if u in pages), 2699)
check("last-period clicks of those noindex pages", sum(int(pages[u][LC]) for u in crit_noidx if u in pages), 1713)
nf = [r["URL"] for r in read("gsc-indexing/not-found-404.csv")]
nf_crit = [u for u in nf if (u in pages and int(pages[u][PC]) > 0) or u in sitemap]
check("404 URLs with clicks or in sitemap", [u.replace(SITE, "") for u in nf_crit], ["/blog/old-tent-guide"])
check("5xx URLs", reasons["Server error (5xx)"], 2)
soft = [r["URL"] for r in read("gsc-indexing/soft-404.csv")]
check("soft 404 URLs in sitemap", sum(u in sitemap for u in soft), 5)
crawled = [r["URL"] for r in read("gsc-indexing/crawled-not-indexed.csv")]
check("crawled not indexed: filter URLs / tag pages / static files / old products",
      (sum("?color=" in u for u in crawled), sum("/blog/tag/" in u for u in crawled),
       sum("/_next/static/" in u for u in crawled), sum("/products/" in u for u in crawled)), (168, 18, 20, 6))
check("crawled not indexed URLs in sitemap", sum(u in sitemap for u in crawled), 24)

# ---- B. losing pages ----
thr = max(20, 0.01 * site_P)
check("loser threshold in clicks (max of 20 and 1% of previous site clicks)", round(thr), 159)
losers = []
for u, r in pages.items():
    lc, pc = int(r[LC]), int(r[PC])
    if pc > 0 and (pc - lc) >= thr and (lc / pc - 1) <= -0.30:
        losers.append((u.replace(SITE, ""), pc, lc, pc - lc, round(100 * (lc / pc - 1)),
                       int(r[LI]), int(r[PI]), float(r[LP]), float(r[PP])))
losers.sort(key=lambda x: -x[3])
check("losers (page, clicks before, now, lost, %)", [x[:5] for x in losers], [
    ("/products/trekking-poles-carbon", 1394, 341, 1053, -76),
    ("/blog/how-to-layer-for-hiking", 1012, 462, 550, -54),
    ("/collections/hiking-sandals", 669, 155, 514, -77),
    ("/blog/day-hike-packing-list", 850, 526, 324, -38),
    ("/blog/hiking-boot-sizing-guide", 512, 318, 194, -38),
    ("/blog/old-tent-guide", 175, 8, 167, -95),
])
for x in losers:
    print("   loser", x)

highlighted = set(crit_noidx) | set(nf_crit) | {SITE + losers[0][0]}
highlighted_loss = sum(int(pages[url][PC]) - int(pages[url][LC]) for url in highlighted)
check("observed loss for highlighted pages (period / per month)", (highlighted_loss, round(highlighted_loss / 3)), (2206, 735))

# ---- C. CTR yardstick ----
nb100 = [r for r in nonbrand if int(r[LI]) >= 100]
groups = {"1-2": (1, 2), "2-3": (2, 3), "3-4": (3, 4), "4-6": (4, 6), "6-10": (6, 10.0001)}
med = {}
for g, (a, b) in groups.items():
    vals = [int(r[LC]) / int(r[LI]) for r in nb100 if a <= float(r[LP]) < b]
    med[g] = (round(100 * statistics.median(vals), 2), len(vals))
check("group medians % (and query counts)", med, {"1-2": (19.44, 5), "2-3": (12.59, 12), "3-4": (8.86, 4), "4-6": (5.23, 6), "6-10": (2.7, 6)})
for g, v in med.items():
    print("   group", g, v)
flags = []
for r in nb100:
    pos = float(r[LP])
    for g, (a, b) in groups.items():
        if a <= pos < b:
            m = med[g][0] / 100
            c = int(r[LC]) / int(r[LI])
            if c < m / 2 and int(r[LI]) >= 200:
                missed = int(r[LI]) * (m - c)
                flags.append((r["Top queries"], pos, round(100 * c, 2), g, round(missed), round(missed / 3)))
flags.sort(key=lambda x: -x[4])
for f in flags:
    print("   C flag", f)
check("C flags (query, missed per month)", [(f[0], f[5]) for f in flags], [("how to clean hiking boots", 125), ("how to layer for hiking", 118), ("best hiking boots", 96), ("layering system hiking", 31), ("insulated water bottle", 22)])

# ---- D. near the top ----
top3 = [int(r[LC]) / int(r[LI]) for r in nb100 if 1 <= float(r[LP]) < 3]
y13 = statistics.median(top3)
check("yardstick median CTR positions 1 to under 3 % (n)", (round(100 * y13, 2), len(top3)), (12.73, 17))
print("   yardstick 1-3", round(100 * y13, 2), len(top3))
flagged_c = {f[0] for f in flags}
loser_pages = {x[0] for x in losers}
pairs = read("gsc-query-page-pairs.csv")
top_imp = {}
qpage = {}
for p in pairs:
    qpage.setdefault(p["Query"], []).append(p["Landing page"].replace(SITE, ""))
near = []
for r in nb100:
    pos = float(r[LP])
    if 4 <= pos <= 20:
        c = int(r[LC]) / int(r[LI])
        gain = int(r[LI]) * (y13 - c)
        q = r["Top queries"]
        tag = "C" if q in flagged_c else ("B" if any(pg in loser_pages for pg in qpage.get(q, [])) else "")
        near.append((q, "/".join(qpage.get(q, ["?"])), pos, int(r[LI]), round(gain), round(gain / 3), tag))
near.sort(key=lambda x: -x[4])
for n in near:
    print("   D", n)
check("D top 5 without B or C overlap (query, gained per month)", [(n[0], n[5]) for n in near if not n[6]][:5],
      [("ultralight tent 2 person", 82), ("hiking gps watch", 79), ("hiking pants women", 61), ("hiking boots", 61), ("hiking backpack 30l", 49)])
check("D queries in total / overlapping B / overlapping C", (len(near), sum(n[6] == "B" for n in near), sum(n[6] == "C" for n in near)), (15, 3, 1))

# ---- E. cannibalisation ----
by_q = {}
for p in pairs:
    if any(b in p["Query"] for b in BRAND):
        continue
    by_q.setdefault(p["Query"], []).append((p["Landing page"].replace(SITE, ""), int(p[LI]), int(p[LC])))
canni = []
for q, rows in by_q.items():
    if len(rows) < 2:
        continue
    ti, tc = sum(x[1] for x in rows), sum(x[2] for x in rows)
    big = [x for x in rows if x[1] / ti >= 0.20]
    if len(big) >= 2 and all(x[2] / tc < 0.80 for x in rows):
        canni.append((q, [(x[0], round(100 * x[1] / ti, 1), round(100 * x[2] / tc, 1)) for x in rows]))
check("E competing queries", canni, [("best hiking boots", [("/blog/best-hiking-boots", 56.7, 55.6), ("/collections/hiking-boots", 43.3, 44.4)])])

# ---- F. page checks from the crawl ----
crawl = read("crawl-pages.csv")


def words(text):
    out = set()
    for w in text.lower().replace("'s", "").replace("|", " ").replace(":", " ").split():
        out.add(w[:-1] if w.endswith("s") and len(w) > 3 else w)
    return out


top_q = {}
for p in pairs:
    if any(b in p["Query"] for b in BRAND):
        continue
    if p["Landing page"] not in top_q or int(p[LI]) > top_imp[p["Landing page"]]:
        top_q[p["Landing page"]] = p["Query"]
        top_imp[p["Landing page"]] = int(p[LI])
descs = {}
for r in crawl:
    descs.setdefault(r["Meta Description 1"], []).append(r["Address"].replace(SITE, ""))
faults = []
for r in crawl:
    u = r["Address"].replace(SITE, "")
    if r["Status Code"] != "200":
        faults.append((u, f"status {r['Status Code']}"))
        continue
    if "noindex" in r["Meta Robots 1"]:
        faults.append((u, "noindex"))
    if r["Canonical Link Element 1"] and r["Canonical Link Element 1"] != r["Address"]:
        faults.append((u, "canonical to " + r["Canonical Link Element 1"].replace(SITE, "")))
    if not r["H1-1"]:
        faults.append((u, "no H1"))
    if r["Meta Description 1"] and len(descs[r["Meta Description 1"]]) > 1:
        faults.append((u, "duplicate meta description"))
    if int(r["Unique Inlinks"]) < 3:
        faults.append((u, f"{r['Unique Inlinks']} internal links"))
    if r["Address"] in top_q and not words(top_q[r["Address"]]) <= words(r["Title 1"]):
        faults.append((u, "title misses its top query: " + top_q[r["Address"]]))
for f in faults:
    print("   F", f)
check("F faults count", len(faults), 12)

# ---- G. paid search and organic ----
terms = read("google-ads-search-terms.csv")
qpos = {r["Top queries"]: float(r[LP]) for r in queries}
cand, brand_terms, notfound = [], [], []
for t in terms:
    s = t["Search term"]
    cost = float(t["Cost"])
    if any(b in s for b in BRAND):
        brand_terms.append((s, cost))
    elif s in qpos and qpos[s] <= 3:
        cand.append((s, cost, qpos[s]))
    elif s not in qpos and float(t["Conversions"]) > 0:
        notfound.append((s, cost, float(t["Conversions"])))
check("G test candidates", cand, [("merino hiking socks", 860.4, 1.3), ("lightweight hiking backpack", 540.2, 1.7)])
check("G upper bound per 3 months / per month", (round(sum(c[1] for c in cand), 2), round(sum(c[1] for c in cand) / 3, 2)), (1400.6, 466.87))
check("G brand terms", brand_terms, [("northtrail", 310.0)])
check("G not found in this export", notfound, [("kids hiking boots", 420.0, 12.0)])

# ---- H. AI assistants ----
src = read("ga4-session-source.csv")
ai = {"chatgpt.com", "perplexity.ai", "gemini.google.com", "copilot.microsoft.com", "claude.ai"}
ai_s = sum(int(r["Sessions"]) for r in src if r["Session source"] in ai)
all_s = sum(int(r["Sessions"]) for r in src)
check("H AI assistant sessions / all sessions / share %", (ai_s, all_s, round(100 * ai_s / all_s, 1)), (572, 35046, 1.6))
print("   H", ai_s, all_s, round(100 * ai_s / all_s, 2))

print()
print(f"{sum(results)} of {len(results)} numbers match")
sys.exit(0 if all(results) else 1)
