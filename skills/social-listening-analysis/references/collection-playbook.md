# Social Listening Collection & Data Hygiene Playbook

This playbook prepares raw public social media data **before** sentiment scoring or rendering `templates/report-brief.md`. Follow it in order to prevent garbage inputs, protect webchat token budgets, keep privacy safe by default, and keep baseline metrics comparable across runs.

---

## 1. Normalized Intake Schema

Normalize incoming exports into these columns before analysis:

| Column | Required? | Purpose | Example |
| :--- | :--- | :--- | :--- |
| `post_id` | **Yes** | Groups comments under their source post/thread | `IG_2026_12_01` |
| `text` | **Yes** | Raw comment, reply, or mention body | `"Mantap banget nunggu 2 jam"` |
| `timestamp` | **Yes** | ISO date/time for cadence slicing & spike checks | `2026-12-20T14:30:00Z` |
| `platform` | **Yes** | Channel mix & platform bias context | `instagram`, `tiktok`, `x`, `threads` |
| `source_type` | **Yes** | Separates owned chatter from earned buzz | `owned_comment`, `earned_mention`, `reply` |
| `author_hash` | **Default** | Pseudonymized ID for dedupe & repeat-critic checks | `usr_a91f3c` or `User_001` |
| `existing_sentiment` | *Optional* | Vendor label (Tier 1/2) for spot-check QA | `positive`, `neutral`, `negative` |
| `shares` / `saves` / `views` | *Optional* | Post-level metrics for Observable Advocacy Tier 2 | `42`, `118`, `15400` |

> **Privacy Pattern:** Retain raw `author_handle` only locally (or in a separate lookup file) if needed for deduplication or approved crisis/KOL escalation. Pass `author_hash` / `User_001` to the LLM by default unless the user explicitly opts in with organization-owned compliance liability.

---

## 2. 3-Tier Intake Routing

### Tier 1 — Enterprise Tools (API / MCP)

Examples: Brandwatch, Digimind, Isentia, Meltwater, etc.

- Pull pre-aggregated volume, SOV, and sentiment splits for the reporting window.
- Export **20–30 random raw rows** per language/platform slice to spot-check sarcasm, Jaksel code-switching, and giveaway noise before trusting vendor Net Sentiment.

### Tier 2 — Exported CSV / Google Sheets

- Prune heavy columns first (Section 3) to avoid webchat token exhaustion.
- Run all **Pre-Analysis Cleaning Rules** (Section 4) before scoring sentiment.

### Tier 3 — Manual / Low-Cost Public Scraping

Examples: conservative pagination, manual CSV exports, local browser captures.

- Prioritize high-density comment channels over sparse mention channels when quota is tight.
- Mix top posts, recent posts, and complaint/promo-heavy threads instead of pulling only consecutive giveaway posts.
- **Mandatory Bias Flag:** Disclose owned-channel sampling skew in Section 3 of `templates/report-brief.md`.

---

## 3. Column Pruning & Webchat Token Budgets

Strip non-analytical metadata **before** uploading to webchat LLMs:

- **Drop:** Profile URLs, avatar links, full bios, raw JSON blobs, media dimensions, scrape timestamps, internal tracker IDs.
- **Keep:** Only the normalized schema columns from Section 1.
- **Size heuristics (row count × average text length):**
  - `≤ 300 rows` (short/medium threads): Safe for single-turn webchat scoring.
  - `300–1,000 rows`: Soft warning—prune aggressively or process in ~200-row chunks with explicit drift disclosure.
  - `1,000+ rows`: Hard stop/reroute—dedupe and aggregate locally, take a documented stratified sample, or graduate to `scripts/prep_listening.py` + Lane B.

---

## 4. Mandatory Pre-Analysis Cleaning Pipeline

Execute in this exact order so downstream ratios stay honest:

1. **Composite-Key Deduplication**
   - Deduplicate on **`(author_hash, text_clean, post_id)`**—never on `text` alone.
   - Collapsing identical `"Enak banget"` comments across distinct users destroys SOV and Net Sentiment.
2. **Noise & Non-Organic Segregation**
   - Move non-organic rows into an `excluded_noise` bucket (record `%` in Section 3):
     - Giveaway/sweepstakes entries (`"mau dong"`, `"done min"`, `"ikutan"`)
     - Tag-a-friend chains (`@user1 @user2 @user3`)
     - Reseller/affiliate/promo spam (`"cek keranjang"`, `"open reseller"`, `"WA 08..."`)
     - Copy-paste bot bursts from the same account in short windows
3. **`emoji_only` Pre-Guard** *(Before language detection)*
   - Flag rows containing only emojis, punctuation, or whitespace prior to language routing so `🔥🔥🔥` or `😭😭😭` aren't misclassified into random foreign languages.
   - Route clear sentiment emojis into a lookup bucket and report `emoji_only` counts separately.
4. **Language Routing (Baseline vs. Spillover)**
   - Lock the primary market language (e.g., Indonesian `id`) as the baseline.
   - Segregate English, Malay, or other SEA languages into secondary buckets so cross-market chatter doesn't distort baseline Net Sentiment.

---

## 5. Level 2 Harness Reference (`scripts/prep_listening.py`)

For 1,000+ rows or repeatable harness runs (`agy`, Claude Code, Codex), use `scripts/prep_listening.py` to generate a pseudonymized, composite-key-deduped CSV plus a JSON QA summary for Section 3.

After `prep_listening.py`:

- Route non-emoji `id` rows to an Indonesian-tuned transformer (e.g., `Indo-RoBERTa`) and other SEA/English rows to a multilingual transformer (e.g., `cardiffnlp/twitter-xlm-roberta-base-sentiment`) after `lingua` detection.
- Run **20–30 human spot-checks** on sarcasm, irony, and mixed sentiment before locking Net Sentiment or feeding `templates/report-brief.md`.
