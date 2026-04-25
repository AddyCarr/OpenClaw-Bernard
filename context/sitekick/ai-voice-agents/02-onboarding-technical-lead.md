# Retail AI Onboarding — Technical Lead Guide

**For:** Adam (coming on as Technical Lead with Tim)
**Created:** 2026-04-23

---

## Your Setup: What Tim Has

Tim has already set up Retail AI. You'll:
1. Create your own Retail AI account
2. Import his agent via HTML export
3. Inspect, analyze, and learn the system

---

## Core Infrastructure Components

### 1. Phone Number (Twilio / VoIP)
- Receives inbound calls
- Routes to AI or human based on timeout rules
- Can forward to mobile after hours

### 2. AI Voice Agent (Retail AI)
- The "brain" that answers calls
- Uses LLM to understand and respond
- Configurable with system prompts, tools, knowledge base

### 3. Knowledge Base
- Documents/URLs the AI can reference
- Your Sitekick pricing, services, FAQ
- Answers common questions automatically

### 4. Tools / Integrations
- Send SMS to customer
- Transfer to human (Tim's mobile)
- Book calendar appointments
- Update CRM records
- Send webhook notifications

### 5. Analytics Dashboard
- Call logs, durations, outcomes
- Transcription recordings
- Success/fallback metrics

---

## Quick Start Steps

### Step 1: Create Your Account
- Go to [retail.ai](https://retail.ai) or similar
- Sign up with your email

### Step 2: Import Tim's Agent
- Ask Tim for the HTML export file
- Go to: Settings → Import → Upload his file
- Your copy will appear in your dashboard

### Step 3: Understand the Config
Key areas to inspect:
| Section | What You'll See |
|---------|-----------------|
| **System Prompt** | How the AI is instructed to behave |
| **Knowledge Base** | What info it can access |
| **Tools Enabled** | What actions it can take |
| **Phone Numbers** | What numbers route to this agent |
| **Schedule** | When AI vs human answers |

### Step 4: Test It
- Call the number from your phone
- Talk to your own imported agent
- See how it responds

### Step 5: Modify & Learn
- Change the greeting
- Add a new tool
- Test different scenarios

---

## Tips & Hacks for Technical Lead

### 🔧 Quick Wins
1. **Start simple** — Don't overcomplicate the prompt initially
2. **Use "工具" (Tools)** — Enable SMS first, it's easiest to test
3. **Check the transcripts** — Every call is recorded and transcribed

### 🐛 Troubleshooting
| Problem | Fix |
|---------|-----|
| AI not answering | Check phone number is connected |
| AI giving wrong info | Update knowledge base |
| Calls going to voicemail | Check ring timeout settings |
| Transfer not working | Verify phone number in tools |

### 📊 Key Metrics to Watch
- **Answer rate** — % of calls answered by AI
- **Escalation rate** — % requiring human
- **Average call duration** — Too short = wrong responses?
- **Fallback count** — How often AI says "let me transfer you"

### 🔄 Common Settings to Adjust
- Greeting message
- Wait time before fallback
- Voice selection (accent/speed)
- Knowledge base refresh

---

## Quick Reference Commands

| Action | Where in Platform |
|--------|-------------------|
| Add knowledge | Knowledge → Upload |
| Change greeting | Voice → Greeting |
| Set hours | Schedule → Business Hours |
| Transfer to mobile | Tools → Transfer |
| View calls | Analytics → Call Log |
| Export agent | Settings → Export |

---

## Your First Week Checklist

- [ ] Create Retail AI account
- [ ] Import Tim's agent
- [ ] Make 5 test calls
- [ ] Review 3 call transcripts
- [ ] Change greeting to test editing
- [ ] Add one new piece to knowledge base
- [ ] Enable SMS tool and test it
- [ ] Set up your schedule/hours
- [ ] Review analytics for 10 calls
- [ ] Identify one area to improve

---

## Need Help?

- Retail AI docs: Check platform Help section
- Tim: He's your mentor, ask specific questions
- Test often: Make calls, listen to recordings

---

*Good luck! You're jumping in at a good point — the system is set up, now you learn by doing.*