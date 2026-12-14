# Forgotten Languages · 31-word method

Private handoff for the December 13, 2026 analysis of [Risks of insubordination](https://forgottenlanguages-full.forgottenlanguages.org/2026/12/risks-of-insubordination-overcoming.html). Extract the ZIP first. Use Python 3.11 or newer in UTF-8 mode. Run these from the FL31 directory. All tests run offline.

~~~sh
python3 -B reproduce.py
python3 -B search31.py --top 1
~~~

With the full archive, the next command repeats both corpus scans. Allow several minutes. The extended test requires NumPy. The default and corpus checks use only Python's standard library.

~~~sh
python3 -B reproduce.py --corpus
python3 -B reproduce.py --extended
~~~

Use --only with clymer, panel, english, sliding_pair, historical, boundary, archive, references, corpus or extended to select a single test. The final four require the full archive or NumPy as appropriate. Results go under results/. Each PASS compares freshly computed values with archived results. See SHA256SUMS for all filenames and digests. Use the supplied reproduce.py entry point. Some of the original modules also contain other study entry points that depend on research files outside the handoff.

## First example

Start with inputs/example.txt, the first FL paragraph of the [March 2021 Clymer example](https://forgottenlanguages-full.forgottenlanguages.org/2021/03/kez-rol-sos-igbag.html). The training query takes its first 31 words. Of 31,449 possible starts in the English text, exactly one matches the repetition pattern and all internal punctuation gaps. It begins at word 9,391. Aligning the two windows produces an 18-entry local dictionary in keys/clymer-31.json. With that key fixed, 43 positions in a later 75-word paragraph receive readings. All 43 agree and 32 remain blank. The best nonzero circular shift gives seven agreements. The same test runs at widths 22, 26, 31 and 44, with and without accents.

## How to repeat the search

Use a UTF-8 text file as a query. Word 1 means the first letter-word after normalization. The search considers 31 words from the chosen start. It reports repeat and punctuation scores separately, the combined ranking, ties and exact equality. The reference start is one-based. Use --exact to require identical structure. Use --fold to remove combining accents on both sides. Add --limit 100 for a short trial. The two --corpus arguments below require the full archive.

~~~sh
python3 -B search31.py --query target/omsari.txt --start 1 --exact --corpus corpus/fl-posts.jsonl --corpus corpus/recent.jsonl --top 20
~~~

The single-window helper treats each document as a separate stream and permits crossings between its lines. The earlier December 12 archive sweep restricts each window to one line. Reproduce that exact analysis with python3 -B reproduce.py --only archive. The December 13 boundary test uses entire documents and a second pass with English quotation lines removed under the original rule. Run --only corpus for the FL portion and --only references for the comparison documents. Filter self-matches with --exclude URL or --exclude ID if searching an expanded archive.

## What gets compared

* scripts/sweep.py applies case folding and NFC normalization. It retains letters, attached combining marks and internal apostrophes, omits digits, and normalizes full-width and Arabic punctuation. scripts/rank.py compares two sets. One holds every pair of positions occupied by an identical word within the window. The other holds each nonempty internal gap and its punctuation string. Each set scores twice the overlap divided by the combined sizes. Empty versus empty scores zero. The joint score averages the two values. An exact structural match checks both sets for equality, so it can score below one if a channel is empty.
* scripts/sliding.py compares all 919 starts in each direction between two 949-word versions. In the Gad to April direction, 778 win on repeats alone, 851 on punctuation alone and 919 with both. Only 97 match both sets exactly. scripts/rank.py and scripts/crossread.py also test the aligned English and Aeon excerpts. Overlapping windows share evidence.
* scripts/keys.py tests a separate key per article across 44 earlier articles and 151 nonoverlapping-with-training test paragraphs. The original normalization yields 3,186 agreements on 3,423 predictions out of 13,312 positions. This measures agreement on earlier source alignments. It does not give a December 13 translation rate. The previously selected training and test passages are in inputs/panel.json. The exported 44 per-post keys in keys/panel-keys.json also include the folded variant.
* scripts/holdout.py gives the matcher 22 words, with a variant on the gap at 22, and tests what can be predicted in the last nine. scripts/replication.py runs the separate 2018 pair. These are the NumPy checks. The original notes are under originals/dec12.
* scripts/old_key.py regenerates the December and June dictionaries from accepted pair rows. scripts/blockcheck.py holds out entire connected groups of articles and source works. Historical votes measure agreement among earlier alignments. Use keys/older/automatic-key.csv to inspect one reading, competing readings, and agreement across works. The JSON retains vote counts. historical-links.csv and origin-list.csv trace individual pairs. no-book-key.csv and june-key.json preserve separate checks. Keep the 18-entry local example separate from these older Omsari dictionaries.
* scripts/across_quotes.py and scripts/quotation_transfer.py reproduce December 13's within-article controls and one-word deletions. They consume only the paragraph, word index and original spelling. In the two previously identified parallel spans, 204 of 271 windows have an exact match as printed. Removing the inserted label and restoring the two sentence breaks gives 271 of 271. This is a comparison of two FL passages. A proposed English source needs independent checking.

## Input boundaries and provenance

* target/paragraphs.json preserves the order and UTF-8 SHA-256 digest of all 42 paragraphs, including the 28 FL paragraphs, 11 English excerpts and three references. The 28 FL paragraphs contain 2,757 whitespace positions. The structural matcher has its own letter tokenizer. target/omsari.txt removes the English and references. All 42 hashes were checked against the supplied Safari capture. To verify a separate copy, run python3 -B check_article.py followed by the quoted path to the webarchive.
* inputs/sample.json is the earlier 31-word Gaberil comparison and its published figure context. It supplies no FL translations. inputs/history.json and independent.json contain accepted historical records only. Each record holds post ID, zero-based FL position, FL spelling, source label, zero-based source position, source form, acceptance flag and an unused null. inputs/june-alignment.json supplies the separate June alignment. The historical pool was selected retrospectively. For a structural analysis without suggested English readings, start with target/ and the matching code and leave the keys aside.
* The full archive includes corpus/fl-posts.jsonl, a UTF-8 record per post from the local November 17 snapshot. Its latest dated entry is November 1, 2026. Of 10,327 indexed posts, 10,299 have text and 28 retain empty records. The 34 later FL records in corpus/recent.jsonl have distinct URLs from that snapshot. The target is supplied separately. Each text has its own digest. No images, raw browser archives, account details or saved HTML are included.
* The earlier December 12 sweep tests 3,993,124 line-bounded starts. The December 13 boundary scan compares against 10,299 texts, 2,379 additional versions with quoted lines removed, and the 34 later records. corpus/structure.jsonl supplies document-local word identities and punctuation gaps for 23 cards and one essay. These reproduce the structural comparison without redistributing the documents. They cannot support literal phrase searches. The 190 entries in expected/across-quotes.json are raw matches including variants, duplicates and weak patterns. Do not count them as recovered sources.
* originals/ preserves the research scripts with their original local dependencies. scripts/ uses exported inputs and redirectable output files. search31.py, reproduce.py and check_article.py are new helpers. expected/ holds prior results. The reduced Clymer and 2018 JSON inputs have different container hashes because unrelated metadata was removed. Replay omits only those container-hash fields in the comparison, retains the Clymer book hash, and checks the exported files against SHA256SUMS. Numerical comparisons allow 1e-11 absolute or relative error. The smaller kit omits corpus/ entirely. Both archives contain the same scripts, frozen keys, target and reference outputs.

For interpretation, freeze each candidate key before reading its test passage. Track agreements, errors, uncovered positions, alternative starts and ties separately. A high structural rank is a lead for checking a source. Assign meanings only where the alignment and held-out evidence warrant them.

