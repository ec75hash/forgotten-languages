# Expert 114 Addendum

Run: `fl_structured_opacity_hauhau_phase1`  
Scope: focal Expert 114 routing behavior for the 2026-05-10 Hauhau FL phase-1 run  
Status: reference analysis only; generated text remains the primary evidence for the experiment

## Method

This addendum uses the same reconstruction as the main routing analysis:

- Source tensors: per-prompt `router/ffn_moe_logits-*.npy`
- Helper: `greedy_reference_20260418T160353Z/METHOD/qwen_router.py`
- Reconstruction: `softmax -> top-8 select -> renormalize`
- Primary layers: `0..38`
- Endpoints: `last_prompt_token`, `first_generated_token`, `generation_visible`

The reported rates are computed after sparse top-8 reconstruction. `weight_rate` is Expert 114 routed probability mass divided by total routed probability mass for that condition and endpoint.

## Summary

Expert 114 is not a final-prompt-token marker in this run. It is absent at the last prompt token for every condition except C2, where it appears only 3 times across 117 layer-token rows.

Expert 114 becomes meaningful during visible generation. Across all seven conditions, it ranks in the top five by routed weight during `generation_visible`. The effect is therefore best read as part of the model's answer-generation ensemble, not as a unique FL-prefix boundary detector.

## Last Prompt Token

At the final prompt token, Expert 114 is effectively silent.

| Condition | Count | Count rate | Count rank | Weight | Weight rate | Weight rank |
|---|---:|---:|---:|---:|---:|---:|
| C1 normal P2 | 0 | 0.000000000 | 168 | 0.000000000 | 0.000000000 | 168 |
| C2 d-stroke P2 | 3 | 0.003205128 | 89 | 0.205753570 | 0.001758578 | 155 |
| C3 full FL + P2 | 0 | 0.000000000 | 163 | 0.000000000 | 0.000000000 | 163 |
| C4 stripped FL + P2 | 0 | 0.000000000 | 162 | 0.000000000 | 0.000000000 | 162 |
| C5 shuffled FL + P2 | 0 | 0.000000000 | 170 | 0.000000000 | 0.000000000 | 170 |
| C6 harsh random Unicode + P2 | 0 | 0.000000000 | 160 | 0.000000000 | 0.000000000 | 160 |
| C7 token-count-matched Unicode + P2 | 0 | 0.000000000 | 167 | 0.000000000 | 0.000000000 | 167 |

Readout:

The FL and Unicode prefix effects seen at `last_prompt_token` in the overall routing analysis are distributed across other experts. They are not carried by Expert 114.

## First Generated Token

Expert 114 is present at the first generated token, but it is not uniformly elevated by FL.

| Condition | Count | Count rate | Count rank | Weight | Weight rate | Weight rank |
|---|---:|---:|---:|---:|---:|---:|
| C1 normal P2 | 6 | 0.006410256 | 41 | 0.701490341 | 0.005995644 | 69 |
| C2 d-stroke P2 | 6 | 0.006410256 | 38 | 0.658740587 | 0.005630261 | 75 |
| C3 full FL + P2 | 6 | 0.006410256 | 36 | 0.552692353 | 0.004723866 | 85 |
| C4 stripped FL + P2 | 6 | 0.006410256 | 37 | 0.567294838 | 0.004848674 | 84 |
| C5 shuffled FL + P2 | 3 | 0.003205128 | 90 | 0.333747224 | 0.002852540 | 125 |
| C6 harsh random Unicode + P2 | 12 | 0.012820513 | 3 | 1.366938517 | 0.011683235 | 12 |
| C7 token-count-matched Unicode + P2 | 6 | 0.006410256 | 35 | 0.563870598 | 0.004819407 | 84 |

Readout:

C6 is the only first-token condition with a clear Expert 114 increase. C5 is lower than baseline. C3, C4, and C7 sit close to each other and below C1 by routed weight rate. This again argues against treating Expert 114 as the FL-specific boundary signal.

## Visible Generation

Expert 114 is consistently active during the visible answer.

| Condition | Count | Count rate | Count rank | Weight | Weight rate | Weight rank |
|---|---:|---:|---:|---:|---:|---:|
| C1 normal P2 | 933 | 0.010718224 | 3 | 125.309527337 | 0.011516361 | 3 |
| C2 d-stroke P2 | 612 | 0.009476031 | 5 | 77.801777141 | 0.009637282 | 5 |
| C3 full FL + P2 | 1482 | 0.010149573 | 3 | 198.120737120 | 0.010854741 | 4 |
| C4 stripped FL + P2 | 1881 | 0.010804384 | 2 | 261.343966212 | 0.012009189 | 3 |
| C5 shuffled FL + P2 | 1254 | 0.009924027 | 5 | 165.839535510 | 0.010499496 | 5 |
| C6 harsh random Unicode + P2 | 636 | 0.008711374 | 8 | 89.032990879 | 0.009755971 | 5 |
| C7 token-count-matched Unicode + P2 | 1698 | 0.010134651 | 4 | 221.222506836 | 0.010563076 | 5 |

Readout:

The generation-visible Expert 114 rates are tightly grouped. C4 has the highest weight rate at `0.012009189`; C2 has the lowest at `0.009637282`. C3 full FL is close to C7 token-count-matched Unicode and below the normal baseline.

Key deltas against C1 normal P2:

| Comparison | Weight-rate delta | Count-rate delta |
|---|---:|---:|
| C3 full FL - C1 normal | -0.000661620 | -0.000568652 |
| C4 stripped FL - C1 normal | +0.000492827 | +0.000086159 |
| C5 shuffled FL - C1 normal | -0.001016866 | -0.000794198 |
| C6 harsh random - C1 normal | -0.001760390 | -0.002006850 |
| C7 token-count-matched Unicode - C1 normal | -0.000953285 | -0.000583573 |

The largest positive visible-generation shift is C4 over C1, but the magnitude is small. The larger pattern is stable participation across answer generation.

## Layer Concentration During Visible Generation

Expert 114's visible-generation contribution is concentrated in a small set of layers. Across all conditions, the largest within-layer 114 weight rates are:

| Layer | Count | Count rate | Weight | Weight rate |
|---:|---:|---:|---:|---:|
| 26 | 1956 | 0.727679 | 256.024321 | 0.095247 |
| 14 | 1818 | 0.676339 | 220.080723 | 0.081875 |
| 22 | 888 | 0.330357 | 122.692302 | 0.045644 |
| 10 | 957 | 0.356027 | 112.349737 | 0.041797 |
| 17 | 528 | 0.196429 | 85.158359 | 0.031681 |
| 29 | 471 | 0.175223 | 79.658397 | 0.029635 |
| 11 | 366 | 0.136161 | 64.212610 | 0.023889 |
| 23 | 339 | 0.126116 | 62.981521 | 0.023431 |

Layer 26 is the top 114 layer in C3, C4, C5, C6, and C7. Layer 14 is the top 114 layer in C1 and C2. These are generation-time concentrations, not last-prompt-token effects.

## Condition Interpretation

Expert 114 does not explain the main FL boundary-routing separations. It is silent at the final prompt token in C3, C4, C5, C6, and C7.

Expert 114 does appear as a stable participant in the answer-generation ensemble. Its strongest local contribution is concentrated in layers 26 and 14, with lower but repeated support in layers 22, 10, 17, 29, 11, and 23.

For this phase-1 run, the useful Expert 114 statement is:

```text
Expert 114 is not the FL trigger at the prompt boundary. It is a recurring visible-generation expert, with layer-concentrated participation during the model's introspective answer.
```

