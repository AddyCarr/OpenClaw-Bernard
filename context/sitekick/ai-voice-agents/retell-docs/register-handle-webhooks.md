# Register Handle Webhooks

Source: https://docs.retellai.com/features/register-webhook

---

Setup guide - Retell AI
Skip to main content
Retell AI home page

Search...

⌘KAsk AI

Search...

Navigation
Call Event Webhook
Setup guide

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

Call Event Webhook

Webhook Overview

Setup guide

Secure the webhook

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

1

Create your server endpoint
Set up an HTTP or HTTPS endpoint function that can accept webhook requests with a POST method.Example endpoint:Node.js

Python

// install the sdk: https://docs.retellai.com/get-started/sdk
import { Retell } from "retell-sdk";
import express, { Request, Response } from "express";

const app = express();
app.use(express.json());

app.post("/webhook", (req: Request, res: Response) => {
 const {event, call} = req.body;
 switch (event) {
 case "call_started":
 console.log("Call started event received", call.call_id);
 break;
 case "call_ended":
 console.log("Call ended event received", call.call_id);
 break;
 case "call_analyzed":
 console.log("Call analyzed event received", call.call_id);
 break;
 default:
 console.log("Received an unknown event:", event);
 }
 // Acknowledge the receipt of the event
 res.status(204).send();
});

2

Test your endpoint locally
Before going live, test your application integration locally. For example, host the endpoint on localhost:8080/webhook and test with Postman:

Test using this CURL command:

curl --location 'localhost:8080/webhook' \
--header 'Content-Type: application/json' \
--data '{
 "event": "call_ended",
 "call": {
 "call_type": "phone_call",
 "from_number": "+12137771234",
 "to_number": "+12137771235",
 "direction": "inbound",
 "call_id": "Jabr9TXYYJHfvl6Syypi88rdAHYHmcq6",
 "agent_id": "oBeDLoLOeuAbiuaMFXRtDOLriTJ5tSxD",
 "call_status": "registered",
 "metadata": {},
 "retell_llm_dynamic_variables": {
 "customer_name": "John Doe"
 },
 "start_timestamp": 1714608475945,
 "end_timestamp": 1714608491736,
 "disconnection_reason": "user_hangup",
 "transcript": "...",
 "opt_out_sensitive_data_storage": false
 }
}'

3

Make your local endpoint online
Deploy your endpoint using Ngrok:
Install ngrok:

brew install ngrok/ngrok/ngrok

Start ngrok:

ngrok http http://localhost:8080

You’ll see a console UI like this:

ngrok (Ctrl+C to quit)

Session Status online
Account inconshreveable (Plan: Free)
Version 3.0.0
Region United States (us)
Latency 78ms
Web Interface http://127.0.0.1:4040
Forwarding https://84c5df474.ngrok-free.dev -> http://localhost:8080

Your webhook endpoint will be https://84c5df474.ngrok-free.dev/webhook

4

Register your webhook endpoint
You have two options:Option 1: Register an account level webhook
Set up through the system settings’s webhooks tab for events related to any agent under your account.

Option 2: Register an agent level webhook
Set up through the dashboard’s agent detail page. Note: If set, account level webhooks will not be triggered for that agent.

5

Verify your webhook endpoint
Start a web call in the dashboard to verify the webhook is triggered correctly.

Was this page helpful?
YesNo

Webhook OverviewSecure the webhook
⌘I

Assistant

Responses are generated using AI and may contain mistakes.