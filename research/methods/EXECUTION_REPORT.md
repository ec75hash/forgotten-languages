# FL Decode Execution Report

## Scope

Executed the first pass of `PLAN.md` against the target article and the fixed
A1-A11 same-register corpus. Agents performed:

- template-grammar review
- cross-topic falsification
- suffix/morphology analysis

No broad search was used during execution.

## Phase 1-3: Sentence And Template Results

Sentence count is tokenizer-dependent:

- local extraction: 27 sentence units
- independent template agent: 29 sentence units

The stable result is the template inventory, not the exact sentence count.

### Template Counts

| Template ID | Pattern | Local Count | Agent Assessment |
| --- | --- | ---: | --- |
| `T-DERIVED-01` | contains `-ness/-mitt/-gidd/-fiss` | 23 | high as surface morphology |
| `T-GEN-01` | `X af Y` | 20 | high |
| `T-CRIB-01` | contains embedded technical/English crib | 14 | high |
| `T-PRED-01` | `X sise Y` | 13 | medium-high |
| `T-HAVE-01` | `X haru Y` | 6 | medium |
| `T-LOC-01` | `X ir de Y` / locative frame | 5 local, 13 broader `ir` frames | high |
| `T-MODAL-01` | `X duvo Y` or non-causative `abgu Y` | 5 local, 7 broader | medium |
| `T-CAUS-01` | `abgu kret X` | 4 | high structural confidence |

### Repeated Microframes

| Frame | Count | Notes |
| --- | ---: | --- |
| `af de` | 7 | genitive/article chain |
| `ir de` | 6 | locative/article chain |
| `abgu kret` | 4 | stable causative predicate frame |
| `sise al` | 3 | predication plus class/article marker |
| `ka al` | 2 | lower-confidence as/for plus class/article marker |

### Structural Finding

The strongest reusable grammar frames are:

- `X af Y`
- `X ir de Y`
- `X sise Y`
- `abgu kret X`

The derivational surface layer is widespread, but this pass does not assign
meanings to suffixes or content tokens.

## Phase 4: Suffix Morphology

### Corpus Totals

| Suffix | Tokens | Types | Article Spread | Top Repeated Forms |
| --- | ---: | ---: | ---: | --- |
| `-ness` | 193 | 60 | 11/11 | `kreness:17`, `consciousness:17`, `raaness:12`, `silness:10`, `lunness:9` |
| `-mitt` | 98 | 42 | 11/11 | `technetiumitt:13`, `nutmitt:9`, `tremitt:8`, `kremitt:5`, `narmitt:5` |
| `-gidd` | 260 | 64 | 11/11 | `giegidd:53`, `soggidd:25`, `buigidd:16`, `hengidd:12`, `tregidd:10` |
| `-fiss` | 60 | 23 | 10/11 | `lanfiss:14`, `lehfiss:8`, `kenafiss:5`, `trafiss:4`, `affiss:3` |

### Morphology Decisions

| Suffix | Decision | Rationale |
| --- | --- | --- |
| `-ness` | unresolved | Looks productive, but English contamination is strong: `consciousness`, `awareness`, `wetness`, `bizarreness`, `proneness`. |
| `-mitt` | topic insertion artifact | Technical/topic forms inflate counts: `technetiumitt`, `promethiumitt`, `plutoniumitt`, `presenteismitt`, `dimensionalismitt`. |
| `-gidd` | productive morphology | Best structural candidate: highest tokens/types, full article spread, stable medial behavior. Semantics still unresolved. |
| `-fiss` | unresolved | Little obvious English contamination, but lower evidence and sparse positional confidence. |

Shared stem examples observed by the morphology agent:

- `kre-`: `kremitt`, `kreness`
- `lan-`: `lanfiss`, `langidd`, `lanmitt`
- `tre-`: `tregidd`, `tremitt`
- `gru-`: `grugidd`, `gruness`

Most shared stems are not standalone, so stem reuse supports surface
morphology more than lexical semantics.

## Phase 6: Falsification Results

| Token | Previous Proposal | Execution Result | Reason |
| --- | --- | --- | --- |
| `dori` | information | downgrade to `DORI-NOUN` | Broad content/material noun remains possible, but "information" is not independently forced. |
| `beau` | brain/mind | downgrade to `BEAU-NOUN` | Plausible in cognitive contexts, but sparse non-memetics evidence does not force the gloss. |
| `irol` | relation/mapping | fail cross-topic | Only appears in current article within fixed corpus. |
| `abgu kret` | can-produce/cause | pass structurally | Appears across A1, A2, A3, A5, A6, A7, A8, A9, A10 before variable complements. |
| `soggidd` | conditioned/targeted | downgrade to `SOGGIDD-GIDD` | Frequent and cross-topic, but neighbor variation does not support the semantic gloss. |
| `rais` | case/event | downgrade to `RAIS-NOUN` | Sparse nounlike evidence only. |
| `gast` | frame/stimulus | downgrade to `GAST-NOUN` | Nounlike and sometimes technical-context adjacent, but "frame" is not forced. |

### Negative Controls

| Control | Result |
| --- | --- |
| `lubu` | Recurs across many articles in frames such as `lubu ka`, `lubu duvo`; shows recurrence alone can tempt over-glossing. |
| `ashe` | Structurally recurrent in frames such as `sehe ashe`, `abke ashe`; semantically unconstrained. |
| `wurd` | Sparse but cross-topic; surface resemblance to English "word" must not be used as evidence. |

## Updated Working Lexicon

### Retained Structural Items

| Form | Working Role | Status |
| --- | --- | --- |
| `af` | genitive/linker | strong |
| `de` | article-like marker | strong |
| `ir` | locative/in-within linker | strong |
| `sise` | predication/equation frame | medium-high |
| `duvo` | modal frame | medium |
| `haru` | possession/carry frame | medium |
| `abgu kret` | causative predicate frame | strongest content-side survivor |
| `-gidd` | productive surface morphology | structural only; semantics unresolved |

### Neutral Tags

| Token | Current Label |
| --- | --- |
| `dori` | `DORI-NOUN` |
| `beau` | `BEAU-NOUN` |
| `irol` | `IROL` |
| `soggidd` | `SOGGIDD-GIDD` |
| `rais` | `RAIS-NOUN` |
| `gast` | `GAST-NOUN` |

## Conclusion

The execution supports a grammar-engine approach and rejects most early
semantic glosses as overfit to the English quote anchors.

The recoverable high-confidence layer is currently structural:

```text
X af Y
X ir de Y
X sise Y
X duvo Y
X haru Y
abgu kret X
```

The next useful execution pass should build the full sentence grid artifact and
template-cluster table, using neutral labels rather than English glosses.
