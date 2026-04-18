# Google Account Setup for Bernard (AI Assistant)

## Objective
Give Bernard (AI) access to Adam's Obsidian vault via Google Drive, while maintaining security by using a fresh Google account with selective folder sharing.

---

## Overview

```
Adam's Main Google Account (Production)
        |
        | (shares specific folders)
        ↓
Fresh Google Account for Bernard (AI)
        |
        | (Bernard authenticates here)
        ↓
OpenClaw Server / Bernard
        |
        | (GoG skill + rclone)
        ↓
Obsidian Vault Files
```

---

## Phase 1: Create Fresh Google Account

### Steps for Adam:
1. **Create new Google account**
   - Go to accounts.google.com/signup
   - Use a professional email: `bernard-openclaw@` or similar
   - Add recovery email (your main account)
   - Add phone number verification

2. **Initial account setup**
   - Skip Google+ profile creation
   - Set to English
   - Turn off all notifications/advertising preferences

3. **Enable Google Workspace APIs (later)**
   - Go to console.cloud.google.com
   - Create project or use existing
   - Enable: Drive API, Gmail API, Calendar API
   - Create OAuth credentials (later step)

---

## Phase 2: Configure Google Drive Sharing

### From Adam's Main Account:
1. **Create dedicated folder in Google Drive**
   - Create: `/Perch-OpenClaw-Shared/` or `/Obsidian-Vault/`
   - Move Obsidian vault files here (or create shortcut)

2. **Share folder with new account**
   - Right-click folder → Share
   - Enter new Bernard email
   - Set permissions: **Editor** (or Viewer if you prefer)
   - Send invitation

### Verify on Bernard's Account:
1. Log into new account
2. Check Drive → Should see shared folder
3. Test creating a file in the folder (to confirm write access)

---

## Phase 3: Set Up OpenClaw / Server

### Install & Configure Tools:
1. **Install rclone** (already done)
2. **Configure rclone for new Google account**
   ```bash
   rclone config create bernard-vault drive
   # Follow OAuth flow - will open browser for authentication
   # Use new Google account credentials
   ```
3. **Test access**
   ```bash
   rclone ls bernard-vault:
   ```

### Install & Configure GoG Skill (already done):
- Skill installed at `/data/.openclaw/workspace/skills/jx76-gog/`
- Authenticate via: `gog auth`

---

## Phase 4: Connect Obsidian Flow

### Two Options for Obsidian Sync:

#### Option A: Use New Account as Primary (Recommended for simplicity)
1. Install Obsidian on server or access via rclone mount
2. New account becomes the "sync account" for Obsidian
3. Adam's local Obsidian syncs to this new account
4. Bernard accesses directly

#### Option B: Keep Main Account Sync, Share to New Account (Your Original Plan)
1. Keep existing sync (from main account)
2. Share vault folder to new account
3. Bernard reads from shared folder
4. No changes to your existing setup

---

## Phase 5: Test & Validate

### Test Checklist:
- [ ] Can Bernard see the shared folder via rclone?
- [ ] Can Bernard read .md files in the vault?
- [ ] Can Bernard write/edit a test file?
- [ ] Do changes sync back to your main Obsidian? (Option B)
- [ ] GoG skill can authenticate with new account?

### Security Verification:
- [ ] New account has no access to other Drive files
- [ ] OAuth token stored securely
- [ ] rclone config is protected

---

## Detailed Step-by-Step

### Step 1: Create Account (Adam)
```
1. Go to accounts.google.com/signup
2. Name: "Bernard OpenClaw" or similar
3. Email: [chosen-name]@gmail.com
4. Password: [strong unique password]
5. Recovery: your main email + phone
6. Complete verification
```

### Step 2: Share Folder (Adam)
```
1. Open Google Drive (main account)
2. Find Obsidian vault folder
3. Right-click → Share
4. Enter new [bernard-account]@gmail.com
5. Permission: Editor
6. Click Send
```

### Step 3: Configure rclone (Server)
```bash
# Run this on the server (I'll help)
rclone config

# Choose:
# n) New remote
# name: bernard-vault
# type: Google Drive
# client_id: [we'll create this]
# scope: drive (full access)
# (OAuth flow will open)
```

### Step 4: Test Access
```bash
rclone ls bernard-vault:
# Should show your shared folder

rclone ls bernard-vault:/Obsidian-Vault
# Should show vault contents
```

---

## Credentials & Security Notes

### What We Need:
1. **New Google account credentials** (you create)
2. **OAuth consent** (I'll guide you through)
3. **Folder sharing** (you do in Drive)

### What Stays Private:
- Your main Google account credentials
- Other files in your main Drive
- Personal Gmail, Calendar, etc.

### Security Best Practices:
- Use 2FA on new account
- Set up App Password if needed for rclone
- Store OAuth tokens securely (we'll use rclone's config encryption)

---

## Timeline Estimate

| Phase | Time | Who |
|-------|------|-----|
| Phase 1: Create Account | 10 min | Adam |
| Phase 2: Configure Sharing | 5 min | Adam |
| Phase 3: Server Setup | 15 min | Bernard |
| Phase 4: Connect Obsidian | 10 min | Both |
| Phase 5: Test | 10 min | Both |
| **Total** | **~50 min** | |

---

## Ready to Begin?

Let me know when you want to start. We'll begin with **Phase 1** — you creating the new Google account.

First, decide on the email address you want for me.
