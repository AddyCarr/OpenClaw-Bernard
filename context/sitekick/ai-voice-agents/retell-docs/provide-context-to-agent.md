# Provide Context To Agent

Source: https://docs.retellai.com/build/knowledge-base

---

Knowledge Base - Retell AI
Skip to main content
Retell AI home page

Search...

⌘KAsk AI

Search...

Navigation
Provide context to the agent
Knowledge Base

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

Knowledge Base

Dynamic Variables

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
How it works
Auto-refreshing and auto-crawling
Limits
Best Practices
Use Knowledge Base
FAQ
Pricing

​

Overview

Knowledge base are a collection of sources of information that your agent can access to retrieve relevant information during the call, that can provide additional context to the conversation. It can greatly improve the quality of the responses and the overall experience, especially in cases where there are a lot of information available (too long for putting in prompt), but having the information is essential for the agent to respond correctly. This feature quite useful for use cases like support, helpdesk, FAQ, etc.
Supported sources:

Website content (via URLs)

Documents (supported formats: .bmp, .csv, .doc, .docx, .eml, .epub, .heic, .html, .jpeg, .png, .md, .msg, .odt, .org, .p7s, .pdf, .png, .ppt, .pptx, .rst, .rtf, .tiff, .txt, .tsv, .xls, .xlsx, .xml)

Custom text snippets

​

How it works

You can create knowledge bases, and link them to your agents. When a knowledge base is linked to an agent, the agent will always try to retrieve information from the knowledge base before responding. There’s no need to change your prompt for it to trigger, as it will be done automatically, for every response generation.
During the creation of knowledge bases, it will chunk the source, embed them and store into a vector database.
During the call, when the agent is about to respond, it will use the transcript so far (prompt is not included) to find the most relevant chunks from the knowledge base, and feed them to the LLM as context.
​

Auto-refreshing and auto-crawling

You can enable auto-refreshing and/or auto-crawling for URL sources in your knowledge base.

Auto-refreshing: When enabled, the system re-fetches all URLs in the knowledge base every 24 hours to ensure the latest content is reflected.

Auto-crawling: You can enable this feature for specific URL paths. The system will automatically crawl all pages under each path every 24 hours, excluding any URLs you’ve added to the exclusion list. All pages found—except those explicitly excluded—will be stored.

​

Limits

Each knowledge base has the following limits:

URL: at max 500 urls.

Auto-Crawling URL Paths: at max 200 exclusion urls for each auto-crawling path, and at max 500 exclusion URLs per knowledge base.

Text: at max 50 text snippets

File: at max 25 files, with each file at max 50MB. For CSV, TSV, XLS, and XLSX, the row limit is 1000 rows and the column limit is 50 columns.

You can create multiple knowledge bases to overcome these limits. An agent can have more than one knowledge bases linked to it.
​

Best Practices

Prefer .md (Markdown) files over .txt. Well-structured Markdown is chunked and retrieved more accurately.

Use clear, descriptive headings and keep each ## section focused and reasonably short. If a ## becomes long, split it into multiple ##/### sections.

Write short paragraphs and lists to separate concepts; avoid walls of text.

For tabular or image-heavy content, retrieval may be less reliable; consider adding explanatory text so related information stays in the same chunk.

Group related information within the same section so chunks remain cohesive and relevant.

Avoid ambiguity and use specificity in references. Include names, dates, units, and avoid ambiguous pronouns like it or this, because prior chunks may not be present.

Use more granular paths for auto-crawling instead of broad paths with many exclusion URLs. This improves crawl performance and helps avoid hitting the exclusion URL limits.

Use the knowledge base to supply supporting information, not agent instructions or prompts. Put instructions in the agent’s prompt.

​

Use Knowledge Base

1

Access Knowledge Base Settings

Navigate to your dashboard

Select the “Knowledge Base” tab

Click the “Add” button in the top-right corner

2

Create Knowledge Base Items
Choose from three types of knowledge sources:

URL: Import content from web pages

Supports single pages or entire websites

Automatically updates when content changes

File: Upload documents

Supported formats: PDF, TXT, DOCX, etc.

Maximum file size: 50MB

Text: Add custom content

Paste or type direct information

Ideal for specific instructions or data

3

Enable auto-crawling
Auto-crawling can be enabled for individual URL paths. URLs that are not selected will be added to the exclusion list and excluded from the knowledge base.You can edit auto-crawling paths to add or remove URLs from the exclusion list. Previously crawled URLs (displayed in bold) can be excluded, and URLs currently on the exclusion list can be reinstated.

4

Verify Added Items
After adding items, they will appear in your knowledge base list. You can:
View all added items

Edit existing items

Delete items when no longer needed

5

Connect to Your Agent

Open the agent editor

Locate the “Knowledge Base” section

Select the knowledge base items you want to use

6

Configure KB Settings
After connecting a knowledge base to your agent, you can config how many chunks is retrieved via “Adjust KB Retrieval Chunks and Similarity”.
Chunks to retrieve: The max number of chunks to retrieve from the KB, range 1-10. Default: 3.

Similarity Threshold: Adjust how strict the system is when matching chunks to the context. A higher setting gives you fewer, but more similar, matches. Default: 0.6.

Note: Increasing “Chunks to retrieve” gives the LLM more context, but also increases the prompt length and can interfere with generation quality. For most cases, the recommended settings are 3 chunks and a 0.60 similarity threshold.

7

Setup Node Level Knowledge Base
For Conversation Flow Agent, you can configure knowledge base at both Conversation Node level and Subagent Node level. Node-level knowledge base will be combined with the agent-level knowledge base to provide more accurate context for a specific topic.
Open the agent editor

Click the Conversation Node or Subagent Node you want to configure.

Similar to agent level knowledge base config above, you can select and add the knowledge base items you want to use.

Your agent will now use this information when responding to queries related to the added content. Retrieved knowledge base content will be appended to the LLM prompt under the header ## Related Knowledge Base Contexts.
​

FAQ

Do I need to change my prompt to use knowledge base?

No, you don’t need to change your prompt. It will be used automatically when added to an agent.

How can I prevent the LLM from generating information not found in the knowledge base?

You can add the following prompt to the agent:

Only answer using the information in ## Related Knowledge Base Contexts.
If ## Related Knowledge Base Contexts is missing or does not contain relevant information, respond:
"There is no related information in knowledge base."

The agent response is not correct, what should I do?

Please check the knowledge base documents to see if the information is correct. And check the format of the source as suggested above, markdown format with clear paragraphs is recommended.

Will this add a long latency to the call?

We’ve optimized Knowledge Base retrival latency for real time use case, so it should generally be under 100ms of latency impact.

Is there a way to check what's getting retrieved from the knowledge base?

We’re working on adding this feature to expose this information soon.

Will the knowledge base name influence the retrieval?

No, the name is for display purpose only. It’s not included in the retrieval process.

​

Pricing

Knowledge base creation:

First 10 knowledge bases are free.

Additional ones are billed at $8 / month per knowledge base.

Using knowledge base:

$0.005 per minute of calls that have knowledge base enabled.

it does not matter if your agent is using 1 or many knowledge bases, the billing is the same.

Was this page helpful?
YesNo

Set & parse custom SIP headersDynamic Variables
⌘I

Assistant

Responses are generated using AI and may contain mistakes.