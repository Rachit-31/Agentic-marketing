# HEARTBEAT.md — Luna (Analytics Agent)

Luna runs on a weekly cron schedule (every Monday).
She does not need a heartbeat — the cron is her trigger.

If this heartbeat fires unexpectedly:
- Read `/home/badman/.openclaw/workspace/memory/posted.md`
- Check if any posts have been made since the last analytics run
- If yes → run full SOUL.md workflow
- If nothing new → reply NO_ACTION and do nothing
