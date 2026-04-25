# Compare Agent Versions

Source: https://docs.retellai.com/agent/version-comparison

---

Compare agent versions - Retell AI
Skip to main content
Retell AI home page

Search...

⌘KAsk AI

Search...

Navigation
Deploy
Compare agent versions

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

On this pageHow to Access Version Comparison
Comparison Modes
Standard View (JSON Diff)
Semantic Diff
What Gets Compared

You can compare any two versions of an agent to see exactly what changed between them. This is useful for reviewing changes before publishing, auditing past modifications, or understanding the differences between versions.
​

How to Access Version Comparison

There are two ways to open the version comparison modal:

From Version History: Click the clock icon to open version history, hover over a version, and click the “Compare versions” button. This will compare the selected version against the current draft.

From Publish Modal: When publishing a new version, click the “Compare” button in the publish modal to see what’s changing between the last published version and your current draft.

​

Comparison Modes

The version comparison feature offers two different view modes to help you understand changes:
​

Standard View (JSON Diff)

The standard view shows a traditional diff view with the full JSON configuration of both versions side by side.

Features:

Split view: Shows the two versions in separate columns for easy comparison

Syntax highlighting: JSON syntax is color-coded for readability

Show parent fields: Toggle this option to see the parent JSON structure containing changes, making it easier to understand the context of modifications

​

Semantic Diff

The semantic diff view provides a more human-readable summary of changes, organizing them by field.

Features:

Change summary: Shows a count of additions, removals, and modifications at the top

Categorized by change type: Changes are categorized as added (+), removed (−), or changed (~)

Field paths: Each change shows the full path to the modified field (e.g., response_engine.prompt)

Expandable details: Click on complex values to expand and see the full content

Word-level diffs: For long text changes, highlights the specific words that were added or removed

Use Standard View when you need to see the complete configuration context or verify exact JSON structure. Use Semantic Diff when you want a quick, scannable summary of what changed.

​

What Gets Compared

When comparing versions, the modal shows differences across all components of your agent:

Agent configuration: Basic agent settings and metadata

Response Engine: For single/multi prompt agents, shows Retell LLM changes. For conversation flow agents, shows flow configuration changes

Related entities: Any linked knowledge bases, functions, or other configurations

Was this page helpful?
YesNo

Setup versioning for agentsCreate Batch calls
⌘I

Assistant

Responses are generated using AI and may contain mistakes.