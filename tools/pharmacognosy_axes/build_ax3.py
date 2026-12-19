# 3번 축(과) 덱 생성. 사용: python3 build_ax3.py <study-quiz 경로>
import json, random, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from origin_data import D
REPO = sys.argv[1]; OUT = os.path.join(REPO, "decks", "pharmacognosy-refine")
FAM = json.load(open(os.path.join(os.path.dirname(__file__), "fam_order.json")))
LATIN = json.load(open("/tmp/pg_latin.json"))
LATIN.update({d: D[d]["latin"] for d in D})  # 라틴명 깨진 항목은 origin_data 쪽으로
EXTRA = {"건강": "Zingiberis Rhizoma", "생강": "Zingiberis Rhizoma Recens", "숙지황": "Rehmanniae Radix Preparata", "홍삼": "Ginseng Radix Rubra"}
LATIN.update(EXTRA)
fams = []
for d, f in FAM:
    if f not in fams: fams.append(f)
members = {f: [d for d, g in FAM if g == f] for f in fams}
ALT = {"Leguminosae": "Fabaceae", "Umbelliferae": "Apiaceae", "Compositae": "Asteraceae", "Labiatae": "Lamiaceae",
       "Gramineae": "Poaceae", "Cruciferae": "Brassicaceae", "Palmae": "Arecaceae"}
rng = random.Random(20261219)
files = []
def deck(name, title, qs):
    d = {"deckId": f"pharmacognosy-refine-{name}", "subject": "생약학 족보", "title": title,
         "questions": [{"id": i, **q} for i, q in enumerate(qs, 1)]}
    json.dump(d, open(os.path.join(OUT, name + ".json"), "w"), ensure_ascii=False, indent=1)
    files.append("pharmacognosy-refine/" + name + ".json")
def ko(f): return f.split()[0]
def la(f): return f.split()[1]
def famline(f):
    alt = f" (다른 이름 {ALT[la(f)]}, 일반 지식)" if la(f) in ALT else ""
    return f"{la(f)} = {ko(f)}{alt}\n이 과 생약: " + ", ".join(f"{d} {LATIN[d]}" for d in members[f])
A = []
for f in fams:
    wrong = rng.sample([ko(g) for g in fams if g != f], 4)
    ch = wrong + [ko(f)]; rng.shuffle(ch)
    expl = famline(f) + "\n\n보기 풀이\n" + "\n".join(("✔ " if c == ko(f) else "✗ ") + c + " = " + la(next(g for g in fams if ko(g) == c)) for c in ch)
    A.append({"question": f"[과 이름] {la(f)} 의 한국어 과명은?", "choices": ch, "answer": ko(f), "explanation": expl})
B = []
for f in fams:
    for d in members[f]:
        wrong = rng.sample([la(g) for g in fams if g != f], 4)
        ch = wrong + [la(f)]; rng.shuffle(ch)
        expl = (f"{LATIN[d]} = {d} → {la(f)} {ko(f)}\n" + famline(f) + "\n\n보기 풀이\n" +
                "\n".join(("✔ " if c == la(f) else "✗ ") + c + " = " + ko(next(g for g in fams if la(g) == c)) + " (" + ", ".join(members[next(g for g in fams if la(g) == c)][:4]) + ")" for c in ch))
        B.append({"question": f"[과 · 라틴] {LATIN[d]} 의 과는?", "choices": ch, "answer": la(f), "explanation": expl, "_f": ko(f)})
ch10 = lambda qs: [qs[i:i+10] for i in range(0, len(qs), 10)]
for i, c in enumerate(ch10(A), 1):
    deck(f"ax3-famname-{i}", f"③ 과 이름 {i} · 라틴 → 한국어 ({(i-1)*10+1}~{(i-1)*10+len(c)})", c)
for i, c in enumerate(ch10(B), 1):
    fs = []
    for q in c:
        if q["_f"] not in fs: fs.append(q["_f"])
        q.pop("_f")
    deck(f"ax3-fam-{i:02d}", f"③ 과 {i:02d} · {'·'.join(fs)} ({(i-1)*10+1}~{(i-1)*10+len(c)})", c)
json.dump(files, open(os.path.join(os.path.dirname(__file__), "ax3_files.json"), "w"), ensure_ascii=False)
print(len(fams), len(A), len(B), len(files))
