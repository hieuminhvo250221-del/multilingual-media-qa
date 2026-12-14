# Video & Audio Evaluation Report (Conversations & Singing)

This report summarizes **5 multilingual QA reviews** conducted using the [Evaluation Rubric](../rubric/evaluation-rubric.md), covering both **spoken conversations** and **sung lyrics** in **Vietnamese** and **English**.

---

## 1. `VN-CONV-01` — Vietnamese Casual Podcast Conversation
- **Target Language:** Vietnamese | **Duration:** 03:10 | **Overall Score:** `4.2 / 5.0`
- **Verdict:** **Pass (with minor flags)** — Suitable for natural conversational Vietnamese benchmarks; exclude `01:05–01:22` for spontaneous-only pools.
- **Key Findings:**
  - **Authentic Native Usage:** Natural Southern/Northern conversational flow, appropriate discourse markers (`ừm`, `kiểu như`, `thiệt ra`), and realistic turn-taking.
  - **`01:05–01:22` (Speech Naturalness — Minor):** Speaker `S2` transitions into a scripted sponsor read; pitch resets become uniform and cadence stiffens, clearly distinguishable from the surrounding spontaneous dialogue.
  - **`00:12–00:28` (Audio Quality — Minor):** Low-level 50 Hz ceiling fan hum audible during pauses.

---

## 2. `VN-CS-02` — Vietnamese Tech Vlog (Code-Switching & A/V Audit)
- **Target Language:** Vietnamese | **Duration:** 02:45 | **Overall Score:** `3.1 / 5.0`
- **Verdict:** **Flagged / Needs Segmentation** — Fails strict monolingual Vietnamese compliance due to frequent code-switching and A/V distractions.
- **Key Findings:**
  - **`00:18–00:29` (Code-Switching — Major):** Heavy intra-sentential Vietlish (*"Team mình cần align lại timeline để ship feature này trước Friday"*).
  - **`02:05–02:18` (Code-Switching — Critical):** Full-sentence switch into English (*"Honestly, the latency is way too high for production"*).
  - **`00:54–01:08` (Overlapping Speech — Major):** 14 seconds of simultaneous crosstalk between `S1` and `S2`.
  - **`01:33–01:49` (Off-Topic Visuals — Major):** Unrelated coffee-pouring B-roll plays while speaker discusses database indexing.

---

## 3. `VN-SING-03` — Vietnamese Acoustic Ballad (Singing & Lyrics)
- **Target Language:** Vietnamese | **Duration:** 02:15 | **Overall Score:** `4.4 / 5.0`
- **Verdict:** **Pass** — High-quality native Vietnamese singing with clear diction and culturally natural phrasing.
- **Key Findings:**
  - **`00:24–00:36` (Tonal Distortion — Minor):** Melodic rise on the dipping tone in *hỏi* slightly flattens the contour, which is stylistically normal in Vietnamese ballad singing and remains intelligible from context.
  - **`00:48–00:53` (Audio Quality — Minor):** Slight plosive pop on *bình minh* and close-mic breath intake.
  - **`01:15–01:32` (Speech/Vocal Naturalness — Reference):** Expressive vibrato and natural vowel sustain aligned with Southern Vietnamese musical phrasing.

---

## 4. `EN-CONV-04` — English Workplace Interview (Translated-Sounding Speech)
- **Target Language:** English | **Duration:** 02:30 | **Overall Score:** `2.8 / 5.0`
- **Verdict:** **Reject for Native Fluency / Flag for L2 Pool** — Contains stiff literal calques, grammar errors, and A/V sync drift.
- **Key Findings:**
  - **`00:15–00:27` (Unnatural Calque — Major):** *"Please open the light"* (direct literal translation of *mở đèn* / *开灯*) instead of idiomatic *"turn on the light"*.
  - **`00:44–00:59` (Grammar Accuracy — Major):** Missing past tense and articles (*"Yesterday I go to office and submit report to manager"*).
  - **`01:12–01:30` (AV Sync Drift — Major):** ~450 ms audio lag after a jump cut.

---

## 5. `EN-SING-05` — English Indie/Pop Singing Sample
- **Target Language:** English | **Duration:** 02:20 | **Overall Score:** `3.3 / 5.0`
- **Verdict:** **Flagged (Critical Lyric Mismatch)** — Requires lyric ground-truth correction before use.
- **Key Findings:**
  - **`00:19–00:34` (Unclear Speech — Major):** Slurred consonant clusters in rapid pre-chorus reduce intelligibility without captions.
  - **`00:50–01:06` (Audio Quality — Major):** Heavy synth bass and reverb mask vocal mid-range.
  - **`01:28–01:41` (Lyric Mismatch — Critical):** Reference caption states *"never gonna fade away"*, whereas the vocalist clearly sings *"never gonna walk away"*.
