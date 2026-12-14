# Word order in the NodeSpaces follow-up

The [25 December 2010 feature list](https://forgottenlanguages-full.forgottenlanguages.org/2010/12/nodespaces-v20-cognitive-linguistics.html) is cited as report 1068 in [Advanced Language Visualization, dated 17 May 2011](https://forgottenlanguages-full.forgottenlanguages.org/2011/05/advanced-language-visualization.html). This check compares the **2011 post** with [Collins, Carpendale and Penn, DocuBurst (2009)](https://doi.org/10.1111/j.1467-8659.2009.01439.x), [section 2.1 on page 2](https://vialab.ca/wp-content/publication_media/pdf/col2009a.pdf#page=2). It does not test the prose of the December announcement.

## Reproduce the alignment

In the paper start at “In this space” and end after “quick overview of document content.” In the post start at “Is dves kina” and stop before the DocuBurst figure. Skip interleaved figures and captions, the PDF header, reference keys and the citation-only parenthesis. Repair line-wrap hyphenation, retain internal hyphens, lowercase the text, strip punctuation and split on whitespace. The nine corresponding sentences have the following lengths.

| Source | First block | Second block | Third block |
|---|---|---|---|
| English | 29, 22 | 22, 11, 33, 18, 14 | 25, 9 |
| Post before grouping | 30, 22 | 23, 12, 33, 19, 14 | 27, 10 |

I grouped seven two-word expressions manually. The table gives their positions within each block, counting from one after grouping.

| Block | Position | Expression |
|---|---|---|
| 1 | 15 | veugeuz reain |
| 2 | 2, 30 | veugeuz reainel |
| 2 | 82 | utanz resj |
| 3 | 3 | veugeuz reainel |
| 3 | 13, 31 | ečas vuav |

## Repetition test

For every English word after its first appearance, does the aligned expression match the one seen on the first appearance? There are 65 such positions. 63 agree, and the two differences are the two later occurrences of *glyphs*, where the ending changes from *geziğč* to *geziğče*. The control keeps these same groupings and circularly shifts the post relative to the paper. This tests sensitivity to word alignment. The grouping was chosen after reading the passages, so the control is descriptive and provides no formal p-value.

Each number below is the first position of that word in its own sequence. These two patterns let you reproduce the comparison without needing either text on disk.

```python
english = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 12, 22, 23, 24, 25, 26, 27, 28, 29, 1, 31, 32, 27, 2, 35, 36, 37, 38, 39, 40, 1, 42, 27, 44, 45, 46, 47, 48, 49, 50, 51, 19, 53, 27, 55, 56, 57, 58, 14, 60, 61, 27, 31, 64, 65, 66, 14, 68, 69, 6, 71, 28, 73, 74, 75, 76, 77, 1, 79, 80, 53, 65, 83, 84, 68, 86, 87, 88, 89, 90, 74, 92, 93, 94, 27, 96, 97, 1, 14, 100, 101, 12, 103, 104, 89, 106, 6, 2, 109, 92, 111, 14, 113, 114, 115, 2, 101, 31, 119, 120, 75, 122, 123, 124, 125, 50, 88, 128, 129, 60, 12, 132, 133, 103, 104, 136, 137, 138, 139, 140, 141, 65, 51, 1, 145, 92, 145, 148, 74, 150, 19, 53, 27, 154, 155, 58, 157, 86, 65, 160, 161, 162, 27, 31, 165, 14, 167, 154, 9, 10, 171, 12, 173, 174, 44, 86, 160, 14, 179, 162, 27, 154, 155]
post = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 12, 22, 23, 24, 25, 26, 27, 28, 29, 1, 17, 32, 27, 2, 35, 36, 37, 38, 39, 40, 1, 42, 27, 16, 45, 46, 47, 48, 49, 50, 51, 19, 53, 27, 55, 56, 57, 58, 14, 60, 61, 27, 17, 64, 65, 66, 14, 68, 69, 6, 71, 28, 73, 74, 75, 76, 77, 1, 79, 80, 53, 65, 83, 84, 68, 86, 87, 88, 89, 90, 91, 92, 93, 94, 27, 96, 97, 1, 14, 100, 29, 12, 103, 104, 89, 106, 6, 2, 109, 92, 111, 14, 113, 114, 115, 2, 29, 17, 119, 120, 75, 122, 123, 124, 125, 50, 88, 23, 129, 60, 12, 132, 133, 103, 104, 136, 137, 138, 139, 140, 141, 65, 51, 1, 145, 92, 145, 148, 91, 150, 19, 53, 27, 154, 155, 58, 157, 86, 65, 160, 161, 162, 27, 17, 165, 14, 167, 154, 9, 10, 171, 12, 173, 174, 16, 86, 160, 14, 179, 162, 27, 154, 155]

assert len(english) == len(post) == 183
repeats = [(i, first - 1) for i, first in enumerate(english) if first - 1 != i]

def matches(shift):
    shifted = post[shift:] + post[:shift]
    return sum(shifted[i] == shifted[j] for i, j in repeats)

print(len(repeats), matches(0), max(matches(k) for k in range(1, len(post))))
# 65 63 5
```

The pattern supports a close, order-preserving transformation of this passage or a shared source. It does not identify the transformation software or establish who wrote it.

