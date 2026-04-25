# Retail AI Voice Agents — Deep Dive Research

**Project:** Sitekick → AI Voice Agents
**Created:** 2026-04-23
**Purpose:** Understand retail AI voice systems, how they work, and how to implement for Sitekick

---

## What Are Retail AI Voice Agents?

AI voice agents are **automated phone answering systems** that use natural language processing (NLP) to handle customer calls — 24/7. They can answer questions, process orders, check inventory, and escalate to humans when needed.

### Key Platforms
| Platform | Description | Pricing (approx) |
|----------|-------------|------------------|
| **Vapi** | Developer-focused, low-latency voice AI | $0.10-0.25/min |
| **Bland AI** | Enterprise-grade, voice cloning | $0.10-0.30/min |
| **Retell AI** | Dashboard-based, easy setup | $0.14-0.25/min |
| **Goodcall** | Retail-specific, Shopify integration | Custom pricing |
| **JustCall** | Sales-focused, CRM integration | $39/user/mo |
| **Synthflow** | No-code, SMB focused | $39-99/mo |

---

## How It Works (Core Workflow)

### 4-Step Process:

**1. Call Reception & Greeting**
- Agent answers instantly in natural language
- Identifies caller via Caller ID or CRM data
- Greets personally (e.g., "Hi John, how can I help?")

**2. Intent Understanding**
- Uses NLP to comprehend the query
- Pulls real-time data from integrated systems (inventory, CRM, etc.)
- Uses Voice Activation Detection (VAD) for natural turn-taking

**3. Response & Action**
- Speaks human-like responses (dynamic generation)
- Handles tasks: order placement, bookings, lead qualification
- Sends SMS confirmations, processes payments

**4. Escalation & Learning**
- Transfers to human with conversation summary
- Logs transcripts, updates CRM records
- Improves via machine learning

---

## Your Specific Use Case: Missed Call Routing

### The Flow You Want:

```
Customer calls Sitekick number
        ↓
Rings for 5-10 seconds (human reachable)
        ↓
No answer → AI voice agent picks up
        ↓
AI handles inquiry OR takes message
        ↓
AI can transfer to mobile OR schedule callback
```

### How to Set This Up:

| Priority | Component | When |
|----------|-----------|------|
| **1st** | Team Member (Adam) | Rings first during business hours |
| **2nd** | External Phone | If 1st doesn't answer |
| **3rd** | **AI Voice Agent** | After ring timeout (your 5-10 sec) |

### Platform Options for This Setup:

**Option A: GoHighLevel**
- Built-in IVR with AI backup
- Set ring timeout → AI activates if no answer
- Integrates with CRM, calendars

**Option B: JustCall**
- Assign AI to inbound number
- Set transfer rules to mobile
- Intelligent routing handles the flow

**Option C: Direct VoIP (Twilio + Vapi/Bland)**
- More control, more complex
- Twilio for phone number
- Vapi/Bland for AI voice
- Custom timeout logic

---

## Key Terminology

| Term | Meaning |
|------|---------|
| **IVR** | Interactive Voice Response — menu system ("Press 1 for...") |
| **VAD** | Voice Activation Detection — knows when person is speaking |
| **Ring Timeout** | Seconds before call routes to next option |
| **Escalation** | Transferring to a human |
| **Fallback** | What happens when AI can't handle it |
| **Twilio** | Phone infrastructure provider |

---

## Limitations to Consider

| Limitation | Details |
|------------|---------|
| **Complex queries** | AI struggles with nuanced or emotional calls |
| **Accents/dialects** | May need fine-tuning for Australian English |
| **Legal compliance** | Australian Do Not Call Register, Consumer Law |
| **Data privacy** | Call recording storage, GDPR/Privacy Act |
| **Latency** | Every second counts on phone calls |
| **Spam calls** | ~7% of calls are spam — filter these |

---

## How to Learn Quickly

### 1. Start with a Platform
- **Retell AI** — Easiest dashboard, good docs
- **Vapi** — Great for developers, excellent API
- **GoHighLevel** — All-in-one if you use it for CRM

### 2. Build a Test Agent
- Sign up for free tier
- Create a simple "Hello, how can I help?"
- Test with your own phone number

### 3. Key Resources
- Retell AI YouTube tutorials
- Vapi documentation
- Goodcall blog (retail-specific)
- Join AI voice agent Discord communities

### 4. Experiment with Your Use Case
- Set up a Twilio number ($1/month)
- Point to Vapi/Bland endpoint
- Test missed call scenarios

---

## Quick Start Action Plan

1. **Week 1:** Sign up for Retell AI or Vapi (free tier)
2. **Week 2:** Create test voice agent, connect to test phone number
3. **Week 3:** Set up ring timeout logic (5-10 sec → AI)
4. **Week 4:** Test, iterate, refine responses

---

## Questions to Answer Next

- [ ] Which platform fits best with Sitekick's existing stack?
- [ ] Do you have a VoIP provider (Twilio, GoHighLevel, etc.)?
- [ ] What's the main goal? After-hours coverage? Lead capture? Both?
- [ ] Budget for ongoing per-minute costs?

---

*Last updated: 2026-04-23*
*Source: Web research*