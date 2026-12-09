# Test report

Run date: 9 December 2026. Code: the review-fix batch on top of PR #15 (see the git history for the exact commit).

## What was run

| Command | Result |
|---|---|
| `node test.js` | 322 checks passed, 0 failed (ALL PASSED) |
| `python3 src/uitest.py`, run in slices because of the tool time limit | 0 failures |
| Phone overflow check (390 px wide), every page in English and Arabic | 38 pages x 2 languages, no horizontal scroll |
| Metadata and SEO check, every page in both languages | all passed |
| Sitemap | 80 URLs with hreflang |

The preview and production checks are recorded in the pull request that adds this file.

## Independent reference examples

Each value in `test.js` that is marked "hand calc" or "independent" was worked out by hand or with a separate formula, not copied from the calculator output. Examples:

| Tool | Reference | Value |
|---|---|---|
| Asphalt | 1000 m x 7 m x 5 cm x 2.4 t/m3 | 350 m3, 840 t |
| Concrete | slab 5 x 4 x 0.2 m; round column d 0.5 m, h 3 m | 4 m3; 0.58905 m3 |
| Survey line | (0,0) to (30,40) | 50 m, azimuth 36.8699 deg |
| Polygon | 100 x 60 rectangle plus a 100 x 30 / 2 triangle | 7,500 m2 |
| Leveling | BS 1.524, IS 1.210, FS 0.985, BS 1.340, FS 1.755 from RL 100 | last RL 100.124, check 0.124 |
| Misclosure | known closing 100.100 | correction 0, -0.012, -0.012, -0.012, -0.024 |
| Rebar | 12 mm bar | pi / 4 x 0.012^2 x 7850 = 0.8878 kg/m |
| Rebar stock bars | 100 x 12 m with 5 % waste, 12 m stock | 1,260 m, 105 bars |

## Not covered

- Tests are not an engineering approval. Check results against your specification.
- Real device testing (phones, screen readers) was not done. Browser tests use a desktop engine with a phone-sized window.
- Prismoidal earthwork is not implemented. It needs mid-section areas that the tool does not collect.
