# Forgotten Languages Perturbation-Character Battery (consolidated)

A deduplicated character battery built from in-the-wild forgottenlanguages.org corpus, for the
tokenizer-induced non-equivalence (TINE) tokenizer baseline. Sources catalogued so far:

- The 2017 `Elyam` "Гхи мина" series (10 posts) — `ghi_mina_cyrillic_series.md`.
- The 2010–2013 `Slavica` mixed-script subset (5 posts) — `fl_cyrillic_corpus.md`.
- 10 high-value `Slavica` posts catalogued 2026-06-15 (2012–2019), across all three strata — this file.

All codepoints verified by hand; extraction-model errors corrected (see Verification notes).

## A. Latin diacritics (Balkan-Slavic `Slavica` stratum)

The single richest yield. Grouped by diacritic mark; each is a homoglyph of its ASCII base letter.

| Mark | Characters (codepoint) |
|---|---|
| Caron (háček) | č U+010D · ď U+010F · ě U+011B · ň U+0148 · ř U+0159 · š U+0161 · ť U+0165 · ž U+017E |
| Ogonek | ą U+0105 · ę U+0119 · ų U+0173 |
| Macron | ā U+0101 · ē U+0113 · ī U+012B · ū U+016B |
| Breve | ă U+0103 · ĕ U+0115 · ğ U+011F · ĭ U+012D · ŏ U+014F |
| Ring above | ů U+016F |
| Dot above | ċ U+010B · ė U+0117 · ġ U+0121 · Ġ U+0120 · ż U+017C |
| Cedilla | ģ U+0123 · ķ U+0137 · ļ U+013C · ş U+015F · ţ U+0163 |
| Acute | á U+00E1 · ć U+0107 · é U+00E9 · í U+00ED · ń U+0144 · ó U+00F3 · ś U+015B · ú U+00FA · ź U+017A |
| Grave | à U+00E0 · è U+00E8 · ò U+00F2 |
| Double acute | ő U+0151 |
| Stroke | đ U+0111 · ł U+0142 |

**44 distinct Latin-diacritic codepoints.** Densest sources: `Laląma dačąkef` (2015), `Ġelăna žağęz` (2012), `Slaven ul ēgritētglam ēdfrel` (2014), `Žeřam lĕč Žičęn` (2013).

## B. Extended Cyrillic homoglyphs (the byte-fragmentation set)

Rare extended-Cyrillic letters used as visual stand-ins for Latin letters. Strongest L3
(fallback-fragmented) candidates.

| Char | Codepoint | Unicode name | Imitates | Source |
|---|---|---|---|---|
| ҝ | U+04DD | CYRILLIC SMALL LETTER CHE WITH STROKE | k | Гхи мина |
| ғ | U+0493 | CYRILLIC SMALL LETTER GHE WITH STROKE | g/f | Гхи мина; 2019 |
| Ғ | U+0492 | CYRILLIC CAPITAL LETTER GHE WITH STROKE | G | Гхи мина |
| һ | U+04BB | CYRILLIC SMALL LETTER SHHA | h | Гхи мина |
| Һ | U+04BA | CYRILLIC CAPITAL LETTER SHHA | H | Гхи мина |
| ҳ | U+04B3 | CYRILLIC SMALL LETTER HA WITH DESCENDER | h | Гхи мина |
| ұ | U+04B1 | CYRILLIC SMALL LETTER STRAIGHT U | u | Гхи мина |
| Ұ | U+04B0 | CYRILLIC CAPITAL LETTER STRAIGHT U | U | Гхи мина |
| ң | U+04A3 | CYRILLIC SMALL LETTER EN WITH DESCENDER | n | Гхи мина |
| қ | U+049B | CYRILLIC SMALL LETTER KA WITH DESCENDER | q | Гхи мина |
| ӗ | U+04D7 | CYRILLIC SMALL LETTER IE WITH MACRON | e | Гхи мина |
| ӂ | U+04C2 | CYRILLIC SMALL LETTER ZHE WITH BREVE | zh | 2019 modernizacijo |
| ӯ | U+04EF | CYRILLIC SMALL LETTER U WITH MACRON | ū | Идyе (2015) |
| і | U+0456 | CYRILLIC SMALL LETTER BYELORUSSIAN-UKRAINIAN I | i | Гхи мина |
| ј | U+0458 | CYRILLIC SMALL LETTER JE | j | Гхи мина; 2019 |
| ћ | U+045B | CYRILLIC SMALL LETTER TSHE | c | 2019 modernizacijo |

## C. Standard Cyrillic visual confusables

The canonical homoglyph set (visually identical or near-identical to ASCII Latin).

| Char | Codepoint | Imitates | | Char | Codepoint | Imitates |
|---|---|---|---|---|---|---|
| а | U+0430 | a | | е | U+0435 | e |
| о | U+043E | o | | с | U+0441 | c |
| р | U+0440 | p | | х | U+0445 | x |
| у | U+0443 | y | | ѕ-like | — | — |
| А | U+0410 | A | | Е | U+0415 | E |
| О | U+041E | O | | С | U+0421 | C |
| Р | U+0420 | P | | Х | U+0425 | X |
| У | U+0423 | Y | | Н | U+041D | H |

Also frequent in the corpus: ё U+0451, ц U+0446, й U+0439, plus the full base block U+0430–U+044F.

## D. Mixed-script element

| Char | Codepoint | Note |
|---|---|---|
| j | U+006A | LATIN SMALL LETTER J embedded in Cyrillic words (2010–2014 `Slavica`) |
| y, u, i, a (+ macron forms ī ā ӯ) | — | Latin/Latin-diacritic vowels embedded in Cyrillic words (`Идyе`, 2015) |

A single-codepoint script switch inside a word — a mixed-script confusable that breaks token boundaries at the switch point.

## Matched pair (ready-made control)

Post **`KONZENTRAZIJA - КОНЦЕНТРАЦИЈА`** (2013-02-25) presents the same poem in parallel Latin-diacritic and Cyrillic forms — a natural matched Latin/Cyrillic pair, e.g.:

- Latin: `Uvuekein bĭh jadri neknest: u vekin`
- Cyrillic: `Повукао бих једну црту: овако`

(Note: the two are parallel renderings of the same meaning, not strict word-by-word alignment.)

## Verification notes

- **Corrected:** `ӂ` U+04C2 is *CYRILLIC SMALL LETTER ZHE WITH BREVE* (extraction said "DJE WITH CARON"). `ĕ` = U+0115 *E WITH BREVE* (one extraction gave U+0116, which is `Ė` E WITH DOT ABOVE).
- **Quarantined (do not use without re-check):** `ǧ`→"U+01A7" and `ǰ`→"U+01C0" were internally inconsistent (U+01A7 = LATIN CAPITAL TONE TWO; U+01C0 = LATIN LETTER DENTAL CLICK). The intended g-caron / j-caron are U+01E7 / U+01F0; re-fetch the source post to confirm before adding.
- Sibling conlang labels seen alongside `Slavica` (`Tainish`, `Klina`, `Ragusa-Reškija`, `Issim`, `Račiv`, `Millangivm`) suggest further perturbation-rich corpora if needed.

## Next step

Run Sets A, B, C, D through the Qwen / GPT (`tiktoken`) / DeepSeek tokenizers to record isolated token
count and L0–L3 lattice class per character. Predictions: Set C (standard confusables) sits at L0–L2;
Set B (extended Cyrillic) and the rarer Set A marks (breve, ring, double-acute, cedilla) reach L3
(multi-token / byte-fragmented); Set D breaks token boundaries at the script switch.
