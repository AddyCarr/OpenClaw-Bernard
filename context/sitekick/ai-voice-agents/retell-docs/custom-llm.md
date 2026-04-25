# Custom Llm

Source: https://docs.retellai.com/integrate-llm/overview

---

Custom LLM Overview - Retell AI
Skip to main content
Retell AI home page

Search...

⌘KAsk AI

Search...

Navigation
Custom LLM
Custom LLM Overview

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

Custom LLM Overview

Setup WebSocket Server

Integrate LLM

Integrate Function Calling

Troubleshooting Guide

Custom LLM Best Practices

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

On this pageInteraction Overview Diagram
Example Custom LLM Demo Repositories
YouTube Guide

Retell agent frameworks like single prompt, conversation flow provides more capabilities and built in tool sets. We recommend using those frameworks if possible. Only use custom LLM integration if you have to due to specific compliance or use case requirements.

In this section, we will walk you through how to integrate your LLM. It involves setting up a backend server that handles
text exchanges with Retell server to provide responses to user. We have step by step instructions, and open source example repositories
for you to follow along.
​

Interaction Overview Diagram

The upper part of the diagram is interaction between your backend response generating server and Retell server.

(For a higher resolution image, download the picture.)
The interaction flow is as follows:

A phone or web call is made with the AI agent. Our server established the audio WebSocket.

Our server will connect with llm_websocket_url you provided in the agent.

You LLM server need to send the message upon the WebSocket connection is ready. If you want the agent to speak first, set the content; otherwise, set content to empty string.

Users says, “My name is Mike”.

Our model detected a high chance of turntaking, or user pauses, We request a response from your LLM.

Your server check for interaction_type in our json. If it is response_required, you need to send the response. After receiving your response, we have our model to check if AI should speak

Users continued and spoke ” My name is Mike Trump”

Same as step 3

Our server receives the response from your LLM and decided to speak

We send the AI voice in the audio websocket. Meanwhile, We will send you json with interaction_type as update_only. You don’t need to update but you can get the transcript from the json body.

​

Example Custom LLM Demo Repositories

Fork the complete code used in the following guides to follow along to integrate your custom
LLM solutions.
These demo repos show how to built a LLM solution with openai / azure openai, how to start a LLM websocket server,
and how to use Twilio to make phone calls with Retell agents programmatically.

Backend Server:

Node Demo Repository

Python Demo Repository

If you encounter issues, feel free to open an issue in the respective GitHub repo.
If you want to help the community, feel free to add functionalities via pull requests.
​

YouTube Guide

This video might be outdated already.

Watch this YouTube guide to set up your backend server.

Was this page helpful?
YesNo

Opt in to secure URLSetup WebSocket Server
⌘I

Assistant

Responses are generated using AI and may contain mistakes.