# Privacy

Source: https://docs.retellai.com/accounts/privacy-disable

---

Data Storage Settings - Retell AI
Skip to main content
Retell AI home page

Search...

⌘KAsk AI

Search...

Navigation
Privacy
Data Storage Settings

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

Data Storage Settings

Data Retention Policy

Opt in to secure URL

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

On this pageData Storage Privacy Settings
How to Manage Data Storage
What Happens When You Change Storage Settings
PII scrubbing

​

Data Storage Privacy Settings

By default, we store these potentially sensitive data related to your calls, including:

Call logs

Transcriptions

Call recordings

Caller id for inbound call

Callee id for outbound call

Knowledge base retrieved contents logs

dynamic variables

metadata

​

How to Manage Data Storage

You can opt out of sensitive data storage at any time:

Navigate to your agent

Under Security & Fallback Settings → Data Storage Settings, select:

Everything — store transcripts, recordings, and logs

Everything except PII — store content, excluding PII when possible

Basic Attributes Only — store only metadata (no transcripts/recordings/logs)

You can also configure a data retention period to automatically delete stored data after a set number of days. See Data Retention Policy for details.

​

What Happens When You Change Storage Settings

When you opt out:

You will continue to receive webhook events, where you can access the transcript, call recording, and other sensitive data in it

The call recording link will expire after 10 minutes upon receiving the webhook

Everything: All artifacts (transcripts, recordings, logs) are stored

Everything except PII: Artifacts are stored with PII excluded when possible

Basic Attributes Only: No transcripts/recordings/logs are stored; if you query the call with the get call API later, you will not get these fields

​

PII scrubbing

When you choose “Everything except PII”, you can configure which personally identifiable information (PII) is removed from transcripts and recordings after the call completes.

Categories you can scrub:

person_name

address

email

phone_number

ssn

passport

driver_license

credit_card

bank_account

password

pin

medical_id

date_of_birth

Notes:

PII configuration is defined on the agent. Per-call storage behavior can still be limited via data_storage_setting inherited onto the call.

Was this page helpful?
YesNo

Public KeysData Retention Policy
⌘I

Assistant

Responses are generated using AI and may contain mistakes.