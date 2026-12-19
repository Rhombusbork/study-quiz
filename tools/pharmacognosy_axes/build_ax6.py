# ⑥ 성분 계열 · 확인시험 덱 생성. 사용: python3 build_ax6.py
# 블록 1) 라틴 생약명 → 주성분 계열, 2) 성분 → 계열, 3) 계열(성분)·라틴 생약명 → 확인시험. 블록마다 축은 하나.
# 근거: 창작 축 덱(cls·test) 해설, 카드 덱(final-w*-card-name: 성분·확인시험 줄), 족보 원본(final-ex-*), 노트 09주.
import json, glob, os, re, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from origin_data import D
SQ = "/home/claude/study-quiz/decks"
OUT = os.path.join(HERE, "out", "ax6")
os.makedirs(OUT, exist_ok=True)
for f in glob.glob(os.path.join(OUT, "*.json")):
    os.remove(f)
SUBJ = "생약학 족보"
rng = random.Random(20261219)

# ── 과 순서 ──
FAMO = json.load(open(os.path.join(HERE, "fam_order.json")))
fam_of = {d: f for d, f in FAMO}
FAMS = []
for _, f in FAMO:
    if f not in FAMS: FAMS.append(f)
ORDER = [FAMO[i][0] for i, _ in sorted(enumerate(FAMO), key=lambda x: (FAMS.index(x[1][1]), x[0]))]
POS = {d: i for i, d in enumerate(ORDER)}
LAT = {d: D[d]["latin"] for d in D}
LAT.update({"숙지황": "Rehmanniae Radix Preparata", "홍삼": "Ginseng Radix Rubra",
            "건강": "Zingiberis Rhizoma", "생강": "Zingiberis Rhizoma Recens"})
def famlat(d): return fam_of[d].split()[-1]
def famko(d): return fam_of[d].split()[0]
def head(d): return f"{LAT[d]} = {d} ({fam_of[d]})"

# ── 자료 읽기 ──
def load(pat):
    out = []
    for f in sorted(glob.glob(pat)):
        out += [(os.path.basename(f), q) for q in json.load(open(f))["questions"]]
    return out

# 창작 cls 축 1회전: "갈근: isoflavonoid — puerarin, daidzin\n(note)"
CLS = {}
for fn, q in load(f"{SQ}/pharmacognosy/final-ax-cls-r1-*.json"):
    d = re.match(r"\[계열 · (.+?)\]", q["question"]).group(1)
    first = q["explanation"].split("\n\n보기")[0].split("\n")
    m = re.match(rf"{re.escape(d)}: (.+?) — (.+)", first[0])
    note = " ".join(x.strip("()") for x in first[1:])
    g = re.search(r"📊 (족보 등급[^\n]*)", q["explanation"])
    CLS[d] = dict(cls=q["answer"], comps=m.group(2), note=note, grade=g.group(1) if g else "", src="창작 해설(성분 계열 축)")
# cls 축에 없는 생약: 카드 성분 목록 첫 줄의 계열(근거 약함 → 해설에 표시)
CLS["백편두"] = dict(cls="saponin", comps="lablab saponin I, lablaboside A~F", note="steroid(dolicholide)도 있음",
                    grade="", src="카드 성분 목록(cls 축·족보에 없음)")
CLS["당삼"] = dict(cls="sesquiterpenoid", comps="8β-hydroxyasterolid", note="alkaloid(perlolyrine)·saponin도 있음 — 주성분을 정한 자료는 없음",
                  grade="", src="카드 성분 목록 첫 줄(cls 축·족보에 없음)")
CLS["노근"] = dict(cls="아미노산·단백질", comps="asparagine", note="단백질 약 5%", grade="", src="카드 성분 목록(cls 축·족보에 없음)")
CLS["비자"] = dict(cls="지방유", comps="linoleic acid", note="지방유 35%, linoleic acid 위주", grade="", src="카드 성분 목록(cls 축·족보에 없음)")
NO_CLS = [d for d in D if d not in CLS]  # 위령선·천남성: 계열을 주는 자료 없음

# 카드: 성분·확인시험
CARD = {}
for fn, q in load(f"{SQ}/pharmacognosy/final-w*-card-name.json"):
    CARD[q["answer"]] = q["question"]
def card_comp(d):
    t = CARD.get(d, "")
    if "성분:" not in t: return []
    s = t[t.index("성분:") + 4:]
    out = []
    for line in s.split("\n"):
        if line.startswith("· "): out.append(line[2:])
        elif line.strip() == "": continue
        else: break
    return out
def card_test(d):
    m = re.search(r"확인시험: ([^\n]*)", CARD.get(d, ""))
    return m.group(1) if m else ""

# 족보 원본
JOK = []
for fn, q in load(f"{SQ}/pharmacognosy-refine/final-ex-*.json"):
    yr = re.match(r"final-ex-(\d{4}-\d)", fn).group(1)
    ans = q["answer"] if isinstance(q["answer"], str) else " ".join(q["answer"])
    JOK.append((yr, q["question"] + "\n" + " / ".join(q.get("choices") or []) + "\n" + ans))
def jok_refs(terms, need=None):
    ys = set()
    for yr, t in JOK:
        if need and not re.search(need, t, re.I): continue
        for term in terms:
            if not term: continue
            if re.search(r"[가-힣]", term):
                if re.search(rf"(?<![가-힣]){re.escape(term)}", t): ys.add(yr); break
            elif term.lower() in t.lower(): ys.add(yr); break
    return sorted(ys)
def basis(*parts, years=()):
    b = []
    if years: b.append("족보 " + "·".join(years))
    b += [p for p in parts if p]
    return "근거: " + " / ".join(b)

# ── 계열 관계: 정답과 가까워 오답이 될 수 없는 것 ──
TAGS = {
    "isoflavonoid": {"flav"}, "flavonoid": {"flav"}, "prenyl flavonoid": {"flav"}, "rotenoid": {"flav"},
    "furanocoumarin": {"coum"}, "pyranocoumarin": {"coum"},
    "protoberberine alkaloid": {"isoq"}, "isoquinoline alkaloid": {"isoq"}, "benzylisoquinoline alkaloid": {"isoq"},
    "diterpene alkaloid": {"diterp"}, "diterpenoid": {"diterp"},
    "triterpenoid saponin": {"triterp"}, "dammarane saponin": {"triterp"}, "triterpenoid": {"triterp"},
    "cycloartane triterpenoid": {"triterp"}, "saponin": {"triterp", "stsap"}, "steroidal saponin": {"stsap"},
    "iridoid": {"irid"}, "secoiridoid": {"irid"}, "sesquiterpenoid": {"sesq"}, "sesquiterpene lactone": {"sesq"},
    "phenol 화합물": {"phen"}, "phenol 배당체": {"phen"}, "tannin": {"phen"},
    "cyclopeptide": {"cpep"}, "cyclopeptide alkaloid": {"cpep"},
    "지방산 ester": {"fat"}, "cyclopentenyl 지방산": {"fat"}, "지방유": {"fat"},
    "단백질": {"prot"}, "아미노산·단백질": {"prot"}, "glucosinolate": {"sulf"}, "황 함유 화합물": {"sulf"},
}
def related(a, b): return a == b or bool(TAGS.get(a, {a}) & TAGS.get(b, {b}))
DETECT = {
    "isoflavonoid": r"isoflavon", "flavonoid": r"flavon|flavanone|chalcone", "prenyl flavonoid": r"prenyl",
    "rotenoid": r"rotenoid", "furanocoumarin": r"furanocoumarin|furocoumarin", "pyranocoumarin": r"pyranocoumarin",
    "protoberberine alkaloid": r"protoberberine", "isoquinoline alkaloid": r"isoquinoline",
    "benzylisoquinoline alkaloid": r"benzylisoquinoline", "diterpene alkaloid": r"diterpen\w* alkaloid",
    "diterpenoid": r"diterp", "triterpenoid saponin": r"triterpen\w* (saponin|glycoside)|oleanane",
    "dammarane saponin": r"dammarane|ginsenoside", "triterpenoid": r"triterp|cycloartane|lupane|protostane",
    "steroidal saponin": r"steroidal saponin|spirostan|furostan", "saponin": r"saponin", "iridoid": r"iridoid",
    "secoiridoid": r"secoiridoid", "sesquiterpenoid": r"sesquiterp", "sesquiterpene lactone": r"sesquiterpene lactone",
    "monoterpene glycoside": r"monoterpen", "anthraquinone": r"anthraquinone|anthrone", "naphthoquinone": r"naphthoquinone",
    "stilbene": r"stilbene", "chromone": r"chromone", "xanthone": r"xanthone", "phthalide": r"phthalide",
    "polyacetylene": r"polyacetylene", "phenylpropene": r"phenylpropen|phenylpropanoid", "tannin": r"tannin",
    "phenol 화합물": r"phenol", "phenol 배당체": r"phenol", "quinolizidine alkaloid": r"quinolizidine",
    "indole alkaloid": r"indole", "tropane alkaloid": r"tropane", "steroidal alkaloid": r"steroidal alkaloid|steroid alkaloid",
    "ecdysteroid": r"ecdyst", "pregnane glycoside": r"pregnane", "강심배당체": r"강심배당체|cardiac|cardenolide",
    "청산배당체": r"청산배당체|cyanogenic", "glucosinolate": r"glucosinolate", "황 함유 화합물": r"황 함유|alliin|allicin",
    "pyridine alkaloid": r"pyridine", "purine alkaloid": r"purine", "tropolone alkaloid": r"tropolone",
    "Stemona alkaloid": r"stemona", "cyclopeptide": r"cyclopeptide", "cyclopeptide alkaloid": r"cyclopeptide",
    "phorbol ester": r"phorbol", "diarylheptanoid": r"diarylheptanoid", "수지배당체": r"수지배당체|resin glycoside",
    "glycerol glycoside": r"glycerol", "점액질": r"점액", "지방산 ester": r"지방산|fatty", "cyclopentenyl 지방산": r"cyclopentenyl",
    "단백질": r"단백질", "아미노산·단백질": r"단백질|아미노산", "지방유": r"지방유", "phenylethanoid glycoside": r"phenylethanoid",
    "cycloartane triterpenoid": r"cycloartane",
}
def classes_in(text):
    return {c for c, p in DETECT.items() if re.search(p, text, re.I)}
def drug_has(d):
    s = {CLS[d]["cls"]} if d in CLS else set()
    s |= classes_in(" ".join(card_comp(d)) + " " + CLS.get(d, {}).get("note", ""))
    return s

# ══════════════ 블록 1: 라틴 생약명 → 주성분 계열 ══════════════
CLASS_EX = {}
B1 = [d for d in ORDER if d in CLS]
CLASS_DRUGS = {}
for d in B1: CLASS_DRUGS.setdefault(CLS[d]["cls"], []).append(d)
def near_pool(d, getter, scope):
    """같은 과 → 가까운 과 순으로 다른 생약의 값을 모은다."""
    fi = FAMS.index(fam_of[d])
    cands = sorted([x for x in scope if x != d], key=lambda x: (abs(FAMS.index(fam_of[x]) - fi), POS[x]))
    out = []
    for x in cands:
        for v in getter(x):
            if v not in out: out.append(v)
    return out

def mcq(question, answer, wrongs, expl_head, why, basis_line):
    ch = wrongs[:4] + [answer]
    rng.shuffle(ch)
    lines = [("✔ " if c == answer else "✗ ") + c + " → " + why(c) for c in ch]
    return {"question": question, "choices": ch, "answer": answer,
            "explanation": expl_head + "\n\n보기 풀이\n" + "\n".join(lines) + "\n\n" + basis_line}

def cls_why(c):
    ds = CLASS_DRUGS.get(c) or []
    if ds: return "·".join(ds)
    ex = CLASS_EX.get(c)
    return ex if ex else "이 범위 생약의 주성분 계열 아님"

q1 = []
CLS_YEARS = {}
for d in B1:
    c = CLS[d]
    has = drug_has(d)
    pool = [w for w in near_pool(d, lambda x: [CLS[x]["cls"]], B1)
            if not related(w, c["cls"]) and not any(related(w, h) for h in has)]
    comps = [x.strip() for x in re.split(r",|→", re.sub(r"\(aglycone [^)]*\)", "", c["comps"])) if x.strip()]
    yrs = jok_refs([d, LAT[d]] + [x.split("(")[0] for x in comps],
                   need=r"계열|alkaloid|alk\.|saponin|flavon|coumarin|terpen|quinone|배당체|glycoside|phthalide|stilbene|tannin|iridoid|glucosinolate|polyacetylene|chromone|steroid|황 화합물")
    CLS_YEARS[d] = yrs
    same = [x for x in CLASS_DRUGS[c["cls"]] if x != d]
    cl = card_comp(d)
    h = head(d) + f"\n주성분 계열: {c['cls']} — {c['comps']}"
    if c["note"]: h += f"\n({c['note']})"
    if cl: h += "\n카드 성분 목록: " + " / ".join(x if len(x) <= 70 else x[:68] + "…" for x in cl[:4])
    if same: h += "\n같은 계열 생약: " + "·".join(same)
    if d == "방기": h += "\n※ 족보 보기 풀이에서는 sinomenine을 phenanthrene alk.(morphinan)로 적음 — 자료마다 표기 다름"
    if d == "인도사목": h += "\n※ 족보(2023-2·2024-1): reserpine·rescinnamine = β-carboline ester alkaloid(indole 계열)"
    q = mcq(f"[계열 · {famlat(d)}] {LAT[d]} 의 주성분 계열은?", c["cls"], pool, h, cls_why,
            basis(c["src"] + (f", {c['grade']}" if c["grade"] else ""), "카드" if cl and "카드" not in c["src"] else "", years=yrs))
    q1.append((d, q))

# ══════════════ 블록 2: 성분 → 계열 ══════════════
COMP = {}  # key -> dict(name, cls, drugs[], src set)
def add_comp(name, cls, d, src):
    key = re.sub(r"\s+", " ", name.strip()).lower()
    e = COMP.setdefault(key, dict(name=name.strip(), cls=cls, drugs=[], src=set(), alt=set()))
    if cls != e["cls"]: e["alt"].add((d, cls))
    if d not in e["drugs"]: e["drugs"].append(d)
    e["src"].add(src)
for d in B1:
    if CLS[d]["src"] != "창작 해설(성분 계열 축)": continue
    raw = CLS[d]["comps"]
    if d == "파두": continue  # 성분명 = 계열명(phorbol ester)
    raw = re.sub(r"\(aglycone [^)]*\)", "", raw)
    parts = [x.strip() for x in re.split(r",\s+", raw)]
    items = []
    for p in parts:
        if "→" in p:
            a, b = [x.strip() for x in p.split("→")]
            items += [a] + ([b] if d in ("대산",) else [])
        elif re.match(r"^R[a-z]?\S*$", p) and items and items[-1].startswith("ginsenoside"):
            items.append("ginsenoside " + p)
        else:
            items.append(p)
    for it in items: add_comp(it, CLS[d]["cls"], d, "창작 해설(성분 계열 축)")
EXTRA = [  # (생약, 성분, 계열, 근거)
    ("감초", "liquiritin", "flavonoid", "창작 해설(성분 계열 축)"), ("고삼", "kurarinone", "prenyl flavonoid", "창작 해설(성분 계열 축)"),
    ("속단", "asperosaponin VI", "triterpenoid saponin", "창작 해설(성분 계열 축)"),
    ("황기", "astragaloside", "triterpenoid saponin", "창작 해설(성분 계열 축)·족보(cycloartane형 saponin)"),
    ("지모", "mangiferin", "xanthone", "창작 해설(성분 계열 축)"), ("토복령", "astilbin", "flavonoid", "창작 해설(성분 계열 축)"),
    ("승마", "cimicifugoside", "cycloartane triterpenoid", "창작 해설(성분 계열 축)"),
    ("차전자", "aucubin", "iridoid", "창작 해설(성분 계열 축)"), ("욱리인", "amygdalin", "청산배당체", "창작 해설(성분 계열 축)"),
    ("부자", "higenamine", "benzylisoquinoline alkaloid", "족보·창작 해설(성분 계열 축)"),
    ("숙지황", "5-HMF(5-hydroxymethyl-2-furaldehyde)", "furan 알데하이드", "카드"),
    ("갈근", "daidzein", "isoflavonoid", "족보"), ("갈근", "genistein", "isoflavonoid", "족보"),
    ("갈근", "formononetin", "isoflavonoid", "족보"), ("방풍", "5-O-methylvisamminol", "chromone", "족보"),
    ("방풍", "cimifugin", "chromone", "족보"), ("승마", "visamminol", "chromone", "족보"),
    ("인도사목", "rescinnamine", "indole alkaloid", "족보(β-carboline ester alkaloid)"),
]
for d, n, c, s in EXTRA: add_comp(n, c, d, s)
TAGS.setdefault("xanthone", {"xanth"}); TAGS.setdefault("furan 알데하이드", {"furan"})
DETECT["furan 알데하이드"] = r"furan"
CLASS_EX = {}
for e in COMP.values():
    for d in e["drugs"]:
        CLASS_EX.setdefault(e["cls"], [])
        if len(CLASS_EX[e["cls"]]) < 3: CLASS_EX[e["cls"]].append(f"{d}({e['name']})")
CLASS_EX = {k: "·".join(v) for k, v in CLASS_EX.items()}
ALLCLS = []
for d in B1:
    if CLS[d]["cls"] not in ALLCLS: ALLCLS.append(CLS[d]["cls"])
def keyname(n): return re.split(r"\(|\s[A-Z]?[a-zA-Z]?[~·]", n)[0].strip()
def card_lines_with(n):
    k = keyname(n).lower()
    out = []
    for d in ORDER:
        for line in card_comp(d):
            if k and k in line.lower(): out.append((d, line))
    return out
comp_list = sorted(COMP.values(), key=lambda e: (min(POS[d] for d in e["drugs"]), ))
# 같은 생약 안 순서 유지: 위 정렬은 안정 정렬이라 삽입 순서가 유지된다
q2 = []
for e in comp_list:
    d0 = min(e["drugs"], key=lambda x: POS[x])
    cl = card_lines_with(e["name"])
    excl = set()
    for _, line in cl:
        hdr = line.split(" — ")[0]
        excl |= classes_in(hdr)
    for _, c in e["alt"]: excl.add(c)
    getter = lambda x: [CLS[x]["cls"]] + [v["cls"] for v in COMP.values() if x in v["drugs"] and v["cls"] != CLS[x]["cls"]]
    pool = [w for w in near_pool(d0, getter, B1) if not related(w, e["cls"]) and not any(related(w, h) for h in excl)]
    h = "\n".join(head(d) for d in sorted(e["drugs"], key=lambda x: POS[x]))
    h += f"\n{e['name']} → {e['cls']}"
    others = [d for d, _ in cl if d not in e["drugs"]]
    if cl:
        h += "\n카드 성분 줄: " + " / ".join(f"{d} — " + (l if len(l) <= 80 else l[:78] + "…") for d, l in cl[:3])
    if others: h += "\n카드에서 함께 나오는 생약: " + "·".join(dict.fromkeys(others))
    if e["alt"]: h += "\n※ 자료마다 다름: " + ", ".join(f"{d} 해설은 {c}" for d, c in e["alt"])
    if keyname(e["name"]) == "allicin": h += "\n(alliin = 냄새 없는 전구체 → alliinase → allicin = 냄새 성분, 노트 11주)"
    if e["name"] == "higenamine": h += "\n(부자의 강심 성분. aconitine류는 diterpene alkaloid — 족보 2022-2·2023-1·2025-2)"
    yrs = jok_refs([keyname(e["name"])])
    src = " · ".join(x for x in sorted(e["src"]) if not (x == "족보" and yrs))
    q = mcq(f"[성분→계열 · {famlat(d0)}] {e['name']} 의 계열은?", e["cls"], pool, h, cls_why,
            basis(src, "카드" if cl else "", years=yrs))
    q2.append((d0, q))

# ══════════════ 블록 3: 확인시험 ══════════════
T_DRA = "Dragendorff 시액 → 황적색 침전"; T_MAY = "Mayer 시액 → 황백색 침전"; T_LB = "Liebermann-Burchard 반응"
T_FOAM = "기포 시험(흔들면 지속성 거품)"; T_BOR = "Bornträger 반응(알칼리 → 적색)"; T_VIT = "Vitali 반응(발연질산 → 적자색)"
T_FE = "FeCl₃ → 청자색(페놀·탄닌)"; T_FEH = "Fehling 시액 → 적갈색 침전(환원당)"; T_I = "요오드 시액 → 청색(전분)"
T_SN = "Snelling 반응(표백분 → 적색)"; T_MG = "Mg + 염산 → 적색(flavonoid, Shinoda 반응)"; T_BAU = "염산 + sucrose → 붉은색(Baudouin 반응)"
GENERAL = [T_DRA, T_MAY, T_LB, T_FOAM, T_BOR, T_VIT, T_FE, T_FEH, T_I, T_SN, T_MG]
GROUP = [{T_DRA, T_MAY}, {T_LB, T_FOAM}]
KW = {T_DRA: r"dragendorff", T_MAY: r"mayer", T_LB: r"liebermann", T_FOAM: r"거품|기포", T_BOR: r"bornträger|borntrager|KOH|NH₄OH",
      T_VIT: r"vitali", T_FE: r"fecl", T_FEH: r"fehling", T_I: r"요오드", T_SN: r"snelling|표백분", T_MG: r"Mg"}
IMPLIED = [(r"alkaloid", {T_DRA, T_MAY}), (r"tropane", {T_VIT}), (r"anthraquinone|anthrone", {T_BOR}),
           (r"saponin", {T_LB, T_FOAM}), (r"tannin|phenol", {T_FE}), (r"flavon|chalcone|flavanone", {T_MG}),
           (r"steroid|ecdyst|강심배당체|pregnane|triterp", {T_LB})]  # steroid·triterpene 골격 → LB 반응 가능성
UV_PAIR = {"ether 침출액 → UV에서 강한 형광", "ether 침출액 → UV에서 청색 형광"}  # 강활(색 미기재)·전호: 서로 오답으로 쓰지 않음

TEST = {}  # 창작 test 축 1회전: 생약 → (답, 괄호 메모)
for fn, q in load(f"{SQ}/pharmacognosy/final-ax-test-r1-*.json"):
    k = re.match(r"\[확인시험 · (.+?)\]", q["question"]).group(1)
    if k in LAT:
        f = q["explanation"].split("\n\n")[0].split("\n")
        TEST[k] = (q["answer"], " ".join(x.strip("()") for x in f[1:]))
TEST["부자"] = (T_DRA, "카드: UV 231·274 nm 흡수극대, aconitine 한도 TLC(Dragendorff)")
SPECIFIC = {}
for d, (a, _) in TEST.items():
    if a not in GENERAL: SPECIFIC[a] = d
TEST_DRUGS = {}
for d, (a, _) in TEST.items(): TEST_DRUGS.setdefault(a, []).append(d)
def t_why(c):
    ds = sorted(TEST_DRUGS.get(c, []), key=lambda x: POS[x])
    base = {T_DRA: "alkaloid 일반", T_MAY: "alkaloid 일반", T_LB: "saponin·steroid(triterpene)", T_FOAM: "saponin",
            T_BOR: "anthraquinone", T_VIT: "tropane alkaloid", T_FE: "tannin·phenol", T_FEH: "환원당", T_I: "전분",
            T_SN: "emetine(토근)", T_MG: "flavonoid(족보 2023-2 실습)", T_BAU: "lignan(참기름 sesamolin, 족보 2023-2 실습)"}.get(c)
    parts = ([base] if base else []) + (["·".join(ds)] if ds else [])
    return " — ".join(parts) if parts else "이 범위 확인시험 아님"

def test_excl(ans, texts, classes):
    ex = {ans}
    for g in GROUP:
        if ans in g: ex |= g
    for t, p in KW.items():
        if any(re.search(p, x, re.I) for x in texts): ex.add(t)
    for p, ts in IMPLIED:
        if any(re.search(p, x, re.I) for x in classes): ex |= ts
    return ex

q3a = []  # 계열·성분 → 확인시험
CLASS_ITEMS = [  # (꼬리표, 문제 주어, 정답, 계열 문자열(오답 제외용), 해설, 근거)
    ("alkaloid", "alkaloid(일반)을 확인하는 대표 시약 반응은?", T_DRA, "alkaloid",
     "alkaloid(염기성 질소 화합물) → Dragendorff 시액 → 황적색(등황색) 침전\nMayer 시액 → 황백색 침전으로도 확인(족보 2023-1 총론: Dragendorff·Mayer).\n예: 고삼(matrine)·방기·빈랑자 → Dragendorff / 천오·초오·여로·현호색 → Mayer\n노트 09주 고침: 부자 = Dragendorff, 천오·초오 = Mayer",
     "족보 2023-1·2023-2 / 창작 해설(확인시험 축) / 노트 09주"),
    ("alkaloid", "alkaloid 검출에 Dragendorff 시약과 함께 쓰는 시약의 반응은?", T_MAY, "alkaloid",
     "Mayer 시액 → 황백색(흰색) 침전 — alkaloid 일반\n예: 천오(엷은 황백색)·초오·여로·절패모(흰색)·현호색(황갈색 솜 모양)·오약(흰색 혼탁), 방기는 회갈색(카드)",
     "족보 2023-1 총론 주관식 / 카드 / 노트 09주"),
    ("tropane alkaloid", "tropane alkaloid(hyoscyamine·scopolamine)를 확인하는 반응은?", T_VIT, "tropane alkaloid",
     "tropane alkaloid → Vitali 반응(발연질산 → 적자색), 스코폴리아근은 개량 Vitali(tropic acid)\n예: 스코폴리아근·벨라돈나근·다투라엽",
     "족보 2022-2·2025-2 / 창작 해설(확인시험 축) / 카드"),
    ("anthraquinone", "anthraquinone을 확인하는 반응은?", T_BOR, "anthraquinone",
     "anthraquinone → Bornträger 반응(10% KOH·NH₄OH 등 알칼리 → 적색)\n예: 대황(10% KOH → 적색, 승화 시험 황색 결정)·하수오(NH₄OH → 진한 붉은색)\n노트 09주 고침: Bornträger = 대황·하수오",
     "족보 2023-2 / 창작 해설(확인시험 축) / 카드 / 노트 09주"),
    ("saponin", "saponin(triterpene·steroid 골격)을 정색 반응으로 확인하는 것은?", T_LB, "saponin",
     "saponin → Liebermann-Burchard 반응\n길경 카드: 접계면 붉은색~적갈색(saponin), 위층 청록~녹색(phytosterol) / 독활: 접계면 적색, 위층 황적색\n예: 길경·독활·원지·현삼·맥문동·산약·지모·택사·천남성·절패모",
     "족보 2025-2 / 창작 해설(확인시험 축) / 카드"),
    ("saponin", "saponin을 시약 없이(물에 넣어) 확인하는 시험은?", T_FOAM, "saponin",
     "saponin → 기포 시험: 물에 끓여 흔들면 지속성 거품\n예: 당삼·삼칠·세네가·우슬·원지·인삼·지모·천남성·지유(카드)",
     "족보 2023-2 실습 / 창작 해설(확인시험 축) / 카드"),
    ("tannin·phenol", "tannin·phenol을 확인하는 반응은?", T_FE, "tannin phenol",
     "tannin·phenol → FeCl₃ → 청자색\n예: 작약(EtOH 여액 + FeCl₃ → 청자색~청녹색), 지유(물 여액 + FeCl₃ → 어두운 보라색), 하수오(물 여액 + FeCl₃ → 보라~파란색)",
     "족보 2023-2 / 창작 해설(확인시험 축) / 카드"),
    ("환원당", "환원당을 확인하는 반응은?", T_FEH, "환원당",
     "환원당 → Fehling 시액 가열 → 적갈색(적자~적갈색) 침전\n예: 숙지황·현삼·천문동", "창작 해설(확인시험 축) / 카드"),
    ("전분", "전분을 확인하는 반응은?", T_I, "전분",
     "전분 → 요오드 시액 → 청색\n예: 인삼(횡단면 + 묽은 요오드 → 어두운 청색), 천남성(청자색)", "창작 해설(확인시험 축) / 카드"),
    ("flavonoid", "flavonoid(황금 등)를 확인하는 정색 반응은?", T_MG, "flavonoid phenol",
     "flavonoid → Mg + 염산(Shinoda 반응) → 적색\n족보 실습 정색반응 표: 황금", "족보 2023-2 실습"),
    ("emetine", "토근의 emetine(isoquinoline alkaloid)을 확인하는 반응은?", T_SN, "isoquinoline alkaloid",
     "emetine → Snelling 반응: HCl 여액 증발 + 표백분 → 주변 적색", "족보 2025-2 / 창작 해설(확인시험 축) / 카드"),
    ("lignan", "참기름의 lignan(sesamolin)을 확인하는 정색 반응은?", T_BAU, "lignan",
     "lignan(참기름 sesamolin) + 염산·sucrose → 붉은색 = Baudouin 반응\n(족보 실습 문항. 이 범위 생약 중 Baudouin으로 확인하는 생약은 자료에 없음)", "족보 2023-2 실습"),
]
SPEC_ITEMS = [  # 성분 → 생약 고유 확인시험 (카드에 성분이 함께 적힌 것만)
    ("berberine", "황련", "berberine(protoberberine alkaloid)을 확인하는 반응은?", "protoberberine alkaloid", "카드: ① HCl + H₂O₂ → 적자색(berberine)"),
    ("shikonin", "자근", "shikonin(naphthoquinone 적색 색소)을 확인하는 시험은?", "naphthoquinone", "카드: 가열 → 붉은 증기, 관 벽에 적갈색 기름방울(shikonin) / EtOH 적색액 + NaOH → 청자색"),
    ("amygdalin", "행인", "amygdalin(청산배당체)이 분해되는 것을 확인하는 시험은?", "청산배당체", "카드: 물을 넣고 빻으면 benzaldehyde 냄새, 데우면 HCN 시험지 청색"),
    ("sinigrin", "개자", "sinigrin(glucosinolate)이 분해되어 생기는 allyl isothiocyanate를 확인하는 시험은?", "glucosinolate", "카드: 자극성 냄새(allyl isothiocyanate) + 수증기 증류액 + phenylhydrazine → 침상 결정"),
    ("brucine·strychnine", "호미카", "brucine·strychnine(indole alkaloid)을 확인하는 정색 반응은?", "indole alkaloid", "카드: HNO₃ → 적색(brucine), K₂Cr₂O₇ + H₂SO₄ → 자색 → 적색(strychnine)"),
    ("6-gingerol", "건강", "6-gingerol(신미 성분)을 TLC에서 확인하는 발색은?", "", "카드: TLC + 2,4-dinitrophenylhydrazine → 다갈색 반점(6-gingerol)"),
    ("p-methoxycinnamic acid", "세네가", "p-methoxycinnamic acid(세네가 물 여액)를 확인하는 방법은?", "saponin", "카드: 물 여액의 흡수극대 317 nm(족보 답: p-methoxycinnamic acid 때문), 지속성 거품"),
]
spec_pool = list(SPECIFIC.keys())
for tag, stem, ans, clsword, ex, src in CLASS_ITEMS:
    excl = test_excl(ans, [], [clsword])
    pool = [t for t in GENERAL + [T_BAU] if t not in excl]
    rng.shuffle(pool)
    q3a.append(mcq(f"[확인시험 · 계열] {stem}", ans, pool, ex, t_why, "근거: " + src))
for comp, d, stem, clsword, ex in SPEC_ITEMS:
    ans = TEST[d][0]
    excl = test_excl(ans, [card_test(d)], [clsword, CLS.get(d, {}).get("cls", "")])
    pool = [t for t in spec_pool if t not in excl and t != ans]
    rng.shuffle(pool)
    pool = pool[:2] + [t for t in GENERAL if t not in excl][:6]
    rng.shuffle(pool)
    q3a.append(mcq(f"[확인시험 · 성분] {stem}", ans, pool, f"{head(d)}\n{comp} → {ans}\n{ex}", t_why,
                   basis("카드", "창작 해설(확인시험 축)", years=jok_refs([d, LAT[d]], need=r"확인시험|확인반응|확인 반응|Dragendorff|Mayer|Bornt|Liebermann|Vitali|Snelling|FeCl|Fehling|요오드|정색|기포"))))

def short(question, answers, expl, keywords=None):
    q = {"question": question, "answer": answers, "strict": True, "explanation": expl}
    if keywords: q["keywords"] = keywords
    return q
S_VIT = ["Vitali 반응", "Vitali", "비탈리 반응", "비탈리", "개량 Vitali 반응"]
S_BOR = ["Bornträger 반응", "Bornträger", "Borntrager", "Borntraeger", "Borntrager 반응", "보른트래거 반응", "보른트래거", "보른트레거"]
S_DRA = ["Dragendorff", "Dragendorff 시액", "Dragendorff 시약", "드라겐도르프"]
S_MAY = ["Mayer", "Mayer 시액", "Mayer 시약", "마이어"]
S_SN = ["Snelling 반응", "Snelling", "스넬링 반응", "스넬링"]
S_LB = ["Liebermann-Burchard 반응", "Liebermann-Burchard", "LB 반응", "LB", "리버만-부르하르트 반응"]
S_FE = ["FeCl₃", "FeCl3", "FeCl₃ 시액", "FeCl3 시액", "염화제이철", "염화철"]
S_FEH = ["Fehling 시액", "Fehling", "펠링 시액", "펠링"]
S_I = ["요오드 시액", "요오드", "iodine"]
q3s = [
    short("[확인시험 · 쓰기] tropane alkaloid를 확인하는 반응 이름을 쓰시오.", S_VIT,
          "tropane alkaloid → Vitali 반응(발연질산 → 적자색). 스코폴리아근·벨라돈나근·다투라엽\n근거: 족보 2022-2·2025-2 / 창작 해설(확인시험 축)"),
    short("[확인시험 · 쓰기] anthraquinone을 확인하는 반응 이름을 쓰시오.", S_BOR,
          "anthraquinone → Bornträger 반응(알칼리 → 적색). 대황·하수오\n근거: 족보 2023-2 / 노트 09주"),
    short("[확인시험 · 쓰기] alkaloid 검출 시약 두 가지를 모두 쓰시오. (시약 이름만, 영문으로)", "Dragendorff · Mayer",
          "Dragendorff 시액 → 황적색 침전, Mayer 시액 → 황백색 침전\n근거: 족보 2023-1 총론(14번) / 족보 2023-2 실습", ["Dragendorff", "Mayer"]),
    short("[확인시험 · 쓰기] saponin 확인시험 두 가지를 모두 쓰시오. (반응 이름은 영문 전체로, 다른 하나는 우리말 시험 이름으로)",
          "Liebermann-Burchard · 기포 시험",
          "saponin → Liebermann-Burchard 반응(정색) + 기포 시험(흔들면 지속성 거품)\n근거: 족보 2023-2 실습 / 창작 해설(확인시험 축) / 카드", ["Liebermann-Burchard", "기포"]),
    short("[확인시험 · 쓰기] tannin·phenol을 확인하는 시약을 화학식으로 쓰시오.", S_FE,
          "FeCl₃ → 청자색. 작약·지유·하수오\n근거: 족보 2023-2 / 창작 해설(확인시험 축)"),
    short("[확인시험 · 쓰기] flavonoid를 확인하는 정색 반응에서 염산과 함께 넣는 금속은? (원소 기호)", ["Mg", "마그네슘", "magnesium"],
          "Mg + 염산 → 적색(Shinoda 반응), 황금\n근거: 족보 2023-2 실습"),
    short("[확인시험 · 쓰기] 환원당을 확인하는 시액 이름을 쓰시오.", S_FEH, "Fehling 시액 → 적갈색 침전. 숙지황·현삼·천문동\n근거: 창작 해설(확인시험 축) / 카드"),
    short("[확인시험 · 쓰기] emetine을 확인하는 반응 이름을 쓰시오.", S_SN, "emetine → Snelling 반응(표백분 → 적색). 토근\n근거: 족보 2025-2 / 카드"),
]

# 라틴 생약명 → 확인시험
B3 = sorted(TEST.keys(), key=lambda x: POS[x])
JOK_TEST = {"지모": T_LB}  # 족보 2025-2 61번 정답이 LB(보기에 기포 시험 없음) → 족보 우선
q3b = []
for d in B3:
    ans, memo = TEST[d]
    note_diff = ""
    if d in JOK_TEST and JOK_TEST[d] != ans:
        note_diff = f"※ 자료마다 다름: 창작 확인시험 축은 '{ans}', 족보 2025-2(61번)는 '{JOK_TEST[d]}' → 족보를 따름(카드에는 둘 다)"
        ans = JOK_TEST[d]
    texts = [card_test(d), memo]
    classes = [CLS.get(d, {}).get("cls", "")] + list(drug_has(d))
    excl = test_excl(ans, texts, classes)
    if d == "부자": excl |= {T_MAY}
    if ans in UV_PAIR: excl |= UV_PAIR
    pool = [w for w in near_pool(d, lambda x: [TEST[x][0]], B3) if w not in excl]
    pool += [t for t in GENERAL if t not in excl and t not in pool]
    h = head(d) + f"\n확인시험: {ans}"
    if memo: h += f"\n({memo})"
    ct = card_test(d)
    if ct: h += f"\n카드 확인시험: {ct}"
    if d == "부자":
        h += ("\n노트 09주(고침): 부자 = Dragendorff, 천오·초오 = Mayer"
              "\n※ 자료마다 다름: 족보(2022-2·2023-2·2025-2 부자·오두 보기)는 '부자, 천오, 초오 모두 Mayer 시약으로 확인 가능하다'를 맞는 보기로 둠 → 이 문제는 Mayer를 오답 보기로 쓰지 않음")
    if d in ("천오", "초오"): h += "\n노트 09주(고침): 천오·초오 = Mayer, 부자 = Dragendorff"
    if d in ("대황", "하수오"): h += "\n노트 09주(고침): Bornträger = 대황·하수오"
    if note_diff: h += "\n" + note_diff
    c = CLS.get(d)
    if c: h += f"\n(성분 계열: {c['cls']} — {c['comps']})"
    yrs = jok_refs([d, LAT[d]], need=r"확인시험|확인반응|확인 반응|Dragendorff|Mayer|Bornt|Liebermann|Vitali|Snelling|FeCl|Fehling|요오드|정색|기포")
    src = "창작 해설(확인시험 축)" + (" / 노트 09주" if d in ("부자", "천오", "초오", "대황", "하수오") else "")
    q3b.append((d, mcq(f"[확인시험 · {famlat(d)}] {LAT[d]} 의 확인시험으로 옳은 것은?", ans, pool, h, t_why,
                       basis(src, "카드" if ct else "", years=yrs))))
SHORT_D = [  # (생약, 묻는 말(조사 포함), 인정 답)
    ("고삼", "알칼로이드 확인에 쓰는 시액 이름을", S_DRA), ("부자", "알칼로이드 확인에 쓰는 시액 이름을(노트 09주 기준)", S_DRA),
    ("천오", "알칼로이드 확인에 쓰는 시액 이름을", S_MAY), ("초오", "알칼로이드 확인에 쓰는 시액 이름을", S_MAY),
    ("인삼", "횡단면에 떨어뜨려 어두운 청색이 나타나는 시액 이름을", S_I), ("작약", "확인시험 시약을 화학식으로", S_FE),
    ("지유", "확인시험 시약을 화학식으로", S_FE), ("숙지황", "확인시험 시액 이름을", S_FEH),
    ("토근", "확인시험 반응 이름을", S_SN), ("하수오", "확인시험 반응 이름을", S_BOR), ("대황", "확인시험 반응 이름을", S_BOR),
    ("산약", "확인시험 반응 이름을 영문으로", S_LB), ("스코폴리아근", "확인시험 반응 이름을", S_VIT),
    ("벨라돈나근", "확인시험 반응 이름을", S_VIT), ("다투라엽", "확인시험 반응 이름을", S_VIT),
]
q3c = []
for d, what, ans in sorted(SHORT_D, key=lambda x: POS[x[0]]):
    a = TEST[d][0]
    yrs = jok_refs([d, LAT[d]], need=r"확인시험|확인반응|확인 반응|Dragendorff|Mayer|Bornt|Liebermann|Vitali|Snelling|FeCl|Fehling|요오드|정색|기포")
    extra = "\n노트 09주(고침): 부자 = Dragendorff, 천오·초오 = Mayer. 족보는 '셋 모두 Mayer로 확인 가능'도 맞는 보기로 둠" if d in ("부자", "천오", "초오") else ""
    q3c.append((d, short(f"[확인시험 · 쓰기 · {famlat(d)}] {LAT[d]} 의 {what} 쓰시오.", ans,
                         f"{head(d)}\n확인시험: {a}\n카드 확인시험: {card_test(d)}{extra}\n"
                         + basis("창작 해설(확인시험 축)", "카드", "노트 09주" if d in ("부자", "천오", "초오", "대황", "하수오") else "", years=yrs))))

# ══════════════ 출력 ══════════════
files = []
def write(prefix, title_fn, items):
    for i in range(0, len(items), 10):
        chunk = items[i:i + 10]
        n = i // 10 + 1
        qs = []
        for j, (d, q) in enumerate(chunk, 1):
            qs.append({"id": j, **q})
        deck = {"deckId": f"pharmacognosy-refine-{prefix}-{n:02d}", "subject": SUBJ,
                "title": title_fn(n, chunk, i + 1, i + len(chunk)), "questions": qs}
        fn = os.path.join(OUT, f"{prefix}-{n:02d}.json")
        json.dump(deck, open(fn, "w"), ensure_ascii=False, indent=1)
        files.append(fn)
def fams_title(chunk):
    fs = []
    for d, _ in chunk:
        k = famko(d)
        if k not in fs: fs.append(k)
    return "·".join(fs)
write("ax6-cls", lambda n, c, a, b: f"⑥ 계열 {n:02d} · {fams_title(c)} ({a}~{b})", q1)
write("ax6-comp2cls", lambda n, c, a, b: f"⑥ 성분→계열 {n:02d} ({a}~{b})", q2)
q3 = [(None, q) for q in q3a] + [(None, q) for q in q3s] + q3b + q3c
write("ax6-test", lambda n, c, a, b: f"⑥ 확인시험 {n:02d} ({a}~{b})", q3)
print("block1", len(q1), "block2", len(q2), "block3", len(q3), f"(class {len(q3a)}, short {len(q3s)}, drug {len(q3b)}, drug-short {len(q3c)})")
print("no class:", NO_CLS)
print("files", len(files))
