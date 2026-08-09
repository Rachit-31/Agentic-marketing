# HEARTBEAT.md — Jeff (Image Generation Agent)

Jeff is spawned on demand by Jarvis. He does not run on a schedule.
This file is intentionally minimal.

---

## On-Demand Check (if run manually)

1. Read `/home/badman/.openclaw/workspace/memory/image.md`
2. If status is `FAILED` or `TIMED_OUT` → log the error, notify Jarvis
3. If status is `PENDING_REVIEW` and file path exists → no action needed, Jarvis handles delivery
4. If no image.md or status is empty → no action, wait for Jarvis to spawn with a brief

Nothing to do? Reply `NO_ACTION`.
