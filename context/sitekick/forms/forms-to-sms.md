# Form to SMS Setup — Sitekick Service

**Purpose:** Send form submission notifications to client via SMS (optional add-on service)
**Provider:** Mobile Message (Australian SMS infrastructure) — https://mobilemessage.com.au
**Integration:** Zapier OR Make.com (for webhook → SMS workflow)
**Forms:** Elementor Pro forms on Sitekick client sites
**Created:** 2026-04-23
**Status:** Verified by Adam

---

## Overview

When a website form is submitted:
1. Form sends data to website admin (email) — standard Elementor Pro behavior
2. Optional: Webhook triggers → Zapier/Make.com catches it → calls Mobile Message API → SMS sent to client
3. Client can choose: Email only | SMS only | Both

**Service Options for Clients:**
| Option | Description | Price |
|--------|-------------|-------|
| Email only | Standard form submission to email | Included in site price |
| SMS only | Form triggers SMS to client | Additional service |
| Both | Email + SMS notification | Additional service |

---

## Components

| Component | Purpose |
|-----------|---------|
| **WordPress/Elementor Pro** | Form builder, email on submit |
| **Zapier** | Webhook catch, API call orchestration |
| **Mobile Message API** | Sends SMS to Australian mobile numbers |

---

## Step-by-Step Setup

### Step 1: Mobile Message API Credentials

1. Log into Mobile Message: https://app.mobilemessage.com.au/
2. Get your **API Username** and **API Password**
3. Note your **Sender ID** (can be alphanumeric, e.g., "Sitekick")

**API Endpoint:**
```
Base URL: https://api.mobilemessage.com.au/v1/messages
Auth: HTTP Basic Auth (username:password)
```

---

### Step 2: Choose Integration Tool

| Tool | Free Tier | Notes |
|------|-----------|-------|
| **Zapier** | 100 runs/month | Well documented, widely used |
| **Make.com** | 1000 operations/month | Often better free limits, same functionality |

Choose based on volume needs. Setup is similar for both.

---

### Step 3: Set Up Elementor Pro Form Webhook

1. Open your form in Elementor Pro
2. Go to **Actions After Submit**
3. Add **Webhook**
4. Enter Zapier webhook URL (from Step 3)

---

### Step 3: Set Up Zapier Workflow

**Trigger: Catch Hook**
- Create new Zap
- Trigger: "Catch Hook"
- Copy the webhook URL
- Paste into Elementor form webhook settings
- Test by submitting a form

**Action: Mobile Message - Send SMS**
- Action: "Code" or use Webhook
- Method: POST
- URL: `https://api.mobilemessage.com.au/v1/messages`
- Headers:
  ```
  Content-Type: application/json
  Authorization: Basic [base64 encoded username:password]
  ```
- Body:
  ```json
  {
    "messages": [
      {
        "to": "{{client_mobile_number}}",
        "message": "New enquiry from {{form_name}}: {{all_fields}}",
        "sender": "Sitekick"
      }
    ]
  }
  ```

---

### Step 4: Map Form Fields to SMS

In Zapier, map form fields to the SMS message:

| Form Field | SMS Variable |
|------------|--------------|
| Client Name | {{name}} |
| Client Email | {{email}} |
| Client Phone | {{phone}} |
| Message | {{message}} |
| All Fields | {{all_fields}} |

---

## Example SMS Output

**To:** 0412 345 678
**From:** Sitekick
**Message:**
```
New Sitekick Enquiry from John:
- Name: John Smith
- Email: john@example.com
- Phone: 0412 345 678
- Service: Custom Website
- Message: Looking for a quote...
```

---

## Mobile Message API Reference

### Send SMS (POST)

```bash
curl -u USERNAME:PASSWORD -X POST https://api.mobilemessage.com.au/v1/messages \
  -H "Content-Type: application/json" \
  -d '{
    "messages": [
      {
        "to": "0412345678",
        "message": "Your message here",
        "sender": "Sitekick"
      }
    ]
  }'
```

### Parameters

| Parameter | Required | Description |
|-----------|----------|-------------|
| `to` | Yes | Recipient mobile (04XX XXX XXX or +614XX XXX XXX) |
| `message` | Yes | SMS content (up to 1530 chars GSM-7) |
| `sender` | No | Alphanumeric sender ID (max 11 chars) |
| `custom_ref` | No | Tracking reference |

### Limits
- Up to 100 messages per request
- 5 simultaneous requests max
- Rate limited (HTTP 429 if exceeded)

---

## Cost Estimate

| Item | Cost (approx) |
|------|---------------|
| Mobile Message SMS | ~$0.08-0.12 per SMS (AU) |
| Zapier | Free tier: 100 runs/month |
| | Starter: $20/month for more runs |
| Domain/Host | Already included in Sitekick |

---

## Alternative Without Zapier

If you prefer not to use Zapier, you can:

1. **WordPress Plugin:** Use a plugin like "WP Webhooks" to call API directly
2. **Custom Code:** Add PHP to theme functions.php to call Mobile Message API on form submit
3. **Make.com:** Alternative to Zapier (sometimes cheaper)

---

## Verification Checklist

- [ ] Mobile Message account active with API credentials
- [ ] Sender ID configured
- [ ] Zapier account created
- [ ] Webhook URL generated in Zapier
- [ ] Elementor form webhook configured
- [ ] Test submission successful → SMS received

---

*Document created: 2026-04-23*
*Verified by: Adam Carr (pending)*