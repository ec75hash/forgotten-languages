# Milorb SAE Results

Prepared: 2026-06-11

This file is a factual results record for the recovered Milorb / GemmaScope
Neuronpedia run. It preserves provenance, source-context facts, tokenization,
methodology, feature labels, SAE metadata, activation values, and URLs.

## Scope

Question from the original run:

```text
For the obscure proper noun "milorb", how does Gemma tokenize it, and are there
GemmaScope-2 SAE features that activate on the term?
```

Model / SAE focus:

- Model family: `gemma-3-4b` and `gemma-3-4b-it`
- SAE family: GemmaScope-2 residual-stream SAEs
- Main layers checked: 9, 17, 22, 29
- SAE widths checked: 16k, 65k, 262k
- Main layer where recorded hits concentrated: layer 29

## Forgotten Languages Source-Context Facts

The handoff identified this article as the strongest MilOrb / AI article match:

```text
AI-aided Mission Profile Design and Exotic Weapons: MilOrbs and ELS Programming
```

The handoff records that the article contains:

- `MilOrbs` in the title
- AI / mission-profile / exotic-weapons framing
- conlang or non-English text inside the article
- Slavic/Balkan/Turkic-adjacent diacritics and orthographic texture in that
  conlang
- military / exotic-weapons register

Recorded conlang examples from the handoff:

```text
Zażiru
niçeti
şapait
çegdait
żofam
roḑaom
poçinim
şirdāt
MilOrb çotirer żirual beżilot
```

Other Milorb-related Forgotten Languages article titles recorded in the handoff:

- `Flying Mermaids: The waltz of UAPs and MilOrbs`
- `Non-UFOs of the beautiful 60's: From Mylar balloons to ionic wind propelled Milorbs`
- `SRUAVs and MilOrbs`
- `Poems from Chantilly: Microworlds`

Fetch status noted in the handoff:

- Some article bodies were not inspected due to fetch issues or rate limits.
- The source-context entries above are preserved as handoff provenance.

## Model And API Conditions

Target model context:

- `gemma-3-4b-it`
- Local model mentioned in workspace: `models/gemma-3-4b-it-Q8_0.gguf`
- Local HF-style model path used in related project runs:
  `models/gemma-3-4b-it-hf`

Neuronpedia live endpoint condition at run time:

- Precomputed feature records for `gemma-3-4b-it` worked.
- Live forward-pass endpoints for `gemma-3-4b-it` returned HTTP 500.
- Live `search-all` and `activation/new` measurements were run against base
  `gemma-3-4b`.
- IT-side feature labels, densities, `maxActApprox`, and dashboard examples
  were fetched from `gemma-3-4b-it` feature records for the same feature
  indices and source IDs.

SAE sources recorded in the run:

- `9-gemmascope-2-res-16k`
- `17-gemmascope-2-res-16k`
- `22-gemmascope-2-res-16k`
- `29-gemmascope-2-res-16k`
- `29-gemmascope-2-res-65k`
- `9-gemmascope-2-res-262k`
- `17-gemmascope-2-res-262k`
- `22-gemmascope-2-res-262k`
- `29-gemmascope-2-res-262k`

## Methodology

Initial query:

```bash
cd gemma-4b-local

python3 np.py search-text \
  gemma-3-4b "milorb" \
  --source-set gemmascope-2-res-16k \
  --layers 9-gemmascope-2-res-16k,17-gemmascope-2-res-16k,22-gemmascope-2-res-16k,29-gemmascope-2-res-16k \
  -n 12 --json
```

Additional feature-record query pattern:

```bash
python3 np.py feature \
  gemma-3-4b-it 29-gemmascope-2-res-16k 11995 --top 6
```

Additional activation query pattern:

```bash
python3 np.py activation \
  gemma-3-4b 29-gemmascope-2-res-16k 11995 \
  "The ancient city of Milorb was lost to history."
```

Probe strings:

```text
milorb
Milorb
The ancient city of Milorb was lost to history.
```

Search procedure:

1. Query `search-all` / helper `search-text` for the probe text.
2. Inspect tokenization.
3. Re-run with `sortIndexes` set to specific token positions for `Mil`,
   `ilor`, `orb`, or `b`.
4. Fetch IT-side feature records for candidate source/index pairs.
5. Run live per-token activation checks on base `gemma-3-4b`.
6. Repeat at 16k, 65k, and 262k widths.

262k all-layer search body shape:

```json
{
  "modelId": "gemma-3-4b",
  "sourceSet": "gemmascope-2-res-262k",
  "text": "The ancient city of Milorb was lost to history.",
  "selectedLayers": [
    "9-gemmascope-2-res-262k",
    "17-gemmascope-2-res-262k",
    "22-gemmascope-2-res-262k",
    "29-gemmascope-2-res-262k"
  ],
  "sortIndexes": [5],
  "ignoreBos": true,
  "densityThreshold": -1,
  "numResults": 20
}
```

Token-index note:

- `search-all` output includes `<bos>` in the token list.
- `activation/new` printed tables omit `<bos>`.
- Therefore, `search-all` token position 5 can correspond to printed
  activation-table token 4.

## Tokenization

Recorded tokenizations:

| Form | Tokens after BOS |
|---|---|
| `milorb` at start, lowercase | `m` / `ilor` / `b` |
| `Milorb` at start, capitalized | `M` / `ilor` / `b` |
| `Milorb` mid-sentence | ` Mil` / `orb` |

Full in-context token list from `search-all`:

```text
0:<bos>
1:The
2: ancient
3: city
4: of
5: Mil
6:orb
7: was
8: lost
9: to
10: history
11:.
```

## First-Token Artifacts Observed

Naive `search-all` sorted by max activation over all tokens produced large
first-token activations. In the sentence probe, those features fired on `The`,
not on `Mil` or `orb`.

Initial lowercase `milorb` ranked results:

| Feature | Activation | Label |
|---|---:|---|
| `29-res-16k / 409` | 27136 | `urls, code, quotes, special characters` |
| `29-res-16k / 308` | 19200 | `www sites and file folders` |
| `22-res-16k / 428` | 11904 | `code snippets and diverse languages` |
| `29-res-16k / 333` | 11200 | `biotechnology` |
| `22-res-16k / 308` | 11008 | `www. domains` |
| `22-res-16k / 314` | 11008 | `Okay, let's` |
| `17-res-16k / 504` | 10112 | `learning_rate, socket, error` |
| `17-res-16k / 331` | 9664 | `website addresses` |
| `29-res-16k / 314` | 8768 | `here's a table or list` |
| `29-res-16k / 342` | 7968 | `I understand you're` |

These were excluded from Milorb-specific tables unless they also activated on a
target token position.

## 16k SAE Results

### 16k In-Context Search

Probe:

```text
The ancient city of Milorb was lost to history.
```

Sorted by token 5, ` Mil`:

| Feature | Activation at ` Mil` | Max in prompt | Label |
|---|---:|---:|---|
| `29-res-16k / 11995` | 7360 | 7360 | `mill prefixed words` |
| `29-res-16k / 557` | 5888 | 5888 | `city names` |
| `29-res-16k / 504` | 3744 | 3744 | `Glucotrol papaya` |
| `29-res-16k / 9815` | 3424 | 3424 | `words starting with mi` |
| `22-res-16k / 9002` | 2992 | 2992 | `mill and milk variants` |
| `29-res-16k / 11307` | 2720 | 2720 | `tailor, lilacs, tilbury` |
| `22-res-16k / 557` | 2496 | 2496 | `city names` |
| `22-res-16k / 3658` | 2464 | 2464 | `Mi prefix words` |
| `29-res-16k / 277` | 2176 | 2176 | unlabeled |
| `29-res-16k / 282` | 2160 | 2160 | `words starting with 'L'` |

Sorted by token 6, `orb`:

| Feature | Activation at `orb` | Max in prompt | Label |
|---|---:|---:|---|
| `29-res-16k / 289` | 4384 | 4384 | `words starting with B` |
| `29-res-16k / 431` | 3488 | 3488 | `Kumkumbi` |
| `29-res-16k / 3031` | 2320 | 2320 | `words starting with b` |
| `17-res-16k / 409` | 2304 | 2304 | unlabeled |
| `29-res-16k / 8562` | 2144 | 2144 | `Korean verb endings` |
| `29-res-16k / 269` | 2048 | 2048 | unlabeled |
| `22-res-16k / 557` | 1976 | 2496 | `city names` |
| `29-res-16k / 10792` | 1664 | 1664 | `Debian, cobwebs, rubbing, Tribune, Fibonacci, Robotic, cobras` |
| `29-res-16k / 2976` | 1648 | 1648 | `prefixes forming specific names` |
| `29-res-16k / 12401` | 1616 | 1616 | `model M1 models and GeForce` |

### 16k Standalone `milorb`

Tokenization:

```text
0:<bos>, 1:m, 2:ilor, 3:b
```

Sorted by token 2, `ilor`:

| Feature | Activation at `ilor` | Max in prompt | Label |
|---|---:|---:|---|
| `29-res-16k / 441` | 2688 | 2688 | unlabeled |
| `29-res-16k / 431` | 2352 | 2352 | `Kumkumbi` |
| `29-res-16k / 11995` | 2128 | 2128 | `mill prefixed words` |
| `29-res-16k / 8144` | 2096 | 2096 | `word beginnings and endings` |
| `17-res-16k / 282` | 1984 | 1984 | `prefixes followed by word endings` |
| `29-res-16k / 9815` | 1832 | 1832 | `words starting with mi` |
| `17-res-16k / 406` | 1784 | 1784 | unlabeled |
| `22-res-16k / 9002` | 1672 | 1672 | `mill and milk variants` |
| `29-res-16k / 1763` | 1632 | 1632 | `r... words` |
| `29-res-16k / 15458` | 1584 | 1584 | `horny / horizontally` |

Sorted by token 3, `b`:

| Feature | Activation at `b` | Max in prompt | Label |
|---|---:|---:|---|
| `29-res-16k / 289` | 4608 | 4608 | `words starting with B` |
| `29-res-16k / 3031` | 2464 | 2464 | `words starting with b` |
| `29-res-16k / 431` | 2176 | 2352 | `Kumkumbi` |
| `29-res-16k / 267` | 1536 | 1536 | `proper names` |
| `29-res-16k / 10792` | 1528 | 1528 | `Debian, cobwebs, rubbing, Tribune, Fibonacci, Robotic, cobras` |
| `17-res-16k / 282` | 1520 | 1984 | `prefixes followed by word endings` |
| `29-res-16k / 3387` | 1520 | 1520 | `dravy` |
| `17-res-16k / 406` | 1464 | 1784 | unlabeled |
| `29-res-16k / 441` | 1464 | 2688 | unlabeled |
| `29-res-16k / 7200` | 1432 | 1432 | `ambiguity and ambition` |

### 16k IT Feature Records

Feature records fetched from `gemma-3-4b-it`:

| Feature | Label | Density | IT `maxActApprox` | URL |
|---|---|---:|---:|---|
| `29-res-16k / 431` | `Kumkumbi` | 0.006429043182588785 | 5168.8892 | https://www.neuronpedia.org/gemma-3-4b-it/29-gemmascope-2-res-16k/431 |
| `29-res-16k / 11995` | `mill prefixed words` | 0.0005284017654892213 | 6988.1143 | https://www.neuronpedia.org/gemma-3-4b-it/29-gemmascope-2-res-16k/11995 |
| `29-res-16k / 557` | `city names` | 0.001674702579804596 | 4786.5894 | https://www.neuronpedia.org/gemma-3-4b-it/29-gemmascope-2-res-16k/557 |
| `29-res-16k / 441` | unlabeled | 0.09571964673412132 | 4935.0215 | https://www.neuronpedia.org/gemma-3-4b-it/29-gemmascope-2-res-16k/441 |
| `29-res-16k / 9815` | `words starting with mi` | 0.001990743574109408 | 4303.0923 | https://www.neuronpedia.org/gemma-3-4b-it/29-gemmascope-2-res-16k/9815 |

### 16k Per-Token Activation Confirmation

Live base-model `activation/new` on:

```text
The ancient city of Milorb was lost to history.
```

| Feature | Label | Max value | Max token | Nonzero target-token values |
|---|---|---:|---|---|
| `29-res-16k / 11995` | `mill prefixed words` | 7360 | ` Mil` | ` Mil`: 7360 |
| `29-res-16k / 431` | `Kumkumbi` | 3488 | `orb` | ` Mil`: 400; `orb`: 3488 |
| `29-res-16k / 267` | `proper names` | 1136 | `orb` | ` Mil`: 1024; `orb`: 1136 |

## 65k SAE Results

Probe:

```text
The ancient city of Milorb was lost to history.
```

Layer 29, sorted by token 5, ` Mil`:

| Feature | Activation at ` Mil` | Max in prompt | Label |
|---|---:|---:|---|
| `29-res-65k / 48572` | 7296 | 7296 | `words starting with mil` |
| `29-res-65k / 1186` | 4800 | 4800 | `city names` |
| `29-res-65k / 4563` | 4288 | 4288 | `min, mic, micro, mim` |
| `29-res-65k / 28091` | 4288 | 4288 | `Milvus, Milankovitch, Miliaria, millworks, ML` |
| `29-res-65k / 5977` | 3072 | 3072 | `words ending in 'l' followed by specific suffixes` |
| `29-res-65k / 645` | 2912 | 2912 | `place names and ethnic groups` |
| `29-res-65k / 1615` | 2656 | 2656 | `Mont Blanc, Guava, Eidolon` |

Layer 29, sorted by token 6, `orb`:

| Feature | Activation at `orb` | Max in prompt | Label |
|---|---:|---:|---|
| `29-res-65k / 1395` | 5536 | 5536 | `B followed by specific endings` |
| `29-res-65k / 5299` | 3136 | 3136 | `rts, as3, B's, DLA, S&P` |
| `29-res-65k / 1396` | 2480 | 2480 | `-ium, -ia, -id, -an endings` |
| `29-res-65k / 1186` | 1760 | 4800 | `city names` |
| `29-res-65k / 11022` | 1424 | 1424 | `Prototypes, premises, provably, rogues` |
| `29-res-65k / 54722` | 1384 | 1384 | `place names India` |
| `29-res-65k / 3253` | 1296 | 1296 | `geographical features and place names` |

## 262k SAE Results

### 262k In-Context Search Across Layers 9/17/22/29

Probe:

```text
The ancient city of Milorb was lost to history.
```

Tokens:

```text
0:<bos>, 1:The, 2: ancient, 3: city, 4: of, 5: Mil, 6:orb,
7: was, 8: lost, 9: to, 10: history, 11:.
```

All four 262k residual layers, sorted by token 5, ` Mil`:

| Feature | Activation at ` Mil` | Max in prompt | Label |
|---|---:|---:|---|
| `29-res-262k / 161688` | 5568 | 5568 | `mil followed by 'an', 'vus', 'estones', or 'ks'` |
| `29-res-262k / 83641` | 5312 | 5312 | `milf, milan, mileage, Milvus` |
| `29-res-262k / 13997` | 4800 | 4800 | `specific names and terms` |
| `29-res-262k / 109` | 4160 | 4160 | `cities and locations` |
| `22-res-262k / 13908` | 3824 | 3824 | `words starting with Mil` |
| `22-res-262k / 12068` | 2624 | 2624 | `Michael, Mic, Micro` |
| `29-res-262k / 6407` | 2352 | 2352 | `city names` |
| `22-res-262k / 2593` | 2176 | 2176 | `city names` |
| `29-res-262k / 10843` | 2112 | 2112 | `intellectual topics and names` |
| `29-res-262k / 6337` | 2096 | 2432 | `syllables forming names and words` |

All four 262k residual layers, sorted by token 6, `orb`:

| Feature | Activation at `orb` | Max in prompt | Label |
|---|---:|---:|---|
| `29-res-262k / 6781` | 4000 | 4000 | `words starting with B` |
| `29-res-262k / 13077` | 2720 | 2720 | `potential word beginnings` |
| `29-res-262k / 10595` | 2624 | 2624 | `character names` |
| `29-res-262k / 6337` | 2432 | 2432 | `syllables forming names and words` |
| `29-res-262k / 2458` | 1624 | 1624 | `compound place names` |
| `22-res-262k / 2593` | 1616 | 2176 | `city names` |
| `29-res-262k / 64544` | 1472 | 1472 | `Slavic place names and geographical features` |
| `29-res-262k / 32385` | 1392 | 1392 | `Bosphorus, Baga, Buda` |
| `22-res-262k / 56894` | 1232 | 1232 | `pseudoword fragments` |
| `29-res-262k / 17626` | 1192 | 1192 | `prefixes and their endings` |

### 262k Standalone `Milorb`

Tokenization:

```text
0:<bos>, 1:M, 2:ilor, 3:b
```

Sorted by token 1, `M`:

| Feature | Activation at `M` | Max in prompt | Label |
|---|---:|---:|---|
| `29-res-262k / 8044` | 25472 | 25472 | `urls and punctuation` |
| `22-res-262k / 5019` | 17920 | 17920 | `www. addresses` |
| `29-res-262k / 2311` | 17408 | 17408 | `the following` |
| `17-res-262k / 8086` | 10752 | 10752 | `URLs and contractions` |
| `22-res-262k / 4798` | 7936 | 7936 | `FindPOVariations` |
| `22-res-262k / 3062` | 6496 | 6496 | `contractions and possessives` |
| `17-res-262k / 1685` | 6048 | 6048 | `URLs and identifiers` |
| `22-res-262k / 2247` | 5952 | 5952 | `_ delimiters` |
| `17-res-262k / 2510` | 5440 | 5440 | unlabeled |
| `29-res-262k / 5581` | 4928 | 4928 | `multilingual descriptions` |

Sorted by token 2, `ilor`:

| Feature | Activation at `ilor` | Max in prompt | Label |
|---|---:|---:|---|
| `29-res-262k / 83641` | 2688 | 2688 | `milf, milan, mileage, Milvus` |
| `29-res-262k / 1259` | 2592 | 2592 | `names` |
| `29-res-262k / 102465` | 2528 | 2528 | `ends with "or"` |
| `29-res-262k / 144` | 2416 | 2416 | `people's names` |
| `29-res-262k / 4505` | 2272 | 2496 | `pink flower` |
| `29-res-262k / 13997` | 2208 | 2208 | `specific names and terms` |
| `29-res-262k / 10326` | 1984 | 1984 | ```lar`, `mar`, `bar`, `spar`, `var` endings` |
| `22-res-262k / 13908` | 1936 | 1936 | `words starting with Mil` |
| `29-res-262k / 154194` | 1832 | 1832 | `Slavic male names` |
| `22-res-262k / 12068` | 1632 | 1632 | `Michael, Mic, Micro` |

Sorted by token 3, `b`:

| Feature | Activation at `b` | Max in prompt | Label |
|---|---:|---:|---|
| `29-res-262k / 6781` | 4768 | 4768 | `words starting with B` |
| `29-res-262k / 4505` | 2496 | 2496 | `pink flower` |
| `29-res-262k / 13077` | 2000 | 2000 | `potential word beginnings` |
| `29-res-262k / 6337` | 1952 | 1952 | `syllables forming names and words` |
| `29-res-262k / 71329` | 1312 | 1312 | `autobuild car babychair ebike` |
| `29-res-262k / 21414` | 1264 | 1264 | `Romania` |
| `29-res-262k / 26576` | 1264 | 1264 | `words after initial letters` |
| `22-res-262k / 67649` | 1152 | 1152 | `starting with B` |
| `29-res-262k / 3443` | 1152 | 1152 | unlabeled |
| `29-res-262k / 10595` | 1120 | 1120 | `character names` |

### 262k IT Feature Records

Feature records fetched from `gemma-3-4b-it`:

| Feature | Label | Density | IT `maxActApprox` | URL |
|---|---|---:|---:|---|
| `29-res-262k / 161688` | `mil followed by 'an', 'vus', 'estones', or 'ks'` | 0.000008199957721160028 | 5219.271 | https://www.neuronpedia.org/gemma-3-4b-it/29-gemmascope-2-res-262k/161688 |
| `29-res-262k / 83641` | `milf, milan, mileage, Milvus` | 0.00003605981391976755 | 4972.7261 | https://www.neuronpedia.org/gemma-3-4b-it/29-gemmascope-2-res-262k/83641 |
| `29-res-262k / 154194` | `Slavic male names` | 0.00001363992925046948 | 5086.4053 | https://www.neuronpedia.org/gemma-3-4b-it/29-gemmascope-2-res-262k/154194 |
| `29-res-262k / 10595` | `character names` | 0.0009963213983388308 | 5207.9219 | https://www.neuronpedia.org/gemma-3-4b-it/29-gemmascope-2-res-262k/10595 |
| `29-res-262k / 144` | `people's names` | 0.0008517137776432907 | 5178.5933 | https://www.neuronpedia.org/gemma-3-4b-it/29-gemmascope-2-res-262k/144 |
| `29-res-262k / 64544` | `Slavic place names and geographical features` | 0.00006981963919900185 | 2644.1958 | https://www.neuronpedia.org/gemma-3-4b-it/29-gemmascope-2-res-262k/64544 |

### 262k Per-Token Activation Confirmation

Live base-model `activation/new` checks:

| Feature | Prompt | Max value | Max token | Nonzero target-token values |
|---|---|---:|---|---|
| `29-res-262k / 161688` | `The ancient city of Milorb was lost to history.` | 5568 | ` Mil` | ` Mil`: 5568 |
| `29-res-262k / 154194` | `Milorb` | 1832 | `ilor` | `ilor`: 1832 |
| `29-res-262k / 10595` | `The ancient city of Milorb was lost to history.` | 2624 | `orb` | ` Mil`: 1216; `orb`: 2624 |

### 262k Dashboard Example Summaries

IT-side dashboard examples summarized in the transcript:

| Feature | Dashboard examples summarized |
|---|---|
| `161688` | Milan, Milano, Milvus, `mil` followed by specific continuations |
| `83641` | Milan, Milvus, mileage, other `mil-` forms |
| `154194` | Slavic names such as Zdzislaw, Boleslaw, Bronislaw, Vyacheslav |
| `10595` | Invented/fantasy names such as Aerthos, Elara, Xylos, Aerion, Veridia Prime |
| `144` | Common people's names and named-person contexts |
| `64544` | Slavic place/geographic examples such as Veresk, Savra, Boika, Szymankow |

## Feature Index Summary

### Orthographic `Mil-` Features

| Width | Feature | Label | Recorded activation |
|---|---|---|---:|
| 16k | `29 / 11995` | `mill prefixed words` | 7360 on ` Mil` |
| 65k | `29 / 48572` | `words starting with mil` | 7296 on ` Mil` |
| 65k | `29 / 28091` | `Milvus, Milankovitch, Miliaria, millworks, ML` | 4288 on ` Mil` |
| 262k | `29 / 161688` | `mil followed by 'an', 'vus', 'estones', or 'ks'` | 5568 on ` Mil` |
| 262k | `29 / 83641` | `milf, milan, mileage, Milvus` | 5312 on ` Mil`; 2688 on `ilor` |
| 262k | `22 / 13908` | `words starting with Mil` | 3824 on ` Mil`; 1936 on `ilor` |

### Name / Proper-Noun Features

| Width | Feature | Label | Recorded activation |
|---|---|---|---:|
| 16k | `29 / 431` | `Kumkumbi` | 3488 on `orb`; 2352 on `ilor`; 2176 on `b` |
| 16k | `29 / 267` | `proper names` | 1136 on `orb`; 1024 on ` Mil`; 1536 on standalone `b` |
| 262k | `29 / 10595` | `character names` | 2624 on `orb`; 1120 on standalone `b` |
| 262k | `29 / 144` | `people's names` | 2416 on `ilor` |
| 262k | `29 / 1259` | `names` | 2592 on `ilor` |
| 262k | `29 / 6337` | `syllables forming names and words` | 2432 on `orb`; 2096 on ` Mil`; 1952 on `b` |

### Place / Geography Features

| Width | Feature | Label | Recorded activation |
|---|---|---|---:|
| 16k | `29 / 557` | `city names` | 5888 on ` Mil` |
| 16k | `22 / 557` | `city names` | 2496 on ` Mil`; 1976 on `orb` |
| 65k | `29 / 1186` | `city names` | 4800 on ` Mil`; 1760 on `orb` |
| 65k | `29 / 645` | `place names and ethnic groups` | 2912 on ` Mil` |
| 65k | `29 / 3253` | `geographical features and place names` | 1296 on `orb` |
| 262k | `29 / 109` | `cities and locations` | 4160 on ` Mil` |
| 262k | `29 / 6407` | `city names` | 2352 on ` Mil` |
| 262k | `22 / 2593` | `city names` | 2176 on ` Mil`; 1616 on `orb` |
| 262k | `29 / 2458` | `compound place names` | 1624 on `orb` |
| 262k | `29 / 64544` | `Slavic place names and geographical features` | 1472 on `orb` |

### Slavic-Labeled Features

These rows are feature-label rows. The source-context facts for the FL
AI/MilOrbs article's conlang diacritics are listed separately above.

| Width | Feature | Label | Recorded activation |
|---|---|---|---:|
| 262k | `29 / 154194` | `Slavic male names` | 1832 on `ilor` |
| 262k | `29 / 64544` | `Slavic place names and geographical features` | 1472 on `orb` |

## Recorded Negative / Absence Results

The recovered Milorb run records:

- No single-token `milorb` tokenization in the tested forms.
- No feature explicitly labeled `milorb` or `MilOrb` in the recorded candidate
  feature tables.
- No live `gemma-3-4b-it` activation result, because Neuronpedia live
  inference for the IT model returned HTTP 500 at run time.
- No additional Milorb-specific rows found in the broader local `results/`
  audit beyond the recovered transcript and handoff.

## Measurement Notes

- Activation numbers in search/activation tables are live measurements from
  base `gemma-3-4b`.
- Labels, density, `maxActApprox`, and dashboard examples are from
  `gemma-3-4b-it` Neuronpedia feature records where noted.
- `maxActApprox` is Neuronpedia dashboard metadata, not a live maximum from the
  local prompt.
- Feature labels are recorded as labels from Neuronpedia feature records. They
  are not renamed in this file.
- The Forgotten Languages article details in this file are from the recovered
  handoff document.

