# Setup Single Multi Prompt Agent

Source: https://docs.retellai.com/build/single-multi-prompt/prompt-overview

---

Single/Multi Prompt Agent Overview - Retell AI
Skip to main content
Retell AI home page

Search...

⌘KAsk AI

Search...

Navigation
Step 1: Write the prompt
Single/Multi Prompt Agent Overview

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

Step 1: Write the prompt

Single/Multi Prompt Agent Overview

Write a single prompt

Build a multi-prompt agent

Step 2: Configure the basic settings

Step 3: Add function calling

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

On this pageIntroduction
Agent Architecture Options
Single Prompt Agent
When to Use Single Prompt
Limitations at Scale
Multi-Prompt Agent
Key Features
Real-World Example: Lead Qualification
Benefits of Multi-Prompt Structure

​

Introduction

Retell offers two prompt-based approaches for building conversational agents, each suited to different complexity levels and use cases. Understanding when to use each approach is crucial for creating effective AI phone agents.
​

Agent Architecture Options

Single Prompt: Design your agent with one comprehensive prompt

Multi-Prompt Tree: Structure your agent with multiple organized prompts

​

Single Prompt Agent

A single prompt agent uses one comprehensive prompt to define all agent behaviors, making it the simplest approach to get started.

​

When to Use Single Prompt

✅ Best for:

Simple, straightforward conversations

Quick prototypes and testing

Agents with 1-3 functions

Linear conversation flows

​

Limitations at Scale

As complexity increases, single prompt agents may experience:

Behavioral Drift: Agent deviates from instructions in edge cases

Function Calling Issues: Unreliable tool usage with multiple functions

Maintenance Challenges: Large prompts become difficult to debug and update

Context Confusion: Agent struggles to track conversation state

Consider using conversation flow agent or multi-prompt agent when your single prompt exceeds 1000 words or uses more than 5 functions.

​

Multi-Prompt Agent

Multi-prompt agents organize conversations into a structured tree of states, each with its own focused prompt and behavior.

​

Key Features

Each state in a multi-prompt agent includes:

Focused Prompt: Specific instructions for that conversation phase

State-Specific Functions: Only relevant tools available in each state

Transition Logic: Clear conditions for moving between states

Context Preservation: Variables and information flow between states

​

Real-World Example: Lead Qualification

This template demonstrates effective state separation:
State 1: Lead Qualification

Gather customer information

Validate requirements

No appointment booking functions available

State 2: Appointment Scheduling

Only accessible after qualification complete

Booking functions enabled

Context from qualification available

​

Benefits of Multi-Prompt Structure

Predictable Behavior: Each state has a clear, focused purpose

Easier Debugging: Issues isolated to specific states

Better Function Control: Tools available only when appropriate

Scalable Design: Add new states without affecting existing ones

Team Collaboration: Different team members can work on different states

Start with our templates to see multi-prompt best practices in action, then customize for your use case.

Was this page helpful?
YesNo

MCP ServerWrite a single prompt
⌘I

Assistant

Responses are generated using AI and may contain mistakes.