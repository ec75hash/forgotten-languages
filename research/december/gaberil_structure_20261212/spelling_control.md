# Spelling control for the Aljamia sample

Each query uses the first 31 words of a chapter. The search compares all 34,987 windows in the Spanish book. An exact match has the same repeated words at the same positions, with no additional repeats. The matcher sees only equality within each sequence. Query and book use separate identifiers.

The original word boundaries stay fixed. Stripping removes Unicode combining marks after canonical decomposition. Entries below give all exact matches as zero-based starting word offsets.

| Chapter | Query words changed | Original | Stripped query | Both stripped |
|---|---|---|---|---|
| 41 | 3 | 20014 | 20014 | none |
| 42 | 8 | 20326 | 20326 | 20326 |
| 43 | 2 | 842, 20573 | 842, 20573 | 842, 20573 |
| 44 | 4 | 20906 | 20906 | 20906 |

At offset 20014, Spanish `que` and `qué` merge, adding a repeat at relative positions 0 and 17.

These four known matches from one FL post test how much information survives in the text. The test does not measure learning in a model. See the original comparison and the reproducible check.
