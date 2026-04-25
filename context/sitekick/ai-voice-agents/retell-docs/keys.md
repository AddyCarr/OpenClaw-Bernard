# Keys

Source: https://docs.retellai.com/accounts/api-keys-overview

---

API Key Overview - Retell AI
Skip to main content
Retell AI home page

Search...

⌘KAsk AI

Search...

Navigation
Keys
API Key Overview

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

API Key Overview

Manage API Keys

Public Keys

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

On this pageREST API Authentication
Webhook API Key

API keys are used to authenticate your requests to:

REST API endpoints

SDK integrations

Webhook endpoints

Each workspace can have multiple API keys, all sharing the same permission level.
​

REST API Authentication

To authenticate your REST API requests, include your API key in the request headers:

Authorization: Bearer YOUR_API_KEY

Try out authentication in our API Playground to see it in action.
​

Webhook API Key

For enhanced security, we automatically designate one of your API keys for webhook authentication. This designated webhook API key:

Is used to sign and verify webhook requests

Cannot be deleted

Ensures your webhook endpoints only receive legitimate requests

Keep your API keys secure and never share them in public repositories or client-side code.

Was this page helpful?
YesNo

Handle failed paymentsManage API Keys
⌘I

Assistant

Responses are generated using AI and may contain mistakes.