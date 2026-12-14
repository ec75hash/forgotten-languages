# What shows up at the two Gaberil delimiters?

Private reanalysis of the saved Qwen4 study. The 51 fragment token IDs agree between conditions. The isolated condition omits both the physics problem and the English discussion. This changes prefix length and absolute position. No model was run for this analysis.

## English J-lens at layer 24

This example layer was chosen after reviewing the data. The table uses the eight highest-ranked tokens without Studio's word filter. It trims leading spaces for display. The readout is at the named token, before processing the next one.

| Position | Input ends at | Ranked readout |
|---|---|---|
| 351 | the grid program, | therefore · accordingly · hence · presumably · consequently · regardless · thus · necessarily |
| 504 | soca: | counting · count · math · numeric · every · mathematics · sixteen · twenty |
| 505 | hu | hu · Hu · HU · Hu · ru · "* · wn · yi |
| 522 | laxa, | counting · therefore · thereby · count · thus · counted · number · hence |
| 523 | ro | ro · -ro · Ro · /q · cc · nw · ff · ro |

## Across layers 11–39

The three leading-space tokens ` therefore`, ` hence` and ` thus` appeared together in the raw top eight at layers 23, 24, 30 and 31 of position 522. Across all 51 fragment positions the only hits for any of these three tokens were at that comma. They individually appeared in 11, 5 and 5 layers there. In isolation none appeared at any of the 51 positions. The preceding English includes capitalized “Therefore”. Neither “hence” nor “thus” appears earlier. The next supplied token at 522 is ` ro`.

One of 18 earlier standalone commas in the full input also had all three in the same layer. It was position 351, immediately before “so”. Seven layers there showed the combination. This is a comparison of a particular group of connectives chosen after inspection. Overall layer-matched top-eight overlap with position 522 was highest for position 334 (59 shared token-layer entries), followed by 400 (52) and 351 (51). The strongest resemblance depends on what is measured.

At the colon, ` numeric` appeared at layers 24–31 and ` counting` at 24–29 with English. Both are absent from the top eight throughout the isolated fragment. The token ` Dob` did not appear in the English J-lens top 32 at this colon with English. It appeared once there in isolation. The Qwen3.6 experiment used a different premise and model. These saved Qwen4 scores do not directly measure that example.

The match is consistent with context influencing which relationship becomes readable before the next clause. An expectation about the next connective could produce this pattern. This comparison keeps punctuation fixed and does not establish what removing or changing it would do. Layer counts are dependent measurements within a single example.

Layer readouts · Counts by token · Standalone comma comparisons · Offline calculation
