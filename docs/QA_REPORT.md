# Alderwick Studios — Editorial refresh QA report

**Date:** 18 December 2026  
**Build:** Editorial design refresh for the four-page static website  
**Browser:** Headless Chromium 158.0.8127.0 via Playwright; real local HTTP server under a project subdirectory, mirroring GitHub Pages project hosting.

## Regression results

Run the included optional development test with `python tests/test_site.py` after installing Python Playwright and Chromium. The website itself uses no dependency on Playwright.

| Area | Verification | Result |
|---|---|---|
| Responsive | All four pages at 320, 375, 390, 768, 769, 1024, 1280 and 1440 CSS pixels; correct primary H1; no horizontal overflow | Pass (32 page/width combinations) |
| Assets | All page images decoded successfully; local Zeyada, Playfair Display and Be Vietnam Pro font faces loaded | Pass |
| Links | All internal link targets and fragments exist; Home-to-Work and project fragment navigation exercised over HTTP | Pass |
| Mobile navigation | Opening, Escape-to-close, focus restoration, link navigation and transition to desktop navigation | Pass |
| Portfolio | Each category filter, selected aria-pressed state, results count, native project disclosures and deep links | Pass |
| Contact form | Required fields, invalid email, valid input, focus result, clearing stale confirmation; no submission network request | Pass |
| Progressive enhancement | Without JS, navigation and all project content remain available; filter controls hidden and form submission disabled | Pass |
| Browser errors | No page JavaScript errors or failed page asset responses | Pass |

## Visual review

Updated full-page screenshots of each page at a 1440 CSS-pixel desktop width and 390 CSS-pixel mobile width are included in `docs/screenshots/`, with viewport crops for Home and Work. Each was rendered over local HTTP after fonts and images loaded and visually inspected. The design uses the approved typefaces, warm ivory, forest green and a separate Form & Field hero image; the gallery includes the original three concepts.

Selected colour contrast checks against specified backgrounds, calculated with WCAG relative luminance:

| Pair | Contrast ratio |
|---|---:|
| Main text on warm ivory | 13.26:1 |
| Muted text on warm ivory | 6.43:1 |
| Green text on warm ivory | 5.65:1 |
| White button text on green | 6.37:1 |
| Form input border against input surface | 3.41:1 |
| Error text on warm ivory | 6.49:1 |

These checks support readability and visible controls, but do not establish complete WCAG compliance.

## Release limitations

- A local HTTP browser test was completed. The redesigned files have **not** been deployed to the live GitHub Pages website.
- Firefox, Safari, physical iPhone testing, assistive-technology testing and a dedicated Lighthouse performance audit remain outstanding for this refresh.
- The enquiry form intentionally performs local validation only; no backend, storage or message delivery is included.
- The delivered ZIP contains the project source, fonts, original images, additional hero artwork, documentation and test script. Git history and repository configuration are excluded; merge the source into the existing repository rather than replacing its Git metadata.

## Visual refresh

- Moved the homepage services link into the Digital products article.
- Replaced Atlas Works and Waypoint's shared art with 1672×941 locally optimised photorealistic concept WebP images; home, services and work pages all reference the revised assets.
- Static checks passed for all four HTML pages: image paths, supplied image widths/heights, alt text, local links, anchor destinations, and unique CTA position. JavaScript syntax check passed.
- Prior documentation screenshots are historical. A fresh full-browser regression run was not performed for this refresh.

## Update: 21 December 2026

- Removed the divider lines above the three homepage service tiles.
- Corrected the Atlas Works and Waypoint alt text, form alignment on small tablets, a duplicate region name on Work, and wrapper elements flagged by the HTML validator.
- Corrected the brand names shown inside the Atlas Works and Waypoint artwork, and added a favicon.
- Re-ran the full regression suite in headless Chromium 158: all checks passed. Firefox, Safari and assistive-technology testing remain outstanding.
