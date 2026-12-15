import json, sys
HERE = __import__("os").path.dirname(__import__("os").path.abspath(__file__))
sys.path.insert(0, HERE)
from tree_lib import parse, ancestors, particle, flow

nodes = parse(HERE + "/tree.txt")
GROUPS = [
    ("1", "포함관계 ① 약사의 윤리 · 법과 윤리 · 도덕", ["약사의 윤리", "도덕 기준에 대한 입장", "사회규범"]),
    ("2", "포함관계 ② 윤리학과 윤리이론", ["윤리학"]),
    ("3", "포함관계 ③ 4대 원칙: 자율성 존중 · 해악금지 · 선행", ["자율성 존중", "해악금지", "선행", "4대 원칙"]),
    ("4", "포함관계 ④ 4대 원칙: 정의 · 약사의 실천윤리", ["정의", "약사의 실천윤리"]),
    ("5", "포함관계 ⑤ 사회윤리 · 직업과 전문직", ["윤리의 주체와 범위", "직업"]),
    ("6", "포함관계 ⑥ 생명윤리 현장", ["생명윤리"]),
    ("7", "포함관계 ⑦ 과학기술과 연구윤리", ["과학기술과 윤리"]),
]
def group_of(n):
    chain = [a["name"] for a in ancestors(n)] + [n["name"]]
    best = None
    for gid, _, keys in GROUPS:
        for i, nm in enumerate(chain):
            if nm in keys and (best is None or i >= best[1]):
                best = (gid, i)
    return best[0]

decks = {g[0]: [] for g in GROUPS}
problems = []
for n in nodes:
    if n["parent"] is None:
        continue
    anc = ancestors(n)
    hint = anc[-2:]
    top = hint[0]
    qtext = f"[{' ⊃ '.join(a['name'] for a in hint)} ⊃ ?] {n['phrase']}{particle(n['phrase'])}?"
    answers = [n["name"]] + [a for a in n["aliases"] if a != n["name"]]
    for a in answers:
        if a in n["phrase"] and len(a) > 1:
            problems.append(f"답 '{a}'이 문제에 노출: {n['name']}")
    alt = f" ({' · '.join(n['aliases'])}도 정답)" if n["aliases"] else ""
    full = " ⊃ ".join(a["name"] for a in anc) + " ⊃ " + n["name"]
    exp = (f"정답: {n['name']}{alt}\n"
           f"정의: {n['name']} = {n['phrase']}" + (f". {n['note']}" if n["note"] else "") + "\n"
           f"포함관계: {full}\n"
           f"흐름도:\n{flow(n, top)}")
    decks[group_of(n)].append(dict(question=qtext, answer=answers, explanation=exp))

out = {}
for gid, title, _ in GROUPS:
    qs = decks[gid]
    for i, q in enumerate(qs, 1):
        q["id"] = i
    out[gid] = {"deckId": f"ethics-applied-hier-{gid}", "subject": "윤리학 응용", "title": title,
                "questions": [{"id": q["id"], "question": q["question"], "answer": q["answer"], "explanation": q["explanation"]} for q in qs]}
if __name__ == "__main__":
    import os
    od = sys.argv[1]
    os.makedirs(od, exist_ok=True)
    for gid, d in out.items():
        json.dump(d, open(f"{od}/hier-{gid}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
        print(gid, d["title"], len(d["questions"]))
    print("\n".join(problems))
    # edges
    edges = sum(1 for n in nodes if n["parent"])
    print("edges", edges, "questions", sum(len(d["questions"]) for d in out.values()))
