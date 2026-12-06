# Alderwick Studios — QA report

**Date:** 6 December 2026  
**Build:** Production-readiness candidate (static frontend)  
**Test environment:** Headless Chromium 144, Playwright (Python); project HTML/CSS/JS loaded into isolated browser documents.

## Automated browser test results

**13 passed, 0 failed** (`python -m pytest tests/test_site.py -q`).

| Area | Test | Result |
|---|---|---|
| HTML pages | Home, Services, Work and Contact each present a single correct main heading; no page JavaScript errors | Pass (4) |
| Responsive | No horizontal document overflow at 320, 375, 768, 1280 and 1440 CSS pixels, across all four pages | Pass (5) |
| Portfolio | Branding, Web and Digital Products filters; selected `aria-pressed` state; visible counts; native details toggle | Pass |
| Mobile navigation | Open menu, Escape closes menu, expanded state resets and focus returns to trigger | Pass |
| Contact form | Required validation, invalid email, corrected inputs/select, honest success message, stale success cleared | Pass |

Note: test counting reflects 13 pytest cases. Responsive test cases each covered four pages. Test scripts are included in `tests/test_site.py`.

| Portfolio artwork | Home and Work display local, original image files with descriptive alternative text; each asset is verified at >=1000 × 500 pixels | Pass |

## Additional source checks

- JavaScript `node --check`: passed.
- Core navigation and site copy reference Alderwick Studios.
- No frontend framework or backend dependency introduced.
- Contact form explicitly states that no information is transmitted or stored.

## Important testing limitation

This container's browser policy returned `ERR_BLOCKED_BY_ADMINISTRATOR` for both `http://127.0.0.1/...` and `file://` navigation. To verify interface behaviour, the exact page HTML, stylesheet and JavaScript were loaded using Playwright's browser document injection instead. **That is not a completed live-site HTTP navigation test**. The supplied screenshots were generated from these injected documents, not from a hosted site.

## Still outstanding before claiming a fully deployed production site

- Publish to static hosting and retest links, asset loading and browser navigation at the actual URL.
- Validate all pages using the W3C Nu checker.
- Test real mobile devices and Safari/Firefox where available.
- Run axe/WAVE plus keyboard checks, and resolve applicable findings.
- Obtain genuine Lighthouse/PageSpeed results from the deployed URL.
- Original portfolio artwork is now installed. Visual concept images are illustrative and not separately functional external client projects.

## Release judgement

**Ready for a static-hosting deployment trial**, not yet independently validated as a published live website. No backend enquiry delivery is included by design.
