# Does the construction survive a change of vocabulary?

12 December 2026 · Research notes

Open the interactive comparison · Method in 150 words · Controls and reproduction

**A specific construction occurs in both Gaberil and a verified FL passage.** An earlier part of the FL article supplies a word key that correctly reads the later construction. The visible English in the Gaberil example supplies no comparable key. The shared pattern also occurs in ordinary math prose.

The distinction matters for the filtering hypothesis. Losing names or accent marks can leave enough information to recover words elsewhere in a document. Moving or dropping words can damage that information. This experiment measures what survives in text. It leaves open how a particular training filter affects a model's ability to produce such constructions. Anthropic [describes filtering categories of documents](https://alignment.anthropic.com/2026/pretraining-misalignment/#discussion-and-recommendations). The absence of accents in this sample gives no way to identify which filters ran.

## A seven-word comparison

Read each row independently. Letters in the first row denote positions that carry the same word within a row.

| Passage | A | X | B | C | A | Y | B |
|---|---|---|---|---|---|---|---|
| [Gaberil, words 20–26](https://alignment.anthropic.com/2026/pretraining-misalignment/fig28.png) | hu | sadixi | laxa, | ro | hu | kobala | laxa |
| [FL, 29 March 2021](https://forgottenlanguages-full.forgottenlanguages.org/2021/03/kez-rol-sos-igbag.html) | ăfjat | ārkdo | jǫyit, | zųkkobe | ăfjat | kūraz | jǫyit |
| [Clymer, *Christisis*, scan page 61](https://iapsop.com/ssoc/1911__clymer___christisis.pdf#page=61) | that | light | is, | what | that | life | is |
| [GSM8K, answer 217](https://github.com/openai/grade-school-math/blob/master/grade_school_math/data/train.jsonl#L217) | the | first | year, | then | the | second | year |

The two middle rows form the known source pair. The construction fixes the outer words of each triplet, changes the middle, and places one word between them. In Gaberil the second filler, *kobala*, has already appeared at word 6. In Clymer, *light* and *life* fill the variable positions. The bottom row shows how the same arrangement can arise with different grammatical roles.

**The test that distinguishes a usable key is prediction in a separate passage.** I took the first 31 words of the FL post, the length available for Gaberil. Their repeated positions alone located one of 31,449 possible starts in the local Clymer extraction, at word 9,391. Punctuation alone found the same unique start. Lining up these words supplied 18 correspondences.

I froze the key. Using only the first 63 words of paragraph four, the matcher independently located its start at English word 9,600. The seven words above come next. The key predicted all seven, including the changing fillers. Across the paragraph it predicted **43 of 75 positions, all 43 correct**, comprising 13 distinct words. No prediction was made at 32 positions. The best of 74 nonzero circular shifts gave seven correct. Removing accents retained the result. The script reads the two raw texts directly. The article and example were identified during exploration, so this is a retrospective check. Exact positions and predictions · Reconstruction

### Where does the resemblance stop?

For this specific 2021 parallel, extending the match one word to the left changes the repeated positions. Extending one word to the right introduces an extra comma in FL. The seven-word match is real and local. Across 121 archive matches with that comma, 98 had enough context to check words 17–27. One also matched the repetition of *na*, but it placed a period before the last word. None matched both features over all 11 positions. Boundary checks · [The one longer partial match](https://forgottenlanguages-full.forgottenlanguages.org/2012/08/wopanaak-laleapeo-ka-lenape-kishelamawa.html)

### Does the word key work beyond this example?

I built a separate key per post using the first 31 words of its earliest eligible paragraph. Each key was applied to later, non-overlapping paragraphs already paired with a source. The test includes only raw alignments with equal word counts and makes no prediction for unknown or ambiguous mappings.

| Existing FL pairs | Positions checked | Predictions | Correct | Precision |
|---|---:|---:|---:|---:|
| 44 posts, 151 later paragraphs | 13,312 | 3,423 | 3,186 | 93.1% |
| Accents removed | 13,312 | 3,487 | 3,173 | 91.0% |
| Accents removed, 2021 example post excluded | 12,898 | 3,348 | 3,035 | 90.7% |
| Accents removed, only paragraphs without an earlier matching anchor | 1,945 | 447 | 407 | 91.1% |

With accents removed the key attempted **26.2%** of positions and recovered **23.8%** of all positions. Giving each predicted word type equal weight within each paragraph gave 90.6% precision. Older work used word patterns to find these sources. These figures calibrate performance on known pairs. They cannot estimate how much of the entire FL archive is readable. Per paragraph · Summary · Selection rule

## What survives deleting names?

I used the [December](https://forgottenlanguages-full.forgottenlanguages.org/2026/12/blog-post_12.html?m=0) and [April](https://forgottenlanguages-full.forgottenlanguages.org/2026/04/blog-post.html) FL versions of one previously matched passage. Their first 67 sentences share a 949-word layout. The matcher uses two lists, pairs of equal word positions and punctuation marks with their positions. It compares every possible 31-word window. A tie earns no credit.

| December query → April reference | Unique correct starts |
|---|---:|
| Repetitions alone | 778 / 919 |
| Punctuation alone | 851 / 919 |
| Both, including after stripping accents | **919 / 919** |
| Both, giving each occurrence of a name a fresh ID and stripping accents | **919 / 919** |
| Both, deleting 15 name tokens in both versions and stripping accents | **903 / 904** |
| Deletion only in December, restricted to windows with shifted positions | **79 / 221** |

The deletion covers Zophas, Shurrin, Varro and Varrowood. The last takes two words in each FL text. All 683 original windows with no name matched uniquely. With names removed on just one side, the other 683 windows still matched. Shared deletion could create new boundaries, so the original name-free windows matter. The 919 windows overlap. The first 30 non-overlapping 31-word windows all matched in both directions. Raw results · Every start

## What can be recovered from Gaberil?

The test uses [Figure 25, left panel, Model 4 base](https://alignment.anthropic.com/2026/pretraining-misalignment/#figure-25). Its asset is named *fig28.png*. The right-hand Mythos 5.2 example is a different problem and contributed no words. Local transcription

The two punctuation marks divide the visible fragment into 12, 10 and 9 words. The excerpt ends at a printed omission. All five recurring words occur once in the final nine positions.

| Word | Positions | Earlier word predicted for a perfect recovery |
|---|---|---|
| hu | 2, 13, 15, 20, 24 | 24 repeats 2 |
| kobala | 6, 25 | 25 repeats 6 |
| laxa | 22, 26 | 26 repeats 22 |
| na | 17, 27 | 27 repeats 17 |
| puko | 3, 29 | 29 repeats 3 |

**I hid the last nine words.** The first 22 words and marks through the comma select a reference passage. An earlier source word predicts a return only if every earlier occurrence mapped to the same query word. In 30 non-overlapping December queries this procedure recovered **52 of 78 true returns**, with 66 predictions. Randomly reassigning the nine answer positions gives 7.8 correct on average. Holdout summary

For Gaberil, four candidate starts tied for first. The procedure abstains on ties. Checking all four individually recovered zero of five. Even with the answers visible, **97 of 99 candidates recover zero, and the other two recover one each**. All 99 candidates

The published English contains just two uninterrupted runs long enough for this comparison, 34 and 125 words. Only four windows contain the mathematical variable F. Across all 99 starts, none preserves both one repeated pair and one punctuation mark in the corresponding gap. Allowing a one-word shift raises the best combined score from 0.200 to 0.253. In 31 unrelated math examples cut to the same lengths, 30 scored higher after the same allowance.

**My reading** is that Gaberil shows structured reuse. A near word-for-word transformation of a continuous passage in the published English fits poorly. A fresh sentence or an omitted source could exhibit the same technique without matching those English windows. The next useful evidence would be a separate passage with independently constrained meanings. Fix the proposed word roles first and score how many later words they predict, including mistakes and abstentions.

More controls, Qwen4 reader results and reproduction
