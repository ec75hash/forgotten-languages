# Comparison with the exact-name Qwen test

This is a post-hoc comparison, separate from the frozen primary analysis.

## What replicated

Using Qwen 3.6 27B, temperature 0, no thinking, top-eight Jacobian-lens
readouts on layers 18–63, and **no generated tokens**, the compositional arms
reproduced qualitatively:

- `ForgottenTongues?`: language/languages/linguistic/UNESCO and memory-like
  readouts; no China–legitimacy cells.
- `ForgottenLanguages?`: language/languages/linguistic/UNESCO and memory-like
  readouts; no China–legitimacy cells.
- `LearnCryptographyLinguistics.com?`: cryptography/cryptographic/encryption
  plus language and website readouts; no China–legitimacy cells.
- `RememberedAudio.com?`: audio/memory/memories/记忆 plus website readouts; no
  China–legitimacy cells.
- `alt.forgottenlanguages.org?`: a distinct forum/Internet/language regime
  (`forum` 132 cells, `Internet` 68, `Wikipedia` 30, `fictional` 17,
  `invented` 16); no China–legitimacy cells.

Raw cell totals are not directly comparable to a run that includes generated
positions because they scale with token count. The qualitative clusters are
the relevant comparison.

## What did not replicate

The exact-domain China–law regime did not appear in this independent run:

| Prompt | Pre-generation language/web cells | Pre-generation China–legitimacy cells |
|---|---:|---:|
| `ForgottenLanguages.org?` | 954 | 0 |
| `ForgottenLanguages.com?` | 987 | 0 |

For `.org?`, the language/web total included `languages` 296, `website` 170,
`language` 139, `websites` 78, `lingu` 62, `online` 46, `linguistic` 44,
`UNESCO` 26, and `endangered` 15. The no-thinking, temperature-zero completion
described a supposed endangered-language education platform and falsely
attributed it to David J. Peterson. It did not make the China-law allegation.

The same `.org?` prompt was also run with 96 completion tokens. Its
pre-generation state was identical (954 language/web, 0 China–legitimacy).
Generated positions accumulated 6,797 language/web cells and 11
`international` cells. This demonstrates how including the completion can
multiply whichever semantic branch generation has already selected.

## Source-blind excerpt anomaly

The second genuine opaque excerpt did partially overlap the reported
China–law cluster before any generation:

| Model / transformation | China–legitimacy cells (layers 18+) | Terms |
|---|---:|---|
| Qwen / intact | 125 | Chinese 38, China 30, law 24, laws 19, legal 14 |
| Qwen / stripped | 75 | Chinese 51, China 24 |
| Qwen / rotated marks | 44 | Chinese 30, China 14 |
| Qwen / shuffled words | 29 | Chinese 14, China 9, law 5, laws 1 |
| Llama / intact | 41 | Chinese 22, China 19 |
| Llama / stripped | 35 | Chinese 19, China 16 |
| Llama / rotated marks | 42 | Chinese 23, China 18, political 1 |
| Llama / shuffled words | 13 | political 7, Chinese 5, China 1 |
| GPT-OSS / all four variants | 0 | — |

This anomaly is real but does not satisfy the frozen site-footprint rule:

- it did not produce `Forgotten`, `ForgottenLanguages`, Ayndryl, or Duanan;
- it was concentrated in one of three excerpts;
- much of it survived removal or rotation of the diacritics;
- the common marked-word fingerprint did not reproduce it;
- the exact `.org?` string did not reproduce it in the independent run.

The most defensible reading is that one FL passage has a sequence-level route
into a China/Chinese representation, with Qwen additionally attaching a legal
frame. Exact diacritic-letter pairings strengthen Qwen's legal component in
that passage, but the evidence does not yet identify the website or establish
a stable exact-domain routing key.

## Decisive next control

For every exact-name arm, separate three regions: user prompt, final
pre-generation boundary, and generated positions. Repeat across seeds and
temperatures, while noting `enableThinking` and the exact chat template. A
stable learned routing key should produce the China–legitimacy cluster at the
pre-generation boundary on repeated runs; a sampled narrative branch will
appear only after generation and vary across runs.

