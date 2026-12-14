# Project Gutenberg and the December 13 FL study

We used Project Gutenberg as a separate collection of possible source texts for Forgotten Languages. Keep that collection distinct from the FL posts in the full ZIP. Neither FL31 ZIP includes the Gutenberg collection or the two scripts that searched it. Running the FL31 corpus checks alone leaves the Gutenberg search unrepeated.

## What the original search covered

The December 13 logs record **90,804 Gutenberg records**. Of those, 65,673 came from a local Parquet snapshot of [manu/project_gutenberg](https://huggingface.co/datasets/manu/project_gutenberg) and 25,131 came from local Gutenberg text files. These are records processed. Editions and works may overlap. A new snapshot can differ.

We compared punctuation patterns with `shelf.py` and searched word order independently of punctuation with `streamsieve.py`. The latter pass counted 5,759,658,300 words. Both scans covered the same number of Gutenberg records. The original logs are `shelf.jsonl` and `in/sieve-shelf.jsonl` in the December 13 research workspace. The 31-word FL comparison in the ZIP is a separate test.

## What to inspect in either ZIP

Filter `keys/older/origin-list.csv` on the source URL for `gutenberg.org`. Five earlier FL posts have direct links to four Gutenberg works, with 1,632 accepted word pairings across those posts. Follow individual examples in `keys/older/historical-links.csv`. The following are earlier sources used in the lexical evidence. Their inclusion alone does not identify the source of the December 13 article.

| Gutenberg work | Earlier FL post ID | Accepted pairs |
|---|---|---:|
| [Leland, Gypsy Sorcery and Fortune Telling](https://www.gutenberg.org/ebooks/58465) | 1d9023a8f892246b | 264 |
| [Leland, Gypsy Sorcery and Fortune Telling](https://www.gutenberg.org/ebooks/58465) | f1355d8c3b5d1da1 | 386 |
| [Hindu Tales from the Sanskrit, Subha Datta](https://www.gutenberg.org/ebooks/11310) | 5635a96c3baa9641 | 376 |
| [Borrow, Romano Lavo-Lil](https://www.gutenberg.org/ebooks/2733) | 83ac3029bb95d43c | 432 |
| [Borrow, The Zincali](https://www.gutenberg.org/ebooks/565) | c4d638991a85dfc5 | 174 |

For a new source candidate, record the edition and exact passage. Separate searches based on older word pairs from searches using proposed English readings. Freeze the mapping before scoring a different passage, and record hits, errors, blanks and competing alignments. Report which collections you actually searched.
