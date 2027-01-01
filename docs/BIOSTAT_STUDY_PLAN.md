# 의약통계학 — bundle plan: textbook alignment + study set + chat-lesson material (2027-1, 중간·기말)

> Approved by the user 2027-01-01: "1 2 3 한번에 한 묶음마다 하게. 합성학처럼 상세 계획 세우고 차근차근. 범위는 중간 및 기말 범위."
> **Now: only the unit 두 군의 평균 비교 (M8, M9)** and its 📂 on the site (user 2027-01-01: "한 단원만 완료해줘"); the other bundles wait for the user.
> Running rules: `~/study/system/auto/의약통계_묶음/자동진행.md` (wins where they differ). Older plan `BIOSTAT_PLAN.md` still holds for concept codes, question types A–E, wrong-option neighbours (1-4) and deck rules (1-6).
> Study method: `~/study/system/method/의약통계.md`.

## 1. The three parts, done together for every bundle
| Part | What | Why |
|---|---|---|
| ① 교재 맞춤 | every existing question of the bundle checked against the textbook; term, definition, criterion, formula fixed; missing concepts listed | the 29 decks (744 questions) were written from general knowledge before the book was available |
| ② 학습 세트 | study sheet (전체 구조 → 원리 → worked example → test card → real R output) + new questions for what ① found missing | one place that explains what the decks ask |
| ③ 수업 재료 | material for the chat lessons: contrasting cases, example–problem pairs, grading keys | the user studies in chat, step by step |
All three use the same facts table and the same worked data, so they cannot disagree.

## 2. Bundles (week → concept codes → textbook chapters)
| # | Exam | Week | Bundle | Codes | Chapters |
|---|---|---|---|---|---|
| M1 | 중간 | 1 | 자료의 종류, 모집단과 표본 | U1C1–C3 | 1 |
| M2 | 중간 | 2 | R 데이터 관리 | U2C1–C3 | 2, 3 (R itself: 교재에 없음) |
| M3 | 중간 | 3 | 평균·산포·그림 | U3C1, C2, C4 | 4, 5, 6 |
| M4 | 중간 | 3 | 연구설계 | U3C3 | 12–16 |
| M5 | 중간 | 4 | 확률분포 | U4C1, C2 | 7, 8, 9 |
| M6 | 중간 | 4–5 | 표본분포와 신뢰구간 | U4C3, U5C1 | 10, 11 |
| M7 | 중간 | 5 | 가설검정과 오류 | U5C2–C4 | 17, 18 |
| M8 | 중간 | 6 | 독립된 두 군 | U6C1, U6C3 (순위합) | 21, 35 |
| M9 | 중간 | 6 | 단일 집단과 대응 두 군 | U6C2, U6C3 (부호순위) | 19, 20 |
| M10 | 중간 | 7 | 분산분석 | U7C1–C3 | 22 (반복측정: 41) |
| F1 | 기말 | 9 | 두 비율: χ²·Fisher·McNemar | U9C1, C2 | 23, 24, 25 |
| F2 | 기말 | 9 | RR과 OR | U9C3 | 15, 16 |
| F3 | 기말 | 10 | 상관 | U10C1–C3 | 26 |
| F4 | 기말 | 11 | 단순선형회귀 | U11C1–C3 | 27, 28 |
| F5 | 기말 | 12 | 로지스틱 회귀 | U12C1–C3 | 30 (교란: 34) |
| F6 | 기말 | 13 | 생존분석 | U13C1–C3 | 44 |
| F7 | 기말 | 14 | 논문의 통계 읽기 | new codes U14 | 37, 40, 부록 D |
17 bundles (중간 10 · 기말 7). Chapter → bundle mapping may be refined in step a; the exam scope may not.
Chapters outside the syllabus weeks (29, 31–33, 36, 38, 39, 42, 43, 45, 46) get no questions; mention them only where a bundle needs a word from them.

Order: **M8 first as the pilot** (it has every output: hand calculation, assumptions, R output, test choice, a nonparametric partner), then M9. Later, when the user says so: M1 → M7, M10, F1 → F7.

## 3. Outputs per bundle
| Output | Where |
|---|---|
| 근거표 (fact · page · ⚠️ state) | `tools/biostat/bundles/<#>.py` `FACTS` |
| 대조표 (every existing question: verdict, page, fix) | `tools/biostat/bundles/<#>_대조.tsv` |
| worked data, hand calculation, R script and its real output | `tools/biostat/bundles/<#>.py` `DATA`, `<#>.R`, `<#>.Rout` |
| corrected existing decks | `tools/biostat/content/*.py` → `decks/biostat/*.json` |
| 보충 decks (≤ 20 questions each, 📂 `교재 보충`) | `content/b_<#>_<n>.py` |
| study sheet (Korean) | `~/study/system/읽기/pharm_statistics/<#>_<이름>/` |
| chat-lesson material (Korean content, for the teaching chat, answers included) | `~/study/system/수업재료/의약통계/<#>.md` |
Facts and tables carry page numbers, never copied paragraphs: this repo is public.

## 4. Verdicts in the 대조표
`맞음` · `고침` (wrong or not the book's term) · `교재에 없음` (true, not in the book: stays, explanation says so) · `교재 오류` (the book is wrong there: keep the correct answer, explanation names what the book prints) · `보류` (book and outside source differ and it is not settled: take it out of scoring by rewording, list in `확인할_것.md`).

## 5. Gates
| Gate | Passes when |
|---|---|
| G0 근거 | every fact has a page; ⚠️ spots settled or not used; `교재_오류_목록.md` checked for the bundle's pages |
| G1 계산 | script recomputes every number (statistic, df, p, CI) from the raw data; hand value, R output and text agree to the stated decimals |
| G2 다시 풀기 | a fresh round solves from the raw data without seeing the answers and agrees |
| G3 전수 | 대조표 rows = number of existing questions with the bundle's codes; no empty verdict |
| G4 덱 | `build.py` 0 problems, `check_decks.py` ✅; ids and order of published questions unchanged |
| G5 눈 | sheet opened as rendered, figures readable |
| G6 일치 | sheet, decks and lesson material give the same term, formula, criterion and number |
