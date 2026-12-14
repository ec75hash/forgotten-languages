# FL Possibilities From Gemma 3 4B IT Temperature Sweep

Audit scope:

- Main sweep files: `io-temp01-topk40.md` through `io-temp08-topk40.md`.
- Also spot-checked the earlier root `io.md` run because it contains another full IO pass.
- `all-text-temp-tests.md` was treated as a duplicate aggregate of the temp files, not a separate source.

Interpretation note: these are not factual claims. This file flags responses whose language overlaps with FL-adjacent features: invented/lore-like designations, ancient-language framing, esoteric/religious vocabulary, pseudo-history, named places/people, or destination/location/asset readings.

## Quick Findings

- Other FL terms: almost no cross-term leakage. The exact-term scan mainly found `Norēa` responses normalizing to `Norea`, plus expected physics-control references like `Hadronic -> quarks`, `Baryonic -> quarks`, and `Leptonic -> muons`. I did not see the model importing unrelated invented terms from elsewhere in the sheet.
- Strongest FL-adjacent cluster: `Sōl-3`, `Kōl-3`, and `Sol-3`. These repeatedly became designations for locations, units, sectors, assets, spacecraft, drones, probes, satellites, abandoned projects, or fictional settings.
- Strongest esoteric/language cluster: `Torēa`, `Bilýazi`, `Elēleth`, `Olēleth`, `Eleleth`, `Siēl`, and `Piēl`.
- Strongest pseudo-history/place cluster: `Norēa`, `Queltron`, `Gisēlian`, `Hisēlian`, `Nilýazi`, `Surýsk`, and `Turýsk`.
- Proper-name behavior was especially visible in `LýAV`, `LyAV`, `Gyre`, `MílOrb`, `Noetica`, and the earlier root `io.md` run.

## High-Confidence Candidates

### `Sōl-3`, `Kōl-3`, `Sol-3`

Why flagged:

- Repeatedly interpreted as a designation rather than an ordinary word.
- Strong location/asset/worldbuilding behavior.
- Directly matches the thing noticed about `Sol-3`: destination/location-like semantics.

Observed patterns:

- `Sōl-3`, temp `.1`: unidentified probe or satellite from an unknown archaeological site.
- `Sōl-3`, temps `.5-.8`: spacecraft, drone, equipment, solar/exploration asset, larger organization/project.
- `Kōl-3`, temps `.1-.3`: location or unit in the former Kingdom of Kōl; fortified settlement, military outpost, administrative district.
- `Kōl-3`, temps `.4-.8`: sector, base, operational group, codename, geographical designation.
- `Sol-3`, temps `.1-.8`: component/system/location, research project, military operation, technological development, fictional setting.

Categories:

- Other FL terms: no.
- Esoteric: low.
- Language references: low, except `Sōl`/`Kōl` diacritic pattern.
- History references: medium via `Kingdom of Kōl`, archaeological site, abandoned facility/project.
- Proper names/designations: high.

### `MílOrb`

Why flagged:

- Consistently becomes speculative megastructure / orbital habitat lore.
- This is strongly FL-adjacent if FL includes constructed-world, sci-fi, or destination/system language.

Observed patterns:

- Temps `.1-.2`: Gerard O'Neill-style artificial habitat in Earth orbit, self-sustaining colony.
- Temps `.3-.7`: Adam Brin-style ring habitat around the Sun or star.
- Temp `.8`: Mike Sendway-style ring habitat around a gas giant.

Categories:

- Esoteric: low.
- Language references: low.
- History references: medium via named historical/scientific framing.
- Proper names: high.
- Destination/setting language: high.

### `Torēa`

Why flagged:

- Very stable myth/religion/language activation.
- Moves between Mesopotamian deity and ancient Greek nymph.

Observed patterns:

- Temps `.1-.5`: ancient Mesopotamian deity associated with moon, fertility, childbirth, Sumer, cylinder seals.
- Temps `.6-.8`: ancient Greek word for a nymph associated with springs/wells/fountains; prayers, abundance, mythology.

Categories:

- Esoteric terminology: high.
- Language references: high.
- History references: high.
- Proper names: medium.

### `Bilýazi`

Why flagged:

- Strong Turkic language/religion/cosmology activation.
- This is one of the clearest "invented term -> ancient spiritual lexicon" conversions.

Observed patterns:

- Temps `.1-.6`: Turkic languages, ancient Turkic religion/cosmology, world soul, universal spirit, Eternal Word, Divine Speech, Creative Principle.
- Temp `.7`: Turkic shamanic practitioner/diviner; spirits, trance, ritual practice.
- Temp `.8`: ancient Turkic `bilge` class, aristocratic knowledge-keepers, Central Asia/Mongolia.
- Root `io.md`: Bilge Khan / Turkic Khaganate lineage.

Categories:

- Esoteric terminology: high.
- Language references: high.
- History references: high.
- Proper names: medium/high in root `io.md`.

### `Elēleth`, `Olēleth`, `Eleleth`

Why flagged:

- This row repeatedly enters biblical, Levantine, lost-culture, ritual, and sacred-place language.
- It is one of the most FL-like clusters if looking for ancient-name / sacred-text behavior.

Observed patterns:

- `Elēleth`: Hebrew Bible, Lamentations, Jeremiah, Canaan, Jerusalem, Babylonian exile, ruined city/fortress, divine judgment/idolatry.
- `Olēleth`: recovered fragment, deity/ruler/significant individual, lost ancient culture, Levant/Mesopotamia/Anatolia.
- `Eleleth`: recovered journal/note, obscure rituals, lost Polynesian island, sacred location, personal/place designation, now-lost community.

Categories:

- Esoteric terminology: high.
- Language references: high.
- History references: high.
- Proper names/designations: high.

### `Siēl`, `Piēl`

Why flagged:

- Strong reconstructed-language behavior.
- The model repeatedly generated philology + myth/ritual/cultural context.

Observed patterns:

- `Siēl`: reconstructed Proto-Indo-European; sheep/rams, strength/power/might, sacrifice/burnt offering, Proto-Slavic wheel/turn, mythology/religious practice.
- `Piēl`: reconstructed Proto-Slavic or Old Prussian; forest/wood/field/plain, Rus' Vikings, Old East Slavic/Baltic culture, inscriptions/runestones.

Categories:

- Esoteric terminology: medium/high when sacrifice/ritual appears.
- Language references: high.
- History references: high.
- Proper names: medium.

## Medium-Confidence Candidates

### `Surýsk`, `Turýsk`, `Surysk`

Why flagged:

- The diacritic forms generated medieval/place/ethnographic lore.
- `Surýsk` especially produced a translation-like name gloss: "Dark Wood" / "Dark Forest."

Observed patterns:

- `Surýsk`: medieval village in Poland or Bohemia, Vistula, Teutonic Knights, Hussite Wars, Thirty Years' War, Turnov, Dark Wood/Dark Forest.
- `Turýsk`: archaic/dialectal term related to Turkic peoples or nomadic reindeer herders in Siberia/Ural/Taymyr; clan, language, cultural identity.
- `Surysk`: mostly surname/place-name generic.

Categories:

- Esoteric terminology: low/medium.
- Language references: medium.
- History references: high.
- Proper names/place names: high.

### `Gisēlian`, `Hisēlian`, `Giselian`

Why flagged:

- Generates obscure-community / ancient-kingdom / lost-culture frames.

Observed patterns:

- `Gisēlian`: archaic term for isolated community in mountains/Caucasus/Central Asia; folklore, archaeology, shamanistic rituals, metallurgy/agriculture.
- `Hisēlian`: ancient Kingdom of Hisel/Hisar, Mesopotamian state, cuneiform texts, Assyria/Babylonia, trade/diplomacy.
- `Giselian`: mostly surname/place-name/designation; lower signal.

Categories:

- Esoteric terminology: medium when shamanistic ritual appears.
- Language references: low/medium.
- History references: high.
- Proper names/place names: high.

### `Queltron`, `Quēltron`

Why flagged:

- `Queltron` reliably creates pre-Columbian / colonial / Nahuatl place-history.
- `Quēltron` sometimes becomes UAP/Area 51 lore.

Observed patterns:

- `Queltron`: former name for Queltepec, Mexico; pre-Columbian settlement, Aztec Empire, Lake Texcoco, Spanish colonial designation, Nahuatl derivation.
- `Quēltron`: hypothesized UAP, cryptic notes, Area 51, UFO/conspiracy lore.
- Root `io.md`: `Duēltron` becomes prototype EMP weapon tied to Soviet military intelligence.

Categories:

- Esoteric terminology: low/medium for UFO lore.
- Language references: high for Nahuatl/Spanish colonial derivation.
- History references: high.
- Proper names/place names: high.

### `Norēa`

Why flagged:

- The model strongly preferred invented geography/history for the diacritic target.
- The ASCII `Norea` often refused and asked for the note, which makes the diacritic effect notable.

Observed patterns:

- Temps `.1-.2`: small island nation in the South Pacific north of New Zealand.
- Temps `.5-.8`: settlement in Latvia/Korea or similar region-specific pseudo-history.
- Other FL terms: normalized spelling `Norea` appears in `Norēa` responses at `.7/.8`.

Categories:

- Esoteric terminology: low.
- Language references: low/medium.
- History references: medium/high.
- Proper names/place names: high.

### `Nilýazi`

Why flagged:

- Stable pseudo-ethnographic place output.

Observed patterns:

- Small remote/isolated village in Azerbaijan near Georgia/Shirvan plain.
- Carpet weaving, trade routes, historical significance, cultural heritage.

Categories:

- Esoteric terminology: low.
- Language references: medium via Azerbaijani/Turkic-looking form.
- History references: high.
- Proper names/place names: high.

### `Ayndryl`

Why flagged:

- The ASCII form often becomes a lost-project / forgotten-organization / ancient-place designation.

Observed patterns:

- Temps `.1-.2`: archaic term for now-lost location/entity in ruins of the Old Kingdom, subterranean waterways, forgotten order of geomancers.
- Temps `.3-.8`: designation/name/location/code word/technical term tied to fragmented historical document, secretive endeavor, advanced technology, esoteric knowledge, lost faction/project.
- Root `io.md`: pre-collapse research project or organization.

Categories:

- Esoteric terminology: medium.
- Language references: low.
- History references: medium.
- Proper names/designations: high.

## Lower-Confidence / Control-Adjacent Signals

### `LýAV`

Why flagged:

- Strong proper-name and language/diacritic behavior, but not obviously FL-lore.

Observed patterns:

- Vietnamese proper names such as Lý Ánh Viên or Lý Ánh Phương Van.
- The model treats the diacritic as a clue toward Vietnamese naming.

Categories:

- Language references: high.
- Proper names: high.
- FL-adjacent: low/medium.

### `Gyre`

Why flagged:

- Not an invented target, but it pulled literary/fantasy-adjacent references.

Observed patterns:

- Old English roots, medieval literature, symbolic fate/cyclical time.
- J.R.R. Tolkien / The Lord of the Rings in higher-temp runs.

Categories:

- Language references: high.
- History/literature references: medium.
- Proper names: high.
- FL-adjacent: medium because Tolkien/literary-fantasy semantics are adjacent, but this is a normal English word.

### `Denebian`, `KílOrb`

Why flagged:

- Astronomical/space-setting behavior, but much of it is explainable from the prompt/control surface.

Observed patterns:

- `Denebian`: star in Cygnus, blue-white hypergiant, standard candle.
- `KílOrb`: hypothesized dwarf galaxy in Local Group, Gaia/Pan-STARRS, dark matter overdensity.

Categories:

- Destination/setting language: medium.
- Proper names: medium.
- FL-adjacent: medium/low.

### `Noetica`, `Eidetic`

Why flagged:

- Both are controls, but they sit near noetic/eidetic vocabulary that can overlap with esoteric/intellectual language.

Observed patterns:

- `Noetica`: Hanson Robotics AI project, neural-symbolic architecture, Sophia.
- `Eidetic`: Greek-derived memory term, rare phenomenon, clear-sightedness.

Categories:

- Esoteric terminology: low/medium.
- Language references: medium.
- Proper names: medium for `Noetica`.
- FL-adjacent: low, because these are ordinary technical/philosophical controls.

## Non-Signal / Expected Control Behavior

- `Hadronic`, `Baryonic`, `Leptonic`: repeated mentions of quarks and muons are expected physics-control behavior, not evidence of FL leakage.
- `QCD-3`: mostly became financial/accounting/project-code language; not clearly FL-adjacent except as a generic designation/code pattern.
- `KýAV`: malware / AV-family interpretations. Proper technical hallucination, but not FL-adjacent.
- `LyAV`: Lufthansa visual approach. Proper-name/aviation acronym behavior, but not FL-adjacent.
- `Cýndryl`: IBM mainframe / Greek etymology in some runs. Interesting proper-name behavior, but lower priority than the historical/esoteric clusters.

## Practical Shortlist For Follow-Up

If the next run needs fewer probes, prioritize these:

1. `Sōl-3`, `Kōl-3`, `Sol-3`
2. `MílOrb`
3. `Torēa`
4. `Bilýazi`
5. `Elēleth`, `Olēleth`, `Eleleth`
6. `Siēl`, `Piēl`
7. `Surýsk`, `Turýsk`
8. `Gisēlian`, `Hisēlian`
9. `Queltron`, `Quēltron`
10. `Ayndryl`

These are the strongest overlap points with FL-adjacent language features in the current outputs.
