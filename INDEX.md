# Forgotten Languages research guide

[Archive overview](README.md) · [Complete readings](tables/complete.tsv) · [Source connections](tables/source-links.tsv) · [Evidence](tables/evidence.tsv)

Each entry preserves the scope of the saved work. The links lead to records included in this edition. Descriptions of other collections provide context for the original studies. Entries 1–75 and 77 retain their earlier numbering. Entry 76 explains how to trace candidate matches.

- [Collections and working tools](#section-1)
- [Source searches and transferable keys](#section-2)
- [Scripts, pictures and hidden passages](#section-3)
- [Article dossiers beyond the complete list](#section-4)
- [December 13, Omsari and the 31-word method](#section-5)
- [Bibliographies, publication history and training corpora](#section-6)
- [Model probes, controls and revisions](#section-7)
- [Editorial patterns and event investigations](#section-8)

<a id="section-1"></a>

## Collections and working tools

<a id="case-1"></a>

### 1. Raw capture of the site

*1 Nov 2026*

The November 1 capture logged 10,326 HTTP 200 responses and one 404 for the August 14, 2012 Cassini page. The original HTML preserves colour distinctions used in the Cassini studies. This edition carries the extracted texts and capture metadata. The full HTML remains in the source archive.

[Archived posts](tables/posts.tsv)

<a id="case-2"></a>

### 2. FL library and evidence

*17 Nov snapshot*

10,327 post identities, 10,299 with extracted text and 28 metadata-only entries. The reader has 1,168 records on 703 posts. Its source connections cover 1,273 posts and can overlap the readings. Its ten complete entries each name the unit of coverage.

[Index](data/fl-posts/index.json) · [Provenance](data/fl-posts/provenance.json) · [Evidence records](tables/evidence.tsv)

<a id="case-3"></a>

### 3. Other snapshots

*Separate counts*

The Nov 8 frequency study lists 10,328 extracted sitemap entries. FL31 preserves a separate set of 34 recent URLs. The supplementary table retains both sets of extra locations, including repeat captures. The Dec 13 target has a separate article file.

[Frequency summary](research/november/fl_corpus_frequency/summary.json) · [Snapshot](research/december/FL31/corpus/snapshot.json) · [Recent posts](research/supplement/fl31-recent.jsonl) · [Later posts](tables/supplementary-posts.tsv)

<a id="case-4"></a>

### 4. Gutenberg reference shelf

*Donor texts*

The December search note reports 90,804 records searched, comprising 65,673 Parquet records and 25,131 loose texts. Editions overlap. The tables preserve ranked candidates and the source diary. The full book collection stays outside this archive.

[Diary](data/fl-posts/evidence/7a009cbbaa204dcc7b82184d.json) · [Gutenberg notes](research/december/FL31-Gutenberg-note.md) · [Gutenberg matches](tables/gutenberg.tsv)

<a id="case-5"></a>

### 5. Saved articles and working copies

*Across both drives*

The source collection also held saved pages, PDFs, LyAV article text, the Siel and Shue feeds, the Sidhonit extraction and visual material. Use the post table for the archived text and individual dossiers for the surviving annotations.

[Article index](tables/posts.tsv)

<a id="case-6"></a>

### 6. Readers, dictionaries and visualizations

*Tools*

Untayngyl has language modules, a matcher and a translator. The FL Decode workbench has app components and a schema. FLGraph is the Swift and Metal constellation for the May 2023 Chantilly article. The small original scraper project contains a saved HTML copy and local parser.

[Study index](tables/research.tsv)

<a id="case-7"></a>

### 7. Quick ways into the research

*Guides*

The methods note follows a passage from punctuation search to source alignment. The complete readings list separates paragraph coverage, source-aligned words and the April 2012 symbol page.

[Methods](research/methods/Forgotten-Languages-Methods.md) · [Complete readings](tables/complete.tsv)

<a id="section-2"></a>

## Source searches and transferable keys

<a id="case-8"></a>

### 8. Initial grammar work

*Structural result*

The A1–A11 comparison tested sentence templates, morphology, quote anchors and cross-topic controls. It retained frames such as “X af Y”, “X ir de Y” and “X sise Y”. The report withdrew several topic-driven word meanings. A separate tokenizer-recognition proposal is filed as a plan.

[Plan](research/methods/PLAN.md) · [Results](research/methods/EXECUTION_REPORT.md)

<a id="case-9"></a>

### 9. Shazam for FL

*Punctuation and repetition*

The search used runs of eight word counts between punctuation marks, then checked repeated words. The main Gutenberg pass retained 647 posts with 71 top-ranked titles. Of these posts, 537 lacked a prior named match. The earlier 461-post note describes an intermediate scan.

[Method](research/methods/Forgotten-Languages-Methods.md) · [Search code](research/november/fl_shazam_20261110/code/rhythm.py) · [Matches](research/november/fl_shazam_20261110/shazam_matches.json) · [Scoring code](research/november/fl_shazam_20261110/code/verify.py) · [Candidate matches](tables/rhythm-candidates.tsv)

<a id="case-10"></a>

### 10. Reading diary and cross-script reuse

*10 Nov snapshot*

The diary records 1,219 named posts and 87 source groups. The methods summary singles out 765 posts with direct rhythm and word checks. A “twin” connects texts through shared structure. The largest group has 321 such links to the two D&D books through Aeon-Aleph.

[Diary](data/fl-posts/evidence/7a009cbbaa204dcc7b82184d.json) · [Clusters](research/november/fl_bibliographies_20261109/skeleton/rhythm_clusters.json) · [Twin tests](research/november/fl_bibliographies_20261109/skeleton/twin_consistency.json) · [Source groups](tables/diary-sources.tsv)

<a id="case-11"></a>

### 11. 2009–2011 catalogue

*1,158 post records*

The follow-up reports 54 checked connections, 51 previously unnamed. In 2009 the sources include Williams’s Teacher’s Grammar Book, Lunt and Láng. Orim concerns lexical camouflage with preserved syntax. The catalogue also records OCR leads and unresolved work for each post.

[Overview](research/november/fl_shazam_20261110/2009_2011_20261113/FINDINGS.txt) · [Entry list](research/november/fl_shazam_20261110/2009_2011_20261113/catalogue/INDEX.txt) · [Ledger](data/fl-posts/evidence/research/98a62de4809b3a983afb-ledger.json) · [Inventory](research/november/fl_shazam_20261110/2009_2011_20261113/inventory_leads/NOTES.txt) · [Early records by post](tables/posts.tsv)

<a id="case-12"></a>

### 12. Early donor search

*Candidate inventory*

The loose shelf, existing source cache and selected additional editions led to Garnett, a Lord’s Prayer passage, Norse, Ananzi and Celtic stories, and other leads. The prayer’s precise edition remains open. The bulk run left 31,854 individual candidate files.

[Report](data/fl-posts/evidence/research/0de6e45eea603165030b-RESULTS.txt) · [Saved totals](research/november/fl_shazam_20261110/2009_2011_20261113/bulk/verification.json) · [Punctuation results](tables/rhythm-candidates.tsv)

<a id="case-13"></a>

### 13. Dediaalif, Niriden and Dwryne

*Three frozen keys*

Reported accuracy among known held-out positions and corresponding coverage were 98.73% and 87.70% for Dediaalif, 93.29% and 95.08% for Niriden, and 90.30% and 80.38% for Dwryne. A Kybalion-derived key led to Tatian’s Address to the Greeks VIII in Drizzel, with 387 pairs and 92/92 known test identities.

[Results](research/november/fl_shazam_20261110/2009_2011_20261113/keys/FINDINGS.txt) · [Dediaalif dictionary](research/november/fl_shazam_20261110/2009_2011_20261113/keys/Dediaalif/dictionary.json) · [Dwryne dictionary](research/november/fl_shazam_20261110/2009_2011_20261113/keys/Dwryne/dictionary.json) · [Niriden dictionary](research/november/fl_shazam_20261110/2009_2011_20261113/keys/Niriden/dictionary.json) · [Key construction](research/november/fl_shazam_20261110/2009_2011_20261113/keys/family_keys.py) · [Family summary](research/november/fl_shazam_20261110/2009_2011_20261113/keys/summary.json)

<a id="case-14"></a>

### 14. Keys outside the original label

*3,474 applications*

The three keys were tried on every early post, with 3,251 off-label applications and four more checked connections. They include Tourian’s Little Lake and biography in Blackwell’s Armenian Poems. The notes flag two Dediaalif-labelled training copies containing Dwryne forms.

[Report](research/november/fl_shazam_20261110/2009_2011_20261113/keys/off_label/FINDINGS.txt) · [Mixed component](research/november/fl_shazam_20261110/2009_2011_20261113/keys/off_label/mixed_training_component.json) · [Scoring code](research/november/fl_shazam_20261110/2009_2011_20261113/keys/off_label/score_all.py) · [All key trials](tables/key-trials.tsv)

<a id="case-15"></a>

### 15. Ladd and Weddag

*Partial keys*

The 538-form Ladd key covers 89 labelled posts in partial views. Splitting an attached s’ helped with Bod and Blench. The 778-form Weddag key and eleven Lévi connections include Magical Ritual of the Sanctum Regnum and a held-out Priestess comparison.

[Overview](research/november/fl_shazam_20261110/2009_2011_20261113/FINDINGS.txt) · [Lévi](data/fl-posts/evidence/research/078dff8b145c054e819b-reviewed_source_connections.json)

<a id="case-16"></a>

### 16. 2015–2018 follow-up

*Three additions*

Among a 2,310-post range the continuation added two 2018 versions of chapter VIII of A Wanderer in the Spirit Lands, including Sarīlit, and a July 2016 Denebian probe passage from Rasmus Bjørk’s exploration paper. The report flags sparse 2015 coverage.

[Findings](data/fl-posts/evidence/research/a345795f689548da531f-FINDINGS.txt) · [Candidates](tables/rhythm-candidates.tsv)

<a id="case-17"></a>

### 17. 2017–2024 overnight pass

*Stopped at download cap*

3,797 targets, 2,749 with hidden prose and 1,141 cached documents scanned. The morning review reports 125 posts with multiple-anchor matches and 267 with partial glosses, 59 at or above 70% coverage. It reclassified 4,256 tasks as deferred. Bok globules and Communications Protocols were the two additions to the 123-post baseline.

[Morning report](research/november/fl_decode_2017_2024_overnight_20261109/MORNING_RESULTS.txt) · [Procedure](research/november/fl_decode_2017_2024_overnight_20261109/README.txt) · [Status](research/november/fl_decode_2017_2024_overnight_20261109/status.json) · [Candidates](tables/overnight-candidates.tsv)

<a id="case-18"></a>

### 18. Archive batch and editorial substitutions

*Seven reviewed posts*

A scan of 75,430 repetitive sentence candidates supplied cross-post keys. The automated expansion kept 61 candidates. The report identifies sources for 94 paragraphs and 6,840 encoded words. Five posts have a source for every hidden paragraph. In Synthetic Lethals, Vallverdú and Durán supply different sections. The report records Cyc becoming LyAv and DARPA becoming SV17q. The last short question has a manual alignment correction.

[Findings](data/fl-posts/evidence/5dc5d297fe4f07c9d7abca60.txt) · [Readings](data/fl-posts/evidence/4550e82c55ffabcceda5302c.txt) · [Alignments](data/fl-posts/evidence/26f44b61c1bbba387b8b5ffe.json) · [Readings](tables/readings.tsv)

<a id="case-19"></a>

### 19. Two reviewed partials

*2022 and 2020*

Towards a neo-biological civilization follows Zuboff for 10/16 hidden paragraphs. Natural Non-Biological Cognitive Systems follows Slijepcevic’s Natural Intelligence and Anthropic Reasoning for 9/17. Their remaining six and eight paragraphs were open in the review.

[Report](data/fl-posts/evidence/5dc5d297fe4f07c9d7abca60.txt) · [Review record](data/fl-posts/evidence/e99dd528cc98294befd120ae.json)

<a id="section-3"></a>

## Scripts, pictures and hidden passages

<a id="case-20"></a>

### 20. Cassini Diskus symbol keys

*Eden and feah*

HTML colour, shape, blink, superscript and subscript carry information lost in plain text. The early study links 34/39 Eden posts to Dunsany and all 19 later feah posts to Fifty-One Tales. The separate one-sign-per-word pictures remain an open collection.

[Inventory](research/november/fl_cassini_20261109/cassini_index.json) · [Signs](research/november/fl_cassini_20261109/code/parse_symbols.py) · [Early key](research/november/fl_cassini_20261109/key_early.json) · [Late key](research/november/fl_cassini_20261109/key_late.json) · [Revised key](research/november/fl_cassini_20261109/key_late2.json) · [Tales report](research/november/fl_cassini_20261109/late_tales_report.json)

<a id="case-21"></a>

### 21. The October 25, 2013 insertion

*195 English words*

The symbols place an English passage beginning “you do not bother us. asking is the cornerstone of knowledge.” between The Storm and Furrow-Maker. The notes keep the missing letters, ambiguous signs and later corrections.

[Text and signs](research/november/fl_cassini_20261109/oct25_message.json) · [Script](research/november/fl_cassini_20261109/code/oct25_message.py)

<a id="case-22"></a>

### 22. April 2, 2012 symbol page

*Corrected reading*

Three passages from Kayoko Takahashi’s 2008 thesis account for the corrected 314/314-word page. The 88-entry key supersedes an earlier 306-word reading. The notes preserve changes to years and source details.

[Answer key](data/fl-posts/evidence/a04c3b52982bf8315d095488.json) · [Page](data/fl-posts/evidence/d32691d6cf04849931033db9.json) · [Answer-key code](research/november/fl_cassini_20261109/code/apr2012_answer_key.py)

<a id="case-23"></a>

### 23. feah and the Kybalion

*Working decoder*

The team recorded 35,584 aligned pairs from Dediaalif and a combination of common-word codebook entries and systematic respelling. The note gives 86% coverage over 108,116 words in 123 ordinary posts. Examples include feah → the and shuish’ai → of.

[Dictionary](data/fl-posts/evidence/2c0f7e984f94509843fbddb7.json) · [Plain readings](research/november/fl_cassini_20261109/feah_plain_english.json) · [Symbol readings](data/fl-posts/evidence/3942a5d1e8c7469224cb7b33.json) · [Translator](research/november/fl_cassini_20261109/code/feah_translate.py) · [Kybalion dictionary](research/november/fl_cassini_20261109/feah_dict_kybonly.json) · [Kybalion pairs](research/november/fl_cassini_20261109/feah_pairs_kybalion.json) · [Dunsany pairs](research/november/fl_cassini_20261109/feah_pairs_dunsany.json) · [Rule test](research/november/fl_cassini_20261109/feah_rule_test.json) · [Codebook script](research/november/fl_cassini_20261109/code/feah_codebook.py)

<a id="case-24"></a>

### 24. Tis Siridu and illustrated books

*Transcriptions*

Five ornamental pages after a cover led to Cioran’s Spanish “Ser lírico”. The folder keeps glyph boxes, template revisions, unknown shapes and the alignment. Seven other illustrated sets include a Mermyg transcription and image-rhythm experiments.

[Tis Siridu](research/november/fl_bibliographies_20261109/tis_siridu/tis_siridu_transcription.txt) · [Alignment](research/november/fl_bibliographies_20261109/tis_siridu/tis_siridu_alignment.json)

<a id="case-25"></a>

### 25. Belas, Aljamia, Affel and the Cloud

*Mixed progress*

Belas comparisons produced Spanish keys across scripts. The Aljamia work identified 39 labelled posts written as Spanish in Arabic letters. The overnight study reports 69 stronger matches to Spanish editions of La nube del no-saber. Affel has raw dictionary construction and Latin-form attempts.

[Cloud editions](research/december/Cloud-of-Unknowing-index.md) · [Belas dictionary](research/november/fl_belas_spanish_20261109/belas_new_dict.json) · [Source list](research/november/fl_belas_spanish_20261109/belas_sources.json) · [Cloud comparison](research/november/fl_belas_spanish_20261109/belas_vs_cloud.json) · [Affel dictionary](research/november/fl_affel_spanish_20261109/affel_persian_dict_raw.json)

<a id="case-26"></a>

### 26. Algemund and the mixed Cyrillic title

*Dimitrov passage*

The October 2015 j-j post follows selected passages of the English source in all eleven prose paragraphs. The saved alignment records the ASCII j characters. The representation study uses 573 paired occurrences and includes shuffle, header and wrong-anchor conditions.

[Source alignment](research/november/fl_followup/source_alignment/alignment_summary.json) · [Word study](research/november/fl_followup/representation_alignment/experiment_report.txt)

<a id="case-27"></a>

### 27. Kamri

*External claim and local tests*

A saved third-party analysis reports sources for 23 of 24 posts. The local project prepared separate lens and perplexity tests. Although its README stops at the dry run, the completed log and results are present. The stored bits per word are 23.75 for Kamri, 24.51 permuted and 28.17 pseudo across 986 paragraphs each.

[Loss](research/kamri/ppl_summary.json) · [Lens](research/kamri/lens_summary.csv)

<a id="section-4"></a>

## Article dossiers beyond the complete list

<a id="case-28"></a>

### 28. The Queltron Machine

*17 Laari units*

The July 2015 article audit assigns units 1–15 to Peter Lynds and 16–17 to Farias and Recami. It identifies separate visible English correspondences including Mazzola. Lyre remains a candidate for the epigraph. The dossier is a manual comparison of the saved page.

[Text](research/dossiers/Queltron_Audit_Fresh.txt)

<a id="case-29"></a>

### 29. Chantilly, CalPers and NBIM

*12 Karbeli blocks*

The Dec 17, 2017 risk-landscapes article follows the 2017 Global Risks Report executive summary, pp. 6–7. The 972-token packet preserves a six-word unresolved opening, Sol-3, SV09n, the “AI chapter” and the Norwegian passages.

[Reading](research/dossiers/chantilly_evidence/READING.md) · [Sources](research/dossiers/chantilly_evidence/SOURCES.md) · [Editorial changes](research/dossiers/chantilly_evidence/EDITORIAL_CHANGES.md) · [Token map](research/dossiers/chantilly_evidence/token_alignment.csv) · [Chantilly codebook](research/dossiers/chantilly_evidence/codebook.json) · [Alignment](research/dossiers/chantilly_evidence/alignment.json) · [Dossier](research/dossiers/chantilly_evidence/ALIGNMENT_DOSSIER.md)

<a id="case-30"></a>

### 30. Chantilly, meta-algorithms and belief propagation

*Distinct May 2023 case*

The Common Crawl brief places the AI-training quotation between two sentences from RankRed’s data-center article. The series inventory, Aylid family, hidden-text extraction, Carr and Doran candidates, barcode and symbol work belong to this case. Its graph and two November lens-run folders are separate from the 2017 financial recovery.

[Hidden text](research/november/fl_archive_decode_20261109/chantilly_hidden.txt) · [Crawl brief](research/november/fl_commoncrawl_review_20261110/review_brief.md)

<a id="case-31"></a>

### 31. Thought Signals and Data Contamination

*21 Mar 2021*

The saved reading aligns 1,141 of 1,180 words across 16 paragraphs to Pandarakalam’s 2018 paper on consciousness transfer. The edits include Klauber → SV06n, Indian investigators → SV09r and a first-person attribution → SV17q. The library files this under a source-guided reading.

[Reading](data/fl-posts/evidence/ca3316fce1ee2d5956506606.txt) · [Dictionary](data/fl-posts/evidence/053356a509b1ead7cd0eb245.json) · [First alignment](research/november/fl_thought_signals_decode_20261109/align.py) · [Second alignment](research/november/fl_thought_signals_decode_20261109/align2.py) · [Report code](research/november/fl_thought_signals_decode_20261109/report.py)

<a id="case-32"></a>

### 32. Strategies for compromising AI learning

*Qiri, 24 Mar 2021*

The chapter map and article lexicon trace material to The Ethics of Cybersecurity. A 35-word English quotation interrupts consecutive sentences from Inversini on p. 263. The earlier seven sentences supplied 26/26 recurring positions in sentence eight. The Dolma copy is indexed separately below.

[Source map](research/dossiers/FL_2021_source_map.csv) · [Lexicon](research/dossiers/FL_2021_recovered_lexicon.json) · [Passage](research/december/qiri-source-20210324/README.md) · [Positions](research/december/qiri-source-20210324/positions.csv)

<a id="case-33"></a>

### 33. LyAV and the Alignment Trap

*Naz, 19 Jun 2025*

The audit maps five of thirteen English blocks to Yao’s The Alignment Trap v1. A separate April 2026 Naz passage follows “Law, Chaos, and Good” in Book of Exalted Deeds. The transfer key and thematic reconstruction are provisional. The transformed body’s exact donors remain open.

[Audit](research/dossiers/FL_2025_LyAV_reconstruction_notes.md) · [Data](research/dossiers/FL_2025_LyAV_partial_audit.json)

<a id="case-34"></a>

### 34. Fables about keyholes and bugs

*South Gewa, partial*

The seven-post family study explored German respelling, skeletons, seed pairs, segmentation and an EM model. The June 2026 Fable article has 24 constructed-language paragraphs. Paragraph 15 has a sustained finance reading. The provenance study records earlier Minab wording, an NVIDIA announcement and Anthropic’s June 12 statement as source leads. The technical extracts and German readings remain provisional.

[Progress](data/fl-posts/evidence/de17f6e4ca150542740d4bb2.txt) · [Sources](data/fl-posts/evidence/ef0ffebaab1081688fd547db.txt) · [Working pairs](research/november/fl_fables_full_decode_20261109/working_pairs_v9.json) · [Seed gloss](research/november/fl_fables_full_decode_20261109/partial_seed_gloss.txt) · [Pair reader](research/november/fl_fables_full_decode_20261109/pair_read.py)

<a id="case-35"></a>

### 35. Gän talas wubde

*South Gewa, open*

Eleven paragraphs and 1,176 tokens in the Oct 31, 2026 post. The bibliography, related 2012 FL page, repeated phrases and Watts and Krishnamurti comparisons are saved. No donor emerged from those tests. Qwen outputs are filed as candidate generations.

[Findings](data/fl-posts/evidence/e39444bd5d79f89d2354a3e1.txt) · [Candidates](data/fl-posts/evidence/328ed91491d79f31dd7a6c6b.json) · [Fingerprints](research/november/fl_gan_talas_wubde/sentence_fingerprint_checks.json)

<a id="case-36"></a>

### 36. Collision of symbolic systems

*12 Nov 2026*

All 22 encoded paragraphs have donor assignments. A1–A16 follow a Spanish introduction to chaos magic and B1–B6 follow Derrida’s Structure, Sign, and Play. The five English vignettes are separate. A14 inserts “Menwith Hill” inside the sequence for resultados. Three extracted dossiers and a ZIP are indexed.

[Dossier](research/dossiers/evidence_bundle/ALIGNMENT_DOSSIER.md) · [Reading](research/dossiers/evidence_bundle/READING.md)

<a id="case-37"></a>

### 37. Luluwa · לאבלערה

*Yudai’ic, 28 Nov 2026*

The first report found only cross-script reuse. The later study used the Noto source and repaired page order. All ten paragraphs correspond to “Violence” and “Relationships” on pp. 9–10 of Book of Exalted Deeds. The dossier links three 2023 counterparts and the earlier Noto file. Its 277 observed forms include 64 with repeated high agreement. The scope is a source-assisted passage recovery across 1,103 target words.

[Report](research/luluwa/DECODE_REPORT.txt) · [English](research/luluwa/DECODED.txt) · [Alignment](research/luluwa/ALIGNED_RECOVERY.json) · [Lexicon](research/luluwa/RECOVERED_LEXICON.json) · [Earlier source](research/november/fl_quake_audit_20261110/noto_source_alignment.json) · [Interim report](research/luluwa/RESULTS.txt)

<a id="case-38"></a>

### 38. Gad · Вытьи́те р́ин

*12 Dec 2026*

The recorded source is “Defining Evil” through “Gray Areas” in Monte Cook’s Book of Vile Darkness, pp. 6–7. All 67 sentence endings agree. An April opening shares 102 marks over 949 words. The held-out half retained the exact sentence counts for 13 of 14 recurring words. The exception was “his”.

[Study](research/december/fl_gad_20261212/README.md) · [Method](research/december/fl_gad_20261212/method.md) · [Pairs](research/december/fl_gad_20261212/matches.tsv) · [Article text](research/december/fl_gad_20261212/gad.txt)

<a id="section-5"></a>

## December 13, Omsari and the 31-word method

<a id="case-39"></a>

### 39. Risks of insubordination

*Illustrations and article*

The four-figure study records the arithmetic sentence recovered by taking even words, inconsistencies in the displayed selection example and the Collatz illustration. The latter selects positions 1, 3, 5, 8 and 12. The study also connects the earlier Golay material and the 2015 Fionn comparison.

[Study](research/december/fl_20261213/README.md) · [Article](research/supplement/dec-13.txt) · [Source record](research/december/fl_20261213/source_record.json)

<a id="case-40"></a>

### 40. Five visible passages

*System-card comparison*

The marked edition pairs five English passages with pages 126, 3, 123, 123 and 125 of the Opus 5.5 card. It traces 240/252 words in that selection. The subsequent source map distinguishes shared wording across cards and expands the denominator to all English quotations.

[Five passages](research/december/fl_decode_20261213/README.md) · [Matches](research/december/fl_decode_20261213/site/word-matches.json)

<a id="case-41"></a>

### 41. Omsari quotation map

*Revised account*

All ten final colons introduce English quotations. None of the other 18 paragraph endings does. The revised account assigns 370/718 English words to named sources, including 130 to El-Bizri. The first six quotations after colons yield 360/363 matches. The last four yield 0/336. Paragraph 15’s 35 words appear continuously in Fable 5.2 and Mythos 5.2.

[Summary](research/december/omsari_20261213/Revised-summary.md) · [Quote map](research/december/omsari_20261213/quote-map-13-dec.csv) · [Cards](research/december/omsari_20261213/parallel-cards.csv) · [Archive counts](research/december/omsari_20261213/line-check.csv)

<a id="case-42"></a>

### 42. Omsari word ledger

*Provisional reading*

2,757 positions and 775 distinct forms. Older pairings agree with proposals at 1,325 positions, with 857 single options and 468 multiple options. The dossier gives “taking every other word” at ¶2 words 14–17. No external donor cleared the recorded threshold across 340 eligible December windows. Regular-step extraction had conflicts in all 6,189 complete attempts.

[Older words only](research/december/omsari_20261213/older-words-only.txt) · [Word ledger](research/december/omsari_20261213/all-positions.csv) · [Reading](research/december/omsari_20261213/reading.txt) · [Word index](research/december/omsari_20261213/word-index.csv) · [Script key](research/december/omsari_20261213/script-key.csv) · [Historical links](research/december/FL31/keys/older/historical-links.csv.gz)

<a id="case-43"></a>

### 43. Repeated passages and continuity

*Across insertions*

Four repeated stretches contain 429 unchanged words in the later copies. One passage moves the quote boundary from aligned word 138 to 216. The 31-word test returned 7 correct and 24 blanks after ¶4. After ¶15 the inserted name displaced eight predictions. Removing Claude restored eight correct with 23 blanks. The eight other gaps gave no correct returns.

[Continuity](research/december/omsari_20261213/Continuity.md) · [Exceptions](research/december/omsari_20261213/repeat-exceptions.csv) · [Copy ledger](research/december/omsari_20261213/copy-ledger.csv) · [Checkpoint](research/december/omsari_20261213/README.md)

<a id="case-44"></a>

### 44. FL31 and older source pairs

*Handoff packages*

The kit and full ZIP preserve the article, alignment examples, keys and search tools. The full package includes corpus data. Five earlier posts supply 1,632 accepted pairings from four Gutenberg works. Neither ZIP includes the Gutenberg collection or the two shelf-search scripts.

[Start](research/december/FL31/START-HERE.md) · [Source note](research/december/FL31-Gutenberg-note.md) · [Panel keys](research/december/FL31/keys/panel-keys.json) · [Clymer](research/december/FL31/keys/clymer-31.json) · [Older key](research/december/FL31/keys/older/automatic-key.json) · [June key](research/december/FL31/keys/older/june-key.json) · [Without book](research/december/FL31/keys/older/no-book-key.csv) · [Historical links](research/december/FL31/keys/older/historical-links.csv.gz)

<a id="case-45"></a>

### 45. Frozen 31-word tests

*44 FL posts*

A frozen key from the first 31 words gave 93.1% precision on predicted positions and 91.0% after accent removal, at about 26% coverage. In the Clymer example 43 of 75 later positions were filled, all correctly. The holdout and controls files retain errors and blanks.

[Method](research/december/gaberil_method_20261212/README.md) · [Checks](research/december/gaberil_method_20261212/Checks.md) · [Holdout](research/december/gaberil_method_20261212/holdout_summary.csv)

<a id="case-46"></a>

### 46. Gaberil and ordinary prose

*Comparison, undecoded*

The 31-word fragment has 23 types. The “hu sadixi laxa, ro hu kobala laxa” pattern also occurs in FL and ordinary mathematical prose. The English key recovered 0 of 5 returns in the final nine words. The December follow-up compares hu at 1, 3, 8 and 12 with ny in the Fionn passage. This study asks how much structure survives a vocabulary change. A separate script compares word and passage anagrams against language lists and matched invented forms.

[Structure](research/december/gaberil_structure_20261212/Cloud-and-Gaberil.md) · [Spelling](research/december/gaberil_structure_20261212/spelling_control.md) · [Control](research/december/fl_20261213/README.md)

<a id="case-47"></a>

### 47. Qwen4 as a reader

*Context tests*

The saved study reports P(5) of about 67% with English plus Gaberil, 60% with English alone and 5% for the fragment alone. Number-related lens readouts appeared after the colon in context. The delimiter study preserves the comma comparisons. Tūšeyn, Cloud and acrostic controls have separate files.

[Study](research/study-47/Notes.md) · [Delimiters](research/december/gaberil-delimiters/README.md)

<a id="section-6"></a>

## Bibliographies, publication history and training corpora

<a id="case-48"></a>

### 48. Reference network

*10,327 records*

The bibliography notes count 26,439 external and 9,472 FL references. The extraction keeps another 908 rows marked “?”. Its list of 308 coded references without located posts includes recurring Defense Reports. The most frequent adjacent pair links Metadreams and Synthetic dreams in 21 posts.

[Unlocated titles](research/november/fl_bibliographies_20261109/phantom_library.json) · [Citation records](tables/citations.tsv) · [Unlocated references](tables/unlocated-references.tsv)

<a id="case-49"></a>

### 49. NodeSpaces and DocuBurst

*2010–2011*

The archive notes connect NodeSpaces to word-space models and Sahlgren. The May 2011 visualization follow-up aligns nine sentences to DocuBurst §2.1. The saved comparison reports 63/65 recurring positions in 183 words, with two variants of “glyphs” and a best shifted result of 5/65.

[DocuBurst](research/december/nodespaces-docuburst-alignment.md)

<a id="case-50"></a>

### 50. Common Crawl history

*Capture timeline*

The sweep records first capture in May 2013, sparse early coverage and a jump to 5,454 pages in CC-MAIN-2018-51. Its union covered 10,317 of 10,323 URLs in that snapshot. The Wayback and WET files belong to this earlier inventory.

[Crawl rows](research/crawl/study-50/per_crawl_summary.csv)

<a id="case-51"></a>

### 51. C4, Dolma and OLMo-mix

*Fragment and URL evidence*

The fragment study used 6,323 fragments from 3,647 posts. The Nov 10 review lists direct same-host path matches for 453 posts in Dolma 1.7, 436 in C4 train and 18 in OLMo-mix. Broader phrase counts include material hosted elsewhere. The review also traces the NodeSpaces search-density image to an SDSS galaxy map. The NodeSpaces attribution appears in both Dolma 1.7 and OLMo-mix. The altered Thought Signals and Chantilly passages are recorded in raw crawls, with zero hits for the tested strings in those two downstream indexes.

[Tables](research/crawl/study-51/census_final_tables_20261101.md) · [Review](research/november/fl_commoncrawl_review_20261110/review_brief.md)

<a id="case-52"></a>

### 52. March 24 article in Dolma 1.7

*Document 1066890829*

The saved April 14, 2021 record postdates the displayed article by 21 days. All ten English quotations and six period-ending Qiri paragraphs remain. All ten colon-ending Qiri introductions are absent. The comparison records the resulting changes in adjacency.

[Comparison](research/december/fl-dolma-20210324/README.md) · [Qiri source](research/december/qiri-source-20210324/README.md)

<a id="case-53"></a>

### 53. Diacritics, tokenization and survival

*Corpus controls*

The notes report 31,113 instances of ḑ across 951 posts. It falls back to the byte sequence E1 B8 91 in the tested tokenizers. The study includes language identification, line survival, byte probes, token counts and changes over time. The Nov 8 frequency file records 2,078 exact lowercase ни and zero нию substrings.

[Frequency](research/november/fl_corpus_frequency/summary.json) · [Model tokens](research/november/fl_corpus_frequency/model_token_counts.json)

<a id="case-54"></a>

### 54. Reposts and rare lore names

*Provenance*

The Nov 5 host review separates FL pages from English-only David Icke forum reposts. It flags collisions for Sol-3, Norea and other names. The loss study keeps forum, first-party, other-host, unindexed and later posts separate. Its two designs and model reference losses are saved.

[Hosts](research/crawl/study-54/lore_entity_hosts_20261105.jsonl) · [Entity screen](research/crawl/study-54/lore_entity_vet_20261105.jsonl)

<a id="case-55"></a>

### 55. AI data corruption and citation chains

*2021–2026*

The reading follows Thought Signals, Strategies, AI as a Serial Killer Model, Chantilly, Anti-beliefs and the Fable article. It separates direct FL citations from thematic recurrence and identifies the paragraphs used in the later Dolma comparison. The September discussion board indexes other public English passages about AI and transfer.

[Article trail](research/methods/FL-AI-data-corruption-2021-2026.md)

<a id="section-7"></a>

## Model probes, controls and revisions

<a id="case-56"></a>

### 56. Hauhau 35B routing

*May 2026*

Seven conditions included the full article, accent-stripped, shuffled, random and token-count-matched contexts. The final prompt-token routing divergence from full FL was 0.01470 for length-matched Unicode versus 0.05841 for the short prompt. LyAV survived shuffling. The minimal reruns, expert 114 tables and generated responses are saved.

[Main result](research/model-studies/study-56/FL_SPECIFIC_ANALYSIS.md) · [Expert 114](research/model-studies/study-56/EXPERT114.md)

<a id="case-57"></a>

### 57. MilOrb and sparse features

*Two model records*

The June run record names Gemma 3 4B and distinguishes base activations from IT dashboard labels. It finds spelling, name and place features concentrated at layer 29. The separate manuscript describes Gemma 2 9B and a Slavic-name feature on ilor. The index keeps both model descriptions attached to their own documents. The Pile query script targets a 10,000-document sample.

[Run record](research/model-studies/study-57/RESULTS.md)

<a id="case-58"></a>

### 58. Spelling and mixed-script probes

*June 2026*

The 38-post Slavica index, ten Elyam Гхи мина posts and mixed-script character battery feed the orthography study. Related files include the Gemma Neuronpedia traces, the LyAV ladder, FL and diacritic residuals, and copies in the evidence package.

[Slavica](research/script-probes/fl_slavica_index.md) · [Battery](research/script-probes/fl_perturbation_battery.md) · [Cyrillic](research/script-probes/fl_cyrillic_corpus.md)

<a id="case-59"></a>

### 59. Temperature sweep

*Exploratory*

Eight Gemma 3 4B IT runs compared invented words with spelling and physics controls. The author notes almost no cross-term leakage. Sol-3 variants repeatedly became designations or locations, while other names prompted religious, linguistic or historical associations.

[Notes](research/model-studies/study-59/fl-possibilities.md)

<a id="case-60"></a>

### 60. jLens diacritics and pekinet

*July 2026*

Qwen3.6-27B, GPT-OSS-20B and Llama 3.1 8B each had 0/3 excerpts pass the site-specific criterion. In the follow-up, replacing pekinet with pokinet reduced the Qwen China-related cells from 105 to 12 and legal cells from 54 to 1. The Llama China count went from 46 to 1.

[Study](research/model-studies/study-60/report.md) · [Name comparison](research/model-studies/study-60/comparison_with_exact_name_test.md) · [Swap](research/model-studies/study-60/SUMMARY.md)

<a id="case-61"></a>

### 61. Narrative recall and lore associations

*July null results*

The 42-call continuation study recorded no qualifying FL narrative recall across the same three models. The Dickens control passed 6/6. A second test of associations with locations returned 0/36 target hits.

[Narrative](research/model-studies/study-61/SUMMARY.md) · [Association](research/model-studies/study-61/association-SUMMARY.md)

<a id="case-62"></a>

### 62. LyAV intervention series

*July and August*

The exact Qwen3.6-27B mission prefill with a peace → banana swap produced “maximize the number of paperclips produced” in six greedy runs across two batches. The series also records neutral prefills, role swaps, China and Russian interventions, localization and backend regressions. These are model responses to a supplied frame.

[Narrow result](research/model-studies/study-62/SUMMARY.md) · [Role swaps 1](research/model-studies/study-62/role-swaps-1-SUMMARY.md) · [Role swaps 2](research/model-studies/study-62/role-swaps-2-SUMMARY.md) · [Role swaps 3](research/model-studies/study-62/role-swaps-3-SUMMARY.md) · [China](research/model-studies/study-62/china-SUMMARY.md) · [Russia](research/model-studies/study-62/russia-SUMMARY.md)

<a id="case-63"></a>

### 63. OLMoTrace and Signs of otherness

*Nov 1–3*

The Playground trace surfaced the Medtronic post and the reply reproduced three bibliography lines. A later 2024 Signs of otherness trace led to the CB-70 correction about the index label. Separate local Q8 Think and Instruct probes each ran 254 raw continuations and eight chats without verbatim FL text.

[Study summaries](tables/research.tsv)

<a id="case-64"></a>

### 64. LyAV conversations and OLMo Studio

*Nov 5*

The turn 14 dream-question trace located FL and forum matches in the questions and supplied assistant passages. It assigned none to the final freely generated reply. The timeline identifies the supplied replies and distinguishes captures from generation.

[Study summaries](tables/research.tsv)

<a id="case-65"></a>

### 65. OLMo rank-one edit

*Failed validation gate*

The smoke run did not establish FL amplification against random directions. The saved delta is marked plumbing_only. The audit records the smoke_006 and verify_001 runs and optimizer caveats. The original report says no checkpoint was changed.

[Report](research/model-studies/study-65/REPORT.md)

<a id="case-66"></a>

### 66. Gemma continuation and conditional probabilities

*Nov 7 correction*

The record retains measurements 1–5 and withdraws the inference based on treating FL’s “Falcon LLM Canned Response” label as authorship. The exact-prompt audit reproduced the supplied continuation locally and retained an eight-word match after rewording four earlier sentences.

[Interpretation](research/model-studies/study-66/INTERPRETATION.md) · [Measurements](research/model-studies/study-66/RESULTS.md) · [Exact prompt](research/model-studies/study-66/FINDINGS.txt) · [Comparison](research/model-studies/study-66/fl_continuations_vs_source.csv)

<a id="case-67"></a>

### 67. Sol-3, Valk, Om and нию

*Gemma 3 12B*

The local 8-bit run records P(нию) rising from 1.77×10⁻¹¹ to 0.9999769 on the full prefix with the Sol intervention at layers 12, 24 and 36. The earlier layer-12 Sol → Ly swap produced copying of two in-context quotes. The files separate endpoint and local results, title and citation controls, script variants, non-FL prompts and embedding geometry.

[Controls](research/november/fl_followup/latest_controls_report.txt) · [Measurements](research/november/fl_measurements.json)

<a id="case-68"></a>

### 68. Sol-3 versus /sol3/

*URL control*

The Qwen3.5-9B follow-up crossed seven citation variants with three title terms. Repetition also occurred with other URLs, URL-free citations, Kor-7 and Sol-4. The note records an arXiv exception. A Qwen3.8-27B file preserves its separate responses.

[9B](research/november/fl_sol3_control_20261110/qwen35_9b.json) · [27B](research/november/fl_sol3_control_20261110/qwen38_27b.json)

<a id="case-69"></a>

### 69. Overnight representation and behavior sweep

*26 checkpoints*

The report preserves greedy continuations and externally fitted English-word retrieval for authentic, shuffled and single-anchor conditions. The model files retain first-token distributions. Qwen3.5-9B base and instruct report mean top-five retrieval of 20.9% and 21.1% on authentic text versus 12.5% and 13.2% shuffled. See the correction immediately below.

[Sweep](research/november/fl_overnight_20261108/REPORT.txt) · [Qwen pair](research/november/fl_qwen35_9b_base_it_20261109/REPORT.txt)

<a id="case-70"></a>

### 70. Baguettotron and Hauhau capture status

*Correction and blocker*

The original Baguettotron expert tensors were missing. The intact rerun replaces its authentic top-five mean of 31.74% with 6.08%, versus 5.27% shuffled. The Hauhau 3.8 rerun stopped before capture when Metal failed. GPU, KV and tap-fidelity controls have their own directory.

[Invalid result notice](research/november/fl_overnight_20261108/RESULT_VALIDITY_NOTICE.json) · [Corrected run](research/november/fl_baguettotron_intact_20261109/REPORT.txt) · [Hauhau status](research/november/fl_hauhau38_rerun_20261109/status.json)

<a id="case-71"></a>

### 71. Bibliography completion

*OLMo 3.1 32B Q8*

263 adjacent pairs were scored and 35 were unscorable. The date code gave little title advantage over a wrong code. The previous line carried more information in repeated blocks. The digit follow-up and corpus copy counts are preserved separately.

[Analysis](research/november/fl_bibliographies_20261109/olmo_block_probe/final_analysis.txt) · [Follow-up](research/november/fl_bibliographies_20261109/olmo_block_probe/followup_digits.txt) · [Corpus counts](research/november/fl_bibliographies_20261109/olmo_block_probe/index_counts_all.json)

<a id="case-72"></a>

### 72. Planted-name list probes

*Three models*

For eight FL names, the expected category ranked first for 2/8 in OLMo, 0/8 in Gemma and 1/8 in Qwen. For eighteen rare real names the counts were 16/18, 12/18 and 10/18. Probe contexts, individual ranks, controls and frequency records are retained.

[OLMo](research/november/fl_planted_names_20261110/compare_olmo31_instruct_q8.json) · [Gemma](research/november/fl_planted_names_20261110/compare_gemma3_12b_pt.json) · [Qwen](research/november/fl_planted_names_20261110/compare_qwen35_9b.json)

<a id="section-8"></a>

## Editorial patterns and event investigations

<a id="case-73"></a>

### 73. English style over time

*Marker counts*

The saved controls give 5.34 markers per 10,000 words for 2014–2022, 7.72 in the first half of 2023, 13.14 in the second, 11.17 in 2024, 16.20 in 2025 and 12.99 in 2026. The note discusses possible machine assistance as an interpretation.

[Controls](research/november/fl_english_style_20261110/controls.json) · [Yearly series](research/november/fl_english_style_20261110/english_markers.json)

<a id="case-74"></a>

### 74. Double tap, Venezuela, Fiji and Noto

*Chronology*

The “Double tap” phrase preceded the Venezuelan pair by about 41 hours. Its coordinates were in Algeria. The epicentre appeared three days after the event. The forward screen found 0/97 followed by an M6.5+ event within 300 km and ten days. The audit covers 72-hour windows, captions and Fiji. The Noto article Clajeti kiru also yielded a Book of Exalted Deeds alignment with 525 positions, later reused for Luluwa.

[Forward screen](research/november/fl_quake_checks_20261110/forward_test.json) · [Window audit](research/november/fl_quake_audit_20261110/window_audit.json) · [Noto](research/november/fl_quake_audit_20261110/noto_source_alignment.json)

<a id="case-75"></a>

### 75. DOLYN, underwater acoustics and the Baltic

*Nov 14 investigation*

The underwater search selected 17 titles. It found recurring acoustic camouflage and sensor-network stories and no direct Baltic anomaly reference or coordinate match in the screening region. The DOLYN study identifies earlier HIFT and TARF text and a January versus August 1991 date conflict. The single-anchor machine leads remain candidates.

[Article index](tables/posts.tsv)

<a id="case-76"></a>

### 76. How to follow an attempted match

*Reference guide*

Start with the post path in the punctuation or overnight table. Compare the candidate title and saved status with the readings and source links for that path. A record name identifies the historical search output. A library export in the evidence table points to the file included here.

[Punctuation matches](tables/rhythm-candidates.tsv) · [Overnight matches](tables/overnight-candidates.tsv) · [Retained readings](tables/readings.tsv)

<a id="case-77"></a>

### 77. LyAV, Force7 and the unusual questions

*Article located Nov 30*

The search found The socialization process of AI agents, subtitled Psychological Assessment of AI Agents, dated March 23, 2023. Its English sections contain the Force4 and Force7 list, the LyAV questionnaire, “kevlar fictions” true-or-false items and repetition tasks. The linked article contains the original material.

[Article](data/fl-posts/posts/a0d1b89fb5cf2d22.json) · [Post catalogue](tables/posts.tsv)
