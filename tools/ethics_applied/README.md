# 윤리학 응용 덱 생성기

`decks/ethics-applied-refine/` 의 JSON은 손으로 고치지 말고 여기서 고친 뒤 다시 만든다.

- `tree.txt` : 약학윤리 개념 포함관계 트리 (한 줄 = 개념, 2칸 들여쓰기 = 한 단계 아래).
  `이름 | 별칭(쉼표) | 정의(문제 문구) | 메모`. `~` 로 시작하면 묶음 제목(문제 없음). `이름{키}` 는 이름이 겹칠 때 키를 따로 준다.
- `build_hier.py` : 포함관계 주관식. 모든 부모-자식 연결을 1문항씩 만들어 강의 절(개념시트 §1~18) 순서, 같은 절 안에서는 상위 개념이 먼저 오게 늘어놓고 10문항씩 끊는다 → `hier-01~24.json`.
- `cases*.py` + `build_essay.py` : 응용 서술형(write: 입력칸에 써서 제출하면 모범답안, 채점 없음). 모범답안 안의 `⟦개념⟧` / `⟦표시|개념⟧` 표시로 개념어 사용 횟수를 센다.
  개념마다 3회 미만이면 목록을 출력한다. 기존·강의 사례를 먼저, 새 사례를 그다음에 강의 절 순서로 늘어놓고 10문항씩 끊는다 → `essay-01~09.json`, `coverage.json`.
- `lecture_order.py` : 노드와 사례를 강의 절에 대응시키는 표(`SEC`, `CASE_SEC`)와 덱 제목용 절 이름. 새 노드는 부모의 절을 물려받고, 새 사례는 `CASE_SEC`에 제목을 넣어야 한다.
- `blanks.py` : 포함관계 문제 문장에 답이나 답의 핵심 부분이 보이는 곳을 빈칸 ( )으로 가리는 규칙. 해설의 정의는 원래 문장 그대로다. 문구를 못 찾으면 build_hier.py가 경고한다.
- `bundles.py`: 묶음 문제 22개. 묶음 이름을 보여 주고 구성 요소를 빈칸 ( )으로 가려 채우게 한다 (keywords로 자동 채점, 순서 무관). 구성 요소를 하나씩 묻는 문제들 바로 뒤에 온다.

```
cd tools/ethics_applied
python3 build_hier.py ../../decks/ethics-applied-refine
python3 build_essay.py ../../decks/ethics-applied-refine cases1 cases2 cases3 cases4 cases5 cases6 cases7 cases8 cases9 cases10 cases11 cases12 cases13 cases14
python3 build_essay.py - cases1 ... cases14   # 확인만 (파일 안 씀)
```
