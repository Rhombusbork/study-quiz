import json, sys
HERE = __import__("os").path.dirname(__import__("os").path.abspath(__file__))
sys.path.insert(0, HERE)
from tree_lib import parse, ancestors, particle, flow
from lecture_order import sec_of, range_title
from blanks import blank, BLANKS
from reverse import reverse_of, REVERSE

nodes = parse(HERE + "/tree.txt")
# 강의 절(개념시트 §) 순서 → 같은 절 안에서는 트리 순서(상위가 먼저)로 늘어놓고 10문제씩 끊는다.
allq = []
problems = []
for n in nodes:
    if n["parent"] is None:
        continue
    anc = ancestors(n)
    hint = anc[-2:]
    top = hint[0]
    full = " ⊃ ".join(a["name"] for a in anc) + " ⊃ " + n["name"]
    rev = reverse_of(n)
    if rev:
        # 묶음 문제는 뒤집어 묻는다: 묶음 이름을 주고 구성 요소를 쓰게 한다 (자기채점).
        body, lines = rev
        qtext = f"[{' ⊃ '.join(a['name'] for a in hint)} ⊃ {n['name']}] {body}"
        exp = (f"정답:\n" + "\n".join(f"- {l}" for l in lines) + "\n"
               f"정의: {n['name']} = {n['phrase']}" + (f". {n['note']}" if n["note"] else "") + "\n"
               f"포함관계: {full}\n"
               f"흐름도:\n{flow(n, top)}")
        allq.append(dict(question=qtext, answer=" / ".join(lines), explanation=exp, type="selfcheck",
                         _sec=sec_of(n), _sort=(sec_of(n), nodes.index(n))))
        continue
    qphrase, missing = blank(n)
    for m in missing:
        problems.append(f"빈칸 규칙 문구를 못 찾음: {n['name']} / {m}")
    qtext = f"[{' ⊃ '.join(a['name'] for a in hint)} ⊃ ?] {qphrase}{particle(qphrase)}?"
    answers = [n["name"]] + [a for a in n["aliases"] if a != n["name"]]
    for a in answers:
        if a in qphrase and len(a) > 1:
            problems.append(f"답 '{a}'이 문제에 노출: {n['name']}")
    alt = f" ({' · '.join(n['aliases'])}도 정답)" if n["aliases"] else ""
    full = " ⊃ ".join(a["name"] for a in anc) + " ⊃ " + n["name"]
    exp = (f"정답: {n['name']}{alt}\n"
           f"정의: {n['name']} = {n['phrase']}" + (f". {n['note']}" if n["note"] else "") + "\n"
           f"포함관계: {full}\n"
           f"흐름도:\n{flow(n, top)}")
    allq.append(dict(question=qtext, answer=answers, explanation=exp, _sec=sec_of(n), _sort=(sec_of(n), nodes.index(n))))

allq.sort(key=lambda q: q["_sort"])
out = {}
for pi in range(0, len(allq), 10):
    qs = allq[pi:pi + 10]
    gid = f"{pi // 10 + 1:02d}"
    title = f"포함관계 {gid} · {range_title([q['_sec'] for q in qs])} ({pi + 1}~{pi + len(qs)})"
    out[gid] = {"deckId": f"ethics-applied-hier-{gid}", "subject": "윤리학 응용", "title": title,
                "questions": [dict({"id": i, "question": q["question"], "answer": q["answer"], "explanation": q["explanation"]}, **({"type": q["type"]} if q.get("type") else {})) for i, q in enumerate(qs, 1)]}
if __name__ == "__main__":
    import os
    od = sys.argv[1]
    os.makedirs(od, exist_ok=True)
    import glob
    for f in glob.glob(f"{od}/hier-*.json"):
        os.remove(f)
    for gid, d in out.items():
        json.dump(d, open(f"{od}/hier-{gid}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
        print(gid, d["title"], len(d["questions"]))
    print("\n".join(problems))
    # edges
    edges = sum(1 for n in nodes if n["parent"])
    print("edges", edges, "questions", sum(len(d["questions"]) for d in out.values()))
