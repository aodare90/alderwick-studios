# Alderwick Studios — Creative Agency Website

A complete **four-page front-end portfolio project** built in semantic HTML, responsive CSS and vanilla JavaScript. The design represents **a fictional creative studio**, not a real client commission.

## Live demo

**Live URL:** Add the deployed URL here after publishing. 

## The business problem

A fictional studio needs to introduce its services, present concept work and provide an understandable project enquiry journey. This implementation demonstrates the public-facing frontend of that workflow.

## Pages and features

| Page | Purpose | Functionality |
|---|---|---|
| `index.html` | Home | Featured concepts, services, navigation and CTA |
| `services.html` | Services | Descriptions of three service areas and enquiry CTA |
| `work.html` | Work | Three **fictional** concepts, accessible category filters and expandable details |
| `contact.html` | Contact | Accessible required-field validation, actionable error messages and truthful local confirmation |

The mobile navigation opens, closes and supports **Escape** to close and return focus. Portfolio filters expose their state via `aria-pressed`, and the contact form clears stale confirmation messages if values change. Essential navigation and content are usable without JavaScript.

**Contact form limitation:** Nothing is sent or stored. Do not enter confidential information. 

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
```

## Project documentation and case study 

- [Project brief](docs/PROJECT_BRIEF.md)
- [Sitemap and visitor journeys](docs/SITEMAP_AND_JOURNEYS.md)
- [Six-slide case study outline](docs/CASE_STUDY_OUTLINE.md)

## Engineering decisions

1. **No framework:** four static pages and small interactions do not warrant React.
2. **Client-side category filtering:** HTML data attributes + JavaScript + `hidden` + `aria-pressed`.
3. **Form validation:** semantic form controls and field-level feedback; no fake delivery claim.
4. **Progressive enhancement:** the content works without JavaScript; only optional interaction needs JS.

## Next project

A distinct **PERN CRM** (PostgreSQL, Express, React, Node) will securely receive and manage project enquiries. That functionality is **not** present here.

## Credits / disclosure

Fictional agency, fictional example projects and simulated commercial brief.
