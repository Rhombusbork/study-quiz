"""의약품합성학 테마 데이터 형식. 그림(mech.py)·검사(check.py)·덱(build.py)이 모두 themes/T<nn>_<이름>.py 하나에서 나온다.

테마 파일은 THEME = dict(...) 하나를 둔다 (보기: themes/_sample.py).
  id "T02" · name · section "4.2.1" · pages "215-230"
  reactions  [rxn(...)]      책의 반응. page 필수, 확인 안 된 자리는 warn 에 적고 문항에 쓰지 않는다
  left_out   [(그림 파일, 뺀 까닭)]
  mechanisms [mech(...)]     메커니즘 하나 = step(...) 여러 개, 한 단계에 사건 하나
  concepts   [concept(...)]  옳은 문장 / 틀린 문장 / 까닭
  facts      [fact(...)]     축 ①~⑦ 문항 재료. 오답마다 그 보기가 노리는 오해를 적는다 (축 ⑦은 concepts 로도 만들어진다)
  cells      [cell(...)]     훑기 지도의 칸 (무엇 → 무엇, 어느 방법). warn 없는 반응은 정확히 한 칸에 들어간다
  nodes      {이름: SMILES}  지도에 그릴 작용기 구조. R 은 *, R¹ 은 [1*] 로 쓴다 ("*O"). 없으면 이름만 나온다.
             방향을 맞출 그림은 SMILES 대신 mol(..., turn={번호: 자리})
  compare    [table(...)]    같은 변환을 하는 시약 비교표
  cards      {파일 이름: (제목, [mol(...)])}  원리 글에 넣는 구조 모음 그림. 글에서 ![..](그림/<이름>.png)
원리 글은 같은 이름의 themes/T<nn>_<이름>.md (build.py 가 공부 기록 맨 앞에 넣는다).

원자 번호: 화살표·색은 SMILES 의 지도 번호([C:2])로 가리킨다. 한 단계 안에서 번호는 겹치지 않고,
같은 원자는 양쪽(left/right)과 다음 단계에서도 같은 번호를 쓴다. 옮겨지는 H 는 [H:5] 로 드러내 쓴다.
고리의 결합이 반응에 끼면 C1=CC=CC=C1 꼴로 이중결합 자리를 적는다(적은 대로 그려진다). 구경만 하는 고리는 c1ccccc1.
화살표 (출발, 도착): 전자쌍 하나의 이동.
  7        고립전자쌍 (원자 7)      (2, 3)  결합 2-3 의 전자쌍
  7 → 2        7-2 새 결합             (2, 3) → 3    결합이 끊기고 전자쌍은 3 에
  7 → (7, 2)   7=2 처럼 결합 차수 +1    (2, 3) → 9    3-9 새 결합 (둘째로 쓴 원자가 결합을 만든다)
  (2, 3) → (3, 4)   2-3 차수 -1, 3-4 차수 +1

check.py 가 요구하는 것:
- 왼쪽과 오른쪽의 원자·전하·번호가 같다. 떠난 이온·부산물도 오른쪽에 쓴다.
- 1단계 뒤로 새로 넣는 분자는 reagent=True, 나머지는 앞 단계 오른쪽에 나온 것이어야 한다.
- 색 "lg" 는 그 단계에서 실제로 떠나는 원자에만 칠한다.
- stereo 줄에는 변하는 입체중심마다 RDKit R/S 를 이 꼴로 적는다: "(S)→(R) 반전", "(S)→평면", "평면→(R)", 새 이중결합은 "→(E)".
  한 단계 치환인데 유지로 그리려면 SNi 라고 적는다.
"""
import importlib.util
from pathlib import Path

ROLES = {"nu": "친핵체", "e": "친전자체", "lg": "이탈기", "h": "옮겨지는 H"}
AXES = "①②③④⑤⑥⑦"


def mol(smi, label="", roles=None, turn=None, reagent=False):
    """분자 하나. roles {지도번호: "nu"|"e"|"lg"|"h"}, turn (a, b) = 결합 a→b 가 오른쪽을 보게 돌림,
    turn {지도번호: (x, y)} = 그 자리에 맞춰 놓음(결합 길이 1. 다르면 옆 분자와 크기가 달라 보인다). 비우면 앞 단계에 나온 같은 원자들의 방향을 따른다.
    reagent=True 는 시약에서 온 것: 문제판 출발물로 그리지 않는다(화살표 위 글자에 이미 있음)."""
    return dict(smi=smi, label=label, roles=roles or {}, turn=turn, reagent=reagent)


def step(title, kind, left, right, arrows, say, pka="", name="", why="", stereo="", under=""):
    """한 단계. kind = 반응 종류(화살표 위), under = 화살표 아래 조건. 나머지는 그림 밑 줄."""
    return dict(title=title, kind=kind, left=left, right=right, arrows=arrows, say=say,
                pka=pka, name=name, why=why, stereo=stereo, under=under)


def mech(id, title, reagent, steps, cond="", reactions=(), page="", source="", start="", also="", fix=()):
    """문제판에는 첫 단계 left + reagent/cond 만 나온다. 첫 단계가 시약끼리의 반응이면 start = 출발물의 이름표.
    source = 책에 없는 단계의 근거('교재에 없음 …'). also = 다르게 그려도 맞는 답(스스로 채점할 때 읽는 줄).
    fix = 붐비는 중심을 펴는 손질 [("spread", 중심), ("swap", 중심, 가지, 가지)], 지도번호로 (mech.reshape)."""
    return dict(id=id, title=title, reagent=reagent, cond=cond, steps=steps,
                reactions=list(reactions), page=page, source=source, start=start, also=also, fix=fix)


def rxn(id, page, start, reagent, product, cond="", stereo="", fig="", note="", warn=""):
    return dict(id=id, page=page, start=start, reagent=reagent, product=product, cond=cond,
                stereo=stereo, fig=fig, note=note, warn=warn)


def concept(id, true, false, why, page=""):
    return dict(id=id, true=true, false=false, why=why, page=page)


def fact(id, axis, ask, answer, wrong, why, page="", reaction="", concept=""):
    """wrong = [(보기, 노리는 오해), ...] 3~4개. concept = 개념 id (해설 끝에 '핵심:' 문장으로 붙는다)."""
    return dict(id=id, axis=axis, ask=ask, answer=answer, wrong=wrong, why=why, page=page, reaction=reaction,
                concept=concept)


def cell(start, product, family, reagents, reactions, key=""):
    """지도 한 칸. start/product = 작용기 이름, family = 방법 계열, key = 한 줄 특징(입체·한계)."""
    return dict(start=start, product=product, family=family, reagents=reagents, reactions=list(reactions), key=key)


def table(title, cols, rows):
    return dict(title=title, cols=cols, rows=rows)


def load(name):
    """'T02' 나 '_sample' 처럼 앞부분만 줘도 themes/ 에서 찾는다."""
    hits = sorted((Path(__file__).parent / "themes").glob(f"{name}*.py"))
    assert len(hits) == 1, f"테마 {name}: 파일 {len(hits)}개"
    spec = importlib.util.spec_from_file_location("theme", hits[0])
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.THEME
