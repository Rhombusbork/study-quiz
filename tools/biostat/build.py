#!/usr/bin/env python3
"""의약통계학 덱 만들기: content/<key>.py → decks/biostat/<key>.json, decks/index.json 에 없으면 추가.

content 파일 형식:
    TITLE = "1회전 각인 · B1 기초"          # 덱 제목. 교재와 맞추지 않은 묶음의 문제가 하나라도 있으면 뒤에 "(일반지식 기반)"이 붙음
    GROUP = "1회전 각인"                     # 홈의 📂 묶음 (보충 덱은 적지 않음: concepts.SUPPLEMENT)
    QS = [dict(c="U6C2", q="문제", ch=["보기1", ...], a="정답", ex="해설", hint="(선택)"), ...]
      - c: concepts.C 의 코드 → 문제 앞에 [단원 · 개념], 해설 끝에 "핵심: ..." 이 붙는다. None 이면 둘 다 안 붙음.
      - ch 가 없으면 입력형. a 는 문자열이나 문자열 목록(여러 표기 허용).
      - strict=True: 적어 둔 표기와 같아야 정답. 검정 이름을 쓰는 문제에 꼭 쓴다. 없으면 낱말 일부만 맞아도
        정답이 된다('윌콕슨의 부호-순위 검정'이 '윌콕슨의 순위합 검정'으로 통과). 숫자를 쓰는 문제도 같다(정답 4에 14가 통과).
      - 문제 순서 = id. 이미 낸 덱에는 끝에만 추가한다(id 불변).
보충 덱은 content/b_<묶음>_<번호>.py. 그 묶음의 문제만, 20문제까지, 제목에 "(일반지식 기반)"이 붙지 않는다.
교재와 맞춘 묶음은 concepts.ALIGNED 에 적는다. 대조표가 빠짐없이 찬 묶음만 적을 수 있다.
검사: 객관식 정답이 보기에 있음, 보기 중복 없음, 덱 ≤ 30문제, 정답 길이 경고(1.4배·8자). 하나라도 걸리면 종료코드 1.
사용: python3 tools/biostat/build.py [key ...]   (없으면 content 전체)
"""
import json, sys, types
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
from concepts import ALIGNED, C, SHEETS, SUPPLEMENT, UNITS  # noqa: E402

OUT = ROOT / "decks" / "biostat"
INDEX = ROOT / "decks" / "index.json"


def load(path):
    """원본을 바로 읽는다. import 캐시(.pyc)는 같은 초에 같은 길이로 고친 파일을 놓친다."""
    m = types.ModuleType(path.stem)
    m.__file__ = str(path)
    exec(compile(path.read_text(encoding="utf-8"), str(path), "exec"), m.__dict__)
    return m


def unit_of(code):
    return code.split("C")[0]


def is_aligned(qs, done=None):
    """모든 문제의 묶음이 교재와 맞춰졌는가. 묶음을 모르는 문제(c=None)가 있으면 아니다."""
    from inventory import bundle_of            # inventory 가 이 파일을 부르므로 여기서 읽는다
    return all(bundle_of(d) in (ALIGNED if done is None else done) for d in qs)


def check_aligned(done=None):
    """ALIGNED 에 적은 묶음의 대조표가 정말 다 찼는가."""
    import inventory as I
    out = []
    for b in ALIGNED if done is None else done:
        path = I.BUNDLES / f"{b}_대조.tsv"
        have = {r["문제"]: r["판정"] for r in I.read_tsv(path)} if path.exists() else {}
        left = [r["문제"] for r in I.rows_for(b) if have.get(r["문제"]) not in I.VERDICTS] if b in I.MAP else ["묶음 이름"]
        if left or not path.exists():
            out.append(f"ALIGNED {b}: 대조표에 판정이 없는 문제 {len(left)}개 {left[:3]}")
    return out


def build(path):
    m = load(path)
    key = path.stem
    problems, questions = [], []
    extra = key.split("_")[1] if key.startswith("b_") else None      # 보충 덱이면 묶음 이름
    limit = 20 if extra else 30
    if len(m.QS) > limit:
        problems.append(f"{key}: 문제 {len(m.QS)}개 ({limit} 초과)")
    if extra:
        from inventory import MAP
        for i, d in enumerate(m.QS, 1):
            if d.get("c") not in MAP.get(extra, []):
                problems.append(f"{key}#{i}: {extra} 묶음의 개념 코드가 아님 ({d.get('c')})")
    for i, d in enumerate(m.QS, 1):
        c = d.get("c")
        if c and c not in C:
            problems.append(f"{key}#{i}: 모르는 개념 코드 {c}")
            c = None
        label = d.get("label") or (f"{UNITS[unit_of(c)]} · {C[c][0]}" if c else None)
        q = {"id": i, "question": (f"[{label}] " if label else "") + d["q"], "answer": d["a"]}
        if "ch" in d:
            ch = d["ch"]
            q["choices"] = ch
            if d["a"] not in ch:
                problems.append(f"{key}#{i}: 정답이 보기에 없음")
            if len(set(ch)) != len(ch):
                problems.append(f"{key}#{i}: 보기 중복")
            wrong = [x for x in ch if x != d["a"]]
            if wrong and len(d["a"]) >= 8 and len(d["a"]) >= 1.4 * max(len(x) for x in wrong):
                problems.append(f"{key}#{i}: 정답 보기가 너무 김 ({len(d['a'])}자 vs {max(len(x) for x in wrong)}자)")
        ex = d.get("ex", "")
        if c:
            ex = (ex + "\n" if ex else "") + "핵심: " + C[c][1]
        if c in SHEETS:
            name, sec = SHEETS[c]
            ex += f"\n📖 시트: {name} {d.get('sheet', sec)}"
        if ex:
            q["explanation"] = ex
        if d.get("hint"):
            q["hint"] = d["hint"]
        if d.get("strict"):
            q["strict"] = True
        questions.append(q)
    deck = {"deckId": f"biostat-{key}", "subject": "의약통계학", "title": m.TITLE + ("" if extra or is_aligned(m.QS) else " (일반지식 기반)"),
            "group": SUPPLEMENT.get(extra, "교재 보충") if extra else m.GROUP, "questions": questions}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{key}.json").write_text(json.dumps(deck, ensure_ascii=False, indent=2) + "\n")
    return key, len(questions), problems


def main():
    keys = sys.argv[1:]
    files = sorted((HERE / "content").glob("*.py")) if not keys else [HERE / "content" / f"{k}.py" for k in keys]
    idx = json.loads(INDEX.read_text())
    all_problems = check_aligned()
    for f in files:
        key, n, probs = build(f)
        all_problems += probs
        entry = f"biostat/{key}.json"
        if entry not in idx["decks"]:
            idx["decks"].append(entry)
        print(f"{key}: {n}문제" + (f", 문제점 {len(probs)}" if probs else ""))
    INDEX.write_text(json.dumps(idx, ensure_ascii=False, indent=2) + "\n")
    for p in all_problems:
        print("  ✗", p)
    sys.exit(1 if all_problems else 0)


if __name__ == "__main__":
    main()
