#!/usr/bin/env python3
import requests
import re
import os
import time
from html import unescape

# Base URL
BASE = "https://docs.retellai.com"

# Pages to scrape (path after domain, mapped to filename)
PAGES = [
    ("get-started", "get-started.md"),
    ("get-started/quick-start", "quick-start.md"),
    ("sdks", "sdks.md"),
    ("mcp-server", "mcp-server.md"),
    ("build/overview", "build-overview.md"),
    ("build/single-multi-prompt/prompt-overview", "setup-single-multi-prompt-agent.md"),
    ("build/conversation-flow/overview", "setup-conversation-flow-agent.md"),
    ("build/create-chat-agent", "create-chat-agent.md"),
    ("agent/language", "set-language-for-agent.md"),
    ("build/speech-enhancement", "understand-user-speech-better.md"),
    ("build/llm-response", "generate-better-responses-from-llm.md"),
    ("build/voice-overview", "customize-synthesized-speech.md"),
    ("build/telephony-overview", "integrate-telephony-features.md"),
    ("build/knowledge-base-overview", "provide-context-to-agent.md"),
    ("build/guardrails-overview", "guardrails.md"),
    ("test/overview", "testing-overview.md"),
    ("test/llm-playground", "llm-playground.md"),
    ("test/llm-simulation-testing", "llm-simulation-testing.md"),
    ("test/audio-testing", "audio-testing.md"),
    ("deploy/overview", "deploy-overview.md"),
    ("deploy/phone-number", "purchase-phone-number.md"),
    ("deploy/ab-testing", "ab-testing.md"),
    ("deploy/custom-telephony", "connect-custom-telephony-via-sip.md"),
    ("deploy/inbound-outbound-call", "make-receive-phone-calls.md"),
    ("deploy/international-calling", "international-calling-fees.md"),
    ("deploy/create-chat-completion", "create-chat-completion.md"),
    ("deploy/web-widget", "retell-website-widget.md"),
    ("deploy/sms", "send-receive-sms.md"),
    ("agent/version", "setup-versioning-agents.md"),
    ("agent/version-comparison", "compare-agent-versions.md"),
    ("deploy/batch-call", "create-batch-calls.md"),
    ("deploy/callable-agents", "increase-call-pickup-rate.md"),
    ("deploy/web-call", "connect-web-call.md"),
    ("deploy/concurrency", "understand-concurrency-limits.md"),
    ("monitor/overview", "monitor-sessions-dashboard.md"),
    ("monitor/analytics", "get-analytics-insight.md"),
    ("monitor/alerting", "alerting.md"),
    ("monitor/webhook-overview", "register-handle-webhooks.md"),
    ("monitor/post-call-analysis", "post-call-analysis.md"),
    ("reliability/overview", "reliability-overview.md"),
    ("reliability/latency", "latency.md"),
    ("reliability/debug-overview", "fix-agent-behaviors.md"),
    ("reliability/debug-call", "debug-phone-call-issues.md"),
    ("reliability/prevent-abuse", "prevent-abuse.md"),
    ("reliability/fraud-protection", "fraud-protection.md"),
    ("accounts/workspace", "workspace.md"),
    ("accounts/account", "account.md"),
    ("accounts/access-control", "access-control.md"),
    ("accounts/kyc", "kyc-verification.md"),
    ("accounts/billing", "billing.md"),
    ("accounts/api-keys-overview", "keys.md"),
    ("accounts/privacy-disable", "privacy.md"),
    ("other/custom-llm", "custom-llm.md"),
    ("other/audio-basics", "audio-basics.md"),
    ("other/integrations", "integrations.md"),
    ("other/hubspot", "hubspot-integration.md"),
    ("other/network-ecosystem", "network-ecosystem.md"),
    ("other/partner-program", "partner-program.md"),
    ("other/affiliate-program", "affiliate-program.md"),
    ("ai-qa/overview", "ai-quality-assurance.md"),
    ("ai-qa/create-qa", "create-qa.md"),
    ("ai-qa/view-qa-results", "view-qa-results.md"),
    ("ai-qa/terminologies", "ai-qa-metrics.md"),
    ("ai-qa/address-metric-issues", "address-metric-issues.md"),
]

def clean_html(html_content):
    """Extract readable text from HTML"""
    # Remove scripts and styles
    html_content = re.sub(r'<script[^>]*>.*?</script>', '', html_content, flags=re.DOTALL|re.IGNORECASE)
    html_content = re.sub(r'<style[^>]*>.*?</style>', '', html_content, flags=re.DOTALL|re.IGNORECASE)
    html_content = re.sub(r'<nav[^>]*>.*?</nav>', '', html_content, flags=re.DOTALL|re.IGNORECASE)
    html_content = re.sub(r'<header[^>]*>.*?</header>', '', html_content, flags=re.DOTALL|re.IGNORECASE)
    html_content = re.sub(r'<footer[^>]*>.*?</footer>', '', html_content, flags=re.DOTALL|re.IGNORECASE)
    html_content = re.sub(r'<aside[^>]*>.*?</aside>', '', html_content, flags=re.DOTALL|re.IGNORECASE)
    
    # Remove HTML comments
    html_content = re.sub(r'<!--.*?-->', '', html_content, flags=re.DOTALL)
    
    # Replace block elements with newlines
    for tag in ['p', 'div', 'br', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'li', 'tr']:
        html_content = re.sub(f'</{tag}>', f'</{tag}>\n', html_content, flags=re.IGNORECASE)
    
    # Remove remaining HTML tags
    html_content = re.sub(r'<[^>]+>', '', html_content)
    
    # Decode HTML entities
    html_content = unescape(html_content)
    
    # Clean up whitespace
    html_content = re.sub(r'\n\s*\n', '\n\n', html_content)
    html_content = re.sub(r'[ \t]+', ' ', html_content)
    
    return html_content.strip()

# Count total
total = len(PAGES)
print(f"Total pages to scrape: {total}")

# Scrape each page
for i, (path, filename) in enumerate(PAGES):
    url = f"{BASE}/{path}"
    try:
        resp = requests.get(url, timeout=30)
        if resp.status_code == 200:
            content = clean_html(resp.text)
            # Add title comment at top
            markdown = f"# {filename.replace('.md', '').replace('-', ' ').title()}\n\nSource: {url}\n\n---\n\n{content}"
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(markdown)
            print(f"[{i+1}/{total}] Saved: {filename}")
        else:
            print(f"[{i+1}/{total}] Error {resp.status_code}: {filename}")
    except Exception as e:
        print(f"[{i+1}/{total}] Exception: {filename} - {e}")
    
    # Rate limiting
    if i < total - 1:
        time.sleep(0.5)

print("\nDone!")
