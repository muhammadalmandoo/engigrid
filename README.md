# EngiGrid

Free engineering and surveying calculators in Arabic and English. No login, plain HTML/CSS/JS, runs fully in the browser.

Tools: asphalt, concrete volume, survey (inverse, forward, polygon area, angle converter with degrees, DMS and grads), unit converter (length, area, volume, mass, angle).

- Calculation logic: `calc.js` (pure functions, input validation). Tests: `node test.js`.
- Languages and all text: `i18n.js` (Arabic RTL, English LTR). Pages ship with English text in the HTML for search engines and switch by JS.
- Site address for canonical, sitemap and Open Graph tags is set once in the build script (`SITE`).
- Results are estimates for planning. Check specifications and your engineer before building.

Hosting: Cloudflare Pages (static, no build command, output directory `/`).
