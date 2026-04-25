# Prevent Toll Fraud on your AI Voice Agents

Source: https://www.retellai.com/blog/prevent-toll-fraud-on-your-ai-voice-agents-with-retell-ai

---

Toll fraud can drain your budget overnight - bills jumping from $500 to $15,000 in days.

## Attack Scenarios

- **Bot Farms** - Thousands of simultaneous calls consuming minutes
- **Premium Number Routing** - Fraudsters dial expensive numbers, you pay
- **Resource Exhaustion** - Spam blocks real customers
- **Data Harvesting** - Probing for vulnerabilities

## Solution: Public Keys + reCAPTCHA

### How It Works

1. **Public Keys** - Digital handshake verifying requests before call initiation
2. **Google reCAPTCHA** - Invisible human verification, stops bots

## Setup Steps

### Step 1: Create reCAPTCHA Keys
- Go to Google API Console
- Create project
- Add domains (production + staging)
- Copy Site Key and Secret Key

### Step 2: Configure Public Keys in Retell
- Settings → Public Keys → Add New
- Match domains from reCAPTCHA
- Enter Secret Key
- Copy generated Site Key

### Step 3: Implement Chat Widget
- Copy widget code from Retell docs
- Insert Site Key, Public Key, Agent ID

### Step 4: Test
- Test in incognito browser
- Verify legitimate users can access
- Monitor dashboard

## ROI of Security

1. **Cost Savings** - Save thousands monthly
2. **Enhanced Trust** - Customers feel secure
3. **Improved Reliability** - Filter malicious traffic
4. **Scalability** - Deploy without multiplying risk
5. **Compliance** - Audit trail for industries