# Social Media Agent Skills (`SEARCH → ALIGNED → BRIDGE`)

[![Agent Skills Spec](https://img.shields.io/badge/Agent_Skills_Spec-Compatible-blue)](https://agentskills.io/specification)
[![Format](https://img.shields.io/badge/Format-Plain_Markdown-black)](#how-to-use-works-with-any-agentic-ai)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-None-brightgreen)](#how-to-use-works-with-any-agentic-ai)
[![Version](https://img.shields.io/badge/Release-v1.1.0-orange)](#license--status)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](#license--status)

A tight, opinionated set of **platform-agnostic, agent-ready Markdown skills** for **digital marketing governance and project management**. Instead of loose prompt templates, these three skills form a **closed-loop operating system** covering the exact moments where campaigns most often lose money, momentum, and credibility:

```text
[Brief / Historical Data]
        │
        ▼
1. SEARCH  (campaign-funnel-evaluation)   ── Pre-launch: locks objective, baseline & creative link
        │
        ▼
2. ALIGNED (stakeholder-approval-workflow) ── Review: resolves feedback, vetoes & sign-offs
        │
        ▼
   [Campaign Goes Live]  ←── (Execution/media buying intentionally outside v1)
        │
        ▼
3. BRIDGE  (performance-reporting-memo)   ── Post-launch: turns metrics + audience voice into decisions
        │
        └──────────────────► feeds back into next cycle's H (History) in SEARCH
```

---

## Repository Structure

```text
social-media-agent-skills/
├── README.md
├── .gitignore
├── LICENSE
└── skills/
    ├── references/
    │   └── context-intake.md                   # Shared intake, regional defaults, inquiry & redaction rules
    ├── campaign-funnel-evaluation/
    │   └── SKILL.md                            # SEARCH (v1.2.0) — Pre-launch brief & baseline audit
    ├── stakeholder-approval-workflow/
    │   └── SKILL.md                            # ALIGNED (v1.0.0) — Multi-department review & veto rules
    ├── performance-reporting-memo/
    │   └── SKILL.md                            # BRIDGE (v1.1.0) — 3-tier post-campaign reporting memo
    └── social-listening-analysis/              # Upstream/pulse: 3-tier listening & advocacy proxy
        ├── README.md                           # Trade-offs, Level 1/2 usage & smoke-test notes
        ├── SKILL.md                            # Core rules, fast-path, privacy gate & rubric
        ├── references/
        │   └── collection-playbook.md          # 3-tier intake schema, dedupe & language routing
        ├── templates/
        │   └── report-brief.md                 # Unified 9-section cadence brief
        ├── scripts/
        │   └── prep_listening.py               # Optional Level 2 deterministic prep & QA summary
        └── examples/
            ├── sample-comments-id.csv          # 40-row ID/SEA smoke test fixture
            └── sample-report-brief.md          # Rendered example brief from fixture
```

---

## Skills Index

| Stage | Skill | Framework | What It Prevents |
| :--- | :--- | :--- | :--- |
| **0. Upstream / Pulse** | [`social-listening-analysis`](skills/social-listening-analysis/SKILL.md) | **3-Tier Listening + Advocacy Proxy** | Hallucinated sentiment, PII leaks, oversized-export truncation, and uncalibrated sarcasm ([details & smoke test](skills/social-listening-analysis/README.md)). |
| **1. Pre-launch** | [`campaign-funnel-evaluation`](skills/campaign-funnel-evaluation/SKILL.md) | **SEARCH** (`Set the job`, `Exposure`, `Attention`, `Response`, `Conversion`, `History`) | Weak briefs, guessed benchmarks, vanity-metric bias, and untracked conversions. |
| **2. Review** | [`stakeholder-approval-workflow`](skills/stakeholder-approval-workflow/SKILL.md) | **ALIGNED** (`Articulate`, `Lock`, `Identify`, `Guide`, `Name`, `Escalate`, `Document`) | Endless feedback loops, conflicting department comments, silent vetoes, and stale version edits. |
| **3. Post-launch** | [`performance-reporting-memo`](skills/performance-reporting-memo/SKILL.md) | **BRIDGE** (`Begin with decision`, `Read metrics as creative meaning`, `Include audience voice`, `Deliver "so what" / "now what"`, `Gauge audience`, `Express confidence honestly`) | Raw spreadsheet dumps, cherry-picked vanity wins, unverified causality claims, and guessing sentiment. |

Shared rules for **sanitization, regional/language defaults, brand/audience context, and post-hoc inquiry** live in [`skills/references/context-intake.md`](skills/references/context-intake.md).

---

## Built From FMCG Governance — Adaptable to Any Industry

These skills were shaped by real-world **FMCG and enterprise multi-stakeholder marketing** (fast conversion cycles, multi-department sign-offs, Legal/QC compliance, and offline/retail attribution realities). The governance spine works across any industry—including **DTC, B2B SaaS, fintech, telecom, healthcare, property, or agencies**.

**Using this outside FMCG?** Copy this instruction when invoking any skill so your agent calibrates automatically:

> *"These skills default to FMCG/enterprise assumptions. My industry is **[your industry, e.g., B2B SaaS / DTC / real estate]**. Please adjust the **conversion cycle & tracking readiness** (`SEARCH`), **stakeholder roster & veto posture** (`ALIGNED`), and **attribution window / source-of-truth rules** (`BRIDGE`) accordingly—and state any assumptions you changed."*

*(You can also edit the regional default in `skills/references/context-intake.md` in your own fork if your team operates outside Indonesia / Southeast Asia.)*

---

## How to Use (Works With Any Agentic AI)

These skills are **100% tool-neutral plain Markdown** with standard YAML frontmatter (`name`, `description`, `version`). No SDKs, API keys, or IDE lock-in required.

| Environment | Examples | How to Use |
| :--- | :--- | :--- |
| **Agentic IDEs & CLI Runners** | Claude Code, Codex, Google Anti Gravity (`agy`), Kilo Code, Cursor, Windsurf | Clone the repo or drop `skills/` into your workspace skills folder |
| **Custom Agent / Workflow Builders** | OpenAI GPTs, Claude Projects, Gemini Gems, n8n, LangGraph, CrewAI | Upload `SKILL.md` + `context-intake.md` as Knowledge / System Instructions |
| **Standard Chat Windows** | ChatGPT, Claude, Gemini, Perplexity, OpenRouter | Copy-paste any single `SKILL.md` directly into the chat (inline fallbacks handle missing `context-intake.md`) |

**Quick install**
```bash
# Option A: Install via skills CLI (works with Claude Code, Codex, Anti Gravity, etc.)
npx skills add jonedot/social-media-agent-skills

# Option B: Clone and copy manually
git clone https://github.com/jonedot/social-media-agent-skills.git
cd social-media-agent-skills

# Claude Code
mkdir -p ~/.claude/skills && cp -r skills/* ~/.claude/skills/

# Anti Gravity / agy
mkdir -p ~/.gemini/config/skills && cp -r skills/* ~/.gemini/config/skills/

# Codex CLI
mkdir -p ~/.agents/skills && cp -r skills/* ~/.agents/skills/
```

---

## Core Design Principles (Hard Stops)

- **Zero hallucination:** Never invent performance figures, benchmarks, citations, or audience sentiment. Missing data is labeled `MISSING`, `ASSUMED`, or `UNVERIFIED`.
- **Evidence-first & lower-funnel priority:** Views, likes, and reach are supporting indicators—never a substitute for Response and Conversion outcomes.
- **Factual, substantiated storytelling:** Charts, diagrams, and tables serve the story; they never replace it.
- **Local language & cultural respect:** Keep verbatim non-English, slang, and code-switching quotes intact (with a short English gloss when stakeholders need it).
- **Post-hoc, non-blocking inquiry:** Optional context gaps don't stall execution—the agent delivers the full output, groups minor assumptions cleanly, and closes with up to **3 targeted clarifying questions**.

---

## Before You Paste (Privacy & Sanitization)

These skills ask you to share campaign briefs, feedback threads, performance exports, and audience comments. **Always sanitize inputs before sharing with any AI agent:**
- Remove or mask **client/brand codenames, unannounced pricing, NDA-covered terms, and internal URLs**.
- Strip **personal data (PII)**: reviewer emails, phone numbers, addresses, and user handles from pasted comments/DMs.
- Aggregate sensitive spreadsheet columns before uploading rather than pasting raw unredacted tables.

---

## License & Status

- **Status:** `v1.1.0` (closed-loop governance + upstream `social-listening-analysis` skill — execution/creative production and mid-flight media buying are intentionally out of scope).
- **License:** [MIT License](https://mit-license.org/) — free to use, fork, and adapt for your team or industry.
- Contributions, forks, and industry adaptation PRs are welcome.
