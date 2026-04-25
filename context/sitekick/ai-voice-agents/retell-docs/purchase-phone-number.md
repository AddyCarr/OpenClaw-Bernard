# Purchase Phone Number

Source: https://docs.retellai.com/deploy/purchase-number

---

Purchase phone number - Retell AI
Skip to main content
Retell AI home page

Search...

⌘KAsk AI

Search...

Navigation
Deploy
Purchase phone number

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

On this pageFrom Dashboard
From API
Pricing

This guide will walk through how to purchase a number from Retell. The numbers
are managed by Retell, so you don’t have to worry about the telephony infrastructure.

Currently we only support purchase of US and Canada numbers and support making calls to 15 countries. If you are looking to use numbers from other countries, or to make calls to more countries, or to use your own telephony provider, check out Custom Telephony guide.

​

From Dashboard

You can purchase and bind agents to the number from the dashboard. You can optionally specify the
area codes you want to purchase from.

After the number is purchased, you can change its nickname so that it’s easier for you to find and identify.

At this stage, the number should already be ready to accept inbound calls if you have assigned an inbound agent.
Give it a try by calling it!
​

From API

Check out Create Phone Number API Reference
for all the parameters you can use programmatically.

Phone numbers are yours once purchased, and can be used indefinitely.
Find numbers you own here.

You can assign different inbound and outbound agent to the number.

If you don’t want user to be able to call this number (maybe you are doing outbound and don’t
want callbacks), you can leave inbound_agent_id unset.

Node

Python

const phoneNumberResponse = await retell.phoneNumber.create({
 inbound_agent_id: "oBeDLoLOeuAbiuaMFXRtDOLriTJ5tSxD", // replace with the agent id you want to assign
 outbound_agent_id: "oBeDLoLOeuAbiuaMFXRtDOLriTJ5tSxD", // replace with the agent id you want to assign
});

console.log(phoneNumberResponse);

​

Pricing

We support both Twilio and Telnyx numbers:

Twilio

US numbers: $2/month

US toll-free numbers: $5/month

Canadian numbers: $2/month

Telnyx

US numbers only: $2/month

⚠️ Note: Toll-free numbers cost $0.06 per minute for inbound calls. Outbound calls are charged at the same rate as regular U.S. numbers.

Was this page helpful?
YesNo

Phone call testingA/B Testing
⌘I

Assistant

Responses are generated using AI and may contain mistakes.