import json, re, sys, collections, importlib
HERE = __import__("os").path.dirname(__import__("os").path.abspath(__file__))
sys.path.insert(0, HERE)
from tree_lib import parse
from lecture_order import CASE_SEC, CASE_RANK, SECTION_NAMES, range_title
nodes = parse(HERE + "/tree.txt")
KEYS = []
for n in nodes:
    if not n["container"] and n["key"] not in KEYS:
        KEYS.append(n["key"])
CASES = []
for mod in sys.argv[2:]:
    CASES += importlib.import_module(mod).CASES
# 기존·강의 사례 먼저(강의 순서), 그다음 새 사례(강의 순서)
OLD = lambda c: c["src"] != "새 사례"
CASES.sort(key=lambda c: (0 if OLD(c) else 1, CASE_SEC[c["title"]], CASE_RANK[c["title"]]))
TOK = re.compile(r"⟦([^⟧|]+)(?:\|([^⟧]+))?⟧")
count = collections.Counter()
bad = []
def render(text, used):
    def rep(m):
        disp, key = m.group(1), (m.group(2) or m.group(1))
        if key not in KEYS:
            bad.append(key)
        if key not in used:
            used.append(key)
        return disp
    return TOK.sub(rep, text)
def strip(t):
    return TOK.sub(lambda m: m.group(1), t)
qs = []
for i, c in enumerate(CASES, 1):
    issue_used = []
    issue = render(c["issue"], issue_used)
    lines = [f"쟁점: {issue}"]
    heads = []
    for j, (label, text) in enumerate(c["answers"]):
        used = []
        body = render(text, used)
        L = "ABC"[j]
        heads.append(f"{L}. {label}")
        lines.append(f"\n{L}. {label}: {body}\n　개념어: {' · '.join(used)}")
        for k in used:
            count[k] += 1
    qs.append(dict(id=i, type="selfcheck",
        question=f"[응용 서술형 {i} · {c['title']}] ({c['src']} · §{CASE_SEC[c['title']]} {SECTION_NAMES[CASE_SEC[c['title']]]})\n{strip(c['case'])}\n\n▶ {strip(c['ask'])} 쟁점을 밝히고, 윤리 이론·원칙과 개념어를 사례 사실에 붙여 입장을 정당화하시오. 대안과 반대 입장도 한 줄씩.",
        answer="모범답안 방향 — " + " / ".join(heads),
        explanation="\n".join(lines)))
if __name__ == "__main__":
    print("bad keys:", sorted(set(bad)))
    miss = [(k, count[k]) for k in KEYS if count[k] < 3]
    print("questions", len(qs), "concepts", len(KEYS), "under3", len(miss))
    print(" / ".join(f"{k}:{v}" for k, v in miss))
    print("min", min(count[k] for k in KEYS))
    if sys.argv[1] != "-":
        import glob, os
        for f in glob.glob(f"{sys.argv[1]}/essay-*.json"):
            os.remove(f)
        # 10문제씩 한 세트, 강의 순서 그대로
        for pi in range(0, len(qs), 10):
            part = [dict(q) for q in qs[pi:pi + 10]]
            cs = CASES[pi:pi + 10]
            no = pi // 10 + 1
            segs = []
            for kind, grp in (("기존 사례", [c for c in cs if OLD(c)]), ("새 사례", [c for c in cs if not OLD(c)])):
                if grp:
                    segs.append(f"{kind} {range_title([CASE_SEC[c['title']] for c in grp])}")
            d = {"deckId": f"ethics-applied-essay-{no:02d}", "subject": "윤리학 응용",
                 "title": f"응용 서술형 {no:02d} · {' + '.join(segs)} ({part[0]['id']}~{part[-1]['id']})",
                 "questions": part}
            json.dump(d, open(f"{sys.argv[1]}/essay-{no:02d}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
            print(d["title"])
        json.dump({k: count[k] for k in KEYS}, open(HERE + "/coverage.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
