# Perch — Product System Definition

*Based on research from Workaway, Worldpackers, TrustedHousesitters, HelpX, WWOOF, HelpStay, Nomador*

---

## 1. System Overview

**Perch** is a two-sided marketplace connecting landowners (Hosts) with tiny house dwellers (Placers). Unlike work-exchange platforms (Workaway, Worldpackers) where there's a power dynamic risk between backpackers and hosts, Perch matches equal parties — property owners with tiny house owners seeking land.

### Core Inspiration
| Platform | What to Borrow |
|----------|----------------|
| **Workaway** | Directory-style discovery, flexible filtering |
| **Worldpackers** | Verification, modern interface |
| **TrustedHousesitters** | Simple value exchange, subscription model |
| **HelpX / WWOOF** | Niche focus, availability-based matching |

### Key Difference from Work-Exchange Platforms
> **No power dynamic imbalance.** Tiny house owners are property owners themselves, not travelers seeking free accommodation. Trust system is lighter — more about confirming listings are real than protecting against exploitation.

---

## 2. Core Entities

| Entity | Description | Key Attributes | Notes |
|--------|-------------|----------------|-------|
| **User** | Base entity for both Hosts and Placers | id, email, phone, name, avatar, verification_status, created_at | Lightweight trust - see Section 6 |
| **Host** | Landowner offering space | user_id, **lives_on_property** (yes/no/sometimes), **interaction_preference** (none/occasional/active_community), land_size, utilities, zoning_info, pet_policy, guest_policy, photos, pricing | **Lifestyle is core matching** |
| **Placer** | Tiny house owner/seeker | user_id, house_type (wheels/fixed), dimensions, occupants, **lifestyle_preferences** (wants_live_near_host, wants_community), references | |
| **Listing** | Host's land offering | host_id, title, description, location, coordinates, size, utilities, availability_calendar, status, pricing, **host_lifestyle_profile** | Lifestyle integrated into listing |
| **Availability** | Date-based availability | listing_id, start_date, end_date, status (available/occupied/under_negotiation) | |
| **MessageThread** | Conversation between Host and Placer | id, listing_id, host_id, placer_id, created_at, last_message_at | |
| **Message** | Individual message | thread_id, sender_id, content, read_at, created_at | |
| **Booking/Match** | Confirmed placement agreement | id, listing_id, host_id, placer_id, start_date, end_date, status, agreement_id | |
| **Agreement** | Lease/licence template | id, booking_id, template_type, jurisdiction, signed_at, status | |
| **Review** | Post-placement feedback (optional) | id, booking_id, reviewer_id, reviewee_id, rating (1-5), comment, type | Lightweight - see Section 6 |
| **Subscription** | Placer membership tier | user_id, tier, started_at, expires_at, status | |

---

## 3. Business Model & Pricing Structure

### Revenue Streams
| Stream | Target | Model |
|--------|--------|-------|
| **Placer Membership** | Placers | Annual subscription (tiers: basic → premium) |
| **Host Transaction Fee** | Hosts | 5-8% of monthly rent collected through platform |
| **Promoted Listings** | Hosts | Optional paid upgrade for visibility |

### Pricing Principles
- **Hosts are free** to sign up and list — supply must be easy
- **Placers pay** for full access to contact hosts and messaging
- **Tiered access** — free browse, paid to contact

---

## 4. User Flows

### Placer Flow
```
1. Browse listings (free, map-based)
2. Filter: location, size, utilities, price, lifestyle preferences
3. View listing, check host lifestyle match, availability
4. Create profile → Pay membership → Unlock contact
5. Send enquiry / connection request
6. Message thread with Host
7. Confirm booking → Complete exchange
```

### Host Flow
```
1. Create free account → Basic verification
2. Create listing: location, photos, utilities, pricing, lifestyle preferences
3. Set availability and interaction preferences
4. Receive enquiries/messages from Placers
5. Review Placer profile
6. Accept/reject → Confirm booking
7. Host the Placer
```

---

## 5. Discovery & Search System

### Search Architecture
- **Primary utility:** Map-based search with filters
- **Key filters:** 
  - Standard: location radius, lot size, utility hookups, price range, pet-friendly, long-term vs short-term, availability dates
  - **Lifestyle Matching (CORE for Perch):**
    - Host lives on property? (yes / no / sometimes)
    - Host interaction preference? (none / occasional / active_community)
    - Placer wants to live near host? (yes / no)
    - Placer wants community? (yes / no)
- **Saved searches:** Email alerts for new listings matching criteria
- **Smart matching:** Based on lifestyle compatibility first, then location/price

### Discovery Principles
- Search is **pre-qualification** — filter to find compatible matches
- **Lifestyle fit is the primary matching factor** — not just location/price
- Host interaction preferences + Placer preferences = best matches shown first

---

## 6. Trust & Safety System

> **Important:** Unlike Workaway/Worldpackers where travelers can be exploited, Perch matches equal property-owning parties. Trust system is lighter.

### Simplified Verification
| Layer | Description |
|-------|-------------|
| **Email/Phone Verification** | Basic contact validation |
| **Listing Verification** | Confirm listing is real (automated or manual check) |

### Trust Components (Lightweight)
- **Basic verification** — users are real
- **Listing authenticity** — photos/descriptions are genuine
- **Optional reviews** — lightweight feedback after placement, not a core trust signal
- **Support** — help centre + ticketing for disputes

### Why Lighter Trust System Works
- **No power imbalance** — both sides are property stakeholders
- **Smaller market** — less volume means less bad actor risk
- **Community-driven** — tiny house community is self-policing to some extent
- **Focus on lifestyle matching** rather than extensive vetting

---

## 7. Messaging & Communication

### System Design
- **In-platform messaging only** — no personal contact info exchanged until both agree
- **Read receipts** — know when messages are seen
- **Application flow:** Structured enquiry vs open message

### Conversation States
- `enquiry` → `negotiation` → `confirmed` → `active` → `completed`

---

## 8. Listings & Availability Management

### Listing Fields
| Field | Type | Required |
|-------|------|----------|
| Title | String | Yes |
| Description | Text | Yes |
| Location | Coordinates + Address | Yes |
| **Lives on Property** | Enum (yes/no/sometimes) | Yes |
| **Interaction Preference** | Enum (none/occasional/active_community) | Yes |
| Land Size | Numeric | Yes |
| Utilities | Array | Yes |
| Zoning Info | Text | Yes |
| Pet Policy | Enum | Yes |
| Guest Policy | Enum | Yes |
| Photos | Array | Yes |
| Pricing | Numeric | Yes |
| Availability Calendar | Date Range | Yes |

### Listing Statuses
- `draft` → `published` → `under_negotiation` → `occupied` → `unavailable`

---

## 9. Agreements & Payments

### Agreement System
- **Standardised lease/licence templates** — jurisdiction-aware (Australian states initially)
- **E-signature integration** (optional)
- **Payment processing:** Card or bank transfer, recurring monthly billing
- **Platform fee collection:** Automatic disbursement to Host minus 5-8%

---

## 10. Technical Architecture Layers

### 5-Layer System Design

| Layer | Perch Implementation |
|-------|---------------------|
| **1. Supply Acquisition** | Host signup (free) → Create listing with lifestyle profile → Publish |
| **2. Discovery** | Map search + lifestyle filters, saved searches, alerts |
| **3. Conversion** | Placer profile → Pay to contact → Message → Book |
| **4. Trust & Safety** | Lightweight verification, optional reviews, support |
| **5. Monetization** | Placer subscription + Host transaction fee |

---

## 11. Key Product Lessons (Updated for Perch)

1. **One side free** — Hosts must be able to list easily, or marketplace feels empty
2. **Lifestyle matching is core** — filters for interaction preferences, not just property specs
3. **Lightweight trust** — verify listings are real, no extensive vetting needed
4. **Monetize access** — Placers pay to contact; Hosts supply free
5. **Design the "match" moment** — Browse → Filter by lifestyle → Contact → Confirm → Host

---

## 12. Out of Scope (V1)

- Physical inspections or site assessments
- Insurance products (future partnership)
- Builder/manufacturer directory (future)
- Financing tools (future)
- Multi-country expansion beyond AU (future)

---

## 13. References & Inspirations

- Workaway (directory-style)
- Worldpackers (verification)
- TrustedHousesitters (simple exchange)
- HelpX / WWOOF (niche focus)
- HelpStay (curated exchanges)

---

*Document updated: 2026-04-14*
*Key change: Lifestyle matching (interaction preferences) is now core to search and entities. Trust system simplified for smaller market with equal parties.*
