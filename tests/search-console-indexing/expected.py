#!/usr/bin/env python3
"""Recalculate the numbers of expected.md from the files in input/.

Standard library only. Run from any directory:

    python3 -I tests/search-console-indexing/expected.py

Each line prints the computed value, the value written in expected.md and OK or MISMATCH.
Exit code 1 if any number does not match. Rules: skills/search-console-indexing/SKILL.md, Step 2.
"""
import csv
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
IN = HERE / "input"
SITE = "https://www.northtrail.example"
results = []
LC, PC, LI, PI = "Last 3 months Clicks", "Previous 3 months Clicks", "Last 3 months Impressions", "Previous 3 months Impressions"


def read(rel):
    with open(IN / rel, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check(label, computed, expected):
    ok = computed == expected
    results.append(ok)
    print(f"{'OK      ' if ok else 'MISMATCH'}  {label}: computed {computed}, expected {expected}")


reasons = read("gsc-indexing/Critical issues.csv")
check("reasons and pages", [(r["Reason"], int(r["Pages"])) for r in reasons], [
    ("Excluded by ‘noindex’ tag", 9), ("Crawled - currently not indexed", 212), ("Discovered - currently not indexed", 340),
    ("Not found (404)", 14), ("Soft 404", 5), ("Server error (5xx)", 2),
    ("Duplicate, Google chose different canonical than user", 3), ("Page with redirect", 25),
    ("Alternate page with proper canonical tag", 48), ("Blocked by robots.txt", 31)])
check("total not indexed", sum(int(r["Pages"]) for r in reasons), 689)
pages = {r["Top pages"]: r for r in read("gsc-performance/Pages.csv")}
sitemap = {r["URL"] for r in read("sitemap-urls.csv")}
LISTS = {"noindex": "noindex.csv", "crawled": "crawled-not-indexed.csv", "discovered": "discovered-not-indexed.csv",
         "404": "not-found-404.csv", "soft404": "soft-404.csv", "5xx": "server-error-5xx.csv",
         "dupcanon": "duplicate-google-chose-different-canonical.csv"}
BLOCKING = {"noindex", "404", "soft404", "5xx"}
INTENTIONAL = ("/cart", "/account/", "/search", "/checkout")


def ptype(path):
    if path.startswith("/_next/static/") or path.split("?")[0].endswith((".js", ".css")):
        return "static"
    if "?" in path:
        return "parameter"
    if path.startswith(INTENTIONAL):
        return "account"
    if path.startswith("/blog/tag/"):
        return "tag"
    return "content"


rows = []
for key, f in LISTS.items():
    for r in read(f"gsc-indexing/{f}"):
        u = r["URL"]
        path = u.replace(SITE, "")
        pr = pages.get(u)
        clicks_p = int(pr[PC]) if pr else 0
        clicks_l = int(pr[LC]) if pr else 0
        impr = (int(pr[PI]) + int(pr[LI])) if pr else 0
        in_sm = u in sitemap
        t = ptype(path)
        traffic = clicks_p + clicks_l > 0 or impr > 0
        if key == "5xx" or (key in BLOCKING and traffic and t != "account"):
            prio = "P1"
        elif in_sm:
            prio = "P2"
        else:
            prio = "P3"
        rows.append((key, path, t, in_sm, clicks_p, clicks_l, impr, prio))
p1 = sorted([r for r in rows if r[7] == "P1"], key=lambda r: (-r[4], -r[6]))
for r in p1:
    print("   P1", r)
check("P1 count", len(p1), 9)
check("P1 noindex pages (path, clicks before)", [(r[1], r[4]) for r in p1 if r[0] == "noindex"], [
    ("/blog/day-hike-packing-list", 850), ("/blog/hiking-boot-sizing-guide", 512), ("/blog/how-to-waterproof-a-jacket", 412),
    ("/blog/tent-camping-checklist", 375), ("/blog/how-to-choose-a-sleeping-bag", 288), ("/blog/blister-prevention", 262)])
check("P1 previous-period clicks, all", sum(r[4] for r in p1), 2874)
check("P1 404 pages", [(r[1], r[4]) for r in p1 if r[0] == "404"], [("/blog/old-tent-guide", 175)])
check("P1 server errors (always P1)", sorted(r[1] for r in p1 if r[0] == "5xx"), ["/collections/sale?page=2", "/pages/store-locator"])
p2 = [r for r in rows if r[7] == "P2"]
pat2 = {}
for r in p2:
    pat2[(r[0], r[2])] = pat2.get((r[0], r[2]), 0) + 1
check("P2 groups", sorted(pat2.items()), [(("crawled", "content"), 6), (("crawled", "tag"), 18), (("soft404", "content"), 5)])
p3 = [r for r in rows if r[7] == "P3"]
pat3 = {}
for r in p3:
    pat3[(r[0], r[2])] = pat3.get((r[0], r[2]), 0) + 1
check("P3 groups", sorted(pat3.items()), [(("404", "content"), 13), (("crawled", "parameter"), 168),
                                          (("crawled", "static"), 20), (("discovered", "parameter"), 340),
                                          (("dupcanon", "content"), 3), (("noindex", "account"), 3)])
issue_urls = {SITE + r[1] for r in rows}
sm_bad = sorted(u for u in sitemap if u in issue_urls)
check("sitemap URLs / in an issue list / share %", (len(sitemap), len(sm_bad), round(100 * len(sm_bad) / len(sitemap), 1)),
      (72, 37, 51.4))
print("   sitemap", len(sitemap), len(sm_bad), round(100 * len(sm_bad) / len(sitemap), 1))
inspect = [r[1] for r in p1][:10]
check("URL Inspection list (at most 10)", len(inspect), 9)
print("   inspect", inspect)

print()
print(f"{sum(results)} of {len(results)} numbers match")
sys.exit(0 if all(results) else 1)
