# 퀴즈 앱 (~/study/quiz)

개인용 퀴즈 웹앱. 덱 JSON을 `decks/`에 넣고 `decks/index.json`에 한 줄 더하면 앱에서 풀린다.
배포는 GitHub Pages: 시험 브랜치에 push하면 main의 워크플로가 `.github/pages-branch`에 적힌 브랜치를 배포한다. 공통 규칙은 `~/study/CLAUDE.md`.

## 작업 → 문서
| 작업 | 읽을 문서 |
|---|---|
| 시험 대비 덱 만들기 | `docs/QUIZ_PLANNING_METHOD.md` (계획서 → 승인 → 제작), 과목 계획 `docs/<과목>_*_PLAN.md` |
| 정련 덱(`*-refine`) | `~/study/system/method/퀴즈_변환.md` (시트 → `sheet2deck.py`, JSON 손으로 안 씀) |
| 덱 JSON 형식·필드·그림 | `docs/덱_형식.md`, 구조식·반응식 `docs/FORMAT.md` |
| 앱 코드 고치기 | `docs/앱_구조.md` (설계 원칙·렌더러·엔진·저장), 끝나면 `docs/DEVLOG.md`에 기록 |
| 앱 켜기 | `docs/HOW_TO_RUN.md` |

## 늘 지킬 것
- 순수 HTML·CSS·JS(ES 모듈), 빌드 없음. 외부 라이브러리는 상의 후에만.
- 설계 원칙이나 덱 형식을 바꿔야 하면 코드를 고치기 전에 사용자에게 묻는다.
- 재료는 `~/study/materials/<과목>/`, 사용자 기록은 `~/study/system/notes/<과목>/`.
- 덱은 시험 브랜치(지금 `2026-2-final`)에 커밋하고 묻지 않고 push. main에는 앱 코드만.

## 클라우드(휴대폰) 세션
`~/study/system`이 없으면 클라우드다. 자료는 첨부를 부탁하고 지어내지 않는다. 시험 브랜치로 옮겨 작업하고, push가 안 되면 시험 브랜치로 가는 PR 링크를 준다.
