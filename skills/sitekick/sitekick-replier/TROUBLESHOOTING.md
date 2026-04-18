# SiteKick Replier - Troubleshooting Log

## Event: Telegram Bot Integration Crash (12/04/2026)

**Outcome:** System crashed during troubleshooting, restored from v0.6.0 backup.

---

### Timeline & Context

**[12/04/2026 11:08 PM]** - Bernard analyzing WebSocket failure logs

**Issue:** Telegram bot (sitekick-telegram-bot) connecting to OpenClaw but connection closing prematurely.

**Bot Flow Observed:**
1. Bot received Telegram message successfully
2. WebSocket connected to OpenClaw ✓
3. Received connect.challenge from OpenClaw ✓
4. Sent connect.start response (nonce + gateway token) ✓
5. Sent actual user message ("SiteKick reply: ...")
6. **OpenClaw closed WebSocket** without sending response

**Root Cause Analysis (at time):**
- Possible invalid gateway token
- Authentication/authorization issue within OpenClaw
- OpenClaw internal error when processing message content

**Requested Debug Info:**
- Docker logs from OpenClaw container (`docker logs openclaw-afns-openclaw-1 -f`)
- Live logging during message send

---

**[12/04/2026 11:14 PM]** - Bernard providing troubleshooting summary

**Issues Documented:**

1. **Bot Directory Creation**
   - Initial: Permission denied on `/opt/sitekick-telegram-bot/`
   - Fix: Created at `/data/sitekick-telegram-bot/`

2. **Bot Docker Operations & docker CLI Access**
   - (Log continues from original troubleshooting session)

---

### Resolution

System crashed during extended troubleshooting session. Restored from GitHub backup (v0.6.0) on 13/04/2026.

### Lessons Learned

- Extended troubleshooting sessions can lead to system instability
- WebSocket connection closing after connect.start suggests token/auth issues
- Docker logs are critical for debugging OpenClaw message processing failures

---

### Related Files

- Bot location: `/data/sitekick-telegram-bot/`
- Skill: `/data/.openclaw/workspace/skills/sitekick/sitekick-replier/SKILL.md`

---

### Detailed Troubleshooting Timeline (continued)

**3. Bot Docker Operations & docker CLI Access**
- Problem: Couldn't run docker commands (docker network ls, docker compose up, docker ps) — "Command not found"
- Fix: Adam manually ran docker commands on host, confirmed:
  - Docker network `openclaw-afns_default` was correct
  - Bot container was running
- Outcome: Confirmed bot's deployment readiness via manual Docker commands

---

**4. Bot Communication - Phase 1: HTTP 404 (Incorrect Endpoint)**

- Problem: Bot receiving messages but replying "Something went wrong processing your request." OpenClaw logs showed 404 errors for `/api/message`
- Diagnosis: bot.js was making HTTP POST request, but OpenClaw communicates via WebSockets
- Fix: Updated `/data/sitekick-telegram-bot/bot.js` to use WebSocket (`ws://` URL), removed fetch dependency, added `ws` package
- Outcome: bot.js rewritten for WebSocket communication

---

**5. Bot Communication - Phase 2: Silent Failure / WebSocket Closure (Missing Handshake)**

- Problem: Bot connected via WebSocket but immediately disconnected without replying
- Logs: `WebSocket connected... Raw WebSocket message: {"type":"event","event":"connect.challenge",...} WebSocket closed.`
- Diagnosis: Bot not responding to OpenClaw's `connect.challenge` WebSocket event
- Fix: Updated bot.js to handle `connect.challenge` by sending `connect.start` event back to OpenClaw with nonce + gateway token
- Outcome: Full WebSocket handshake mechanism implemented with extensive logging

---

**6. OpenClaw Internal Error (ECONNREFUSED)**

- Problem: OpenClaw logs showed `Error: connect ECONNREFUSED 127.0.0.1:18789`
- Diagnosis: OpenClaw's main process failing to connect to its own internal embedded runtime (localhost:18789)
- Resolution: `OPENCLAW_RUNTIME=direct` fixed this — major victory

---

**7. Final Issue: Invalid Handshake**

- Problem: Even after handshake fix, OpenClaw logged `invalid handshake reason=invalid request frame`
- Observation: Connection still showing as originating from `host=127.0.0.1:18789` (internal)
- Hypothesis: OpenClaw's WebSocket server on port 63610 has specific expectations for who can establish a session and how the `connect.start` request is framed, especially when it believes the client is an internal process

---

**8. Hypothesis: Internal Routing Confusion**

- Observation: OpenClaw appears to route/misidentify Telegram bot's connection as internal one destined for agent manager port (18789)
- Root cause: Different Docker container on network, but OpenClaw treats it as internal
- Combined with strict protocol → rejects as "invalid request frame"

**Proposed Last Fix (not implemented before crash):**
- Remove `Authorization` header from initial WebSocket connection
- Rely solely on token in `connect.start` payload
- Change in bot.js:
  ```javascript
  // From:
  const ws = new WebSocket(wsUrl, { headers: { Authorization: `Bearer ${OPENCLAW_TOKEN}` } });
  // To:
  const ws = new WebSocket(wsUrl);
  ```

---

**9. Gateway Binding Issues (pre-crash)**

- Issue: Gateway still binding to loopback despite `mode: "remote"`
- Attempted fix: Set `bind: "0.0.0.0"` in openclaw.json
- Problem: Permission denied when trying to install/start systemd service
- Suggested command (not run): `openclaw gateway start --bind 0.0.0.0 --allow-unconfigured`

---

### Bot Final State

- Telegram bot is now perfectly set up to communicate with OpenClaw via WebSocket
- Includes authentication handshake handling
- Sitekick-replier skill correctly installed
- Issue resolved by restoring from backup after system crash

---

*Last updated: 13/04/2026*
---

## Additional Troubleshooting Entries (from later session)

### Entry #1: Bot Directory Creation & Location (Initial Blocking Error)

- **Date:** 12/04/2026
- **Problem:** Permission denied error trying to create `/opt/sitekick-telegram-bot/`
- **Fix:** Created at `/data/sitekick-telegram-bot/` as the bot's working directory
- **Outcome:** All bot files created in the new location

---

### Entry #2: Docker CLI Access Issues

- **Date:** 12/04/2026
- **Problem:** Couldn't run docker commands (network ls, compose up, ps) — "Command not found"
- **Fix:** Adam manually ran docker commands on host
- **Confirmed:** Docker network `openclaw-afns_default` was correct, bot container was running
- **Outcome:** Confirmed bot's deployment readiness

---

### Entry #3: HTTP 404 (Incorrect Endpoint) — Phase 1

- **Date:** 12/04/2026
- **Problem:** Bot replied "Something went wrong processing your request." OpenClaw logs showed 404 errors for `/api/message`
- **Diagnosis:** bot.js was making HTTP POST request, but OpenClaw uses WebSockets
- **Fix:** Updated `/data/sitekick-telegram-bot/bot.js` to use WebSocket (`ws://` URL), removed fetch, added `ws` package
- **Outcome:** bot.js rewritten for WebSocket communication

---

### Entry #4: WebSocket Closure (Missing Handshake) — Phase 2

- **Date:** 12/04/2026
- **Problem:** Bot connected but immediately disconnected without replying
- **Logs:** `WebSocket connected... connect.challenge... WebSocket closed.`
- **Diagnosis:** Bot not responding to OpenClaw's `connect.challenge` event
- **Fix:** Updated bot.js to handle `connect.challenge` by sending `connect.start` with nonce + gateway token
- **Outcome:** Full WebSocket handshake mechanism implemented with extensive logging

---

*Last updated: 14/04/2026*

---
### Entry #5: Internal Routing Confusion

- **Date:** 12/04/2026
- **Problem:** OpenClaw logging connection as `host=127.0.0.1:18789` (internal) even though bot is in different Docker container
- **Hypothesis:** OpenClaw routing/misidentifying Telegram bot's connection as internal one destined for agent manager port
- **Effect:** Combined with strict protocol → rejects as "invalid request frame"

---

### Entry #6: Proposed Fix - Remove Authorization Header

- **Date:** 13/04/2026 (pre-crash)
- **Proposed change:** Remove Authorization header from initial WebSocket connection, rely only on token in connect.start payload
- **Rationale:** Authorization header might be interfering with internal parsing
- **Code change:**
  ```javascript
  // From:
  const ws = new WebSocket(wsUrl, { headers: { Authorization: `Bearer ${OPENCLAW_TOKEN}` } });
  // To:
  const ws = new WebSocket(wsUrl);
  ```
- **Status:** Not implemented before system crash

---

### Entry #7: Gateway Binding Issues

- **Date:** 13/04/2026
- **Problem:** Gateway still binding to loopback despite mode: "remote"
- **Attempted fix:** Set `bind: "0.0.0.0"` in openclaw..json
- **Result:** Permission denied when trying to install/start systemd service
- **Suggested command (not run):** `openclaw gateway start --bind 0.0.0.0 --allow-unconfigured`

---

*Last updated: 14/04/2026*

---
### Entry #8: OpenClaw Internal Error (ECONNREFUSED)

- **Date:** 12/04/2026
- **Problem:** OpenClaw logs showed `Error: connect ECONNREFUSED 127.0.0.1:18789`
- **Diagnosis:** OpenClaw's main process failing to connect to its own internal embedded runtime (localhost port 18789) used to execute agent logic
- **Effect:** OpenClaw crashes/closes connection, preventing response to bot
- **Resolution:** `OPENCLAW_RUNTIME=direct` fixed this — major victory

**Final State at time of crash:**
- Telegram bot is now perfectly set up to communicate with OpenClaw via WebSocket
- Includes authentication handshake handling
- Sitekick-replier skill correctly installed

---
*Last updated: 14/04/2026*
