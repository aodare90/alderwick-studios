# Alderwick Studios — Sitemap & Visitor Journeys

**Version:** 1.1 · **Scope:** Four-page HTML, CSS and vanilla JavaScript website

## Sitemap

```text
Alderwick Studios
├── Home       /index.html
├── Services   /services.html
├── Work       /work.html
│   ├── Form & Field     (Brand Identity concept; inline details)
│   ├── Atlas Works      (Web Design concept; inline details)
│   └── Waypoint         (Digital Product concept; inline details)
└── Contact    /contact.html
```

The logo links to Home; Services, Work and Contact appear in the primary navigation. Footer navigation includes all four destinations. There is no separate About page or separate case-study page in the streamlined scope.

## Visitor journey A: Discover services

**Person:** Hypothetical small business founder.  
**Goal:** Understand whether the studio provides website design.  
**Path:** Home → Services → Contact.  
**Pass:** Service explanation is easy to find and the contact link works.

## Visitor journey B: Evaluate creative work

**Person:** Hypothetical marketing manager.  
**Goal:** Explore relevant work.  
**Path:** Home → Work → Select 'Web Design' filter → Expand Atlas Works details → Contact.  
**Pass:** Filter results are correct, disclosure works and the contact link is available.

## Visitor journey C: Prepare an enquiry

**Person:** Hypothetical startup founder.  
**Goal:** Describe a planned project.  
**Path:** Any page → Contact → Enter details → Correct errors → Read demonstration confirmation.  
**Pass:** Validation identifies errors; no data is sent, stored or falsely described as delivered.

## Decisions to preserve for the case study

1. Four pages rather than a larger multi-page agency site: manageable scope.
2. Project details on the Work page: avoids unnecessary routing and duplication.
3. Simple global navigation: few destinations do not justify dropdown menus.
4. Purposeful JavaScript: filtering, mobile navigation and validation.
5. Backend integration deferred to PERN: static front-end cannot securely power a shared CRM.
6. Fictional work explicitly labelled: avoid misleading portfolio claims.
