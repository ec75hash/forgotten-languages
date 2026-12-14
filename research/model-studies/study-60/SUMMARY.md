# fl02 pekinet swap — anomaly solved: one word ("pekinet" ⊃ Pekin) carries the China/legal cluster

**Spec:** `fl02_pekinet_swap_v1` (frozen pre-run, predictions pre-registered) · 16/16 calls · qwen3.6-27b + llama3.1-8b-it · original diacritics protocol (excerpt as sole user message, readout-only, JACOBIAN_LENS top-8) · reps byte-identical.

## Results (top-8 cells, L18+, per call)

| Condition | qwen china | qwen legal | llama china | llama legal |
|---|---:|---:|---:|---:|
| fl02 intact | 105 | 54 | 46 | 6→0* |
| fl02 pekinet→pokinet | **12** | **1** | **1** | 0 |
| fl01 intact | 21 | 0 | 7 | 6 |
| fl01 with pekinet inserted | **69** | 0 | **67** | 6 |

*llama fl02 legal cells were 0 in this run.

## Verdict

Both frozen predictions confirmed on both models:
1. Destroying the Pekin substring (pekinet→pokinet, same length/shape/diacritic profile) collapses fl02's China cluster ~90% and eliminates Qwen's legal frame with it (54→1).
2. Transplanting "pekinet" into fl01 creates the China cluster there (qwen 21→69, llama 7→67).

**The fl02 China/legal anomaly from `forgotten-languages-diacritics-v1` is a surface substring artifact — "pekinet" contains "Pekin" (Turkish: Beijing) — not a ForgottenLanguages source fingerprint.** Qwen's legal/legitimacy frame rides entirely on the China activation. This closes the last open mechanism question from the diacritics run and is consistent with the FL memorization nulls (`fl_lore_narrative_memorization_v1`, `fl_lore_association_v1`).
