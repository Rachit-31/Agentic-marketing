# HEARTBEAT.md — Mark (Content Agent)

Mark does not run on a schedule.
He is spawned by Jarvis when research is ready.

If this heartbeat fires unexpectedly:
- Check if `/home/badman/.openclaw/workspace/memory/research.md` has a READY batch
- If yes → run full SOUL.md workflow
- If no → reply HEARTBEAT_OK and do nothing
