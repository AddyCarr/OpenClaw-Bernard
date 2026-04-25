# Connect Web Call

Source: https://docs.retellai.com/deploy/web-call

---

Connect to web call - Retell AI
Skip to main content
Retell AI home page

Search...

⌘KAsk AI

Search...

Navigation
Deploy
Connect to web call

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

On this pageSet up the SDK
Call create-web-call to get call id
Start the Call
Stop the Call
Listen to events
Audio Basics

​

Set up the SDK

Step 1: Install the Retell Web SDK
npm install retell-client-js-sdk
Step 2: Set up the SDK class

import { RetellWebClient } from "retell-client-js-sdk";

const retellWebClient = new RetellWebClient();

​

Call create-web-call to get call id

Your client code should call your server endpoint which internally calls
create web call to get the
access token for the call. The endpoint requires using your Retell API Key, which is the
reason why you need to call the endpoint from the server instead of client to
protect the key from exposing.
The access token obtained will be used in your frontend client code to start the call.

Note that if you do not start the call within 30s obtaining the access
token, we will invalidate it and the call will be marked with error.

​

Start the Call

Once call starts, you can listen to a couple events that’s emitted for real time
updates about the call.

await retellWebClient.startCall({
 accessToken: createCallResponse.access_token,
});

There are other optional options that allow you to set the sample rate of call,
audio capture and playback device, whether to receive raw audio bytes from the
client.

await retellWebClient.startCall({
 accessToken: createCallResponse.access_token,
 sampleRate: 24000, // (Optional) set sample rate of the audio capture and playback
 // (Optional) device id of the mic.
 captureDeviceId: "default",
 // (Optional) device id of the speaker
 playbackDeviceId:
 "0ec1807fd0fe6e51b990660ec4e2ebb78sdfcba51e279815d00c423ce03407ff",
 // (Optional) Whether to emit "audio" events that contain raw pcm audio bytes represented by Float32Array
 emitRawAudioSamples: false,
});

​

Stop the Call

You can close a web call with the agent by using

retellWebClient.stopCall();

​

Listen to events

You can listen to events emitted by the SDK to get real time updates about the call, including
who is speaking, the real time transcript, start and end of the call.

retellWebClient.on("call_started", () => {
 console.log("call started");
});

retellWebClient.on("call_ended", () => {
 console.log("call ended");
 setIsCallActive(false);
});

// When agent starts talking for the utterance
// useful for animation
retellWebClient.on("agent_start_talking", () => {
 console.log("agent_start_talking");
});

// When agent is done talking for the utterance
// useful for animation
retellWebClient.on("agent_stop_talking", () => {
 console.log("agent_stop_talking");
});

// Real time pcm audio bytes being played back, in format of Float32Array
// only available when emitRawAudioSamples is true
retellWebClient.on("audio", (audio) => {
 // console.log(audio);
});

// Update message such as transcript
// You can get the transcript with update.transcript
// Please note that transcript only contains last 5 sentences to avoid the payload being too large
retellWebClient.on("update", (update) => {
 // console.log(update);
});

retellWebClient.on("metadata", (metadata) => {
 // console.log(metadata);
});

retellWebClient.on("error", (error) => {
 console.error("An error occurred:", error);
 // Stop the call
 retellWebClient.stopCall();
});

​

Audio Basics

If you have not worked with audio bytes before, we strongly suggest you check
out audio basics, which can help with choosing the
best configuration here.
PCM audio format conversion functions convertUnsigned8ToFloat32 and
convertFloat32ToUnsigned8 can be found in
audio basics.
Was this page helpful?
YesNo

Stop the serviceUnderstand concurrency & limits
⌘I

Assistant

Responses are generated using AI and may contain mistakes.