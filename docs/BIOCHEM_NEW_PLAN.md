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

## Rotation 1 decks
| Deck | Concepts | Q |
|---|---|---|
| `new1-ch08` 핵산 기본 원리 | N1–N4 | 26 |
| `new1-ch09` DNA 기술 기본 원리 | D1–D5 | 30 |
| `new1-ch10` 지질 기본 원리 | L1–L7 | 30 |
| `new1-ch11-1` 펌프와 수송체 | M1–M4 | 18 |
| `new1-ch11-2` 막 비대칭·물·융합 | M5–M8 | 16 |
| `new1-ch12-1` 시각·β-아드레날린·NO·p53 | S1–S4 | 24 |
| `new1-ch12-2` CDK·인슐린·활동전위·핵 수용체 | S5–S8 | 24 |
