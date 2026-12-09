# EngiGrid

Free engineering calculators in Arabic and English, grouped by field. No login, no ads, no tracking. Plain HTML, CSS and JS that runs in the browser.

Live site: https://engigrid.pages.dev

## Tools

- Civil: [asphalt](https://engigrid.pages.dev/asphalt), [concrete volume](https://engigrid.pages.dev/concrete), [concrete mix](https://engigrid.pages.dev/concrete-mix), [block wall](https://engigrid.pages.dev/block), [stairs](https://engigrid.pages.dev/stairs), [column stirrups](https://engigrid.pages.dev/stirrups), [rebar weight](https://engigrid.pages.dev/rebar), [cut and fill](https://engigrid.pages.dev/earthwork), [slope](https://engigrid.pages.dev/slope), [pipe slope](https://engigrid.pages.dev/pipe-slope). Field page: `/civil`.
- Surveying: [survey](https://engigrid.pages.dev/survey) (inverse, forward, polygon area, angle converter), [leveling](https://engigrid.pages.dev/leveling) (height of instrument, rise and fall), [coordinates](https://engigrid.pages.dev/coordinates) (lat/lon and UTM), [GPS polygon area](https://engigrid.pages.dev/geo-area). Field page: `/surveying`.
- Mechanical: [pipe pressure drop](https://engigrid.pages.dev/pipe-pressure-drop), [pump power](https://engigrid.pages.dev/pump-power), [motor torque and speed](https://engigrid.pages.dev/motor). Field page: `/mechanical`.
- Electrical: [cable voltage drop and size](https://engigrid.pages.dev/voltage-drop), [power and current](https://engigrid.pages.dev/electrical-power). Field page: `/electrical`.
- General: [unit converter](https://engigrid.pages.dev/units).
- Learn: [guides and articles](https://engigrid.pages.dev/learn) (five worked-example guides tied to the calculators) and [books](https://engigrid.pages.dev/books) (links to free, openly licensed books). Also [methodology](https://engigrid.pages.dev/methodology) and the [changelog](https://engigrid.pages.dev/changelog).

Results are estimates for planning, not a replacement for the specifications and an engineer's review. A polygon whose edges cross, touch or overlap gets an error, not an area.

## Languages

English pages are at the root (`/asphalt`), Arabic pages are standalone under `/ar/` (`/ar/asphalt`, right to left). The language button links to the same page in the other language, and `hreflang` tags connect each pair. On a first visit, a browser whose first language is Arabic is sent to the Arabic page. Pressing the language button saves the choice in local storage (`eg-lang`), and that is the only thing the site stores. It never leaves the device.

## Files

- `*.html`, `ar/*.html`, `articles/*.html`, `ar/articles/*.html`: generated pages (English at the root, Arabic under `/ar/`). Do not edit by hand, the build overwrites them.
- `calc.js`: calculation functions and input parsing (pure, tested). One function, `normDigits`, turns Arabic-Indic and Persian digits into plain digits for every parser.
- One script per tool (`asphalt.js`, `survey.js`, `leveling.js`, `voltagedrop.js`, and so on) wires the page. `ui.js` is the shared UI. `style.css` is the styles.
- `i18n.js`: all text in both languages (generated).
- `sitemap.xml`, `robots.txt`, `favicon.svg`: generated. Page dates in the sitemap come from the `LASTMOD` table in `src/build.py`: update an entry only when that page's content really changes.
- `test.js`: calculation tests.
- `src/`: build and test sources (see below). Text lives in `src/strings0.json`, `src/strings_new.py`, `src/learn_strings.py`, and article bodies in `src/articles.py`.

## Build

The site name and address are set once at the top of `src/build.py` (`NAME_A`, `NAME_B`, `SITE`). Text lives in `src/strings0.json` (original strings) and `src/strings_new.py` (newer strings, `EN` and `AR`). The old name "EngiKit" in those text files is a placeholder that the build replaces with the current name.

    python3 src/build.py

This rewrites the generated files in the repo root. Run it from anywhere. Standard library only.

## Tests

    node test.js                                   # calculation tests
    python3 src/uitest.py                          # UI test in headless Chrome, local server (about 1 minute)
    BASE=https://<branch>.engigrid.pages.dev python3 src/uitest_remote.py   # same test on a preview or live URL

Needs Node.js and Google Chrome. `src/cdp.py` drives Chrome, `src/serve.js` is a small static server with clean URLs.

## Workflow

1. Edit the strings or build script, run `python3 src/build.py`, run the tests.
2. Commit to a branch. Cloudflare builds a preview at `https://<branch>.engigrid.pages.dev`.
3. Run the remote UI test on the preview, then open a pull request.
4. Merge only with the owner's OK, then run the test on the live URL.

Never commit passwords, tokens or keys. Nothing here needs any.

## Hosting

Cloudflare Pages project `engigrid`, production branch `main`, no build command, output directory `/`. Pushing to `main` deploys.

## Test report

See [TESTING.md](TESTING.md) for the last recorded run (date, commands, counts) and the independent reference examples. Random cross-check against independent code: `node qa/crosscheck.js | python3 qa/crosscheck.py` (needs pyproj).
