## Perch — Product Overview

Perch is a two-sided online marketplace that connects landowners with spare space to people seeking an affordable, flexible place to situate a tiny house. The platform handles discovery, communication, and agreement between both parties — removing the friction of finding compatible matches in an underserved and fragmented market.

---

## User Types

- **Hosts** — landowners with unused land willing to lease a plot to a tiny house dweller
- **Placers** — tiny house owners (or prospective owners) seeking land to rent or lease
- **Admins** — internal team managing listings, disputes, and platform health

---

## Core Features

**Onboarding & Profiles**

- Separate registration flows for Hosts and Placers
- Host profiles include: land location, size, available utilities (power, water, sewage), zoning info, pet/guest policy, photos, pricing
- Placer profiles include: tiny house type (on wheels vs. fixed), dimensions, occupants, lifestyle notes, references
- Identity verification for both parties (e.g. via Stripe Identity or similar)

**Search & Discovery**

- Map-based search with filters: location radius, lot size, utility hookups, price range, pet-friendly, long-term vs. short-term
- Saved searches and email alerts for new listings
- Featured/promoted listings for Hosts (paid tier)

**Matching & Communication**

- Placers can send enquiries or connection requests to Hosts
- In-platform messaging with read receipts
- Smart match suggestions based on placer requirements vs. host listing attributes
- No personal contact info exchanged until both parties agree to connect

**Listings Management**

- Hosts create and manage land listings with photo uploads, availability calendar, and pricing
- Listings can be marked available, under negotiation, or occupied
- Draft and publish workflow with admin review for first-time listings

**Agreements & Payments**

- Standardised digital lease/licence agreement templates (jurisdiction-aware, e.g. by Australian state)
- Optional e-signature integration (e.g. DocuSign or similar)
- Platform-facilitated rent payments with automatic disbursement to Host minus platform fee
- Payment via card or bank transfer; recurring monthly billing supported

**Reviews & Trust**

- Two-way reviews after a placement is confirmed and active
- Review prompts at 30 days and on lease end
- Verified badge for users who complete ID check and have positive review history

---

## Business Model (Assumptions)

- Placers pay a one-time connection fee or small monthly subscription to access full contact/messaging
- Hosts pay a percentage (e.g. 5–8%) of monthly rent collected through the platform
- Optional promoted listing upgrades for Hosts
- Premium Placer tier with priority search placement and document templates included

---

## Non-Functional Requirements

- Mobile-responsive web app; native mobile apps in later phase
- GDPR / Australian Privacy Act compliant data handling
- Secure document and payment storage
- Scalable to multiple countries/regions with localised zoning content
- Support ticket system and basic FAQ/help centre at launch

---

## Out of Scope (V1)

- Physical inspections or site assessments
- Insurance products (future partnership opportunity)
- Builder or tiny house manufacturer directory (future feature)
- Financing tools

---

## Key Assumptions

- Platform does not own or manage any land or tiny houses
- Legal agreements are templates only; Perch is not a law firm and users are advised to seek independent advice
- Initial launch targets Australia, with architecture built to support NZ and UK expansion
- Rent payments are processed through the platform to maintain trust and enable fee collection

---

*Created: 2026-04-13*
*Source: Adam Carr*