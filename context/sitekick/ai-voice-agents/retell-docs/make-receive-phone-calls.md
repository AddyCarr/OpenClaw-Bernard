# Make Receive Phone Calls

Source: https://docs.retellai.com/deploy/outbound-call

---

Outbound Calls (Make Calls) - Retell AI
Skip to main content
Retell AI home page

Search...

⌘KAsk AI

Search...

Navigation
Make & receive phone calls
Outbound Calls (Make Calls)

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

Outbound Calls (Make Calls)

Inbound calls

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
Prerequisites
Step 1: Bind Agents to Phone Numbers
Configuration Options
Flexible Agent Assignment
A/B Testing
Step 2: Make Outbound Calls
International Calling Restrictions
Call Parameters
API Implementation
Step 3: Configure CPS (Calls Per Second)
Understanding CPS Limits
Default Limits & Scaling
Important Considerations
Best Practices for High-Volume Calling
Step 4: Monitor Call Details
Available Monitoring Methods
1. API Polling
2. Real-time Webhooks
Additional Resources

​

Overview

This guide covers how to make outbound calls with your Retell agents. Before proceeding, ensure you have:

Created and configured an agent

Purchased or imported phone numbers

Set up your API credentials

​

Prerequisites

Phone Number: A Retell-managed or imported number

Agent: A configured agent ready for outbound calls

API Key: Your Retell API key for authentication

​

Step 1: Bind Agents to Phone Numbers

Before making calls, you must assign agents to your phone numbers. This configuration determines how your number handles both inbound and outbound calls.
​

Configuration Options

SettingPurposeUse Case
Inbound AgentHandles incoming calls to this numberCustomer support, callbacks
Outbound AgentUsed when making calls from this numberSales outreach, notifications

​

Flexible Agent Assignment

Different agents: Use specialized agents for inbound vs outbound

Outbound only: Leave inbound agent unset to prevent callbacks

Inbound only: Configure only inbound agent for receive-only numbers

After binding an inbound agent, your number is immediately ready to receive calls. Test it by calling the number!

​

A/B Testing

See A/B Testing.
​

Step 2: Make Outbound Calls

​

International Calling Restrictions

Retell-purchased numbers: Retell supports calling to 15 countries.Imported numbers: International calling depends on your telephony provider’s settings.

​

Call Parameters

When making outbound calls (v2), these parameters are supported:
ParameterTypeExampleDescription
from_numberstring (E.164)+14157774444Your Retell-managed or imported number.
to_numberstring (E.164)+12137774445Destination number.
override_agent_idstringagent_abc123Override the agent used for this call (optional).
override_agent_versioninteger1Version of the override agent; defaults to latest if omitted.
agent_overrideobjectSee belowPer-call partial overrides for agent/response engine (optional).
metadataobject{ "customer_id": "cust_123" }Free-form metadata stored with the call (size limit applies).
retell_llm_dynamic_variablesobject{ "name": "John" }Key–value strings injected into prompts/tools (optional).
custom_sip_headersobject{ "X-Call-ID": "123" }Outbound SIP headers forwarded to your provider (optional).
ignore_e164_validationbooleanfalseOnly for custom telephony. Bypass E.164 validation for special routing.

Agent overrides let you adjust per-call behavior without changing the saved agent. See “Agent Overrides” in the Create Phone Call API for supported fields and examples.

​

API Implementation

For complete parameter documentation, see Create Phone Call API Reference.
Node

Python

const registerCallResponse = await retell.call.createPhoneCall({
 from_number: '+14157774444', // replace with the number you purchased
 to_number: '+12137774445', // replace with the number you want to call
 // Optional: per-call agent selection and overrides
 override_agent_id: 'agent_abc123',
 override_agent_version: 0, // or omit to use latest
 agent_override: {
 agent: {
 voice_speed: 1.1,
 enable_backchannel: true,
 },
 // retell_llm or conversation_flow overrides are also supported
 },

 retell_llm_dynamic_variables: { // dynamic variables (optional, string values only)
 name: 'John Doe',
 blood_group: 'B+'
 }, 
 custom_sip_headers: { // replace with custom sip headers you want to send (optional)
 X-Custom-Header: 'Custom Value'
 }
});
console.log(registerCallResponse);

​

Step 3: Configure CPS (Calls Per Second)

​

Understanding CPS Limits

CPS (Calls Per Second) controls how many outbound calls you can initiate per second. This prevents system overload and ensures call quality.
​

Default Limits & Scaling

ProviderDefault CPSMaximum CPSNotes
Twilio15Changes take up to 10 minutes
Telnyx116Instant updates
Custom Telephony1Concurrency ÷ 20Based on your concurrency limit

​

Important Considerations

Throttling Protection: Exceeding limits results in rejected calls

Gradual Scaling: Start low and increase based on actual needs

Provider Limits: Your telephony provider may have additional restrictions

Cost Impact: Higher CPS may increase telephony costs

​

Best Practices for High-Volume Calling

Implement retry logic with exponential backoff to handle throttling gracefully:

// Example retry logic
const maxRetries = 3;
let retryDelay = 1000; // Start with 1 second

for (let i = 0; i < maxRetries; i++) {
 try {
 await makeCall();
 break;
 } catch (error) {
 if (error.code === 'rate_limited') {
 await sleep(retryDelay);
 retryDelay *= 2; // Exponential backoff
 }
 }
}

​

Step 4: Monitor Call Details

​

Available Monitoring Methods

​

1. API Polling

Use Get Call API to retrieve:

Full transcript

Call recording

Latency metrics

Function call logs

Call duration and status

​

2. Real-time Webhooks

Set up webhooks to receive instant notifications for:

Call Started: When the call connects

Call Ended: Final status and duration

Call Analyzed: Transcript and analysis ready

Call Failed: Error details and reasons

Webhooks provide real-time updates without polling, making them ideal for production systems.

Triggering Outbound Calls (Using Make.com)

​

Additional Resources

Community Templates: Real-world outbound calling examples

Batch Calling Guide: For high-volume campaigns

Webhook Setup: Configure real-time notifications

Was this page helpful?
YesNo

Amazon ConnectReceive calls
⌘I

Assistant

Responses are generated using AI and may contain mistakes.