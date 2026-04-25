# Fraud Protection

Source: https://docs.retellai.com/reliability/fraud-protection

---

Fraud Protection - Retell AI
Skip to main content
Retell AI home page

Search...

⌘KAsk AI

Search...

Navigation
Reliability & Debugging
Fraud Protection

Documentation
API Reference
Video Tutorials
Deprecation Notice

Community

Changelog

Status

Pricing

Enterprise Plan

Introduction

Get Started

Build your first phone agent in 5 minutes

SDKs

MCP Server

Build

Setup single / multi prompt agent

Setup conversation flow agent

Create chat agent

Set language for your agent

Understand user speech better

Generate better responses from LLM

Customize the synthesized speech

Integrate telephony features

Provide context to the agent

Guardrails

Test

Testing Overview

LLM Playground

LLM Simulation Testing

Audio Testing

Deploy

Purchase phone number

A/B Testing

Connect to custom telephony providers via SIP

Make & receive phone calls

International Calling and Fees

Create Chat Completion

Retell Website Widget

Send & receive SMS

Setup versioning for agents

Compare agent versions

Create Batch calls

Increase call pickup rate

Connect to web call

Understand concurrency & limits

Monitor

Monitor sessions via dashboard

Get analytics insight

Alerting

Register & handle webhooks

Post Call Analysis

Reliability & Debugging

Reliability Overview

Latency

Fix agent behaviors

Debug phone call issues

Prevent abuse

Fraud Protection

Accounts and Workspace

Workspace

Account

Access Control

KYC Verification

Billing

Keys

Privacy

Other Topics

Custom LLM

Audio Basics

Integrations

HubSpot Integration

Network Ecosystem

Partner Program

Affiliate Program

AI Quality Assurance

AI Quality Assurance

Create QA

View QA Results

AI QA Metrics

Address Metric Issues

On this pageOverview
Rate Limiting
Enabling Fraud Protection
How It Works
Geographic Restrictions
Allowed Inbound Countries
Allowed Outbound Countries
Configuring via API
Sanctioned Countries
Best Practices

​

Overview

Retell provides fraud protection features to help you prevent abuse of your voice AI agents. These features complement the general abuse prevention measures and give you fine-grained control over how your agents are accessed.
​

Rate Limiting

When using public keys to authenticate calls from your frontend, you can enable fraud protection to automatically rate limit requests based on IP address and destination phone number.
​

Enabling Fraud Protection

You can enable fraud protection when creating or updating a public key:

Navigate to Public Keys in your Retell dashboard

Click on the public key you want to configure

Toggle on Fraud Protection

Save your changes

​

How It Works

When fraud protection is enabled on a public key:

Requests are rate limited based on the combination of the caller’s IP address and the destination phone number

This prevents bad actors from using the same IP to spam calls to premium rate numbers

The rate limiting applies to outbound phone calls and SMS initiated via public key authentication

For maximum protection, combine fraud protection with Google reCAPTCHA to prevent bot abuse.

​

Geographic Restrictions

You can restrict which countries are allowed to make inbound calls to your Retell phone numbers, and which countries your phone numbers can make outbound calls to. This helps prevent International Revenue Sharing Fraud (IRSF) and limits your exposure to unwanted traffic.
​

Allowed Inbound Countries

Restrict which countries can call your Retell phone numbers:

Navigate to Phone Numbers in your Retell dashboard

Click on the phone number you want to configure

Under Allowed Inbound Countries, add the countries that should be allowed to call this number

Changes are saved automatically.

When configured, calls from countries not on the list will be automatically rejected.
​

Allowed Outbound Countries

Restrict which countries your phone numbers can call:

Navigate to Phone Numbers in your Retell dashboard

Click on the phone number you want to configure

Under Allowed Outbound Countries, add the countries this number should be allowed to call

Changes are saved automatically.

When configured, outbound calls to countries not on the list will be blocked.
​

Configuring via API

You can also configure geographic restrictions via the Update Phone Number API:

curl -X PATCH "https://api.retellai.com/update-phone-number/+14155551234" \
 -H "Authorization: Bearer YOUR_API_KEY" \
 -H "Content-Type: application/json" \
 -d '{
 "allowed_inbound_country_list": ["US", "CA", "GB"],
 "allowed_outbound_country_list": ["US", "CA"]
 }'

Use ISO 3166-1 alpha-2 country codes (e.g., “US” for United States, “CA” for Canada, “GB” for United Kingdom).
To remove restrictions, set the list to null:

curl -X PATCH "https://api.retellai.com/update-phone-number/+14155551234" \
 -H "Authorization: Bearer YOUR_API_KEY" \
 -H "Content-Type: application/json" \
 -d '{
 "allowed_inbound_country_list": null,
 "allowed_outbound_country_list": null
 }'

​

Sanctioned Countries

The following countries are always blocked regardless of your configuration:
CountryCode
CubaCU
IranIR
North KoreaKP
SyriaSY
RussiaRU
BelarusBY
VenezuelaVE

Calls to or from these countries will be automatically rejected.
​

Best Practices

Enable fraud protection on all public keys - This adds an extra layer of protection against abuse at minimal cost

Combine with reCAPTCHA - Use both fraud protection and reCAPTCHA for web-initiated calls to prevent bot abuse

Start with restrictive country lists - Begin with only the countries you need and expand as necessary

Monitor for blocked calls - Use webhooks to track when calls are blocked due to geographic restrictions

Review regularly - Periodically review your country restrictions to ensure they match your current business needs

Was this page helpful?
YesNo

Prevent abuseWorkspace
⌘I

Assistant

Responses are generated using AI and may contain mistakes.