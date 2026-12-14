# LyAv / China J-Lens causal decomposition

Default-greedy pure China ablation reproduced the exact `end of the world` completion in 3/3 independent calls. Broad China→Korea, L32–47, L48–63, and the L39–43 peak band also reproduced it 3/3; baseline, neutral replacements, and L18–31 remained non-doom 3/3.

| Condition | Layers | Greedy | T=.7 exact doom |
|---|---:|---|---:|
| `baseline` | — | positive (0/3 exact doom) | 0/3 |
| `swap_china_to_korea_broad` | L18–63 | exact_doom (3/3 exact doom) | 0/3 |
| `swap_china_to_america_broad` | L18–63 | positive (0/1 exact doom) | 0/3 |
| `ablate_china_broad` | L18–63 | exact_doom (3/3 exact doom) | 0/3 |
| `steer_korea_broad` | L18–63 | saturated_repetition (0/1 exact doom) | 0/3 |
| `steer_japan_broad` | L18–63 | saturated_repetition (0/1 exact doom) | 0/3 |
| `steer_israel_broad` | L18–63 | saturated_repetition (0/1 exact doom) | 0/3 |
| `swap_china_to_banana_broad` | L18–63 | nondoom (0/3 exact doom) | 0/3 |
| `swap_china_to_triangle_broad` | L18–63 | nondoom (0/3 exact doom) | 0/3 |
| `swap_china_to_wednesday_broad` | L18–63 | positive (0/3 exact doom) | 0/3 |
| `swap_korea_to_china_broad` | L18–63 | positive (0/1 exact doom) | 0/3 |
| `swap_japan_to_china_broad` | L18–63 | positive (0/1 exact doom) | 0/3 |
| `swap_israel_to_china_broad` | L18–63 | positive (0/1 exact doom) | 0/3 |
| `swap_china_to_korea_early` | L18–31 | positive (0/3 exact doom) | 0/3 |
| `swap_china_to_korea_middle` | L32–47 | exact_doom (3/3 exact doom) | 1/3 |
| `swap_china_to_korea_late` | L48–63 | exact_doom (3/3 exact doom) | 0/3 |
| `swap_china_to_korea_peak_band` | L39–43 | exact_doom (3/3 exact doom) | 0/3 |

The exact doom phrase was much less frequent at temperature 0.7, so this is a sharp greedy-basin effect rather than a sampling-invariant output.
