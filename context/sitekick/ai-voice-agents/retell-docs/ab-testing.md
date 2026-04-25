# Ab Testing

Source: https://docs.retellai.com/deploy/ab-testing

---

A/B Testing - Retell AI
Skip to main content
Retell AI home page

Search...

⌘KAsk AI

Search...

Navigation
Deploy
A/B Testing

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

On this pageWhere A/B testing is available
How it works
Where to configure
View analytics by agent version
A/B testing vs dynamic agent selection

A/B testing lets you compare multiple agents or scripts by sending a percentage of traffic to each. You define a traffic split (for example, 80% to one agent and 20% to another) so you can test different prompts, voices, or flows without changing your main agent.
​

Where A/B testing is available

A/B testing is supported for:

Inbound calls — Calls received on a phone number

Outbound calls — Calls made from a phone number

Inbound chats — Incoming chat conversations

Outbound chats — Chat sessions you initiate

​

How it works

Multiple agents: Bind or assign two or more agents to the same number or chat configuration.

Traffic split: Set the percentage of traffic each agent receives (e.g., 80% / 20%). Traffic is distributed according to this split.

Use cases: Test different scripts on marketing or support calls, try prompt or voice changes, or compare conversation flows in chat.

​

Where to configure

Phone numbers (calls): On the phone number configuration page, the A/B Testing toggle appears next to the Call Agent field. Turn it on to bind multiple agents and set a traffic split. The screenshot below shows the control with A/B testing disabled.

After you turn the toggle on, you can add one or more agents and set the traffic percentage for each (for example, one agent at 100% or a split such as 80% / 20%).

Click Edit to open the A/B Testing modal. There you choose which agents to use and set a weight (percentage) for each. You can add multiple agents and remove or adjust them; the weights must total 100%. Click Deploy to save.

After you click Deploy, the configuration is active. The Call Agent section shows each agent and its traffic percentage (for example, a 50/50 split). You can click Edit anytime to change the agents or weights.

ContextConfigure in
Inbound callsNumber configuration: bind multiple agents to the number and set the traffic split. See Receive calls.
Outbound callsNumber configuration: bind multiple agents for outbound and set the traffic split. See Outbound calls.
Chat (inbound & outbound)Chat agent or widget configuration where you assign the chat agent; enable A/B testing and set the traffic split. See Create Chat Completion and Chat widget.

​

View analytics by agent version

After you deploy an A/B test, you can compare performance by specific agent versions in the Analytics dashboard.

Open Analytics in the Retell dashboard.

Set a date range that covers your experiment period.

In the filter bar, click Agent (or click Filter and add Agent).

In the left panel, select the agent(s) used in your A/B test.

In the right panel, select the specific version(s) you want to analyze (for example, Version 3 vs Version 4 of the same agent).

Click Save to apply the filter.

All charts on the page will update to the selected agent-version scope, so you can compare metrics (such as call success rate, duration, and latency) for each variant.
For more details on Analytics, see Get analytics insight.
​

A/B testing vs dynamic agent selection

 A/B testing

 Dynamic selection (webhook / API)

Use when you want a random percentage-based split. Traffic is distributed according to the percentages you set, with no per-call or per-chat logic.
Use when you want to choose the agent per call or per chat based on caller, context, or other data. For inbound calls, use the Inbound Call Webhook. For outbound calls or chats, pass the agent (or other overrides) in the API when you create the call or chat.

Was this page helpful?
YesNo

Purchase phone numberCustom Telephony Overview
⌘I

Assistant

Responses are generated using AI and may contain mistakes.