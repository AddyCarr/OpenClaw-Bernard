#!/usr/bin/env python3
# This will be run externally to get all doc links

# Full list from llms.txt index
DOCS = """
get-started
get-started/quick-start
get-started/sdk
get-started/mcp-server
get-started/overview
build/overview
build/voice
build/knowledge-base
build/guardrails
build/conversation-flow/overview
build/single-multi-prompt/prompt-overview
build/create-chat-agent
build/create-web-call-agent
build/speech-enhancement
build/llm-response
build/telephony-overview
agent/language
agent/version
agent/version-comparison
test/overview
test/llm-playground
test/llm-simulation-testing
test/audio-testing
test/test-overview
deploy/overview
deploy/purchase-number
deploy/enable-sms
deploy/ab-testing
deploy/custom-telephony
deploy/outbound-call
deploy/inbound-call
deploy/international-call
deploy/create-chat-completion
deploy/chat-widget
deploy/make-batch-call
deploy/callable-agents
deploy/web-call
deploy/concurrency
features/session-history
features/analytics-dashboard
features/alerting-overview
features/register-webhook
features/post-call-analysis-overview
reliability/overview
reliability/check-actual-latency
reliability/wrong-response
reliability/debug-call
reliability/prevent-abuse
reliability/fraud-protection
reliability/security-best-practices
accounts/workspace
accounts/account
accounts/access-control
accounts/kyc
accounts/billing
accounts/add-payment
accounts/billing-exceptions
accounts/data-retention
accounts/fail-payment
accounts/manage-api-keys
accounts/api-keys-overview
accounts/privacy-disable
accounts/public-keys
accounts/signed-secure-url
integrate-llm/overview
integrate-llm/custom-llm
integrate-llm/openai
integrate-llm/anthropic
integrations/hubspot
integrations/salesforce
integrations/zapier
integrations/gohighlevel
integrations/calcom
integrations/google-cloud
other/audio-basics
other/custom-llm
ai-qa/overview
ai-qa/get-started
ai-qa/create-qa
ai-qa/create-cohort
ai-qa/define-resolution-criteria
ai-qa/view-qa-results
ai-qa/terminologies
ai-qa/address-metric-issues
api-references/create-agent
api-references/add-voice
api-references/clone-voice
api-references/add-knowledge-base-sources
"""

import subprocess
import os

# Get existing files
existing = set([f.replace('.md','') for f in os.listdir('.') if f.endswith('.md')])

lines = [l.strip() for l in DOCS.strip().split('\n') if l.strip()]
print(f"Total docs: {len(lines)}")
print(f"Existing: {len(existing)}")

for doc in lines:
    filename = doc.replace('/', '-') + '.md'
    if filename.replace('.md', '') in existing:
        print(f"Skip: {filename}")
        continue
    
    url = f"https://docs.retellai.com/{doc}"
    cmd = f'curl -s "{url}" | head -50'
    print(f"Need: {filename} -> {url}")

print("\nMissing count:", len([l for l in lines if (l.replace('/', '-') + '.md').replace('.md', '') not in existing]))
