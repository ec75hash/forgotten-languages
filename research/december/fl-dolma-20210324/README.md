# A 2021 Forgotten Languages post in Dolma 1.7

The last English quotation of [Strategies for compromising AI learning](https://forgottenlanguages-full.forgottenlanguages.org/2021/03/strategies-for-compromising-ai-learning.html) describes people placing altered information online where AI trainers could pick it up. An exact search for eight words from that account yielded one result in the Dolma 1.7 infini-gram index. It points to the original Forgotten Languages URL. The document preserves the complete quotation and six Qiri paragraphs.

The post is dated March 24, 2021. The record identifies the Common Crawl download as April 14, 2021 at 00:15:26 UTC, 21 calendar days later. The index returned 3,886 of 3,886 tokens for document 1066890829. Each of its 21 nonempty lines exactly matches a line in the local post after trimming outer whitespace. The matching lines appear in the same order.

| Body text | Archived post | Dolma 1.7 |
|---|---:|---:|
| English quotations | 10 | 10 |
| Qiri paragraphs ending with a period | 6 | 6 |
| Qiri introductions ending with a colon | 10 | 0 |

Each quotation originally followed a Qiri introduction. The indexed text puts six quotations directly after a different Qiri paragraph. The other four follow English text or open the document. This matters for any analysis of which passages a reader could associate by proximity.

The [Dolma C4 tagger](https://github.com/allenai/dolma/blob/main/python/dolma/taggers/c4.py#L52-L55) checks for a final period, question mark, exclamation point or double quote. This rule predicts retention for 26 of 26 body paragraphs and 38 of 39 lines overall. The sole mismatch is a reference ending with a period, absent from the indexed copy. This comparison uses a later archive of the page, so it cannot individually attribute every omission to a particular processing step.

The [dataset card](https://huggingface.co/datasets/allenai/dolma#summary-statistics-v17) reports subsampling for OLMo training. The index establishes public corpus inclusion. Whether a particular model saw the record, and why the author published it, are separate questions.

## Verification

Query and metadata include both API requests, the crawl digest and the hash of the reconstructed text. Line comparison gives one-based positions and line hashes. Run `python3 output/fl-dolma-20210324/check.py` from the project root to repeat the lookup using the [public infini-gram API](https://infini-gram.readthedocs.io/en/latest/api.html) and the local FL archive. Source code
