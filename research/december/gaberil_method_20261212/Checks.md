# Controls and reproduction

Main findings · Interactive comparison · 150-word explanation

## Scoring and selection

Each word is normalized to NFC, case-folded, and identified by its equality to other words within that text. Letters, attached combining marks and internal apostrophes stay together. Numbers are omitted unless explicitly included in a sensitivity check. Accent removal uses canonical decomposition and drops combining accents. The six counted marks are comma, colon, semicolon, period, question mark and exclamation mark, with Arabic and full-width equivalents standardized. A gap carries the mark or string of marks after the word on its left. The full matcher scores only the 30 internal gaps. The prefix test includes the gap after word 22 except where indicated.

For each window form a set of position pairs where the same word occurs. Form a second set of gap positions and punctuation types. For each set compute twice the intersection size divided by the sum of the two set sizes. Two empty sets contribute zero. The joint score is the arithmetic mean. A unique first choice must beat every other start, using a tolerance of 0.0000000001. Text labels and expected starts play no role in the score.

Words in prose and the viewer count from one. The archive CSV offset, raw token indices, model layers and the offset column in joint_windows.csv count from zero. The interactive comparison uses the same stored word identities as the study. Pasted text uses the browser's Unicode lowercase rules, which can differ from Python case folding on unusual scripts.

### Matched texts

December and April agree at all 101 internal marks plus the ending. In the December → April direction, 13 queries needed both kinds of evidence to find the unique correct answer. At word 177 punctuation alone gives four ties, while repeat pairs alone select 763. Together the score for 177 is 0.643 versus 0.500 for the runner-up. If punctuation types are hidden but gap positions remain, 917 of 919 still match in that direction. A second implementation uses independent text segmentation, random word IDs and permuted candidate order. The minimum winning margin was 0.100. Query lengths · Margins

The 65 eligible sentence starts of the three FL versions of the December donor were also searched against all 906 English starts. Correct unique starts numbered 51 for December, 52 for April and 41 for the longer [Aeon-Aleph](https://forgottenlanguages-full.forgottenlanguages.org/2010/03/aeon-aleph.html). The local longer version cannot be dated from the URL. See the provenance comparison. All directions · Each sentence

For a separate source, [October 2018](https://forgottenlanguages-full.forgottenlanguages.org/2018/10/blog-post_31.html) and [November 2018](https://forgottenlanguages-full.forgottenlanguages.org/2018/11/sarilit.html) track chapter VIII of [*A Wanderer in the Spirit Lands*](https://sacred-texts.com/book/a-wanderer-in-the-spirit-lands/chapter-viii-temptation). Existing word alignments locate corresponding starts. October → November recovered 252 of 254 where all 31 positions still aligned and 309 of 927 where at least one position diverged. A single offset change raised the latter result to 468, but reduced the former to 104 with the larger set of competitors. The reverse direction went from 253 to 100 and from 341 to 490. Extra flexibility entails a loss of specificity. Alignment breakdown · Shift check

### Wider calibration

From 554 existing alignment files, the earlier work yielded 125 distinct posts with multiple anchors. I preferred a raw alignment when available and selected one file per URL. The first 31 FL words of each eligible paragraph competed against the first 37 possible starts in its paired passage and in an unrelated comparison passage. Comparisons used another source family where possible. Spanish controls used a separate passage from the same work. No eight-word sequence was shared between the two candidate spans. The selected archive has substantial representation from *La nube del no-saber* and *Christisis*.

Among 476 paragraphs in 113 posts, the paired passage won on repeat score 440 times, tied 10 and lost 26. An exact repeat pattern occurred 261 times in the paired passages and zero times among decoys. Restricting the test to 48 paragraphs where the earlier study listed no matching anchor left 45 wins. Selected posts · Per paragraph · Breakdown

For the separate word-key test, 31 matched positions build a lookup table that is never updated on the test paragraphs. The attempt rate is the number of known positions divided by the number of words evaluated. Precision counts the correct predictions within those attempts. For each key, a repeated word with conflicting source words is omitted. With accents removed, 407 of 447 attempts agreed in the 27 test paragraphs with no prior matching anchor. Positional rotations of each test paragraph gave 158.5 correct on average over the whole panel, compared with 3,173 at the actual positions. Details

### What the Gaberil patterns tell us

The 31 words contain 23 distinct types. One occurs five times, four occur twice, and 18 occur once. The five occurrences of *hu* contribute 10 of 14 pairs. The repeated pattern in words 20–26 has five distinct words, two equalities and a single comma in the third gap.

A search of 6,834,145 seven-word windows within lines of the local archive found 121 examples with that pattern and punctuation. This collection includes English passages and references. In a separate sample from previously paired FL paragraphs, 32 of 35 examples of the word pattern had complete one-to-one alignments over those seven positions. All 32 had the same pattern in their source. One also matched the specified comma. This is how the 2021 example was selected. In [GSM8K](https://github.com/openai/grade-school-math) the pattern with comma occurred at 39 of 269,752 question starts and 11 of 220,376 solution starts. These are counts of overlapping windows after tokenization. Frame results · Locations

With the exact same repeat frequencies, five returns in the last nine arise in 1,176 of 100,000 random shuffles. Allowing the nine-word span to start anywhere raises this to 17,396. In 304 qualifying math-solution windows the counts were 12 at the end and 120 anywhere, or 5 and 53 across 147 examples taking just the first qualifying window per solution. The position was noticed retrospectively. The cut at the printed omission also limits interpretation. Randomization · Natural controls

A wider search used 3,993,124 windows of 31 words across 76,371 eligible lines in 7,250 documents from 10,327 local FL records. Of 11,494 windows with the same repeat frequencies, 15 had the same counts by segment with artificial cuts at words 12 and 22. None had the identical repeated pairs. Separately, 42 windows had the exact internal punctuation arrangement. They shared at most two of the 14 pairs. These archive tests do not identify a source. Counts · Punctuation matches

**Extending the seven-word match** tests whether it says anything about the surrounding words. Extending from 20–26 to 17–27 adds another required equality, between positions 17 and 27. We kept the same internal punctuation rule. Of 98 eligible full-archive matches, one reproduced the extra equality. A period breaks the agreement. In that [2012 passage](https://forgottenlanguages-full.forgottenlanguages.org/2012/08/wopanaak-laleapeo-ka-lenape-kishelamawa.html) the last word of the alignment starts a new sentence. Both sides of the Clymer match fail on the very first additional word, for different reasons. Window checks · Summary

A separate archive pass removed combining accents from every word. The exact seven-word pattern plus comma rose from 121 to 122 instances. Of 99 now eligible for the wider comparison, none reproduced the full 11-word pattern with punctuation. Across all 3,993,124 starts the 31-word equality pattern was absent with and without accents. These comparisons concern the visibility of the specific configurations, and cannot assess a model's internal representation.

### Published English and sensitivity to edits

The original line-contained comparison gives 37 windows and at most one shared pair. Removing line breaks within uninterrupted passages in the same field gives 99 starts, with zero shared pairs in 92 and one in seven. Including numbers gives 100 starts and the same maximum. Dropping F and the invented name wherever present gives 97 starts of 30 words and still no joint hit. Aligning the variable F in the mathematical reasoning allows a 26-word comparison with zero of 12 pairs shared. In the prompt the overlap is 19 words with zero of three. The prompt and reasoning contain printed omissions, none of which were crossed. Run details · Joint scores · Deletion

The relaxed matcher permits one later stretch to move left or right by one word. It retains the original denominators and awards no credit for skipped positions. Punctuation travels with the preceding word. Only two of 99 windows share both any repeat and any mark under this rule. The best score is 0.253. Of 1,214 disjoint 129-word passages from four unrelated English works, 969 scored at least as high. Each contributed 99 possible starts. With the same 34-word and 125-word split as the printed example, 786 of 984 controls scored at least as high. The separate math sample uses every GSM8K training problem with at least 34 words in the question and at least 125 in the answer, taking the first 34 and 125. It is a small control for search size and breaks, with different topics from the physics example. Same-length checks · Other English samples

### Qwen4 as an independent reader

This reuses previously saved local captures, with no new model calls. [Chi's chart](https://pbs.twimg.com/media/HZJlLWtbYAEtoDs.png?name=orig) motivated the eight existing candidate groups. Within each group take the higher English J-lens log probability per layer, average layers 11–39, average instances for each word, and give all eight words equal weight. Rank the proposed assignment among all 40,320 permutations, best first.

| Readout time | Fragment alone | With preceding English |
|---|---:|---:|
| After the word | 33,740 | 38,008 |
| Before the word | 13,786 | 6,549 |

For the seven groups with literal English examples, those examples ranked 1 of 5,040 before the word and 97 after it. The word-specific ranking is sensitive to time and context. The earlier observation that counting vocabulary appears around the colon in context still stands. These next-token readouts do not give a stable key. All assignments summarized · Timing comparison

## Reproduction on this workstation

The HTML report opens locally in a browser. Its data are embedded, no server is required, and nothing is sent on paste. The viewer displays a few labeled words separately from the numeric inputs to the matching algorithm. All model data used here are preexisting local scores. The raw archive, book texts and Qwen4 captures remain in their original directories.

From the study directory, run the verification and full reconstruction with the existing Python environment.

```sh
../../../qwen4-chat/.venv/bin/python -B run.py --verify
../../../qwen4-chat/.venv/bin/python -B run.py
```

The full run verifies input hashes, rebuilds all tables and the standalone page, then checks the saved browser counts and numerical results. Python 3.12.12, Unicode 15.0.0 and NumPy 2.5.5 were used. Input hashes record the 10,327 post files and 554 earlier alignment files as aggregate hashes, plus the main individual inputs. Source list identifies the selected alignments. Local paths are in core.py, replication.py and run.py. The public math control is cached at `cache/math.jsonl`. If it is absent, restore [the training file](https://raw.githubusercontent.com/openai/grade-school-math/master/grade_school_math/data/train.jsonl) there. The verification checks its SHA-256 before the full run.

Browser checks test controls, numerical examples, custom text, Unicode accents and small screens. Browser counts independently compute all starts, including the prefix and deletion variants, and the saved results are compared to Python. To rerun the browser checks with Playwright CLI, point a fresh isolated session at the loopback preview of `cache/preview/index.html` and use its run-code command with each filename. The preview is byte-identical to the local page. Screenshots include desktop, mobile and the four-row comparison.

The calculations were exploratory. Initial protocol, secondary checks, one-shift rule, hidden suffix, name deletion and key reuse record decisions made at different times. Each has a local digest. Those digests check for later edits and do not establish an independent timestamp. The seven-word frame was chosen after reading the sample. Treat its frequency as descriptive.
