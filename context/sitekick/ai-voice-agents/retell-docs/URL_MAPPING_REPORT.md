# Retell AI Docs - URL Mapping Report

## Summary

The Retell AI documentation has been reorganized. Many pages from the old URL structure now redirect to different paths under `docs.retellai.com`.

## Successfully Found Pages

| Original 404 URL | New Working URL | Status |
|-----------------|-----------------|--------|
| sdks.md | /get-started/sdk.md | ✅ Found |
| mcp-server.md | /get-started/mcp-server.md | ✅ Found |
| build-overview.md | /build/conversation-flow/overview.md | ✅ Found |
| guardrails.md | /build/guardrails.md | ✅ Found |
| testing-overview.md | /test/test-overview.md | ✅ Found |
| purchase-phone-number.md | /deploy/purchase-number.md | ✅ Found |
| international-calling-fees.md | /deploy/international-call.md | ✅ Found |
| create-batch-calls.md | /deploy/make-batch-call.md | ✅ Found |
| retell-website-widget.md | /deploy/chat-widget.md | ✅ Found |
| send-receive-sms.md | /deploy/enable-sms.md | ✅ Found |
| monitor-sessions-dashboard.md | /features/session-history.md | ✅ Found |
| get-analytics-insight.md | /features/analytics-dashboard.md | ✅ Found |
| alerting.md | /features/alerting-overview.md | ✅ Found |
| register-handle-webhooks.md | /features/register-webhook.md | ✅ Found |
| post-call-analysis.md | /features/post-call-analysis-overview.md | ✅ Found |
| reliability-overview.md | /reliability/reliability-overview.md | ✅ Found |
| latency.md | /reliability/check-actual-latency.md | ✅ Found |
| fix-agent-behaviors.md | /reliability/wrong-response.md | ✅ Found |
| custom-llm.md | /integrate-llm/overview.md | ✅ Found |
| customize-synthesized-speech.md | /build/voice.md | ✅ Found |
| make-receive-phone-calls.md | /deploy/outbound-call.md + /deploy/inbound-call.md | ✅ Found |
| provide-context-to-agent.md | /build/knowledge-base.md | ✅ Found |
| hubspot-integration.md | /integrations/hubspot.md | ✅ Found |
| integrations.md | Redirects to /integrations/hubspot.md | ✅ Found |

## Pages NOT Found (404)

The following topics were requested but could not be found in the new docs structure:

- understand-user-speech-better.md
- generate-better-responses-from-llm.md
- integrate-telephony-features.md
- audio-testing.md
- deploy-overview.md
- increase-call-pickup-rate.md
- debug-phone-call-issues.md
- audio-basics.md
- network-ecosystem.md
- partner-program.md
- affiliate-program.md
- create-qa.md

These may have been removed, renamed, or consolidated into other pages in the new documentation structure.

## Key Changes in Documentation Structure

1. **Base URL**: Now `docs.retellai.com` (previously may have been different)
2. **Version prefix**: No longer uses `/v1/` prefix for docs
3. **Main sections**:
   - `/get-started/` - SDK and setup docs
   - `/build/` - Agent building (voice, knowledge base, guardrails)
   - `/test/` - Testing and QA
   - `/deploy/` - Phone numbers, calls, SMS
   - `/features/` - Analytics, webhooks, alerting
   - `/reliability/` - Latency, troubleshooting
   - `/integrate-llm/` - Custom LLM integration
   - `/integrations/` - Third-party integrations

## Notes

- The full documentation index is available at: `https://docs.retellai.com/llms.txt`
- Most content has been reorganized with better categorization
- The old short URLs like `/sdks.md` no longer work - use `/get-started/sdk.md` instead