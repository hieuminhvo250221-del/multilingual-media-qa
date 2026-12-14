# Multilingual Video, Audio & Singing Evaluation Rubric

This rubric defines the **1–5 scoring criteria** and **issue severity taxonomy** used across all QA reviews in this repository.

---

## 1. Scoring Dimensions (1–5 Scale)

### A. Speech / Singing Naturalness
| Score | Definition |
| :---: | :--- |
| **5 — Native & Authentic** | Effortless prosody, natural breath/pauses, idiomatic phrasing, and (for singing) natural vocal phrasing that preserves linguistic intelligibility within the melody. |
| **4 — Mostly Natural** | Authentic overall with minor stiffness (e.g., brief scripted transition or slight melodic stretching of a Vietnamese tone). |
| **3 — Mixed / Noticeably Scripted** | Understandable, but contains robotic cadence, unnatural stress, or literal phrasing that sounds translated rather than spontaneous. |
| **2 — Stiff / Translated-Sounding** | Frequent calques, awkward word order, flat intonation, or sung lyrics where tonal distortion obscures word meaning. |
| **1 — Unnatural / Unintelligible** | Severely robotic, garbled, or broken delivery unsuitable for natural speech/singing datasets. |

### B. Grammar & Lexical Accuracy
| Score | Definition |
| :---: | :--- |
| **5 — Error-Free** | Accurate grammar, register-appropriate vocabulary, and (in transcripts) 100% accurate Vietnamese diacritics and punctuation. |
| **4 — Minor Slips** | Occasional colloquial ellipsis or minor punctuation/diacritic slip that does not alter meaning. |
| **3 — Moderate Errors** | Repeated grammatical errors, awkward collocations, or homophone/diacritic confusions (e.g., `sử dụng` vs. `xử dụng`). |
| **2 — Frequent Errors** | Grammatical breakdowns or lexical mismatches that force the listener/reader to re-parse meaning. |
| **1 — Severe Errors** | Incoherent syntax or pervasive transcription/lyric errors. |

### C. Language Identification & Code-Switching
| Score | Definition |
| :---: | :--- |
| **5 — Pure Target Language** | 100% compliant with the required language; proper nouns/brand names handled naturally. |
| **4 — Minimal Loanwords** | Isolated, widely accepted technical/brand terms only; no sentence-level switching. |
| **3 — Moderate Code-Switching** | Frequent intra-sentential switching (e.g., Vietlish phrases) that should be flagged for monolingual datasets. |
| **2 — Heavy Mixing** | Extended clauses or full turns in a non-target language. |
| **1 — Wrong Language** | Predominantly in a language other than the assigned target language. |

### D. Audio / Video Quality & Distractions
| Score | Definition |
| :---: | :--- |
| **5 — Studio / Clean** | High SNR, clear single/separated voices, accurate A/V sync, and relevant visuals. |
| **4 — Minor Distraction** | Low steady ambient hum or brief visual cut that does not impair comprehension. |
| **3 — Moderate Distraction** | Noticeable background noise, brief overlapping voices, or minor A/V sync drift (< 300 ms). |
| **2 — High Distraction** | Frequent crosstalk, clipping, loud music masking vocals, or off-topic/misleading visuals. |
| **1 — Unusable** | Severe distortion, heavy overlap, or corrupted A/V stream. |

---

## 2. Issue Severity Taxonomy

- **`Critical`**: Renders segment unusable for target-language training (wrong language, unintelligible speech, severe overlap, lyric-audio mismatch).
- **`Major`**: Significantly degrades dataset quality (extended code-switching, unnatural translated phrasing, persistent noise, semantic transcript error).
- **`Minor`**: Worth logging for cleanup or edge-case filtering (brief ambient hum, minor colloquial ellipsis, single punctuation/diacritic slip).
