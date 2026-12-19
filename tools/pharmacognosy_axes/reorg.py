# 세트 N의 덱을 족보 출제 빈도로 재구성: 기초 블록 → ★자주(S·A: 2개 연도 이상) → 드묾(B·C: 1개 연도 이하)
# 사용: python3 reorg.py <study-quiz 경로> <N>
import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from origin_data import D
REPO, N = sys.argv[1], sys.argv[2]
H = os.path.dirname(__file__)
FQ = json.load(open(os.path.join(H, "freq.json")))           # 생약 → [등급, 연도 수]
FAM = dict(json.load(open(os.path.join(H, "fam_order.json"))))
LAT = {D[d]["latin"]: d for d in D}
LAT.update({"Zingiberis Rhizoma Recens": "생강", "Zingiberis Rhizoma": "건강", "Rehmanniae Radix Preparata": "숙지황", "Ginseng Radix Rubra": "홍삼"})
KO = sorted(set(FAM) | set(D), key=len, reverse=True)
LATS = sorted(LAT, key=len, reverse=True)
BASIC = ("① 약용부위 용어", "③ 과 이름")
ORDER7 = ["same", "tox", "mark", "region", "list", "etc"]
idx_path = os.path.join(REPO, "decks", "index.json")
idx = json.load(open(idx_path))
mine = [p for p in idx["decks"] if re.search(rf"/ax{N}-", p)]
blocks = {}   # slug → {"label", "qs":[]}
border = []
for p in mine:
    d = json.load(open(os.path.join(REPO, "decks", p)))
    slug = re.sub(r"-[sr]?\d+$", "", os.path.basename(p)[:-5])
    label = re.sub(r"^★\s*", "", d["title"])
    label = re.sub(r"\s*\(드묾\)", "", label)
    label = re.sub(r"\s*\(\d+문항\)", "", label)
    label = re.sub(r"\s*\d+\s*·.*$|\s*\d+\s*\(.*$", "", label)
    if slug not in blocks:
        blocks[slug] = {"label": label, "qs": []}; border.append(slug)
    blocks[slug]["qs"] += d["questions"]
if N == "7":
    border.sort(key=lambda s: next((i for i, k in enumerate(ORDER7) if f"-{k}" in s), 99))
def drug_of(q):
    stem = q["question"]; ex = q.get("explanation", "")
    for t in (stem,):
        for l in LATS:
            if l in t: return LAT[l]
        s = re.sub(r"^\[[^\]]*\]\s*", "", t)
        for k in KO:
            if s.startswith(k) or re.search(rf"(^|[\s'\"(]){re.escape(k)}(의|은|는|이|가|에|과|와|\s|$)", s): return k
    first = ex.split("\n")[0]
    for l in LATS:
        if first.startswith(l): return LAT[l]
    m = re.match(r"\s*(?:\S+\s+)*?=\s*([가-힣]+)", first)
    if m and m.group(1) in FAM: return m.group(1)
    for k in KO:
        if k in first: return k
    return None
def years(ex):
    return len(set(re.findall(r"20(?:1\d|2\d)-[12]", ex)))
def freq(q):
    d = drug_of(q)
    if N == "7":
        y = years(q.get("explanation", ""))
        if y: return y >= 2, d
    if d and d in FQ: return FQ[d][0] in ("S", "A"), d
    if d: return False, d          # 등급 없음 = 0개 연도(C)
    return years(q.get("explanation", "")) >= 2, None
for p in mine: os.remove(os.path.join(REPO, "decks", p))
new = []; stat = []
def write(slug, tag, label, qs, star):
    for i in range(0, len(qs), 10):
        c = qs[i:i + 10]; nn = i // 10 + 1
        fams = []
        for _, d in c:
            f = FAM.get(d, "").split(" ")[0] if d else ""
            if f and f not in fams: fams.append(f)
        head = ("★ " if star else "") + label + ("" if star or tag == "b" else " (드묾)")
        title = f"{head} {nn:02d}" + (f" · {'·'.join(fams[:6])}{'…' if len(fams) > 6 else ''}" if fams else "") + f" ({i+1}~{i+len(c)})"
        name = f"{slug}-{tag}{nn:02d}"
        deck = {"deckId": f"pharmacognosy-refine-{name}", "subject": "생약학 족보", "title": title,
                "questions": [{**q, "id": j} for j, (q, _) in enumerate(c, 1)]}
        json.dump(deck, open(os.path.join(REPO, "decks", "pharmacognosy-refine", name + ".json"), "w"), ensure_ascii=False, indent=1)
        new.append(f"pharmacognosy-refine/{name}.json")
star, rare = {}, {}
for s in border:
    b = blocks[s]
    if b["label"].startswith(BASIC):
        write(s, "b", b["label"], [(q, None) for q in b["qs"]], False); stat.append((b["label"], "기초", len(b["qs"]))); continue
    st, rr = [], []
    for q in b["qs"]:
        f, d = freq(q); (st if f else rr).append((q, d))
    star[s], rare[s] = st, rr
for s in border:
    if s in star and star[s]: write(s, "s", blocks[s]["label"], star[s], True); stat.append((blocks[s]["label"], "★", len(star[s])))
for s in border:
    if s in rare and rare[s]: write(s, "r", blocks[s]["label"], rare[s], False); stat.append((blocks[s]["label"], "드묾", len(rare[s])))
# index: 이 세트 자리에 새 목록
pos = idx["decks"].index(mine[0])
rest = [p for p in idx["decks"] if p not in mine]
idx["decks"] = rest[:pos] + new + rest[pos:]
json.dump(idx, open(idx_path, "w"), ensure_ascii=False, indent=2)
for s in stat: print(*s)
nod = sum(1 for s in border if s in star for q, d in star[s] + rare[s] if d is None)
print("drug 못 찾은 문항", nod)
print("decks", len(new))
