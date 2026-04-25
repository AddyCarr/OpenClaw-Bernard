# AI Voice Agents — Master Business Document (MBD)

**Project:** Sitekick → AI Voice Agents  
**Primary Infrastructure:** Retell AI  
**Partner:** Tim (mentor, co-founder)  
**Created:** 2026-04-24  
**Status:** Research/Implementation Phase

---

## 1. Executive Summary

AI Voice Agents for Sitekick will provide 24/7 phone answering for tradie clients, handling missed calls, after-hours inquiries, and lead capture. The system uses AI to answer calls, qualify leads, and route to humans when needed.

**Primary Provider:** Retell AI  
**Use Case:** Missed call routing, after-hours coverage, lead qualification

---

## 2. Platform Overview: Retell AI

### What Is Retell AI?

Retell is a comprehensive platform for building, testing, deploying, and monitoring reliable **AI phone agents**. It handles the entire phone call lifecycle — from voice to text to AI processing back to voice.

### Core Capabilities

| Capability | Description |
|------------|-------------|
| **Build** | Create agents via conversation flow or prompt-based templates |
| **Test** | Web-based playground + automated simulation testing |
| **Deploy** | Inbound/outbound calls, custom telephony via SIP |
| **Monitor** | Webhooks for real-time events, post-call analytics |

### Agent Types

| Type | Best For |
|------|----------|
| **Conversation Flow Agent** | Structured conversations, specific workflows |
| **Single/Multi Prompt Agent** | Dynamic, less structured conversations |

---

## 3. Pricing (Retell AI)

### Cost Breakdown

| Component | Cost per Minute |
|-----------|-----------------|
| **Conversation Voice Engine** | $0.055/min |
| **Text-to-Speech (basic)** | $0.015/min |
| **Text-to-Speech (ElevenLabs)** | $0.040/min |
| **LLM (GPT 4.1 Mini)** | $0.016/min |
| **LLM (GPT 4.1)** | $0.045/min |
| **LLM (Claude 4.5 Sonnet)** | $0.080/min |
| **Knowledge Base Add-on** | +$0.005/min |
| **Advanced Denoising** | +$0.005/min |

### Example Total Costs

| Setup | Approximate Cost |
|-------|------------------|
| Basic (cheap voice + mini LLM) | $0.07-0.14/min |
| Standard (Retell voice + GPT 4.1) | $0.13-0.20/min |
| Premium (ElevenLabs + Claude Sonnet) | $0.25-0.35/min |

### Enterprise Pricing
- Spending >$3,000/month: Negotiated discounts to ~$0.05+/min
- Contact Retell for volume pricing

---

## 4. Architecture & Flow

### The Target Setup (Sitekick Use Case)

```
Customer calls Sitekick number
        ↓
[Ring for 5-10 seconds - human reachable]
        ↓
[No answer] → AI Voice Agent (Retell) picks up
        ↓
AI greets, asks how to help
        ↓
[Query handling]
  ├── Can answer → Provide info, take message
  ├── Qualify lead → Collect details, SMS confirmation
  ├── Complex → Transfer to Adam's mobile
  └── After hours → Take message, schedule callback
```

### Components Needed

| Component | Provider | Purpose |
|-----------|----------|---------|
| AI Voice Agent | Retell AI | Handle calls, process queries |
| Phone Number | Retell (or Twilio) | Receive inbound calls |
| LLM | OpenAI / Anthropic | Brain of the agent |
| TTS Voice | Retell / ElevenLabs | Speak to callers |
| Knowledge Base | Retell | Sitekick pricing, FAQ, services |
| SMS Integration | Mobile Message | Send SMS confirmations |
| CRM/Transfer | Zapier/Make.com | Route to human, log calls |

---

## 5. Implementation Steps

### Phase 1: Setup (Week 1)
- [ ] Create Retell AI account
- [ ] Add payment method
- [ ] Purchase phone number (or connect existing)
- [ ] Create first test agent

### Phase 2: Build Agent (Week 2)
- [ ] Design conversation flow
- [ ] Add Sitekick knowledge base (pricing, services, FAQ)
- [ ] Configure transfer to mobile
- [ ] Set up voicemail handling

### Phase 3: Integrations (Week 3)
- [ ] Connect Mobile Message for SMS
- [ ] Set up Zapier/Make.com for CRM logging
- [ ] Configure webhook notifications

### Phase 4: Testing & Launch (Week 4)
- [ ] Test in playground
- [ ] Simulation testing
- [ ] Live test calls
- [ ] Deploy to production

---

## 6. Knowledge Base Content

### Sitekick Information to Include

| Category | Content |
|----------|---------|
| **Services** | 1-page website ($X), 5-page website ($X), quote forms, SMS routing |
| **Pricing** | Build costs, hosting ($49/mo), domain registration |
| **Process** | 1-2 week build time, review cycle, go-live |
| **Industries** | Electricians, plumbers, concreters, handymen, landscapers, etc. |
| **FAQ** | Turnaround time, revisions included, stock photos |
| **Contact** | Adam's mobile, email, Calendly link |

---

## 7. Key Features to Configure

### Voice Settings
- Voice selection (Australian English preferred)
- Speaking speed (slightly slower for clarity)
- Response latency optimization

### Conversation Flow
1. Greeting: "Hi, you've reached Sitekick. How can I help?"
2. Qualification: Gather name, phone, service interest
3. Action: Answer / Take message / Transfer / Schedule callback

### Fallback Scenarios
- Caller wants to speak to person → Transfer
- Technical question → Take message, Adam calls back
- After hours → "We're currently closed. Leave a message..."

### Post-Call Actions
- Log to CRM
- Send SMS confirmation (if lead)
- Trigger webhook for Adam notification

---

## 8. Compliance (Australia)

### Requirements
- **Do Not Call Register:** Don't call numbers on DNCR
- **Privacy Act:** Store call recordings securely
- **Opt-out:** Honor requests to stop calling
- **ID:** May need to identify as AI when asked

---

## 9. Success Metrics

| Metric | Target |
|--------|--------|
| Calls answered by AI | 80%+ |
| Lead capture rate | 60%+ |
| Customer satisfaction | >4/5 |
| Average response time | <10 seconds |
| False transfer rate | <20% |

---

## 10. Competition & Alternatives

### Other Platforms Considered
| Platform | Pros | Cons |
|----------|------|------|
| **Vapi** | Developer-friendly, good API | Less dashboard-focused |
| **Bland AI** | Enterprise features | More complex |
| **GoHighLevel** | All-in-one CRM | Less flexible for custom flows |
| **JustCall** | Sales-focused | Less focused on AI agents |

### Why Retell?
- All-in-one platform (build, test, deploy, monitor)
- Good knowledge base integration
- Clean dashboard for non-developers
- Competitive pricing
- Active development

---

## 11. Next Steps

- [ ] Finalize pricing package for clients
- [ ] Create agent prompt/script
- [ ] Set up Retell account
- [ ] Build test agent
- [ ] Connect phone number
- [ ] Test with Tim

---

## 12. Related Documents

- `context/sitekick/ai-voice-agents/MASTER-TODO.md` — Action items
- `context/sitekick/ai-voice-agents/01-retail-ai-deep-dive.md` — Initial research
- `context/sitekick/ai-voice-agents/02-onboarding-technical-lead.md` — Onboarding guide

---

*Document created: 2026-04-24*
*Primary source: Retell AI documentation (docs.retellai.com)*