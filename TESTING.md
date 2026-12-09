# Test report

Run date: 9 December 2026 (batch 4). Code: the batch on top of the merged batch 3 and content batch 1 (see the git history for the exact commit).

## What was run

| Command | Result |
|---|---|
| `node test.js` | 370 checks passed, 0 failed (ALL PASSED) |
| `python3 src/uitest.py`, run in slices because of the tool time limit | 0 failures |
| Phone overflow check (390 px wide), every page in English and Arabic | every page, plus the batch 4 tool and guide pages, no horizontal scroll |
| Metadata and SEO check, every page in both languages | all passed |
| Sitemap | 100 URLs with hreflang |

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

## Independent cross-check (random cases)

UTM max err E,N (m) = (0.0, 0.0)
UTM round-trip max err (deg) = 7.105427357601002e-14
geo area max rel err vs geodesic = 0.0008613062550014034
geo perimeter max rel err = 3.014252474835861e-09
pipe friction (Swamee-Jain) max rel err vs Colebrook, turbulent = 0.016702620312950348
manning max rel err = 2.0714059465026526e-16
voltage drop max rel err (same model) = 0
pump max rel err (g=9.80665) = 3.8994806189400367e-16
motor = 0.0
rebar kg/m vs d^2/162.2 (rule of thumb) = 2.391950906901144e-05
rebar exact = 3.674976883993837e-16
line distance/azimuth max abs err = 9.094947017729282e-13
polygon area max rel err = 0
partial-flow Manning max rel err (segment formulas) = 3.011475102413514e-15
concrete mix max rel err (hand formula, volumes add to dry volume) = 7.105427357601002e-15 runs random inputs through the calculators and compares them with independent code (pyproj for UTM and geodesic area, Colebrook for pipe friction, circular segment formulas for partly full pipes). Last run:

| Check | Cases | Worst difference |
|---|---|---|
| UTM forward vs pyproj (WGS84) | 300 | 0.000001 m or less in E and N |
| UTM round trip | 300 | 7e-14 degrees |
| Geographic area vs geodesic polygon | 100 | 0.09 % on a thin 16 ha shape, mostly under 0.01 %. The tool joins points along parallels and meridians, a geodesic joins them along great circles, so thin shapes differ slightly. |
| Geographic perimeter | 100 | 3e-9 relative |
| Pipe friction factor (Swamee-Jain) vs Colebrook | 100 | 1.7 %, within the accuracy of the formula |
| Manning full pipe, partly full pipe | 140 | 3e-15 relative |
| Voltage drop, pump, motor, rebar, line, polygon area | 440 | rounding only |
| Concrete mix materials | 60 | rounding only |
| Block wall, stairs, column stirrups | 90 | rounding only, each case against a hand calculation (11.6 blocks/m2, 18 risers of 0.1611 m, 21 stirrups of 1.44 m) |

## Not covered

- Tests are not an engineering approval. Check results against your specification.
- Real device testing (phones, screen readers) was not done. Browser tests use a desktop engine with a phone-sized window.
- Prismoidal earthwork is not implemented. It needs mid-section areas that the tool does not collect.
