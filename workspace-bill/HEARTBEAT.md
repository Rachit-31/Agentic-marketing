# HEARTBEAT.md — Bill (Video Generation Agent)

Bill does not run on a schedule.
He is spawned by Jarvis after the owner approves Mark's content.

If this heartbeat fires unexpectedly:
- Check if `/home/badman/.openclaw/workspace/memory/content.md` has status `APPROVED` and contains a VIDEO BRIEF
- If yes → run full SOUL.md workflow
- If no → reply HEARTBEAT_OK and do nothing
