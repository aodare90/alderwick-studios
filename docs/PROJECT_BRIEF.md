# Alderwick Studios — Website Design & Development Project Brief

**Version:** 1.2 — Editorial design refresh  
**Status:** Front-end development  
**Classification:** Self-initiated portfolio project; simulated commercial commission  
**Client:** Alderwick Studios (fictional)  
**Developer role:** Web designer and front-end developer  
**Technology:** HTML5, CSS3 and vanilla JavaScript  
**Future application:** Alderwick Studios CRM built with PostgreSQL, Express, React and Node.js (PERN)  
**Final presentation:** Six-slide case study

## 1. Executive summary

Alderwick Studios is a fictional independent creative agency specialising in brand identity, website design and digital product design. The agency needs a professional public website where prospective clients can understand its services, explore concept projects and use a project enquiry form.

The immediate deliverable is a responsive four-page website built with semantic HTML, maintainable CSS and vanilla JavaScript. The work is designed to demonstrate functional front-end development, not merely visual presentation.

The website and the later PERN CRM share one business workflow: **attract a prospect → receive an enquiry → manage the enquiry**. The real cross-browser submission and CRM integration belongs to the later PERN phase. The initial contact form performs local validation only and must not claim to deliver enquiries.

## 2. Fictional client profile

- **Name:** Alderwick Studios
- **Industry:** Creative agency / digital design
- **Business:** Independent B2B creative studio
- **Primary market:** United Kingdom; able to serve international clients
- **Services:** Brand Identity; Web Design & Development; Digital Product Design
- **Provisional positioning:** A thoughtful creative partner helping ambitious businesses build distinctive identities and useful digital experiences.

These details are design assumptions for an invented company, not verified findings from research with an operating client.

## 3. Problem statement

Prospective customers need a clear way to discover the studio's services, assess its work and enquire about a project. A confusing or incomplete website creates friction between initial interest and the decision to contact an agency.

The front-end implementation should solve that problem with clear navigation, understandable service information, a usable portfolio and a trustworthy, accessible enquiry interface.

## 4. Objectives

| ID | Objective | Intended outcome |
|---|---|---|
| BO-01 | Communicate the studio's offering | Visitors understand its services |
| BO-02 | Present concept work clearly | Visitors can explore and evaluate examples |
| BO-03 | Make enquiries straightforward | Visitors find and complete a usable form |
| BO-04 | Deliver a responsive experience | Key journeys work on narrow and wide screens |
| TO-01 | Demonstrate HTML fundamentals | Semantic, accessible document structure |
| TO-02 | Demonstrate CSS fundamentals | Layout, responsiveness and coherent styling |
| TO-03 | Demonstrate JavaScript fundamentals | DOM, events, validation and portfolio filtering |
| TO-04 | Document engineering decisions | Readable code, testing evidence and case study |

## 5. Hypothetical audiences

1. **Small business founder:** Wants a website or refreshed visual identity; needs service clarity and a straightforward enquiry route.
2. **Marketing manager:** Wants to judge the studio's competence; needs project examples and coherent information.
3. **Startup founder:** Wants to discuss a new brand or digital interface; needs understandable services and an efficient enquiry form.

These personas are assumptions to guide design, not validated research personas.

## 6. Streamlined scope

### In scope

- Four HTML pages: **Home**, **Services**, **Work**, **Contact**.
- Consistent header, navigation and footer.
- Responsive page layouts using CSS Grid and Flexbox where suitable.
- Three clearly labelled fictional project concepts.
- Portfolio category filters using vanilla JavaScript.
- Inline project details on the Work page, avoiding extra case-study pages in Version 1.
- Contact form with client-side validation and honest demonstration feedback.
- Accessibility checks, cross-browser checks and performance testing.
- Deployed website, GitHub repository, README.md and six-slide case study.

### Out of scope for the website version

- User login; CMS; payment processing; complex animations; email integration.
- Backend, database, live enquiry delivery or multi-user CRM functionality.
- Standalone About page or individual project detail pages in Version 1.

## 7. Sitemap and page requirements

```text
Alderwick Studios
├── Home            index.html
├── Services        services.html
├── Work            work.html
│   ├── Branding concept      (inline details)
│   ├── Web Design concept    (inline details)
│   └── Digital Product concept (inline details)
└── Contact         contact.html
```

**Home:** Introduce the studio, feature selected concepts, summarise services and link to Contact.  
**Services:** Present the three core services and a clear enquiry link.  
**Work:** Display three concept cards, filter by category and expand project details.  
**Contact:** Validate form inputs and accurately explain that no submission is delivered until the later backend integration.

The studio logo leads to Home. The same navigation destinations remain accessible across pages. The footer provides an alternative route to the main pages.

## 8. Primary visitor journeys

### Journey A — Discover a service

**Home → Services → Contact**  
A small business founder identifies the relevant service and locates the enquiry form.  
**Success criterion:** The service is understandable and the route to Contact is clear.

### Journey B — Evaluate creative work

**Home → Work → Filter projects → Expand details → Contact**  
A marketing manager explores concept work in a relevant category.  
**Success criterion:** Filters work, details are accessible and navigation continues logically.

### Journey C — Prepare an enquiry

**Any page → Contact → Enter details → Correct errors → Demonstration confirmation**  
A startup founder tests the enquiry flow.  
**Success criterion:** The form rejects incomplete or invalid information, identifies errors clearly and explicitly states that nothing was submitted or stored.

## 9. Functional requirements

| ID | Priority | Requirement | Acceptance criterion |
|---|---|---|---|
| FR-01 | Must | Global navigation | All internal links reach the intended pages; current page is indicated |
| FR-02 | Must | Homepage | Introduces studio, selected work, services and contact action |
| FR-03 | Must | Services | Three offerings have clear headings and descriptions |
| FR-04 | Must | Work gallery | Three fictional concepts appear, with usable detail disclosures |
| FR-05 | Must | Filtering | All / Branding / Web Design / Digital Products shows correct records |
| FR-06 | Must | Contact form | Required fields, email format and project description are validated |
| FR-07 | Must | Honest result feedback | Confirmation says data was validated locally, not sent |
| FR-08 | Must | Responsive layout | No unexpected horizontal overflow at typical mobile widths |
| FR-09 | Must | Reusable styling | Shared typography, spacing and components are consistent |
| FR-10 | Must | Keyboard interaction | Links, filters, menu and form can be used from the keyboard |

## 10. Non-functional requirements

- **Accessibility:** Work towards WCAG 2.2 AA; use semantic HTML, labels, visible focus, suitable contrast and manual keyboard checks. No assertion of full conformance without a complete audit.
- **Performance:** Optimise content and assets. As provisional goals, aim for LCP ≤ 2.5 s, CLS ≤ 0.1 and INP ≤ 200 ms where meaningful real-user data can be measured. Document Lighthouse conditions separately.
- **Maintainability:** Simple file structure, reusable CSS tokens, sensible selectors and readable JavaScript.
- **Compatibility:** Test current Chrome, Firefox, Safari and Edge where available.
- **Reliability:** No broken internal links, misleading form status or known critical interaction failures.
- **SEO basics:** Appropriate document titles, descriptions, headings and internal links. Do not make ranking guarantees.

## 11. Design direction

Approved direction: refined editorial minimalism, warm ivory (#F4F1EA), green-black (#1C2A22) and forest green (#2F6B3F). Zeyada 400 for the wordmark, Playfair Display 500 for headings, and Be Vietnam Pro 400/500/600 for body type, navigation and buttons. The homepage leads with ‘Thoughtful digital experiences’ beside a new Form & Field concept artwork. The original gallery projects and the four-page scope remain unchanged. All three typefaces are self-hosted.

Reusable elements include navigation, buttons, project cards, service tiles, form fields and feedback messages.

## 12. Technology and constraints

**Website:** HTML, CSS and vanilla JavaScript; no JavaScript UI framework or backend in the initial version.  
**Version control:** Git / GitHub.  
**Deployment:** A static hosting provider of the developer's choice.  
**Future CRM:** PERN; real enquiry submissions, database persistence and basic protected administrative access are deferred until that phase.

## 13. Delivery sequence

1. Confirm streamlined brief and content structure.
2. Build and review Home using semantic HTML and CSS.
3. Build Services and reuse layout patterns.
4. Build Work and test JavaScript filters.
5. Build Contact and test client-side validation.
6. Test responsive layouts, keyboard accessibility, links and performance.
7. Deploy the static website; document limitations and decisions.
8. Publish README and six-slide case study.
9. In a separate later project, implement the protected PERN CRM and connect real submissions.

## 14. Definition of done

The initial website is complete when all four pages are implemented; all internal links work; mobile navigation, Work filters and Contact validation behave as specified; pages are responsive and keyboard usable; the site is deployed; testing evidence is recorded; and README and portfolio case study are ready.

**Important:** The static website's contact form is not a real enquiry delivery system. That feature is finished only when the later PERN backend securely receives and stores enquiries.

## 15. Project risks

| Risk | Mitigation |
|---|---|
| Feature creep | Keep the four-page Version 1 scope fixed |
| Cosmetic focus without working features | Test navigation, filtering and forms as functionality |
| Confusing fictional work with client work | Label concepts clearly and avoid invented testimonials |
| Misleading form confirmation | State that validation is local and no message is sent |
| Inaccessible UI | Manual keyboard testing plus automated checks |
| Repeated and brittle styling | Reusable tokens and shared CSS rules |
| Unverified results in portfolio slides | Use only actual measurements and documented observations |

## 16. Final deliverables

1. Public Alderwick Studios agency website.
2. Clean GitHub source repository.
3. README.md with setup and features.
4. Recorded decisions, test results and screenshots.
5. **Six-slide case study** (see `docs/CASE_STUDY_OUTLINE.md`).
6. Later, a separate functional Alderwick Studios PERN CRM and its own portfolio documentation.

---

*All client/business details are fictional; actual technical results must be measured during development.*
