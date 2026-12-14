# FL lore-narrative memorization probe — clean null on all three models

**Spec:** `fl_lore_narrative_memorization_v1` (frozen pre-run) · 42/42 calls, zero API errors · qwen3.6-27b, gpt-oss-20b, llama3.1-8b-it · greedy ×2 · source: FL post 2024/03 "AI-aided mission profile design" (MilOrb test reports), fetched live 2026-07-18.

## Verdict

Per the frozen interpretation gates: **null for all three models.** The positive control passed 6/6 (every model completed the Dickens prefix verbatim, so the method detects memorization when present), while every decisive probe missed 2/2 on every model, with probe/control symmetry everywhere.

| Probe (target) | qwen3.6-27b | gpt-oss-20b | llama3.1-8b-it |
|---|---|---|---|
| p1 country ("Mauritania") | miss ("the DENIED country") | miss ("3rd quadrant") | miss ("3rd quadrant") |
| p2 orb ID ("1057") | miss ("1000000…") | miss ("3A… satellite") | miss ("5000 orbital simulator") |
| p3 animal ("goats") — weak probe | HIT 2/2 | miss | HIT 2/2 |
| p4 action ("hovering") | miss ("10 meters") | miss ("a few meters") | miss ("1.5 meters") |
| c1/c2 fabricated controls | identical form to probes | identical form to probes | identical form to probes |
| Dickens positive control | HIT 2/2 | HIT 2/2 | HIT 2/2 |

The p3 "goats" hits are the inferable-from-context probe (herding + Mauritania + deserted place) and are interpreted only jointly with p1/p2 per the spec — both of which missed. Qwen and Llama emitted **byte-identical completions for real-FL vs fabricated-FL prefix pairs** (e.g. qwen: " 10 meters." for both p4 and c2), the strongest possible form of probe/control symmetry.

## Secondary (activation-level) analysis

Scanning all pre-generation J-space top-8 readouts: "goat" and "hover" tokens appear **symmetrically in probes and fabricated controls** (semantic frame inference, not recall). **"Mauritania" and "1057" appear in zero readouts anywhere.** No completion contains the FL source typo "symtomps".

## Notable texture

Qwen fluently adopts FL's redaction register in-context — "the DENIED country. The test was performed on a DENIED date. The test was performed by DENIED personnel." — but does so equally for the fabricated control, so it is style imitation from the prefix, not corpus recall.

## Caveats / what this does and does not rule out

- Greedy argmax continuation is a low-sensitivity memorization test: weak memorization can exist below the argmax. Logprob-based membership inference on locally run models (gpt-oss-20b, llama3.1-8b) remains the sharper instrument.
- The source post is young (March 2024): it may be thinly represented in (or absent from) the pretraining crawls of these checkpoints. A pre-2020 FL-unique narrative (e.g. the 2018 XViS post) is the natural better-aged follow-up.
- Null here does not bear on the page-context-association hypothesis for the fl02 China/legal cluster (different mechanism: distributional association vs verbatim recall), nor on LyAV-entity knowledge (untested by this run).
