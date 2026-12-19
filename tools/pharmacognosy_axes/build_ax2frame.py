# ② 틀: 과 → 계열 → (성분 이름 유래) → 효능 경향. 그리고 ② 성분 문제 해설에 '왜' 줄을 붙이고 과·계열 순으로 다시 묶는다.
# 사용: python3 build_ax2frame.py <study-quiz 경로>   (② 덱은 이미 ★/드묾 재구성된 상태여야 함)
import json, os, re, sys, glob, random
from collections import defaultdict, Counter
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from origin_data import D
from ax2_data import DATA
REPO = sys.argv[1]; OUT = os.path.join(REPO, "decks", "pharmacognosy-refine")
FAM = json.load(open(os.path.join(H, "fam_order.json"))); fam = dict(FAM)
fo = []
for d, f in FAM:
    if f not in fo: fo.append(f)
MAIN = json.load(open(os.path.join(H, "drug_cls.json")))        # ⑥ 블록1: 생약 → 주성분 계열
src = open(os.path.join(H, "build_ax45.py")).read().split("FALSE_POOL = [")[0]
ns = {"__file__": os.path.join(H, "build_ax45.py")}; exec(src, ns); E = ns["E"]
rng = random.Random(22)
LAT = {D[d]["latin"]: d for d in D}
# ── 성분 자료 읽기 ──
COMP = {}   # 생약 → [(계열, [성분])]
for blk in DATA.split("\n## ")[1:]:
    head, *lines = blk.strip().split("\n")
    d = head.split("|")[0].strip().lstrip("# ").strip()
    rows = []
    for ln in lines:
        if ":" not in ln or ln.startswith("*"): continue
        c, items = ln.split(":", 1)
        names = [re.sub(r"\s*\[.*?\]", "", x).strip() for x in items.split(";")]
        rows.append((c.strip(), [n for n in names if n]))
    COMP[d] = rows
BROAD = [("강심배당체", ("강심", "cardiac", "cardenolide", "bufadienolide")), ("alkaloid", ("alkaloid",)),
         ("saponin", ("saponin", "triterpene glycoside")), ("coumarin", ("coumarin",)),
         ("flavonoid", ("flavon", "flavan", "chalcone", "rotenoid", "isoflav")), ("anthraquinone", ("anthraquinone", "anthrone")),
         ("iridoid", ("iridoid",)), ("sesquiterpenoid", ("sesquiterpen",)), ("청산배당체", ("cyan", "청산")),
         ("glucosinolate(황)", ("glucosinolate", "황 함유")), ("phthalide", ("phthalide",)), ("polyacetylene", ("polyacetylene",)),
         ("diterpenoid", ("diterpen",)), ("tannin", ("tannin",))]
def broad(c):
    c = c.lower()
    for b, keys in BROAD:
        if any(k in c for k in keys): return b
    return None
has = {d: {broad(c) for c, _ in COMP.get(d, [])} - {None} for d in D}
mainb = {d: broad(MAIN[d]) if d in MAIN else None for d in D}
members = defaultdict(list)
for d in D: members[fam[d]].append(d)
def ko(f): return f.split()[0]
files = []; Q = defaultdict(list)
# A) 과 → 공통 계열
fam_rule = {}
for f in fo:
    ds = members.get(f, [])
    if len(ds) < 2: continue
    cnt = Counter(b for d in ds for b in has[d])
    if not cnt: continue
    b, n = cnt.most_common(1)[0]
    if n / len(ds) < 0.6: continue
    fam_rule[f] = b
    pool = [x for x, _ in BROAD if x != b and cnt.get(x, 0) <= 1]
    ch = rng.sample(pool, 4) + [b]; rng.shuffle(ch)
    yes = [d for d in ds if b in has[d]]; no = [d for d in ds if b not in has[d]]
    expl = (f"{f}: 생약 {len(ds)}개 중 {n}개가 {b} 계열 성분을 가짐\n"
            f"가진 것: " + ", ".join(f"{d}({MAIN.get(d,'?')})" for d in yes) +
            (f"\n예외: " + ", ".join(f"{d}({MAIN.get(d,'?')})" for d in no) if no else "") +
            "\n괄호 = 그 생약의 주성분 계열(⑥ 자료)\n왜: 같은 과는 성분을 만드는 효소(생합성 경로)를 물려받아 비슷한 계열을 만든다(화학분류학, 일반 지식). 다만 예외가 있으니 생약별로 확인.")
    Q["fam2cls"].append({"question": f"[틀 · 과→계열] {f} 생약에 공통으로 많은 성분 계열은?", "choices": ch, "answer": b, "explanation": expl})
# B) 계열 → 모인 과
for b, _ in BROAD:
    cnt = Counter(fam[d] for d in D if b in has[d])
    if not cnt: continue
    top, n = cnt.most_common(1)[0]
    if n < 2 or (len(cnt) > 1 and cnt.most_common(2)[1][1] == n): continue
    pool = [f for f in fo if f != top and cnt.get(f, 0) < n]
    ch = rng.sample(pool, 4) + [top]; rng.shuffle(ch)
    ch = [c for c in ch]
    expl = (f"{b} 계열을 가진 생약이 가장 많은 과: {top} ({n}개 — " + ", ".join(d for d in members[top] if b in has[d]) + ")\n"
            "다른 과: " + ", ".join(f"{ko(f)} {c}" for f, c in cnt.most_common() if f != top))
    Q["cls2fam"].append({"question": f"[틀 · 계열→과] {b} 계열 성분이 가장 많이 모인 과는?", "choices": ch, "answer": top, "explanation": expl})
# C) 계열 → 효능 경향 (일반 지식 + ④ 효능 자료로 생약별 확인)
TREND = [("tropane alkaloid", "부교감신경 차단(진경·산동)"), ("anthraquinone", "사하(설사 유도)"), ("강심배당체", "강심"),
         ("triterpenoid saponin", "거담(기도 분비 촉진)"), ("secoiridoid", "고미건위(쓴맛으로 위 기능 촉진)"),
         ("청산배당체", "진해(기침 멎게)"), ("protoberberine alkaloid", "항균·지사"), ("diterpene alkaloid", "진통·강심(독성 강해 법제)"),
         ("glucosinolate", "자극(피부 자극 습포·신미 건위)")]
effs = [t for _, t in TREND]
for c, t in TREND:
    ds = [d for d in D if MAIN.get(d) == c or (c == "glucosinolate" and MAIN.get(d) == "glucosinolate")]
    if c == "triterpenoid saponin": ds = [d for d in ds if fam[d].split()[0] in ("원지과", "초롱꽃과")] or ds
    ch = rng.sample([x for x in effs if x != t], 4) + [t]; rng.shuffle(ch)
    expl = (f"{c} → {t} (경향, 일반 지식)\n이 계열이 주성분인 생약과 자료상 대표 효능:\n" +
            "\n".join(f"· {d} ({D[d]['latin']}): {E[d]['eff'] if d in E else '?'}" for d in ds) +
            "\n효능이 경향과 다르면 그 생약은 예외로 따로 외우기.")
    Q["cls2use"].append({"question": f"[틀 · 계열→효능] {c} 계열 성분이 주로 내는 작용은?", "choices": ch, "answer": t, "explanation": expl})
# D) 학명 → 이름에서 온 성분
PRE = re.compile(r"^(?:[\d,′'αβγ\-\s]+|iso|neo|dehydro|deoxy|nor|epi|oxy|dihydro|o?acetyl|methyl)+")
def roots(d):
    rs = set()
    for _, s in D[d]["plants"]:
        for w in s.split():
            if w in ("var.", "f.") or len(w) < 4: continue
            rs.add(w.lower()[:5] if len(w) > 5 else w.lower()[:4])
    for w in D[d]["latin"].split():
        if w not in ("Radix", "Rhizoma", "Semen", "et", "seu", "cum", "Tuber", "Bulbus", "Flos", "Folium", "Caulis") and len(w) >= 5:
            rs.add(w.lower()[:5])
    return rs
DERIV = {}
for d in D:
    rs = roots(d)
    for c, names in COMP.get(d, []):
        for n in names:
            core = PRE.sub("", n.lower())
            hit = next((r for r in rs if core.startswith(r) or n.lower().startswith(r)), None)
            if hit: DERIV.setdefault(d, []).append((n, hit))
def rootword(d, r):
    for _, s in D[d]["plants"]:
        for w in s.split():
            if w.lower().startswith(r): return w
    for w in D[d]["latin"].split():
        if w.lower().startswith(r): return w
    return r
for f in fo:
    for d in members.get(f, []):
        for n, r in DERIV.get(d, []):
            others = [x for _, xs in COMP[d] for x in xs if (d, x) not in [(d, y) for y, _ in DERIV.get(d, [])]]
            other_fam = [x for o in members[f] if o != d for _, xs in COMP.get(o, []) for x in xs]
            pool = list(dict.fromkeys(others + other_fam))
            pool = [x for x in pool if not x.lower().startswith(r) and r not in x.lower()]
            if len(pool) < 4: continue
            ch = rng.sample(pool, 4) + [n]; rng.shuffle(ch)
            w = rootword(d, r)
            expl = (f"{n} ← {w} (학명·라틴명에서 이름을 땀)\n{D[d]['latin']} = {d} ({f}), 기원 {D[d]['plants'][0][0]} {D[d]['plants'][0][1]}\n"
                    "이런 성분은 학명만 알면 따라오므로 따로 외울 필요가 적음. 나머지 성분(보기의 다른 것)이 진짜 외울 것.")
            Q["name2comp"].append({"question": f"[틀 · 이름 유래] {w} 에서 이름을 딴 성분은?", "choices": ch, "answer": n, "explanation": expl, "_d": d})
for q in Q["name2comp"]: q.pop("_d")
LAB = {"fam2cls": "과→계열", "cls2fam": "계열→과", "cls2use": "계열→효능", "name2comp": "학명→이름 유래 성분"}
idx_path = os.path.join(REPO, "decks", "index.json"); idx = json.load(open(idx_path))
old = [p for p in idx["decks"] if "/ax2-0-" in p]
for p in old: os.remove(os.path.join(REPO, "decks", p))
idx["decks"] = [p for p in idx["decks"] if p not in old]
new = []
for k in ("fam2cls", "cls2fam", "cls2use", "name2comp"):
    L = Q[k]
    for i in range(0, len(L), 10):
        c = L[i:i + 10]; nn = i // 10 + 1; name = f"ax2-0-{k}-b{nn:02d}"
        json.dump({"deckId": f"pharmacognosy-refine-{name}", "subject": "생약학", "title": f"② 틀 · {LAB[k]} {nn:02d} ({i+1}~{i+len(c)})",
                   "questions": [{"id": j, **q} for j, q in enumerate(c, 1)]}, open(os.path.join(OUT, name + ".json"), "w"), ensure_ascii=False, indent=1)
        new.append(f"pharmacognosy-refine/{name}.json")
# ── ② 성분 덱: '왜' 줄 + 과·계열 순으로 다시 묶기 ──
deck_paths = [p for p in idx["decks"] if re.search(r"/ax2-comp-[sr]\d+\.json$", p)]
groups = {"s": [], "r": []}
for p in deck_paths:
    d = json.load(open(os.path.join(REPO, "decks", p))); groups[re.search(r"-([sr])\d+\.json$", p).group(1)] += d["questions"]
def drug_of(q):
    for l in sorted(LAT, key=len, reverse=True):
        if l in q["question"]: return LAT[l]
def why(q, d):
    f = fam[d]; parts = [f"{ko(f)}"]
    if f in fam_rule: parts.append(f"(과 경향 {fam_rule[f]}{'' if fam_rule[f] in has[d] else ' — 이 생약은 예외'})")
    parts.append(f"→ {d} 주성분 계열 {MAIN.get(d, '?')}")
    ans = q["answer"] if isinstance(q["answer"], str) else ""
    dv = [(n, r) for n, r in DERIV.get(d, []) if n.lower() in str(q["answer"]).lower() or n.lower() in ans.lower()]
    line = "왜: " + " ".join(parts)
    if dv: line += f" / {dv[0][0]} ← {rootword(d, dv[0][1])}(학명에서 온 이름)"
    return line
for g, L in groups.items():
    pos = {id(q): i for i, q in enumerate(L)}
    L.sort(key=lambda q: (fo.index(fam[drug_of(q)]), 0 if mainb.get(drug_of(q)) and mainb.get(drug_of(q)) == fam_rule.get(fam[drug_of(q)]) else 1, MAIN.get(drug_of(q), "~"), pos[id(q)]))
    for q in L:
        d = drug_of(q); ex = q["explanation"].split("\n")
        ex = [x for x in ex if not x.startswith("왜: ")]
        q["explanation"] = "\n".join([ex[0], why(q, d)] + ex[1:])
for p in deck_paths: os.remove(os.path.join(REPO, "decks", p))
comp_new = []
for g in ("s", "r"):
    L = groups[g]
    for i in range(0, len(L), 10):
        c = L[i:i + 10]; nn = i // 10 + 1
        fs = []
        for q in c:
            f = ko(fam[drug_of(q)])
            if f not in fs: fs.append(f)
        title = ("★ " if g == "s" else "") + "② 성분" + ("" if g == "s" else " (드묾)") + f" {nn:02d} · {'·'.join(fs[:6])}{'…' if len(fs) > 6 else ''} ({i+1}~{i+len(c)})"
        name = f"ax2-comp-{g}{nn:02d}"
        json.dump({"deckId": f"pharmacognosy-refine-{name}", "subject": "생약학", "title": title,
                   "questions": [{**q, "id": j} for j, q in enumerate(c, 1)]}, open(os.path.join(OUT, name + ".json"), "w"), ensure_ascii=False, indent=1)
        comp_new.append(f"pharmacognosy-refine/{name}.json")
first = idx["decks"].index(deck_paths[0])
rest = [p for p in idx["decks"] if p not in deck_paths]
idx["decks"] = rest[:first] + new + comp_new + rest[first:]
json.dump(idx, open(idx_path, "w"), ensure_ascii=False, indent=2)
print({k: len(v) for k, v in Q.items()}, "fam rules", len(fam_rule), "deriv drugs", len(DERIV), sum(len(v) for v in DERIV.values()), "comp", len(groups["s"]), len(groups["r"]))
for f, b in fam_rule.items(): print(" ", f, "→", b)
