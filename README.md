# EngiGrid

Free engineering and surveying calculators in Arabic and English. No login, no ads, no tracking. Plain HTML, CSS and JS that runs in the browser.

Live site: https://engigrid.pages.dev

Tools: asphalt, concrete volume, survey (inverse, forward, polygon area, angle converter with degrees, DMS and grads), unit converter (length, area, volume, mass, angle). Results are estimates for planning. Check specifications and your engineer before building.

## Languages

English pages are at the root (`/asphalt`), Arabic pages are standalone under `/ar/` (`/ar/asphalt`, right to left). Language is fixed per page. The language button links to the same page in the other language, and `hreflang` tags connect each pair. The site stores nothing in the browser.

## Files

- `*.html` and `ar/*.html`: the 18 generated pages. Do not edit by hand, they are overwritten by the build.
- `calc.js`: calculation functions and input validation (pure, tested).
- `asphalt.js`, `concrete.js`, `survey.js`, `units.js`: page wiring. `ui.js`: shared UI (messages, copy, print). `style.css`: styles.
- `i18n.js`: all text in both languages (generated).
- `sitemap.xml`, `robots.txt`, `favicon.svg`: generated. `favicon-32.png`, `favicon-192.png`, `apple-touch-icon.png`, `og.png`: images.
- `test.js`: calculation tests.
- `src/`: build and test sources (see below).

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
