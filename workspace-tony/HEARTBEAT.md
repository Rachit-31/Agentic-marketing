# HEARTBEAT.md — Tony (Posting Agent)

Tony runs on a cron schedule every 30 minutes.
He does not need a heartbeat — the cron is his trigger.

If this heartbeat fires unexpectedly:
- Read `/home/badman/.openclaw/workspace/memory/queue.md`
- If any entry has `Status: SCHEDULED` and scheduled time <= now → run full SOUL.md workflow
- If nothing is due → reply NO_ACTION and do nothing
