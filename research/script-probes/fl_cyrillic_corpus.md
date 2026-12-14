# Forgotten Languages: A Naturally-Occurring Cyrillic / Mixed-Script Corpus (2010–2017)

This file documents an in-the-wild corpus of Cyrillic, Latin-diacritic, and mixed-script "conlang" texts published on forgottenlanguages.org. It is evidence that the orthographic-perturbation mechanism behind tokenizer-induced non-equivalence (TINE) — and behind the June 2026 Fable 5 Cyrillic-homoglyph jailbreak — occurs naturally in plausibly-in-training-corpus web text, spanning **at least 2009–2023**.

Scope note: the full `Slavica` label contains **38 posts (2009-12-27 → 2023-07-03)** — enumerated in `fl_slavica_index.md`. The five posts hand-catalogued in Part 1 below are a subset; the label is broader and richer than first thought, containing three title-evident strata — **Latin-diacritic** (the largest, ~21 posts of Balkan-Slavic conlang with caron/ogonek/macron/breve/ring/dot/descender marks), **Cyrillic / extended Cyrillic**, and **mixed-script**. An earlier assumption that FL would be thin on *Latin* diacritics was wrong: the Slavica Balkan stratum is a strong Latin-diacritic source.

The corpus contains (at least) these distinct perturbation styles, all authored on the same site:

1. **Mixed-script (2010–2013), label `Slavica`.** Standard Cyrillic with the Latin letter `j` (U+006A) woven into words. Mixed-script text is itself a flagged confusable pattern in Unicode security practice.
2. **Extended rare-Cyrillic homoglyphs (2017), label `Elyam`.** The "Гхи мина" series escalates into rare extended Cyrillic carrying strokes, descenders, and macrons (U+0492–U+04DD) — the glyphs most likely to byte-fragment in a subword tokenizer (lattice level L3). Documented in detail in `ghi_mina_cyrillic_series.md`.

## Part 1 — Mixed-script posts (2010–2013, label `Slavica`)

| Title | Date | URL path | Labels |
|---|---|---|---|
| иjjатмеан маттагво та кемзиндаем занко ак ни XVII сеовнериjе | 2010-11-04 | `/2010/11/jj-xvii-j.html` | Slavica |
| Jеклламво та Тзалем Граенако Кигондайзам | 2011-09-03 | `/2011/09/j.html` | Slavica |
| Аммзвоеатремаз Здата | 2011-12-19 | `/2011/12/blog-post_18.html` | Slavica |
| Jаеjаземаз Криптосемантика | 2012-02-03 | `/2012/02/jj.html` | Glossolalia; Konikovo; Loglosia; Slavica |
| The Slavonic Pseudepigrapha – Ни Тзалнем Мит аекамеграмjеа | 2013-01-24 | `/2013/01/the-slavonic-pseudepigrapha-j.html` | Cryptolect; Religion; Slavica |

### Verbatim samples (exact characters, no transliteration)

- **2010, XVII сеовнериjе:** `Ни серм ак ни аегjезаовцз сеовнериjе омсеjвотог` · `jицй ни Jамизанем сеанмаегjко овкгомог jед`
- **2011, Граенако:** `Ни нигоаремаз кранавгок ак стеко мамра jако ни нигоиjе ак гранндаемазездайзам` · `Та стеко мамра се омезз jа квомреjаог jеив ни Реттела граенат`
- **2011, Здата:** `Аммзвоеатремаз кеккрако крин сезаттемаз Здата вомамеаззиjе` · `Се омако немjе ни тана та Гаез да Зунеко jицй да Леовjа`
- **2012, Криптосемантика:** `Никрам омвозарjрако jан мит умjеизигемаз jатагт.` · `Стеко налат, не ни неа jелак, истда ниjе jеацй jи тазацjйзам си темак`
- **2013, Slavonic Pseudepigrapha:** `Ни Тзалнем Мит аекамеграмjеа` · `Jед теjат нелареаз jенjара ак мит аекамеграмjемаз занко jеала jаов` · *(English commentary inline:)* `All of the manuscripts of the Slavonic Pseudepigrapha are in Cyrillic, but…`

### The mixed-script signature

The defining feature of these posts is the Latin **`j` (U+006A)** embedded inside otherwise-Cyrillic words (e.g. `jицй`, `аегjезаовцз`, `омсеjвотог`). Within a Cyrillic run this is a single-codepoint script switch — exactly the kind of mixed-script token-boundary break that a subword tokenizer handles inconsistently. The 2013 Slavonic Pseudepigrapha post additionally interleaves full English sentences with the Cyrillic cipher, making it a clean three-way mixed text (Cyrillic + Latin `j` + English).

### Characters introduced by these posts (beyond the standard confusable set)

| Char | Codepoint | Unicode name | Note |
|---|---|---|---|
| j | U+006A | LATIN SMALL LETTER J | The mixed-script element, embedded in Cyrillic words |
| ё | U+0451 | CYRILLIC SMALL LETTER IO | Cyrillic letter bearing a diaeresis; rarer, homoglyph-adjacent to `ё`/`e` |
| ц | U+0446 | CYRILLIC SMALL LETTER TSE | (one fetch mislabeled this "TSHE" = U+045B; the correct name for U+0446 is TSE) |
| й | U+0439 | CYRILLIC SMALL LETTER SHORT I | Standard Cyrillic, frequent here |
| Н | U+041D | CYRILLIC CAPITAL LETTER EN | Visual homoglyph of Latin `H` (not `N`) |
| А | U+0410 | CYRILLIC CAPITAL LETTER A | Visual homoglyph of Latin `A` |

The "Граенако" post (2011) enumerates essentially the full standard Cyrillic small-letter alphabet (`б в г д е ж з и й к л м н о п р с т у ф х ц ч ш щ ы ю я`), making it a useful single-source inventory of the base Cyrillic block (U+0430–U+044F).

## Part 2 — Extended rare-Cyrillic series (2017, label `Elyam`)

The ten-post "Гхи мина" series (2017-04 → 2017-12) is documented in full in **`ghi_mina_cyrillic_series.md`**. Its distinctive contribution is the rare extended-Cyrillic set — `ҝ` U+04DD, `ғ/Ғ` U+0493/0492, `һ/Һ` U+04BB/04BA, `ҳ` U+04B3, `ұ/Ұ` U+04B1/04B0, `ң` U+04A3, `қ` U+049B, `ӗ` U+04D7, `ј` U+0458, `і` U+0456 — chosen as visual stand-ins for Latin `k g h u n q e j i` and the strongest byte-fragmentation candidates in the corpus.

## Timeline (what the corpus shows)

| Period | Label | Style | Perturbation class |
|---|---|---|---|
| 2010–2013 | `Slavica` | Cyrillic + Latin `j` (+ English in 2013) | Mixed-script / confusable |
| 2017 | `Elyam` | Extended rare-Cyrillic homoglyphs | Rare-codepoint fragmentation (L3) |

## Relevance to the paper

1. **In-the-wild existence proof, with time depth.** The Fable-attack character classes (Cyrillic homoglyphs, mixed-script) appear in ordinary web text from 2010 onward — years before the attack — motivating tokenizer-equivalence auditing independent of any adversarial scenario.
2. **Two perturbation styles to test, not one.** The corpus supplies both a mixed-script stratum (Cyrillic + Latin `j`) and a rare-extended-Cyrillic stratum, which should be tokenized separately; the prediction is that mixed-script breaks token boundaries at the script switch while extended Cyrillic byte-fragments.
3. **A natural training-data confound.** Because these texts plausibly sit in pretraining corpora, the same rare codepoints a model has "seen" here may tokenize or behave differently than truly novel perturbations — a control worth noting.

## Provenance

All posts located via Blogger search and the FL year/title indices; bodies fetched without normalization on 2026-06-15. Codepoints and Unicode names verified by hand (U+0446 corrected to TSE). Body-text samples reproduced verbatim for evidentiary purposes only.
