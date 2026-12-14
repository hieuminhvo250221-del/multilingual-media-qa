# Transcript Quality Assessment & Corrections

This document demonstrates **ASR and human transcript auditing** across Vietnamese and English audio/video segments, highlighting **diacritic accuracy**, **speaker diarization**, **code-switching tagging**, and **lyric/verbatim verification**.

---

## Case 1: Vietnamese Homophone, Diacritic & Punctuation Repair (`VN-CONV-01`)

| Field | Content |
| :--- | :--- |
| **Timestamp** | `00:32 – 00:46` |
| **Original ASR Transcript** | `chúng ta nên xử dụng phương pháp này để kể truyện cho người nghe dễ hiểu hơn` |
| **Corrected Transcript** | `[S1] Chúng ta nên sử dụng phương pháp này để kể chuyện, giúp người nghe dễ hiểu hơn.` |
| **Issues Identified** | 1. **Orthographic / Diacritic Error:** `xử dụng` → `sử dụng` (wrong initial consonant `s`/`x` — common ASR/Southern-accent confusion).<br>2. **Lexical Confusion:** `kể truyện` (telling a fictional story/novel) → `kể chuyện` (narrating/storytelling in conversation).<br>3. **Missing Diarization & Punctuation:** Added `[S1]` speaker tag, capitalization, and clause-boundary comma. |

---

## Case 2: Bilingual Code-Switching & Overlapping Speech Diarization (`VN-CS-02`)

| Field | Content |
| :--- | :--- |
| **Timestamp** | `00:18 – 00:31` |
| **Original ASR Transcript** | `tim mình cần ở lai lại tham lai để ship phi chờ này trước phờ rai đây` |
| **Corrected Transcript** | `[S1] Team mình cần <en>align</en> lại <en>timeline</en> để <en>ship feature</en> này trước <en>Friday</en>. [S2] <overlap>Ừ, để anh check lại.</overlap>` |
| **Issues Identified** | 1. **Phonetic Hallucination of English Loanwords:** ASR forced English terms into Vietnamese syllables (`tim` → `Team`, `ở lai` → `align`, `tham lai` → `timeline`, `phi chờ` → `feature`, `phờ rai đây` → `Friday`).<br>2. **Code-Switching Markup:** Tagged embedded English spans with `<en>...</en>` for downstream language-ID filtering.<br>3. **Missing Overlap Speaker Turn:** Added `[S2] <overlap>...</overlap>` for the overlapping confirmation. |

---

## Case 3: English Sung Lyrics Ground-Truth Correction (`EN-SING-05`)

| Field | Content |
| :--- | :--- |
| **Timestamp** | `01:28 – 01:41` |
| **Original Caption** | `And I'm never gonna fade away, even when the lights go down` |
| **Corrected Transcript** | `[Vocal] And I'm never gonna walk away, even when the lights go out` |
| **Issues Identified** | 1. **Semantic Substitution (`Critical`):** Vocalist sings `walk away`, not `fade away`.<br>2. **Final-Word Mismatch (`Major`):** Sung phrase ends with `go out`, not `go down`. |

---

## Case 4: English L2 Conversational Verbatim vs. Clean-Read Normalization (`EN-CONV-04`)

| Field | Content |
| :--- | :--- |
| **Timestamp** | `00:44 – 00:54` |
| **Original Transcript** | `Uh yesterday I go to office and um submit report to manager` |
| **Verbatim QA** | `[S1] Uh, yesterday I go to office and, um, submit report to manager. [grammar_error: tense/article]` |
| **Clean-Read QA** | `[S1] Yesterday I went to the office and submitted the report to my manager.` |
| **Why It Matters** | Distinguishing **verbatim** (preserving disfluencies `uh/um` and L2 grammar errors for ASR evaluation) from **clean-read** (grammatical normalization for readability) prevents training-target contamination. |
