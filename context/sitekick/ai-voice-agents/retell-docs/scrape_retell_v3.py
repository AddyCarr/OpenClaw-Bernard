#!/usr/bin/env python3
import requests
import re
import os
import time
from html import unescape

BASE = "https://docs.retellai.com"

# Corrected URLs from the report
PAGES = [
    ("get-started/sdk", "sdks.md"),
    ("get-started/mcp-server", "mcp-server.md"),
    ("build/conversation-flow/overview", "build-overview.md"),
    ("build/guardrails", "guardrails.md"),
    ("test/test-overview", "testing-overview.md"),
    ("deploy/purchase-number", "purchase-phone-number.md"),
    ("deploy/international-call", "international-calling-fees.md"),
    ("deploy/make-batch-call", "create-batch-calls.md"),
    ("deploy/chat-widget", "retell-website-widget.md"),
    ("deploy/enable-sms", "send-receive-sms.md"),
    ("features/session-history", "monitor-sessions-dashboard.md"),
    ("features/analytics-dashboard", "get-analytics-insight.md"),
    ("features/alerting-overview", "alerting.md"),
    ("features/register-webhook", "register-handle-webhooks.md"),
    ("features/post-call-analysis-overview", "post-call-analysis.md"),
    ("reliability/reliability-overview", "reliability-overview.md"),
    ("reliability/check-actual-latency", "latency.md"),
    ("reliability/wrong-response", "fix-agent-behaviors.md"),
    ("integrate-llm/overview", "custom-llm.md"),
    ("build/voice", "customize-synthesized-speech.md"),
    ("deploy/outbound-call", "make-receive-phone-calls.md"),
    ("build/knowledge-base", "provide-context-to-agent.md"),
    ("integrations/hubspot", "hubspot-integration.md"),
    ("integrations", "integrations.md"),
]

def clean_html(html_content):
    html_content = re.sub(r'<script[^>]*>.*?</script>', '', html_content, flags=re.DOTALL|re.IGNORECASE)
    html_content = re.sub(r'<style[^>]*>.*?</style>', '', html_content, flags=re.DOTALL|re.IGNORECASE)
    html_content = re.sub(r'<nav[^>]*>.*?</nav>', '', html_content, flags=re.DOTALL|re.IGNORECASE)
    html_content = re.sub(r'<header[^>]*>.*?</header>', '', html_content, flags=re.DOTALL|re.IGNORECASE)
    html_content = re.sub(r'<footer[^>]*>.*?</footer>', '', html_content, flags=re.DOTALL|re.IGNORECASE)
    html_content = re.sub(r'<aside[^>]*>.*?</aside>', '', html_content, flags=re.DOTALL|re.IGNORECASE)
    html_content = re.sub(r'<!--.*?-->', '', html_content, flags=re.DOTALL)
    for tag in ['p', 'div', 'br', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'li', 'tr']:
        html_content = re.sub(f'</{tag}>', f'</{tag}>\n', html_content, flags=re.IGNORECASE)
    html_content = re.sub(r'<[^>]+>', '', html_content)
    html_content = unescape(html_content)
    html_content = re.sub(r'\n\s*\n', '\n\n', html_content)
    html_content = re.sub(r'[ \t]+', ' ', html_content)
    return html_content.strip()

# Check existing
existing = set([f.replace('.md','') for f in os.listdir('.') if f.endswith('.md')])
print(f"Already have: {len(existing)} files")

total = len(PAGES)
print(f"To scrape: {total}")

for i, (path, filename) in enumerate(PAGES):
    if filename.replace('.md','') in existing:
        print(f"[{i+1}/{total}] Skip (exists): {filename}")
        continue
    
    url = f"{BASE}/{path}"
    try:
        resp = requests.get(url, timeout=30)
        if resp.status_code == 200:
            content = clean_html(resp.text)
            markdown = f"# {filename.replace('.md', '').replace('-', ' ').title()}\n\nSource: {url}\n\n---\n\n{content}"
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(markdown)
            print(f"[{i+1}/{total}] Saved: {filename}")
        else:
            print(f"[{i+1}/{total}] 404: {filename}")
    except Exception as e:
        print(f"[{i+1}/{total}] Error: {filename} - {e}")
    
    if i < total - 1:
        time.sleep(0.3)

print("\nDone!")
