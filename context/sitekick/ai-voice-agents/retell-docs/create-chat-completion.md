# Create Chat Completion

Source: https://docs.retellai.com/deploy/create-chat-completion

---

Create Chat Completion - Retell AI
Skip to main content
Retell AI home page

Search...

⌘KAsk AI

Search...

Navigation
Deploy
Create Chat Completion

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

On this pageSMS Integration

This guide explains how to implement chat functionality using Retell’s Chat API. You’ll learn how to start a chat session, generate responses, and end the session.

1

Create a Chat Agent
Before starting a chat session, you need a chat agent to handle the conversation.For detailed instructions on creating a chat agent, refer to the Create Chat Agent guide.

2

Create a Chat Session
To start a chat session, use the create-chat API endpoint.The API will return a chat_id that you’ll need for subsequent requests.For detailed API information, refer to the Create Chat API Reference.

3

Create a Chat Completion
To generate a response from the chat agent, use the create-chat-completion API endpoint.The API will return the agent’s response in the messages array. All conversation history is automatically stored in Retell’s database, so you don’t need to manage conversation context yourself.For detailed API information, refer to the Create Chat Completion API Reference.

4

Retrieve Chat Details
You can retrieve details about a chat session using the get-chat API endpoint.You can also list all chat sessions using the list-chat endpoint.For detailed API information, refer to the Get Chat API Reference and List Chat API Reference.

5

End Chat Session
When the conversation is complete, end the chat session using the end-chat API endpoint.If Auto-Close Inactive Chats is enabled, chat will automatically end when the timeout is triggered, or you can end them anytime with the end-chat API.For detailed API information, refer to the End Chat API Reference.

​

SMS Integration

Retell also supports Twilio SMS integration, allowing you to deploy your chat agents to receive and respond to text messages. To enable SMS functionality for your chat agents, refer to the Enable SMS guide.
Once you complete the SMS integration setup, you’ll have access to:

Make an outbound SMS button to start a new SMS session

Inbound SMS agent configuration

Outbound SMS agent configuration

Inbound webhook setup for receiving SMS messages

SMS conversations with your chat agent on a phone number can include multimedia (for example MMS). Text chat via the create-chat-completion API does not support images or other multimedia.

Was this page helpful?
YesNo

International Calling and FeesRetell Website Widget
⌘I

Assistant

Responses are generated using AI and may contain mistakes.