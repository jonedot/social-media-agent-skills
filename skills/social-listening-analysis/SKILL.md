---
name: social-listening-analysis
description: Webchat-first, harness-ready social listening analysis and reporting skill for brand, campaign, and competitor monitoring. Supports API/MCP exports, CSV/Sheet dumps, and manual public scrapes with default-safe privacy, token guardrails, Indonesian/SEA sarcasm calibration, Observable Advocacy Score, and a unified Start/Stop/Continue report brief.
version: 1.0.0
license: MIT
tags:
  - social-media
  - social-listening
  - marketing
  - sentiment-analysis
  - indonesia-sea
---

# Social Listening Analysis

Turn raw public social media comments, mentions, and competitor posts into a decision-ready executive brief—without hallucinating sentiment, leaking PII, or choking on oversized exports.

## When to Use

Use this skill when the user asks:

- "What are people saying about [brand/product/campaign]?"
- "Run a [Weekly / Monthly / Quarterly / DAR / AAR] social listening report."
- "Analyze this CSV/Sheet export of comments or mentions."
- "Find complaints, praise, or emerging themes around a product or launch."
- "Compare sentiment or content performance against competitors."

## Quick Start: How to Use This in Webchat

1. Upload or paste your listening dataset (CSV, Google Sheet export, or pasted comment list).
2. Attach or paste this `SKILL.md` (and `templates/report-brief.md` when rendering the final brief).
3. State the **report cadence** you want (e.g., *"Run a Weekly social listening report"* or *"Run an Ad-Hoc spike check"*).
4. Answer the short pre-flight checks below—or use the **fast-path**: saying *"quick run"* or *"use defaults"* skips pre-flight prompts and runs immediately with obfuscated IDs, Ad-Hoc cadence, and dataset-inferred context (explicitly flagged in Section 3).

---

## Step 1: Pre-Flight Gates (Run Before Any Scoring)

### 1.1 Context Intake (Minimum Viable Brand Context)

Check first if the user already provided `../references/context-intake.md` (shared repo intake) or a `brand-kb.md`. If not, ask briefly for:

- **Brand & Core Category** *(Required)* — Grounds theme clustering and separates category noise from brand friction.
- **Target Market & Language Baseline** *(Required, e.g., Indonesia / `id`)* — Locks slang, sarcasm, and code-switching rules.
- **3 Default Competitors** *(Recommended)* — Feeds the competitor benchmark section.
- **Key Products / SKUs, Price Tier, Positioning** *(Optional)* — Sharpens Start / Stop / Continue decisions.

*Guardrail:* Never invent market share, SKU pricing, or competitor positioning. Use only user-supplied context or verified external search. If skipped or fast-pathed, proceed using dataset signals only and flag the gap in Section 3.

### 1.2 Privacy & Attribution Policy (Default-Safe Gate)

- **Default:** Obfuscate personal usernames/handles (e.g., `User_001` or a per-run salted `author_hash`) before batch sentiment analysis or report rendering. Retain raw handles only locally if needed for deduplication.
- **Explicit Opt-In:** Ask once before starting (unless fast-pathed):
  > *"By default, usernames are obfuscated to protect privacy. Do you want to enable real usernames/handles for attribution (e.g., KOL tracking or crisis escalation)? You are responsible for ensuring compliance with your organization's data privacy policies and local regulations (e.g., UU PDP, GDPR)."*

- **Non-interactive / headless fallback:** If no confirmation is provided, proceed strictly with obfuscated IDs.

### 1.3 Context & Token Exhaustion Guardrail

Large exports cause silent truncation, inconsistent sentiment labels across chunks, and rate-limit failures in webchat. Inspect **row count × average text length** before scoring:

- **Soft warning (~300+ rows or long threads):** Warn before scoring that full-file in-chat analysis risks context drift or truncated themes.
- **Hard stop / reroute (~1,000+ rows or multi-sheet dumps):** Do **not** attempt raw row-by-row scoring in a single webchat turn. Require one of:
  1. **Prune locally:** Deduplicate and drop unused columns (URLs, bios, avatars), keeping `post_id`, `text`, `timestamp`, `platform`, `source_type`, and optional `existing_sentiment` / `shares` / `saves` / `views`.
  2. **Stratified sample:** Analyze a documented subset and disclose the sampling rule in Section 3.
  3. **Graduate to Harness / Script:** Run `scripts/prep_listening.py` and batch sentiment routing locally, then paste aggregated counts + representative quotes here.
- **Mandatory disclosure:** Never present a sampled, chunked, or truncated run as 100% coverage.

---

## Step 2: Data Hygiene & 3-Tier Intake Routing

Normalize incoming data to this core schema before analysis: `post_id`, `text`, `timestamp`, `platform`, `source_type` (`owned_comment` | `earned_mention` | `reply`), and optional `existing_sentiment`, `shares`, `saves`, and `views`. Full details live in `references/collection-playbook.md`.

- **Optional MCP Check (Provider-Agnostic):** If a listening MCP server is already connected in your session, offer to pull live mentions directly into the normalized schema above. Otherwise, proceed immediately with the user's raw export or pasted comments—never block waiting for paid subscriptions or API keys.

- **Tier 1 (API / MCP Enterprise Tools: Brandwatch, Digimind, Isentia, Meltwater):** Use vendor counts, then **spot-check 20–30 random rows** for sarcasm, slang, or local-language mislabels.
- **Tier 2 (Exported CSV / Sheet):** Prune columns and run the hygiene rules below.
- **Tier 3 (Manual / Low-Cost Public Scrape):** Run all hygiene rules below **and** flag owned-channel sampling bias upfront.

**Mandatory Cleaning Rules:**

1. **Composite-Key Deduplication:** Deduplicate on `(author_hash, text_clean, post_id)`—never on `text` alone.
2. **Noise Segregation:** Move giveaway entries, tag-a-friend chains, reseller/promo spam, and bot bursts into an `excluded_noise` bucket before calculating sentiment ratios.
3. **`emoji_only` Pre-Guard:** Detect emoji-only comments *before* language detection so `🔥🔥🔥` or `😭😭😭` aren't misclassified into random languages. Route clear sentiment emojis separately or via lookup.
4. **Language Routing:** Keep the primary market language (e.g., Indonesian `id`) as the baseline segment; segregate other languages so cross-market chatter doesn't distort baseline Net Sentiment.

---

## Step 3: Sentiment, Net Sentiment & Observable Advocacy

### Net Sentiment Formula (Always State Explicitly)

```text
Net Sentiment = (Positive − Negative) / (Positive + Negative + Neutral) × 100
```

- Exclude `excluded_noise` rows from the denominator.
- Report `emoji_only` counts separately in Section 3 (route clear sentiment emojis via lookup; do not feed them into language detection).

### Observable Advocacy Score *(Optional Proxy)*

Effort-weighted public-behavior signal when the dataset supports it:

```text
Advocacy Score = (3 × Tier 1 + 2 × Tier 2 + 1 × Tier 3 − 2 × Drag) / Organic_N
```

- **Tier 1 (`3×`):** Unprompted recommendations, brand defense, or organic UGC/reviews.
- **Tier 2 (`2×`):** Saves / shares (when post-level metrics are present; otherwise `N/A`).
- **Tier 3 (`1×`):** Standard organic positive comments.
- **Drag (`−2×`):** Organic negative comments / friction.
- **Hard Sample Gate:** Suppress the numeric score (`N/A — sample too small`) when `n < 30` organic rows. Tag **Low Confidence** when `30 ≤ n < 100`.

---

## Step 4: Sentiment Calibration & Two-Lane Execution

- **Lane A (Webchat LLM Rubric — Level 1 Default):**
  - Score directly in chat using Indonesian/SEA sarcasm and code-switching calibration (e.g., `"Mantap banget nunggu 2 jam"` = **Negative / sarcasm**; `"Keren sih, rusak hari pertama"` = **Negative / sarcasm**; `"Agak pricey tapi oke"` = **Positive** or **Mixed**).
  - Keep `scripts/prep_listening.py` strictly optional. If skipped, log `prep_script: skipped (manual/LLM hygiene)` in Section 3 of `templates/report-brief.md`.
- **Lane B (Harness / Script — Level 2 Upgrade):**
  - Pre-process with `scripts/prep_listening.py` (`--drop-noise` optional) to produce `clean_comments.csv` and `qa_summary.json`.
  - Route non-emoji `id` rows to an Indonesian-tuned model (`Indo-RoBERTa`) and other SEA/English rows to a multilingual model (`XLM-RoBERTa`) after `lingua` detection.
  - Perform **20–30 human spot-checks** on sarcasm, irony, and mixed sentiment before locking metrics.

---

## Step 5: Report Output Contract (`templates/report-brief.md`)

Render the final brief using `templates/report-brief.md` (9 sections in order). Every brief **must** include:

1. **Exact Net Sentiment formula** and `excluded_noise` % in Section 3.
2. **All three mandatory caveats** in Section 3:
   - *Scope & Data Limitation* (public snapshot only; excludes dark social & silent majority; engagement ≠ truth).
   - *Tier & Sampling Bias* (e.g., owned-channel skew in Tier 3, or stratified sample rule).
   - *Sentiment Labeling Bias* (sarcasm/irony, Jaksel/SEA code-switching, `emoji_only` caveats, and lane consistency).
3. **Literal Section 7 fallback** (`Skipped — live web context unavailable`) when live search/browsing is unavailable.
4. **Actionable `Start / Stop / Continue` table** in Section 9 grounded in exact dataset themes and quotes.
