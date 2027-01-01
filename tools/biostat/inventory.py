#!/usr/bin/env python3
"""묶음 대조표: 묶음의 개념 코드를 가진 기존 문제를 content 전체(r4·d 포함)에서 모아 bundles/<묶음>_대조.tsv 를 만든다.

사용: python3 tools/biostat/inventory.py M8          대조표 만들기. 이미 있으면 적어 둔 판정은 두고 빠진 줄만 더한다.
      python3 tools/biostat/inventory.py --점검      모든 문제가 정확히 한 묶음에 들어가는지 센다.
보충 덱(b_*)은 기존 문제가 아니므로 넣지 않는다. 판정 종류는 docs/BIOSTAT_STUDY_PLAN.md §4.
"""
import csv, re, sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from build import load  # noqa: E402

CONTENT, BUNDLES = HERE / "content", HERE / "bundles"
# 묶음 → 개념 코드. U6C3 은 두 묶음에 걸쳐 있어 SPLIT 으로 가른다.
MAP = {
    "M1": ["U1C1", "U1C2", "U1C3", "U1C4", "U1C5", "U1C6"], "M2": ["U2C1", "U2C2", "U2C3", "U2C4", "U2C5", "U2C6", "U2C7"], "M3": ["U3C1", "U3C2", "U3C4"], "M4": ["U3C3"],
    "M5": ["U4C1", "U4C2"], "M6": ["U4C3", "U5C1"], "M7": ["U5C2", "U5C3", "U5C4"],
    "M8": ["U6C1", "U6C3"], "M9": ["U6C2", "U6C3", "U6C4", "U6C5"], "M10": ["U7C1", "U7C2", "U7C3"],
    "F1": ["U9C1", "U9C2"], "F2": ["U9C3"], "F3": ["U10C1", "U10C2", "U10C3"], "F4": ["U11C1", "U11C2", "U11C3"],
    "F5": ["U12C1", "U12C2", "U12C3"], "F6": ["U13C1", "U13C2", "U13C3"], "F7": [],
}
# 대응 자료가 나오면 M9, 나머지(순위합, 정규성 일반, 비모수 일반)는 M8.
PAIRED = re.compile(r"부호-?순위|전후|paired|after ?- ?before|같은 (환자|사람|대상)|전과 ")
COLS = ["문제", "코드", "지문", "정답", "판정", "쪽", "고칠 내용"]
VERDICTS = ["맞음", "고침", "교재에 없음", "교재 오류", "보류"]


def bundle_of(d):
    c = d.get("c")
    if c == "U6C3":
        return "M9" if PAIRED.search(f"{d['q']} {d['a']}") else "M8"
    return next((b for b, codes in MAP.items() if c in codes), None)


def questions(content=CONTENT):
    """(덱#번호, 문제 dict) — 번호 = 덱 안의 id."""
    for f in sorted(Path(content).glob("*.py")):
        if not f.stem.startswith("b_"):
            for i, d in enumerate(load(f).QS, 1):
                yield f"{f.stem}#{i}", d


def rows_for(bundle, content=CONTENT):
    flat = lambda s: re.sub(r"\s+", " ", str(s)).strip()
    return [{"문제": k, "코드": d["c"], "지문": flat(d["q"])[:80],
             "정답": flat(d["a"][0] if isinstance(d["a"], list) else d["a"]), "판정": "", "쪽": "", "고칠 내용": ""}
            for k, d in questions(content) if bundle_of(d) == bundle]


def read_tsv(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def write_tsv(path, rows):
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, COLS, delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def main():
    if sys.argv[1:] == ["--점검"]:
        n = Counter(bundle_of(d) for _, d in questions())
        print(" · ".join(f"{b} {n[b]}" for b in MAP), f"· 합계 {sum(n.values())} · 묶음 없음 {n[None]}")
        sys.exit(1 if n[None] else 0)
    if len(sys.argv) != 2 or sys.argv[1] not in MAP:
        sys.exit(__doc__)
    b = sys.argv[1]
    path, rows = BUNDLES / f"{b}_대조.tsv", rows_for(b)
    old = {r["문제"]: r for r in read_tsv(path)} if path.exists() else {}
    BUNDLES.mkdir(exist_ok=True)
    write_tsv(path, [old.get(r["문제"], r) for r in rows])
    gone = sorted(set(old) - {r["문제"] for r in rows})
    print(f"{b}: {len(rows)}문제, 새 줄 {sum(r['문제'] not in old for r in rows)}, 판정 빈칸 "
          f"{sum(not old.get(r['문제'], r)['판정'] for r in rows)} → {path.name}" + (f", 빠진 줄 {gone}" if gone else ""))


if __name__ == "__main__":
    main()
