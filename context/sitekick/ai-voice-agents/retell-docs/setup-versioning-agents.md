# Setup Versioning Agents

Source: https://docs.retellai.com/agent/version

---

Setup versioning for agents - Retell AI
Skip to main content
Retell AI home page

Search...

⌘KAsk AI

Search...

Navigation
Deploy
Setup versioning for agents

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

On this pageVersion Number Example
How to generate versions of an agent
How to view old versions
Using the Phone Numbers tab
How to use version numbers

Versioning is used to enable the ability to update the agent while keeping an old version unchanged for production use.
It has two main purposes:

Lock in configuration: published versions cannot be changed, and you can specify a particular version to use for a phone number to lock in the agent configuration.

Version control & history: you can create a draft version from past versions, and modify it. It tracks your version history, so you can see the changes you made to the agent, and revert to a previous version if needed.

For the agent created, the agent (and the corresponding retell_llm or conversation flow) has a version number. This version number is used to determine the version of the agent.
Currently Retell automatically updates the version number of the agent when the agent is published via the “Deployment” button in the dashboard.
The version number is a monotonically increasing integer. Both the agent and the corresponding retell_llm or conversation flow have the same version number.
​

Version Number Example

0: Initial version of the agent, first published version.

1: Second published version of the agent.

2: Current version of the agent.

Note that published versions cannot be changed. Only the latest version can be changed.
​

How to generate versions of an agent

You can generate a new version of an agent by clicking the “Deployment” button in the upper right corner of the agent page. This will create a new version of the agent and the corresponding retell_llm or conversation flow.
See the picture below for more details:

After clicking the “Deployment” button, you will see a modal. Here you can give an optional version title, and attach phone numbers for production use.

Note: Even if you do not attach phone numbers here, you can still attach phone number to agents via the “Phone Numbers” tab in the dashboard.
​

How to view old versions

 Once a version is published, the agent configuration for that version cannot be changed. You can view it and create a draft version from it. 

You can view old versions by clicking on the Clock icon in the upper right corner of the agent page.

You will see a list of all the versions of the agent. Clicking on the version will open the old version of the agent.
One way to attach phone numbers to old versions is to use the “Update Deployment” button after clicking on the version.
See the picture below for more details:

After you click the “Update Deployment” button, you will see a modal. Here you can attach phone numbers for production use.
The modal works the same way as the “Deployment” modal.
Note: Alternatively, you can also attach phone numbers to old versions and existing draft versions via the “Phone Numbers” tab in the dashboard.
​

Using the Phone Numbers tab

You can use the “Phone Numbers” tab to attach phone numbers to old versions and existing draft versions.
See the picture below for more details:

If you select Draft, it will always fetch the latest version of the agent.
​

How to use version numbers

You can use the version number to determine the version of the agent.
It can be used as a parameter in the get_agent or get_retell_llm API, or in creating calls such as create_web_call.
It can also be used as a parameter in create_phone_number to ensure the phone uses the correct version of the agent.
If you are using the Retell SDK, the version number will default to the latest version of the agent if not specified.
For example:

get_agent(version=2) # Gets the version with version number 2.
get_agent() # Gets the latest version of the agent.

Was this page helpful?
YesNo

Send & receive SMSCompare agent versions
⌘I

Assistant

Responses are generated using AI and may contain mistakes.