FL SOURCE RECOVERY — 2017–2024 — OVERNIGHT 9/10 NOVEMBER 2026

Objective
Recover ordinary underlying prose and identify the texts used to construct FL
posts. This run does not interpret the truth or intent of the site's narratives.
All 3,797 posts in the date range are inventoried. The text detector finds hidden
prose in 2,749; the other 1,048 remain in the inventory, including image-only,
short, and unrecognised formats. They have not been declared decoded.

Resources and boundaries
Local Python and public web retrieval only. No inference API, remote GPU, paid
service, credentials, VPN configuration, or edits to the raw archive or earlier
research. Public requests are paced, each document capped at 25 MB, cumulative
downloads capped at 1 GB. OpenAlex anonymous queries stop on access/rate limits.
The job lowers its CPU priority and holds an idle-sleep assertion only while
running. It has an explicit 08:00 MST, 10 November deadline and can finish sooner
if its queue is exhausted. A closed lid, power loss or unmount can interrupt work.

Methods
1. Reuse cached external source texts and preserve previous findings' status.
2. Match exact repeated-word patterns across whole sentences and 24-word windows.
   Windows tolerate changed sentence boundaries. Raw and fused-English-of modes
   accommodate two observed encoders.
3. Require multiple nonoverlapping anchors and lexical consistency; learn from
   alternating anchors and predict held-out anchors. VALIDATION.json records
   known-source positive controls and shuffled-word negative controls.
4. Align paragraphs using a frozen dictionary; bracket unknown words. New
   source-conditioned word pairs are not silently reused as independent tests.
5. Pool consistent keys by language label for explicitly partial family glosses.
6. Resolve cited references through Crossref; retrieve available public full text
   through Europe PMC, public publisher/repository links and anonymous OpenAlex.
   Previously confirmed uncited donors and public-domain books broaden the pool.

Evidence categories
previously_reviewed: findings carried forward from the earlier manual review.
multi_anchor_source_match: a machine source match passed held-out lexical checks.
source_match_candidate: an exact structure hit with insufficient independent support.
on_site_parallel_candidate: parallel wording found within FL, not outside corroboration.
source_aligned_candidate: a source-conditioned paragraph alignment awaiting review.
family gloss: a partial dictionary reading, not identification of its source.
None of the machine categories is labelled a fully reviewed translation.

Files
status.json: current heartbeat, process, deadline, counts and queue state.
REPORT.txt: human-readable rolling results and links to evidence files.
inventory.json: every target post, dates, labels and text-detection counts.
checkpoint.sqlite: resumable source/task/evidence state.
cache/: downloaded public texts and retrieval/hash provenance; metadata matches.
readings/: exact anchor evidence, candidate source alignments and partial glosses.
lexicons/: language keys derived from consistent tested anchors.
family_glosses.json: partial-reading coverage and links.
worker.log and worker.error.log: process output.
VALIDATION.json: matcher checks; no claim of universal cipher coverage.

Stop cleanly
Create a file named STOP in this folder, or send SIGTERM to the PID in status.json.
The worker saves its checkpoint. Do not delete the raw corpus to stop a job.

Resume
Remove the STOP file, if you created it, then run the following with a new deadline:
fl_fables_full_decode_20261109/.venv/bin/python -B fl_decode_2017_2024_overnight_20261109/code/overnight.py --deadline 2026-11-10T15:00:00+00:00
Only one worker may hold the output-folder lock.

API references
https://www.crossref.org/documentation/retrieve-metadata/rest-api/
https://github.com/Crossref/rest-api-doc
https://dev.europepmc.org/RestfulWebService
https://help.openalex.org/api/authentication/
