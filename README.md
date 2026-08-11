# OpenClaw: Multi-Agent Marketing Automation

OpenClaw is a multi-agent marketing automation system. It coordinates specialised AI agents that research trends, create campaign copy, generate visual assets, obtain an owner approval, publish approved content, and report performance.

It is designed as an operational workspace: agent instructions, shared hand-off files, generated campaign assets, scripts, and local runtime state live together. The agent prompts can be adapted to any product, audience, channel mix, or brand voice.

> This repository must never contain live credentials, browser profiles, OAuth tokens, session transcripts, device identities, or API responses with secrets. Use environment variables or local credential files that are excluded by `.gitignore`.

## What the system does

```text
Caeser (research)
      │ writes research.md
      ▼
Mark (content strategy)
      │ writes content.md
      ▼
Jarvis (orchestration + owner approval on Slack)
      │ routes an approved brief
      ├──────────────► Jeff (image generation) ──► image.md
      └──────────────► Bill (video generation) ──► video.md
                                                      │
                                                      ▼
                                       Jarvis queues approved content
                                                      │
                                                      ▼
                                      Tony publishes through Postiz
                                                      │ writes posted.md
                                                      ▼
                                      Luna analyses post performance
                                                      │ writes analytics.md / insights.md
                                                      └──► informs the next content cycle
```

Jarvis is the control point. Agents do not independently communicate with the owner; they exchange work through files and Jarvis presents material for approval through Slack.

## Agent responsibilities

| Agent | Workspace | Responsibility | Main output |
| --- | --- | --- | --- |
| **Jarvis** | `workspace/` | Orchestrator, Slack-facing owner interface, review gates, queue management | `memory/queue.md` and approval messages |
| **Caeser** | `workspace-caeser/` | Collects Instagram and Google/market signals through configured research tools | `workspace/memory/research.md` |
| **Mark** | `workspace-mark/` | Produces platform-aware copy, creative direction, image prompts, and video briefs | `workspace/memory/content.md` |
| **Bill** | `workspace-bill/` | Generates video from Mark's video brief using Higgsfield/Seedance tooling | `workspace/videos/…` and `memory/video.md` |
| **Jeff** | `workspace-jeff/` | Generates images from Mark's image prompt using Higgsfield Nano Banana Pro | `workspace/images/…` and `memory/image.md` |
| **Tony** | `workspace-tony/` | Reads the publishing queue and posts scheduled content through Postiz | `workspace/memory/posted.md` |
| **Luna** | `workspace-luna/` | Fetches post metrics, identifies patterns, and produces marketing insights | `memory/analytics.md` and `memory/insights.md` |

The broader architecture supports multi-platform publishing (for example Instagram, Facebook, X, LinkedIn, and WhatsApp). The workspace instructions currently document an Instagram/Postiz publishing path; extend Tony's integration deliberately before enabling other channels.

## Repository layout

```text
.openclaw/
├── AGENTS.md                     # Root workspace rules and operating conventions
├── SOUL.md                       # Root agent persona and behavioural principles
├── USER.md                       # Human/operator context template
├── IDENTITY.md                   # Local agent identity notes
├── TOOLS.md                      # Local tool and integration notes
├── HEARTBEAT.md                  # Periodic maintenance/check instructions
├── openclaw.json                 # Local OpenClaw runtime configuration (do not commit secrets)
├── .env                          # Local environment variables (never commit)
├── .gitignore                    # Git safety rules for private/runtime data
│
├── agents/                       # OpenClaw's per-agent runtime state
│   └── <agent>/
│       ├── agent/models.json     # Model-selection configuration
│       ├── agent/auth-profiles.json # Local authentication profile; secrets must be blank/excluded
│       └── sessions/             # Local conversation/session history; do not publish
│
├── workspace/                    # Jarvis's shared coordination workspace
│   ├── AGENTS.md                 # Canonical pipeline and inter-agent hand-off rules
│   ├── content/                  # Content items and campaign material
│   ├── images/                   # Generated image assets
│   ├── videos/                   # Generated video assets
│   ├── memory/                   # Shared hand-off and operating files (created at runtime)
│   ├── carousel generation utility
│   ├── campaign design specification
│   ├── campaign delivery summary
│   ├── production action plan
│   └── video script material
│
├── workspace-caeser/             # Research-agent instructions and scratch output
├── workspace-mark/               # Content-agent instructions and draft output
├── workspace-bill/               # Video-agent scripts and output notes
│   └── scripts/                  # Higgsfield/Seedance helper scripts
├── workspace-jeff/               # Image-agent scripts
│   └── scripts/                  # Nano Banana Pro / image-generation helpers
├── workspace-tony/               # Publishing-agent instructions and local learning/config files
├── workspace-luna/               # Analytics-agent instructions and local learning/config files
│
├── cron/                         # Local schedules and run history
├── logs/                         # Local runtime and audit logs
├── delivery-queue/               # Local queued/failed delivery records
├── completions/                  # Shell completion scripts for the OpenClaw CLI
├── canvas/                       # Local HTML canvas/visual workspace
├── browser-profile/              # Browser automation profile and cache (never commit)
├── credentials/                  # Local credentials and allowlists (never commit)
├── devices/                      # Device pairing/state (never commit)
├── identity/                     # Device identity/authentication state (never commit)
└── telegram/                     # Local Telegram integration state (never commit)
```

## Shared-memory contract

The shared `workspace/memory/` directory is the pipeline's file-based message bus. The files below are created and updated as the workflow runs.

| File | Writer | Consumers | Meaning |
| --- | --- | --- | --- |
| `research.md` | Caeser | Jarvis, Mark | Research signals, trends, and content briefs. Caeser appends and marks ready work. |
| `content.md` | Mark | Jarvis, Bill, Jeff | Caption plus creative direction. It waits for owner review. |
| `image.md` | Jeff | Jarvis | Generated image path and review status. |
| `video.md` | Bill | Jarvis | Generated video path and review status. |
| `queue.md` | Jarvis | Tony | Owner-approved content scheduled for publication. |
| `posted.md` | Tony | Luna, Jarvis, Mark | Publication history used for reporting and repetition avoidance. |
| `analytics.md` | Luna | Jarvis | Raw performance records. |
| `insights.md` | Luna | Jarvis, Mark | Actionable interpretation of performance data. |
| `feedback.md` | Jarvis/owner | All agents | Brand-wide rules and feedback that should influence future work. |

Each specialist workspace also has its own `memory/` area for agent-specific learning, configuration, and daily records. Those directories can contain API configuration or user context and should be reviewed before committing.

## Key instruction files

Every workspace follows the same small set of documents:

| File | Purpose |
| --- | --- |
| `AGENTS.md` | Operational contract: role, permitted tools, inputs/outputs, hand-offs, and red lines. |
| `SOUL.md` | Agent persona, quality bar, and detailed workflow. |
| `USER.md` | Brand, product, audience, and tone context. |
| `IDENTITY.md` | Agent identity/context for its local environment. |
| `TOOLS.md` | Integration-specific notes and local tooling conventions. |
| `HEARTBEAT.md` | Recurring maintenance or monitoring checklist. |
| `memory/learning.md` | Lessons and feedback that the agent must apply on later runs. |

## Typical operating cycle

1. **Research:** Caeser runs on its schedule, gathers relevant signals, and appends a ready research batch.
2. **Content planning:** Jarvis triggers Mark when research is ready. Mark writes a caption and either an image prompt or video brief.
3. **Owner review:** Jarvis sends the proposed content to the owner in Slack. Nothing should be published before approval.
4. **Asset production:** After approval, Jarvis invokes Jeff for images or Bill for video. The generated asset returns for another review gate.
5. **Scheduling and publishing:** Jarvis writes approved material to `queue.md`; Tony posts only entries due for publication and records the result.
6. **Analysis:** Luna collects performance data from the publishing platform and writes insights that feed the next research/content cycle.

## Technology and integrations

The architecture uses the following stack:

- **OpenClaw** for agent orchestration and local agent workspaces.
- **Slack Socket Mode** for the owner-facing command and approval interface.
- **Anthropic/Claude** for language reasoning, research synthesis, copywriting, and analysis.
- **Apify** for configurable market/competitor data collection.
- **Higgsfield / Seedance** for video generation and **Nano Banana Pro** browser automation for image generation.
- **Postiz** for scheduled social publishing and performance access.
- **AWS EC2, Ubuntu, and systemd** for always-on deployment and service supervision.
- **Python, `asyncio`, FFmpeg, SQLite, and shell tooling** for utilities and runtime support.

## Running and extending the workspace

This repository is an operational snapshot rather than a turnkey public package. To operate it safely:

1. Install and configure OpenClaw on the host.
2. Keep API keys, OAuth credentials, browser profiles, device identities, and user/session data outside Git.
3. Configure the required integrations locally (Slack, research provider, generation providers, Postiz, and any enabled social platforms).
4. Read `workspace/AGENTS.md` first; it defines the shared-memory contract and approval gates.
5. Start with test accounts and test content. Confirm the owner-approval flow before enabling a live publishing schedule.

### Security checklist before every push

- Do not commit `.env`, `credentials/`, `identity/`, `devices/`, `telegram/`, or `browser-profile/`.
- Do not commit `auth-profiles.json` with populated values.
- Do not commit agent `sessions/`, logs, delivery records, cron run history, or temporary API responses unless they have been reviewed and redacted.
- Treat `openclaw.json` and agent-specific `memory/*-config.md` files as potentially sensitive.
- Review staged paths and diffs before committing:

  ```bash
  git status
  git diff --cached --name-only
  git diff --cached
  ```

## Project context

The goal of OpenClaw is to reduce the time and operating cost of marketing production by replacing a manual sequence of research, content creation, asset production, publishing, and reporting with an observable, approval-gated AI workflow.

