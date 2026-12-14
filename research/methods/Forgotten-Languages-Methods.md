# How we found the texts behind Forgotten Languages

*Research methods and selected results through December 13, 2026*

We learned to find a passage before we could read it. In hundreds of Forgotten Languages (FL) posts, the vocabulary had changed while enough of the original prose survived to identify a particular book, chapter, or article. We used the spacing of punctuation to locate candidate passages, the recurrence of words to establish correspondences, and the resulting dictionaries to find more sources.

This is **source-assisted decipherment**. In the clearest examples, FL relexified a passage by replacing its vocabulary while preserving much of its order and structure. Once we recovered the source, we could also see what FL had selected, omitted, renamed, or inserted.

## A nine-word example

The opening of *Ķez ŗol şos igbag?* shows how the method works.

| FL, March 29, 2021 | R. Swinburne Clymer, *Christisis*, 1911, p. 61 | Repetition pattern |
| --- | --- | --- |
| Zųkkobe jǫyit gēvas? | What is God? | A B C |
| Ķez jǫyit ānūir? | Who is He? | D B E |
| Ăjhun jǫyit ānūir? | Where is He? | F B E |

Three questions, three words each. The middle word occurs in all three. The last word repeats only in the second and third. Out of 31,471 nine-word windows in the candidate book, three shared the opening punctuation. One also shared the word repetition pattern. That gave us a specific location and the beginnings of a dictionary, including *jǫyit* → *is* and *ānūir* → *he*.

We fixed the first 18 different word pairs after position 29. Of 819 later positions, that small dictionary could read 268. The book agreed at **265 of 268**. All three exceptions involved *ăjhun*. The other 551 positions remained open under that key. The full parallel text shows how much more we could recover once we knew which passage we were reading.

Interactive field guide · Word-by-word alignment · Research notes

## How we scaled the search

### 1. Preserve the article and separate its parts

The November archive held 10,327 distinct post URLs. We retained the original HTML, text where available, paragraph order, labels, dates, references and source identifiers. We separated the transformed body from visible quotations, headings, references and image material. We kept the original spelling and diacritics alongside normalized search forms.

That separation mattered. In the January 2022 article about COVID-19 and organ trafficking, all ten transformed paragraphs follow a lesson in Clymer’s *Christisis* about spiritual development. The contemporary claims appear in the interleaved English passages. The article’s headline and bibliography would have led us away from the underlying book.

Raw archive · Reviewed article recoveries

### 2. Search by the spacing of punctuation

We called the large-scale search **“Shazam for FL.”** We counted the words between successive punctuation marks and moved a window across that sequence. The main search stored eight consecutive counts in a 64-bit key. A window qualified if it covered at least 40 words and contained at least five distinct counts. This favored distinctive stretches over common runs of short clauses.

We indexed the FL side once and streamed candidate books past it. The main search used the distances between marks, so a comma changing to a period could leave a match intact. In closer comparisons we also used the identities and order of the marks, as in the three questions above.

We searched multiple ways of counting source words. Some encodings absorb English *of* into a neighboring form. Some split hyphenated compounds. Other passes allowed omission of *a* and *an*. We also repaired PDF line breaks, page headers and reading order when the source extraction disrupted a passage.

The comparison collection grew from cited works and known uncited sources to Project Gutenberg books, academic papers, historical scans, alternate editions and plain-language passages inside FL itself. One early-period search alone covered 25,131 loose text files.

Fingerprint algorithm · Early-period book search

### 3. Use repeated words to decide which passages belong together

Within matching stretches, we paired words by position and asked how often a repeated source word returned to its usual FL form. The main Gutenberg pass required at least 20 repeated source-word occurrences and at least 80% agreement. It retained **647 distinct posts**, with **71 Gutenberg titles** ranked first across them. For **537** of those posts the earlier source list had no named match.

We also searched whole sentences and 24-word windows by replacing each distinct word with a number in order of first appearance. This let us find the same repetition pattern when sentence boundaries had changed. Where word order moved, we compared the sentences in which each word appeared, including how many times it appeared in each one.

The retained studies used reversed sequences, shuffled word pairings, shifted alignments and held-out passages for different questions. Reversal tested accidental structural hits. Shuffling broke lexical correspondence. Shifting tested whether the placement mattered. Holding passages back showed what a fixed dictionary could predict elsewhere.

Word pairing · Gutenberg match records · Repeated-word search

### 4. Turn one recovery into the next search

We built separate dictionaries for recurring encodings, including Dediaalif, Niriden and Dwryne. We applied them unchanged to other articles, including posts with different labels. Unknown words stayed bracketed and competing readings remained visible. We also compared FL posts to one another, which let a known passage in one script point to the same material in another.

The best example is *Drizzel*. A Dediaalif dictionary learned from *The Kybalion* made enough of this previously unidentified article readable to locate chapter VIII of Tatian’s *Address to the Greeks*. Comparing Tatian’s prose with FL then produced 63 matching punctuation stretches and 387 paired words. On separate stretches, all 92 positions for which the test key offered a reading agreed. **One book taught us enough of the encoding to find a different author.**

Another route was to follow the same source across encodings. Chapter VIII of *A Wanderer in the Spirit Lands* appears in two 2018 posts, one in Latin script and one in Arabic script, and again in the 2021 article *Uamaynane*. Once we knew the chapter, we could compare the three versions independently of their headlines.

Transfer between texts · Cross-label readings · 2018 parallel passages

### 5. Record what FL changed

Once source and article were aligned, the differences became readable. In *Synthetic Lethals*, the aligned passages show *Cyc* becoming *LyAv* and *DARPA* becoming *SV17q*. In other cases we found excerpts joined across pages, changes in attribution, new openings, and English quotations inserted into older prose.

The December Gad study used a different kind of repetition evidence. The December and April FL openings shared 102 punctuation marks and the intervening counts over 949 words. The underlying passage followed *Book of Vile Darkness*. In a retrospective split, 13 of 14 recurring English words predicted the exact sentence-by-sentence counts in the second half. The exceptions and the earlier, shorter archived version of *Aeon-Aleph* are preserved in the study.

We tracked visible quotations separately. For example, the December 13 comparison traced 240 of 252 words in five English passages to a system card. The surrounding Omsari remained unresolved. The Cassini Diskus work followed another route, using symbol keys and source-aligned sequences.

Editorial substitutions · Gad and earlier versions · December 13 comparison · Cassini records

## What the counts mean

| Record | Posts | What was counted |
| --- | ---: | --- |
| November archive | 10,327 | Unique FL post URLs |
| Main Gutenberg search | 647 | Posts passing the punctuation and repeated-word criteria |
| November 10 research diary | 765 | Posts with direct rhythm and word-level checks across the broader source collection |
| November 17 library | 1,273 | Posts with a source connection, including connections through other FL posts |
| November 17 library | 703 | Posts with a saved reading, including partial dictionaries and alternative readings |
| November 17 library | 10 | Complete within an explicit scope, five hidden-prose recoveries and five Cassini results |

These are overlapping views of the work. The library retained the original post, the identified source, the alignment, and the words a dictionary could supply on its own as separate evidence. Later case studies, including the November 28 Luluwa recovery and December comparisons, have their own records.

Research diary · Library and evidence categories · Luluwa recovery
