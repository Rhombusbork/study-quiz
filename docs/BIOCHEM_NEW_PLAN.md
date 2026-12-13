# 생화학 신규 문제 (미출제 기전·원리) — plan

> Source of concepts: `~/study/system/_hub/생화학_출제경향_미출제기전.md` (★ items, textbook-checked)
> + `~/study/materials/biochemistry/교재_OCR/정리/Ch08.md`~`Ch12.md`. Style: `QUIZ_PLANNING_METHOD.md` 1-3-1.
> Branch `2026-2-final`. Generators: `~/study/.tools/bio/new_*.py` (concept table in `new_concepts.py`, shared by every rotation).

## Why these questions
Past exams repeat the same mechanisms; these 32 concepts are the ones the textbook covers but past exams have **not** asked.
2025-2 added many "왜 그런가" principle questions, so the new set starts from principles.

## Concept list (32, fixed — codes used by all rotations)
N1–N4 Ch08 · D1–D5 Ch09 · L1–L7 Ch10 · M1–M8 Ch11 · S1–S8 Ch12. Code → key sentence: `new_concepts.py`.

## Rotations (user's request: basics first, then detail)
| Rotation | Variants | Content | State |
|---|---|---|---|
| 1 각인 | V1·V2·V3·V4 | definition ↔ term, short answer, "아닌 것". One fact per question | ✅ 7 decks, 176 q |
| 2 구별 | V5·V6·V8 | true/false statements on the same axis, confusable partner pairs (테이-삭스↔니만-픽, 플리파제↔플로파제, 시각↔β-아드레날린) | 다음 |
| 3 적용 | V7·V9 | drug/disease cases, past-exam essay format (키워드 지정형), graphs | |
| 4 섞기 | all | across chapters, long mechanisms as step chains (`axis_next_lib.py`) | |

## Rules kept in every rotation
- Question text starts with `[Ch · 개념 이름]`; explanation ends with `핵심: <key sentence>` identical each time.
- Wrong options are confusable neighbors (same family, paired item, one step off, direction flipped), never filler.
- Build script warns when the answer is 1.4× the longest wrong option (≥ 8 chars); every deck shipped with 0 warnings.
- Marked in the source doc as **not in the textbook** → never the answer: 백일해 독소, JAK-STAT, 오메프라졸, Wee1, CAK, γ-카복실화.

## What was built (2026-12-14, finished)
All 53 new topics live in the concept sheet `~/study/system/읽기/biochemistry/모범답안_뼈대.md` as topics 31–83,
after the 30 past-exam topics, ordered **basic principles first (31–50), then long mechanisms (51–83)**.
`python3 ~/study/system/tools/sheet2deck.py` builds 생화학 정련 `set-01`–`set-115` (빈칸 → 부분서술) and then
`build_essay_decks.py` appends `set-116`–`set-124` (개선된 전체서술, 지정 용어 + 75% 핵심어). 1147 items total.

| Block | Topics | Content |
|---|---|---|
| 31–36 | Ch08 | 이중나선 안정화 · 변성/Tm/과색 · 자발적 손상 4종 · DNA 메틸화 · 화학 합성 방향 · 조절 뉴클레오타이드 |
| 37–41 | Ch10 | 녹는점 원리 · 산패/부분 수소화 · ω 번호 · 포스포리페이스 · 아이코사노이드 |
| 42–48 | Ch11 | 막 비대칭 3효소 · 아쿠아포린 · GLUT/Kt · 지질 뗏목 · 막 굴곡 · 측면 확산 · 수송 열역학 |
| 49–50 | Ch12 | 핵 수용체 · 조직별 차이와 일반 원리 |
| 51–55 | Ch11 | ATP 분해효소 4종 · SERCA · ABC/MDR1 · CFTR · SNARE 반융합 |
| 56–71 | Ch12 | 시각 · β-아드레날린 · 종결/탈감작/편향 · NO-PKG · Ras · 인슐린 PI3K · 교차반응 · 모듈 결합 · CDK · p53-pRb · 종양유전자 3분류 · 항암제 · 세포자멸사 외인성 · 칼모둘린 · 활동전위/독소 · 콜레라 분자기전 |
| 72–75 | Ch10 | 테이-삭스 · 비타민 K/와파린 · 비타민 A 두 갈래 · PAF/플라스말로젠 |
| 76–82 | Ch09·Ch08 | CRISPR · 클로닝 선별 · 벡터 3종 · 발현계 · 친화 꼬리표 · 상호작용 3법 · 일루미나/SMRT |
| 83 | Ch12 | FRET |

Script changes: `build_essay_decks.py` now numbers its decks after the last regular set and deletes its own previous
output, so the sheet can keep growing. Topic type rule (ask before building) → `QUIZ_PLANNING_METHOD.md` 0절 0번.
