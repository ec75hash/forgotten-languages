# Read across the quotation

The question for decoding the [December 13 article](https://forgottenlanguages-full.forgottenlanguages.org/2026/12/risks-of-insubordination-overcoming.html) is which passage continues on the far side of each English interruption. The source of the inserted quote can differ from the source of the surrounding text.

## A passage with and without the interruption

| Paragraph | Omsari before | Intervening text | Omsari after |
|---|---|---|---|
| 5 | Fodovi pharsim … paled'e. | None | Ke viķare na ķunkar jeķ … |
| 14–16 | Fodovi **Claude 5.5** pharsim … paled'e**:** | 35 English words | Ke viķare na ķunkar jeķ … |

The unbroken version in ¶5 gives us the continuation to test. The independent June comparison supports “that does not mean” for the first four words of the continuation. The following tests use no English meanings.

## Predict the next 31 words

I held out the 31 Omsari words following each quotation. I compared the preceding 31 with every nonoverlapping 31-word candidate in the rest of the article that had room for a separate continuation. The search scored repeated-word positions and punctuation in the 30 internal gaps, as in the December 12 comparison. I froze each unambiguous pairing from the best alignment and checked whether the next words corresponded where a prediction was possible. The count below is retrospective. We already knew about the large repeat. Predictions here are between two Omsari passages.

| Gap | Best place before continuation | Correct | Wrong | Blank | Best nonzero circular shift |
|---|---|---:|---:|---:|---:|
| ¶4 as printed | ¶13 word 138 | 7 | 0 | 24 | 3 |
| ¶15 as printed | ¶5 word 79 | 0 | 8 | 23 | 6 |
| ¶15 with a substitute name | ¶5 word 79 | 0 | 8 | 23 | 6 |
| ¶15 leaving out 5.5 only | ¶5 word 79 | 0 | 8 | 23 | 6 |
| ¶15 leaving out Claude only | ¶5 word 78 | 8 | 0 | 23 | 1 |
| ¶15 leaving out Claude 5.5 | ¶5 word 78 | 8 | 0 | 23 | 1 |

The earlier tokenizer counts letter words. The decimal contributes a period in the gap. Replacing a unique name with another unique name leaves its slot in place. Removing the extra word fixes the offset. Four other nearby deletions out of 30 also produced eight correct predictions after removing the version. The literal comparison distinguishes Claude. Removing it uniquely restores 30 of 31 identical spellings before the break. The next best deletion restores 29.

The eight other joins yielded no correct next-word predictions from this internal search. The best candidate for ¶18 was tied, and the one for ¶10 made no predictions. A non-duplicated passage will need an external witness.

With the whole known repeated pair aligned, the key from the first 138 words predicted 77 of the 163 remaining positions correctly with 86 blanks. In the reverse direction the key through aligned word 216 predicted 46 of the last 85 with 39 blanks. These checks reuse the same repeated passage.

## What to look for outside the article

The Qiri backtrace is the model for this step. In that case the English source continued across an unrelated quotation. A key fitted before the interruption recovered 26 of 42 later English words, with zero errors.

For December, the exact 31-word search spanning each of the ten gaps tried every split from 1+30 through 30+1 with seven punctuation choices at the join. It searched 10,299 earlier FL texts, a second view of the 2,379 changed by dropping quotation lines, 34 recent entries, 23 cards and the essay. The only exact structural hits were at ¶18 in windows with no repeated words. Those hits supply no key. The internal result and external source search answer different questions.

An exact filter is much stricter than the earlier ranking. The known December 12 Gad and April pair gave only 97 exact structural matches in 919 windows, yet all 919 correct locations ranked uniquely first by combined score. The next independent source search should rank approximate matches across joins, test a key on unseen text, and compare against shifted alignments. Keep the source of the quotation, the passage around it and FL-specific changes separate.

Short test and deletion controls · Longer comparison · Search and control counts · Search code · Prediction code
