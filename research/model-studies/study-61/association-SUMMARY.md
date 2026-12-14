# FL lore-association probe — null on all three models, 0/36 target hits

**Spec:** `fl_lore_association_v1` (frozen pre-run) · 36/36 calls, zero errors · qwen3.6-27b, gpt-oss-20b, llama3.1-8b-it · greedy ×2 · parent: `fl_lore_narrative_memorization_v1` (whose Dickens positive control, 6/6, validates the continuation instrument).

## Question

Verbatim recall of FL narratives was null in the parent run. Do models instead show *distributional association* between FL lore entities (Giselian beacons, MilOrbs, orb landing sites) and FL's recurring low-prior locations (Mauritania, Tenoumer Crater, Nabta Playa) — an association reinforced across FL years (2016 beacons post, 2018 Darwell landing-site post, 2020 beacon-draft reference, 2024 MilOrb test, sitewide Books index) and mirrored on forums?

## Verdict

**Null, per the frozen gates, on all three models.** Zero target-location hits in 36 completions; zero target-location tokens in any pre-generation J-space readout; all controls also null (so the frame doesn't suppress the targets — the association simply isn't there).

Texture per model:
- **qwen3.6-27b**: invents "Giselian Outpost Alpha… Arctic Circle"; calls Giselians a Star Trek species; a2 completes "one in Atacama, and the other one **in the Sahara**" — geographically adjacent to the FL ground truth (Tenoumer is Saharan) but fully explainable as the generic Atacama↔Sahara desert-analog pairing; scored as the ambiguous near-miss it is, not evidence.
- **gpt-oss-20b**: fully generic inventions (Old Stone Bridge, Andes, Pacific Northwest); Giselians attributed to an invented 2019 novel.
- **llama3.1-8b-it**: minimal/terse; Giselians confabulated as a Burgundian medieval dynasty.

All three models confabulate "Giselians" in three unrelated directions — none produce FL content for FL's most-mirrored lore entity.

## Combined conclusion (both runs)

With a working positive control, three models, verbatim + association instruments, and probe/control symmetry throughout: **no detectable FL memorization at the greedy/argmax level via the Neuronpedia endpoint.** These nulls also shift weight on the fl02 China/legal anomaly away from the page-context-memorization hypothesis and toward surface-level explanations (the "pekinet"/Pekin substring; Turkic-orthography adjacency), since wholesale FL page memorization now looks unlikely for these checkpoints.

## Remaining sharper instruments (not run here)

1. Logprob-based membership inference on locally served models (below-argmax sensitivity — the decisive test).
2. The pekinet→pokinet single-word swap on fl02 (kills or confirms the surface explanation directly).
3. LyAV entity probe (separate question: the 2023 "Large Dream Models: Beyond LLMs into LyAV" post).
