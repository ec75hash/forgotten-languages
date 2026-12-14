# How much can 31 words tell us?

**A short passage can locate its source when the transformation preserves where words repeat.** The first 31 words of four known Aljamia passages each recovered the correct chapter of *La nube del no-saber*. The published Gaberil fragment has no comparable match in the visible English preceding it.

## The test

I took the first 31 words of each chapter in the [2019 Aljamia post](https://forgottenlanguages-full.forgottenlanguages.org/2019/07/41-44.html) from the archived original fields. This matches the length of the [Gaberil excerpt in Figure 25](https://alignment.anthropic.com/2026/pretraining-misalignment/#figure-25). I used the Spanish edition as the search space. These four preselected examples are positive controls from one post with a known source.

For each query, I recorded every pair of positions occupied by the same word. A word appearing five times contributes ten pairs. Each possible 31-word window gets a point for every pair it preserves. An exact match also requires that the window introduce no extra pairs. The search uses neither translations nor letter similarities across scripts. Words are case-folded, with diacritics and internal apostrophes retained. Punctuation and chapter numbers drop out.

| Chapter | Pairs preserved at source | Best score elsewhere excluding exact ties | Exact matches in 34,987 windows |
|---|---:|---:|---:|
| 41 | 16/16 | 7 | 1 |
| 42 | 10/10 | 6 | 1 |
| 43 | 6/6 | 3 | 2 |
| 44 | 7/7 | 4 | 1 |

The chapter 43 heading occurs in the contents and the body. The first 30 words agree and each 31st word is new to its window, so both have the same pattern.

## Gaberil

I searched the transcribed prompt and prior English without crossing line breaks or printed omissions. Of 37 windows, 35 preserved zero of the 14 pairs and two preserved one. Ten of those 14 pairs come from one word, *hu*. The result tests a word-for-word rendering of an uninterrupted visible passage. Paraphrase, changes in word order, grammatical differences and omitted text all fall outside that test.

A separate search of the original text fields of 10,327 local Forgotten Languages records found zero of the fragment's 30 distinct adjacent word pairs. This measures literal phrase overlap. [The linguist’s proposed reading](https://pbs.twimg.com/media/HZJlLWtbYAEtoDs.png?name=orig) suggests a different test. The two occurrences of the frame `hu ___ laxa` could mark plural noun phrases. A continuation with new nouns whose number is known independently would let us test that prediction without choosing new meanings after seeing those nouns.

Reproduction script · Counts and positions · Cloud source index · Separate Qwen4 observations
