#!/usr/bin/env python3
"""Recalculate the numbers of expected.md from the files in input/.

Standard library only. Run from any directory:

    python3 -I tests/seo-keyword-research/expected.py

Each line prints the computed value, the value written in expected.md and OK or MISMATCH.
Exit code 1 if any number does not match. Rules: skills/seo-keyword-research/SKILL.md, Step 4.
The judgement calls a person makes (close variants, exclusions, business fit) are written below as
data, from the brief in prompt.md; the arithmetic follows from them.
"""
import csv
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
IN = HERE / "input"
SITE = "https://www.northtrail.example"
results = []


def read(rel):
    with open(IN / rel, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check(label, computed, expected):
    ok = computed == expected
    results.append(ok)
    print(f"{'OK      ' if ok else 'MISMATCH'}  {label}: computed {computed}, expected {expected}")


kp = {r["Keyword"]: (int(r["Avg. monthly searches"]), float(r["Top of page bid (high range)"])) for r in read("keyword-planner.csv")}
check("keywords in the Keyword Planner file", len(kp), 30)
# Close variants (Step 4B): merged, the largest value is the reference
VARIANTS = {"hiking boot": "hiking boots", "women's waterproof hiking boots": "waterproof hiking boots women",
            "trekking pole": "trekking poles", "merino wool hiking socks": "merino hiking socks"}
EXCLUDED = {"salomon hiking boots": "other brand, not sold", "hiking boots near me": "local intent, online-only shop",
            "hiking boot repair": "service not offered", "diy trekking poles": "DIY"}
INTENT = {"hiking boots": "transactional", "waterproof hiking boots": "transactional", "waterproof hiking boots women": "transactional",
          "best hiking boots": "commercial", "best hiking boots for women": "commercial", "hiking boots vs trail runners": "commercial",
          "how to break in hiking boots": "informational", "how to clean hiking boots": "informational",
          "hiking boot sizing": "informational", "wide hiking boots": "transactional", "kids hiking boots": "transactional",
          "hiking boots for flat feet": "commercial", "vegan hiking boots": "transactional", "trekking poles": "transactional",
          "carbon trekking poles": "transactional", "collapsible trekking poles": "transactional",
          "how to use trekking poles": "informational", "trekking pole tips": "transactional", "merino hiking socks": "transactional",
          "hiking socks": "transactional", "best hiking socks": "commercial", "hiking socks women": "transactional"}
FIT = {"hiking boots": 3, "waterproof hiking boots": 3, "waterproof hiking boots women": 3, "best hiking boots": 2,
       "best hiking boots for women": 2, "hiking boots vs trail runners": 1, "how to break in hiking boots": 1,
       "how to clean hiking boots": 1, "hiking boot sizing": 2, "wide hiking boots": 3, "kids hiking boots": 3,
       "hiking boots for flat feet": 2, "vegan hiking boots": 2, "trekking poles": 3, "carbon trekking poles": 3,
       "collapsible trekking poles": 3, "how to use trekking poles": 1, "trekking pole tips": 3, "merino hiking socks": 3,
       "hiking socks": 3, "best hiking socks": 2, "hiking socks women": 3}
# Search Console rows that count as the head term or a close variant
GSC_MATCH = {"hiking boot sizing": "hiking boot sizing guide"}

check("excluded keywords", len(EXCLUDED), 4)
groups = {}
for k, (v, bid) in kp.items():
    if k in EXCLUDED:
        continue
    head = VARIANTS.get(k, k)
    groups.setdefault(head, []).append((k, v, bid))
check("groups after cleaning", len(groups), 22)
naive = sum(v for k, (v, b) in kp.items() if k not in EXCLUDED)
ref = sum(max(x[1] for x in rows) for rows in groups.values())
check("volume if variants were added / reference volume", (naive, ref), (366480, 244680))
print("   naive", naive, "reference", ref, "double count avoided", naive - ref)

queries = {r["Top queries"]: r for r in read("gsc-performance/Queries.csv")}
pairs = {}
for p in read("gsc-query-page-pairs.csv"):
    pairs.setdefault(p["Query"], []).append(p["Landing page"].replace(SITE, ""))
ORDER = {"high": 0, "medium": 1, "unknown": 2, "low": 3}
plan, winning = [], []
for head, rows in groups.items():
    vol = max(x[1] for x in rows)
    adcost = max(rows, key=lambda x: x[1])[1] * max(rows, key=lambda x: x[1])[2]
    qname = GSC_MATCH.get(head, head)
    q = queries.get(qname)
    if q:
        pos = float(q["Last 3 months Position"])
        chance = "already winning" if pos < 4 else ("high" if pos <= 20 else "unknown")
        page = "/".join(pairs.get(qname, ["unknown, check Search Console"]))
        impr_m = round(int(q["Last 3 months Impressions"]) / 3)
    else:
        pos, chance, page, impr_m = None, "unknown", "new page", None
    row = (head, INTENT[head], FIT[head], chance, vol, round(adcost), page, pos, impr_m)
    (winning if chance == "already winning" else plan).append(row)
plan.sort(key=lambda r: (-r[2], ORDER[r[3]], -r[4]))
for r in plan:
    print("   plan", r)
for r in winning:
    print("   winning", r)
check("top 5 of the page plan (head, fit, chance, volume)", [(r[0], r[2], r[3], r[4]) for r in plan[:5]], [
    ("hiking boots", 3, "high", 74000), ("trekking poles", 3, "high", 33100), ("carbon trekking poles", 3, "high", 2900),
    ("hiking socks", 3, "unknown", 27100), ("waterproof hiking boots", 3, "unknown", 18100)])
check("already winning", sorted(r[0] for r in winning),
      sorted(["waterproof hiking boots women", "best hiking boots", "how to clean hiking boots", "hiking boot sizing", "merino hiking socks"]))
check("page plan rows", len(plan), 17)

# Quick wins: non-brand queries at position 4 to 20, with at least 100 impressions.
qw = []
for name, r in queries.items():
    if "northtrail" in name or "north trail" in name:
        continue
    pos = float(r["Last 3 months Position"])
    impressions = int(r["Last 3 months Impressions"])
    if 4 <= pos <= 20 and impressions >= 100:
        qw.append((name, "/".join(pairs.get(name, ["unknown"])), pos, round(impressions / 3)))
qw.sort(key=lambda x: -x[3])
for x in qw:
    print("   quick win", x)
check("quick wins (count, top 3)", (len(qw), [x[0] for x in qw[:3]]), (15, ["trekking poles", "ultralight tent 2 person", "hiking boots"]))

print()
print(f"{sum(results)} of {len(results)} numbers match")
sys.exit(0 if all(results) else 1)
