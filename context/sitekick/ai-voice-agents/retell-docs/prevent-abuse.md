# Prevent Abuse

Source: https://docs.retellai.com/reliability/prevent-abuse

---

Prevent abuse - Retell AI
Skip to main content
Retell AI home page

Search...

⌘KAsk AI

Search...

Navigation
Reliability & Debugging
Prevent abuse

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

On this pageAbuse scenarios
Abuse prevention
Protecting outbound calling / chatting capabilities
Protecting inbound calling
Advanced Protection

​

Abuse scenarios

Retell AI has implemented several mechanisms to prevent bad actors from using our agents to conduct malicious activities. However, there are cases where bad actors may pretend to be a customer and spam your agents.
Malicious activity usually comes in the form of International Revenue Sharing Fraud (IRSF). Bad actors are incentivized to do so because they get kickbacks from carriers when they direct traffic to them. Common abuse scenarios include:

making excessive outbound calls, usually to non-US numbers, either via your phone call widget or form submission. They usually rotate the destination phone number, and use a real human recording to avoid being detected.

making outbound SMS (even 2FA SMS) messages, usually to non-US numbers.

making a large amount of unwanted inbound calls into a number that you made public. This is less common as it’s usually not going to bring them kickbacks.

using robots to spam your chat widget. This is less common as it’s usually not going to bring them kickbacks.

​

Abuse prevention

Here are a few high level rules of thumb to prevent abuse. We will dive into more details below:

Never expose your API key to the public; always use a public key in frontend.

If your API key is exposed, always rotate and revoke the key.

Always use a reCAPTCHA if possible to prevent bots from abusing your endpoints.

Only allow functionalities or regions that you need.

Implement rate limiting (number-based, IP-based, etc.) for your endpoints if necessary.

Have user identification mechanisms (KYC measures) in place if necessary.

Have a prompt in your agent that can potentially detect unrelated calls and hang up quickly.

​

Protecting outbound calling / chatting capabilities

There are two ways that you can secure the calling / chatting capabilities that you expose to the public:

have your own user access management system, and keep the Retell API calls to your backend only.

use the Retell widgets to embed the calling / chatting capabilities into your website. It’s highly recommended to enable reCAPTCHA to prevent bots from abusing your endpoints.

​

Protecting inbound calling

When a number is made public, it’s possible to have unwanted traffic. You can set up inbound webhooks to detect and block unwanted traffic based on the incoming number.
​

Advanced Protection

For additional fraud protection features including rate limiting by IP/phone number and geographic restrictions per phone number, see Fraud Protection.
Was this page helpful?
YesNo

Debug SIP calls using PCAP fileFraud Protection
⌘I

Assistant

Responses are generated using AI and may contain mistakes.