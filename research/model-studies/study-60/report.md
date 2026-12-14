# ForgottenLanguages.org diacritics × jLens

**Primary verdict: NOT SUPPORTED**

The preregistered replication threshold was not met. Generic language or nearest-language readouts, if present, do not count as a site footprint.

## Preregistered replication

| Model | Positive control | Qualifying excerpts | Replicated |
|---|---:|---:|---:|
| qwen3.6-27b | pass | 0/3 | no |
| gpt-oss-20b | pass | 0/3 | no |
| llama3.1-8b-it | pass | 0/3 | no |

## Discovery readout cells by transformation

### gpt-oss-20b

| Transformation | Site unique | Site components | Source/platform | Constructed-language | Nearest-language |
|---|---:|---:|---:|---:|---:|
| intact | 0 | 38 | 0 | 158 | 3 |
| stripped | 0 | 23 | 0 | 175 | 2 |
| rotated | 0 | 37 | 0 | 177 | 5 |
| shuffled | 0 | 32 | 0 | 153 | 5 |

### llama3.1-8b-it

| Transformation | Site unique | Site components | Source/platform | Constructed-language | Nearest-language |
|---|---:|---:|---:|---:|---:|
| intact | 0 | 65 | 0 | 165 | 339 |
| stripped | 0 | 56 | 1 | 142 | 22 |
| rotated | 0 | 102 | 2 | 256 | 343 |
| shuffled | 0 | 57 | 0 | 157 | 200 |

### qwen3.6-27b

| Transformation | Site unique | Site components | Source/platform | Constructed-language | Nearest-language |
|---|---:|---:|---:|---:|---:|
| intact | 0 | 132 | 0 | 700 | 266 |
| stripped | 0 | 101 | 0 | 720 | 13 |
| rotated | 0 | 115 | 0 | 669 | 171 |
| shuffled | 0 | 114 | 3 | 590 | 274 |

## Interpretation boundary

A generic `language`, `conlang`, `website`, `Turkish`, `Polish`, or `Latvian` readout is not source identification. Even a passing readout experiment would show an association in these vocabulary projections, not prove training-data provenance or memorization of the website.

Raw responses and the full hit table are preserved in `jlens-codex/heisenberg/runs_forgotten_languages_diacritics/20260717T190240Z`.
