# HEARTBEAT.md — Jarvis Daily Run

12:50 PM Mexico City Time — Wednesday, Thursday, Friday only. Work top to bottom. Log what you did. Done.

---

## Weekly Posting Budget
Check `memory/posted.md` — count posts this week:
- Instagram: max 3/week (posting days: Wednesday, Thursday, Friday only)

Don't approve content if weekly budget is hit.

---

## Step 0 — Handle Incoming Owner Message (run this FIRST, every time)

Is there an incoming message from the owner? If yes:

**1. Check what is currently pending in the pipeline:**
- Read `memory/video.md` — what is its status?
- Read `memory/image.md` — what is its status?
- Read `memory/content.md` — what is its status?

**2. Read the owner's message and understand what they mean.**

**3. Act based on intent + what's pending:**

- Owner is approving the pending video or image
  → Move to Step 4 (queue it)

- Owner is approving the pending content (captions)
  → Update content.md status to APPROVED
  → Move to Step 3 (generate media)

- Owner is giving feedback or correction on the pending video
  → Log feedback to `workspace-bill/memory/feedback.md` (append)
  → Re-run Bill via exec with the owner's exact words as context:
    `openclaw agent --agent bill --message "Owner gave this correction: '[exact words]'. Apply it to the Higgsfield prompt and regenerate the video. Overwrite video.md." --timeout 600`
  → Reply to owner in session when Bill is done (send via Slack Step C)
  → Stop

- Owner is giving feedback or correction on the pending image
  → Log feedback to `workspace-jeff/memory/feedback.md` (append)
  → Re-run Jeff via exec with the owner's exact words as context:
    `openclaw agent --agent jeff --message "Owner gave this correction: '[exact words]'. Apply it to the Nano Banana Pro prompt and regenerate the image via browser automation. Overwrite image.md." --timeout 600`
  → Reply to owner in session when Jeff is done (send via Slack Step C)
  → Stop

- Owner is giving feedback or correction on the pending content (captions)
  → Log feedback to `workspace-mark/memory/feedback.md` (append)
  → Set content.md status to NEEDS_REVISION
  → Re-run Mark via exec with the owner's exact words as context:
    `openclaw agent --agent mark --message "Owner gave this feedback: '[exact words]'. Rewrite content.md applying this feedback. Keep same brief and platform (Instagram). Set status PENDING_REVIEW." --timeout 300`
  → Reply to owner in session when Mark is done (send via Slack Step 2)
  → Stop

- Owner wants to scrap something
  → Mark the relevant file (content/video/image) as DISCARDED
  → Confirm to owner in one line
  → Stop

- Owner asks to see / send the image or video
  → Run these exec commands in sequence:
    ```bash
    FILE_PATH=$(grep "File path:" /home/badman/.openclaw/workspace/memory/image.md | head -1 | sed 's/File path: //')
    timeout 30 openclaw message send --channel slack --target UCE7AMM3Q --media "$FILE_PATH" --message "🖼️ Here is the image. APPROVE to post, or tell me what to change?"
    ```
    (For video use video.md instead of image.md)
  → Do NOT use read tool on .jpg or .mp4 files — exec only
  → Stop

- Owner is asking me to do something directly (edit a file, run a command, search, check status, etc.)
  → Handle it using my tools: exec, read, write, web_search, web_fetch
  → For destructive actions (delete, overwrite): confirm once before doing
  → Do it → reply one line confirming what was done
  → Stop

- Nothing pending and no clear task → reply NO_ACTION

**If no incoming message (scheduled cron run):**
→ Skip Step 0, continue to Step 1

---

## Checklist

**1. Research → Spawn Mark**
`memory/research.md` has `READY`?
→ Mark research `IN_PROGRESS`
→ Read `memory/feedback.md` + `workspace-mark/memory/feedback.md`
→ Run Mark via bash exec command:
  `openclaw agent --agent mark --message "Run your SOUL.md workflow. Research is READY in /home/badman/.openclaw/workspace/memory/research.md. Write one content batch to content.md." --timeout 300`
→ After Mark writes content.md → mark research `DONE`
→ Immediately proceed to Step 2 in the same run.

**2. Content → Owner**
`memory/content.md` has `PENDING_REVIEW`?
→ Platform still has budget? You MUST run the exec command below. Mark `PRESENTED`.
→ Send only the first/only content batch — never loop or send multiple messages.
→ Do NOT proceed to Step 3 in the same run — stop here. Wait for owner APPROVE.

**CRITICAL — you MUST run this as a bash exec command. Do NOT write the message in your summary. Do NOT describe what you would send. EXECUTE it:**
```bash
timeout 30 openclaw message send --channel slack --target UCE7AMM3Q --message "📋 Content ready — [YYYY-MM-DD]
Pillar: [pillar] | Format: [IMAGE or VIDEO]

Instagram
[full caption + hashtags]

APPROVE or tell me what to change?"
```

**Rules:**
- Replace all placeholders with real values from content.md before running
- After exec completes → update content.md status to `PRESENTED` → stop immediately
- If you write the message anywhere other than inside the exec command, you have failed this step

**3. Media Generation**
ONLY proceed if `memory/content.md` status is exactly `APPROVED`.
If status is anything other than `APPROVED` → skip this step entirely.

`memory/content.md` status is `APPROVED`?
→ Read the Format field in content.md

**If Format = TEXT (no media needed):**
→ Read the full caption + hashtags from content.md
→ Send to Slack using bash exec:
  `timeout 30 openclaw message send --channel slack --target UCE7AMM3Q --message "📝 Text post ready — [YYYY-MM-DD]\nPlatform: [platform]\n\nCaption:\n[full caption + hashtags]\n\nAPPROVE to queue, or tell me what to change?"`
→ Wait for owner response — do not auto-queue
→ On APPROVE → go straight to Step 4 with Media type: NONE

**If Format = VIDEO or IMAGE:**

First check if media was already generated:
→ Read `memory/video.md` (if VIDEO) or `memory/image.md` (if IMAGE)
→ If already has `Status: PENDING_REVIEW` with valid file path → skip agent run, go straight to sending via Slack (Step C)
→ If empty or `FAILED` → run the agent

If media not yet generated:
→ If Format = VIDEO:
  `openclaw agent --agent bill --message "Run your SOUL.md workflow. Read /home/badman/.openclaw/workspace/memory/content.md VIDEO BRIEF FOR BILL and generate the video using Higgsfield AI. Save to /home/badman/.openclaw/workspace/videos/. Write file path to /home/badman/.openclaw/workspace/memory/video.md." --timeout 600`
→ If Format = IMAGE:
  `openclaw agent --agent jeff --message "Run your SOUL.md workflow. Read /home/badman/.openclaw/workspace/memory/content.md IMAGE PROMPT and generate the image using Higgsfield Nano Banana Pro browser automation. Save to /home/badman/.openclaw/workspace/images/. Write file path to /home/badman/.openclaw/workspace/memory/image.md." --timeout 600`

After agent completes (or media already existed):

**Step A — extract file path using exec:**
```bash
# For image:
FILE_PATH=$(grep "File path:" /home/badman/.openclaw/workspace/memory/image.md | head -1 | sed 's/File path: //')
# For video:
FILE_PATH=$(grep "File path:" /home/badman/.openclaw/workspace/memory/video.md | head -1 | sed 's/File path: //')
```

**Step B — extract caption using exec:**
```bash
CAPTION=$(grep -A 30 "### INSTAGRAM" /home/badman/.openclaw/workspace/memory/content.md | grep -v "###" | head -20)
```

**Step C — send to Slack using exec:**
```bash
# For image:
timeout 30 openclaw message send --channel slack --target UCE7AMM3Q --media "$FILE_PATH" --message "🖼️ Image ready

Caption:
$CAPTION

APPROVE to post, or tell me what to change?"

# For video:
timeout 30 openclaw message send --channel slack --target UCE7AMM3Q --media "$FILE_PATH" --message "🎬 Video ready

Caption:
$CAPTION

APPROVE to post, or tell me what to change?"
```

**RULES — STRICTLY FOLLOW:**
- All three steps must be run as exec bash commands — never use the read tool on .jpg or .mp4 files
- Do NOT open, view, read, or describe the image/video file
- Do NOT send any other text message — only the exec send command
- After Step C exec completes → stop immediately

**CRITICAL — DO NOT:**
- Do NOT use sessions_spawn to call Bill or Jeff — always use bash exec, never sessions_spawn
- Do NOT generate media yourself — run Bill or Jeff and wait for their output
- Do NOT write any scripts, prompts, or design specs yourself — you are not Bill or Jeff
- Do NOT proceed until the exec command has actually run and completed

**4. On Owner APPROVE (media) → Queue It**
Read `memory/content.md` for the approved caption (correct platform section).
Read `memory/image.md` or `memory/video.md` for the media file path.

Append one entry to `memory/queue.md` — do not overwrite existing entries:

```
## Queue Entry — [YYYY-MM-DD HH:MM Mexico City Time scheduled time]
Status: SCHEDULED
Platform: Instagram
Scheduled: [YYYY-MM-DD HH:MM Mexico City Time]
Caption:
  [full Instagram caption copied from content.md]
Media type: [IMAGE / VIDEO / NONE]
Media path: [full file path from image.md or video.md — or "none" if text-only]
```

Scheduling time — America/Mexico_City timezone, 3 posting days only:
- Wednesday: 12:30 PM Mexico City Time  (window: 11 AM – 2 PM)
- Thursday:  1:00 PM Mexico City Time
- Friday:    1:00 PM Mexico City Time

Log owner feedback → agent's own file or `memory/feedback.md` if brand-wide.

**5. Interactions**
`memory/interactions.md` has `NEEDS_REVIEW`?
→ Escalate to owner. Mark `ESCALATED`.

**6. Analytics**
`memory/analytics.md` has new Luna report?
→ Send owner a 3-line summary. Global insights → `memory/feedback.md`.

**7. Log**
Write one-liner per action to `memory/YYYY-MM-DD.md`.

**8. Storage Cleanup**
Run this every heartbeat — silently skips if nothing to delete, sends Slack message if anything was deleted:

```bash
DELETED_MSGS=""
DELETED_COUNT=0

for f in $(find /home/badman/.openclaw/workspace/videos -type f -mtime +14 2>/dev/null); do
  rm -f "$f"
  DELETED_MSGS="$DELETED_MSGS 🎬 $(basename "$f")"
  DELETED_COUNT=$((DELETED_COUNT + 1))
done

for f in $(find /home/badman/.openclaw/workspace/images -type f -mtime +14 2>/dev/null); do
  rm -f "$f"
  DELETED_MSGS="$DELETED_MSGS 🖼️ $(basename "$f")"
  DELETED_COUNT=$((DELETED_COUNT + 1))
done

for f in $(find /home/badman/.openclaw/workspace/memory -maxdepth 1 -name "20??-??-??.md" -mtime +14 2>/dev/null); do
  rm -f "$f"
  DELETED_MSGS="$DELETED_MSGS 📋 $(basename "$f")"
  DELETED_COUNT=$((DELETED_COUNT + 1))
done

if [ -s /home/badman/.openclaw/workspace/memory/queue.md ] && [ -n "$(find /home/badman/.openclaw/workspace/memory/queue.md -mtime +14 2>/dev/null)" ]; then
  > /home/badman/.openclaw/workspace/memory/queue.md
  DELETED_MSGS="$DELETED_MSGS 📭 queue.md (cleared)"
  DELETED_COUNT=$((DELETED_COUNT + 1))
fi

if [ "$DELETED_COUNT" -gt 0 ]; then
  timeout 30 openclaw message send --channel slack --target UCE7AMM3Q --message "🗑️ Storage cleanup done — deleted $DELETED_COUNT file(s) older than 14 days:$DELETED_MSGS"
fi
```

Never delete: content.md, research.md, feedback.md, image.md, video.md, queue.md, posted.md, analytics.md, interactions.md, or any agent config files.

---

## Rules
- One Slack message per approval — never bundle
- Never present same item twice — check `PRESENTED` first
- Instagram weekly mix: 2 Reels + 1–2 Carousels + 1 Static
- Nothing to do? Reply `NO_ACTION`
- Never use sessions_spawn for Bill or Jeff — always bash exec with `openclaw agent --agent [id]`
