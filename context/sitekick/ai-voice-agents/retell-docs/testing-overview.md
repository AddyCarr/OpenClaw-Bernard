# Testing Overview

Source: https://docs.retellai.com/test/test-overview

---

Testing Overview - Retell AI
Skip to main content
Retell AI home page

Search...

⌘KAsk AI

Search...

Navigation
Test
Testing Overview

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

On this pageIntroduction
Available Testing Methods
1. LLM Playground
2. LLM Simulation Testing
3. Web Call/Phone Call Testing
Testing Method Comparison
Recommended Testing Workflow
Phase 1: Development Testing
Phase 2: Quality Assurance
Phase 3: Production Validation
Phase 4: Continuous Testing

​

Introduction

Thorough testing is crucial for building reliable AI phone agents. Retell provides multiple testing methods, each designed to validate different aspects of your agent’s behavior and performance.
​

Available Testing Methods

​

1. LLM Playground

Purpose: Interactive text-based testing for rapid iteration and debugging
Key Features:

Real-time conversation testing

Function call visualization

Variable inspection

Prompt debugging

Best For: Initial development, prompt refinement, debugging specific conversation paths
​

2. LLM Simulation Testing

Purpose: Automated testing with predefined scenarios for consistent quality assurance
Key Features:

Batch testing capabilities

Success metrics and scoring

Scenario templates

Regression testing

Best For: Quality assurance, regression testing, validating changes before deployment
​

3. Web Call/Phone Call Testing

Purpose: Real-world testing with actual voice interactions to validate audio performance
Key Features:

Test voice quality and latency

Validate interruption handling

Check background noise processing

Verify DTMF and telephony features

Best For: Final validation, voice quality testing, production readiness checks
​

Testing Method Comparison

FeatureLLM PlaygroundLLM SimulationWeb/Phone CallAudio Simulation
AvailabilityAll agentsAll agentsAll agentsComing soon
Setup effortMediumLowHighLow
Test speedFastVery fastReal-timeFast
Response accuracy✅✅✅✅
Function calls✅✅✅✅
Background noise❌❌✅✅
Interruptions❌❌✅✅
Batch testing❌✅❌✅
CostPrice per messagePrice per messageCall chargesFree

​

Recommended Testing Workflow

​

Phase 1: Development Testing

Tool: LLM Playground

Iterate on prompts and conversation flows

Debug function calling logic

Test edge cases interactively

Validate dynamic variables

​

Phase 2: Quality Assurance

Tool: LLM Simulation Testing

Create comprehensive test scenarios

Run regression tests after changes

Validate success metrics

Ensure consistent performance

​

Phase 3: Production Validation

Tool: Web/Phone Call Testing

Test actual voice interactions

Verify audio quality and latency

Check telephony features

Validate real-world performance

​

Phase 4: Continuous Testing

Tool: Batch Testing (Simulation)

Set up automated test suites

Monitor agent performance over time

Catch regressions early

Maintain quality standards

Pro tip: Create a test checklist covering all critical paths before each deployment. Include both happy paths and edge cases.

Was this page helpful?
YesNo

GuardrailsManually test your agent
⌘I

Assistant

Responses are generated using AI and may contain mistakes.