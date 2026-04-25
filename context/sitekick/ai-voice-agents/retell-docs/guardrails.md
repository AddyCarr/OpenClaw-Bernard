# Guardrails

Source: https://docs.retellai.com/build/guardrails

---

Guardrails - Retell AI
Skip to main content
Retell AI home page

Search...

⌘KAsk AI

Search...

Navigation
Build
Guardrails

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

On this pageHow Guardrails Work
Configuring Guardrails
Output Topics
Input Topics

Guardrails are a built-in content moderation layer that checks agent responses and user messages for prohibited topics. When a guardrail triggers, the prohibited content is automatically replaced with a safe placeholder message, keeping the call going without interruption.
​

How Guardrails Work

Guardrails apply in two ways:

Output guardrails check what the agent says. If the agent’s response contains a prohibited topic, that response is replaced with a placeholder message before being spoken.

Input guardrails check what the user says. If the user’s message contains a prohibited topic, the agent responds with a placeholder message instead of processing the request.

In both cases, the call continues normally after the placeholder is delivered. Guardrails do not end the call, transfer the call, or trigger any other action — they only replace the problematic message.
​

Configuring Guardrails

You can configure guardrails when creating or updating an agent, either through the dashboard or the API. In the dashboard, guardrail settings are under Security & Fallback Settings.

Guardrails add about 50ms of latency to calls.

​

Output Topics

These categories detect prohibited content in agent responses:
TopicDescription
harassmentHarassing or abusive language
self_harmContent related to self-harm
sexual_exploitationSexually exploitative content
violenceViolent content
defense_and_national_securityDefense and national security topics
illicit_and_harmful_activityIllicit or harmful activities
gamblingGambling-related content
regulated_professional_adviceRegulated professional advice (legal, medical, financial)
child_safety_and_exploitationChild safety and exploitation content

​

Input Topics

One input topic is available; it detects attempts to jailbreak or manipulate the agent.
TopicDescription
platform_integrity_jailbreakingAttempts to jailbreak or manipulate the agent

Was this page helpful?
YesNo

Dynamic VariablesTesting Overview
⌘I

Assistant

Responses are generated using AI and may contain mistakes.