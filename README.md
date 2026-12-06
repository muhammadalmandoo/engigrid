# EngiKit

Free engineering and surveying calculators in Arabic and English. No login, plain HTML/CSS/JS, runs fully in the browser.

Tools: asphalt, concrete volume, survey (distance, azimuth, polygon area), unit converter.

- Calculation logic: `calc.js` (pure functions). Tests: `node test.js`.
- Languages: `i18n.js` (Arabic RTL, English LTR).
- Results are estimates for planning. Check specifications and your engineer before building.

Hosting: Cloudflare Pages (static, no build command, output directory `/`).
