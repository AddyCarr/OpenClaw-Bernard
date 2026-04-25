# Llm Simulation Testing

Source: https://docs.retellai.com/test/llm-simulation-testing

---

Automatically test your agent - Retell AI
Skip to main content
Retell AI home page

Search...

⌘KAsk AI

Search...

Navigation
LLM Simulation Testing
Automatically test your agent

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

Automatically test your agent

Batch test your agent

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
Steps
Step 1: Create a new test case
Step 2: Define the user prompt
Step 3: Select LLM Model
Step 4: Run the simulation
Step 5: Review the results
Step 6: Save as test case
Step 7: Define the evaluation metrics
Step 7: (Optional) Configure test variables and function mocks

​

Overview

You can create user prompts to guide how users would interact with your agent and evaluate the results using defined metrics.
​

Steps

​

Step 1: Create a new test case

Click “AI Simulated Chat” to create a new test case.

​

Step 2: Define the user prompt

Define the user scenario by providing a prompt. We recommend using this format:

## Identity

Your name is Mike.
Your date of birth is June 10, 1999.
Your order number is 7891273.

## Goal

Your primary objective is to return the package you received and get a refund.

## Personality

You are a patient customer. However, if the conversation becomes too long or complicated, you will show signs of impatience. If the issue remains unresolved, you may become frustrated and angry.

​

Step 3: Select LLM Model

You can select which LLM model to use to generate user conversation.
​

Step 4: Run the simulation

Click “Test” to start the conversation.
​

Step 5: Review the results

Manually review the conversation to identify any issues.
​

Step 6: Save as test case

Click “Save” to preserve the test case for future use.

​

Step 7: Define the evaluation metrics

Define the metrics you want to measure. We recommend using this format:

1. Verify that the customer successfully returned the package and received a refund.
2. Confirm that the end_call function was called at the end of the conversation.
3. Ensure the agent's responses are conversational and contain 5 sentences or fewer.

​

Step 7: (Optional) Configure test variables and function mocks

You can specify dynamic variables to be used during testing.
Additionally, you can set up mocks for custom functions to prevent calling actual functions during testing, ensuring consistent results across test runs.
Was this page helpful?
YesNo

Debug your agent responseBatch test your agent
⌘I

Assistant

Responses are generated using AI and may contain mistakes.