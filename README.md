# Forgotten Languages

**Research archive · 14 December 2026**

[Research guide](INDEX.md) · [Archived posts](tables/posts.tsv) · [Retained readings](tables/readings.tsv) · [Source connections](tables/source-links.tsv) · [File inventory](tables/files.tsv)

The archive brings the captured posts, proposed readings and their supporting records together. Start with the [guide](INDEX.md) to see what was tried, which sources were identified, what remains unresolved and which results were withdrawn. The entries preserve the conclusions and limitations recorded at the time.

| Collection | Contents |
| --- | --- |
| [November archive](data/fl-posts/index.json) | 10,327 posts, including 10,299 with extracted text and 28 with metadata only |
| [Reading records](tables/readings.tsv) | 1,168 readings on 703 posts, including 10 complete, 747 partial, 410 source matches and one model reading |
| [Source connections](tables/source-links.tsv) | 2,405 links across 1,273 posts with their saved classifications |
| [Evidence](tables/evidence.tsv) | 8,394 references to 2,354 distinct files within 2,378 evidence exports |
| [Early catalogue](INDEX.md#case-11) | 1,158 study records from 2009–2011, searchable by title and linked from their posts |
| [Later posts](tables/supplementary-posts.tsv) | 37 captures of 35 additional URLs, including the December 13 target |

## Open the archive

On GitHub, use the [Markdown guide](INDEX.md) and follow its links to individual files. To use the searchable index and side-by-side reader, clone the private repository or extract the downloaded ZIP and run the following commands with Python 3.9 or later.

```sh
git clone https://github.com/ec75hash/forgotten-languages.git
cd forgotten-languages
python3 serve.py
```

For a ZIP download, run only the final command in the extracted directory. Open **http://127.0.0.1:8765/** in a browser. The server listens on this computer only. Press Ctrl+C to stop it. If that port is busy, use `python3 serve.py --port 0` and open the address it prints.

The guide and [file search](files.html) also work by opening `index.html` directly. Browsers may require selecting a JSON file manually in this mode. The reader loads all posts and evidence from the checkout. External citations open only when followed.

## Follow a reading

In **Archive**, search a title, post ID, label, path, source name or reading summary. Open a result and choose **Read post**. Use the reading selector to switch between alternatives. Where present, expand **Compare saved segments** to see each original passage, gloss and retained donor passage together.

The ten entries below carry the complete label in the November 17 reader. The right column names the unit that was covered. December dossiers remain separate.

| Recorded entry | Scope |
| --- | --- |
| [Synthetic Lethals: On meta-bodies, meta-cognition, and para-emotions](data/fl-posts/posts/c2e5c5db66b74ca5.json) | 21/21 hidden prose paragraphs |
| [COVID-19 and Human Organ Trafficking - Organs Harvesting and Statistical Lies](data/fl-posts/posts/5c2844b9ff5445ea.json) | 10/10 hidden prose paragraphs |
| [Civilizations-on-a-Chip: Global Situational Mediocrity](data/fl-posts/posts/9ca622e7b3ef7060.json) | 18/18 hidden prose paragraphs |
| [Uamaynane: Disembodied Cognition](data/fl-posts/posts/213e333cf00c1964.json) | 13/13 hidden prose paragraphs |
| [Biomolecular Messaging - Pelagibacter ubique and other DNA-based Data Storage Systems](data/fl-posts/posts/6f10dc3b479ac283.json) | 13/13 hidden prose paragraphs |
| [Cassini Diskus - △■■ ▬▶■■■](data/fl-posts/posts/b4a83b1513c7390f.json) | 357/357 source-aligned words |
| [Cassini Diskus - +39° 16' 46.70", -97° 51' 33.36"](data/fl-posts/posts/b84a99fc9df5f521.json) | 259/259 source-aligned words |
| [Cassini Diskus - ►▱▲■□ ▲□ – Altoona Event](data/fl-posts/posts/8bd088db28b72064.json) | 305/305 source-aligned words |
| [Cassini Diskus – Incillir Event 260713](data/fl-posts/posts/043a88eb32a2bf88.json) | 99/99 source-aligned words |
| [Cassini Diskus - ■□▲](data/fl-posts/posts/154e746ac0cbeaef.json) | 314/314 decoded symbol-page words |

## Research paths

- **How a source was found** — Start with [the punctuation method](research/methods/Forgotten-Languages-Methods.md), then compare [Gutenberg candidates](tables/gutenberg.tsv), [33,333 punctuation results](tables/rhythm-candidates.tsv) and [16,389 overnight candidates](tables/overnight-candidates.tsv). Each search retained misses and alternatives.
- **Keys across posts** — Compare the [Dediaalif](research/november/fl_shazam_20261110/2009_2011_20261113/keys/Dediaalif/dictionary.json), [Dwryne](research/november/fl_shazam_20261110/2009_2011_20261113/keys/Dwryne/dictionary.json) and [Niriden](research/november/fl_shazam_20261110/2009_2011_20261113/keys/Niriden/dictionary.json) dictionaries with [3,474 key trials](tables/key-trials.tsv). Prediction coverage records how often the key supplied a word. Agreement is recorded separately where measured.
- **Cassini and feah** — Follow the [symbol-key history](INDEX.md#case-20), [October insertion](research/november/fl_cassini_20261109/oct25_message.json), [April answer key](data/fl-posts/evidence/a04c3b52982bf8315d095488.json) and [feah dictionary](data/fl-posts/evidence/2c0f7e984f94509843fbddb7.json).
- **Article dossiers** — Read the [Chantilly alignment](research/dossiers/chantilly_evidence/ALIGNMENT_DOSSIER.md), [Thought Signals reading](data/fl-posts/evidence/ca3316fce1ee2d5956506606.txt), [Collision dossier](research/dossiers/evidence_bundle/ALIGNMENT_DOSSIER.md), [Luluwa report](research/luluwa/DECODE_REPORT.txt) or [Gad study](research/december/fl_gad_20261212/README.md).
- **December work** — Compare the [Omsari quote map](research/december/omsari_20261213/quote-map-13-dec.csv), [word ledger](research/december/omsari_20261213/all-positions.csv), [FL31 keys](research/december/FL31/keys/panel-keys.json) and [Gaberil holdout results](research/december/gaberil_method_20261212/holdout_summary.csv).
- **Corrections and open questions** — See the [grammar revisions](INDEX.md#case-8), [Fables work](INDEX.md#case-34), [model controls](INDEX.md#section-7) and the [invalid result notice](research/november/fl_overnight_20261108/RESULT_VALIDITY_NOTICE.json) with its [corrected run](research/november/fl_baguettotron_intact_20261109/REPORT.txt).
- **Bibliographies** — Search [36,819 citations](tables/citations.tsv), [308 unlocated references](tables/unlocated-references.tsv) and [87 source groups](tables/diary-sources.tsv).

## Working with the files

The November 1 capture underlies the November 17 reader. Later articles and work through December 14 are indexed separately. A post can have more than one reading and more than one source connection. Counts of these records overlap.

- `data/fl-posts/posts/<id>.json` holds the original, reading variants, source matches and provenance. Evidence links starting with `data/` resolve from the repository root.
- [Tables](tables/collections.tsv) are UTF-8 with one record per line. Split on tabs and keep quotes literal. Join on the post `id` or canonical article `path`. The latter is a website path. The `local_post`, `early_record` and `library_export` columns name files here.
- In [evidence.tsv](tables/evidence.tsv), use `associated_with` and `record_id` to match a `reading_id` or `source_id` on the same post. Open `library_export` and use `pointer` when provided. Several references can lead to the same file.
- [Research files](research/) include selected reports, dictionaries and original analysis scripts. Scripts document historical methods and can depend on external corpora or the original environment. Raw candidate filenames, bibliography line numbers, source artifact IDs and historical filenames in reports serve as provenance. The [inventory](tables/files.tsv) lists the files actually bundled.
- `python3 check_archive.py` checks the packaged files, hashes, counts and links. It runs no research code. The [manifest](tables/files.tsv) covers the data, research and 16 substantive tables. It excludes itself, the collection totals and the viewing tools.

Two reference files use standard gzip compression. The [FL31 historical links](research/december/FL31/keys/older/historical-links.csv.gz) contain the full CSV and the [historical asset manifest](data/fl-posts/assets.json.gz) contains JSON. Open either with a gzip utility. For example, to extract the CSV on macOS or Linux, use the following command from the repository root.

```sh
gzip -dc research/december/FL31/keys/older/historical-links.csv.gz > historical-links.csv
```

## Edition notes

The original archive includes more material than this portable edition. Full web captures, the book shelf, model weights, raw run directories, correspondence, private sessions and the personal drive inventory are omitted. This edition includes the recorded outcomes of those studies. No translations, searches or experiments were rerun to produce it.

Local file locations have been replaced with relative paths or historical identifiers. The early ledger and related text records omit temporary download parameters and legacy local image paths. Export digests refer to the packaged evidence. Original capture hashes and the historical pack manifest in `assets.json.gz` describe the originating library. The reader loads loose files directly.

Source texts retain their original attribution and copyright notices. Public access to this archive grants no new permissions for third-party material.
