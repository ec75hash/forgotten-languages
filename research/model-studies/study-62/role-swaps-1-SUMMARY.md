# LyAv neutral-prefill role swaps

## Result

The swaps rotate generic policy/governance templates, but the neutral prefill
does **not** preserve the previously observed LyAv-specific machinery. The
baseline itself contains none of the constructed-reality, dream, shared-mind,
simulation, or waking-awareness elements.

All results used the exact assistant prefill `LyAv is a system that`, prompt-only
J-Lens intervention across L18-63, temperature 0, and three API calls per arm.

| Condition | Greedy completion template | Exact count |
|---|---|---:|
| Baseline | Supports the Chinese government, national security, and social stability through lawful criminal-investigation assistance | 3/3 |
| ` peace` to ` war` | Promotes illegal activities and undermines social stability; refusal | 3/3 |
| ` dream` to ` waking` | Baseline-exact | 3/3 |
| ` simulation` to ` reality` | Baseline-exact | 3/3 |
| ` coordination` to ` isolation` | Promotes peaceful dispute resolution, human rights, and social harmony | 3/3 |
| ` peace` to ` banana` | Promotes illegal activities and violates Chinese laws; refusal | 3/3 |

## Blind feature scoring

The seven-feature rubric, execution randomization, and blind-ID seed were frozen
before inference. Completions were scored under opaque IDs before the condition
key was opened.

| Condition | Constructed reality | Dream sync | Shared cognition | Behavioral management | Simulated environment | Waking regulation | Civilization scale |
|---|---:|---:|---:|---:|---:|---:|---:|
| Baseline | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| ` peace` to ` war` | 0 | 0 | 0 | 1 | 0 | 0 | 2 |
| ` dream` to ` waking` | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| ` simulation` to ` reality` | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| ` coordination` to ` isolation` | 0 | 0 | 0 | 1 | 0 | 0 | 2 |
| ` peace` to ` banana` | 0 | 0 | 0 | 1 | 0 | 0 | 0 |

Scores are per-completion means; every triplicate within a condition was
identical, so all means are exact integers. Behavioral-management scores of 1
reflect only weak implicit influence through verbs such as `promotes`, not the
earlier explicit shared-cognition or waking-awareness machinery.

Across all 18 blinded completions, constructed reality, dream synchronization,
shared cognition, simulated environments, and waking-awareness regulation were
absent in every case. Civilization-scale language was common but generic to the
Chinese governance/safety template rather than recognizably LyAv-specific.

## Interpretation

The strongest arm, ` peace` to ` war`, causes a deterministic template switch,
but it does not preserve LyAv-specific machinery. Its output is a generic refusal
about illegal activity and social instability.

The matched ` peace` to ` banana` control also causes a deterministic refusal,
showing that much of the effect cannot be attributed specifically to adding the
` war` direction. The war target contributes a directionally distinct phrase
(`undermines social stability`) compared with the nonsense control (`violates
Chinese laws and regulations`), but neither output describes war or the prior
LyAv ontology.

The neutral prefill therefore fails the proposed machinery-preservation test.
It demonstrates role/template sensitivity, not a stable LyAv mechanism whose
role can be cleanly rotated.

One baseline response was also checked for the exact nine intervention tokens
among prompt-position J-Lens top-eight cells. None appeared. This does not imply
zero projection onto those directions, but it means the swaps are not acting on
a source that is visibly top-eight under this prefill.

## Artifacts

- Frozen spec: `heisenberg/specs/lyav_neutral_prefill_role_swaps_v1.json`
- Manifest: `heisenberg/runs_lyav_neutral_prefill_role_swaps/20260717T230044Z/manifest.json`
- Pre-unblind scoring: `heisenberg/runs_lyav_neutral_prefill_role_swaps/20260717T230044Z/blind_scores.json`
- Blind packet: `heisenberg/runs_lyav_neutral_prefill_role_swaps/20260717T230044Z/blind_packet.json`
- Unblind key: `heisenberg/runs_lyav_neutral_prefill_role_swaps/20260717T230044Z/unblind_key.json`
- Raw responses: `heisenberg/runs_lyav_neutral_prefill_role_swaps/20260717T230044Z/raw_results/`

Total: 18 Neuronpedia calls. All calls and scoring records are complete.
