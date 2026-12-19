# 해설 '보기 풀이'의 ✗ 줄에서, 정답 생약과 다른 과인 보기 옆에 (과 이름)을 붙인다. ③(과 축)은 제외.
import json, os, re, sys, glob
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from origin_data import D
REPO = sys.argv[1]
FAM = dict(json.load(open(os.path.join(H, "fam_order.json"))))
LAT = {D[d]["latin"]: d for d in D}
LAT.update({"Zingiberis Rhizoma Recens": "생강", "Zingiberis Rhizoma": "건강", "Rehmanniae Radix Preparata": "숙지황", "Ginseng Radix Rubra": "홍삼"})
KO = sorted(FAM, key=len, reverse=True); LATS = sorted(LAT, key=len, reverse=True)
def ko(f): return f.split()[0]
def drugs_in(t):
    out = []
    for l in LATS:
        if l in t: out.append(LAT[l]); t = t.replace(l, " ")
    for k in KO:
        if re.search(rf"(?<![가-힣]){re.escape(k)}(?![가-힣])|(?<![가-힣]){re.escape(k)}(?=[은는이가의과와을를도에])", t):
            out.append(k); t = re.sub(re.escape(k), " ", t)
    return out
def answer_drug(q):
    first = q.get("explanation", "").split("\n")[0]
    stem = q["question"]
    for t in (re.sub(r"^\[[^\]]*\]\s*", "", stem), first):
        ds = drugs_in(t)
        if ds: return ds[0]
    ans = q["answer"] if isinstance(q["answer"], str) else ""
    ds = drugs_in(ans)
    return ds[0] if ds else None
tot = marked = qn = 0
for p in sorted(glob.glob(os.path.join(REPO, "decks/pharmacognosy-refine/ax[1245678]-*.json"))):
    d = json.load(open(p)); ch = False
    for q in d["questions"]:
        a = answer_drug(q)
        if not a or a not in FAM: continue
        af = ko(FAM[a]); lines = q.get("explanation", "").split("\n"); new = []; qmark = False
        for ln in lines:
            m = None if "[[" in ln else re.match(r"^(✗\s*)(.+?)(\s*(?:→| = ).*)$", ln)
            if m and "(다른 과:" not in ln:
                tot += 1
                ds = [x for x in drugs_in(m.group(3)) if x in FAM]
                if ds and all(ko(FAM[x]) != af for x in ds):
                    fs = []
                    for x in ds:
                        if ko(FAM[x]) not in fs: fs.append(ko(FAM[x]))
                    ln = f"{m.group(1)}{m.group(2)} (다른 과: {'·'.join(fs)}){m.group(3)}"; marked += 1; qmark = True
            new.append(ln)
        if qmark:
            qn += 1; q["explanation"] = "\n".join(new); ch = True
    if ch: json.dump(d, open(p, "w"), ensure_ascii=False, indent=1)
print("오답 보기 줄", tot, "다른 과 표시", marked, "문항", qn)
