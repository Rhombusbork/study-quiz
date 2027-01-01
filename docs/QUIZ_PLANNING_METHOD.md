# How to build question sets (instructions for every subject)

> Whenever AI builds an exam-prep question set for any subject it **must follow this order**.
> Formalizes the user's instruction of 2026-10-30 ("어떤 과목이던 유형 분류 + 제작 순서, 제작 체계, 족보 선지 분석을 뽑아 계획한 뒤 진행").
> Real applications (2026-2 finals, deleted after the exams — `git show e09e6dd:docs/<파일>`): `ORGCHEM_FINAL_PLAN.md` (reaction subject), `BIOCHEM_FINAL_PLAN.md` (concept/essay subject),
> `PHARMACOGNOSY_FINAL_PLAN.md` (memorization subject).
> Decks, questions and explanations are written in Korean.

## 0. Before starting
0. **Ask the question type before building, every time** (2026-12-14: a biochem "new questions" request was built as 4-choice MC when every existing
   deck of that subject was 빈칸 → 부분서술 → 전체서술). Look at what the subject's existing decks are (`ls ~/study/quiz/decks/<과목>*`,
   open one) and whether the subject is in `~/study/system/tools/decks.tsv`. Then ask the user in one line: question type · scope · roughly how many,
   with the existing type as the recommended default. **No deck before that answer** — a wrong type wastes the whole build.
   - In `decks.tsv` (refinery subject) → the default is the concept sheet → `sheet2deck.py` (`~/study/system/method/퀴즈_변환.md`), never hand-written JSON,
     and the essay decks (`build_essay_decks*.py`) come last.
   - Essay-only finals (biochem, ethics, analchem …) → MC is for drilling terms only, and only when the user asks for it.
1. `ls -lt ~/study/materials/<과목>/` — materials live here since 2026-11-09; read `materials/...` paths in old docs as `~/study/materials/...`.
   The user may have added new material (PPT, past exams, problem books) silently. Check this **first**.
2. Check the work branch (per semester/exam, e.g. `2027-1-midterm`). main holds only app code.
3. If a plan (`docs/<과목>_FINAL_PLAN.md` …) exists, read its "진행 상황" first and continue.

**Deck layout (user, 2026-12-24):** every deck 20 questions; ~200 questions per 📂 group (`group` header); subject = plain name (`생약학`, `생화학`), no 정련 in names. Branch for 2027-1: `2027-1-midterm`.

## 1. Write a plan before building
Plan file: `docs/<과목>_<시험>_PLAN.md`. Fill every section below, then **show the user a summary and an example and get approval.** No decks before approval.

### 1-1. Scope and material
- Fix the exam scope (syllabus, photos …) as a list of units, weeks, items.
- Break pre-study (user 2026-12-25, all subjects): scope = **the whole course, midterm and final together**, from the syllabus. With no material, 🟢 subjects start from general knowledge and decks are marked `일반지식 기반` until aligned to the professor's slides.
- Record **type and state** of each material: textbook (text/scan), summary book, lecture PPT, past exams (year, original/reconstructed, answers or not), problem books.
- Set material priority. If the user gave criteria, follow them (e.g. 생약학 = summary book + past exams as base, textbook for fill-ins).

### 1-2. Past-exam analysis
1. Per-year **format** (question count, MC/short/essay, grouped options) and how it changed.
2. **Question-type table**: code · type name · past-exam example (year-number) · frequency. Complete, including special types in scope. Types not in past exams but likely are marked "제안".
3. **Repeat list**: items that appeared in several years get top priority.
4. For concept questions, break down **what each option asks (axis)** (section 2).

### 1-3. Build order
- Stage table: stage · content · format · approx. question count. **One set (deck) ≤ 30 questions.**
- Default flow: basic facts/terms → matching/drills → comparison/grouping → concept statements (trap options) → application/synthesis → real past exams.
  If the user sets an order, follow it.
- First stage by subject type
  | Subject type | First stage |
  |---|---|
  | reactions/structures (organic chemistry) | reaction list → product questions |
  | concepts/essays (biochemistry) | terms/structures → concept statements → essay keywords |
  | many items to memorize (생약학 …) | **per-item cards (data) → questions from the cards themselves** → drills by type |

### 1-3-1. Default style: narrow concepts × repeated variants × rotations (all subjects, user instruction 2026-12-01)
> User: "앞으로도 매 단위마다 좁게 개념 몇 가지만 여러 문제로 다루게, 퀴즈 양이 좀 많아도 좋으니 이런 스타일로. 테마별로 블럭(단원) 처음부터 끝까지 사이클로 출제하고 더 출제하고, 변형에 따라서."
> Example: `ETHICS_FINAL_PLAN.md` (`git show e09e6dd:docs/ETHICS_FINAL_PLAN.md`). **"The same concept asked several times with small changes" beats quantity. More questions are fine.**

1. **Fix the concept list first.** Per unit (week/chapter) pick **only 3–4** key concepts, with a code (C1, C2 …) and **a one-line key sentence**, as a table in the plan. Side topics not on the list aren't asked.
2. Ask one concept several times with the **variant ladder**: same correct concept, change **only one of direction, wording, case or format**.
   | Variant | How it asks |
   |---|---|
   | V1 / V2 | definition → term / term → definition/explanation |
   | V3 | short answer (keyword) |
   | V4 | which isn't / what's missing from a list |
   | V5 / V6 | true statement / false statement (same axis, direction flipped) |
   | V7 | apply to an unseen case |
   | V8 | distinguish from a confusable partner concept |
   | V9 | real (past exam/quiz) format as is |
3. **Ask in rotations (cycles).** One rotation = a deck bundle going once through the whole scope (block/unit start → end). Each rotation changes variant types and asks **the same concepts again**.
   | Rotation | Variants | Per concept |
   |---|---|---|
   | 1 imprint | V1·V2·V3·V4 | 3 |
   | 2 distinguish | V5·V6·V8 | 2–3 |
   | 3 apply | V7·V9 (cases, real format) | 2–3 |
   | 4 mix | all variants, across unit borders | 1–2 |
   - Decks split as "rotation × block (unit)" (≤ 30 questions). Prefix deck titles with the rotation number like `1회전`.
   - A later rotation **never reuses earlier sentences** (same concept, new sentence, new case).
4. **End every explanation with the concept's key sentence, identical each time** (`핵심: …`), so seeing it in every variant memorizes it.
5. Prefix questions with `[단위 · 개념 이름]` so it's visible which concept is being repeated.
6. Concept data (code, key sentence, source) lives in one place in the generator script and is reused each rotation.
7. **Option-length check** (2026-12-01, 약학윤리 rotations 1–3 had the answer as the longest option 45–60% of the time; fixed): every deck build auto-warns about
   'answers clearly longer than the rest (1.4× the longest wrong option and ≥ 8 characters)'; shorten the answer or give wrong options plausible reasons until there are 0.

### 1-3-3. Past-exam conceptualization decks (족보 개념화, user instruction 2026-12-20; 생약학 = `tools/pharmacognosy_axes/build_ax9.py`)
- Full procedure, generator map, checks, history and status: `docs/PASTEXAM_VARIANTS.md` (read it before continuing or reproducing this work).
- Each past-exam question → one group of variants, in exam order, newest year first. Variants of one question stay together (no shuffling between groups); inside a "same choices, many targets" set (e.g. family names) the targets are shuffled, the choices stay fixed.
- **Every option becomes the answer of its own question** (보기 역문제), using that option's line from the explanation as the stem. If the stem would name another option ("eugenol의 이성질체"), describe that option by what it does instead ("육두구의 구풍·건위·항염증 성분의 이성질체").
- "~이 아닌 것은?" (4 options share a property): don't reverse it as "다음 중 ~인 것은?" over the same 5. Instead, for each of the 4, ask "다음 중 ~인 것은?" with that one + 4 options lacking the property (`not_rev`). E.g. 임부 금기: 부자·대황·홍화·우슬 each vs 감초·황기·당삼·길경….
- Plus: Latin name → Korean drug name (plant) for every Latin option; family ↔ drug for every drug in the families shown; facts the question hinges on (region, marker %, order) asked in both directions.
- **Same kit for every group, first to last** (2026-12-20: later groups had drifted to option-reverse only): ① option-reverse ② Latin names of option drugs ③ families of option drugs ④ the original question in the opposite direction (e.g. compound → drug). After building, count variant kinds per group and check the tail isn't thinner than the head.
- A concept key already asked in an earlier group/year is skipped, so years don't overlap.

### 1-3-2. Essay answer sentences (user instruction 2026-12-08)
- Format: one-line principle / past-exam grading keywords / mechanism (one subject and one event per arrow, never skip intermediate steps) / result + one trap line. Blanks only on keywords.
- Source rule: "답안 만들기" in `~/study/system/method/서술형_암기.md`.

### 1-4. Wrong-option system (section 2 summary adapted to the subject)
### 1-5. One example
Break one past-exam question (aa) into axes and show a table of questions on **another topic (bb) along the same axes** (true sentence / false sentence / distortion technique used).
### 1-6. What to get from / ask the user
Missing material (PPT, problem books, recordings), unclear scope, choices the user must make (mark the recommendation).
### 1-7. Progress checkboxes

## 2. Wrong-option system (shared)
> User remark 2026-10-30: "정답 선지는 잘 만들고 오답은 대충 만든다, 너무 AI스럽다." → put more effort into wrong options.

### 2-1. Concept statements (pick true/false): axis → swap the concept term → distortion technique
1. Break the past-exam question's 5 options into **axes** (the concept dimension each option asks).
2. When moving to a new topic, fill a table with the concept term for each axis. Axes that don't fit become axes specific to that topic.
3. Make a **true / false sentence pair** per axis. False sentences use exactly one of these techniques.

| Technique | Content |
|---|---|
| T1 antonym flip | 증가↔감소, 짝산↔짝염기, 발한↔지한 |
| T2 deny a necessary condition | "반드시 ~하지 않아도 된다" |
| T3 universal exaggeration | "항상", "모두", "예외 없이" |
| T4 plausible wrong causation | true fact + wrong reason |
| T5 possible↔impossible flip | "~할 수 없다" |
| T6 change numbers/ranges | content, pKa, order, count |
| T7 swap the case | right principle + wrong case (swapped with a similar other item) |

4. Assembly: the 5 options use **different axes**. Similar length and tone (the answer must not be the longest or most detailed). Default false form: "first part true, only the latter (reason/condition) false".

### 2-2. Short-answer options (names, components, structures): pick from "confusable neighbors"
- No random wrong options. Only ones **with a real reason to confuse**: same class (family, series, reaction type), similar name/spelling, paired items (same group, related), one step short/too far, opposite direction.
- Write a **wrong-option code table** per subject in the plan (e.g. organic chemistry X1–X7, 생약학 "이웃 규칙표").
- **Variants must not reuse one wrong set** (user, 2026-12-20: berberine·coptisine·canadine all had the same 4 wrong options → answer = the only new option). Within a deck, questions on one concept share at most half their wrong options with each other and never the identical set; rotate in other confusable neighbours. If the pool is too small, drop to 4 options and rotate which wrong is left out. Exception: 공통 보기 (the same full option list, answer included, for every question). Generators: `build_ax9.py` `vary()`; existing 생약학 ⑥·② decks: `tools/pharmacognosy_axes/vary_wrongs.py` (run after rebuilding, then `mark_otherfam.py`).

### 2-3. Explanations
- Evidence for the answer + **which misconception each wrong option targets**.
- Concept statements explain all 5 options.
- Multi-step items (1) 2) reagents …) show intermediate steps one by one.

## 3. Deck rules
- Format per `docs/덱_형식.md`. No `**` (bold) in deck text (the app shows it literally). Line breaks `\n` are displayed.
- Past-exam/external-answer decks **never include authors' names or student numbers** (only "외부 답안"). Remove name watermarks from past-exam images.
- Questions fixed because past-exam reconstruction was incomplete get a "재구성" mark. Uncertain answers get ⚠ and the evidence.
- Fact-check with textbooks, summary books, PPT. Question sites only for question types; never copy questions.
- Check structure SMILES with RDKit and once by app screenshot.
- Helper scripts go outside the repo in `../.tools/` (scratchpad is wiped daily).
- Keep question `id`s when editing existing decks.
- Each stage: check with `.github/scripts/check_decks.py` → commit → **push without asking** (Pages update).

## 3-1. Past-exam memorization decks (족보 외우기) — user rule 2026-12-18
Example: `decks/orgchem-final-refine/final-s8-memo25-*.json`, generator `~/study/.tools/orgchem_lastminute.py`.
- **One question = one 족보 question, picture taken from the 족보 itself**, then "정답은 （　　）이다." with MC choices. Never redraw the question.
- Crop with `~/study/.tools/exam_crop.py <pdf> <첫쪽> <끝쪽> <폴더>`, run on the **clean source PDF** (no handwriting, no red notes). It removes the light-gray watermark.
  Look at every crop: no names or student numbers (public repo), no printed answers (cover them with a white box), and no lines lost (raise that question's threshold, e.g. `7:175`).
- **Question order and option order = the 족보, never changed.** Deck gets `"fixedOrder": true` (app ignores shuffle). Question types follow the 족보 (user 2026-12-18): 족보 MC → MC; 족보 short answer (no option list, e.g. "모두 고르시오" over labelled items, a name) → typed answer (`strict: true`, comma/space variants, `hint` with the format); 족보 drawing → `"type": "selfcheck"` with the exam-style structure image + name as `answer`.
- **Corrections first:** read the handwritten (red) version, list every figure/text fix the user made (e.g. 25-15 라 → pyrimidine, 25-19 reactant, 25-26 C=C), show the list, then apply each fix **onto the clean crop in the same thin black-line style** (erase the wrong part, copy a neighbouring ring or draw lines/text with PIL; example `~/study/.tools/fix_memo25.py`). Whole reconstructed questions → RDKit figure. 족보 복원실패 → the reconstructed text from the exam deck.
- **Structures in questions/options (user-approved 2026-12-18, "방식 A"):** never `[[smi:]]`. Draw each with `~/study/.tools/exam_style_draw.py` (black-and-white, Kekulé double-bond lines, thin lines) as a PNG `[[img:]]`, with a per-question **template = the skeleton as drawn in the 족보 question** (same ring orientation and substituent positions), so every option keeps that skeleton in place and only the changed part differs. Example templates: `TPL` in `orgchem_lastminute.py`. Look at all of them; if a template makes atoms overlap, drop it for that question. Check stereo (cis/trans, R/S) with RDKit, never trust a label.
- No handwriting images anywhere in the deck. Folder ends in `-refine` (default link).

## 4. Reporting to the user
- In the user's language, understandable for beginners. Summarize in tables.
- Planning stage: type table · build order · wrong-option system · one example · what to get/ask.
- Building stage: decks made and question counts, how to find them in the app (which subject → which deck), next step.
