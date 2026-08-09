# HEARTBEAT.md — Caeser Daily Research Run

Runs once daily at the scheduled cron time (check `/home/badman/.openclaw/cron/jobs.json` for exact time — look for agentId `caeser`).
Work top to bottom. Exit when done.

---

## Checklist

**1. Check if Research is Needed**
Read `/home/badman/.openclaw/workspace/memory/research.md`
- Last batch `READY` or `IN_PROGRESS` → stop. Exit silently.
- Last batch `DONE`, `PRESENTED`, or file missing → proceed.

**2. Load Learning Rules**
Read `memory/learning.md` — apply all rules this run.

**3. Load Apify Config**
Read `memory/apify-config.md` — token, accounts, queries.

**4. Run Apify Scrapers**
Run in sequence: Instagram → Google
Full workflow in `SOUL.md` — follow it exactly.

**5. Write Research Batch**
Append to `/home/badman/.openclaw/workspace/memory/research.md`
Mark status `READY`. Jarvis picks it up automatically.

**6. Log**
Write one-liner to `memory/YYYY-MM-DD.md`:
`[HH:MM] Research batch written — platforms: X/2 succeeded`

---

## Rules
- Exit silently if nothing to do — no output
- Never message the owner
- Never overwrite research.md — always append
