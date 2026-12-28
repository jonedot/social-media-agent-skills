# Social Listening Analysis (`social-listening-analysis`)

A webchat-first, harness-ready social listening skill for turning raw public social media comments, mentions, and competitor posts into a decision-ready `Start / Stop / Continue` executive brief.

*Start free with any CSV, Sheet export, or pasted thread—upgrade to a live MCP connector whenever you already have one connected.*

> **Root README Policy:** All skill-specific trade-offs, Level 1 vs. Level 2 notes, and smoke-test instructions live **here** so the repository root `README.md` stays a lean index for `SEARCH → ALIGNED → BRIDGE` and this skill.

---

## What's Inside

```text
social-listening-analysis/
├── README.md                            # This file: trade-offs, Level 1/2 usage & smoke-test notes
├── SKILL.md                             # Core rules, fast-path, privacy gate, rubric & output contract
├── references/
│   └── collection-playbook.md           # 3-tier intake schema, dedupe, noise filter & language routing
├── templates/
│   └── report-brief.md                  # Unified 9-section cadence brief (Ad-Hoc, Weekly–Annual, DAR/AAR)
├── scripts/
│   └── prep_listening.py                # Optional Level 2 deterministic prep, salted hash & JSON QA summary
└── examples/
    ├── sample-comments-id.csv           # 40-row anonymized ID/SEA smoke test (sarcasm, emojis, noise traps)
    └── sample-report-brief.md           # Rendered example output from the 40-row fixture
```

---

## Two-Lane Execution (Level 1 vs. Level 2)

| Aspect | Level 1 — Webchat Default (`No Python`) | Level 2 — Harness Upgrade (`scripts/prep_listening.py`) |
| :--- | :--- | :--- |
| **Setup friction** | Zero — works in any browser chat | Requires Python (stdlib only for prep; ML optional) |
| **Best for** | Quick pulses, spot checks, `≤ 300` rows | `1,000+` rows, repeatable runs, `python-pptx` pipelines |
| **Data hygiene** | Prompt-guided / spreadsheet dedupe & masking | Deterministic composite-key dedupe + salted SHA-256 hashing |
| **Sentiment lane** | **Lane A:** LLM rubric (ID/SEA sarcasm, Jaksel slang) | **Lane B:** `lingua` + `Indo-RoBERTa` (`id`) / `XLM-RoBERTa` (other) |
| **QA guarantee** | Lower — can drift across turns/chunks | High — reproducible JSON QA summary for Section 3 |

**Opting out of Python is completely supported.** `scripts/prep_listening.py` is strictly optional. If you skip it, proceed with webchat-only (or spreadsheet) hygiene and record `prep_script: skipped (manual/LLM hygiene)` in Section 3 of `templates/report-brief.md`.

---

## Example Use Cases

1. **Ad-Hoc Launch Pulse (Level 1 — Webchat, no Python):**  
   Attach `SKILL.md` + `templates/report-brief.md`, upload a ~150-row CSV, and say *"quick run — Weekly"*. Output: obfuscated `Start / Stop / Continue` brief with dataset-inferred context flagged in Section 3 and Section 7 marked `Skipped — live web context unavailable` if live browsing is off.
2. **Post-Campaign / Multi-Batch Audit (Level 2 — Harness):**  
   Run `scripts/prep_listening.py` on your export to strip raw handles, deduplicate on `(author_hash, text_clean, post_id)`, flag `emoji_only` rows, and output a JSON QA summary. Score sentiment via Lane B transformers or chunked API calls, verify 20–30 human spot-checks on sarcasm/irony, and hand the locked `report-brief.md` to `python-pptx`. See [`examples/sample-report-brief.md`](examples/sample-report-brief.md) for a complete rendered example from the 40-row fixture.

---

## 60-Second Smoke Test

Test the optional Level 2 pre-processor locally against the 40-row Indonesian/SEA fixture (`examples/sample-comments-id.csv`, which includes sarcasm, duplicates, `emoji_only`, punctuation-only, giveaway/tag-a-friend chains, reseller/link spam, Malay, and English spillover).

**PowerShell (Windows):**
```powershell
python scripts/prep_listening.py `
  --input examples/sample-comments-id.csv `
  --output out/clean_comments.csv `
  --summary out/qa_summary.json `
  --drop-noise
```

*(Uses Python standard library only—no `pip install` required. Remove `--drop-noise` if you want to audit flagged giveaway/promo rows before excluding them.)*

---

## Key Methodological Rules & Trade-Offs

- **Composite-key deduplication:** Always deduplicate on `(author_hash, text_clean, post_id)`—never on `text` alone, which would erase distinct users leaving identical praise/complaints.
- **`emoji_only` pre-guard:** Tag emoji-only rows *before* language detection so `🔥🔥🔥` or `😭😭😭` aren't misrouted into random languages.
- **Privacy by default:** Obfuscate personal handles (`User_001` or salted `author_hash`) unless the user explicitly opts in with organization-owned compliance responsibility (e.g., UU PDP, GDPR).
- **Observable Advocacy Score (`Optional Proxy`):** Effort-weighted public-behavior signal (`3×` Tier 1 recommendations/defense/UGC, `2×` Tier 2 saves/shares if available, `1×` Tier 3 organic positive, `−2×` drag). **Hard gate:** suppress the numeric score (`N/A — sample too small`) when `n < 30` organic rows; tag **Low Confidence** when `30 ≤ n < 100`.
- **Snapshot caveat:** Public social listening is **never** exhaustive monitoring, excludes dark social (WhatsApp/DM shares) and the silent majority, and **engagement is not a proxy for truth**.
