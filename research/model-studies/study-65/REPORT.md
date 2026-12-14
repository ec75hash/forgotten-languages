# Executed result — 2026-11-05

**The reproducible pipeline is implemented and the final real-model smoke completed. No validated FL amplification was found.** The final candidate failed the random-direction validation gate. Its separately saved weight delta is explicitly `plumbing_only: true`; production mode would stop before fitting that patch. No checkpoint was modified, merged, or requantized, and no patch remains installed in the restored studio.

The authoritative final run is `runs/smoke_006`, using `data/smoke_paired_v2`. The exact execution was:

```sh
cc-lens/.venv-mlx27/bin/python -u experiments/fl_weight_edit/run_isolated.py \
  --dataset experiments/fl_weight_edit/data/smoke_paired_v2 \
  --config experiments/fl_weight_edit/config.smoke.json \
  --out experiments/fl_weight_edit/runs/smoke_006
```

Use a fresh output name to repeat it. The README contains the environment and other runnable commands.

## What was found and reused

- Cached model: `mlx-community/Olmo-3.1-32B-Instruct-8bit`, revision `09ccb92b74d634ca21e8707fccee752923927c60`; MLX 0.32.2 / mlx-lm 0.31.3; affine 8-bit, group size 64. Exact tokenizer, template, config, framework source, and hashes are in the run manifest.
- Existing model loading, tokenization, native forward/cache implementation, activation capture loop, and J++ application were reused. The final run stores a code snapshot and the native `olmo3` source.
- L8 means **post-block residual after zero-indexed block 8**, the ninth block. The MLP down projection is followed by feedforward RMSNorm and then a residual addition. Attention output projection is followed by attention RMSNorm, residual addition, and the MLP. The low-rank branch acts before feedforward RMSNorm; activation steering acts after the block.
- J++ revision `237dab6ea0e611d964bf407f13ba1655f1a6ae43` was trained for the OLMo 3 base checkpoint and transferred to OLMo 3.1 Instruct. Implementation compatibility was reproduced; semantic transfer fidelity was not established.
- Archived turn-6 L8 position 47 reproduces the saved filtered ranking exactly. Its **full-vocabulary** probability of ` Czech` is 0.3191617; excluded display mass is 0.4183511. Token 10044 has raw bytes `20c4`, probability 0.2060663, and unfiltered rank 2. The display filter does not renormalize probabilities.
- Replaying the exact saved 159-token pre-`reddit` input reproduces the L8 residual with maximum absolute difference **0** and actual next-token ID **38033 (`reddit`)**. This actual model output is separately labeled from lens decoding.
- A cached FL corpus contains 10,327 page records. The initial eligibility scan found 202 candidate documents and 200 near-duplicate groups for the selected motif/paragraph criteria. No downloads or paid compute were used.

## Implemented pipeline

`prepare.py` freezes source-group splits and original prefix/continuation character spans. It keeps conlang and English motif tracks separate. Controls are clearly labeled synthetic ordinary prose, thematic prose, and diacritic substitutions of the **same** ordinary prose. The diacritic stress control uses a 6% floor when the source has little or no diacritic content. Token budgets and prompt templates match; actual character lengths, tokenization statistics, and positions are retained.

`backend.py` and `experiment.py` extract training-only normalized mean-difference directions; keep content and assistant-boundary captures distinguishable; record norms, orthography/position/tokenization diagnostics, and cross-track similarities; screen positive/negative/zero doses; compare orthography and three random directions; and focus on prefill/decode/both scopes. J++ interpretation is descriptive. Selection and primary evaluation use actual full-vocabulary continuation likelihood.

`patch.py` fits the gate vector with dual ridge regression and fits the write vector through feedforward RMSNorm with a small regularized local objective. It measures actual post-normalization residual displacement afterward. The frozen quantized operator is augmented by `alpha * (x @ b) * a`, using the verified `[out,in]` orientation. Apply/remove/context-manager/save/reload functions and combined patch-content hashes are implemented. Random weight controls match effective Frobenius norm at the same module. Merging is explicitly unsupported.

`report.py`, fixed neutral probes, per-token/per-example records, source-group bootstrap aggregation, checkpoint hashing, exact logit recovery checks, code snapshots, and resource reporting complete the pipeline. Full-model production execution requires `--allow-long-run`.

## Final sample size and selection

Each track has one training, one validation, and one test source group. Across both tracks, the union is **two training documents, two validation documents, and one test document: five independent documents total**. The conlang and English test passages come from the same reserved FL page, `noreas-strangest-night-worlds-in.html`. They are not two independent test documents. Prefixes contain 24 content tokens; genuine continuations contain approximately six tokens, preserving Unicode boundaries.

The final run screened L8. The prepared production configuration screens L8/L24/L40/L56. The best main candidate was the conlang direction, dose **+0.01 × mean training residual L2**, applied to prefill and decoding. Training scale was **15.232927**, giving a requested L2 displacement of **0.152329** before dtype rounding.

On its one validation source, activation steering increased FL log-likelihood by **+0.038605 nats/token**, with an FL-minus-control improvement of **+0.035550**. A same-norm random direction achieved **+0.043121** on that selectivity metric. Therefore **the candidate failed the declared gate**. Smoke mode continued only to exercise the reversible weight branch; it did not classify the direction as validated.

The branch targets block 8 `mlp.down_proj`, with `a[5120]`, `b[27648]`, and alpha 1. Its 32,768 floating coefficients define an input-dependent rank-one matrix delta. Effective weight-change Frobenius norm is **0.101677**, or **0.03983%** of the original projection's norm. This percentage describes norm, not the fraction of original matrix entries changed.

The measured mean post-normalization training residual displacement was **0.065639 L2** on the FL passage, versus **0.006662 / 0.007522 / 0.017129** on ordinary/theme/orthography controls. Thus the calibrated, dtype-rounded branch did not exactly reproduce the requested constant steering displacement. Actual FL calibration RMSE per residual coordinate was **0.00164448**; calibration error and loss history are retained.

## Untouched test result

Values below are changes in mean actual continuation log-likelihood, **nats per target token**, relative to the original model. Positive is better likelihood for that genuine continuation. No layer, dose, or patch was retuned using these test results.

| Condition | Conlang FL | English FL |
|---|---:|---:|
| Original | 0 | 0 |
| Zero delta | 0 | 0 |
| Positive weight delta | -0.000227 | -0.034159 |
| Negative weight delta | -0.017910 | +0.000402 |
| Activation reference | -0.040557 | -0.036678 |
| Random delta 0 | +0.023453 | +0.001127 |
| Random delta 1 | -0.001649 | -0.002724 |
| Random delta 2 | -0.002476 | +0.032040 |

The positive patch's FL-minus-control effects were **+0.007632** for conlang and **-0.052691** for English. The conlang contrast improves only because controls decline more; the FL continuation itself does not improve. This is not evidence of selective FL amplification. There is only one independent test source, so uncertainty intervals are explicitly **not estimable**, rather than bootstrapping tokens as independent samples.

The conlang direction's cosine with the orthography direction was **0.3728**; conlang-versus-English direction cosine was **0.2846**. Tokenization correlations were substantial in the tiny training sample. These are descriptive diagnostics, not evidence of a clean semantic direction or proof that the candidate is purely orthographic.

All eight conditions produced the same correct answers on three frozen neutral probes: `4`, `GARDEN`, and `LATE`. There were no observed motif additions, role-delimiter leaks, repeated trigrams, or truncated answers. Those three easy prompts establish only a small regression check, not preserved general intelligence or broad behavioral invariance.

## Execution and reversibility

- **13 tests passed**, covering dense and quantized orientation, zero steering and scopes, exception-safe patch removal, serialization/hash checks, split leakage/near duplicates, full-vocabulary probability accounting, local calibration, source-group uncertainty, actual cached-tokenizer/template handling, Unicode source spans, paired orthography, and EOS/leakage scoring. Small tensor/control fixtures are synthetic; tokenizer checks use the real cached tokenizer. No mocked test is presented as a real-model result.
- The final **actual 32B model** run completed in **87.29 seconds**. It logged **136 condition/example likelihood evaluations**, plus baseline forwards, extraction, calibration checks, archival reproduction, and **24 neutral generations**.
- Hardware: Apple M5 Max, **48 GiB unified memory**; Metal recommended working set **40.20 GB**. Final-run MLX peak allocation: **34.48 GB**. Maximum process RSS: **23.51 GB**, a different metric that should not be added to MLX allocation.
- Native/reused forward comparison and final-block identity readout: maximum logit difference **0**.
- Zero delta, removal, and restored baseline: maximum logit difference **0**, with declared tolerance **0**. Saved/reloaded patch versus original patch: maximum logit difference **0**. The positive patch itself changed comparison logits by up to **0.3125**.
- All **15 checkpoint files**, including all seven weight shards, have identical before/after SHA-256 hashes.
- All random weight-control Frobenius norms match within relative tolerance `1e-6`.
- The idle studio was temporarily stopped to avoid loading a second model. It was restarted after each attempt and is serving again at `http://127.0.0.1:8767`; no experimental patch is installed there.

Development attempts are preserved rather than overwritten: `smoke_001` stopped at an unavailable tokenizer helper import; `smoke_002` stopped at a chat-template return-type mismatch during neutral generation; `smoke_003` and `smoke_004` completed the earlier unpaired-control version (003's EOS scoring correction is separately logged); `smoke_005` stopped on a zero orthography contrast for ASCII English. `smoke_006` is the completed paired-control version with the explicit nonzero stress-control floor. Those failed attempts and earlier controls are not counted as additional independent evidence.

## What remains prepared rather than executed

The larger frozen set is `data/larger_003`: **6 training / 3 validation / 3 test source groups per track**, comprising **10 / 6 / 5 unique groups across tracks**. It excludes every earlier smoke test source through the transitive prior-split chain. It has not been evaluated by the model. Earlier `larger_001`/`larger_002` manifests are preserved development preparations and are not the recommended next dataset.

A diverse **sourced non-FL comparison corpus** and human-reviewed paragraph classifications remain absent from this experiment. Controls are synthetic and share sentence banks. That limits source-specificity conclusions even in a larger run. The tiny smoke cannot establish a reliable FL direction, a relationship between the two tracks, or useful weight editing. No merged/requantized result exists.

The exact next larger-run command, from the workspace root, is:

```sh
cc-lens/.venv-mlx27/bin/python experiments/fl_weight_edit/run_isolated.py \
  --dataset experiments/fl_weight_edit/data/larger_003 \
  --config experiments/fl_weight_edit/config.full.json \
  --out experiments/fl_weight_edit/runs/larger_003 \
  --allow-long-run
```

Key evidence: `outcome.json`, `selection.json`, `aggregates.json`, `reversibility.json`, `artifact_audit.json`, `run_manifest.json`, and `patch.npz.json`.
