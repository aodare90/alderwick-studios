# Alderwick Studios — Creative Agency Website

A complete **four-page front-end portfolio project** built in semantic HTML, responsive CSS and vanilla JavaScript. The design represents **a fictional creative studio**, not a real client commission.

## Live demo

**Live URL:** Add the deployed URL here after publishing. **Source:** This repository.

## The business problem

A fictional studio needs to introduce its services, present concept work and provide an understandable project enquiry journey. This implementation demonstrates the public-facing frontend of that workflow, not a functioning lead-delivery backend.

## Pages and features

| Page | Purpose | Functionality |
|---|---|---|
| `index.html` | Home | Featured concepts, services, navigation and CTA |
| `services.html` | Services | Descriptions of three service areas and enquiry CTA |
| `work.html` | Work | Three **fictional** concepts, accessible category filters and expandable details |
| `contact.html` | Contact | Accessible required-field validation, actionable error messages and truthful local confirmation |

The mobile navigation opens, closes and supports **Escape** to close and return focus. Portfolio filters expose their state via `aria-pressed`, and the contact form clears stale confirmation messages if values change. Essential navigation and content are usable without JavaScript.

**Contact form limitation:** Nothing is sent or stored. Do not enter confidential information. The future PERN CRM will introduce a protected backend and real persistence.

## Technology

- HTML5 — semantic landmarks, forms, native disclosure (`details`)
- CSS3 — Flexbox, Grid, custom properties, fluid typography and media queries
- Vanilla JavaScript — DOM selection, event listeners, state and form validation
- No framework or required runtime dependencies

## Run locally

```bash
python3 -m http.server 8000
```

From the repository root visit `http://localhost:8000/`. Or open `index.html` directly. All relative links work when hosted at the root or within a GitHub Pages repository subdirectory.

## Project structure

```text
alderwick-studios/
├── index.html
├── services.html
├── work.html
├── contact.html
├── css/style.css
├── js/main.js
├── docs/
│   ├── PROJECT_BRIEF.md
│   ├── SITEMAP_AND_JOURNEYS.md
│   ├── CASE_STUDY_OUTLINE.md
│   ├── QA_REPORT.md
│   └── DEPLOYMENT.md
└── tests/test_site.py
```

## Automated verification

Run the project via an HTTP server, then:

```bash
python -m pytest tests/test_site.py -v
```

Tests use Python Playwright and a local Chromium installation (developer dependencies, not website dependencies). See `docs/QA_REPORT.md` for observed results and limitations.

## Deployment

Suitable for static hosting such as GitHub Pages. See [`docs/DEPLOYMENT.md`](docs/DEPLOYMENT.md). No GitHub deployment has been performed from this workspace.

## Project documentation and case study

- [Project brief](docs/PROJECT_BRIEF.md)
- [Sitemap and visitor journeys](docs/SITEMAP_AND_JOURNEYS.md)
- [Six-slide case study outline](docs/CASE_STUDY_OUTLINE.md)
- [Quality assurance report](docs/QA_REPORT.md)

## Engineering decisions

1. **No framework:** four static pages and small interactions do not warrant React.
2. **Client-side category filtering:** HTML data attributes + JavaScript + `hidden` + `aria-pressed`.
3. **Form validation:** semantic form controls and field-level feedback; no fake delivery claim.
4. **Progressive enhancement:** the content works without JavaScript; only optional interaction needs JS.

## Next project

A distinct **PERN CRM** (PostgreSQL, Express, React, Node) will securely receive and manage project enquiries. That functionality is **not** present here.

## Credits / disclosure

Fictional agency, fictional example projects and simulated commercial brief. Initial concept and educational implementation prepared collaboratively with AI assistance; implementation, testing and portfolio claims should be reviewed and owned by the developer.

## Original portfolio artwork

All three featured portfolio concepts now have distinct visual assets in `assets/projects/`:

- **Form & Field** — editorial concept packaging and identity art (generated original artwork).
- **Atlas Works** — original SVG-authored mock consultancy website composition, exported to WebP.
- **Waypoint** — original concept task management dashboard visual (generated original artwork).

These are **fictional visual demonstrations**, not commissioned client projects or screenshots of separately functioning applications. The portfolio filter and project detail panels are functional parts of this site. No purchased stock images or remote image dependencies are required.

See `docs/ARTWORK_AND_RESOURCES.md` for provenance and optional free design resources.
