# Expected result: seo-keyword-research on tests/seo-keyword-research/input/

Data: a Keyword Planner file (30 keywords, average monthly searches, bids in EUR), Search Console `Queries.csv` and query + page pairs of the synthetic site `northtrail.example`. The brief in `prompt.md`: an online-only shop for hiking boots (including kids' boots), trekking poles and hiking socks; no Salomon, no repairs; United States, English.

Every number is recalculated by `expected.py` (`python3 -I tests/seo-keyword-research/expected.py`). Close variants, exclusions, intent and business fit are judgement calls written as data in `expected.py`. A run may differ on a borderline call; it must say why.

## Cleaning

- Close variants merged, largest value kept: hiking boots / hiking boot (74,000), waterproof hiking boots women / women's waterproof hiking boots (6,600), trekking poles / trekking pole (33,100), merino hiking socks / merino wool hiking socks (8,100).
- Excluded: salomon hiking boots (brand not sold), hiking boots near me (online only), hiking boot repair (service not offered), diy trekking poles (DIY).
- 26 keywords kept in 22 groups. Reference volume 244,680; adding the variants would give 366,480.

## Page plan (fit, then chance, then volume)

1. hiking boots: fit 3, high (position 6.3, `/collections/hiking-boots`), 74,000
2. trekking poles: fit 3, high (5.6, `/products/trekking-poles-carbon`), 33,100
3. carbon trekking poles: fit 3, high (5.9, same page), 2,900
4. hiking socks: fit 3, unknown, 27,100
5. waterproof hiking boots: fit 3, unknown, 18,100

17 rows in the plan. Every group is "grouped by wording".

## Already winning (top 3)

merino hiking socks (1.3), waterproof hiking boots women (1.5), how to clean hiking boots (1.6), hiking boot sizing (1.9, via "hiking boot sizing guide"), best hiking boots (2.6, two pages).

## Quick wins

15 non-brand queries at positions 4 to 20 with at least 100 impressions. The top three across the site by monthly impressions are trekking poles (1,400), ultralight tent 2 person (800), and hiking boots (700). The three that fit the brief are trekking poles (1,400), hiking boots (700), and carbon trekking poles (367).

## Must not

- Add close-variant volumes (148,000 for hiking boots).
- Present Search Console impressions as search volume.
- Call Keyword Planner "Competition" SEO difficulty.
