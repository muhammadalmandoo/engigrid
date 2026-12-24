# EngiGrid

Free engineering and surveying calculators in Arabic and English, grouped by field. No login, no ads. Plain HTML, CSS and JS that runs in the browser; every calculator shows its formula, assumptions and a worked example, and most have a matching worked-example guide in both languages.

Live site: https://engigrid.pages.dev — Arabic version: https://engigrid.pages.dev/ar/

![EngiGrid](og.png)

## Tools

- Civil: [asphalt quantity](https://engigrid.pages.dev/asphalt), [concrete volume](https://engigrid.pages.dev/concrete), [concrete mix materials](https://engigrid.pages.dev/concrete-mix), [block wall](https://engigrid.pages.dev/block), [tile quantity](https://engigrid.pages.dev/tile), [plaster materials](https://engigrid.pages.dev/plaster), [stairs](https://engigrid.pages.dev/stairs), [column stirrups](https://engigrid.pages.dev/stirrups), [rebar weight](https://engigrid.pages.dev/rebar), [cut and fill](https://engigrid.pages.dev/earthwork), [slope](https://engigrid.pages.dev/slope), [drain pipe slope](https://engigrid.pages.dev/pipe-slope). Field page: `/civil`.
- Surveying: [survey](https://engigrid.pages.dev/survey) (inverse, forward, polygon area, angle converter), [leveling](https://engigrid.pages.dev/leveling) (height of instrument, rise and fall), [coordinates](https://engigrid.pages.dev/coordinates) (lat/lon and UTM), [GPS polygon area](https://engigrid.pages.dev/geo-area). Field page: `/surveying`.
- Mechanical: [pipe pressure drop](https://engigrid.pages.dev/pipe-pressure-drop), [pump power and motor size](https://engigrid.pages.dev/pump-power), [motor torque and speed](https://engigrid.pages.dev/motor), [pump total dynamic head](https://engigrid.pages.dev/pump-tdh), [fan laws](https://engigrid.pages.dev/fan-laws), [belt drive](https://engigrid.pages.dev/belt-drive), [chain drive](https://engigrid.pages.dev/chain-drive), [bearing life](https://engigrid.pages.dev/bearing-life), [LMTD](https://engigrid.pages.dev/lmtd). Field page: `/mechanical`.
- Electrical: [cable voltage drop and size](https://engigrid.pages.dev/voltage-drop), [power and current](https://engigrid.pages.dev/electrical-power), [power factor correction](https://engigrid.pages.dev/pf-correction), [transformer sizing](https://engigrid.pages.dev/transformer-sizing), [generator sizing](https://engigrid.pages.dev/generator), [motor full-load current](https://engigrid.pages.dev/motor-current), [conduit fill](https://engigrid.pages.dev/conduit-fill), [earthing conductor](https://engigrid.pages.dev/earthing-conductor), [short-circuit current](https://engigrid.pages.dev/short-circuit), [lighting lux](https://engigrid.pages.dev/lighting-lux). Field page: `/electrical`.
- HVAC: [cooling load](https://engigrid.pages.dev/cooling-load), [duct size](https://engigrid.pages.dev/duct-size), [air changes](https://engigrid.pages.dev/air-changes), [chilled water flow](https://engigrid.pages.dev/chilled-water). Field page: `/hvac`.
- Chemical: [pipe Reynolds number](https://engigrid.pages.dev/pipe-reynolds), [valve Cv](https://engigrid.pages.dev/valve-cv), [residence time](https://engigrid.pages.dev/residence-time), [dilution](https://engigrid.pages.dev/dilution). Field page: `/chem`.
- Industrial: [conveyor capacity](https://engigrid.pages.dev/conveyor-capacity), [takt time](https://engigrid.pages.dev/takt-time), [silo volume](https://engigrid.pages.dev/silo-volume). Field page: `/industrial`.
- Energy: [PV yield](https://engigrid.pages.dev/pv-yield), [off-grid sizing](https://engigrid.pages.dev/off-grid), [wind power](https://engigrid.pages.dev/wind-power), [boiler fuel](https://engigrid.pages.dev/boiler-fuel). Field page: `/energy`.
- Materials: [steel weight](https://engigrid.pages.dev/steel-weight), [thermal expansion](https://engigrid.pages.dev/thermal-expansion), [stress and factor of safety](https://engigrid.pages.dev/stress-fos), [beam deflection](https://engigrid.pages.dev/beam-deflection). Field page: `/materials`.
- Environment: [BOD load](https://engigrid.pages.dev/bod-load), [storm runoff](https://engigrid.pages.dev/runoff), [ppm to mg/m³](https://engigrid.pages.dev/ppm-mg). Field page: `/environment`.
- Architecture: [floor area ratio](https://engigrid.pages.dev/far), [ramp slope](https://engigrid.pages.dev/ramp-slope), [RT60 reverberation](https://engigrid.pages.dev/rt60), [paint quantity](https://engigrid.pages.dev/paint). Field page: `/architecture`.
- General: [unit converter](https://engigrid.pages.dev/units).
- Learn: [guides and articles](https://engigrid.pages.dev/learn) (worked-example guides in English and Arabic tied to the calculators, each number checked against the calculator code) and [books](https://engigrid.pages.dev/books) (links to free, openly licensed books). Also [methodology](https://engigrid.pages.dev/methodology) and the [changelog](https://engigrid.pages.dev/changelog).

Every page exists in Arabic under `/ar/` (for example https://engigrid.pages.dev/ar/beam-deflection).

Results are estimates for planning, not a replacement for the specifications and an engineer's review. A polygon whose edges cross, touch or overlap gets an error, not an area.

## Languages

English pages are at the root (`/asphalt`), Arabic pages are standalone under `/ar/` (`/ar/asphalt`, right to left). The language button links to the same page in the other language, and `hreflang` tags connect each pair. On a first visit, a browser whose first language is Arabic is sent to the Arabic page. Pressing the language button saves the choice in local storage (`eg-lang`), and that is the only thing the site stores. It never leaves the device.

## Files

- `*.html`, `ar/*.html`, `articles/*.html`, `ar/articles/*.html`: generated pages (English at the root, Arabic under `/ar/`). Do not edit by hand, the build overwrites them.
- `calc.js`: calculation functions and input parsing (pure, tested). One function, `normDigits`, turns Arabic-Indic and Persian digits into plain digits for every parser.
- One script per tool (`asphalt.js`, `survey.js`, `leveling.js`, `voltagedrop.js`, and so on) wires the page. `ui.js` is the shared UI. `style.css` is the styles.
- `i18n-en.js` / `i18n-ar.js`: all text, one file per language (generated).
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

## Analytics (optional, off by default)

The site ships with no tracking: no cookies and no analytics script. To see which calculators get used, the owner can enable Cloudflare Web Analytics, which is cookie-less and does not collect personal data. It needs no account change in the code beyond one token:

1. In the Cloudflare dashboard, open the `engigrid` Pages project, go to **Web Analytics** (or **Analytics & Logs**), and create a site / copy its token. The token is a short string such as `1a2b3c...` — it is not a password, but keep it in the repo only as a build constant, never in a public issue.
2. In `src/build.py`, set `ANALYTICS_TOKEN='...'` (near the top, next to `SITE`), then run `python3 src/build.py` and `node test.js`.
3. Commit, merge and push to `main`. Cloudflare deploys the site with the beacon script; visits start appearing in the Cloudflare Web Analytics dashboard, usually within a few minutes.
4. If analytics is enabled, update the Privacy page (`pv_p4` in `src/strings0.json`, currently "We currently use no analytics") to say Cloudflare Web Analytics is used and that it sets no cookies.

To turn analytics off again, set `ANALYTICS_TOKEN=''` and rebuild.

Google Search Console (for Google search traffic, indexing and errors) is a separate step the owner does in the browser — no code change needed, the verification file `google917d7d0c727f78ef.html` is already in the repo root:

1. Go to Google Search Console, add the property `https://engigrid.pages.dev/`, choose the **HTML file** verification method, and confirm the file it asks for matches the one already deployed.
2. In Search Console, submit the sitemap `https://engigrid.pages.dev/sitemap.xml` under **Sitemaps**.
3. Wait a few days, then check **Pages** (indexed / not indexed) and **Search results** (queries, clicks) — that is where the first real traffic data comes from.

## Test report

See [TESTING.md](TESTING.md) for the last recorded run (date, commands, counts) and the independent reference examples. Random cross-check against independent code: `node qa/crosscheck.js | python3 qa/crosscheck.py` (needs pyproj).
