STATUS 2026-11-07 14:19 MST: MARKED AS A FAILURE. The 'Reading' section below is WITHDRAWN: it treated FL's in-text 'Falcon LLM Canned Response' label as real provenance (it is FL lore; no model other than Gemma 3 12B PT was run), so the 'shared LLM register' explanation has no premise. The numbers in Findings 1–5 remain valid measurements; the origin of the passages and the reason Gemma's top path coincides with their wording are open.

# Gemma 3 12B PT, teacher-forced, on the FL "Signs of Otherness" passages (2026-11-07, Fable)

Model: mlx-community/gemma-3-12b-pt-8bit @ 8baf0492 (14.45 GB, provenance_gemma.json). BOS prepended, as Neuronpedia does.
Items: items.json (92; built by build_items.py from the saved exact post text and the FL corpus crawl). Numbers: results.json,
RESULTS.md (every item), SUMMARY.md (controls + targeted table). Run: 41.7 s. No sampling anywhere.

## Findings

1. **"ripples" (row 09) was not a near-argmax skipped by sampling.** At "washing over me, like": ' waves' 0.528 (rank 1),
   ' a' 0.320, ' gentle' 0.063, ' ripples' 0.030 (rank 4). Fable's earlier "sampling noise" claim was wrong for this token;
   Astra's caution (#921) was right. The L27 lens readout was a genuine mid-layer candidate that the final distribution ranks 4th.
   It is also not elevated by recall: 3% for the source word of a 5,750-hit cliché.

2. **The eight-word fragment is Gemma's default path, not a recall.** After Gemma's own lead-in ("... The non-human
   intelligence"), ' communicated' is 0.52 (rank 1) and "communicated with me through a series of images" has mean log p
   −0.42 (ppl 1.52), every token near-argmax. After the true source lead-in ("... with this non-human intelligence. It"),
   ' communicated' is only 0.106 (rank 4 behind ' shared' 0.37, ' was' 0.20, ' spoke' 0.14). So the phrase that has zero exact
   hits in Dolma 1.7 / RedPajama is nonetheless what this model composes by default in this register.

3. **The FL-specific words carry full surprise.** In the withheld row-09 suffix: ' exchanged' −7.2, ' sounds' −5.0,
   ' ripples' −3.4, ' Through' −3.1 nats. In the 2023-03 true/false list after "lovers can be seen at": ' dusk' 0.025
   (rank 6; ' night' 0.34), and the real next items score ' radioactive' −13.6, ' polystyrene' −8.5, ' voiceless' −13.0,
   ' delightful' −15.3, ' raptures' −12.9 (list ppl 21). A model that had memorised either post would not be this surprised.

4. **Every other match is on the default path.** ' expanded' 0.73 (rank 1) then "interconnectedness of all things" at
   −0.58/−0.02/−0.02/−0.004/−0.27; ' fascinated' 0.39 (rank 1) then "by their presence" at −0.014/−0.09/−0.04; ' positive'
   0.16 (rank 1, with ' way' and ' profound' at 0.125). Source suffixes: ppl 3.21 (r09), 2.05 (r10), 1.77 (r03), 2.32 (r06);
   Gemma's own sampled suffixes: 1.66, 1.20, 1.41; paraphrases: 6.07, 18.3, 6.31.

5. **Register quantified.** FL's own English (next-sentence controls, n = 8 pre-cutoff, 76 post-cutoff) scores mean log p
   −2.21 and −2.50 (ppl ≈ 9–12; Mann-Whitney p = 0.19, descriptive only, date shifts topic). The Falcon-LLM passages sit at
   the 94th–99th percentile of that distribution: LLM-written text is 3–5× more predictable to Gemma than FL's human prose,
   which is why it gets continued "in its own vocabulary".

## Reading

The observation stands: Gemma 3 12B PT continues these passages in their vocabulary, sometimes with their exact phrases,
and words the output does not emit (dusk, ripples) do appear in mid-layer lens readouts. The measured cause is shared
LLM register, not memory of FL: everything that matched is the model's own highest-probability path, and everything that
is specific to the FL text (the list items, "exchanged", "sounds", the source's choice of "ripples") is as surprising to
Gemma as it would be to a model that never saw the post. Document recall is not supported by these probabilities.

Not done here: a reference-model calibration (min-k% ratio against a model known not to contain the post) and the conlang
spans, which remain the sharpest membership test. Quantization is 8-bit MLX, not bf16.
