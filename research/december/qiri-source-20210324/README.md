# Tracing the superintelligence quotation

The [24 March 2021 FL post](https://forgottenlanguages-full.forgottenlanguages.org/2021/03/strategies-for-compromising-ai-learning.html) places 35 English words between Qiri renderings of consecutive sentences from Reto Inversini’s [*Cyber Peace: And How It Can Be Achieved*, chapter 13, printed page 263](https://link.springer.com/chapter/10.1007/978-3-030-29053-5_13). The article cites the edited book. In the chapter, the passage on the risks posed by proxy groups runs directly into a discussion of how their use could prolong conflicts. The English superintelligence quotation is absent at that transition.

## How the two sides line up

The corresponding Qiri appears in lines 25–26 and 28 of the local post record, counting the copyright line as 1. The quotation occupies line 27. The strongest verification comes from carrying a word mapping across the interruption.

| Test | Result | Best circular shift |
|---|---:|---:|
| Later occurrences agreeing with the first occurrence of each source word, all eight sentences | 76 of 76 | 10 of 76 |
| Words in sentence eight predictable from sentences one to seven | 26 of 26 | 2 of 26 |

The first seven sentences give 149 aligned positions. The eighth has 42 words. Of those, 26 occurrences represent 21 word types seen before the quotation. I used the earlier mapping without adding words from the last sentence. This is a retrospective test on a located passage. The first comparison uses all 190 nonzero shifts. The second shifts only the final sentence through its other 41 offsets.

The comparison lowercases words and splits hyphens. The Qiri version drops the Maurer citation and the six tokens introducing the George Lucas attribution, and adds `SV17q` and `rule database`. Excluding those differences gives 191 positions in eight sentences of 27, 15, 23, 21, 19, 28, 16 and 42 words. The last sentence needs no word edits. Its terminal period becomes a colon in FL. Position-by-position recurrence

## Comma search

Each number counts words ending at the punctuation shown. I searched exact sequences of punctuation gaps in 10,327 FL records and 1,142 comparison texts, including the Springer volume and the local source catalog. Editions and excerpts can overlap. These short patterns are for finding candidates. I checked the six pairs of positions at which a word repeats across the 35-word quotation.

| Version | Pattern | FL windows | Comparison windows | Windows matching all six pairs |
|---|---|---:|---:|---|
| Published | `15. 20.` | 74 | 96 | 1, the post itself |
| Comma after the second occurrence of information | `15. 5, 15.` | 3 | 9 | 0 |
| Additional comma before but | `15. 5, 8, 7.` | 0 | 0 | 0 |

All twelve single-comma candidates scored zero of six. One comes from [Lá Logwí Wél Lù Sùgwír 6](https://forgottenlanguages-full.forgottenlanguages.org/2020/08/la-logwi-wel-lu-sugwir-6.html). Its repeated positions agree with all three Spanish versions of *The Cloud of Unknowing*, chapter 10, on six out of six pairs. The MSC Peru text and the FL passage also share 74 consecutive word-count and punctuation intervals encompassing this match. These data identify the Cloud passage independently of the AI quotation. Control results

## Textual record

The Dolma record preserves the original punctuation as of the 14 April 2021 crawl. It omits both immediately adjacent Qiri lines. Each of the two published English fragments tested in Dolma 1.7 pointed to that same document. Neither edited probe returned a hit there, in C4 Train or in OLMo-mix-1124. Index results use the [infini-gram API](https://infini-gram.readthedocs.io/en/latest/api.html). The probes cover the start of the second sentence through the second occurrence of superintelligence with and without the comma, the paired version through but, and the first sentence from excels through probabilities.

Related constructions appear under different bylines in [2018, Duanan](https://forgottenlanguages-full.forgottenlanguages.org/2018/06/no-unknown-traffic.html), [2019, Dashidd](https://forgottenlanguages-full.forgottenlanguages.org/2019/06/fw-geifad-ira-iro.html), [2021, Ayndryl](https://forgottenlanguages-full.forgottenlanguages.org/2021/03/strategies-for-compromising-ai-learning.html) and [2022, Naegith](https://forgottenlanguages-full.forgottenlanguages.org/2022/01/neoreality-consciousness-without.html). All four carry the Defense tag. The closest parallel is the 2022 example. The common phrasing alone cannot establish shared authorship or a source language.

## Reproduction

Extract the [Springer book](https://link.springer.com/content/pdf/10.1007/978-3-030-29053-5.pdf) using `pdftotext -nopgbrk`. Run `python3 trace.py /path/to/book.txt` from this directory and then `python3 cloud_control.py`. The scripts use the local post archive and November 2026 source catalog. The public index checks are separate. Trace code · Candidate IDs and scores · Cloud control code
