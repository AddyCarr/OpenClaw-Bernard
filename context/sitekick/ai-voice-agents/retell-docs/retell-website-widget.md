# Retell Website Widget

Source: https://docs.retellai.com/deploy/chat-widget

---

Retell Website Widget - Retell AI
Skip to main content
Retell AI home page

Search...

⌘KAsk AI

Search...

Navigation
Deploy
Retell Website Widget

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
Prerequisites
Chat Widget
Setup
Chat Widget Attributes
reCAPTCHA Protection
How Chat Widget Works
Testing Chat Widget
Example: Chat Widget
Callback Widget
Setup
Callback Widget Attributes
How Callback Widget Works
Testing Callback Widget
Example: Callback Widget
Widget Behavior Summary

​

Overview

The Retell embeddable website widget is a production-ready, customizable, and secure widget for websites, powered by the Retell API. The widget is embeddable via a single <script> tag and uses the Retell public key system, allowing direct API calls from the frontend—no backend proxy required.
The widget supports two modes:

Chat Widget: Text-based conversations using a chat agent

Callback Widget: Phone-based conversations using a voice agent

​

Prerequisites

Before embedding either widget, you’ll need:

Create an Agent:

For chat widget: Create a chat agent using the Create Chat Agent guide

For callback widget: Create a voice agent to handle phone conversations

Get Your Credentials:

Your Retell Public Key

Your Retell agent ID (chat agent for chat widget, voice agent for callback widget)

For callback widget: Your Retell phone number

​

Chat Widget

The chat widget provides text-based conversations through a chat interface.
​

Setup

Add the following script tag to your HTML, within the <head> tag:

<script
 id="retell-widget"
 src="https://dashboard.retellai.com/retell-widget.js"
 type="module"
 data-public-key="YOUR_RETELL_PUBLIC_KEY"
 data-agent-id="YOUR_CHAT_AGENT_ID"
 data-agent-version="YOUR_AGENT_VERSION"
 data-title="YOUR_CUSTOM_TITLE"
 data-logo-url="YOUR_LOGO_URL"
 data-color="YOUR_CUSTOM_COLOR"
 data-bot-name="YOUR_BOT_NAME"
 data-popup-message="YOUR_POPUP_MESSAGE"
 data-show-ai-popup="true"
 data-show-ai-popup-time="5"
 data-auto-open="false"
 data-dynamic='{"key": "value"}'
 data-recaptcha-key="YOUR_GOOGLE_RECAPTCHA_SITE_KEY"
></script>

​

Chat Widget Attributes

Required:

data-public-key - Your Retell public key

data-agent-id - Your chat agent ID

Optional:

data-agent-version - Agent version (if unset, uses latest version)

data-title - Custom chat window title

data-logo-url - URL of your logo image

data-color - Hex color code for widget theme (e.g., “#FFA07A”)

data-bot-name - Bot name for popup messages

data-popup-message - Popup message before users open chat

data-show-ai-popup - Set to “true” to enable popup messages

data-show-ai-popup-time - Seconds to delay before showing popup (default: 0)

data-auto-open - Set to “true” to auto-open chat widget on page load

data-dynamic - JSON string with dynamic variables for the chat agent

data-recaptcha-key - Google reCAPTCHA v3 site key for bot protection (Note: Only reCAPTCHA v3 is supported)

​

reCAPTCHA Protection

The chat widget supports Google reCAPTCHA v3 for bot protection. Important: Only reCAPTCHA v3 is supported.
To enable reCAPTCHA:

Include the Google reCAPTCHA v3 script in your HTML <head> tag:

<script src="https://www.google.com/recaptcha/api.js?render=YOUR_GOOGLE_RECAPTCHA_SITE_KEY"></script>

Add the data-recaptcha-key attribute to your widget script with your reCAPTCHA v3 site key

Enable reCAPTCHA protection for your public key in the Retell Public Keys settings

​

How Chat Widget Works

User clicks the chat widget button (displays a robot icon)

Chat interface opens in a modal window

User types messages and receives responses from the chat agent

Chat sessions are automatically handled and persisted in localStorage

If reCAPTCHA is enabled, bot protection is automatically applied

​

Testing Chat Widget

After adding the widget to your website:

Load your website

Click the floating button (bottom right, robot icon)

Start a conversation with your agent

​

Example: Chat Widget

<!DOCTYPE html>
<html lang="en">
 <head>
 <meta charset="UTF-8" />
 <title>Retell Chat Widget Example</title>
 <script src="https://www.google.com/recaptcha/api.js?render=YOUR_GOOGLE_RECAPTCHA_SITE_KEY"></script>
 <script
 id="retell-widget"
 src="https://dashboard.retellai.com/retell-widget.js"
 data-public-key="key_xxxxxxxxxxxxxxxxxxxxx"
 data-agent-id="agent_xxxxxxxxxxxxxxxxxxx"
 data-agent-version="0"
 data-title="Chat with us!"
 data-recaptcha-key="YOUR_GOOGLE_RECAPTCHA_SITE_KEY"
 ></script>
 </head>
 <body></body>
</html>

​

Callback Widget

The callback widget collects user information and initiates a phone call instead of a chat session. This mode requires a voice agent to handle the phone conversation.

​

Setup

Add the following script tag to your HTML, within the <head> tag:

<script
 id="retell-widget"
 src="https://dashboard.retellai.com/retell-widget.js"
 type="module"
 data-public-key="YOUR_RETELL_PUBLIC_KEY"
 data-agent-id="YOUR_VOICE_AGENT_ID"
 data-widget="callback"
 data-phone-number="YOUR_RETELL_PHONE_NUMBER"
 data-title="Request a Call"
 data-countries="US,CA,GB"
 data-tc="https://yoursite.com/terms"
 data-color="#FFA07A"
 data-recaptcha-key="YOUR_GOOGLE_RECAPTCHA_SITE_KEY"
></script>

​

Callback Widget Attributes

Required:

data-public-key - Your Retell public key

data-agent-id - Your voice agent ID (not chat agent)

data-widget="callback" - Enables callback mode

data-phone-number - Your Retell phone number that will make the outbound call

Optional:

data-title - Custom widget title

data-color - Hex color code for widget theme

data-countries - Comma-separated country codes for country selector (e.g., “US,CA,GB”)

data-tc - URL to your terms and conditions page

data-recaptcha-key - Google reCAPTCHA v3 site key for bot protection

​

How Callback Widget Works

Note: The callback widget supports the same reCAPTCHA v3 protection as the chat widget. To enable it, follow the instructions in the reCAPTCHA Protection section above.

User clicks the callback widget button (displays a phone icon)

A form appears collecting:

First name (required)

Last name (required)

Phone number (required)

Privacy policy agreement checkbox (required)

User submits the form

If reCAPTCHA is enabled, the form submission is validated

The widget creates a phone call using the Retell API

User receives a call from your specified phone number

The conversation is handled by your configured voice agent

​

Testing Callback Widget

After adding the widget to your website:

Load your website

Click the floating button (bottom right, phone icon)

Fill out the contact form

Submit and wait for the phone call

​

Example: Callback Widget

<!DOCTYPE html>
<html lang="en">
 <head>
 <meta charset="UTF-8" />
 <title>Retell Callback Widget Example</title>
 <script src="https://www.google.com/recaptcha/api.js?render=YOUR_GOOGLE_RECAPTCHA_SITE_KEY"></script>
 <script
 id="retell-widget"
 src="https://dashboard.retellai.com/retell-widget.js"
 data-public-key="key_xxxxxxxxxxxxxxxxxxxxx"
 data-agent-id="agent_xxxxxxxxxxxxxxxxxxx"
 data-widget="callback"
 data-phone-number="+15551234567"
 data-title="Request a Call"
 data-countries="US,CA,GB"
 data-tc="https://example.com/terms"
 data-color="#FFA07A"
 data-recaptcha-key="YOUR_GOOGLE_RECAPTCHA_SITE_KEY"
 ></script>
 </head>
 <body></body>
</html>

​

Widget Behavior Summary

Chat Widget: Shows robot icon, opens chat interface for text conversations

Callback Widget: Shows phone icon, opens form to collect contact info and initiates phone call

Was this page helpful?
YesNo

Create Chat CompletionSend & receive SMS
⌘I

Assistant

Responses are generated using AI and may contain mistakes.