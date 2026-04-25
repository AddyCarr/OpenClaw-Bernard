# View Qa Results

Source: https://docs.retellai.com/ai-qa/view-qa-results

---

View QA Results - Retell AI
Skip to main content
Retell AI home page

Search...

⌘KAsk AI

Search...

Navigation
AI Quality Assurance
View QA Results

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
Accessing QA Results
Call QA Overview Tab
Summary Metrics
Top Questions from Users
Detailed Calls Tab
Calls Table
Sorting and Filtering
Call-Level QA Sheet
QA Result Overview
Calibrate Call QA
Transcript and Errors

​

Overview

The QA Results dashboard provides comprehensive insights into your call quality through two main views: Call QA Overview for high-level trends and metrics, and Detailed Calls for individual call analysis. You can drill down into specific calls to review detailed QA diagnostics, errors, and transcripts.
​

Accessing QA Results

After creating a QA cohort and running analysis, navigate to your cohort to view the results. The dashboard displays:

Summary metrics across all analyzed calls

Trend charts showing performance over time

Individual call records with detailed evaluation scores

Call-level QA sheets with transcript analysis and error details

​

Call QA Overview Tab

The Call QA Overview tab provides a high-level view of your cohort’s performance with interactive charts and summary metrics.
​

Summary Metrics

The top section displays key performance indicators (KPIs) in a grid layout:

Calls Analyzed: Total number of calls analyzed in the cohort

Average Score: Overall quality score based on your resolution criteria

Call Resolution Rate: Percentage of calls successfully resolved

Transfer Success Rate: Percentage of calls that were successfully transferred to another agent or system

Transfer Wait Time: Average time users wait before a transfer is completed

Average Latency: Mean response time across all calls

LLM Hallucination Rate: Percentage of calls with AI-generated inaccuracies

KB Recall: Knowledge base retrieval effectiveness

Negative Sentiment Rate: Percentage of interactions with negative sentiment

WER (Word Error Rate): Transcription accuracy

Avg. Interruptions: Average number of user interruptions per call

Tool Call Accuracy: Rate of correct tool/function invocations

Transition Accuracy: Accuracy of conversation flow transitions

Agent Natural Tonality Rate: Percentage of natural-sounding agent speech

Agent Positive Sentiment Rate: Percentage of agent responses with positive sentiment

Avg Custom Tool Latency: Average time taken for custom tools to execute and return results

Custom Tool Success Rate: Percentage of custom tool calls that completed successfully

​

Top Questions from Users

The dashboard includes a table showing the most frequently asked questions by users, along with resolution rates:

AI QA intelligently groups similar questions to provide a consolidated view.
For example, the questions “What are your office hours?” and “What time do you open?” are grouped together.
​

Detailed Calls Tab

The Detailed Calls tab provides a comprehensive table of all analyzed calls with sortable columns and detailed metrics for each call.

​

Calls Table

The table displays the following information for each call:

Call ID

Eval

Call Start Time

Call Length

LLM Hallucination Rate

KB Recall

Transition Accuracy

User Positive Sentiment Rate

Latency P50

Interruption Count

WER

Tool Call Accuracy

Natural Tonality Rate

​

Sorting and Filtering

Sort columns: Click any column header to sort by that metric

Filter calls: Use the Filter button to apply date ranges, score thresholds, etc

Use the ellipsis menu (⋯) in the Action column to:
Rerun QA for a call

Delete a call from QA

​

Call-Level QA Sheet

Clicking on any row in the Detailed Calls table opens a Call QA Sheet that provides comprehensive diagnostics for that specific call.
​

QA Result Overview

The QA sheet displays:

Overall Score: Pass/Fail status with numerical score

Passed Metrics: Metrics that met the defined thresholds (shown with green checkmarks)

Failed Metrics: Metrics that didn’t meet thresholds (shown with orange warning triangles)

​

Calibrate Call QA

You can calibrate individual call QA results by manually adjusting metric evaluations:

Mark passed metrics as failed: Override automatic evaluation if a metric should have failed

Mark failed metrics as passed: Override automatic evaluation if a metric should have passed

You can also add custom notes to any call QA.
​

Transcript and Errors

The QA sheet provides access to:

Full call transcript: Complete conversation between user and agent

Transcript errors: Specific transcription mistakes with corrections

Error highlights: Visual indicators showing where errors occurred

Low scores or high failure rates may indicate systemic issues with your agent configuration, prompts, or knowledge base. Review multiple failed calls to identify patterns before making changes.

Was this page helpful?
YesNo

Define Resolution CriteriaAI QA Metrics
⌘I

Assistant

Responses are generated using AI and may contain mistakes.