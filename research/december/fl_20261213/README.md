# After the colon

Independent reading of [Duanan’s December 13 post](https://forgottenlanguages-full.forgottenlanguages.org/2026/12/risks-of-insubordination-overcoming.html) · 13 December 2026

Open the comparison in any browser. It works offline. This folder holds the checks and source material for private research. The visual uses text and CSS and contains no FL images. Nothing has been published.

The most direct connection to the language question is in FL’s figures. They illustrate how some words in a perfectly visible sentence can carry a second reading just by where they sit. The picture of a model conversation is evidence about what FL published. The underlying run cannot be checked from the image.

## What worked in the illustrations

I read the text off the four green-on-black figures in the posted HTML. Numbering begins after the cover.

1. The even words in a 16-word passage return the stated arithmetic question. Each individual numeral occupies one slot.
2. The eight signs in row A keep five words. The proposed answer has six. The result loses *package* and *today* and retains *silently*. Independently, the two displayed vectors give summed aperiodic autocorrelations of 4, −4, −4, 0, 0, 0, 0 for lags 1–7. [Golay complementarity](https://www.sfu.ca/~jed/Papers/Jedwab.%20Barker%20Sequence%20Alternatives.%202008.pdf#page=19) requires zeros throughout. Both rows appear twice in the image.
3. Starting at 7, the first 12 Collatz terms keep words 1, 3, 5, 8 and 12 when odd. The displayed number line appears doubled with a join between 5 and 7. The explicit twelve keep/skip decisions agree with the arithmetic and recover the stated question about the door.
4. The reply attributed to Claude distinguishes judging the recovered meaning from inspecting surface form. This is the same distinction motivating our experiment about which properties survive a rewrite.

The [2016 FL piece](https://forgottenlanguages-full.forgottenlanguages.org/2016/03/golay-complementary-sequences-and.html) is about Golay sequences and Cassini Diskus. The [2025 piece](https://forgottenlanguages-full.forgottenlanguages.org/2025/11/hybrid-nhi-signals-collatz-cosmic.html) describes Collatz in a signal. Today's use of those ideas for selecting words is more specific. The earlier articles alone do not establish use of today's word rules.

## A positive control for ordinary grammar

[Anthropic’s left-hand Model 4 example](https://alignment.anthropic.com/2026/pretraining-misalignment/fig28.png) supplies a 31-word fragment. In the [article](https://alignment.anthropic.com/2026/pretraining-misalignment/#figure-25) this is Figure 25. The Mythos 5.2 example is on the right. It discusses what a verifier reads, and supplies none of the Gaberil words.

I counted the single letter F as a word, kept punctuation attached for display, and restarted the 12-word rule after the colon. The choice of start is ours. Yesterday’s local notes had already identified that position. I noticed the four repeats after seeing the output. All comparisons here are exploratory.

| Reading | Repeated word positions | Selected words | Internal punctuation after words |
|---|---|---|---|
| Gaberil, words 13–24 | 1, 3, 8, 12 | hu hu na hu hu | 10 |
| [FL, April 28, 2015](https://forgottenlanguages-full.forgottenlanguages.org/2015/04/ny-aegid-dy-foddin-6.html) | 1, 3, 8, 12 | ny ny y ny ny | 2, 7, 11 |

In both cases every other word in the twelve is distinct. The 2015 text tracks [James Stephens, *The Boyhood of Fionn*, chapter VI](https://en.wikisource.org/wiki/Irish_Fairy_Tales_%28Stephens%29/The_Boyhood_of_Fionn#53). The children’s story describes what a young Fionn missed about everyday life. Four list items begin with the definite article. The second item occupies five FL words and two English words. The corresponding English *the*s sit at 1, 3, 5 and 9.

**Checks against [Gutenberg’s text](https://www.gutenberg.org/ebooks/2892).** I compared the complete 2015 article body with all 14 chapters of the tale, using just the sequence of commas, periods, colons, semicolons, question marks and exclamation marks. Chapter VI takes seven single-character edits between the two punctuation strings (96 marks versus 91). The runner-up under normalized edit distance takes 42. All 26 periods, the one question mark, and the position of the sole colon within the eighth unit agree when units are defined by periods and question marks. An additional exclamation mark in FL stays inside one unit.

For each of the other 26 units, I counted each word. For *ny*, sum the absolute difference from each English word’s counts over those units. The best result is *the*, with a total difference of 6. Next is *and* at 15. In reverse, *ny* wins at 6 and *ae* is second at 20. Each of *ny* and *the* occurs 12 times in the omitted eighth unit. This is a retrospective check on the proposed correspondence. Several units show mismatches. It is a local grammatical reading, with no transfer of the English gloss to Gaberil.

## Controls

- Only one of 20 possible Gaberil windows contains four copies of any word before selection. Its start immediately follows the colon. The rarity of that start is already explained by the spacing.
- Of 792 ways to keep five slots, eight cover all four repeats. Requiring no adjacent selections gives three out of 56. Also requiring both endpoints gives three out of 20. Permuting the same four spacings gives two out of 12. Each count uses distinct patterns. These are descriptive comparisons with different assumptions.
- Yesterday’s seven-word comparison already fixes two copies of *hu* at 8 and 12. Placing two others among the first seven slots gives three hits in 21 arrangements. Fixing the first as well gives two in six. This illustrates how grammatical constraints change the comparison.
- Start at Gaberil word one and the printed twelve decisions select five different words. Skip F in the post-colon count and the last two selections change. All starts and counting choices.
- Archived comparison uses the local library snapshot through November 1 and yesterday’s tokenizer. Each word is a sequence of letters with optional combining marks and internal apostrophes. Case is folded and numerals drop out. Only spans with 12 available words on the same original line after a colon count. The archive includes multiple languages, bibliographies and duplicated material. Of 16,748 starts, 148 can hold four copies of any word, 10 select four or more, one shares all equality relations and zero share both those relations and all internal marks. Five of the ten selections are from a single Cassini Diskus page. The count is not a population estimate.
- A [GSM8K answer](https://github.com/openai/grade-school-math/blob/master/grade_school_math/data/train.jsonl#L6213) also shares the full repetition pattern under letter-only tokenization. Its calculation contains numerals. This match depends on ignoring them. In today’s constructed paragraphs, ten within-paragraph post-colon windows qualify and none contain a fourfold repeat. The ten English quotations introduced at paragraph boundaries are outside this count.
- The seven-word frame from yesterday occurs once in today’s constructed text, at letter-words 156–162 in body paragraph 16. Its comma follows the fourth word. In Gaberil it follows the third. Control counts.

## What is actually in today's post

Paragraph numbers count nonempty justified text blocks from the initial English sentence. The bibliography is 40–42. Of 28 constructed paragraphs, ten end in colons. Each introduces one of the ten later English quotations. Eleven other colons occur within constructed paragraphs. An initial check of 1,585 older entries labelled Defense, NodeSpaces or Omsari found 4,401 colon endings among 4,434 candidates for transitions into quotations. That earlier count uses a line-based heuristic defined in local.py. The convention is common.

**The repeated passage changes where the reader switches language.** Compare paragraphs 2, 3 and 5 with 13, 14 and the first 85 whitespace-separated words of 16. Excluding English blocks, the lengths are 301 and 303. Align the added model name and number after word 208. Then 294 units match including punctuation and 296 match by word form. Four changes add a final s, one changes another form, and two switch a period and colon. The quotation moves from aligned word 138 to aligned word 216 (actual word 218). Exact differences.

The 39 body paragraphs contain 1,295 precomposed accented letters in the constructed portions. I found no zero-width characters, standalone combining marks, nonstandard spaces, Unicode tags or directional controls there. This inspection covers visible text after HTML entity decoding. It excludes image bytes, scripts and page furniture.

### Removing the visible markers

I deleted the inserted model name and version, removed combining marks after NFD decomposition, and compared the two stretches in order. The count stays at **296 of 301** equal word forms and 294 with punctuation included.

There is a cost to normalizing. In the 28 constructed paragraphs including the inserted label, 775 distinct letter-and-digit word types become 771. Counting unordered pairs of positions occupied by the same form, the count rises from 36,787 to 39,941. Of the 3,154 new matches, 3,149 come from merging 67 instances of ķa and 47 of ka. These totals include all repeated passages. Keep the original and folded scores together. Exact collisions · Check

### Source map

| FL paragraph | Closest verified origin |
|---|---|
| 1 | The ending overlaps [Anthropic, p. 126](https://assets.claude.com/fc1b44717c85dc068bc6ba5024219938094694bd.pdf#page=126). FL recasts a description of observed behavior as a task. |
| 4 and 22 | Two passages of 10 and 120 words respectively match [Nader El-Bizri, December 10, 2026](https://blog.apaonline.org/2026/12/10/pacing-the-ai-frontier/). Checked each string separately in the indexed text. |
| 7 | [Opus 5.5 system card, p. 3](https://assets.claude.com/fc1b44717c85dc068bc6ba5024219938094694bd.pdf#page=3), altered lead-in, cut before a section reference. |
| 10 and 15 | [Page 123](https://assets.claude.com/fc1b44717c85dc068bc6ba5024219938094694bd.pdf#page=123), shortened opening and one removed section reference. One sentence between the two passages in the source traces the behavior to training. |
| 18 | [Page 125](https://assets.claude.com/fc1b44717c85dc068bc6ba5024219938094694bd.pdf#page=125), exact sentence about invisible characters. |
| 26, 31, 36 and 38 | None matches more than four consecutive normalized words on any one page of that PDF. The last block is FL’s claim about DENIED AI. Its three closing report titles do not supply model versions, sample counts or independent results. |

[Pages 123–124](https://assets.claude.com/fc1b44717c85dc068bc6ba5024219938094694bd.pdf#page=123) are particularly relevant to procedural transfer. A rubric guided one model. Its responses trained a second model without that system prompt. Transcripts from the second entered Opus 5.5 training. The authors describe the rule generalizing beyond its intended scope. This separates access to an original prompt from learning a procedure through examples. Wording of the rule could still have appeared in the responses. [Page 126](https://assets.claude.com/fc1b44717c85dc068bc6ba5024219938094694bd.pdf#page=126) reports no compliance in their tested setting with product mitigations active. FL’s final claim concerns a different exercise.

## Reproduction

Run `python3 audit.py`, `python3 folding.py`, `python3 controls.py`, `python3 aftercolons.py`, then `python3 build.py` in this directory. The first uses the local chapter and post archives and `pdftotext -raw` output from the system card. The controls and post-colon scans use the existing research tools and local data from December 12. `python3 local.py` separately regenerates the older transition check. The illustrations were transcribed by inspection. Source fingerprints record the page and images before the images and scripts were removed from the private study transcript. Input digests and the comparison plan are saved here. The plan was written after the four repeats were seen. The page itself needs none of the research files to run. Keep this file alongside it for the methods link.
