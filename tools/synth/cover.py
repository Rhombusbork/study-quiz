#!/usr/bin/env python3
"""단계 a 검사: 그 쪽들의 책 그림이 모두 반응(fig) 또는 left_out 에 들어갔는지, 쪽 번호가 맞는지 본다. 틀리면 종료 코드 1.

~/study/.tools/venv/bin/python tools/synth/cover.py T02 212-215   (책 쪽 번호; 이 PC의 교재 변환본만 읽는다)
"""
import re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check import check_theme  # noqa: E402
from schema import load  # noqa: E402

BOOK = Path.home() / "study/materials/drug_synthesis/교재_변환/완결본"


def figures():
    """{그림 이름: 책 쪽}"""
    out, page = {}, ""
    for f in sorted(BOOK.glob("[0-9]*.md")):
        for line in f.read_text().splitlines():
            if m := re.match(r"<!-- \S+ · 책 (\d+)쪽", line):
                page = m[1]
            for g in re.findall(r"\(\.\./fig/([^/)]+)\.(?:png|jpg)\)", line):
                out[g] = page
    return out


def check(t, lo, hi, figs):
    used = {}
    for r in t["reactions"]:
        for g in r["fig"].split():
            used.setdefault(g, []).append(r)
    left = {g for g, why in t["left_out"] if why.strip()}
    want = {g for g, p in figs.items() if p and lo <= int(p) <= hi}
    out = [f"{g} ({figs[g]}쪽): 반응에도 left_out 에도 없다" for g in sorted(want - used.keys() - left)]
    out += [f"{g}: 책에 없는 그림 이름" for g in sorted((used.keys() | left) - figs.keys())]
    out += [f"{r['id']}: 쪽 {r['page']} 인데 그림 {g} 는 {figs[g]}쪽" for g, rs in used.items() if g in figs
            for r in rs if r["page"] != figs[g]]
    ids = [r["id"] for r in t["reactions"]]
    out += [f"{i}: 반응 번호 겹침" for i in sorted({i for i in ids if ids.count(i) > 1})]
    return out, len(want)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    t = load(sys.argv[1])
    lo, hi = map(int, sys.argv[2].split("-"))
    bad, n = check(t, lo, hi, figures())
    bad += check_theme(t)
    k = sum(lo <= int(r["page"]) <= hi for r in t["reactions"])
    print(f"{'❌' if bad else '✅'} {t['id']} {lo}-{hi}쪽: 그림 {n}장, 반응 {k}개, 오류 {len(bad)}개")
    for b in bad:
        print("  -", b)
    sys.exit(bool(bad))
