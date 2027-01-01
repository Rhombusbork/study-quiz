#!/usr/bin/env python3
"""생성기 시험: "(일반지식 기반)" 표시와 보충 덱 규칙. 저장소는 건드리지 않는다. 사용: python3 tools/biostat/test_build.py"""
import json, sys, tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build as B  # noqa: E402
import inventory as I  # noqa: E402

q = lambda c, t="문제": dict(c=c, q=t, ch=["가", "나"], a="가")
fails = 0


def ok(name, cond):
    global fails
    fails += not cond
    print("✅" if cond else "✗", name)


def deck(key, qs):
    (tmp / f"{key}.py").write_text(f"TITLE = '제목'\nGROUP = '묶음'\nQS = {qs!r}\n")
    _, _, bad = B.build(tmp / f"{key}.py")
    d = json.loads((tmp / f"{key}.json").read_text())
    return d["title"], d["group"], bad


with tempfile.TemporaryDirectory() as t:
    tmp = B.OUT = I.BUNDLES = Path(t)
    mark = "제목 (일반지식 기반)"
    both = [q("U6C1"), q("U6C2")]
    B.ALIGNED[:] = []
    ok("맞춘 묶음이 없으면 표시가 남음", deck("r9", both)[0] == mark)
    B.ALIGNED[:] = ["M8"]
    ok("일부 묶음만 맞추면 표시가 남음", deck("r9", both)[0] == mark)
    ok("M8 문제만 있으면 표시가 빠짐", deck("r9", [q("U6C1"), q("U6C3")])[0] == "제목")
    ok("U6C3 의 대응 문제는 M9 이라 표시가 남음", deck("r9", [q("U6C3", "전후 자료의 부호순위 검정")])[0] == mark)
    ok("묶음을 모르는 문제가 있으면 표시가 남음", deck("r9", [q("U6C1"), q(None)])[0] == mark)
    ok("대조표 없이 적으면 걸림", any("ALIGNED M8" in x for x in B.check_aligned()))
    rows = I.rows_for("M8")
    full = [r | {"판정": "맞음"} for r in rows]
    I.write_tsv(tmp / "M8_대조.tsv", full)
    ok("대조표가 다 차면 통과", not B.check_aligned())
    I.write_tsv(tmp / "M8_대조.tsv", full[:-1] + rows[-1:])
    ok("판정 한 칸이 비면 걸림", any("1개" in x for x in B.check_aligned()))
    B.ALIGNED[:] = ["M8", "M9"]
    ok("두 묶음을 다 맞추면 표시가 빠짐", deck("r9", both)[0] == "제목")
    B.ALIGNED[:] = []
    ok("보충 덱: 표시 없음, 두 군 평균 비교", deck("b_M8_1", [q("U6C1")]) == ("제목", "두 군 평균 비교", []))
    ok("보충 덱: 이름을 정하지 않은 묶음은 교재 보충", deck("b_M1_1", [q("U1C1")])[1] == "교재 보충")
    ok("보충 덱: 다른 묶음 문제는 걸림", bool(deck("b_M8_1", [q("U7C1")])[2]))
    ok("보충 덱: 21문제는 걸림", bool(deck("b_M8_1", [q("U6C1")] * 21)[2]))
print("실패", fails)
sys.exit(1 if fails else 0)
