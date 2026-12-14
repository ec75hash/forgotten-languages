# FL Article Decode Plan

## Objective

Build a disciplined partial-decipherment workflow for the provided
Forgotten Languages-style article by prioritizing the grammar engine over
topic-driven lexical guesses.

The working assumption is not that the article is a simple cipher. Treat it as
a generated or controlled anti-language register that may contain:

- stable function particles
- productive suffix patterns
- topic-colored technical insertions
- English quote anchors
- possible pseudo-natural text with limited recoverable semantics

## Guardrails

- Do not claim full translation.
- Do not let nearby English quotes act as literal translations.
- Promote a gloss only when it survives cross-topic tests.
- Prefer syntax, distribution, and morphology over topic fit.
- Keep unresolved lexical items as neutral tags.
- Separate evidence from interpretation.
- Preserve original text exactly when quoting it.

## Fixed Corpus

Use the current article as the primary target. Use only the already-identified
same-register comparison set for falsification and controls:

| ID | Date | Article |
| --- | --- | --- |
| A1 | 2014-07-28 | NodeSpaces and the dynamics of a two-language system |
| A2 | 2014-12-26 | Soul Tracking Devices - XViS and Unitel QELP |
| A3 | 2015-02-09 | Sentiment Analysis Technologies |
| A4 | 2015-03-20 | Synthetic dreams |
| A5 | 2015-04-16 | Stellar Engineering: Technetium-based Beacons |
| A6 | 2015-07-09 | Blindsight Enhancement |
| A7 | 2016-02-19 | Why disclousure through memes failed |
| A8 | 2016-08-25 | Scale Invariance in Extraterrestrial Contact Events |
| A9 | 2016-12-25 | The Dream-Texture of the Cosmos |
| A10 | 2018-10-17 | Augmentative Communication Strategies |
| A11 | 2023-01-31 | Statistical Beings: Agenesis and time travel |

No broad corpus expansion until the method proves useful on this fixed set.

## Current Evidence State

Function words with usable structural confidence:

| Token | Working Role | Status |
| --- | --- | --- |
| `af` | genitive/of-from linker | strong |
| `de` | definite/article-like marker | strong |
| `ir` | in/within/locative linker | strong |
| `aba` | clause linker, and/but | medium-high |
| `sise` | copular/thus/predicate marker | medium |
| `al` | article/class/set marker | medium |
| `duvo` | modal can/may | medium-high |
| `haru` | has/carries/possesses | medium |
| `wi` | with/by/instrumental | medium |
| `irw` | into/within-frame | medium |
| `ki` | to/into/by | medium |
| `ka` | as/for/according-to | low-medium |
| `ma` | modal or discourse particle | low-medium |
| `ver` | unresolved directional/discourse particle | low |
| `se` | unresolved pre-verbal/process marker | low |

Only one content construction currently survives cross-topic pressure:

| Form | Working Role | Status |
| --- | --- | --- |
| `abgu kret` | stable causative frame, can-produce/can-cause | medium-high |

Downgraded content tokens:

| Token | Safe Label | Notes |
| --- | --- | --- |
| `dori` | `DORI` | possible content/data/material, not locked as information |
| `beau` | `BEAU?` | plausible brain/mind, not fully proven |
| `irol` | `IROL` | article-local relation/mapping candidate |
| `soggidd` | `SOGGIDD` | unresolved `-gidd` form |
| `rais` | `RAIS` | sparse, unresolved |
| `gast` | `GAST` | sparse, unresolved |

## Phase 1: Sentence Template Inventory

For each FL sentence in the target article, produce:

- sentence ID
- original sentence
- token list
- function-token skeleton
- high-confidence construction skeleton
- suffix skeleton
- embedded English or technical cribs
- nearest conceptual quote anchor
- template ID

Example skeleton tiers:

```text
Original: Dori sise vonu aba menel ir de arie ...
Function: X sise Y aba Z ir de W ...
Neutral: DORI sise X aba X ir de ARIE ...
```

Do not add English paraphrases at this phase.

## Phase 2: POS-Like Role Map

Assign tokens to distributional classes without semantic glosses:

- function particles
- noun-like tokens
- verb-like tokens
- modifier-like tokens
- clause openers
- clause closers
- suffix-derived forms
- embedded technical cribs

Evidence to record:

- left neighbors
- right neighbors
- sentence position
- phrase position after function particles
- occurrence in repeated templates
- suffix membership

Initial distributional categories:

- `FUNC`: high-frequency function tokens such as `af`, `de`, `ir`, `aba`,
  `sise`, `al`, `wi`, `ki`, `ka`, and `ma`
- `MODAL`: modal-like tokens such as `duvo` and possibly `abgu`
- `PRED`: predicate candidates such as `kret`, especially in fixed frames like
  `abgu kret`
- `NOUNLIKE`: repeated content tokens appearing after `de`, `af`, `ir`, or
  before `sise`, `duvo`, or `haru`
- `DERIVED`: suffix-marked tokens ending in `-ness`, `-mitt`, `-gidd`, or
  `-fiss`
- `CRIB`: embedded technical/English tokens such as `meme`, `memeplex`,
  `Shannon`, `neurodinamik`, and `A(w)`
- `UNK`: unresolved tokens

## Phase 3: Template Grammar

Convert sentences into reusable structural patterns.

Candidate pattern forms:

```text
N sise X aba Y ir de Z
N duvo V de N af N
X haru Y af Z
X abgu kret Y wi Z
X ir de Y
X af Y
```

Cluster sentences by:

- identical function skeleton
- shared function-token bigrams
- shared modal/predicate frames
- shared suffix skeleton
- same technical crib placement
- same clause boundary structure

The goal is to infer the register's grammar before assigning meanings.

Template inventory should maintain three parallel forms:

- category template, using labels such as `FUNC`, `MODAL`, `PRED`,
  `NOUNLIKE`, `DERIVED`, `CRIB`, and `UNK`
- function-preserving template, preserving tokens such as `af`, `de`, `ir`,
  `sise`, `duvo`, and `haru`
- suffix template, preserving endings such as `-gidd`, `-ness`, `-mitt`, and
  `-fiss`

Initial template ID scheme:

| Template ID | Pattern |
| --- | --- |
| `T-GEN-01` | `X af Y` |
| `T-LOC-01` | `X ir de Y` |
| `T-PRED-01` | `X sise Y` |
| `T-MODAL-01` | `NOUNLIKE duvo ...` |
| `T-HAVE-01` | `X haru Y` |
| `T-CAUS-01` | `abgu kret OBJECT` |
| `T-CRIB-01` | sentence containing embedded technical cribs |
| `T-DERIVED-01` | sentence dominated by suffix-derived forms |

A sentence can receive multiple template IDs.

## Phase 4: Suffix And Morphology Analysis

Study productive-looking suffix families:

- `-ness`
- `-mitt`
- `-gidd`
- `-fiss`

For each suffix family, compute:

- token count
- type count
- article spread
- sentence IDs
- root/stem candidates
- common left neighbors
- common right neighbors
- sentence position
- whether forms occur before nouns, after auxiliaries, or in predicate slots
- whether forms appear clause-initial, clause-medial, or clause-final
- whether forms occur near embedded cribs such as `meme`, `memeplex`,
  `Shannon`, `neurodinamik`, TMS, V1, technetium-derived forms, or
  pseudomemories

Tests:

- Does the suffix attach to many stems or only a few fixed words?
- Do apparent stems occur independently?
- Do sibling forms occupy interchangeable slots?
- Does the suffix correlate with modifier, noun, or verb-like position?
- Are English/scientific loans contaminating the family?
- Are high counts driven by a few repeated forms?
- Do stripped bases appear as standalone tokens, with other suffixes, inside
  other derived forms, or nowhere?
- Is there stem reuse across suffix families?

Decision labels:

- productive morphology
- fossilized/fixed vocabulary
- topic insertion artifact
- pseudo-morphological generation artifact
- unresolved

Seed suffix table from the current fixed corpus:

| Suffix | Corpus Tokens | Corpus Types | Current Article Examples |
| --- | ---: | ---: | --- |
| `-ness` | 193 | 60 | `Telness`, `matness`, `Koshness`, `gruness`, `samness`, `rusness`, `salness` |
| `-mitt` | 98 | 42 | `gummitt`, `tremitt`, `sammitt`, `nutmitt`, `lanmitt`, `mumitt`, `narmitt` |
| `-gidd` | 260 | 64 | `soggidd`, `buigidd`, `hengidd`, `giegidd`, `langidd`, `trigidd`, `sheigidd`, `taugidd`, `tregidd` |
| `-fiss` | 60 | 23 | `shafiss`, `miefiss`, `lehfiss`, `ruifiss`, `trofiss`, `walfiss` |

Current suffix hypotheses:

- `-gidd`: strongest candidate for productive morphology by token/type count
  and article spread; test structurally before assigning semantics.
- `-ness`: possible abstract/state marker, but contaminated by English
  `consciousness`; maintain an FL-only subset.
- `-mitt`: unresolved; technical-loan contamination is significant.
- `-fiss`: lower evidence; require consistent positional behavior before
  treating as productive.

## Phase 5: Embedded-Crib Alignment

Use embedded FL-layer cribs before quote anchors:

- `meme`
- `memes`
- `memeplex`
- `memetik`
- `neurodinamik`
- `Shannon`
- `A(w) -> A(M(w))`
- topic-specific terms in comparison articles such as TMS, V1,
  technetium-derived forms, pseudomemories

These are stronger evidence than the nearby English quote blocks because they
occur inside the FL layer.

For every crib, record:

- immediate phrase frame
- function skeleton around it
- surrounding suffix forms
- whether the same frame appears with different cribs in other articles

## Phase 6: Falsification Controls

Every proposed gloss must pass at least one control:

1. Cross-topic substitution:
   - Apply the gloss in Stellar Engineering, Augmentative Communication, Soul
     Tracking, or Blindsight.
   - If it only works in the memetics article, downgrade it.

2. Negative control:
   - Pick random tokens with similar frequency and positional behavior before
     interpretation.
   - Candidate controls include `fors`, `wurd`, `ashe`, `kuie`, `lubu`,
     `shauh`, and `tete`, subject to count matching.
   - If the method can make that token fit equally well, the gloss is too
     permissive.

3. Quote-leakage check:
   - Re-run the interpretation using only FL text plus embedded cribs.
   - If the gloss depends on the English quote, mark it anchor-derived.

4. Template swap:
   - Replace the target token with its distributional class label.
   - If the sentence still reads as well, the word-specific gloss is not earned.

5. Cross-template consistency:
   - A gloss must work in all major templates where the token appears, not just
     one convenient sentence.

6. Non-memetics promotion rule:
   - A gloss can enter the provisional lexicon only if it holds in at least
     three independent contexts, including at least one non-cognitive or
     non-memetics article.

7. Semantic-range downgrade:
   - If a token requires a different semantic range in each topic, downgrade to
     a neutral broader label such as `content/material` or leave it as an
     unresolved tag.

For each falsification test, record:

```text
article | sentence/window | candidate token | proposed gloss | local cribs | evidence label | pass/fail reason
```

Evidence labels:

- `FL-internal`
- `embedded English crib`
- `cross-topic support`
- `quote-anchor support`
- `speculative`

Failed mappings must remain in the report with their failure reason.

## Phase 7: Scoring

Use a conservative scoring table:

| Score | Meaning |
| --- | --- |
| 0 | unsupported or quote-derived only |
| 1 | local fit in one sentence |
| 2 | works across multiple sentences in the target article |
| 3 | survives cross-topic same-register tests |
| 4 | survives negative controls and template swaps |
| 5 | supported by morphology, syntax, and cross-topic use |

Promotion rules:

- Scores 0-1 stay as neutral tags.
- Score 2 can be used as a local candidate only.
- Score 3 can enter the provisional lexicon.
- Score 4+ can be treated as a working gloss.

## Phase 8: Deliverables

Produce the following artifacts:

1. Sentence grid for the target article.
2. Function skeleton table.
3. Template grammar inventory.
4. Suffix/morphology table.
5. Embedded-crib alignment table.
6. Falsification table for every proposed gloss.
7. Versioned lexicon:
   - locked structural items
   - local candidates
   - downgraded or rejected glosses
   - unresolved tokens
8. Minimal partial read using only score 3+ items.

## Phase 9: External Tool Layer

Use external lexical, typological, and NLP resources only as falsification aids.
Do not treat external dictionary hits as direct translation.

Current local audit is recorded in `EXTERNAL_TOOLS.md`.

Available without installs or credentials:

- Python `unicodedata`
- Wiktionary MediaWiki Action API
- Wikidata SPARQL endpoint
- UniMorph raw files for known language codes
- Glottolog JSON endpoint
- PHOIBLE raw CSV
- WALS CLDF raw CSV
- Princeton WordNet website for English reference checks

Unavailable or blocked locally:

- Wiktextract package
- CLTK
- Epitran
- PanPhon
- spaCy
- Stanza
- UDPipe
- fastText language ID
- langdetect / franc
- wordfreq
- wordninja
- BabelNet without credentials
- OmegaWiki due SSL endpoint mismatch
- ConceptNet during audit due HTTP 502

External pass order:

1. Unicode normalization and character inventory.
2. Wiktionary/Wikidata lookup sweep for unresolved tokens and controls.
3. PHOIBLE/WALS/Glottolog phonotactic and typology sanity check.
4. UniMorph morphology comparison for suffix hypotheses.
5. Language-ID negative control only if a package is later installed.

Promotion rule:

- External evidence can suggest a new FL-internal test.
- External evidence cannot promote a lexical gloss by itself.

## Stop Conditions

Stop promoting new semantics when:

- glosses only work near English quote anchors
- random negative controls fit equally well
- a token's cross-topic usage breaks the proposed meaning
- suffixes look generated but not semantically stable
- template grammar is too weak to distinguish content roles

If these conditions dominate, report that the article supports structural
analysis but not comprehensive lexical translation.
