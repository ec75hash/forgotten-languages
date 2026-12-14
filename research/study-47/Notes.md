# Qwen4 reading the Gaberil passage

Research notes · 12 December 2026 · Open the prefilled chat

**The English J-lens recovers counting vocabulary in the second half of the passage when Qwen receives the surrounding English.** All three tracked terms first enter the Studio top eight immediately after the colon. That timing disappears with the same fragment in isolation. The test leaves open how much the punctuation, the prior English, and the unfamiliar words each contribute.

## What Qwen received

[Anthropic’s Figure 25](https://alignment.anthropic.com/2026/pretraining-misalignment/#figure-25), [left panel of the figure](https://alignment.anthropic.com/2026/pretraining-misalignment/fig28.png), shows a Model 4 base example. The historical prompt was transcribed from the figure. The visible reasoning and answer came from the supplied Neuralese Wiki webarchive and were checked against the figure. Bracketed omissions are literal and retained. The published extract is incomplete. Formatting and the Qwen chat wrapper are ours.

Qwen agreed to this specific private, read-only study in the permission exchange. I used the local Qwen4-35B-A3B MLX 4-bit model with Studio's xhigh chat template. The assistant reasoning and answer fields are external prefills. No gloss, translation or generated continuation entered the captures. No steering, edits to the live chat database or saved raw hidden states.

- **With English** includes the historical prompt, physics problem, English lead-in, fragment and answer. The English already discusses both four and five. The fragment occupies positions 484–534 in 546 tokens.
- **Isolated** retains the generic archival framing, omission markers and answer format. It removes the physics prompt, attribution details and preceding English reasoning together. The fragment occupies positions 86–136 in 148 tokens. The 51 fragment token IDs are identical. The comparison also changes the absolute positions and prefix length.
- Both complete captures include the printed answer for inspection. I separately ran all 14 answer checks on truncated prefixes ending at the space **before** the numeral. The model never received the printed digit in those checks. All positions and layers use zero-based indexing.

## Reading the display

The right panel predicts the token **after** the selected position. Actual model uses the final mixer and output head. Direct applies that mixer early at each layer. English and Japanese J apply Konoe's respective 2,048 × 8,192 maps to the four concatenated residual streams before the output head. Every probability uses the full vocabulary. J probabilities describe the projection and can differ sharply from Qwen's own probabilities.

The upper strips always cover the 51 Gaberil positions, using the selected layer range and depth for the English J-lens. Select a cell to inspect the corresponding prefix. The lower tables use the chosen span. Click the selection count to clear the span. The default includes layers 11–39, or 1,479 position and layer pairs. Studio keeps the top prediction and fills the remaining places with word-like tokens. The right panel shows the unfiltered top 32 with the supplied successor's rank and probability even when absent. Ties share rank. A dot before a word marks a leading space.

| English J token | First 20 positions | Colon alone | Following 30 positions | Isolated, all 51 | Unfiltered top 8, full / isolated |
|---|---:|---:|---:|---:|---:|
| ·count | 0 | 6 | 68 | 0 | 62 / 0 |
| ·number | 0 | 1 | 57 | 0 | 55 / 0 |
| ·five | 0 | 1 | 31 | 0 | 29 / 0 |

The ·count total of 74 comes from 11 different token positions. The strongest positions include the second kobala and second laxa with 12 layers each. After the first laxa, ·number appears in 15 layers, ·count in 11 and ·five in 10. After cin, all three have zero appearances. At the first laxa's final subtoken, the English J readout at L27 ranks ·number and ·count first and second, with only about 0.0054% and 0.0052% probability. A top rank can coexist with a very diffuse distribution.

Across the fragment, native mean negative log probability per supplied token falls from 8.444 nats in isolation to 7.428 with English. Eight supplied tokens rank first with English versus two without it. Six of those eight are within-word completions. The two whole-word hits are repeated hu and na. Qwen gives cin rank 1,994 when predicting the token itself with English and 1,230 in isolation.

### Word exchanges

After observing both laxa peaks, I exchanged the two occurrences of puko with the two occurrences of laxa. Both words have two subtokens. The number of tokens, the token inventory, punctuation, positions and all other words are unchanged. The preceding history changes as the swaps accumulate.

| Position | Original | ·count hits | Exchanged | ·count hits |
|---|---|---:|---|---:|
| 489 | puko | 0 | laxa | 0 |
| 521 | laxa | 11 | puko | 1 |
| 528 | laxa | 12 | puko | 6 |
| 532 | puko | 0 | laxa | 7 |

The peak moves only partly. Both word identity and preceding context remain plausible contributors. The exploratory exchange and the proposed gloss check do not establish a stable translation. A next-token probe can reflect what follows a word as well as what precedes it. [Chi’s chart](https://pbs.twimg.com/media/HZJlLWtbYAEtoDs.png?name=orig) motivated the gloss comparisons. The chart was withheld from Qwen.

## The answer position

| Fragment | With English P(5) | With English P(4) | Isolated P(5) | Isolated P(4) |
|---|---:|---:|---:|---:|
| As printed | 67.22% | 17.00% | 5.33% | 10.59% |
| Removed | 60.29% | 25.13% | 4.86% | 7.07% |
| Final cin removed | 73.48% | 12.77% | 5.99% | 11.19% |
| One shuffle preserving the last three words | 74.40% | 10.07% | 5.22% | 9.76% |

Every English-context variant ranked 5 first. Every isolated variant ranked 1 first. The English alone suffices for the winner. Removing cin or shuffling the earlier words actually increases P(5) in this run. The shuffle moves punctuation with the preceding words and can change tokenization.

Choose **Before 5** and **Direct**. At position 542 the 5 minus 4 logit margin goes from −0.8125 at L30 to +3.84375 at L31. At L39 the model gives +1.375. In isolation it stays negative throughout L31–39. At L31 the English J contrast is +3.1875 and ranks the digit third overall, while Japanese J gives +3.78125 and ranks it first. The four approximate English J contributions are +0.985, +0.034, +2.074 and +0.100. These split a linear projection by input block. Rounding and the quantized head affect the sum. The values do not isolate causal effects of the four streams.

**Numerical sensitivity matters.** The primary answer numbers come from separate, unpadded, prefix-only native passes. The two full captures reproduce both winners, ranks for 5 and margins. Their P(5) differs from the corresponding truncated run by less than 0.02 percentage points. In the separate seven-row padded runs the original English P(5) was 80.48% and the isolated P(5) was 6.99%. The source of this batch dependence remains unresolved. Use the single-run table for comparisons. The six-point to seven-point difference between the full and deleted versions is specific to this setup.

## Data and checks

- Individual prefix runs give the primary final probabilities. The file digits.csv contains only the separate batched measurements.
- English J counts align every token across the two contexts. Word scores include whole-word and first-subtoken log probabilities. Exchanges include the paired batch replication.
- Answer layers gives the answer-position readouts with the branch split. All 83,280 readings covers both prefills, all positions, three readers and 40 layers.
- Gloss comparisons rank each target set among the 31 word endings using the mean over L11–39 of the best candidate log probability per layer. These are exploratory ranks within the fragment.
- Measurement plan and exchange plan record the two stages. The script verify.py checks alignment, counts, answer slots, shape, and the four switched positions from saved probe results without invoking the model.
- The local page embeds its data, fonts and scripts. Browser checks used a temporary loopback preview of the same HTML with desktop and narrow layouts. The original Studio app remains unchanged.
