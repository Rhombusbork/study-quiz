# ④ 효능 '모두 고르시오'의 공용 함정 보기(FALSE_POOL 출신)가 여러 문항에 반복되는 것을 줄인다.
# 같은 함정 문구(괄호 뺀 뜻 기준)는 CAP번까지만 두고, 넘치는 것은 다른 생약의 대표 효능 중
# 다른 생약의 대표 효능 가운데, 그 낱말이 이 생약 효능 글에 하나도 안 보이는 것(plausible_true 거름)으로 바꾼다. 같은 과 생약 효능을 우선한다.
# 정답 글자·참 보기는 건드리지 않는다. 사용: python3 fix_traps.py <repo>
import json, os, re, sys, collections
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
src = open(os.path.join(H, "build_ax45.py")).read().split("\nfor d in ORDER:\n")[0]
G = {"__name__": "fix", "__file__": os.path.join(H, "build_ax45.py")}
exec(compile(src, "build_ax45", "exec"), G)
E, D, FAM, plausible_true, who = G["E"], G["D"], dict(G["FAM"]), G["plausible_true"], G["who"]
REPO = sys.argv[1]; CAP = int(sys.argv[2]) if len(sys.argv) > 2 else 4
LAT = {D[d]["latin"]: d for d in D}
for d in E:
    if E[d].get("latin_override"): LAT[E[d]["latin_override"]] = d
LATS = sorted(LAT, key=len, reverse=True)
def ko(f): return f.split()[0]
idx = json.load(open(os.path.join(REPO, "decks/index.json")))
files = [x for x in (e if isinstance(e, str) else e.get("file", e.get("path", "")) for e in idx["decks"]) if "/ax4-" in x]
LINE = re.compile(r"^✗ ([ㄱㄴㄷㄹ])\. (.+?)( \(다른 과: [^)]*\))? → (.+)의 효능$")
POOLW = {who(y): y for y in D}
# 1차: 사용 횟수 세기(모든 오답 보기 문구)
GEN = ["강장", "자양", "진통", "소염", "항염", "건위", "이뇨", "해열", "진정", "항균", "살균", "혈당", "보혈", "면역", "거담", "진해", "발한", "지사", "진경", "항산화", "항암", "항종양"]
ET = G["eff_text"]
def risky(d, lab):
    """보수적으로: 라벨의 낱말(2글자 앞부분 포함)이 이 생약 효능 글에 조금이라도 보이면 함정으로 쓰지 않는다."""
    if plausible_true(d, lab): return True
    if any(w in lab for w in NOWORD.get(d, [])): return True
    t = ET(d)
    for w in re.findall(r"[가-힣]{2,}", re.sub(r"\([^)]*\)", " ", lab) + " " + " ".join(re.findall(r"\(([^)]*)\)", lab))):
        if w[:2] in t: return True
    return False
# 손으로 거른 조합: 낱말 검사는 통과했지만 실제로 해당될 여지가 있는 것(전통 효능·근연 생약·같은 개념)
VETO = {("지황", "당삼"), ("지황", "속단"), ("지황", "한속단"), ("대황", "당귀"), ("의이인", "아출"), ("산약", "목향"),
        ("스코폴리아근", "황련"), ("한속단", "모근"), ("한속단", "히드라스티스근"), ("진교", "용담"), ("파극천", "현호색"),
        ("맥문동", "지황"), ("천문동", "현삼"), ("내복자", "정력자"), ("황정", "백합"), ("백편두", "고삼")}
# 이 생약에 쓰지 않을 낱말(숙지황 강장, 맥문동·천문동 청열 등 전통 효능)
NOWORD = {"지황": ["강장", "보혈", "자양"], "맥문동": ["청열", "자양"], "천문동": ["청열", "자양"], "파극천": ["진통"],
          "한속단": ["지혈", "진통", "강장"], "대황": ["구어혈"], "진교": ["건위", "진통"], "산약": ["건위", "자양", "강장"],
          "황정": ["진해", "자양", "강장"], "내복자": ["진해", "거담"], "스코폴리아근": ["지사", "설사", "진경", "진통"]}
def key(l): return re.sub(r"\s+", " ", re.sub(r"\([^)]*\)", "", l)).strip(" ·,")
class KC(collections.Counter):
    def __getitem__(self, k): return collections.Counter.__getitem__(self, key(k))
    def __setitem__(self, k, v): collections.Counter.__setitem__(self, key(k), v)
use = KC(); items = []
decks = {}
for f in files:
    p = os.path.join(REPO, "decks", f) if not f.startswith("decks/") else os.path.join(REPO, f)
    decks[p] = json.load(open(p))
    for qi, q in enumerate(decks[p]["questions"]):
        if "모두 고르시오" not in q["question"] or "효능·약리" not in q["question"]: continue
        stem = q["question"].split("\n")[0]
        d = next((LAT[l] for l in LATS if l in stem), None)
        for ln in q["explanation"].split("\n"):
            m = LINE.match(ln)
            if m:
                use[m.group(2)] += 1
                if m.group(4) in POOLW: items.append((p, qi, d, m.group(1), m.group(2), POOLW[m.group(4)]))
            elif ln.startswith("✗ ") and " → " in ln:
                use[re.sub(r" \(다른 과:[^)]*\)", "", ln.split(" → ")[0][5:])] += 1
before = dict(use)
cands = []
for y in E:
    lab = E[y]["eff"]
    if lab and len(lab) <= 26: cands.append((lab, y))
for lab, y in G["FALSE_POOL"]: cands.append((lab, y))
seen = set(); cands = [c for c in cands if not (key(c[0]) in seen or seen.add(key(c[0])))]
kept = KC(); changed = set(); log = []
for p, qi, d, L, lab, y in items:
    if kept[lab] < CAP:
        kept[lab] += 1; continue
    q = decks[p]["questions"][qi]
    cur = set(key(l[3:]) for l in q["question"].split("\n")[1:])
    fd = ko(FAM[d]) if d in FAM else None
    opts = [(c, z) for c, z in cands if z != d and key(c) not in cur and not risky(d, c) and (d, z) not in VETO and use[c] < CAP]
    if not opts: kept[lab] += 1; continue
    opts.sort(key=lambda o: (0 if fd and o[1] in FAM and ko(FAM[o[1]]) == fd else 1, use[o[0]], o[0]))
    new, z = opts[0]
    use[lab] -= 1; use[new] += 1
    q["question"] = q["question"].replace(f"\n{L}. {lab}\n", f"\n{L}. {new}\n") if f"\n{L}. {lab}\n" in q["question"] else re.sub(rf"\n{L}\. {re.escape(lab)}$", f"\n{L}. {new}", q["question"])
    mark = f" (다른 과: {ko(FAM[z])})" if fd and z in FAM and ko(FAM[z]) != fd else ""
    q["explanation"] = "\n".join(
        (f"✗ {L}. {new}{mark} → {who(z)}의 효능" if (LINE.match(ln) and LINE.match(ln).group(1) == L) else ln)
        for ln in q["explanation"].split("\n"))
    assert f"{L}. {new}" in q["question"], (p, qi)
    changed.add((p, qi)); log.append(f"{os.path.basename(p)} q{qi+1} {d}: {lab} → {new} ({z})")
for p, dk in decks.items():
    json.dump(dk, open(p, "w"), ensure_ascii=False, indent=1)
print("바뀐 문항", len(changed), "바뀐 보기", len(log))
print("농업용 살충제", before.get("농업용 살충제"), "→", use["농업용 살충제"])
print("최다 반복(이후):", use.most_common(8))
open(os.path.join(H, "fix_traps.log"), "w").write("\n".join(log))
