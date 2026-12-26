# Social Media Agent Skills

A modular, open-use collection of Markdown agent skills (`SKILL.md`) for social media strategy, campaign governance, reporting, and social listening—built with the Indonesian/SEA market in mind and adaptable across FMCG and other industries.

Designed to work in **webchat-first** setups (Claude, ChatGPT, Gemini) and AI coding/agent harnesses (Anti Gravity, Claude Code, Codex, Kilo Code).

---

## Repository Structure

```text
social-media-agent-skills/
├── README.md                              # Lean root index (this file)
├── .gitignore
├── references/
│   └── context-intake.md                  # Shared intake schema for brand & campaign context
└── skills/
    ├── campaign-funnel-evaluation/        # SEARCH framework: funnel audit & creative reasoning
    │   └── SKILL.md
    ├── stakeholder-approval-workflow/     # ALIGNED framework: multi-department review & veto gates
    │   └── SKILL.md
    ├── performance-reporting-memo/        # BRIDGE framework: factual storytelling over raw charts
    │   └── SKILL.md
    └── social-listening-analysis/         # Upstream/pulse: 3-tier listening & advocacy proxy
        ├── README.md                      # Trade-offs, Level 1/2 usage & smoke-test notes
        ├── SKILL.md                       # Core rules, fast-path, privacy gate & rubric
        ├── references/
        │   └── collection-playbook.md     # 3-tier intake schema, dedupe & language routing
        ├── templates/
        │   └── report-brief.md            # Unified 9-section cadence brief
        ├── scripts/
        │   └── prep_listening.py          # Optional Level 2 deterministic prep & QA summary
        └── examples/
            └── sample-comments-id.csv     # 40-row ID/SEA smoke test fixture
```

---

## Skills Index

| Stage | Skill | Framework / Focus | What It Does |
| :--- | :--- | :--- | :--- |
| **0. Upstream / Pulse** | [`social-listening-analysis`](skills/social-listening-analysis/SKILL.md) | **3-Tier Listening + Advocacy Proxy** | Webchat-first (`No Python` opt-out supported) with optional Level 2 prep script, composite-key dedupe, `emoji_only` pre-guard, and `n < 30` advocacy gate ([details & smoke test](skills/social-listening-analysis/README.md)). |
| **1. Evaluate** | [`campaign-funnel-evaluation`](skills/campaign-funnel-evaluation/SKILL.md) | **SEARCH** | Baseline audit gate, lower-funnel weighting, and objective-to-creative reasoning. |
| **2. Govern** | [`stakeholder-approval-workflow`](skills/stakeholder-approval-workflow/SKILL.md) | **ALIGNED** | Tracks multi-department reviews, pushbacks, and legal/sender vetoes across approval rounds. |
| **3. Report** | [`performance-reporting-memo`](skills/performance-reporting-memo/SKILL.md) | **BRIDGE** | Turns performance data into factual, decision-ready storytelling instead of raw chart dumps. |

---

## Quick Start

### Webchat (No Setup)
Attach the relevant `SKILL.md` (and `templates/report-brief.md` or `references/context-intake.md` when applicable) directly into your chat, paste or upload your data, and ask the model to execute the skill.

### Agent Harness (Anti Gravity, Claude Code, Codex, etc.)
Clone the repository and point your agent or workspace to the `skills/` directory:

```powershell
git clone [https://github.com/jonedot/social-media-agent-skills.git](https://github.com/jonedot/social-media-agent-skills.git)
```

For skill-specific trade-offs, Level 1 vs. Level 2 notes, and the 60-second smoke test on `social-listening-analysis`, see [`skills/social-listening-analysis/README.md`](skills/social-listening-analysis/README.md).
