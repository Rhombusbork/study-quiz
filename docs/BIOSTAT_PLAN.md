# 의약통계학 (2027-1, 전범위) — plan

> Status: **approved 2026-12-25** (user: "이대로 다 만들어줘. 끝까지. 자동으로."), built by auto rounds (`tools/biostat/자동진행.md`). Study method: `~/study/system/method/의약통계.md`. Style: `QUIZ_PLANNING_METHOD.md` 1-3-1.
> Branch `2027-1-midterm`. Decks in `decks/biostat/`, `subject` "의약통계학", `group` = rotation. Every deck title gets `(일반지식 기반)` until aligned to slides.

## 1-1. Scope and material
- Scope: syllabus weeks 1–7 and 9–13, **midterm and final together** (break pre-study, user 2026-12-25).
- Material: none yet (no slides, textbook 『보건의학통계학』 not in hand, no past exams). Source = general knowledge (syllabus 🟢).
  When slides/past exams arrive: align terms to the professor's, add `-ex-` decks, re-weight types.

## 1-2. Past-exam analysis
None. Types below are all "제안"; weights to be re-set when a past exam appears.

| Code | Type | Format | Variant ladder |
|---|---|---|---|
| A | 상황 → 검정 선택 | MC | V7 · V8 (main type of rotations 3–4) |
| B | R 출력 해석 (p, CI, 계수 → 결론) | MC / typed | V7 · V9 |
| C | 계산 (small clean numbers, answer to fixed decimals) | typed, answers listed with variants (`0.25`, `.25`) | V3 · V7 |
| D | 개념 함정 문장 | MC "옳은/옳지 않은 것" | V5 · V6 · V8 |
| E | R 코드 (함수·인자 빈칸) | typed (app ignores spaces/case) | V1 · V3 |
| — | 용어 ↔ 정의 | MC / typed | V1 · V2 · V4 |

## Concept list (fixed codes, used by every rotation)
| Block | Unit (week) | Concepts — key sentence |
|---|---|---|
| B1 기초 | U1 기본개념 (1) | C1 척도: 명목·순서·구간·비율, 척도가 쓸 수 있는 검정을 정한다 · C2 모집단·표본, 모수·통계량 · C3 기술통계 vs 추론통계 |
| | U2 R 데이터 관리 (2) | C1 `c()`·`data.frame()`·`$` · C2 자료형 numeric/character/**factor(범주형)** · C3 `read.csv`·`df[행, 열]`·`subset`·`NA`와 `na.rm = TRUE` |
| | U3 자료 수집·정리 (3) | C1 중심: 평균·중앙값·최빈값, 치우치면 중앙값 · C2 산포: 분산·SD·IQR·변동계수 · C3 연구설계: 코호트·환자대조·단면·RCT · C4 변수 종류별 그림(히스토그램·상자그림·막대) |
| B2 확률·추론 | U4 확률분포 (4) | C1 정규분포·z = (x−μ)/σ·68-95-99.7 · C2 이항분포 평균 np · C3 표본분포·중심극한정리·**SE = σ/√n** (SD ≠ SE) |
| | U5 추론과 검정 (5) | C1 신뢰구간 = 추정치 ± 1.96·SE, 해석 · C2 H₀/H₁, **p값 = H₀가 참일 때 이만큼 극단적일 확률** · C3 1종(α)·2종(β) 오류, 검정력 1−β · C4 단측/양측 |
| B3 평균 비교 | U6 두 군 평균 (6) | C1 독립 t (등분산 / Welch) · C2 대응 t (전후, 차이의 t) · C3 정규성(Shapiro-Wilk) 깨지면 Mann-Whitney / Wilcoxon 부호순위 |
| | U7 분산분석 (7) | C1 3군 이상 → ANOVA (t 여러 번 = 1종 오류 증가), F = 군간/군내 · C2 사후검정 Tukey·Bonferroni · C3 비모수 Kruskal-Wallis, 반복측정 |
| B4 범주·상관 | U9 범주형 (9) | C1 χ² 독립성, 기대빈도 = 행합×열합/총합, df = (r−1)(c−1) · C2 기대빈도 < 5 → Fisher, 대응 범주 → McNemar · C3 RR(코호트) vs OR(환자대조) |
| | U10 상관 (10) | C1 Pearson r (−1~1, 선형, 인과 아님) · C2 Spearman (순위, 비정규·순서형) · C3 `cor.test`, H₀: ρ = 0 |
| B5 회귀 | U11 단순선형회귀 (11) | C1 Y = β₀ + β₁X, β₁ = X 1 증가당 Y 변화 · C2 R² (단순회귀에서 = r²) · C3 `lm()`·`summary()` 읽기, 잔차 가정 |
| | U12 로지스틱 (12) | C1 이분형 결과 → logit · C2 **exp(β) = OR**, CI에 1 포함 = 유의하지 않음 · C3 `glm(family = binomial)`, 교란변수 보정 |
| B6 생존 | U13 생존분석 (13) | C1 중도절단 · C2 Kaplan-Meier 곡선·중앙생존시간 · C3 log-rank 검정, Cox 비례위험 → HR |
37 concepts.

## 1-3. Build order
| Rotation | Variants / types | Per concept | Decks |
|---|---|---|---|
| 1 각인 | V1–V4, E, C (formula forward) | 3 | 1 deck per block → 6 decks (~18–25 q) |
| 2 구별 | V5·V6·V8, D, C (reverse) | 2–3 | 6 decks |
| 3 적용 | V7·V9, A, B | 2–3 | 6 decks |
| 4 섞기 | all, across blocks, units hidden | 1–2 | 3 decks of 30 |
| + 검정 고르기 drill | A only, after B3 and after B6 | — | 2 × 30 |
≈ 23 decks, ≈ 550 questions.
Difficulty curve (user 2026-12-25, `method/의약통계.md`): rotations 1–2 easy and plentiful (MC, hint lines in the stem, more cases per concept); rotation 3 hints removed; rotation 4 + a final 꼼꼼 점검 deck per block = typed answers, every output line, full calculations, all misconceptions. Built block by block in study order (B1 rotation 1 first), not all at once.

## 1-4. Wrong-option system
Wrong options come from **confusable neighbors** (2-2) and from the common misreadings below (2-1):
| Concept | Neighbors used as wrong options |
|---|---|
| 독립 t | 대응 t · Mann-Whitney · one-way ANOVA · χ² |
| 대응 t | 독립 t · Wilcoxon 부호순위 · McNemar |
| ANOVA | 여러 번의 t · Kruskal-Wallis · 반복측정 ANOVA |
| χ² | Fisher · McNemar · 독립 t |
| Pearson | Spearman · 단순회귀 · χ² |
| OR / RR / HR | each other; which design gives which |
| SD / SE | each other; σ/√n vs σ |
| p값 misreadings | "H₀가 참일 확률", "효과의 크기", "p > 0.05 → H₀ 참이 증명됨" |
| CI misreadings | "모수가 이 구간에 있을 확률 95%", 0 vs 1 포함 기준 뒤바꾸기 (차이는 0, 비는 1) |
| 1종 / 2종 | swapped; α ↔ β ↔ 1−β |
Option-length check (1-3-1 7) on every build.

## 1-5. Examples (one per type)
- A: `[U6 · 대응 t]` 고혈압 환자 12명에게 신약 투여 전과 4주 후 수축기 혈압을 쟀다. 정규성은 만족한다. 알맞은 검정은? → 대응표본 t검정 / 독립표본 t검정 / Wilcoxon 순위합 검정 / 카이제곱 검정
- B: `[U12 · exp(β) = OR]` 로지스틱 회귀에서 흡연 계수 0.69, OR 2.0 (95% CI 1.3–3.1). 옳은 해석은? → 흡연자는 비흡연자보다 결과 발생 오즈가 2배이며 유의하다 / 위험(확률)이 2배다 / CI가 0을 포함하지 않아 유의하다 / 계수 0.69가 OR이다
- C: `[U9 · 기대빈도]` 2×2 표: 행합 40, 열합 30, 총합 100. 그 칸의 기대빈도는? → `12`
- D: `[U5 · p값]` 옳지 않은 것은? → "p = 0.03은 귀무가설이 참일 확률이 3%라는 뜻이다"
- E: `[U6 · 대응 t]` 전후 자료 before, after로 대응 t검정: `t.test(before, after, ____ = TRUE)` → `paired`
Every explanation ends with `핵심: <key sentence>` (identical each time).

## 1-6. Decisions (user approved 2026-12-25)
1. R output: `[[code:...]]` monospace block added to the app (`docs/덱_형식.md`). No `]]` inside.
2. Learning-theory rules (all decks):
   - **Type A in a 2×2**: same story / different structure (혈압: 전후 → 대응 t, 두 병원 → 독립 t, 정상화 여부 → χ²) and different story / same structure. Every A set has both.
   - **Cumulative test-choice**: every deck from B3 on ends with 5 type-A questions mixing this block's tests with earlier blocks'.
   - **Type D explanations = refutation**: `흔한 오해 → 왜 틀렸나 → 옳은 문장` (then `핵심:`). The six core misconceptions (p = P(H₀), p > 0.05 proves H₀, small p = big effect, CI = 95% probability, SD ↔ SE, correlation = causation) recur in every rotation with new sentences.
   - **Subgoal labels** in calculation/output explanations: ① 자료 형태 ② 가정 ③ H₀ ④ 통계량 ⑤ p/CI 읽기 ⑥ 결론.
   - **Type B crosses representations**: output → which area/number → conclusion sentence.
   - **One running dataset per unit** reused across that unit's questions inside a deck where it fits.
3. Difficulty curve: rotations 1–2 easy (MC, a hint line inside the stem like "(힌트: 같은 사람 전후 → 짝)"); rotation 3 no hints; rotation 4 and 꼼꼼 decks typed, exact.

## Deck list (build order = content file keys)
| Key | Title | Group |
|---|---|---|
| r1_b1 … r1_b6 | 1회전 각인 · B1 기초 … B6 생존 | 1회전 각인 |
| r2_b1 … r2_b6 | 2회전 구별 · B1 … B6 | 2회전 구별 |
| r3_b1 … r3_b6 | 3회전 적용 · B1 … B6 | 3회전 적용 |
| d1, d2 | 검정 고르기 1 (B1–B3) / 2 (전체), 30 each | 검정 고르기 |
| r4_1 … r4_3 | 4회전 섞기 1–3, 30 each, units hidden (label "섞기") | 4회전 섞기 |
| k_b1 … k_b6 | 꼼꼼 점검 · B1 … B6 (typed: test card cells, every output line, full calculation, exact R) | 꼼꼼 점검 |
Generator: `tools/biostat/build.py` + `concepts.py` (key sentences) + `content/<key>.py`.

## 1-7. Progress
- [x] plan approved (user 2026-12-25: "이대로 다 만들어줘")
- [x] B1 rotation 1 · [x] B2 · [x] B3 · [x] B4 · [x] B5 · [x] B6
- [x] rotation 2 · [x] rotation 3 · [x] rotation 4 · [x] 검정 고르기 drills · [x] 꼼꼼 점검 k_b1–k_b6 (29 decks, 744 questions, 2026-12-25)
- [ ] aligned to slides / past exams
