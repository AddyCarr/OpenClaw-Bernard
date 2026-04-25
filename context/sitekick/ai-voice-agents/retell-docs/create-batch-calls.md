# Create Batch Calls

Source: https://docs.retellai.com/deploy/make-batch-call

---

Create Batch calls - Retell AI
Skip to main content
Retell AI home page

Search...

⌘KAsk AI

Search...

Navigation
Deploy
Create Batch calls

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
Create a batch call
Monitor batch calls
Batch call status
Batch call metrics
Call details

​

Overview

Batch calls enable you to efficiently manage multiple calls by organizing them into groups. You can create, schedule, and monitor calls in bulk, streamlining communication workflows. This feature is particularly useful for campaigns, updates, or any situation requiring multiple recipients to be contacted.

​

Create a batch call

1

Click Create Batch Call
Navigate to the Batch Call tab in the Retell AI workspace and click the “Create Batch Call” button located in the top-right corner.

2

Enter call name and phone number

Provide a unique name for the batch call to differentiate it from others

Select the “From Number” from the dropdown menu

Ensure the number is bound to agents to enable batch calls

3

Upload CSV

Prepare your recipient list in CSV format with a header row including a “phone number” column

Use the provided CSV template by clicking “Download the template,” or upload your custom file

For dynamic variables, add additional columns in the CSV with custom data for each recipient (e.g., a column header first_name can be referenced as {{first_name}})

If the number to call is not in e.164 format, you can choose to ignore e.164 validation by adding a column to the CSV named ignore e164 validation with value true. This only applies when you are using custom telephony and does not apply when you are using Retell Telephony.

The CSV also supports the following optional columns:
override agent id: Override the agent used for this particular call.

override agent version: Override the agent version for this particular call.

metadata: A JSON string to store arbitrary data with the call (e.g., {"customer_id":"cust_123"}).

custom_sip_headers: A JSON string of custom SIP headers, keys must start with X- (e.g., {"X-Custom-Header":"value"}).

Any other columns are treated as dynamic variables injected into your Response Engine prompt and tool descriptions.

4

Configure the time window

Open the configuration modal to define the batch call time windows

5

Create now or schedule

Choose between “Send Now” to start the calls immediately or “Schedule” for a future time

Click “Save as Draft” to revisit later or “Send” to initiate or schedule the calls

​

Monitor batch calls

​

Batch call status

Once your batch calls are created, you can monitor their progress and history in the Batch Call tab. Batch calls are classified by their status:

Draft: Editable and unsent. Drafts will not trigger any calls until submitted.

Planned: Scheduled for a future time. These cannot be edited once scheduled.

Ongoing: Currently in progress, with calls initiated as concurrency slots become available.

Sent: All calls in the batch have been successfully completed.

​

Batch call metrics

You can view the following metrics:

Sent: Total calls sent from the batch.

Picked Up: Number of calls answered by recipients.

Successful: Calls successfully completed based on the predefined criteria.

​

Call details

Click the history icon to view the call details of each call in the batch.

Was this page helpful?
YesNo

Compare agent versionsSpam Likely Overview
⌘I

Assistant

Responses are generated using AI and may contain mistakes.