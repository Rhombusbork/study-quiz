# ⑨ 족보 개념화: 족보 한 문항 → 그 문항이 묻는 개념을 변형 문제 묶음으로. 사용: python3 build_ax9.py
# 순서: 2025-2 → 2024-1 → 2023-2 → 2023-1 → 2022-2 → 2021-2 → 2020-2. 묶음(원 문항 하나)의 변형은 이어서 낸다.
# 이미 앞 연도에서 낸 개념(key)은 뒤 연도에서 건너뜀 → 연도별로 겹치지 않음.
# 근거: 족보 원본 덱(pharmacognosy-refine/final-ex-*) 해설, origin_data.D, fam_order.json. ⓘ = 교재 카드 밖 일반 지식.
import json, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from origin_data import D

QUIZ = os.path.abspath(os.path.join(HERE, "..", ".."))
FOLDER = "pharmacognosy-exv"
OUT = os.path.join(QUIZ, "decks", FOLDER)
SUBJECT = "생약학 족보 개념화"
MAXQ = 20

FAM = json.load(open(os.path.join(HERE, "fam_order.json")))
fam_of = {d: f for d, f in FAM}
LAT = {d: D[d]["latin"] for d in D}
PLANT = {d: D[d]["plants"][0][0] for d in D}
# 데이터 표 밖 생약 (족보 보기에 나온 것)
for d, lat, pl, fam in [
    ("고추냉이", "Wasabiae Radix", "고추냉이", "십자화과 Cruciferae"),
    ("기나피", "Cinchonae Cortex", "기나나무", "꼭두서니과 Rubiaceae"),
    ("벨라돈나엽", "Belladonnae Folium", "벨라돈나", "가지과 Solanaceae"),
    ("디기탈리스엽", "Digitalis Folium", "디기탈리스", "현삼과 Scrophulariaceae"),
    ("건강", "Zingiberis Rhizoma", "생강(말린 뿌리줄기)", "생강과 Zingiberaceae"),
    ("생강", "Zingiberis Rhizoma Recens", "생강(신선한 뿌리줄기)", "생강과 Zingiberaceae"),
    ("중국당귀", "Angelicae Sinensis Radix", "중국당귀", "산형과 Umbelliferae"),
    ("히요스엽", "Hyoscyami Folium", "사리풀", "가지과 Solanaceae"),
    ("홍화", "Carthami Flos", "잇꽃", "국화과 Compositae"),
    ("고본", "Ligustici Rhizoma", "고본", "산형과 Umbelliferae"),
    ("마황", "Ephedrae Herba", "마황", "마황과 Ephedraceae"),
    ("황백", "Phellodendri Cortex", "황벽나무", "운향과 Rutaceae"),
]:
    LAT.setdefault(d, lat); PLANT.setdefault(d, pl); fam_of.setdefault(d, fam)
INFO = {"마황", "황백", "홍화", "고본", "히요스엽", "고추냉이", "기나피", "벨라돈나엽", "디기탈리스엽", "중국당귀"}  # 교재 카드 밖

def fl(d):  # 라틴 과명
    return fam_of[d].split()[1]
def fk(d):  # 한글 과명
    return fam_of[d].split()[0]

rng = random.Random(20261220)
rng2 = random.Random(1220)   # 오답 고르기 전용 — 기존 rng 소비를 바꾸지 않아 문항 순서·정답 위치는 그대로

# 변형 문항들이 똑같은 오답 묶음을 쓰면 오답만 보고 정답을 고를 수 있다 (2026-12-20 사용자 지적).
# 묶음(gk) 안에서: 같은 비교 대상(ak)의 앞 묶음과는 최대 k//2개만 겹치고, 어떤 앞 묶음과도 똑같지 않게.
# 덜 쓴 것 → 앞(가까운) 것 우선. 후보가 모자라 다 같아질 수밖에 없으면 보기를 하나 줄여 돌려 가며 뺀다.
from collections import Counter, defaultdict
from itertools import combinations
WUSE = defaultdict(Counter); WSETS = defaultdict(list)
def vary(gk, ak, pool, k=4):
    pool = list(dict.fromkeys(pool))
    allsets = [s for a in WSETS if a[0] == gk for s in WSETS[a]]
    same = WSETS[(gk, ak)]
    if len(pool) <= k:
        k = len(pool) - 1 if frozenset(pool) in allsets and len(pool) >= 3 else len(pool)
    cand = pool[:10]; use = WUSE[gk]; best = None
    for strict in (True, False):
        for combo in combinations(range(len(cand)), k):
            ws = frozenset(cand[i] for i in combo)
            if ws in allsets: continue
            if strict and any(len(ws & p) > k // 2 for p in same): continue
            sc = sum(use[cand[i]] * 4 + i for i in combo) + rng2.random()
            if best is None or sc < best[0]: best = (sc, [cand[i] for i in combo])
        if best: break
    got = best[1] if best else cand[:k]
    WSETS[(gk, ak)].append(frozenset(got)); use.update(got)
    return got
USED = set()          # 이미 낸 개념 key
GROUPS = []           # (year, label, [q])
cur = None

def group(year, no, label):
    global cur
    cur = (year, f"{no}번 · {label}", [])
    GROUPS.append(cur)


import re as _re
def _josa(q):
    def has(c): return (ord(c)-0xAC00)%28 if '가'<=c<='힣' else None
    def sub(m):
        c,p=m.group(1),m.group(2); j=has(c)
        if j is None: return m.group(0)
        pairs={'은':('는','은'),'는':('는','은'),'을':('를','을'),'를':('를','을'),'이':('가','이'),'가':('가','이')}
        if p in pairs: return c+pairs[p][1 if j else 0]
        if p in ('로','으로'): return c+('로' if j in (0,8) else '으로')
        return m.group(0)
    q=_re.sub(r'([가-힣])(은|는)(?=\?)',sub,q)
    q=_re.sub(r'([가-힣])(을|를)(?= 가진| 함께| 함유)',sub,q)
    q=_re.sub(r'([가-힣])(으로|로)(?= 법제| 쓰는)',sub,q)
    return q

def _q(key, tag, question, opts, core, note=""):
    """opts: [(보기, 정답?, 풀이)]. key가 이미 쓰였으면 건너뜀."""
    if key in USED: return
    USED.add(key)
    question = _josa(question)
    ans = [o for o, ok, _ in opts if ok]
    assert len(ans) == 1, (key, ans)
    right = next(w for o, ok, w in opts if ok)
    lines = [f"• {o}{' ✔' if ok else ''} → {w}" for o, ok, w in opts]
    exp = right + "\n\n보기 풀이\n" + "\n".join(lines)
    if note: exp += "\n" + note
    if "ⓘ" in exp: exp += "\n(ⓘ = 교재 카드에 없는 내용, 일반 지식)"
    exp += f"\n\n핵심: {core}"
    yr, lab, qs = cur
    qs.append({"question": f"[{yr} {tag}] {question}", "choices": [o for o, _, _ in opts],
               "answer": ans[0], "explanation": exp})

def ko(d):
    pl = PLANT[d].split("(")[0]
    return d if pl == d else f"{d} ({pl})"

def i_(d):
    return " ⓘ" if d in INFO else ""

# ── 자동 변형 ─────────────────────────────────────────────
def latin_names(tag, drugs, shuffle=True):
    """라틴 생약명 → 한글 생약명(식물명). 보기 = 같은 묶음의 생약들(헷갈리는 이웃)."""
    order = drugs[:]
    if shuffle: rng.shuffle(order)
    for d in order:
        opts = [(ko(x), x == d, f"{LAT[x]} — {fk(x)}{i_(x)}") for x in drugs]
        _q(f"lat:{d}", tag, f"{LAT[d]}의 생약명(기원식물)은?", opts,
           f"{LAT[d]} = {d} ({PLANT[d]}, {fk(d)})")

def fam_of_q(tag, drugs, fams, extra=""):
    """생약 → 라틴 과명. 보기(과 5개)는 고정, 묻는 생약 순서만 섞음."""
    order = drugs[:]; rng.shuffle(order)
    for d in order:
        def why(f):
            mem = "·".join(MEM.get(f, [])[:6])
            return FK.get(f, "") + (f" — {mem}" if mem else "")
        # 보기: 족보 과 5개 중 2개(헷갈리는 짝) + 다른 과에서 2개를 문항마다 바꿔 가며 (2026-12-20)
        exam = [f for f in fams if f != fl(d)]
        other = sorted({f.split()[1] for _, f in FAM} - set(fams)); rng2.shuffle(other)
        ex2 = vary(tag + ":exam", fl(d), exam, 2)
        ot2 = vary(tag + ":other", fl(d), other, 2)
        ch = ex2 + ot2; ch.insert(rng2.randrange(5), fl(d))
        opts = [(f, f == fl(d), why(f)) for f in ch]
        _q(f"fam:{d}", tag, f"{d}의 과명으로 옳은 것은?", opts, f"{d} = {fk(d)} {fl(d)}" + extra)

LAT_KO = {v: k for k, v in LAT.items()}
FK = {}; MEM = {}
for d, f in FAM:
    k, l = f.split(); FK[l] = k; MEM.setdefault(l, []).append(d)
FK.update({"Rutaceae": "운향과(범위 밖, 황백 등 ⓘ)"})

def fam_members(tag, fam_l, members, pool, core):
    """'다음 중 X과 생약은?' 정답 = members 하나, 오답 = pool(다른 과, 같은 약용부위 위주)에서 4개."""
    order = members[:]; rng.shuffle(order)
    for d in order:
        part = LAT[d].split()[-1]
        cand = [x for x in pool if fam_of.get(x) and fl(x) != fam_l]
        same = [x for x in cand if LAT[x].split()[-1] == part] or cand
        wrong = rng.sample(same, 4) if len(same) >= 4 else (same + rng.sample([c for c in cand if c not in same], 4 - len(same)))
        rest = [c for c in cand if c not in same]; rng2.shuffle(rest)
        wrong = vary(tag + fam_l, None, wrong + [c for c in same if c not in wrong] + rest)
        opts = [(LAT[x], False, f"{x} — {fk(x)}{i_(x)}") for x in wrong]
        opts.insert(rng.randrange(5), (LAT[d], True, f"{d} ({PLANT[d]}) — {fk(d)}{i_(d)}"))
        _q(f"mem:{d}", tag, f"다음 중 {FK[fam_l]}({fam_l}) 생약은?", opts, core)

def fixed(tag, items, stem, core_of, key_of, shuffle=True):
    """같은 보기 세트로 여러 문항: items = [(정답 보기, 문항 대상, 풀이)], 보기는 items의 정답들 그대로(고정 순서)."""
    choices = [a for a, _, _ in items]
    why = {a: w for a, _, w in items}
    order = items[:]
    if shuffle: rng.shuffle(order)
    for a, target, _ in order:
        opts = [(c, c == a, why[c]) for c in choices]
        _q(key_of(target), tag, stem.format(target), opts, core_of(a, target))
    # 반대 방향(2026-12-20 점검): 생약 ↔ 성질을 뒤집어 한 번 더. 4개 이상, 한쪽이 전부 생약일 때만.
    if len(items) < 4: return
    isdrug = lambda x: x.strip() in fam_of or x in LAT_KO
    tgts = [t for _, t, _ in items]
    if len(set(tgts)) != len(tgts): return
    if "기원식물" in stem and all(isdrug(a) for a, _, _ in items):
        mk = lambda a: f"{a}의 기원식물로 옳은 것은?"
    elif sum(isdrug(a) for a, _, _ in items) >= len(items) - 1:        # 보기 = 생약 → '생약에 대한 설명' 고르기
        mk = lambda a: f"다음 중 {a}에 대한 설명으로 옳은 것은?"
    elif all(isdrug(t) for t in tgts):              # 대상 = 생약 → '이 성질을 가진 생약' 고르기
        mk = lambda a: f"'{a}'에 해당하는 생약은?"
    else: return
    o2 = items[:]; rng.shuffle(o2)
    for a, target, w in o2:
        opts = [(t, t == target, f"{a2} — {w2}") for a2, t, w2 in items]
        _q(f"opp:{key_of(target)}", tag, mk(a), opts, core_of(a, target))

def not_rev(tag, stem, pos, neg, core, latin=False, why=None):
    """'~이 아닌 것은?' 문항 → 정답이던 성질을 가진 쪽(pos)마다 '다음 중 ~인 것은?'.
    보기 = pos 하나 + neg(성질 없는 것)에서 4개. why: 생약 → 풀이."""
    why = why or {}
    order = pos[:]; rng.shuffle(order)
    for d in order:
        wrong = rng.sample(neg, 4)
        wrong = vary(tag + stem, None, wrong + [x for x in neg if x not in wrong])
        lab = (lambda x: LAT[x]) if latin else (lambda x: x)
        opts = [(lab(x), False, f"{x} — {why.get(x, '해당 없음')}") for x in wrong]
        opts.insert(rng.randrange(5), (lab(d), True, f"{d} — {why.get(d, '')}"))
        _q(f"not:{stem}:{d}", tag, f"다음 중 {stem}인 것은?", opts, core)

# ════════════════════════════════════════════════════════════
Y = "25-2"
# ── 1번 황 화합물 ──
group(Y, 1, "황 화합물(십자화과)")
T = "1번 · 황 화합물"
latin_names(T, ["개자", "견우자", "정력자", "고추냉이", "내복자"])
cru = ["개자", "내복자", "정력자", "고추냉이"]
semen_pool = [d for d in D if LAT[d].endswith("Semen")] + ["고추냉이"]
radix_pool = ["길경", "원지", "황기", "고삼", "갈근", "작약", "길초근", "용담", "목향"]
order = cru[:]; rng.shuffle(order)
for d in order:
    fam_members(T, "Cruciferae", [d], semen_pool if d != "고추냉이" else radix_pool,
                "십자화과(Cruciferae) = 개자·내복자·정력자·고추냉이 → glucosinolate(황 함유)")
_q("sfam", T, "황 함유 glucosinolate(예: sinigrin)를 가진 생약이 모여 있는 과는?", [
    ("Convolvulaceae", False, "메꽃과 — 견우자·토사자: 수지배당체(pharbitin), 황 없음"),
    ("Cruciferae", True, "십자화과 — 개자·내복자·정력자·고추냉이: glucosinolate → isothiocyanate(매운맛)"),
    ("Leguminosae", False, "콩과 — 결명자(anthraquinone)·카라발두(physostigmine)"),
    ("Rosaceae", False, "장미과 — 행인·도인·욱리인: 청산배당체(amygdalin)"),
    ("Plantaginaceae", False, "질경이과 — 차전자: 점액질·iridoid(aucubin)"),
], "황 화합물 = 십자화과 glucosinolate (+ 백합과 대산의 alliin·allicin)")
_q("scls", T, "개자(Brassicae Semen)의 sinigrin은 어느 성분 계열인가?", [
    ("수지배당체", False, "견우자 pharbitin"),
    ("청산배당체", False, "행인·도인 amygdalin, 아마인 linamarin"),
    ("glucosinolate", True, "sinigrin → myrosinase → allyl isothiocyanate(매운맛, 황 함유)"),
    ("anthraquinone 배당체", False, "대황 sennoside, 결명자"),
    ("iridoid 배당체", False, "지황 catalpol, 차전자 aucubin"),
], "십자화과 황 성분 = glucosinolate(sinigrin) → isothiocyanate")
_q("pharbitin", T, "견우자(Pharbitidis Semen)에 황 화합물이 없는 이유로 맞는 것은? (견우자의 주성분)", [
    ("수지배당체 pharbitin", True, "메꽃과 견우자의 사하 성분 — 황 없음"),
    ("glucosinolate sinigrin", False, "개자(십자화과)의 성분"),
    ("sulphoraphene", False, "내복자(무 씨, 십자화과)의 황 성분"),
    ("allicin", False, "대산(마늘, 백합과)의 황 성분"),
    ("allyl isothiocyanate", False, "개자·고추냉이 매운맛(황 함유)"),
], "견우자 = 메꽃과, 수지배당체 pharbitin(황 없음)")
fixed(T, [
    ("개자", "sinigrin을 가진 겨자 씨", "개자 — 십자화과, sinigrin → allyl isothiocyanate"),
    ("견우자", "황 대신 수지배당체 pharbitin을 가진 나팔꽃 씨(사하)", "견우자 — 메꽃과, 황 없음"),
    ("정력자", "다닥냉이·재쑥의 씨로 glucosinolate를 가진 것", "정력자 — 십자화과"),
    ("고추냉이", "뿌리줄기를 갈면 isothiocyanate 매운맛이 나는 것 ⓘ", "고추냉이 — 십자화과(Wasabiae Radix)"),
    ("내복자", "sulphoraphene·brassinin을 가진 무 씨", "내복자 — 십자화과"),
], "{}은?", lambda a, t: "십자화과(개자·내복자·정력자·고추냉이) = 황(glucosinolate) / 견우자 = 메꽃과 pharbitin",
   lambda t: f"r1:{t[:8]}")
fam_members(T, "Convolvulaceae", ["견우자", "토사자"], semen_pool,
            "메꽃과(Convolvulaceae) = 견우자(나팔꽃 씨)·토사자(새삼 씨)")

# ── 2번 단삼 적응증 ──
group(Y, 2, "적응증 → 생약")
T = "2번 · 적응증"
fixed(T, [
    ("단삼", "협심증", "tanshinone·cryptotanshinone → 관상동맥 확장 → 협심증"),
    ("자근", "습진(외용)", "shikonin — 항염·육아 형성 → 습진·화상 외용"),
    ("결명자", "피부진균증", "anthraquinone — 항진균(위령선도 항진균)"),
    ("길경", "진해거담", "platycodin(saponin) — 3대 거담 생약(길경·원지·세네가)"),
    ("빈랑자", "구충", "arecoline — 구충(비자·대풍자·여로·고삼도 구충·살충)"),
], "{}에 쓰는 생약은?", lambda a, t: f"단삼 = 협심증 / 자근 = 습진 / 결명자 = 피부진균 / 길경 = 거담 / 빈랑자 = 구충",
   lambda t: f"ind2:{t}")
_q("tanshinone", T, "단삼이 협심증에 쓰이는 근거 성분은?", [
    ("shikonin", False, "자근 naphthoquinone — 습진·화상 외용"),
    ("tanshinone", True, "단삼 diterpenoid quinone → 관상동맥 확장"),
    ("platycodin D", False, "길경 saponin — 거담"),
    ("berberine", False, "황련 protoberberine — 지사·항균"),
    ("puerarin", False, "갈근 isoflavonoid — 갈근도 협심증에 쓰지만 단삼 성분 아님"),
], "단삼 tanshinone → 관상동맥 확장 → 협심증")
latin_names(T, ["단삼", "자근", "결명자", "길경", "빈랑자"])

# ── 3~5번 지표성분 ──
group(Y, "3~5", "지표성분·함량")
T = "3~5번 · 지표성분"
fixed(T, [
    ("paeoniflorin", "작약", "작약 — albiflorin + paeoniflorin 2.3% 이상(monoterpene 배당체)"),
    ("mangiferin", "지모", "지모 — mangiferin 0.7% 이상(xanthone C-배당체)"),
    ("hyoscyamine + scopolamine", "스코폴리아근", "스코폴리아근 — 총 알칼로이드 0.3% 이상(tropane)"),
    ("emetine + cephaeline", "토근", "토근 — 2.0% 이상(isoquinoline)"),
    ("5-HMF", "숙지황", "숙지황 — 5-hydroxymethyl-2-furaldehyde 0.1% 이상(찔 때 생김)"),
], "{}의 지표성분은?", lambda a, t: "작약 paeoniflorin 2.3 / 지모 mangiferin 0.7 / 스코폴리아근 tropane 0.3 / 토근 emetine 2.0 / 숙지황 5-HMF 0.1",
   lambda t: f"mark:{t}")
_q("pct:작약", T, "작약(Paeoniae Radix)의 지표성분 기준 함량은? (albiflorin + paeoniflorin)", [
    ("0.1% 이상", False, "숙지황 5-HMF"), ("0.3% 이상", False, "스코폴리아근 총 알칼로이드"),
    ("0.7% 이상", False, "지모 mangiferin"), ("2.0% 이상", False, "토근 emetine + cephaeline"),
    ("2.3% 이상", True, "작약 albiflorin + paeoniflorin"),
], "작약 2.3 / 토근 2.0 / 지모 0.7 / 스코폴리아근 0.3 / 숙지황 0.1")
_q("mangiferin-cls", T, "지모의 지표성분 mangiferin의 계열은?", [
    ("xanthone C-배당체", True, "지모 mangiferin — C-배당체라 산 가수분해에 잘 안 끊김"),
    ("monoterpene 배당체", False, "작약 paeoniflorin"),
    ("tropane alkaloid", False, "스코폴리아근 hyoscyamine·scopolamine"),
    ("steroidal saponin", False, "지모의 또 다른 성분 timosaponin — 지표성분은 아님"),
    ("iridoid 배당체", False, "지황 catalpol"),
], "지모 지표 = mangiferin(xanthone C-배당체) 0.7%, 사포닌은 timosaponin")
fam_of_q(T, ["지모", "작약", "스코폴리아근"], ["Liliaceae", "Paeoniaceae", "Solanaceae", "Ranunculaceae", "Labiatae"])
latin_names(T, ["지모", "작약", "스코폴리아근", "황련", "단삼"])

# ── 6번 berberine 약리 ──
group(Y, 6, "berberine 약리·항말라리아")
T = "6번 · berberine"
_q("berb-yes", T, "황련 berberine의 약리작용으로 옳은 것은?", [
    ("항말라리아작용", False, "향부자 α-cyperone(·기나피 quinine ⓘ)"),
    ("정장지사작용", True, "berberine — 세균성 설사 지사(항균 + 정장)"),
    ("강심작용", False, "부자 higenamine, 디기탈리스 강심배당체"),
    ("부교감신경 차단작용", False, "가지과 tropane(atropine·scopolamine)"),
    ("사하작용", False, "대황 sennoside, 견우자 pharbitin"),
], "berberine = 항균·정장지사·항염·중추 억제 (항말라리아 ✗)")
_q("antimal", T, "족보에서 '항말라리아작용'이 정답이었던 생약 성분은?", [
    ("berberine (황련)", False, "항균·지사 — 항말라리아 아님"),
    ("α-cyperone (향부자)", True, "향부자 sesquiterpenoid — 항말라리아·자궁수축 억제"),
    ("tanshinone (단삼)", False, "관상동맥 확장 → 협심증"),
    ("paeoniflorin (작약)", False, "진경·진통"),
    ("glycyrrhizin (감초)", False, "감미·항염, 과량 시 가성 알도스테론증"),
], "항말라리아 = 향부자 α-cyperone (berberine 아님)")
_q("berb-no2", T, "berberine의 작용이 아닌 것은?", [
    ("항균작용", False, "berberine 작용 맞음 — 적리균·콜레라균"),
    ("항염증작용", False, "berberine 작용 맞음"),
    ("중추신경 억제작용", False, "berberine 작용 맞음(황련 약리)"),
    ("교감신경 흥분작용", True, "berberine 작용 아님 — 마황 ephedrine ⓘ"),
    ("정장지사작용", False, "berberine 작용 맞음"),
], "berberine = 항균·정장지사·항염·중추 억제")

# ── 7번 토근 emetine ──
group(Y, 7, "emetine(토근)과 보기 생약")
T = "7번 · emetine"
latin_names(T, ["토근", "호미카", "기나피", "벨라돈나엽", "디기탈리스엽"])
fixed(T, [
    ("토근", "emetine·cephaeline", "토근 — isoquinoline, 최토·거담·아메바 적리"),
    ("호미카", "strychnine·brucine", "호미카 — indole 알칼로이드, 과량 시 경련"),
    ("기나피", "quinine", "기나피 — quinoline, 항말라리아 ⓘ"),
    ("벨라돈나엽", "hyoscyamine·atropine", "벨라돈나 — tropane, 부교감신경 차단"),
    ("디기탈리스엽", "digitoxin", "디기탈리스 — 강심배당체 ⓘ"),
], "주성분이 {}인 생약은?", lambda a, t: "토근 emetine / 호미카 strychnine / 기나피 quinine / 벨라돈나 atropine / 디기탈리스 digitoxin",
   lambda t: f"comp7:{t}")
fam_of_q(T, ["토근", "호미카", "벨라돈나근"], ["Rubiaceae", "Loganiaceae", "Solanaceae", "Rutaceae", "Ranunculaceae"])

# ── 8번 지황 당 ──
group(Y, 8, "지황 가공과 성분")
T = "8번 · 지황"
_q("hmf", T, "숙지황에 많고 생지황에는 거의 없는 성분은?", [
    ("stachyose", False, "반대 — 생지황에 가장 많고 찌면 분해됨"),
    ("raffinose", False, "지황의 당류 — 가공으로 생기는 성분 아님"),
    ("5-HMF", True, "찌는 동안 당이 분해되어 생김 → 숙지황 지표(0.1%)"),
    ("catalpol", False, "생지황의 iridoid — 가공하면 줄어듦"),
    ("sucrose", False, "지황의 당류 — 가공으로 생기는 성분 아님"),
], "지황 → 찌고 말림 → stachyose·catalpol ↓, 5-HMF ↑(숙지황 지표)")
_q("stachyose-dir", T, "지황을 찌고 말려 숙지황을 만들 때 stachyose 양의 변화는?", [
    ("늘어난다", False, "늘어나는 것은 5-HMF"),
    ("줄어든다", True, "stachyose가 분해됨 → 생지황 > 건지황·숙지황"),
    ("변화 없다", False, "가공으로 당 조성이 바뀜"),
    ("5-HMF로 이름만 바뀐다", False, "5-HMF는 당 분해 산물이지만 stachyose 그대로가 아님"),
    ("catalpol로 바뀐다", False, "catalpol은 iridoid — 당에서 생기지 않음"),
], "지황 → 찌고 말림 → stachyose·catalpol ↓, 5-HMF ↑(숙지황 지표)")

# ── 9번 대황 ──
group(Y, 9, "대황 성분")
T = "9번 · 대황"
fixed(T, [
    ("rhein anthrone", "신선한 대황에서 복통·구토를 일으키는 성분", "유리형 anthrone — 그래서 채취 후 1년 이상 묵혀 씀"),
    ("sennoside A", "대황의 사하 주성분(배당체)", "장내세균이 rhein anthrone으로 바꿔 대장에서 작용"),
    ("rhaponticin", "토대황(R. rhaponticum)을 금문대황과 구별하는 stilbene 배당체", "토대황계 — 금문대황 구별 ⓘ"),
    ("catechin", "대황의 수렴(지사 쪽) 작용 tannin 성분", "tannin 계열 — 사하와 반대로 수렴"),
    ("chrysophanol", "대황 지표 합산에 들어가는 유리형 anthraquinone", "유리형 anthraquinone(emodin·rhein 등과 함께)"),
], "{}은?", lambda a, t: "대황: sennoside(사하) → rhein anthrone(신선 시 복통 → 1년 묵힘), catechin(수렴), rhaponticin(토대황)",
   lambda t: f"rhei:{t[:12]}")

# ── 10번 당귀 3종 ──
group(Y, 10, "당귀 3종: 성분·산지")
T = "10번 · 당귀"
fixed(T, [
    ("한국", "참당귀", "참당귀(Angelica gigas) — 한국"),
    ("일본", "일당귀", "일당귀(A. acutiloba) — 일본"),
    ("중국", "Angelicae Sinensis Radix", "중국당귀(A. sinensis) — 중국"),
    ("브라질", "토근", "토근 — 브라질(Rio 토근)"),
    ("유럽", "겐티아나근", "겐티아나근·벨라돈나근 — 유럽"),
], "{}의 주산지는?", lambda a, t: "참당귀 한국 / 일당귀 일본 / 중국당귀 중국 (토근 브라질, 겐티아나 유럽)",
   lambda t: f"region:{t}")
fixed(T, [
    ("참당귀", "decursin(pyranocoumarin)이 주성분인 당귀", "참당귀 — coumarin(decursin·decursinol angelate)"),
    ("일당귀", "ligustilide(phthalide)가 있고, 일본산인 당귀", "일당귀 — phthalide(ligustilide), 일본"),
    ("중국당귀", "ligustilide(phthalide)가 있고, 중국산인 당귀", "중국당귀 — phthalide(ligustilide), 중국"),
], "{}는?", lambda a, t: "참당귀 = coumarin(decursin) / 일당귀·중국당귀 = phthalide(ligustilide)",
   lambda t: f"dang:{t[:10]}")
_q("phthalide-cnid", T, "당귀 말고 ligustilide(phthalide)를 가진 산형과 생약은?", [
    ("천궁", True, "천궁 — ligustilide·cnidilide(phthalide)"),
    ("해방풍", False, "polyacetylene(falcarindiol)·furanocoumarin"),
    ("작약", False, "작약과 — paeoniflorin"),
    ("지모", False, "백합과 — mangiferin·timosaponin"),
    ("길경", False, "초롱꽃과 — platycodin(saponin)"),
], "phthalide(ligustilide) = 일당귀·중국당귀·천궁 / coumarin(decursin) = 참당귀")
latin_names(T, ["당귀", "일당귀", "중국당귀", "천궁", "해방풍"])

# ── 11번 황정 ──
group(Y, 11, "황정·옥죽 기원")
T = "11번 · 황정"
_q("okjuk", T, "Polygonatum odoratum(둥굴레)을 기원으로 하는 생약은?", [
    ("황정", False, "P. sibiricum·P. falcatum·P. kingianum"),
    ("옥죽", True, "둥굴레 P. odoratum — 황정이 아니라 옥죽"),
    ("천문동", False, "Asparagus cochinchinensis — 백합과"),
    ("맥문동", False, "Liriope·Ophiopogon — 백합과"),
    ("지모", False, "Anemarrhena asphodeloides — 백합과"),
], "황정 = P. sibiricum·P. falcatum·P. kingianum / 옥죽 = P. odoratum")
_q("hj-no", T, "약전 황정의 기원식물이 아닌 것은?", [
    ("Polygonatum sibiricum", False, "층층갈고리둥굴레 — 황정"),
    ("Polygonatum falcatum", False, "진황정 — 황정"),
    ("Polygonatum kingianum", False, "전황정 — 황정"),
    ("Polygonatum odoratum", True, "둥굴레 — 옥죽의 기원"),
], "황정 = P. sibiricum·P. falcatum·P. kingianum / 옥죽 = P. odoratum")
latin_names(T, ["황정", "맥문동", "천문동", "지모", "절패모"])

# ── 12번 진해거담 ──
group(Y, 12, "진해거담 생약")
T = "12번 · 진해거담"
fixed(T, [
    ("절패모", "peimine·peiminine으로 진해·거담", "절패모(백합과) — isosteroidal alkaloid peimine"),
    ("은시호", "진해·거담·해열(석죽과)", "은시호 — 석죽과"),
    ("아출", "건위·구어혈·통경(생강과)", "아출 — 생강과, 거담 아님"),
    ("황련", "세균성 설사 지사·고미건위", "황련 — berberine, 거담 아님"),
    ("세네가", "triterpene saponin 자극성 거담(원지과)", "세네가 — senegin, 3대 거담"),
], "효능이 '{}'인 생약은?", lambda a, t: "진해거담 = 절패모·은시호·길경·원지·세네가 / 아출 = 건위·구어혈 / 황련 = 지사",
   lambda t: f"use12:{t[:10]}")
latin_names(T, ["절패모", "은시호", "아출", "황련", "세네가"])

# ── 13번 과명 ──
group(Y, 13, "생약별 과명(라틴)")
T = "13번 · 과명"
fam_of_q(T, MEM["Ranunculaceae"] + MEM["Rubiaceae"] + MEM["Polygonaceae"] + MEM["Polygalaceae"],
         ["Ranunculaceae", "Rutaceae", "Rubiaceae", "Polygonaceae", "Polygalaceae"])
_q("rub-rut", T, "Rubiaceae와 Rutaceae의 한글 과명이 바르게 짝지어진 것은?", [
    ("Rubiaceae 꼭두서니과 / Rutaceae 운향과", True, "Rubia(꼭두서니) → Rubiaceae, Ruta(운향) → Rutaceae"),
    ("Rubiaceae 운향과 / Rutaceae 꼭두서니과", False, "거꾸로"),
    ("Rubiaceae 마디풀과 / Rutaceae 원지과", False, "마디풀과 = Polygonaceae, 원지과 = Polygalaceae"),
    ("Rubiaceae 미나리아재비과 / Rutaceae 운향과", False, "미나리아재비과 = Ranunculaceae"),
    ("Rubiaceae 꼭두서니과 / Rutaceae 원지과", False, "원지과 = Polygalaceae"),
], "Rubiaceae 꼭두서니(천초근·토근·파극천·커피두) / Polygonaceae 마디풀(대황·하수오) / Polygalaceae 원지(원지·세네가)")

# ── 14번 길초근 효능 ──
group(Y, 14, "효능 → 생약")
T = "14번 · 효능"
fixed(T, [
    ("길초근", "진정제", "kessylglycol diacetate·valerenic acid → 진정·항불안"),
    ("데리스근", "살충제", "rotenone → 살충(여로도 살충)"),
    ("용담", "고미건위제", "gentiopicroside(쓴맛) → 고미건위(겐티아나근·황련도)"),
    ("목향", "방향성 건위제", "정유(costunolide 등) → 방향성 건위(백출·창출·오약도). 쓴 sesquiterpene lactone도 있지만 교재 분류는 방향성 — 고미건위 아님"),
    ("당귀", "보혈제", "보혈 → 월경불순·빈혈(숙지황도)"),
], "{}로 쓰는 생약은?", lambda a, t: "진정 길초근 / 살충 데리스근 / 고미건위 용담 / 방향성 건위 목향 / 보혈 당귀",
   lambda t: f"use14:{t}")
_q("valerenic", T, "길초근의 진정 성분은?", [
    ("valerenic acid", True, "길초근 sesquiterpene — 진정·항불안(kessylglycol diacetate도)"),
    ("rotenone", False, "데리스근 — 살충"),
    ("gentiopicroside", False, "용담 — 쓴맛, 고미건위"),
    ("costunolide", False, "목향 sesquiterpene lactone — 방향성 건위"),
    ("ligustilide", False, "당귀·천궁 phthalide"),
], "길초근 = 마타리과, valerenic acid → 진정")
latin_names(T, ["길초근", "데리스근", "용담", "목향", "당귀"])

# ── 15번 부자 higenamine ──
group(Y, 15, "성분 → 생약")
T = "15번 · 성분"
fixed(T, [
    ("부자", "higenamine(강심, benzylisoquinoline)", "부자 — higenamine(β 작용약 유사), aconitine류(독성)"),
    ("자근", "acetylshikonin(naphthoquinone)", "자근 — shikonin류 색소"),
    ("백두옹", "deoxypodophyllotoxin(lignan)", "백두옹 — lignan(전호에도) ⓘ"),
    ("대산", "alliin(황 함유)", "대산(마늘) — alliin → allicin"),
    ("황금", "baicalein(flavone)", "황금 — baicalin·baicalein"),
], "{}을 가진 생약은?", lambda a, t: "부자 higenamine / 자근 shikonin / 대산 alliin / 황금 baicalein",
   lambda t: f"comp15:{t[:12]}")
_q("higen-cls", T, "부자 higenamine의 성분 계열과 작용이 맞는 것은?", [
    ("benzylisoquinoline — 강심(β 작용약 유사)", True, "부자의 강심 성분"),
    ("diterpenoid alkaloid — 강심", False, "aconitine류는 diterpenoid지만 독성·진통 성분"),
    ("protoberberine — 지사", False, "황련 berberine"),
    ("tropane — 부교감신경 차단", False, "가지과 atropine"),
    ("indole — 혈압강하", False, "인도사목 reserpine"),
], "부자: higenamine(benzylisoquinoline) = 강심 / aconitine류(diterpenoid) = 독성·진통")
latin_names(T, ["부자", "자근", "백두옹", "대산", "황금"])

# ── 16번 protoberberine ──
group(Y, 16, "protoberberine 함유 생약")
T = "16번 · protoberberine"
_q("hydr-comp", T, "Hydrastidis Rhizoma(히드라스티스근)의 성분이 아닌 것은?", [
    ("hydrastine", False, "히드라스티스근 대표 알칼로이드"),
    ("berberine", False, "히드라스티스근에도 있음(protoberberine)"),
    ("canadine", False, "히드라스티스근 protoberberine"),
    ("falcarindiol", True, "해방풍 polyacetylene — 히드라스티스근 아님"),
], "protoberberine = 황련·히드라스티스근(+칼룸바 palmatine)")
fixed(T, [
    ("히드라스티스근", "hydrastine·berberine·canadine", "미나리아재비과, 북아메리카"),
    ("해방풍", "falcarindiol(polyacetylene)", "산형과 — 알칼로이드 없음"),
    ("황련", "berberine·palmatine·coptisine", "미나리아재비과 — protoberberine"),
    ("개자", "sinigrin(glucosinolate)", "십자화과 — 황 화합물"),
    ("칼룸바", "palmatine·columbin", "방기과 — protoberberine, 아프리카(columbin은 칼룸바에만)"),
], "성분이 {}인 생약은?", lambda a, t: "protoberberine = 황련·히드라스티스근·칼룸바 / 해방풍 polyacetylene / 개자 glucosinolate",
   lambda t: f"comp16:{t[:12]}")
latin_names(T, ["히드라스티스근", "해방풍", "황련", "개자", "칼룸바"])

# ── 17번 Ordeal bean ──
group(Y, 17, "씨앗(Semen) 생약 5개")
T = "17번 · Semen"
latin_names(T, ["커피두", "차전자", "의이인", "카라발두", "육두구"])
fixed(T, [
    ("카라발두", "physostigmine", "카라발두(Ordeal bean, 시죄콩) — AChE 억제"),
    ("커피두", "caffeine", "커피두 — purine 알칼로이드, 각성"),
    ("의이인", "coixenolide", "의이인(율무) — 항암"),
    ("육두구", "myristicin", "육두구 — 약한 환각"),
    ("차전자", "aucubin·점액질", "차전자(질경이) — iridoid, 이뇨·완하"),
], "{}을 가진 생약은?", lambda a, t: "카라발두 physostigmine / 커피두 caffeine / 의이인 coixenolide / 육두구 myristicin / 차전자 aucubin",
   lambda t: f"comp17:{t}")
fam_of_q(T, ["카라발두", "커피두", "의이인", "육두구", "차전자"],
         ["Leguminosae", "Rubiaceae", "Gramineae", "Myristicaceae", "Plantaginaceae"])

# ── 18번 황련 성분 ──
group(Y, 18, "황련 알칼로이드")
T = "18번 · 황련"
_q("cop-no", T, "황련의 성분이 아닌 것은?", [
    ("berberine", False, "황련 대표 protoberberine"),
    ("palmatine", False, "황련 protoberberine(칼룸바에도)"),
    ("coptisine", False, "황련 protoberberine — 이름이 Coptis에서 옴"),
    ("hydrastine", True, "히드라스티스근의 알칼로이드"),
    ("magnoflorine", False, "황련에도 있는 aporphine ⓘ"),
], "황련 = berberine·palmatine·coptisine (모두 protoberberine)")
_q("cop-plant", T, "황련(Coptidis Rhizoma)의 기원식물 속(genus)은?", [
    ("Coptis", True, "Coptis japonica 등 — 미나리아재비과"),
    ("Hydrastis", False, "히드라스티스근"),
    ("Phellodendron", False, "황백(운향과) — berberine 있지만 황련 아님 ⓘ"),
    ("Scutellaria", False, "황금(꿀풀과)"),
    ("Jateorhiza", False, "칼룸바(방기과)"),
], "황련 = Coptis japonica 등(미나리아재비과), berberine")

# ── 19번 부인과 ──
group(Y, 19, "부인과 생약과 위령선")
T = "19번 · 부인과"
fixed(T, [
    ("현호색", "진통(월경통·위통) — tetrahydropalmatine", "현호색 — 양귀비과, isoquinoline alkaloid 진통"),
    ("천궁", "진경·활혈 — ligustilide(phthalide)", "천궁 — 산형과, 사물탕 구성"),
    ("향부자", "자궁 수축 억제·항염증 — α-cyperone", "향부자 — 사초과, 부인과 요약"),
    ("위령선", "거풍습·진통, 목에 걸린 물고기 가시", "위령선 — 부인과 아님"),
    ("당귀", "보혈(사물탕의 군약) — decursin", "당귀 — 산형과, 보혈"),
], "'{}'에 해당하는 생약은?", lambda a, t: "부인과 = 현호색(진통)·천궁(진경)·당귀(보혈)·향부자(α-cyperone) — 효능이 다 월경 쪽이라 성분으로 구별 / 위령선 = 거풍습·물고기 가시",
   lambda t: f"use19:{t[:8]}")
latin_names(T, ["현호색", "천궁", "당귀", "향부자", "위령선"])

# ── 20번 한자명 ──
group(Y, 20, "한자명")
T = "20번 · 한자명"
fixed(T, [
    ("내복자", "萊菔子", "萊菔子 — 무 씨"), ("견우자", "牽牛子", "牽牛子 — 나팔꽃 씨(소를 끌고 가 바꾼 약)"),
    ("욱리인", "郁李仁", "郁李仁 — 이스라지 씨"), ("맥문동", "麥門冬", "麥門冬"),
    ("오미자", "五味子", "五味子 ⓘ"),
], "한자명이 {}인 생약은?", lambda a, t: "萊菔子 내복자 / 牽牛子 견우자 / 郁李仁 욱리인 / 麥門冬 맥문동",
   lambda t: f"hanja:{t}")
latin_names(T, ["내복자", "견우자", "욱리인", "맥문동", "개자"])

# ── 21번 aconitine 순서 ──
group(Y, 21, "aconitine류 진통 세기")
T = "21번 · aconitine"
_q("acon-top", T, "부자 aconitine류 중 진통 작용이 가장 강한 것은?", [
    ("aconitine", False, "2등"), ("mesaconitine", True, "1등"), ("hypaconitine", False, "꼴찌"),
    ("aconine", False, "법제(가수분해)로 생긴 저독성 산물 — 진통 비교 대상 아님"),
    ("higenamine", False, "강심 성분(benzylisoquinoline)"),
], "진통 세기: mesaconitine > aconitine > hypaconitine (메 > 아 > 하이포)")
_q("acon-low", T, "부자 aconitine류 3가지 중 진통 작용이 가장 약한 것은?", [
    ("aconitine", False, "2등"), ("mesaconitine", False, "1등"), ("hypaconitine", True, "꼴찌"),
    ("benzoylaconine", False, "법제 중간 산물 ⓘ"), ("aconine", False, "법제 최종 저독성 산물"),
], "진통 세기: mesaconitine > aconitine > hypaconitine (메 > 아 > 하이포)")

# ── 22번 건강·생강 ──
group(Y, 22, "생강 vs 건강")
T = "22번 · 생강·건강"
_q("ging-ok", T, "생강·건강의 설명으로 옳은 것은?", [
    ("건강이 생강보다 발한 효과가 크다", False, "반대 — 발한은 생강 > 건강"),
    ("말리면 shogaol이 줄고 gingerol이 늘어난다", False, "반대 — 말리면 gingerol → shogaol"),
    ("6-gingerol은 구토를 억제해 멀미·임신 구토에 쓴다", True, "담즙 분비↑·구토 억제"),
    ("생강과 건강은 라틴 생약명이 같다", False, "생강 Zingiberis Rhizoma Recens / 건강 Zingiberis Rhizoma"),
    ("gingerol은 혈압을 지속적으로 크게 올린다", False, "일과성 혈압강하"),
], "발한 생강 > 건강 / 건조 → gingerol → shogaol / 6-gingerol 구토 억제")
_q("ging-dir", T, "생강을 건조해 건강을 만들 때 늘어나는 매운맛 성분은?", [
    ("gingerol", False, "신선한 생강에 많음 → 건조하면 탈수되어 줄어듦"),
    ("shogaol", True, "gingerol이 탈수되어 생김 → 건강에 많음"),
    ("zingiberene", False, "정유(향) 성분"),
    ("curcumin", False, "울금·강황 색소"),
    ("capsaicin", False, "고추 ⓘ"),
], "발한 생강 > 건강 / 건조 → gingerol → shogaol / 6-gingerol 구토 억제")
latin_names(T, ["생강", "건강", "아출", "현호색", "향부자"])

# ── 23번 인도사목 ──
group(Y, 23, "인도사목 reserpine")
T = "23번 · reserpine"
_q("reser-mech", T, "reserpine이 혈압을 내리는 원리는?", [
    ("catecholamine 고갈", True, "신경 말단 저장 소포의 catecholamine을 비움"),
    ("AChE 억제", False, "카라발두 physostigmine"),
    ("부교감신경 차단", False, "가지과 atropine·scopolamine"),
    ("β 수용체 자극", False, "부자 higenamine(강심)"),
    ("Na⁺-K⁺ ATPase 억제", False, "강심배당체(디기탈리스·스트로판투스)"),
], "인도사목 reserpine(indole) → catecholamine 고갈 → 혈압강하")
fixed(T, [
    ("인도사목", "reserpine (indole)", "협죽도과 — 혈압강하"),
    ("벨라돈나근", "atropine (tropane)", "가지과 — 부교감 차단"),
    ("커피두", "caffeine (purine)", "꼭두서니과 — 각성"),
    ("호미카", "strychnine (indole)", "마전과 — 경련"),
    ("카라발두", "physostigmine (indole)", "콩과 — AChE 억제"),
], "{}을 가진 생약은?", lambda a, t: "reserpine 인도사목 / atropine 벨라돈나 / caffeine 커피두 / strychnine 호미카 / physostigmine 카라발두",
   lambda t: f"comp23:{t[:10]}")
fam_of_q(T, ["인도사목", "벨라돈나근", "호미카"], ["Apocynaceae", "Solanaceae", "Loganiaceae", "Rubiaceae", "Leguminosae"])

# ── 24번 카라발두 ──
group(Y, 24, "카라발두 physostigmine")
T = "24번 · 카라발두"
_q("physo-mech", T, "카라발두 physostigmine의 작용 기전은?", [
    ("AChE 억제 → ACh 증가", True, "→ 동공 수축(녹내장)·근력 개선(근무력증)·장운동(장마비)"),
    ("무스카린 수용체 차단", False, "atropine — 반대 작용"),
    ("catecholamine 고갈", False, "reserpine"),
    ("Na⁺ 채널 활성화 유지", False, "aconitine(부자 독성)"),
    ("glycine 수용체 차단", False, "strychnine(호미카) — 경련"),
], "physostigmine = AChE 억제 → 녹내장·근무력증·수술 후 장마비 (뇌졸중 ✗)")
_q("physo-no", T, "카라발두의 적응증이 아닌 것은?", [
    ("초기 녹내장", False, "동공 수축 → 안압 저하"),
    ("근무력증", False, "ACh↑ → 근력 개선"),
    ("수술 후 장마비", False, "장운동 촉진"),
    ("뇌졸중", True, "적응증 아님(족보 함정)"),
], "physostigmine = AChE 억제 → 녹내장·근무력증·수술 후 장마비 (뇌졸중 ✗)")


# ── 25번 부자 법제 ──  (보기 역문제: 보기마다 그 보기가 정답인 문항. 다른 보기 이름 대신 그 보기가 '하는 일'로 묻는다)
group(Y, 25, "부자 성분과 법제")
T = "25번 · 부자 법제"
fixed(T, [
    ("aconitine", "부자의 법제 전 맹독 diterpenoid 알칼로이드 중 진통 세기 2등인 것", "법제 전 원래 성분, 진통 mesa > aconitine > hypa"),
    ("mesaconitine", "부자의 법제 전 맹독 알칼로이드 중 진통이 가장 센 것", "진통 1등(메 > 아 > 하이포)"),
    ("higenamine", "부자에서 강심 작용을 하는 benzylisoquinoline", "β 작용약 유사 — 법제 산물 아님"),
    ("synephrine", "지실·진피의 교감신경 흥분 amine ⓘ", "부자 성분 아님"),
    ("aconine", "부자를 법제할 때 aconitine이 두 번 가수분해되어(벤조일·아세틸 제거) 생기는 저독성 물질", "독성 약 1/2000"),
], "{}은?", lambda a, t: "aconitine →(법제) benzoylaconine → aconine(저독) / higenamine = 강심",
   lambda t: f"r25:{t[:10]}")

# ── 26번 토근 산지 ──
group(Y, 26, "산지")
T = "26번 · 산지"
fixed(T, [
    ("브라질", "토근(Rio 토근)", "Matto Grosso 주"),
    ("일본", "일당귀", "참당귀 = 한국, 중국당귀 = 중국"),
    ("중국", "대황(사천·청해 고지)", "중국 = 대황·삼칠·중국당귀"),
    ("유럽", "겐티아나근", "겐티아나근·벨라돈나근 = 유럽"),
    ("북아메리카", "세네가", "세네가·히드라스티스근 = 북아메리카"),
], "{}의 주산지는?", lambda a, t: "토근 브라질 / 일당귀 일본 / 대황 중국 / 겐티아나 유럽 / 세네가·히드라스티스 북미",
   lambda t: f"region:{t.split('(')[0]}")

# ── 27번 파두 ──
group(Y, 27, "파두 phorbol ester와 보기 성분")
T = "27번 · 파두"
fixed(T, [
    ("Crocin", "사프란·치자의 노란 carotenoid 색소 ⓘ", "파두와 무관"),
    ("Phorbol ester", "파두의 tigliane 에스터로 강력한 발암 촉진제(TPA)", "파두 = 대극과, 강한 사하·발암 촉진"),
    ("Emodin", "대황·하수오·결명자에 공통으로 있는 유리형 anthraquinone", "사하 계열"),
    ("Sennoside A", "장내세균에 의해 rhein anthrone으로 바뀌어 사하 작용하는 대황 배당체", "dianthrone 배당체"),
    ("Berberine", "황련·히드라스티스근의 노란 지사 알칼로이드", "항균·정장지사"),
], "{}은?", lambda a, t: "파두 phorbol ester(발암 촉진) / 대황 sennoside → rhein anthrone / emodin anthraquinone",
   lambda t: f"r27:{t[:10]}")
fam_of_q(T, ["파두", "대극"], ["Euphorbiaceae", "Rubiaceae", "Leguminosae", "Rosaceae", "Polygonaceae"])
latin_names(T, ["파두", "대황", "하수오", "결명자", "황련"])

# ── 28번 승마 chromone ──
group(Y, 28, "알칼로이드·chromone 계열")
T = "28번 · 성분 계열"
fixed(T, [
    ("benzylisoquinoline alk.", "부자 higenamine·연자육 armepavine", "강심(higenamine)"),
    ("chromone", "방풍의 cimifugin·5-O-methylvisamminoside", "승마·방풍 = chromone"),
    ("phenanthrene alk.", "방기 sinomenine(morphinan 골격)", "방기 — 소염·진통(관절수종)"),
    ("protoberberine alk.", "황련·히드라스티스근·칼룸바의 berberine·palmatine", "지사·항균"),
    ("β-carboline alk.", "indole 고리에 pyridine 고리가 붙은 알칼로이드(harmine 등) ⓘ", "범위 생약과 무관"),
], "{}의 성분 계열은?", lambda a, t: "chromone = 승마·방풍 / protoberberine = 황련계 / benzylisoquinoline = higenamine / phenanthrene = sinomenine",
   lambda t: f"r28:{t[:10]}")
fam_of_q(T, ["승마", "방풍", "방기"], ["Ranunculaceae", "Umbelliferae", "Menispermaceae", "Nymphaeaceae", "Rubiaceae"])

# ── 29번 천마 gastrodin ──
group(Y, 29, "성분 계열(배당체·사포닌 등)")
T = "29번 · 성분 계열"
fixed(T, [
    ("Saponin", "길경 platycodin D·감초 glycyrrhizin", "길경 거담·감초 감미 — 둘 다 triterpene saponin"),
    ("Tannin", "지유의 수렴·지혈 성분 sanguiin H-6", "ellagitannin"),
    ("Lignan", "아마인 secoisolariciresinol·전호·백두옹 deoxypodophyllotoxin 계열", "lignan(아마인은 podophyllotoxin이 아니라 secoisolariciresinol)"),
    ("Phenolic Glycoside", "천마의 gastrodin(4-hydroxybenzyl alcohol 배당체)", "천마 = 난초과, 진경·진정"),
    ("Alkaloid", "현호색 corydaline·황련 berberine", "질소 염기"),
], "{}의 성분 계열은?", lambda a, t: "천마 gastrodin = phenol 배당체 / 지유 sanguiin = tannin / 길경·지모 = saponin",
   lambda t: f"r29:{t[:10]}")

# ── 30번 숙지황 지표 ──
group(Y, 30, "지황 성분")
T = "30번 · 지황"
fixed(T, [
    ("mannitol", "지황에 있는 당알코올(지표 아님)", "당알코올"),
    ("rehmannioside A, D", "지황의 iridoid 배당체 중 이름이 Rehmannia에서 온 것", "iridoid 배당체 — 지표 아님"),
    ("catalpol", "생지황에 많고 찌면 줄어드는 대표 iridoid", "생지황 쪽 대표"),
    ("stachyose", "생지황에 가장 많은 당(4당류)", "찌면 분해되어 줄어듦"),
    ("5-HMF", "숙지황의 지표성분(0.1% 이상)", "찔 때 당이 분해되어 생김"),
], "{}은?", lambda a, t: "지황 → 찌고 말림 → stachyose·catalpol ↓, 5-HMF ↑(숙지황 지표 0.1%)",
   lambda t: f"r30:{t[:10]}")

# ── 31번 의이인 ──
group(Y, 31, "의이인과 배당체")
T = "31번 · 의이인"
fixed(T, [
    ("Coix", "율무(의이인 기원식물)의 속명", "Coix lacryma-jobi — 성분 이름 아님"),
    ("Coixenolide", "의이인의 항암 지방산 ester", "의이인 = 벼과"),
    ("Amygdalin", "행인·도인·고편도의 청산배당체", "가수분해 → HCN"),
    ("Ouabain", "스트로판투스의 강심배당체", "Na⁺-K⁺ ATPase 억제"),
], "{}은?", lambda a, t: "의이인 coixenolide(항암) / 행인 amygdalin(청산) / 스트로판투스 ouabain(강심)",
   lambda t: f"r31:{t[:10]}")
latin_names(T, ["의이인", "행인", "도인", "스트로판투스", "아마인"])

# ── 32번 현호색 ──
group(Y, 32, "현호색 알칼로이드")
T = "32번 · 현호색"
fixed(T, [
    ("현호색", "corydaline·protopine", "양귀비과 — 진통(월경통)"),
    ("황련", "berberine·coptisine", "미나리아재비과 — 지사"),
    ("칼룸바", "columbin·columbamine(고미건위)", "방기과 — columbin은 칼룸바에만(palmatine은 황련에도 있음)"),
    ("방기", "sinomenine(phenanthrene)", "방기과 — 관절 소염진통"),
    ("부자", "aconitine·higenamine", "미나리아재비과"),
], "{}을 가진 생약은?", lambda a, t: "현호색 = corydaline·tetrahydropalmatine(진통) / 황련 berberine / 칼룸바 columbin(고미건위)",
   lambda t: f"r32:{t[:10]}")
_q("thp", T, "현호색 tetrahydropalmatine의 주된 작용은?", [
    ("진통·진정", True, "현호색 = 월경통·위통 진통"), ("사하", False, "대황·파두"),
    ("강심", False, "부자 higenamine"), ("구충", False, "빈랑자·비자"), ("발한", False, "생강·마황 ⓘ"),
], "현호색 = corydaline·tetrahydropalmatine → 진통·진정")

# ── 33번 육두구 ──
group(Y, 33, "육두구 성분과 향 성분")
T = "33번 · 육두구"
fixed(T, [
    ("myristicin", "육두구에서 체내 MMDA류 amine으로 바뀌어 약한 환각을 내는 성분", "환각"),
    ("eugenol", "육두구의 구풍·건위·항염증 성분", "환각 아님"),
    ("isoeugenol", "육두구의 구풍·건위·항염증 성분과 이성질체 관계인 향료 성분 ⓘ", "eugenol의 이성질체"),
    ("linalool", "라벤더 등에 있는 monoterpene 알코올 ⓘ", "향 성분"),
    ("borneol", "용뇌의 monoterpene 알코올로, 길초근 bornyl ester의 알코올 부분", "길초근과 연결"),
], "{}은?", lambda a, t: "육두구: myristicin(환각) / eugenol(구풍·건위·항염증)",
   lambda t: f"r33:{t[:10]}")

# ── 34번 향부자 약리 ──
group(Y, 34, "생약별 약리")
T = "34번 · 약리"
fixed(T, [
    ("자궁수축 억제작용", "향부자", "향부자 — 자궁 이완·위통 경감·항염·항말라리아"),
    ("교감신경 억제작용", "인도사목", "reserpine — catecholamine 고갈"),
    ("부교감신경 흥분작용", "카라발두", "physostigmine — AChE 억제"),
    ("강심작용", "부자", "higenamine"),
    ("사하작용", "대황", "sennoside"),
], "{}의 약리작용으로 옳은 것은?", lambda a, t: "향부자 = 자궁수축 억제·위통/복통 경감·항염·항말라리아 (교감신경 억제 ✗)",
   lambda t: f"r34:{t}")
latin_names(T, ["향부자", "인도사목", "카라발두", "부자", "대황"])

# ── 35번 linamarin ──
group(Y, 35, "배당체 계열")
T = "35번 · 배당체"
fixed(T, [
    ("시아노배당체(청산배당체)", "행인의 amygdalin", "가수분해 → HCN(아마인 linamarin도)"),
    ("안트라퀴논 배당체", "대황의 sennoside·결명자의 배당체", "사하"),
    ("이리도이드 배당체", "차전자 aucubin·지황 catalpol", "iridoid"),
    ("플라보노이드", "황금 baicalin", "flavone"),
    ("스테로이드 사포닌", "지모 timosaponin·맥문동 ophiopogonin", "steroidal saponin"),
], "{}의 화학적 계열은?", lambda a, t: "청산배당체 = 행인·도인·고편도·아마인(linamarin) / iridoid = 지황·차전자·현삼",
   lambda t: f"r35:{t[:10]}")

# ── 36번 tropane ──
group(Y, 36, "가지과 tropane과 카라발두")
T = "36번 · tropane"
latin_names(T, ["다투라엽", "벨라돈나근", "스코폴리아근", "히요스엽", "카라발두"])
_q("physo-anti", T, "tropane 생약과 반대로 부교감신경을 흥분시키는 생약은?", [
    ("Daturae Folium", False, "다투라엽 — tropane, 부교감 차단"),
    ("Belladonnae Radix", False, "벨라돈나근 — tropane, 부교감 차단"),
    ("Scopoliae Rhizoma", False, "스코폴리아근 — tropane, 부교감 차단"),
    ("Hyoscyami Folium", False, "히요스엽 — tropane, 부교감 차단 ⓘ"),
    ("Physostigmatis Semen", True, "카라발두 physostigmine — AChE 억제 → 부교감 흥분"),
], "tropane(가지과: 다투라·벨라돈나·스코폴리아·히요스) = 부교감 차단·진경 / 카라발두 = 부교감 흥분")
not_rev(T, "tropane 알칼로이드를 가져 부교감신경 차단·진경제로 쓰는 생약", ["다투라엽", "벨라돈나근", "스코폴리아근", "히요스엽"],
        ["카라발두", "인도사목", "호미카", "토근", "커피두"],
        "tropane(가지과: 다투라·벨라돈나·스코폴리아·히요스) = 부교감 차단·진경 / 카라발두 = 부교감 흥분", latin=True,
        why={"다투라엽": "독말풀 잎 — hyoscyamine·scopolamine", "벨라돈나근": "hyoscyamine·atropine",
             "스코폴리아근": "미치광이풀 — hyoscyamine·scopolamine", "히요스엽": "사리풀 잎 — tropane ⓘ",
             "카라발두": "physostigmine — 부교감 흥분(반대)", "인도사목": "reserpine — 혈압강하",
             "호미카": "strychnine — 경련", "토근": "emetine — 최토·거담", "커피두": "caffeine — 각성"})
fam_members(T, "Solanaceae", ["다투라엽", "벨라돈나근", "스코폴리아근"], [d for d in D] ,
            "가지과(Solanaceae) = 다투라엽·벨라돈나근·스코폴리아근 → tropane(부교감 차단)")

# ── 37번 지유 tannin ──
group(Y, 37, "지유 성분")
T = "37번 · 지유"
fixed(T, [
    ("tannin", "지유에서 수렴·지혈을 맡는 sanguiin H-6", "ellagitannin"),
    ("triterpene", "지유의 ziyuglycoside", "triterpene saponin"),
    ("alkaloid", "현호색 corydaline", "지유에는 없음"),
    ("lignan", "전호·백두옹의 deoxypodophyllotoxin", "지유에는 없음"),
    ("coumarin", "참당귀의 decursin", "지유에는 없음"),
], "{}의 성분 계열은?", lambda a, t: "지유 = sanguiin H-6(tannin, 수렴·지혈) + ziyuglycoside(triterpene saponin)",
   lambda t: f"r37:{t[:10]}")
latin_names(T, ["지유", "현호색", "전호", "당귀", "작약"])

# ── 38번 천골 ──
group(Y, 38, "뿌리줄기 생약 5개")
T = "38번 · Rhizoma"
latin_names(T, ["천골", "천문동", "천마", "천남성", "택사"])
fam_of_q(T, ["천골", "천문동", "천마", "천남성", "택사"],
         ["Nymphaeaceae", "Liliaceae", "Orchidaceae", "Araceae", "Alismataceae"])

# ── 39번 산조인 과명 ──
group(Y, 39, "생약별 과명(라틴) 2")
T = "39번 · 과명"
fam_of_q(T, MEM["Rhamnaceae"] + MEM["Rosaceae"] + MEM["Leguminosae"] + MEM["Cucurbitaceae"],
         ["Rhamnaceae", "Rosaceae", "Leguminosae", "Ranunculaceae", "Cucurbitaceae"])

# ── 40번 매독 ──
group(Y, 40, "적응증 → 생약 2")
T = "40번 · 적응증"
fixed(T, [
    ("토복령", "매독·수은 중독(해독·이뇨)", "청미래덩굴 — 백합과"),
    ("지황", "청열·양혈", "현삼과"),
    ("울금", "이담 → 황달·담석", "생강과 — curcumin"),
    ("위령선", "목에 걸린 물고기 가시", "미나리아재비과 — 거풍습"),
], "{}에 쓰는 생약은?", lambda a, t: "토복령 매독 / 울금 담석·황달 / 위령선 물고기 가시 / 지황 청열",
   lambda t: f"r40:{t[:6]}")
latin_names(T, ["토복령", "지황", "울금", "위령선", "아출"])

# ── 41번 대풍자 ──
group(Y, 41, "대풍자")
T = "41번 · 대풍자"
fixed(T, [
    ("대풍자", "hydnocarpic·chaulmoogric acid", "cyclopentenyl 지방산 → 한센병"),
    ("육두구", "myristicin", "환각"),
    ("빈랑자", "arecoline", "구충·부교감 흥분"),
    ("의이인", "coixenolide", "항암"),
    ("아마인", "linamarin", "청산배당체"),
], "{}을 가진 생약은?", lambda a, t: "대풍자 = cyclopentenyl 지방산(hydnocarpic·chaulmoogric·gorlic) → 한센병",
   lambda t: f"r41:{t[:10]}")

# ── 42~43번 백출·창출 ──
group(Y, "42~43", "기원식물 학명")
T = "42~43번 · 기원식물"
fixed(T, [
    ("반하", "Pinellia ternata", "천남성과"),
    ("대산", "Allium sativum", "백합과(마늘)"),
    ("황금", "Scutellaria baicalensis", "꿀풀과"),
    ("백출", "Atractylodes japonica", "국화과(삽주) — A. macrocephala도 백출"),
    ("여로", "Veratrum nigrum", "백합과 — 살충"),
], "기원식물이 {}인 생약은?", lambda a, t: "백출 = A. japonica·A. macrocephala / 창출 = A. lancea·A. chinensis",
   lambda t: f"plant:{t}")
_q("chang", T, "창출(Atractylodis Rhizoma)의 기원식물 2개로 옳은 것은?", [
    ("A. lancea · A. chinensis", True, "모창출 · 북창출"),
    ("A. japonica · A. macrocephala", False, "둘 다 백출"),
    ("A. lancea · A. japonica", False, "A. japonica는 백출(삽주)"),
    ("A. chinensis · A. macrocephala", False, "A. macrocephala는 백출"),
    ("A. japonica · A. chinensis", False, "A. japonica는 백출(삽주)"),
], "백출 = A. japonica·A. macrocephala / 창출 = A. lancea·A. chinensis")

# ── 44번 향부자 성분 ──
group(Y, 44, "성분 → 생약 3")
T = "44번 · 성분"
fixed(T, [
    ("방풍", "chromone(cimifugin 등)", "산형과"),
    ("해방풍", "polyacetylene(falcarindiol)", "산형과(갯방풍)"),
    ("향부자", "sesquiterpenoid cyperene·α-cyperone", "사초과 — 항말라리아·부인과"),
    ("현호색", "isoquinoline 알칼로이드 corydaline", "양귀비과"),
    ("히드라스티스근", "hydrastine", "미나리아재비과"),
], "{}을 가진 생약은?", lambda a, t: "방풍 chromone / 해방풍 polyacetylene / 향부자 cyperone / 현호색 corydaline",
   lambda t: f"r44:{t[:10]}")
latin_names(T, ["방풍", "해방풍", "향부자", "현호색", "히드라스티스근"])

# ── 45번 보골지 ──
group(Y, 45, "생리활성 → 생약")
T = "45번 · 생리활성"
fixed(T, [
    ("진해거담", "길경", "platycodin"),
    ("부교감신경 흥분작용", "빈랑자", "arecoline(카라발두도)"),
    ("멜라닌 생성 촉진", "보골지", "psoralen 광감작 → 백반증"),
    ("신미성 건위제", "건강", "gingerol·shogaol"),
    ("항말라리아 작용", "향부자", "α-cyperone"),
], "{}의 생리활성은?", lambda a, t: "보골지 psoralen = 멜라닌 생성 촉진(백반증) / 빈랑자 = 부교감 흥분 / 건강 = 신미성 건위",
   lambda t: f"r45:{t}")
latin_names(T, ["길경", "빈랑자", "보골지", "건강", "향부자"])

# ── 46번 자근 ──
group(Y, 46, "자근 성분")
T = "46번 · 자근"
fixed(T, [
    ("shikonin", "자근의 naphthoquinone으로 항진균·육아 형성 촉진", "acetylshikonin도"),
    ("lithospermic acid", "자근의 phenol성 산 성분(이름이 Lithospermum에서 옴)", "정답 성분 아님"),
    ("lithosperman A", "자근의 glycan으로 혈당강하", "다당"),
    ("emodin", "대황·하수오의 사하 anthraquinone", "자근 아님"),
    ("ligustilide", "천궁·일당귀의 phthalide(진경)", "자근 아님"),
], "{}은?", lambda a, t: "자근 = shikonin(항진균·육아) / lithosperman A(혈당강하)",
   lambda t: f"r46:{t[:10]}")

# ── 47번 세신 ──
group(Y, 47, "독성·금기 성분")
T = "47번 · 독성"
fixed(T, [
    ("aristolochic acid", "세신 지상부에서 신장독성을 일으키는 것(지상부 10% 이상 금지)", "쥐방울덩굴과"),
    ("higenamine", "부자의 강심 성분이면서 세신에도 있는 것", "benzylisoquinoline"),
    ("aconitine", "부자의 맹독 성분으로 부정맥·사망 원인", "법제로 aconine"),
    ("trichosanthin", "괄루근의 단백질로 유산 위험(임부 금기)", "박과"),
], "{}은?", lambda a, t: "세신 aristolochic acid(신장독) / 괄루근 trichosanthin(임부 금기) / 부자 aconitine(부정맥)",
   lambda t: f"r47:{t[:10]}")
latin_names(T, ["세신", "부자", "괄루근", "자근", "방기"])

# ── 48번 구충 ──
group(Y, 48, "구충·살충 생약")
T = "48번 · 구충"
fixed(T, [
    ("대풍자", "한센병·살충", "chaulmoogric acid"),
    ("비자", "촌충 구제", "주목과"),
    ("빈랑자", "조충 구제(arecoline)", "야자과"),
    ("여로", "살충(veratramine)", "백합과"),
    ("백자인", "진정·완하(구충 아님)", "측백나무과"),
], "{}에 쓰는 생약은?", lambda a, t: "구충·살충 = 대풍자·비자·빈랑자·여로·고삼·데리스근·백부근 / 백자인 = 진정·완하",
   lambda t: f"r48:{t[:6]}")
latin_names(T, ["대풍자", "비자", "빈랑자", "여로", "백자인"])


# ── 49번 산조인 ──
group(Y, 49, "산조인 성분")
T = "49번 · 산조인"
fixed(T, [
    ("Flavonoid", "산조인의 swertisin·spinosin(진정)", "C-배당체 flavone"),
    ("Lignan", "아마인 secoisolariciresinol·전호 deoxypodophyllotoxin류", "산조인 대표 성분 아님"),
    ("Triterpene", "산조인의 jujuboside(dammarane saponin)", "saponin"),
    ("Cyclopeptide alkaloid", "산조인의 sanjoinine A", "펩타이드 고리 알칼로이드"),
    ("청산배당체", "행인 amygdalin·아마인 linamarin", "가수분해 → HCN"),
], "{}의 성분군은?", lambda a, t: "산조인(갈매나무과) = sanjoinine(cyclopeptide alk.)·jujuboside(triterpene)·spinosin(flavonoid) → 진정·안면",
   lambda t: f"r49:{t[:10]}")

# ── 50번 천남성 ──
group(Y, 50, "적응증 → 생약 3")
T = "50번 · 적응증"
fixed(T, [
    ("천남성", "중풍·소아경기", "천남성과"),
    ("파극천", "각기·양위(강장)", "꼭두서니과"),
    ("토복령", "매독", "백합과"),
    ("길초근", "불면·불안(진정)", "마타리과"),
    ("대풍자", "한센병", "이나무과"),
], "{}에 쓰는 생약은?", lambda a, t: "천남성 = 진경·거담 → 중풍·소아경기 (갑상선종·각기 ✗)",
   lambda t: f"r50:{t[:6]}")
latin_names(T, ["천남성", "반하", "파극천", "토복령", "대풍자"])

# ── 51번 갈화 ──
group(Y, 51, "갈근 vs 갈화")
T = "51번 · 갈화"
fixed(T, [
    ("갈화", "숙취 해소(술독 푸는 처방)", "칡의 꽃 — tectorigenin"),
    ("갈근", "발한·해열(감기 초기 처방의 군약)", "칡의 뿌리 — puerarin"),
    ("황기", "지한·강장·이뇨", "콩과"),
    ("당삼", "비위허약·식욕부진", "초롱꽃과"),
    ("위령선", "목에 걸린 물고기 가시", "미나리아재비과"),
], "{}에 쓰는 생약은?", lambda a, t: "칡: 꽃 = 갈화(숙취) / 뿌리 = 갈근(발한·해열)",
   lambda t: f"r51:{t[:6]}")
latin_names(T, ["갈화", "갈근", "황기", "당삼", "감초"])

# ── 52번 당삼 ──
group(Y, 52, "강장 생약 구별")
T = "52번 · 강장"
fixed(T, [
    ("작약", "수렴·진경·진통", "작약과 — paeoniflorin"),
    ("황기", "강장·지한·이뇨, 보중익기탕", "콩과"),
    ("당삼", "비위허약 → 식욕부진·설사·사지무력", "초롱꽃과(만삼)"),
    ("토사자", "자양강장(씨)", "메꽃과"),
    ("파극천", "강장 → 양위·각기", "꼭두서니과"),
], "효능이 '{}'인 생약은?", lambda a, t: "당삼 = 비위허약(식욕부진·설사·사지무력) / 황기 = 지한·강장 / 작약 = 진경",
   lambda t: f"r52:{t[:6]}")

# ── 53번 개자 라틴명 ──  (1번에서 이미 다룸 → 남는 것만)
group(Y, 53, "Semen 라틴명")
T = "53번 · 라틴명"
latin_names(T, ["개자", "내복자", "정력자", "결명자", "차전자"])

# ── 54번 대산 ──
group(Y, 54, "대산 vs 생강 성분")
T = "54번 · 대산"
fixed(T, [
    ("allicin", "마늘을 자르면 생기는 자극성 냄새 성분", "alliin → alliinase → allicin"),
    ("alliin", "마늘의 냄새 없는 황 함유 전구체", "효소로 allicin이 됨"),
    ("zingiberene", "생강 정유(향) 성분", "sesquiterpene"),
    ("gingerol", "신선한 생강의 매운맛 성분", "건조 → shogaol"),
    ("shogaol", "건강(말린 생강)에 많은 매운맛 성분", "gingerol 탈수"),
], "{}은?", lambda a, t: "대산: alliin(무취) → allicin(자극 냄새) / 생강: gingerol → shogaol, zingiberene(정유)",
   lambda t: f"r54:{t[:10]}")

# ── 55번 감초 ──
group(Y, 55, "감초 성분")
T = "55번 · 감초"
fixed(T, [
    ("Glycyrrhizin", "감미·부신피질호르몬 유사 → 과량 시 가성 알도스테론증", "triterpene 배당체 → aglycone glycyrrhetinic acid"),
    ("Liquiritin", "감초의 flavanone 배당체(감미 아님)", "flavonoid"),
    ("Isoliquiritigenin", "감초의 chalcone(진경)", "flavonoid"),
    ("Glabridin", "감초의 isoflavan", "flavonoid"),
    ("Formononetin", "감초·갈근·황기에 공통인 isoflavone", "콩과 공통"),
], "{}은?", lambda a, t: "감초 glycyrrhizin = 감미 + 가성 알도스테론증(부종·고혈압), 가수분해 → glycyrrhetinic acid",
   lambda t: f"r55:{t[:10]}")

# ── 56번 phthalide ──
group(Y, 56, "phthalide vs coumarin")
T = "56번 · phthalide"
fixed(T, [
    ("decursin", "참당귀의 pyranocoumarin", "coumarin"),
    ("cnidilide", "천궁의 phthalide(이름이 Cnidium에서 옴)", "phthalide"),
    ("psoralen", "보골지·백지의 furanocoumarin(광감작)", "coumarin"),
    ("ligustilide", "천궁·일당귀·중국당귀 공통 phthalide", "phthalide"),
    ("falcarindiol", "해방풍의 polyacetylene", "polyacetylene"),
], "{}은?", lambda a, t: "phthalide = ligustilide·cnidilide(천궁·일당귀) / coumarin = decursin(참당귀)·psoralen(보골지)",
   lambda t: f"r56:{t[:10]}")

# ── 57번 법제 ──
group(Y, 57, "법제 방법")
T = "57번 · 법제"
fixed(T, [
    ("부자", "소금물에 장시간 담가 법제", "aconitine → aconine"),
    ("반하", "석회수에 담갔다 햇빛에 말림·생강 법제", "독성(아린 맛) 제거"),
    ("오두", "감초·검은콩과 함께 5시간 이상 끓임", "모근"),
    ("천궁", "끓는 물에 데침", "산형과"),
    ("숙지황", "지황을 술과 함께 찌고 말리기를 반복", "5-HMF 생성"),
], "{}로 법제하는 것은?", lambda a, t: "반하 = 석회수·생강 / 부자 = 소금 / 오두 = 감초 + 검은콩 / 지황 → 찜 → 숙지황",
   lambda t: f"r57:{t[:8]}")

# ── 58~65번 확인시험 ──
group(Y, "58~65", "확인시험")
T = "58~65번 · 확인시험"
TESTS = ["Liebermann-Burchard 반응", "Vitali 반응", "Bornträger 반응", "FeCl₃ 정색반응", "Snelling 반응"]
TW = {"Liebermann-Burchard 반응": "steroid·triterpene 검출 — 산약·지모·맥문동·독활·길경·원지·택사·현삼",
      "Vitali 반응": "tropane 검출 — 스코폴리아근·벨라돈나근·다투라엽",
      "Bornträger 반응": "anthraquinone 검출(알칼리 → 적색) — 대황·하수오",
      "FeCl₃ 정색반응": "phenol·tannin 검출(청자색) — 작약·지유",
      "Snelling 반응": "emetine 검출(표백분 → 적색) — 토근"}
order = [("벨라돈나근", "Vitali 반응"), ("다투라엽", "Vitali 반응"), ("작약", "FeCl₃ 정색반응"), ("지유", "FeCl₃ 정색반응"),
         ("길경", "Liebermann-Burchard 반응"), ("원지", "Liebermann-Burchard 반응"), ("택사", "Liebermann-Burchard 반응"),
         ("현삼", "Liebermann-Burchard 반응"), ("하수오", "Bornträger 반응"), ("토근", "Snelling 반응")]
rng.shuffle(order)
for d, a in order:
    _q(f"test:{d}", T, f"{LAT[d]}({d})의 확인시험법은?", [(t, t == a, TW[t]) for t in TESTS],
       "LB = saponin·sterol / Vitali = tropane / Bornträger = anthraquinone / FeCl₃ = phenol·tannin / Snelling = emetine")
fixed(T, [
    ("Liebermann-Burchard 반응", "steroid·triterpene(saponin·sterol)", "산약·지모·맥문동·독활"),
    ("Vitali 반응", "tropane 알칼로이드(tropic acid 부분)", "가지과"),
    ("Bornträger 반응", "anthraquinone(알칼리 → 적색)", "대황·하수오"),
    ("FeCl₃ 정색반응", "phenol·tannin(청자색)", "작약·지유"),
    ("Snelling 반응", "emetine(표백분 → 적색)", "토근"),
], "{}을 검출하는 반응은?", lambda a, t: "LB = saponin·sterol / Vitali = tropane / Bornträger = anthraquinone / FeCl₃ = phenol·tannin / Snelling = emetine",
   lambda t: f"testcls:{t[:10]}")

# ── 66번 한센병 ──
group(Y, 66, "Semen 생약 효능")
T = "66번 · Semen"
latin_names(T, ["백편두", "견우자", "대풍자", "호미카", "토사자"])
fixed(T, [
    ("Dolichos Semen", "식중독 해독", "백편두(콩과)"),
    ("Pharbitidis Semen", "준하(강한 사하)", "견우자(메꽃과) — pharbitin"),
    ("Hydnocarpi Semen", "한센병", "대풍자(이나무과) — chaulmoogric acid"),
    ("Strychni Semen", "고미건위·과량 시 경련", "호미카(마전과) — strychnine"),
    ("Cuscutae Semen", "자양강장", "토사자(메꽃과)"),
], "{}에 쓰는 생약은?", lambda a, t: "백편두 해독 / 견우자 준하 / 대풍자 한센병 / 호미카 고미건위 / 토사자 강장",
   lambda t: f"r66:{t[:6]}")

# ── 67번 임부 금기 ──
group(Y, 67, "임부 금기")
T = "67번 · 임부 금기"
not_rev(T, "임부에게 금기", ["부자", "대황", "홍화", "우슬"],
        ["감초", "황기", "당삼", "길경", "맥문동", "산약", "백편두"],
        "임부 금기 = 부자·대황·홍화·우슬(+괄루근 trichosanthin) / 감초는 금기 아님", latin=True,
        why={"부자": "aconitine 독성 — 임부 금기", "대황": "사하·골반 충혈 — 임부 금기", "홍화": "통경·구어혈 — 임부 금기 ⓘ",
             "우슬": "낙태 위험 — 임부 금기", "감초": "금기 아님", "황기": "금기 아님", "당삼": "금기 아님",
             "길경": "금기 아님", "맥문동": "금기 아님", "산약": "금기 아님", "백편두": "금기 아님"})
latin_names(T, ["부자", "대황", "홍화", "우슬", "감초"])

# ── 68번 괄루근 ──
group(Y, 68, "괄루근 성분")
T = "68번 · 괄루근"
fixed(T, [
    ("trichosanthin", "괄루근의 단백질로 태반 융모에 작용 → 유산(임부 금기)", "단백질"),
    ("decursin", "참당귀의 pyranocoumarin", "괄루근 아님"),
    ("cucurbitacin", "괄루근의 triterpenoid로 tyrosinase 저해(미백)", "박과 공통 쓴맛 성분"),
    ("trichosan A", "괄루근의 glycan으로 혈당강하", "다당"),
    ("karasurin B", "괄루근의 또 다른 단백질(교재 임부 금기 성분은 아님)", "단백질"),
], "{}은?", lambda a, t: "괄루근(박과): trichosanthin(유산·임부 금기) / trichosan(혈당강하) / cucurbitacin(미백)",
   lambda t: f"r68:{t[:10]}")

# ── 69번 위령선 ──
group(Y, 69, "효능 → 생약 4")
T = "69번 · 효능"
fixed(T, [
    ("원지", "자극성 거담(triterpene saponin)", "원지과"),
    ("감초", "여러 약을 조화·해독", "콩과"),
    ("위령선", "식초 추출물로 목에 걸린 생선뼈를 연화", "미나리아재비과"),
    ("괄루근", "해열·지갈", "박과"),
    ("토복령", "매독·수은 중독", "백합과"),
], "{}에 쓰는 생약은?", lambda a, t: "위령선 = 물고기 가시·거풍습 / 원지 = 거담 / 괄루근 = 지갈 / 감초 = 조화",
   lambda t: f"r69:{t[:6]}")
latin_names(T, ["원지", "감초", "위령선", "괄루근", "세네가"])

# ── 70번 해방풍 ──
group(Y, 70, "성분 → 생약 4")
T = "70번 · 성분"
fixed(T, [
    ("해방풍", "falcarindiol(polyacetylene)", "산형과(갯방풍)"),
    ("황련", "berberine", "미나리아재비과"),
    ("현호색", "corydaline", "양귀비과"),
    ("향부자", "cyperene", "사초과"),
    ("방풍", "visamminol(chromone)", "산형과"),
], "{}을 가진 생약은?", lambda a, t: "해방풍 polyacetylene / 방풍·승마 chromone / 향부자 cyperene / 현호색 corydaline",
   lambda t: f"r70:{t[:10]}")

# ── 71번 백지 ──
group(Y, 71, "산형과 뿌리 생약")
T = "71번 · 산형과"
latin_names(T, ["백지", "당귀", "고본", "시호", "천궁"])
fixed(T, [
    ("Angelicae Dahuricae Radix", "구릿대", "백지 — furanocoumarin"),
    ("Angelicae Gigantis Radix", "참당귀", "당귀 — decursin"),
    ("Ligustici Rhizoma", "고본", "고본 ⓘ"),
    ("Bupleuri Radix", "시호", "시호 — saikosaponin"),
    ("Cnidii Rhizoma", "천궁", "천궁 — ligustilide"),
], "기원식물이 {}인 생약의 라틴명은?", lambda a, t: "구릿대 = 백지 Angelicae Dahuricae / 참당귀 = Angelicae Gigantis",
   lambda t: f"plantlat:{t}")

# ── 72번 살충·구충 ──
group(Y, 72, "살충·구충")
T = "72번 · 살충"
not_rev(T, "살충·구충제로 쓰는 생약", ["여로", "고삼", "데리스근", "백부근"],
        ["방풍", "백자인", "길경", "당삼", "갈근", "황기"],
        "살충·구충 = 여로·고삼·데리스근·백부근·대풍자·비자·빈랑자 / 방풍 = 발한·해열·진통",
        why={"여로": "veratramine — 살충", "고삼": "matrine — 구충·살충", "데리스근": "rotenone — 살충",
             "백부근": "Stemona 알칼로이드 — 이·회충", "방풍": "발한·해열·진통", "백자인": "진정·완하",
             "길경": "거담", "당삼": "강장", "갈근": "발한·해열", "황기": "지한·강장"})
fixed(T, [
    ("여로", "veratramine", "백합과"), ("고삼", "matrine", "콩과"), ("데리스근", "rotenone", "콩과"),
    ("백부근", "Stemona 알칼로이드", "백부과"), ("방풍", "chromone", "산형과 — cimifugin"),
], "{}을 가진 생약은?", lambda a, t: "여로 veratramine / 고삼 matrine / 데리스근 rotenone / 백부근 Stemona alk.",
   lambda t: f"r72:{t[:10]}")


# ── 73~81번 공통 보기 5개 ──
group(Y, "73~81", "대산·반하·방기·대황·맥문동")
T = "73~81번 · 공통 보기"
fixed(T, [
    ("대산", "allicin — 건위·살균·구충", "백합과(마늘)"),
    ("반하", "구토를 멎게 하는 처방의 진토약 — 생것은 아린 맛·구토 자극", "천남성과"),
    ("방기", "sinomenine — 관절수종 소염진통·이뇨", "방기과"),
    ("대황", "sennoside — 사하", "마디풀과"),
    ("맥문동", "ophiopogonin — 진해·거담", "백합과"),
], "{}에 해당하는 생약은?", lambda a, t: "대산 allicin / 반하 진토·거담(생강 법제) / 방기 sinomenine 관절수종 / 대황 sennoside / 맥문동 ophiopogonin",
   lambda t: f"r73:{t[:8]}")
fam_of_q(T, ["대산", "반하", "방기", "대황", "맥문동", "천남성"],
         ["Liliaceae", "Araceae", "Menispermaceae", "Polygonaceae", "Ranunculaceae"])
fam_members(T, "Liliaceae", ["대산", "맥문동", "천문동", "지모", "여로", "토복령"], [d for d in D],
            "백합과(Liliaceae) = 대산·맥문동·천문동·지모·여로·토복령·황정·절패모·백합")

# ── 82번 호미카 독성 ──
group(Y, 82, "중독·사망 원인")
T = "82번 · 중독"
fixed(T, [
    ("Aconiti Radix", "Na⁺ 채널을 열어 둬 A-V node 부정맥으로 사망", "부자·천오"),
    ("Strychni Semen", "glycine 수용체 차단 → 후궁반장 경련 → 질식", "호미카 — glycine 수용체 차단"),
    ("Ephedrae Herba", "ephedrine — 교감신경 흥분 ⓘ", "마황"),
    ("Rhei Radix et Rhizoma", "sennoside — 과량 시 설사(사하)", "대황"),
    ("Pinelliae Tuber", "생것은 목·입 자극(아린 맛)·구토 → 생강 법제", "반하"),
], "{}인 생약은?", lambda a, t: "호미카 strychnine = 경련·질식 / 부자 aconitine = 부정맥 사망",
   lambda t: f"r82:{t[:8]}")
_q("strych-mech", T, "strychnine이 경련을 일으키는 원리는?", [
    ("glycine 수용체 차단", True, "척수의 억제성 신경전달 차단 → 후궁반장 경련"),
    ("AChE 억제", False, "카라발두 physostigmine"), ("Na⁺ 채널 열림 유지", False, "aconitine — 부정맥"),
    ("catecholamine 고갈", False, "reserpine"), ("무스카린 수용체 차단", False, "atropine"),
], "호미카 strychnine = glycine 수용체 차단 → 경련·질식 사망")

# ── 83번 데리스근 ──
group(Y, 83, "살충·알칼로이드 성분")
T = "83번 · 성분"
fixed(T, [
    ("rotenone", "데리스근의 살충 성분(미토콘드리아 호흡 저해)", "isoflavonoid계"),
    ("nuciferine", "연자육과 산조인에 함께 있는 aporphine 알칼로이드", "aporphine"),
    ("evomonoside", "정력자의 강심배당체", "cardenolide"),
    ("scopolamine", "가지과 tropane으로 부교감 차단·멀미약", "tropane"),
], "{}은?", lambda a, t: "데리스근 rotenone(살충) / 정력자 evomonoside(강심) / 연자육 nuciferine·roemerine(aporphine)",
   lambda t: f"r83:{t[:10]}")
latin_names(T, ["데리스근", "연자육", "정력자", "스코폴리아근", "산조인"])

# ── 84번 배당체 계열(영문) ──
group(Y, 84, "성분 계열(영문 보기)")
T = "84번 · 계열"
fixed(T, [
    ("Triterpenoid Saponin", "감초 glycyrrhizin·길경 platycodin", "triterpene"),
    ("Cardiac Glycosides", "스트로판투스 ouabain·정력자 evomonoside", "강심"),
    ("Cyanogenic Glycosides", "도인·고편도의 amygdalin", "→ HCN"),
    ("Anthraquinone Derivatives", "하수오·결명자의 emodin 배당체", "사하"),
    ("Alkaloid", "빈랑자 arecoline", "질소 염기"),
], "{}의 계열은?", lambda a, t: "아마인 linamarin·행인 amygdalin = Cyanogenic / 정력자·스트로판투스 = Cardiac",
   lambda t: f"r84:{t[:10]}")

# ── 85번 황기 ──
group(Y, 85, "Radix 생약 효능")
T = "85번 · 효능"
latin_names(T, ["현삼", "황금", "원지", "파극천", "황기"])
fixed(T, [
    ("Scrophulariae Radix", "청열해독", "현삼 — harpagide(iridoid)"),
    ("Scutellariae Radix", "소염·해열(baicalin)", "황금"),
    ("Polygalae Radix", "자극성 거담(onjisaponin)", "원지"),
    ("Morindae Radix", "보신강장(임포텐스)", "파극천"),
    ("Astragali Radix", "보중익기탕 — 지한·강장·이뇨·급만성 신염", "황기"),
], "{}에 쓰는 생약은?", lambda a, t: "황기 = 보중익기탕·지한·강장 / 파극천 = 보신 / 원지 = 거담 / 황금 = 해열 / 현삼 = 청열",
   lambda t: f"r85:{t[:6]}")

# ── 86번 금문대황 ──
group(Y, 86, "대황 기원")
T = "86번 · 대황 기원"
not_rev(T, "금문대황(약전 대황)의 기원식물", ["Rheum palmatum", "Rheum coreanum", "Rheum officinale"],
        ["Rheum rhaponticum", "Rheum undulatum", "Polygonum multiflorum", "Rumex crispus"],
        "금문대황 = R. palmatum(장엽)·R. officinale(약용)·R. coreanum(장군풀) / 토대황 = R. rhaponticum(rhaponticin)",
        why={"Rheum palmatum": "장엽대황", "Rheum coreanum": "장군풀(한국대황)", "Rheum officinale": "약용대황",
             "Rheum rhaponticum": "토대황계 — rhaponticin", "Rheum undulatum": "토대황계 ⓘ",
             "Polygonum multiflorum": "하수오", "Rumex crispus": "소리쟁이 ⓘ"})
_q("rhapon", T, "Rheum rhaponticum(토대황계)을 금문대황과 구별하는 성분은?", [
    ("rhaponticin", True, "stilbene 배당체 — 토대황계에만"), ("sennoside A", False, "금문대황 사하 주성분"),
    ("emodin", False, "대황류 공통 anthraquinone"), ("rhein anthrone", False, "신선 대황 복통 성분"),
    ("catechin", False, "대황 tannin"),
], "금문대황 = R. palmatum·R. officinale·R. coreanum / 토대황 = R. rhaponticum(rhaponticin)")

# ── 87번 황금 성상 ──
group(Y, 87, "노란 생약 5개 구별")
T = "87번 · 성상"
fixed(T, [
    ("Scutellariae Radix", "오래되면 뿌리 가운데가 썩어 비는 것(고금 枯芩)", "황금 — baicalin"),
    ("Coptidis Rhizoma", "berberine으로 매우 쓰고 노란 근경", "황련"),
    ("Phellodendri Cortex", "berberine을 가진 노란 나무껍질(수피) ⓘ", "황백"),
    ("Astragali Radix", "맛이 단 콩과 뿌리", "황기"),
    ("Sophorae Radix", "이름처럼 매우 쓴 콩과 뿌리(matrine)", "고삼"),
], "{}인 생약은?", lambda a, t: "황금 = 속 빈 고금 / 황련 = 쓴 근경 / 황백 = 수피 / 황기 = 단맛 / 고삼 = 쓴 뿌리",
   lambda t: f"r87:{t[:8]}")
fam_of_q(T, ["황금", "황기", "고삼"], ["Labiatae", "Leguminosae", "Ranunculaceae", "Rutaceae", "Scrophulariaceae"])

# ── 89번 부자 vs 오두 ──
group(Y, 89, "부자 vs 오두(천오)")
T = "89번 · 부자·오두"
for key, stem, ans, core_why in [
    ("aw1", "한방에서 양기 보충(회양)에 쓰는 것은?", "부자", "부자 = 양기 보충 / 오두 = 찬 기운 통증·저림"),
    ("aw2", "찬 기운으로 인한 통증·저림에 쓰는 것은?", "천오", "부자 = 양기 보충 / 오두 = 찬 기운 통증·저림"),
    ("aw3", "곁뿌리(자근)를 쓰는 것은?", "부자", "부자 = 자근(곁뿌리) / 오두 = 모근(원뿌리)"),
    ("aw4", "원뿌리(모근)를 쓰는 것은?", "천오", "부자 = 자근(곁뿌리) / 오두 = 모근(원뿌리)"),
    ("aw5", "감초·검은콩과 함께 5시간 이상 끓여 법제하는 것은?", "천오", "부자 = 소금 법제(염부자) / 오두 = 감초 + 검은콩 끓임 (교재: 부자도 포부자는 감초·검은콩과 삶지만 족보 기준은 오두)"),
]:
    W = {"부자": "Aconiti Lateralis Radix Preparata — 자근, 소금 법제, 양기 보충",
         "천오": "Aconiti Tuber(오두) — 모근, 감초·검은콩 법제, 찬 기운 통증", "초오": "Aconiti Ciliare Tuber — 놋젓가락나물 등",
         "백부자": "Typhonium(천남성과) — 이름만 비슷 ⓘ", "반하": "천남성과 — 생강 법제"}
    _q(key, T, stem, [(x, x == ans, W[x]) for x in ["부자", "천오", "초오", "백부자", "반하"]], core_why)
_q("aw6", T, "aconitine 중독의 사망 원인은?", [
    ("심한 부정맥", True, "Na⁺ 채널 열림 유지 → A-V node 부정맥"), ("호흡근 경련·질식", False, "strychnine"),
    ("신장독성", False, "aristolochic acid"), ("간독성", False, "범위 생약 대표 아님"), ("저혈당", False, "해당 없음"),
], "aconitine = Na⁺ 채널 → 부정맥 사망 / 부자·천오·초오 모두 Mayer 시액(alkaloid) 침전")
_q("aw7", T, "부자·천오·초오에 공통으로 쓸 수 있는 확인 시약은?", [
    ("Mayer 시액", True, "alkaloid → 침전"), ("Bornträger 반응", False, "anthraquinone"),
    ("Liebermann-Burchard 반응", False, "saponin·sterol"), ("Snelling 반응", False, "emetine(토근)"),
    ("FeCl₃ 정색반응", False, "phenol·tannin"),
], "aconitine = Na⁺ 채널 → 부정맥 사망 / 부자·천오·초오 모두 Mayer 시액(alkaloid) 침전")
latin_names(T, ["부자", "천오", "초오", "반하", "대황"])

# ── 90~91번 감초 glycyrrhizin ──
group(Y, "90~91", "감미 성분과 aglycone")
T = "90~91번 · aglycone"
fixed(T, [
    ("Oleanolic acid", "독활·향부자의 oleanane 기본 aglycone", "oleanane"),
    ("Ursolic acid", "지유의 ursane aglycone", "ursane"),
    ("Glycyrrhetinic acid", "감초 glycyrrhizin의 aglycone", "glycyrrhizin = aglycone + glucuronic acid 2분자"),
    ("Hederagenin", "속단·한속단 saponin의 aglycone", "oleanane"),
    ("Diosgenin", "산약 dioscin의 steroid aglycone(스테로이드 호르몬 원료)", "steroid"),
], "{}은?", lambda a, t: "glycyrrhizin → glycyrrhetinic acid / dioscin → diosgenin(호르몬 원료) / 지유 → ursolic acid",
   lambda t: f"r91:{t[:10]}")
_q("stevio", T, "국화과 스테비아의 diterpene 감미 배당체는? ⓘ", [
    ("Catalpol", False, "지황 iridoid"), ("Glycyrrhizin", False, "감초 triterpene 감미"),
    ("Reserpine", False, "인도사목 indole"), ("Stevioside", True, "스테비아 diterpene 감미 ⓘ"),
    ("Liquiritin", False, "감초 flavanone(감미 아님)"),
], "감미: 감초 glycyrrhizin(triterpene) / 스테비아 stevioside(diterpene)")

# ── 92번 길경 ──
group(Y, 92, "과 + 효능 → 생약")
T = "92번 · 과·효능"
fixed(T, [
    ("길경", "Campanulaceae이고 inulin을 가진 거담약", "도라지"),
    ("천마", "Orchidaceae이고 진정·진경약", "gastrodin"),
    ("행인", "Rosaceae이고 진해약(amygdalin)", "살구씨"),
    ("택사", "Alismataceae이고 이뇨약", "질경이택사"),
    ("세네가", "Polygalaceae이고 거담약", "senegin"),
], "{}인 생약은?", lambda a, t: "길경 초롱꽃과 거담·inulin / 세네가 원지과 거담 / 천마 진정 / 행인 진해 / 택사 이뇨",
   lambda t: f"r92:{t[:8]}")
fam_of_q(T, ["길경", "당삼", "천마", "택사", "행인"],
         ["Campanulaceae", "Orchidaceae", "Rosaceae", "Alismataceae", "Polygalaceae"])

# ── 93~94번 기원식물 학명 ──
group(Y, "93~94", "기원식물 학명 2")
T = "93~94번 · 학명"
fixed(T, [
    ("시호", "Bupleurum falcatum", "산형과 — saikosaponin"),
    ("울금", "Curcuma longa", "생강과 — curcumin"),
    ("고삼", "Sophora flavescens", "콩과 — matrine (S. japonica는 회화나무 ⓘ)"),
    ("황련", "Coptis japonica", "미나리아재비과 — berberine"),
    ("지황", "Rehmannia glutinosa", "현삼과 — catalpol"),
], "기원식물이 {}인 생약은?", lambda a, t: "시호 Bupleurum / 울금 Curcuma / 고삼 Sophora flavescens / 황련 Coptis / 지황 Rehmannia",
   lambda t: f"plant:{t}")
fixed(T, [
    ("백지", "Angelica dahurica", "산형과 — furanocoumarin"),
    ("원지", "Polygala tenuifolia", "원지과 — onjisaponin(triterpene) 거담"),
    ("반하", "Pinellia ternata", "천남성과"),
    ("겐티아나근", "Gentiana lutea", "용담과 — 고미 secoiridoid"),
    ("대황", "Rheum palmatum", "마디풀과 — anthraquinone"),
], "기원식물이 {}인 생약은?", lambda a, t: "원지 Polygala tenuifolia(triterpene saponin 거담) / 백지 Angelica dahurica",
   lambda t: f"plant:{t}")

# ── 95번 산약 ──
group(Y, 95, "성분 → 생약(라틴)")
T = "95번 · 성분"
fixed(T, [
    ("Angelicae Dahuricae Radix", "furanocoumarin(imperatorin 등)", "백지"),
    ("Coptidis Rhizoma", "berberine", "황련"),
    ("Dioscoreae Rhizoma", "dioscin → diosgenin(스테로이드 호르몬 원료)", "산약(마)"),
    ("Paeoniae Radix", "paeoniflorin", "작약"),
], "{}을 가진 생약은?", lambda a, t: "산약 dioscin → diosgenin = 스테로이드 호르몬 합성 원료",
   lambda t: f"r95:{t[:10]}")
latin_names(T, ["산약", "백지", "황련", "작약", "지모"])

# ── 96~97번 구조식 ──
group(Y, "96~97", "iridoid·pyridine 생약")
T = "96~97번 · 성분"
fixed(T, [
    ("빈랑자", "arecoline(pyridine 알칼로이드)", "야자과 — 구충·부교감 흥분"),
    ("천마", "gastrodin(phenol 배당체)", "난초과"),
    ("현삼", "harpagide·harpagoside(iridoid)", "현삼과 — 청열"),
    ("차전자", "aucubin(iridoid) + 점액질", "질경이과"),
    ("지황", "catalpol·rehmannioside(iridoid)", "현삼과 — catalpol은 차전자에도 있어서 rehmannioside로 구별"),
], "{}을 가진 생약은?", lambda a, t: "iridoid = 현삼 harpagide·지황 catalpol·차전자 aucubin / 빈랑자 arecoline / 천마 gastrodin",
   lambda t: f"r96:{t[:10]}")
latin_names(T, ["빈랑자", "천마", "현삼", "차전자", "지황"])


# ════════════════════════════════════════════════════════════
# 보강(2026-12-20 점검): 뒤쪽 묶음이 '보기 역문제'만 있고 과명·반대 방향 문항이 빠진 것 채움.
# 모든 묶음 기본 = ① 보기 역문제 ② 보기 생약 라틴명 ③ 보기 생약 과명 ④ 원 문항을 반대 방향(성분 → 생약 등)으로.
import difflib
ALLFAM = list(FK)
def fam_auto(tag, drugs):
    ds = [d for d in drugs if d in fam_of]
    fams = list(dict.fromkeys(fl(d) for d in ds))[:5]
    for f in fams[:]:
        for c in difflib.get_close_matches(f, ALLFAM, n=4, cutoff=0.5):
            if len(fams) < 5 and c not in fams: fams.append(c)
    for c in ALLFAM:
        if len(fams) >= 5: break
        if c not in fams: fams.append(c)
    fam_of_q(tag, [d for d in ds if fl(d) in fams], fams)

def into(no):
    global cur
    cur = next(g for g in GROUPS if g[0] == Y and g[1].startswith(f"{no}번"))
    return cur[1]

def pick(tag, key, stem, ans, others, core, note=None):
    note = note or {}
    opts = [(x, False, f"{fk(x)} — {note.get(x, '')}".rstrip(" —")) for x in others]
    opts.insert(rng.randrange(len(opts) + 1), (ans, True, f"{fk(ans)} — {note.get(ans, '')}".rstrip(" —")))
    _q(key, tag, stem, opts, core)

FAMSETS = {
    2: "단삼 자근 결명자 길경 빈랑자", 12: "절패모 은시호 아출 황련 세네가", 14: "길초근 데리스근 용담 목향 당귀",
    15: "부자 자근 백두옹 대산 황금", 16: "히드라스티스근 해방풍 황련 개자 칼룸바", 19: "현호색 천궁 당귀 향부자 위령선",
    20: "내복자 견우자 욱리인 맥문동", 22: "생강 건강 아출 현호색 향부자", 31: "의이인 행인 도인 스트로판투스 아마인",
    32: "현호색 황련 칼룸바 방기 부자", 34: "향부자 인도사목 카라발두 부자 대황", 37: "지유 현호색 전호 당귀 작약",
    40: "토복령 지황 울금 위령선", 41: "대풍자 육두구 빈랑자 의이인 아마인", "42~43": "반하 대산 황금 백출 여로 창출",
    44: "방풍 해방풍 향부자 현호색 히드라스티스근", 45: "길경 빈랑자 보골지 건강 향부자", 47: "세신 부자 괄루근 자근 방기",
    48: "대풍자 비자 빈랑자 여로 백자인", 50: "천남성 파극천 토복령 길초근 대풍자", 51: "갈화 갈근 황기 당삼 위령선",
    52: "작약 황기 당삼 토사자 파극천", 57: "부자 반하 천궁 지황", 66: "백편두 견우자 대풍자 호미카 토사자",
    69: "원지 감초 위령선 괄루근 토복령", 71: "백지 당귀 고본 시호 천궁", 72: "여로 고삼 데리스근 백부근 방풍",
    82: "호미카 마황 반하 대황 부자", 83: "데리스근 연자육 정력자 스코폴리아근 산조인", 85: "현삼 황금 원지 파극천 황기",
    "93~94": "시호 울금 고삼 황련 지황 백지 원지 겐티아나근 대황", 95: "산약 백지 황련 작약", "96~97": "빈랑자 천마 현삼 차전자 지황",
}
for no, ds in FAMSETS.items():
    lab = into(no)
    fam_auto(f"{lab.split(' · ')[0]} · 과명", ds.split())

REV = [  # 원 문항 반대 방향: 성분 → 생약
    (9, "sennoside A·rhein anthrone을 가진 생약은?", "대황", ["하수오", "결명자", "파두", "견우자"], "대황 = sennoside(사하) → rhein anthrone"),
    (25, "법제하면 aconitine이 aconine으로 바뀌는, 곁뿌리(자근)를 쓰는 생약은?", "부자", ["반하", "천남성", "위령선", "황련"], "부자 = 자근, 법제 → aconine(저독)"),
    (28, "visnagin·cimifugin·visamminol(chromone)을 가진 미나리아재비과 생약은?", "승마", ["황련", "위령선", "백두옹", "히드라스티스근"], "승마 = 미나리아재비과인데 chromone(방풍과 같은 계열)"),
    (29, "gastrodin(phenol 배당체)을 가진 생약은?", "천마", ["택사", "천문동", "천남성", "천골"], "천마(난초과) = gastrodin → 진정·진경"),
    (33, "myristicin·eugenol을 가진 생약은?", "육두구", ["빈랑자", "대풍자", "의이인", "비자"], "육두구 = myristicin(환각)·eugenol(구풍·건위)"),
    (35, "linamarin(청산배당체)을 가진 생약은?", "아마인", ["행인", "도인", "대풍자", "산조인"], "아마인(아마과) = linamarin → HCN"),
    (37, "sanguiin H-6(tannin)·ziyuglycoside를 가진 생약은?", "지유", ["작약", "천초근", "자근", "현삼"], "지유(장미과) = sanguiin H-6(수렴·지혈)"),
    (46, "shikonin·lithosperman A를 가진 생약은?", "자근", ["천초근", "지유", "단삼", "황금"], "자근(지치과) = shikonin(항진균·육아)"),
    (49, "sanjoinine A·jujuboside를 가진 생약은?", "산조인", ["백자인", "연자육", "의이인", "행인"], "산조인(갈매나무과) = sanjoinine·jujuboside → 진정"),
    (54, "alliin → allicin을 가진 생약은?", "대산", ["생강", "건강", "반하", "맥문동"], "대산(백합과) = alliin → allicin"),
    (55, "glycyrrhizin(감미 triterpene 배당체)을 가진 생약은?", "감초", ["황기", "갈근", "길경", "원지"], "감초(콩과) = glycyrrhizin → 가성 알도스테론증"),
    (56, "cnidilide·ligustilide(phthalide)를 함께 가진 생약은?", "천궁", ["백지", "해방풍", "방풍", "시호"], "천궁 = phthalide(ligustilide·cnidilide)"),
    (68, "trichosanthin(임부 금기 단백질)을 가진 생약은?", "괄루근", ["지모", "맥문동", "산약", "길경"], "괄루근(박과) = trichosanthin"),
    (27, "phorbol ester(발암 촉진)를 가진 생약은?", "파두", ["대극", "견우자", "대황", "결명자"], "파두(대극과) = phorbol ester(TPA)·강한 사하"),
    (30, "catalpol·rehmannioside를 가진 생약은?", "지황", ["천마", "산약", "작약", "지모"], "지황(현삼과) = catalpol·rehmannioside(iridoid)·stachyose"),
    (31, "ouabain(강심배당체)을 가진 생약은?", "스트로판투스", ["행인", "의이인", "아마인", "카라발두"], "스트로판투스(협죽도과) = ouabain(강심)"),
    (47, "aristolochic acid(신장독성)를 가진 생약은?", "세신", ["방기", "괄루근", "자근", "부자"], "세신(쥐방울덩굴과) 지상부 = aristolochic acid"),
    (83, "evomonoside(강심배당체)를 가진 십자화과 생약은?", "정력자", ["개자", "내복자", "견우자", "토사자"], "정력자 = 십자화과 + 강심배당체 evomonoside"),
    ("90~91", "glycyrrhetinic acid가 aglycone인 사포닌을 가진 생약은?", "감초", ["산약", "지유", "독활", "한속단"], "감초 glycyrrhizin → glycyrrhetinic acid / 산약 → diosgenin"),
]
for no, stem, a, oth, core in REV:
    lab = into(no)
    pick(f"{lab.split(' · ')[0]} · 반대 방향", f"rv:{no}", stem, a, oth, core)
    latin_names(f"{lab.split(' · ')[0]} · 라틴명", [a] + oth)
    fam_auto(f"{lab.split(' · ')[0]} · 과명", [a] + oth)


# 얇은 앞쪽 묶음 보강
into(6)
not_rev("6번 · berberine", "황련 berberine의 약리작용", ["항균작용", "정장지사작용", "중추신경 억제작용", "항염증작용"],
        ["항말라리아작용", "강심작용", "사하작용", "부교감신경 차단작용", "발한작용"],
        "berberine = 항균·정장지사·항염·중추 억제 (항말라리아 ✗)",
        why={"항균작용": "berberine 작용 맞음", "정장지사작용": "berberine 작용 맞음", "중추신경 억제작용": "berberine 작용 맞음",
             "항염증작용": "berberine 작용 맞음", "항말라리아작용": "향부자 α-cyperone", "강심작용": "부자 higenamine",
             "사하작용": "대황 sennoside", "부교감신경 차단작용": "가지과 tropane", "발한작용": "생강 ⓘ"})
into(18)
pick("18번 · 반대 방향", "rv:18", "berberine·palmatine·coptisine을 모두 가진 생약은?", "황련", ["칼룸바", "히드라스티스근", "현호색", "방기"],
     "황련 = berberine·palmatine·coptisine / 칼룸바 = palmatine / 히드라스티스근 = hydrastine·berberine")
into(21)
_q("acon-mid", "21번 · aconitine", "부자 알칼로이드 중 hypaconitine보다 진통이 강하고 mesaconitine보다 약한 것은?", [
    ("aconitine", True, "2등"), ("mesaconitine", False, "1등"), ("hypaconitine", False, "꼴찌"),
    ("aconine", False, "법제 산물(저독)"), ("higenamine", False, "강심 성분"),
], "진통 세기: mesaconitine > aconitine > hypaconitine (메 > 아 > 하이포)")
into(24)
pick("24번 · 반대 방향", "rv:24", "근무력증·초기 녹내장·수술 후 장마비에 쓰는 생약은?", "카라발두", ["벨라돈나근", "인도사목", "호미카", "토근"],
     "카라발두 physostigmine(AChE 억제) → 녹내장·근무력증·장마비", note={"카라발두": "physostigmine", "벨라돈나근": "atropine — 반대(부교감 차단)",
     "인도사목": "reserpine — 혈압강하", "호미카": "strychnine — 경련", "토근": "emetine — 최토"})

# ════════════════════════════════════════════════════════════
# 2024-1 기말 (2026-12-20). 2025-2와 같은 개념은 USED key로 자동 건너뛰고, 내용이 겹치는 문항(5·6·13·17·19·23·25번)은 묶음을 만들지 않음.
Y = "24-1"
# ── 1번 alliin 출발 아미노산 ──
group(Y, 1, "alliin과 출발 아미노산")
T = "1번 · 출발 아미노산"
fixed(T, [
    ("cysteine", "alliin(마늘)", "alliin = S-allyl-L-cysteine sulfoxide"),
    ("tyrosine", "isoquinoline 알칼로이드(berberine·emetine)", "tyrosine → isoquinoline ⓘ"),
    ("tryptophan", "indole 알칼로이드(reserpine·strychnine)", "tryptophan → indole ⓘ"),
    ("lysine", "quinolizidine 알칼로이드(고삼 matrine)", "lysine → quinolizidine ⓘ"),
    ("ornithine", "tropane 알칼로이드(hyoscyamine·scopolamine)", "ornithine → tropane ⓘ"),
], "{}의 출발 아미노산은?", lambda a, t: "alliin = cysteine / isoquinoline = tyrosine / indole = tryptophan / quinolizidine = lysine / tropane = ornithine",
   lambda t: f"aa:{t[:12]}")
_q("alliinase", T, "마늘을 자를 때 alliin을 allicin으로 바꾸는 효소는?", [
    ("alliinase", True, "alliin → allicin(마늘 냄새)"),
    ("myrosinase", False, "개자 sinigrin → allyl isothiocyanate"),
    ("emulsin", False, "행인 amygdalin → HCN ⓘ"),
    ("linamarase", False, "아마인 linamarin → HCN ⓘ"),
    ("invertase", False, "자당 분해 ⓘ"),
], "alliin --alliinase--> allicin / sinigrin --myrosinase--> isothiocyanate")

# ── 2번 청산배당체 ──
group(Y, 2, "청산배당체 amygdalin vs linamarin")
T = "2번 · 청산배당체"
not_rev(T, "amygdalin(청산배당체)을 가진 생약", ["행인", "도인", "고편도", "욱리인"],
        ["아마인", "개자", "감초", "천마", "산조인", "의이인"],
        "amygdalin = 장미과 행인·도인·고편도·욱리인 / linamarin = 아마인(아마과)",
        why={"행인": "장미과 — amygdalin(진해)", "도인": "장미과 — amygdalin(구어혈)", "고편도": "장미과 — amygdalin",
             "욱리인": "장미과 — amygdalin(윤장)", "아마인": "아마과 — linamarin(청산배당체지만 amygdalin 아님)",
             "개자": "sinigrin(glucosinolate)", "감초": "glycyrrhizin", "천마": "gastrodin", "산조인": "jujuboside·sanjoinine",
             "의이인": "coixenolide"})
latin_names(T, ["행인", "도인", "고편도", "욱리인", "아마인"])
fam_auto("2번 · 과명", ["행인", "도인", "고편도", "욱리인", "아마인"])

# ── 4번 고삼 효능 ──
group(Y, 4, "고삼 효능")
T = "4번 · 고삼"
not_rev(T, "고삼의 효능", ["해열", "고미건위", "소염지사", "이뇨"], ["진해", "거담", "강심", "사하", "발한", "최토"],
        "고삼 = 쓴맛 고미건위·소염지사, 한방 해열·이뇨·구충(matrine) / 진해·거담 ✗",
        why={"해열": "한방 해열", "고미건위": "쓴맛(苦) → 고미건위", "소염지사": "소염·지사", "이뇨": "한방 이뇨",
             "진해": "백부근·절패모", "거담": "길경·원지·세네가", "강심": "부자 higenamine", "사하": "대황 sennoside",
             "발한": "마황·생강 ⓘ", "최토": "토근 emetine"})
_q("gosam-name", T, "고삼(苦參)의 '苦'가 가리키는 효능은?", [
    ("고미건위", True, "쓴맛 → 위액 분비 → 건위"), ("진해", False, "백부근·절패모"), ("거담", False, "길경·원지·세네가"),
    ("강장", False, "인삼·황기"), ("사하", False, "대황"),
], "고삼 = 쓴맛 → 고미건위 (진해·거담 아님)")

# ── 7번 세네가 UV ──
group(Y, 7, "세네가 317 nm")
T = "7번 · 세네가"
fixed(T, [
    ("p-methoxycinnamic acid", "세네가 물 추출액이 317 nm에서 흡수 극대를 보이는 원인", "세네가 aromatic acid(현삼에도 있음)"),
    ("senegin", "세네가의 자극성 거담 triterpene saponin", "세네가 사포닌"),
    ("gentianine", "용담·진교의 알칼로이드", "용담과"),
    ("platycodin D", "길경의 거담 saponin", "초롱꽃과"),
    ("catalpol", "지황의 iridoid 배당체", "현삼과"),
], "{}에 해당하는 성분은?", lambda a, t: "세네가 UV 317 nm = p-methoxycinnamic acid / 세네가 거담 = senegin",
   lambda t: f"sen7:{t[:12]}")
_q("pmca-hyunsam", T, "세네가 외에 p-methoxycinnamic acid를 가지고, harpagide(iridoid)도 있는 생약은?", [
    ("현삼", True, "현삼과 — harpagide(iridoid) + p-methoxycinnamic acid"),
    ("지황", False, "현삼과지만 catalpol·rehmannioside"),
    ("길경", False, "platycodin"), ("용담", False, "gentiopicroside·gentianine"), ("차전자", False, "aucubin·점액질"),
], "p-methoxycinnamic acid(UV 317 nm) = 세네가·현삼")

# ── 8번 부자 효능 ──
group(Y, 8, "부자 효능(해열 아님)")
T = "8번 · 부자"
not_rev(T, "부자의 약리작용", ["진통", "항염증", "혈당강하", "강심"], ["해열", "사하", "진해", "지혈", "구충"],
        "부자 = 강심·진통·항염증·혈당강하, 몸을 덥히는 약 → 해열 ✗",
        why={"진통": "mesaconitine > aconitine > hypaconitine", "항염증": "aconitine류·ignavine", "혈당강하": "교재 약리",
             "강심": "higenamine", "해열": "부자는 몸을 덥히는 약 — 해열 아님", "사하": "대황", "진해": "백부근",
             "지혈": "지유·삼칠", "구충": "빈랑자·비자"})

# ── 9번 시호 ──
group(Y, 9, "시호 saikosaponin 약리")
T = "9번 · 시호"
not_rev(T, "시호의 약리작용", ["해열", "진정·진통", "항염증·항궤양", "간세포 보호"], ["사하", "강심", "최토", "지혈", "구충"],
        "시호 = saikosaponin → 해열·진정진통·항염증·간보호, bupleuran → 항궤양",
        why={"해열": "발열중추 억제", "진정·진통": "중추 억제(saikosaponin)", "항염증·항궤양": "saikosaponin a·d / bupleuran",
             "간세포 보호": "CCl₄ 간독성 억제", "사하": "대황", "강심": "부자", "최토": "토근", "지혈": "지유", "구충": "빈랑자"})
_q("bupleuran", T, "시호의 항궤양 작용을 내는 다당 성분은?", [
    ("bupleuran", True, "시호 다당 → 항궤양"), ("saikosaponin a", False, "시호 사포닌 — 항염증"),
    ("baicalin", False, "황금 flavonoid"), ("glycyrrhizin", False, "감초 saponin"), ("paeoniflorin", False, "작약"),
], "시호: saikosaponin(해열·진통·항염·간보호) + bupleuran(항궤양)")

# ── 11번 갈근 isoflavonoid ──
group(Y, 11, "갈근 isoflavonoid")
T = "11번 · 갈근"
not_rev(T, "갈근의 isoflavonoid", ["daidzein", "genistein", "formononetin", "puerarin"],
        ["glycyrrhizin", "baicalin", "paeoniflorin", "berberine", "sennoside A"],
        "갈근 isoflavonoid = puerarin·daidzein·genistein·formononetin (glycyrrhizin = 감초 saponin)",
        why={"daidzein": "갈근 isoflavonoid", "genistein": "갈근 isoflavonoid", "formononetin": "갈근 isoflavonoid(황기·감초에도)",
             "puerarin": "갈근 isoflavonoid C-배당체", "glycyrrhizin": "감초 triterpene saponin", "baicalin": "황금 flavone",
             "paeoniflorin": "작약 monoterpene 배당체", "berberine": "황련 알칼로이드", "sennoside A": "대황 anthraquinone"})
_q("formono", T, "갈근뿐 아니라 황기·감초에도 있는 isoflavonoid는?", [
    ("formononetin", True, "갈근·황기·감초"), ("puerarin", False, "갈근 특유 C-배당체"),
    ("glycyrrhizin", False, "감초 saponin — isoflavonoid 아님"), ("astragaloside", False, "황기 saponin — isoflavonoid 아님 ⓘ"),
    ("baicalin", False, "황금 flavone"),
], "formononetin = 갈근·황기·감초 공통 isoflavonoid")

# ── 18번 천궁 효능 ──
group(Y, 18, "천궁 효능")
T = "18번 · 천궁"
not_rev(T, "천궁의 효능", ["진경", "진정", "혈압강하", "혈류개선"], ["사하", "최토", "강심", "거담", "구충"],
        "천궁 phthalide → 진경·진정, 혈관확장 → 혈압강하, 보혈·구어혈 → 혈류개선",
        why={"진경": "ligustilide·cnidilide", "진정": "ligustilide·senkyunolide", "혈압강하": "혈관확장",
             "혈류개선": "보혈·구어혈", "사하": "대황", "최토": "토근", "강심": "부자", "거담": "길경", "구충": "빈랑자"})

# ── 19번 백출 (당삼은 2025와 겹침) ──
group(Y, 19, "강장·건위 생약 구별")
T = "19번 · 백출"
_q("baekchul-eff", T, "방향성 건위·이뇨·안태(유산 방지)에 쓰는 생약은?", [
    ("백출", True, "국화과 삽주 — 방향성 건위·이뇨·안태"), ("당삼", False, "비위허약·설사의 강장약"),
    ("당귀", False, "보혈·구어혈"), ("천궁", False, "진경·보혈"), ("황기", False, "보기·지한 ⓘ"),
], "백출 = 건위·이뇨·안태 / 당삼 = 비위허약 강장")

# ── 21·22번 생강·건강 ──
group(Y, "21~22", "6-gingerol 약리·생강 vs 건강 발한")
T = "21~22번 · 생강·건강"
not_rev(T, "6-gingerol·6-shogaol의 작용", ["해열", "진통", "위운동 억제", "혈압강하"], ["사하", "강심", "지혈", "거담", "최토"],
        "6-gingerol·6-shogaol = 진정·진통·해열·일과성 혈압강하·위운동 억제·구토 억제",
        why={"해열": "맞음", "진통": "맞음(진정·진통)", "위운동 억제": "맞음", "혈압강하": "맞음(일과성)",
             "사하": "대황", "강심": "부자", "지혈": "지유", "거담": "길경", "최토": "토근 — 생강은 반대로 구토 억제"})
_q("balhan", T, "생강과 건강 중 발한 작용이 더 큰 것은?", [
    ("신선한 생강", True, "생강 > 건강 — 발한·구토 억제"), ("말린 생강(건강)", False, "말리면 shogaol↑, 발한은 줄어듦"),
    ("둘이 같다", False, "다름"), ("둘 다 발한 작용 없음", False, "생강은 발한"),
], "발한: 생강 > 건강 / 말리면 gingerol → shogaol")

# ── 24번 기원식물 학명 ──
group(Y, 24, "기원식물 학명")
T = "24번 · 기원식물"
fixed(T, [
    ("황금", "Scutellaria baicalensis", "꿀풀과 — baicalin·baicalein"),
    ("한속단", "Phlomis umbrosa", "꿀풀과(속단)"),
    ("목향", "Aucklandia lappa", "국화과"),
    ("은시호", "Gypsophila oldhamiana", "석죽과(Stellaria dichotoma도 은시호)"),
    ("작약", "Paeonia lactiflora", "작약과"),
], "기원식물이 {}인 생약은?", lambda a, t: "황금 Scutellaria / 한속단 Phlomis / 목향 Aucklandia / 은시호 Gypsophila·Stellaria / 작약 Paeonia",
   lambda t: f"plant:{t}")
fam_auto("24번 · 과명", ["한속단", "목향", "은시호", "작약", "황금"])

# ── 26번 승마 과명: 보기 과 ──
group(Y, 26, "과명 보기 생약")
fam_auto("26번 · 과명", ["승마", "백자인", "산약", "스코폴리아근"])

# ── 27번 삼릉 ──
group(Y, 27, "삼릉 통경·구어혈")
T = "27번 · 삼릉"
_q("samreung", T, "통경·구어혈에 쓰고, 식초로 법제하면 효과가 세지는 생약은?", [
    ("삼릉", True, "흑삼릉과 Sparganiaceae — 통경·구어혈"), ("파극천", False, "강정·강장"), ("백지", False, "해열·진통"),
    ("길경", False, "진해·거담"), ("차전자", False, "소염·이뇨"),
], "삼릉 = 통경·구어혈(식초 법제 ↑)")
_q("samreung-achul", T, "삼릉과 아출(봉아출)에 공통인 효능은?", [
    ("통경·구어혈", True, "둘 다 어혈을 풀고 월경을 통하게 함"), ("진해·거담", False, "길경·절패모"),
    ("강정·강장", False, "파극천·토사자"), ("소염·이뇨", False, "차전자"), ("해열·진통", False, "백지·시호"),
], "삼릉(흑삼릉과)·아출(생강과) = 통경·구어혈")
latin_names(T, ["삼릉", "아출", "파극천", "백지", "차전자"])
fam_auto("27번 · 과명", ["삼릉", "아출", "파극천", "백지", "차전자"])

# ── 28번 히드라스티스근 효능 ──
group(Y, 28, "히드라스티스근 효능")
T = "28번 · 히드라스티스근"
not_rev(T, "히드라스티스근의 효능", ["혈관수축", "자궁지혈", "항미생물", "고미건위"], ["사하", "진해", "강심", "발한", "최토"],
        "히드라스티스근 = hydrastine(혈관수축·자궁지혈) + berberine(항미생물·고미건위)",
        why={"혈관수축": "hydrastine(hydrastinine이 더 셈)", "자궁지혈": "hydrastine → 자궁출혈", "항미생물": "berberine",
             "고미건위": "살균성 고미건위제", "사하": "대황", "진해": "백부근", "강심": "부자", "발한": "생강", "최토": "토근"})
_q("hydrastinine", T, "hydrastine보다 혈관수축·지혈 작용이 센, hydrastine의 산화 산물은?", [
    ("hydrastinine", True, "hydrastine 산화 → 더 센 혈관수축"), ("berberine", False, "항미생물"),
    ("canadine", False, "히드라스티스근 protoberberine"), ("palmatine", False, "황련·칼룸바"), ("coptisine", False, "황련"),
], "히드라스티스근: hydrastine → hydrastinine(혈관수축 ↑) / berberine(항미생물)")

# ── 2024-1 ② (29~64번·주7~8). 겹쳐서 뺀 문항: 37(berberine 항말라리아)·46~47(phthalide)·49(gastrodin)·52(창출 기원)·54(자궁지혈)·61(천골)·주7(골격)
group(Y, 29, "Aconitum 기원식물")
T = "29번 · Aconitum"
ACW = {"Aconitum carmichaeli": "오두 → 원뿌리 = 천오, 곁뿌리 = 부자", "Aconitum kusnezoffii": "이삭바꽃 → 초오",
       "Aconitum ciliare": "놋젓가락나물 → 초오", "Aconitum koreanum": "노랑돌쩌귀 → 백부자(관백부자) ⓘ",
       "Quisqualis indica": "사군자 — 구충 ⓘ"}
_q("acsp:천오", T, "천오(Aconiti Tuber)의 기원식물은?", [(k, k == "Aconitum carmichaeli", w) for k, w in ACW.items()],
   "천오·부자 = Aconitum carmichaeli(오두) / 초오 = A. kusnezoffii·A. ciliare")
_q("acsp:초오", T, "기원식물이 Aconitum kusnezoffii(이삭바꽃)인 생약은?", [
    ("초오", True, "A. kusnezoffii·A. ciliare"), ("천오", False, "A. carmichaeli 원뿌리"), ("부자", False, "A. carmichaeli 곁뿌리"),
    ("백부자", False, "A. koreanum ⓘ"), ("승마", False, "Cimicifuga — 같은 미나리아재비과"),
], "천오·부자 = Aconitum carmichaeli(오두) / 초오 = A. kusnezoffii·A. ciliare")

group(Y, 30, "백합 용도·건위 종류")
T = "30번 · 백합"
_q("baekhap", T, "기침·천식·정신불안(진해·거담·진정)에 쓰는 비늘줄기 생약은?", [
    ("백합", True, "참나리 비늘줄기 — 진해·거담·진정"), ("대산", False, "마늘 — alliin·allicin"),
    ("절패모", False, "진해·거담(peimine) — 진정은 아님"), ("맥문동", False, "덩이뿌리 — 자양·진해"), ("지모", False, "뿌리줄기 — 해열·혈당강하"),
], "백합 = 진해·거담·진정")
GW = {"방향성 건위": "목향·백출·창출 — 향 성분", "고미건위": "용담·겐티아나근·황련 — 쓴맛", "신미성 건위": "건강 — 매운맛",
      "점액성 완화": "해당 없음 ⓘ", "수렴성 지사": "지유 — tannin"}
for d, a in [("건강", "신미성 건위"), ("용담", "고미건위"), ("창출", "방향성 건위")]:
    _q(f"gw:{d}", T, f"{d}의 건위 종류는?", [(k, k == a, w) for k, w in GW.items()],
       "방향성 = 목향·백출·창출 / 고미 = 용담·겐티아나·황련 / 신미성(매운맛) = 건강")

group(Y, 31, "인도사목 ester 알칼로이드")
T = "31번 · 인도사목"
_q("rescin", T, "reserpine과 함께 인도사목에 있는 ester 알칼로이드는?", [
    ("rescinnamine", True, "인도사목 — reserpine처럼 혈압강하"), ("pilocarpine", False, "야보란디 — 부교감 흥분 ⓘ"),
    ("shikonin", False, "자근 naphthoquinone"), ("physostigmine", False, "카라발두"), ("strychnine", False, "호미카"),
], "인도사목 = reserpine·rescinnamine(ester alkaloid) → 혈압강하")

group(Y, 35, "원지 효능")
T = "35번 · 원지"
not_rev(T, "원지의 효능", ["진해", "소염", "진정", "거담"], ["사하", "강심", "지혈", "구충", "최토"],
        "원지 = onjisaponin 자극성 거담 + 진해·소염·진정(수면 연장)",
        why={"진해": "맞음", "소염": "맞음", "진정": "수면 연장", "거담": "onjisaponin 자극성 거담", "사하": "대황",
             "강심": "부자", "지혈": "지유", "구충": "빈랑자", "최토": "토근"})

group(Y, 42, "방풍 chromone")
T = "42번 · 방풍"
not_rev(T, "방풍의 chromone 성분", ["ledebouriellol", "hamaudol", "5-O-methylvisamminol", "cimifugin"],
        ["falcarindiol", "decursin", "ligustilide", "saikosaponin a", "baicalin"],
        "방풍 chromone = cimifugin·ledebouriellol·5-O-methylvisamminol·hamaudol",
        why={"ledebouriellol": "방풍 chromone", "hamaudol": "방풍 chromone", "5-O-methylvisamminol": "방풍 chromone",
             "cimifugin": "방풍 chromone(승마에도)", "falcarindiol": "해방풍 polyacetylene", "decursin": "참당귀 coumarin",
             "ligustilide": "천궁·일당귀 phthalide", "saikosaponin a": "시호 saponin", "baicalin": "황금 flavone"})

group(Y, 43, "백출 효능")
T = "43번 · 백출"
not_rev(T, "백출의 효능", ["안태", "이뇨", "혈당강하", "지한"], ["혈압상승", "사하", "최토", "구충", "거담"],
        "백출 = 방향성 건위·이뇨·지한·진정·혈당강하·안태",
        why={"안태": "임신 유지 — 백출 특징", "이뇨": "맞음", "혈당강하": "맞음", "지한": "땀 멈춤", "혈압상승": "틀림",
             "사하": "대황", "최토": "토근", "구충": "빈랑자", "거담": "길경"})

group(Y, "44·48", "우슬 성분·과")
T = "44·48번 · 우슬"
not_rev(T, "우슬의 지표성분", ["inokosterone", "ecdysterone"], ["liquiritin", "valerianone", "glycyrrhizin", "paeoniflorin", "berberine"],
        "우슬 지표 = inokosterone·ecdysterone(ecdysteroid)",
        why={"inokosterone": "우슬 ecdysteroid", "ecdysterone": "우슬 ecdysteroid(20-hydroxyecdysone)", "liquiritin": "감초 flavanone",
             "valerianone": "길초근 sesquiterpenoid ⓘ", "glycyrrhizin": "감초 saponin", "paeoniflorin": "작약", "berberine": "황련"})
_q("ecdy", T, "우슬의 inokosterone·ecdysterone은 어느 계열인가?", [
    ("ecdysteroid", True, "곤충 탈피호르몬과 같은 steroid"), ("triterpene saponin", False, "감초·길경"),
    ("iridoid", False, "지황·차전자"), ("flavanone", False, "감초 liquiritin"), ("sesquiterpenoid", False, "향부자·길초근"),
], "우슬(비름과 Amaranthaceae) = ecdysteroid(inokosterone·ecdysterone)")
fam_auto("44·48번 · 과명", ["우슬", "자근", "천초근", "대황", "목향"])

group(Y, 50, "강황 curcumin")
T = "50번 · 강황"
_q("curcumin", T, "강황의 지표성분은?", [
    ("curcumin", True, "diarylheptanoid 노란 색소"), ("turmerone", False, "강황 정유 — 지표 아님"),
    ("6-gingerol", False, "건강 지표"), ("yakuchinone", False, "익지인 ⓘ"), ("β-eudesmol", False, "창출"),
], "강황 지표 = curcumin / 건강 지표 = 6-gingerol")
_q("gingerol-mark", T, "건강의 지표성분은?", [
    ("6-gingerol", True, "건강 지표"), ("curcumin", False, "강황"), ("turmerone", False, "강황 정유"),
    ("allicin", False, "대산"), ("yakuchinone", False, "익지인 ⓘ"),
], "강황 지표 = curcumin / 건강 지표 = 6-gingerol")
_q("curc-cls", T, "curcumin의 화학 계열은?", [
    ("diarylheptanoid", True, "두 개의 방향족 고리를 7탄소 사슬이 이음"), ("anthraquinone", False, "대황"),
    ("chromone", False, "방풍"), ("phthalide", False, "천궁"), ("flavone", False, "황금"),
], "강황 curcumin = diarylheptanoid(노란 색소)")

group(Y, 51, "대극과 감초")
T = "51번 · 대극"
_q("daeguk", T, "임부 금기이고, 감초와 함께 쓰면 독성이 강해지는 생약은?", [
    ("대극", True, "대극과 — 감초와 상반(독성↑) + 임부 금기"), ("부자", False, "임부 금기지만 감초는 독성을 줄임"),
    ("데리스근", False, "rotenone"), ("백두옹", False, "anemonin"), ("단삼", False, "활혈"),
], "감초 + 대극 = 독성↑ / 감초 + 부자 = 독성↓")
_q("gamcho-buja", T, "부자와 함께 써서 독성을 줄이는 생약은?", [
    ("감초", True, "부자 독성 완화(조화·해독)"), ("대극", False, "감초와 상반"), ("대황", False, "사하"),
    ("황련", False, "berberine"), ("파두", False, "phorbol ester"),
], "감초 + 대극 = 독성↑ / 감초 + 부자 = 독성↓")
latin_names(T, ["대극", "부자", "데리스근", "백두옹", "단삼"])

group(Y, 53, "택사 등 기원식물")
T = "53번 · 기원식물"
fixed(T, [
    ("천남성", "Arisaema amurense", "천남성과"), ("택사", "Alisma orientale", "택사과(질경이택사)"),
    ("세신", "Asarum heterotropoides", "쥐방울덩굴과"), ("천마", "Gastrodia elata", "난초과"), ("천골", "Nuphar japonicum", "수련과(개연꽃)"),
], "기원식물이 {}인 생약은?", lambda a, t: "천남성 Arisaema / 택사 Alisma / 세신 Asarum / 천마 Gastrodia / 천골 Nuphar",
   lambda t: f"plant:{t}")

group(Y, 55, "지모 혈당강하")
T = "55번 · 지모"
_q("anemaran", T, "지모의 혈당강하 성분은?", [
    ("anemaran A", True, "지모 glycan(다당)"), ("mangiferin", False, "지모 지표(xanthone) — 혈당강하 성분은 아님"),
    ("saikosaponin", False, "시호"), ("berberine", False, "황련"), ("sinomenine", False, "방기"),
], "지모: 지표 mangiferin / 혈당강하 anemaran A / 사포닌 timosaponin")
pick("55번 · 반대 방향", "rv24:55", "anemaran A(혈당강하 glycan)를 가진 생약은?", "지모", ["산약", "맥문동", "천문동", "황정"],
     "지모(백합과) = anemaran A", note={"지모": "anemaran A", "산약": "diosgenin·mucin", "맥문동": "ophiopogonin",
     "천문동": "asparagoside", "황정": "다당·saponin"})

group(Y, 59, "창출 방향성 건위")
T = "59번 · 창출"
_q("eudesmol", T, "창출의 방향성 건위 성분은?", [
    ("β-eudesmol·hinesol", True, "창출 정유 sesquiterpenoid"), ("gentiopicroside", False, "용담 고미"),
    ("berberine", False, "황련 고미"), ("6-gingerol", False, "건강 신미"), ("curcumin", False, "강황 색소"),
], "창출 = β-eudesmol·hinesol → 방향성 건위")

group(Y, 64, "칼룸바 효능")
T = "64번 · 칼룸바"
_q("calumba-eff", T, "칼룸바의 효능은?", [
    ("고미건위", True, "쓴맛 → 건위, 정장지사도"), ("구충", False, "빈랑자·비자"), ("혈압강하", False, "인도사목"),
    ("강장", False, "인삼·황기"), ("진해", False, "백부근"),
], "칼룸바 = 고미건위·정장지사")

group(Y, "주8", "strictosidine")
T = "주8번 · 생합성"
_q("strictosidine", T, "tryptamine과 secologanin이 결합해 생기는 monoterpene indole 알칼로이드의 공통 전구체는?", [
    ("strictosidine", True, "strictosidine synthase"), ("secologanin", False, "monoterpene 쪽 재료"),
    ("tryptophan", False, "tryptamine의 원료"), ("reserpine", False, "최종 산물(인도사목)"), ("loganin", False, "secologanin의 전 단계 ⓘ"),
], "tryptamine + secologanin → strictosidine → reserpine·strychnine 등")
_q("strict-rev", T, "strictosidine을 거쳐 만들어지는 알칼로이드는?", [
    ("reserpine", True, "monoterpene indole(인도사목)"), ("berberine", False, "isoquinoline(tyrosine)"),
    ("hyoscyamine", False, "tropane(ornithine)"), ("matrine", False, "quinolizidine(lysine)"), ("arecoline", False, "pyridine(빈랑자)"),
], "tryptamine + secologanin → strictosidine → reserpine·strychnine 등")

# ── 2024-1 ③ 주관식 → 객관식 변형. 겹쳐서 뺀 것: 주4번 sanguiin(지유)·주6번 갈화 라틴명
group(Y, "주1", "근류 생약 과")
T = "주1번 · 과"
root_pool = [d for d in D if LAT[d].split()[-1] in ("Radix", "Rhizoma") or "Radix" in LAT[d]]
for d in ["괄루근", "우슬", "길초근", "목향", "백미", "속단", "울금", "아출", "은시호", "인도사목", "지유", "오약", "자근"]:
    fam_members(T, fl(d), [d], root_pool, f"{fk(d)}({fl(d)}) 근류 = " + "·".join(x for x in MEM[fl(d)] if x in root_pool))

group(Y, "주2", "지표성분 → 생약")
T = "주2번 · 지표성분"
fixed(T, [
    ("kaurenoic acid·continentalic acid", "독활", "독활 — 0.4% 이상"),
    ("nodakenin·decursin·decursinol angelate", "당귀", "참당귀 — 합 6.0% 이상"),
    ("salvianolic acid", "단삼", "단삼 — 4.1% 이상"),
    ("dehydrocostuslactone·costunolide", "목향", "목향 — TLC 표준품"),
    ("stilbene 배당체(THSG)", "하수오", "하수오 — 2,3,5,4′-tetrahydroxystilbene-2-O-glucoside"),
], "{}의 지표성분은?", lambda a, t: "독활 kaurenoic 0.4 / 당귀 decursin 6.0 / 단삼 salvianolic 4.1 / 목향 costunolide / 하수오 THSG",
   lambda t: f"mark:{t}")
PCT = {"0.4% 이상": "독활", "4.1% 이상": "단삼", "6.0% 이상": "당귀(nodakenin+decursin+decursinol angelate)",
       "2.3% 이상": "작약", "0.7% 이상": "지모"}
for d, a in [("독활", "0.4% 이상"), ("단삼", "4.1% 이상"), ("당귀", "6.0% 이상")]:
    _q(f"pct:{d}", T, f"{d}의 지표성분 기준 함량은?", [(k, k == a, v) for k, v in PCT.items()],
       "독활 0.4 / 단삼 4.1 / 당귀 6.0 (작약 2.3 / 지모 0.7)")

group(Y, "주3", "산지")
T = "주3번 · 산지"
REG = {"브라질": "토근", "인도·태국": "인도사목", "동부 아프리카": "칼룸바(모잠비크·마다가스카르)", "유럽": "겐티아나근", "북아메리카": "세네가·히드라스티스근"}
for d, a in [("인도사목", "인도·태국"), ("칼룸바", "동부 아프리카")]:
    _q(f"src24:{d}", T, f"{LAT[d]}의 주산지는?", [(k, k == a, v) for k, v in REG.items()],
       "토근 브라질 / 인도사목 인도·태국 / 칼룸바 동부 아프리카 / 겐티아나 유럽 / 세네가 북아메리카")

group(Y, "주4", "구조식 성분 → 생약")
T = "주4번 · 구조식"
_q("rotenoid", T, "데리스근 rotenone의 성분 계열은?", [
    ("rotenoid(isoflavonoid 유래)", True, "데리스근 — 살충"), ("quinolizidine 알칼로이드", False, "고삼 matrine"),
    ("isoflavonoid C-배당체", False, "갈근 puerarin"), ("triterpene saponin", False, "감초 glycyrrhizin"), ("coumarin", False, "참당귀 decursin"),
], "콩과: 데리스근 rotenone(rotenoid) / 고삼 matrine / 갈근 puerarin / 황기 astragaloside / 감초 glycyrrhizin")
_q("astragaloside", T, "astragaloside(saponin)·formononetin을 가진 콩과 생약은?", [
    ("황기", True, "보기·지한"), ("갈근", False, "puerarin"), ("감초", False, "glycyrrhizin"),
    ("고삼", False, "matrine"), ("데리스근", False, "rotenone"),
], "콩과: 데리스근 rotenone(rotenoid) / 고삼 matrine / 갈근 puerarin / 황기 astragaloside / 감초 glycyrrhizin")
_q("epoxide", T, "지황 catalpol과 현삼 harpagide를 구조로 구별하는 점은?", [
    ("catalpol에는 epoxide 고리가 있다", True, "catalpol = epoxide 있는 iridoid / harpagide = 없음"),
    ("harpagide에만 당이 붙어 있다", False, "둘 다 iridoid 배당체"),
    ("catalpol은 secoiridoid다", False, "secoiridoid = 용담 gentiopicroside"),
    ("harpagide는 알칼로이드다", False, "iridoid 배당체"),
    ("catalpol에는 질소가 있다", False, "질소 없음"),
], "catalpol(지황) = epoxide 있는 iridoid / harpagide(현삼) = 없음 / gentiopicroside(용담) = secoiridoid")

group(Y, "주5", "심장독성")
T = "주5번 · 심장독"
_q("anemonin", T, "강한 심장독 anemonin을 가진 미나리아재비과 생약은?", [
    ("백두옹", True, "할미꽃 — anemonin 심장독"), ("세신", False, "aristolochic acid — 신장독"),
    ("괄루근", False, "trichosanthin — 임부 금기"), ("황련", False, "berberine"), ("자근", False, "shikonin"),
], "심장독: 백두옹 anemonin / 부자·천오·초오 aconitine(부정맥)")
latin_names(T, ["백두옹", "세신", "괄루근", "황련", "자근"])

# ════════════════════════════════════════════════════════════
# ════════════════════════════════════════════════════════════
# 2023-2 기말 (2026-12-20). 2025-2·2024-1과 겹치는 문항은 묶음을 만들지 않음 — 목록은 docs/PASTEXAM_VARIANTS.md 8-2.
Y = "23-2"
group(Y, "4·5", "산약·전호 기원식물")
T = "4·5번 · 기원식물"
_q("sanyak-pl", T, "산약(Dioscoreae Rhizoma)의 기원식물 2개로 옳은 것은?", [
    ("Dioscorea batatas · D. japonica", True, "마 · 참마"), ("Dioscorea tokoro · D. nipponica", False, "도코로마 · 부채마 — 산약 아님 ⓘ"),
    ("Dioscorea batatas · D. nipponica", False, "D. nipponica(부채마)는 diosgenin 원료 ⓘ"),
    ("Dioscorea japonica · D. tokoro", False, "D. tokoro(도코로마)는 산약 아님 ⓘ"),
    ("Dioscorea nipponica · D. tokoro", False, "둘 다 산약 아님"),
], "산약 = Dioscorea batatas(마)·D. japonica(참마)")
_q("jeonho-pl", T, "전호(Peucedani Radix)의 기원식물 2개로 옳은 것은?", [
    ("Angelica decursiva · Peucedanum praeruptorum", True, "바디나물 · 백화전호"),
    ("Angelica acutiloba · Angelica decursiva", False, "A. acutiloba = 일당귀"),
    ("Angelica gigas · Peucedanum praeruptorum", False, "A. gigas = 참당귀"),
    ("Angelica dahurica · Angelica decursiva", False, "A. dahurica = 백지"),
    ("Ostericum koreanum · Peucedanum praeruptorum", False, "O. koreanum = 강활"),
], "전호 = Angelica decursiva(바디나물)·Peucedanum praeruptorum(백화전호)")
fixed(T, [
    ("전호", "Peucedanum praeruptorum", "산형과(백화전호)"), ("일당귀", "Angelica acutiloba", "산형과"),
    ("강활", "Ostericum koreanum", "산형과"), ("백지", "Angelica dahurica", "산형과(구릿대)"), ("당귀", "Angelica gigas", "산형과(참당귀)"),
], "기원식물이 {}인 생약은?", lambda a, t: "전호 A. decursiva·P. praeruptorum / 일당귀 A. acutiloba / 강활 Ostericum / 백지 A. dahurica / 당귀 A. gigas",
   lambda t: f"plant:{t}")

group(Y, 10, "덩이뿌리 vs 뿌리줄기")
T = "10번 · 약용부위"
_q("ulgeum-part", T, "Curcuma longa에서 덩이뿌리(괴근)를 약용 부위로 쓰는 생약은?", [
    ("울금", True, "덩이뿌리"), ("강황", False, "같은 C. longa의 뿌리줄기"), ("아출", False, "봉아출 뿌리줄기"),
    ("생강", False, "뿌리줄기"), ("건강", False, "말린 뿌리줄기"),
], "울금 = 덩이뿌리 / 강황·아출·생강 = 뿌리줄기")

group(Y, 12, "삼릉 금기")
T = "12번 · 삼릉"
_q("samreung-contra", T, "임부와 월경량이 많은 가임기 여성에게 금기인 생약은?", [
    ("삼릉", True, "통경·구어혈 → 출혈↑"), ("갈근", False, "장기 복용해도 비교적 안전"),
    ("천화분", False, "괄루근 가루 — 임부 금기(trichosanthin)지만 월경량과는 무관"), ("울금", False, "임부 주의 — 금기까지는 아님"),
    ("백출", False, "안태 — 오히려 임신 유지"),
], "삼릉 = 통경·구어혈 → 임부·월경과다 금기 / 백출 = 안태")

group(Y, 16, "삼칠 성분")
T = "16번 · 삼칠"
fixed(T, [
    ("notoginsenoside", "삼칠의 활혈(혈전용해) dammarane saponin", "t-PA↑ → 혈전용해"),
    ("dencichine", "삼칠의 지혈 아미노산 ⓘ", "dammarane 아님"),
    ("cimifugin", "방풍·승마의 chromone", "chromone"),
    ("onjisaponin", "원지의 거담 saponin", "oleanane 계열"),
], "{}은?", lambda a, t: "삼칠: 활혈 notoginsenoside(dammarane) / 지혈 dencichine", lambda t: f"r16:{t[:10]}")
_q("dammarane", T, "삼칠 notoginsenoside·인삼 ginsenoside의 aglycone 골격은?", [
    ("dammarane", True, "4환 triterpene — 인삼·삼칠(두릅나무과)"), ("oleanane", False, "감초 glycyrrhetinic acid·원지"),
    ("spirostane", False, "산약 diosgenin(steroid)"), ("abietane", False, "단삼 tanshinone(diterpene)"), ("cycloartane", False, "승마"),
], "두릅나무과 인삼·삼칠 = dammarane saponin")

group(Y, 17, "강황 효능")
T = "17번 · 강황"
not_rev(T, "강황 curcumin의 작용", ["항혈소판", "간세포 보호", "이담", "소염"], ["사하", "최토", "강심", "진해", "발한"],
        "curcumin = 이담·간보호·항염증(COX-2)·항혈소판",
        why={"항혈소판": "curcumin — 혈소판 응집 억제 ⓘ", "간세포 보호": "curcumin", "이담": "담즙 분비 촉진", "소염": "NF-κB·COX-2 억제",
             "사하": "대황", "최토": "토근", "강심": "부자", "진해": "백부근", "발한": "생강"})

group(Y, 23, "백출 정유")
T = "23번 · 백출"
_q("atractylon", T, "백출의 방향성 건위 정유 성분으로 교재에 나온 것은?", [
    ("atractylon", True, "백출 정유(창출에도 있음) — 방향성 건위"), ("gentiopicroside", False, "용담 — 고미건위"),
    ("6-shogaol", False, "건강 — 매운맛"), ("costunolide", False, "목향 sesquiterpene lactone"), ("curcumin", False, "강황 색소"),
], "백출 = atractylon(방향성 건위)·안태 / 창출 = β-eudesmol·hinesol")

group(Y, "27·40", "하수오·지황 성분")
T = "27·40번 · 성분"
not_rev(T, "하수오의 성분", ["physcion", "lecithin", "emodin", "THSG(stilbene 배당체)"], ["emetine", "astragaloside", "catalpol", "berberine", "aconitine"],
        "하수오 = anthraquinone(physcion·emodin) + lecithin 3.7% + THSG(지표)",
        why={"physcion": "anthraquinone", "lecithin": "3.7% — 신경 강장", "emodin": "anthraquinone", "THSG(stilbene 배당체)": "지표성분",
             "emetine": "토근", "astragaloside": "황기", "catalpol": "지황", "berberine": "황련", "aconitine": "부자"})
_q("lecithin", T, "lecithin을 3.7%가량 가져 신경 강장에 쓰는 마디풀과 생약은?", [
    ("하수오", True, "Polygonum multiflorum"), ("대황", False, "마디풀과지만 sennoside(사하)"), ("황기", False, "콩과"),
    ("지황", False, "현삼과"), ("인삼", False, "두릅나무과"),
], "하수오 = physcion·emodin + lecithin")
_q("manninotriose", T, "생지황을 쪄서 숙지황을 만들 때 stachyose가 분해되어 생기는 당은?", [
    ("manninotriose", True, "stachyose → manninotriose(숙지황에 많음)"), ("sucrose", False, "이당 — 가공 산물 아님"),
    ("5-HMF", False, "당이 열분해된 furan 화합물(지표) — 당 아님"), ("catalpol", False, "iridoid — 가공하면 줄어듦"),
    ("rehmannioside", False, "iridoid 배당체"),
], "생지황 stachyose ↓ → 숙지황 manninotriose·5-HMF ↑")

group(Y, "28·52", "알칼로이드 계열")
T = "28·52번 · 알칼로이드"
fixed(T, [
    ("quinolizidine", "matrine(고삼)", "lysine 유래"), ("piperidine", "lobeline ⓘ", "로벨리아"), ("pyrrolidine", "hygrine ⓘ", "코카"),
    ("imidazole", "pilocarpine ⓘ", "야보란디"), ("tropane", "scopolamine(스코폴리아근)", "ornithine 유래"),
], "{}의 알칼로이드 계열은?", lambda a, t: "matrine quinolizidine / lobeline piperidine / hygrine pyrrolidine / pilocarpine imidazole / scopolamine tropane",
   lambda t: f"alk:{t[:10]}")

group(Y, 31, "용담 약리")
T = "31번 · 용담"
not_rev(T, "용담의 약리작용", ["고미건위", "해열", "항염증"], ["항부정맥", "사하", "강심", "지혈", "최토"],
        "용담 gentiopicroside = 고미건위·해열·항염증 / 항부정맥 = 고삼",
        why={"고미건위": "gentiopicroside 쓴맛", "해열": "맞음", "항염증": "gentiopicroside", "항부정맥": "고삼 matrine",
             "사하": "대황", "강심": "부자", "지혈": "지유", "최토": "토근"})

group(Y, 38, "tanshinone 골격")
T = "38번 · 단삼"
_q("tanshin-cls", T, "단삼 tanshinone의 terpene 계열은?", [
    ("diterpene", True, "C20 abietane — diterpene quinone"), ("monoterpene", False, "작약 paeoniflorin"),
    ("sesquiterpene", False, "향부자 cyperene·목향 costunolide"), ("triterpene", False, "saikosaponin·glycyrrhizin"),
    ("coumarin", False, "참당귀 decursin — terpene 아님"),
], "단삼 tanshinone = abietane diterpene quinone")

group(Y, 39, "백두옹 성분")
T = "39번 · 백두옹"
fixed(T, [
    ("deoxypodophyllotoxin", "백두옹의 항암·혈관신생 억제 lignan", "세포독성"),
    ("anemonin", "백두옹의 강한 심장독", "대량 → 심장 정지"),
    ("ranunculin", "anemonin의 전구 배당체", "→ protoanemonin → anemonin"),
    ("pulsatillic acid", "백두옹의 triterpene", "triterpene"),
], "{}은?", lambda a, t: "백두옹: deoxypodophyllotoxin(항암) / anemonin(심장독) ← ranunculin", lambda t: f"r39:{t[:10]}")

group(Y, 41, "현삼 뇌신경 보호")
T = "41번 · 현삼"
_q("buergeriside", T, "현삼에 있으며 뇌신경 보호·기억력 개선 작용이 있는 phenylpropanoid는?", [
    ("buergeriside A₁", True, "현삼"), ("lecithin", False, "하수오"), ("aescin", False, "마로니에 saponin ⓘ"),
    ("silymarin", False, "밀크시슬 간보호 ⓘ"), ("icariin", False, "음양곽 ⓘ"),
], "현삼 = buergeriside·harpagoside·p-methoxycinnamic acid → 뇌신경 보호")

group(Y, "42·50", "기원식물 학명")
T = "42·50번 · 기원식물"
fixed(T, [
    ("승마", "Cimicifuga heracleifolia", "미나리아재비과(눈빛승마)"), ("용담", "Gentiana scabra", "용담과"),
    ("히요스엽", "Hyoscyamus niger", "가지과(사리풀) ⓘ"), ("자근", "Lithospermum erythrorhizon", "지치과(지치)"),
    ("지유", "Sanguisorba officinalis", "장미과(오이풀)"),
], "기원식물이 {}인 생약은?", lambda a, t: "승마 Cimicifuga / 용담 Gentiana scabra / 히요스 Hyoscyamus / 자근 Lithospermum / 지유 Sanguisorba",
   lambda t: f"plant:{t}")
fixed(T, [
    ("속단", "Dipsacus asperoides", "산토끼꽃과(천속단)"), ("진교", "Gentiana macrophylla", "용담과"),
    ("오약", "Lindera strychnifolia", "녹나무과"), ("노근", "Phragmites communis", "벼과(갈대)"),
    ("한속단", "Phlomis umbrosa", "꿀풀과 — 이름만 속단"),
], "기원식물이 {}인 생약은?", lambda a, t: "속단 Dipsacus / 한속단 Phlomis / 진교 Gentiana macrophylla / 오약 Lindera / 노근 Phragmites",
   lambda t: f"plant:{t}")

group(Y, 55, "인삼 PPT vs PPD")
T = "55번 · 인삼"
_q("ppt", T, "인삼 ginsenoside 중 protopanaxatriol(PPT)계 대표 성분은?", [
    ("ginsenoside Rg₁", True, "PPT계 — 중추 흥분·피로 회복"), ("ginsenoside Rb₁", False, "PPD계 — 중추 억제"),
    ("ginsenoside Rc", False, "PPD계"), ("ginsenoside Ro", False, "oleanane계 ⓘ"), ("notoginsenoside R₁", False, "삼칠"),
], "PPT(Rg₁·Re) = 중추 흥분·피로 회복, 당은 C6·C20 / PPD(Rb₁·Rc) = 중추 억제, 당은 C3·C20")
_q("ppt-cns", T, "PPT계(Rg군)와 PPD계(Rb군)의 중추 작용으로 옳은 것은?", [
    ("Rg군 흥분 · Rb군 억제", True, "PPT 흥분 / PPD 억제"), ("Rg군 억제 · Rb군 흥분", False, "반대"),
    ("둘 다 억제", False, "Rg군은 흥분"), ("둘 다 흥분", False, "Rb군은 억제"), ("둘 다 중추 작용 없음", False, "있음"),
], "PPT(Rg₁·Re) = 중추 흥분·피로 회복, 당은 C6·C20 / PPD(Rb₁·Rc) = 중추 억제, 당은 C3·C20")
_q("ppt-sugar", T, "PPT계 ginsenoside에서 당이 붙는 위치는?", [
    ("C6·C20", True, "PPT — C6-OH가 있음"), ("C3·C20", False, "PPD계"), ("C3만", False, "oleanane계 등 ⓘ"),
    ("C12만", False, "해당 없음"), ("C3·C6·C20 모두", False, "해당 없음"),
], "PPT(Rg₁·Re) = 중추 흥분·피로 회복, 당은 C6·C20 / PPD(Rb₁·Rc) = 중추 억제, 당은 C3·C20")

group(Y, "실습", "정색반응·DPPH")
T = "실습 · 정색반응"
fixed(T, [
    ("Baudouin 반응", "참기름 lignan(sesamolin) + 염산·sucrose → 붉은색", "lignan"),
    ("Dragendorff 시약", "alkaloid(방기·황백·현호색·고삼) → 등황색 침전", "alkaloid"),
    ("Shinoda 반응(Mg + 염산)", "flavonoid(황금) → 적색", "flavonoid"),
    ("거품 시험", "saponin(물과 세게 흔들어 확인)", "saponin — 오래 남는 거품"),
], "{}을 확인하는 반응은?", lambda a, t: "Baudouin = 참기름 lignan / Dragendorff = alkaloid / Shinoda = flavonoid / 거품 = saponin / Bornträger = anthraquinone",
   lambda t: f"lab:{t[:10]}")
_q("dpph", T, "DPPH assay에서 보라색 DPPH radical이 항산화 물질과 반응하면?", [
    ("옅은 노란색으로 변하고 517 nm 흡광도가 줄어든다", True, "radical 소거 → 탈색"),
    ("빨간색으로 변하고 517 nm 흡광도가 늘어난다", False, "반대"), ("파란색으로 변하고 595 nm에서 잰다", False, "Bradford(단백질 정량)"),
    ("무색으로 변하고 260 nm에서 잰다", False, "핵산 정량"), ("색 변화 없이 거품이 생긴다", False, "saponin 거품 시험"),
], "DPPH(보라) + 항산화 물질 → 옅은 노란색, 517 nm 흡광도 ↓")

Y = "23-1"
group(Y, "1", "과명")
T = "1번 · 과명"
for ds in ["감초 고삼 갈근 한속단 당삼", "강활 일당귀 천오 초오 독활", "진교 겐티아나근 은시호 괄루근 백미",
           "길초근 오약 우슬 울금 속단", "칼룸바 세신 하수오 목향 현삼"]:
    fam_auto(T, ds.split())
_q("sokdan-2fam", T, "이름에 '속단'이 들어가는 두 생약의 과로 옳은 것은?", [
    ("한속단 꿀풀과 · 속단 산토끼꽃과", True, "한속단 Phlomis umbrosa / 속단 Dipsacus asperoides"),
    ("한속단 산토끼꽃과 · 속단 꿀풀과", False, "반대"), ("둘 다 산토끼꽃과", False, "한속단은 꿀풀과"),
    ("한속단 현삼과 · 속단 산토끼꽃과", False, "현삼과 = 지황·현삼"), ("한속단 꿀풀과 · 속단 마타리과", False, "마타리과 = 길초근"),
], "한속단 = 꿀풀과(Phlomis) / 속단 = 산토끼꽃과(Dipsacus)")
latin_names(T, "한속단 속단 당삼 백미 오약".split())
latin_names(T, "은시호 시호 길초근 진교 괄루근".split())

group(Y, "2", "지표성분·함량")
T = "2번 · 지표성분"
fixed(T, [
    ("puerarin·daidzin", "갈근", "갈근 — puerarin 2.0% + daidzin 0.3% 이상(isoflavone)"),
    ("glycyrrhizin·liquiritigenin", "감초", "감초 — glycyrrhizin 2.5% + liquiritigenin 0.7% 이상"),
    ("oxymatrine·matrine", "고삼", "고삼 — 합 1.0% 이상(quinolizidine)"),
    ("furanocoumarin 3종(imperatorin 등)", "백지", "백지 — 합 0.7% 이상(furanocoumarin)"),
    ("baicalin·baicalein·wogonin", "황금", "황금 — 합 10.0% 이상(flavone)"),
], "{}의 지표성분은?", lambda a, t: "갈근 puerarin 2.0 / 감초 glycyrrhizin 2.5 / 고삼 matrine 1.0 / 백지 furanocoumarin 0.7 / 황금 baicalin 10.0",
   lambda t: f"mark:{t}")
fixed(T, [
    ("saikosaponin a", "시호", "시호 — 0.3% 이상"),
    ("총 alkaloid(aconitine으로서)", "부자", "부자 — 0.5% 이상"),
    ("총 alkaloid(reserpine으로서)", "인도사목", "인도사목 — 0.8% 이상"),
    ("ginsenoside Rg₁·Rb₁", "인삼", "인삼·홍삼 — Rg₁ 0.10% + Rb₁ 0.20% 이상"),
    ("stilbene 배당체(THSG)·emodin·physcion", "하수오", "하수오 — THSG 0.75% + emodin·physcion 0.10% 이상"),
], "{}의 지표성분은?", lambda a, t: "시호 saikosaponin a 0.3 / 부자 aconitine 0.5 / 인도사목 reserpine 0.8 / 인삼 Rg₁ 0.10·Rb₁ 0.20 / 하수오 THSG 0.75",
   lambda t: f"mark:{t}")
PCT1 = {"0.3% 이상": "시호 saikosaponin a", "0.5% 이상": "부자 총 alkaloid", "0.8% 이상": "인도사목 총 alkaloid",
        "1.0% 이상": "고삼 oxymatrine + matrine", "10.0% 이상": "황금 baicalin + baicalein + wogonin"}
for d, a in [("고삼", "1.0% 이상"), ("황금", "10.0% 이상"), ("인도사목", "0.8% 이상"), ("부자", "0.5% 이상"), ("시호", "0.3% 이상")]:
    _q(f"pct:{d}", T, f"{d}의 지표성분 기준 함량은?", [(k, k == a, v) for k, v in PCT1.items()],
       "시호 0.3 / 부자 0.5 / 인도사목 0.8 / 고삼 1.0 / 황금 10.0")
PCT2 = {"2.0% 이상": "갈근 puerarin", "2.5% 이상": "감초 glycyrrhizin", "0.7% 이상": "백지 furanocoumarin 합",
        "0.75% 이상": "하수오 THSG", "0.20% 이상": "인삼 ginsenoside Rb₁"}
for d, a in [("감초", "2.5% 이상"), ("갈근", "2.0% 이상"), ("백지", "0.7% 이상"), ("하수오", "0.75% 이상")]:
    _q(f"pct:{d}", T, f"{d}의 지표성분 기준 함량은?", [(k, k == a, v) for k, v in PCT2.items()],
       "갈근 puerarin 2.0 / 감초 glycyrrhizin 2.5 / 백지 0.7 / 하수오 THSG 0.75 / 인삼 Rb₁ 0.20·Rg₁ 0.10")

group(Y, "3", "산지")
T = "3번 · 산지"
REG1 = {"말레이반도·수마트라": "데리스근", "브라질": "토근", "인도·태국": "인도사목",
        "동부 아프리카": "칼룸바", "북아메리카": "세네가"}
_q("src24:데리스근", T, f"{LAT['데리스근']}의 주산지는?", [(k, k == "말레이반도·수마트라", v) for k, v in REG1.items()],
   "데리스근 말레이반도·수마트라 / 토근 브라질 / 인도사목 인도 / 칼룸바 동부 아프리카 / 세네가 북아메리카")
_q("src-rev:데리스근", T, "주산지가 말레이반도·수마트라·보르네오·대만인 생약은?", [
    ("데리스근", True, "콩과 Derris — rotenone 살충"), ("토근", False, "브라질"), ("인도사목", False, "인도·태국"),
    ("칼룸바", False, "동부 아프리카"), ("세네가", False, "북아메리카"),
], "데리스근 말레이반도·수마트라 / 토근 브라질 / 인도사목 인도 / 칼룸바 동부 아프리카 / 세네가 북아메리카")

group(Y, "4", "구조식 성분 → 생약")
T = "4번 · 구조식"
_q("acteoside", T, "phenylethanoid 배당체 verbascoside(= acteoside)를 대표 성분으로 가진 생약은?", [
    ("한속단", True, "꿀풀과 Phlomis umbrosa"), ("속단", False, "산토끼꽃과 — iridoid·asperosaponin"),
    ("단삼", False, "꿀풀과지만 대표는 tanshinone"), ("황금", False, "꿀풀과지만 대표는 baicalin"), ("현삼", False, "현삼과 — harpagide"),
], "한속단 = acteoside(phenylethanoid) / 속단 = asperosaponin")
_q("tenuifolin", T, "onjisaponin의 prosapogenin인 tenuifolin을 가진 생약은?", [
    ("원지", True, "원지과 Polygala tenuifolia"), ("세네가", False, "같은 원지과 — senegin·methyl salicylate"),
    ("길경", False, "platycodin"), ("감초", False, "glycyrrhizin"), ("시호", False, "saikosaponin"),
], "원지 = onjisaponin → tenuifolin / 세네가 = senegin·methyl salicylate")

group(Y, "9", "홍삼 특유 성분")
T = "9번 · 홍삼"
_q("redginseng", T, "인삼을 쪄서 홍삼을 만들 때 새로 생기는 ginsenoside는?", [
    ("ginsenoside Rg₃·Rh₂", True, "찔 때 당이 떨어지거나 이성질화 → 홍삼 특유"),
    ("ginsenoside Rb₁·Rc", False, "PPD계 — 수삼·백삼에 원래 있음"), ("ginsenoside Rg₁·Re", False, "PPT계 — 원래 있음"),
    ("notoginsenoside R₁", False, "삼칠"), ("malonyl-ginsenoside", False, "수삼에 있다가 가열로 분해됨 ⓘ"),
], "홍삼 = 찌기 → Rg₃·Rh₂·20(R)-Rg₂ 생김")

group(Y, "14", "알칼로이드 총론")
T = "14번 · 알칼로이드"
_q("true-alk", T, "True alkaloid의 특징으로 옳은 것은?", [
    ("아미노산에서 유래, 염기성, 질소가 헤테로고리 안", True, "true alkaloid"),
    ("아미노산에서 유래, 질소가 고리 밖", False, "protoalkaloid(ephedrine 등) ⓘ"),
    ("아미노산이 아닌 terpene·steroid에서 유래", False, "pseudoalkaloid(aconitine 등) ⓘ"),
    ("산성, 질소가 없음", False, "alkaloid 아님"), ("중성, 당과 결합한 배당체", False, "배당체 설명"),
], "true = 아미노산 유래·염기성·N 헤테로고리 / proto = N 고리 밖 / pseudo = 아미노산 아님")
_q("mayer", T, "Dragendorff와 함께 alkaloid를 침전으로 검출하는 것은?", [
    ("Mayer 시약", True, "HgCl₂ + KI → 흰색 침전"), ("Bornträger 반응", False, "anthraquinone"),
    ("Shinoda 반응", False, "flavonoid"), ("Liebermann-Burchard 반응", False, "steroid·triterpene"), ("Baudouin 반응", False, "참기름 lignan"),
], "alkaloid 검출 = Dragendorff(등황) · Mayer(흰색)")

Y = "22-2"
group(Y, "3", "카라발두 별명")
T = "3번 · 카라발두"
_q("ordeal", T, "'Ordeal bean(시죄두)'이라 불리는 생약의 기원식물은?", [
    ("Physostigma venenosum", True, "카라발두 — physostigmine(AChE 억제)"), ("Strychnos nux-vomica", False, "호미카 — strychnine"),
    ("Myristica fragrans", False, "육두구"), ("Coffea arabica", False, "커피두"), ("Areca catechu", False, "빈랑자 — arecoline"),
], "Ordeal bean = 카라발두(Physostigma venenosum) — physostigmine")
group(Y, "16", "대풍자 성분")
T = "16번 · 대풍자"
not_rev(T, "대풍자의 성분", ["hydnocarpin", "gorlic acid"], ["palmitic acid", "myristicin", "ricinoleic acid", "coixenolide", "linamarin"],
        "대풍자 = cyclopentenyl 지방산(hydnocarpic·chaulmoogric·gorlic acid) + flavolignan hydnocarpin",
        why={"hydnocarpin": "flavolignan", "gorlic acid": "cyclopentenyl 지방산", "palmitic acid": "흔한 포화지방산 — 대풍자 특유 아님",
             "myristicin": "육두구 환각", "ricinoleic acid": "피마자유 ⓘ", "coixenolide": "의이인 항암", "linamarin": "아마인 청산배당체"})
group(Y, "22", "파두 독성 단백")
T = "22번 · 파두"
_q("crotin", T, "파두의 용혈성 독성 단백질은?", [
    ("crotin", True, "용혈 독성 단백 — 발암 성분은 phorbol ester"), ("ricin", False, "피마자 독성 단백 ⓘ"),
    ("trichosanthin", False, "괄루근 유산 유발 단백"), ("abrin", False, "상사자 ⓘ"), ("phorbol ester", False, "파두 발암 촉진제 — 단백질 아님"),
], "파두: crotin = 용혈 단백 / phorbol ester = 발암 촉진")
group(Y, "35", "황기 용도")
T = "35번 · 황기"
_q("hwanggi-use", T, "소아 키 성장과 노인 강장약에 주로 쓰는 콩과 생약은?", [
    ("황기", True, "보기(補氣)·지한 — 보중익기탕"), ("갈근", False, "해열·해기"), ("감초", False, "완화·조화"),
    ("고삼", False, "청열·조습"), ("우슬", False, "비름과 — 활혈·강근골"),
], "황기 = 보기·강장(소아 성장·노인) / astragaloside·formononetin")

Y = "21-2"
group(Y, "3", "법제 필수")
T = "3번 · 법제"
_q("beopje-must", T, "다음 중 반드시 법제해서 써야 하는 생약이 아닌 것은?", [
    ("세신", True, "법제 대상 아님 — 지상부(aristolochic acid) 혼입이 주의점"), ("부자", False, "소금으로 법제"),
    ("천오", False, "감초·검은콩과 5시간 이상 끓임"), ("초오", False, "반드시 법제"), ("반하", False, "생강·백반으로 법제 ⓘ"),
], "법제 필수 = 부자·천오·초오(aconitine 가수분해) / 세신은 지상부 제거")
group(Y, "8", "polyacetylene")
T = "8번 · polyacetylene"
_q("polyacetylene", T, "이중결합과 삼중결합이 반복되며 인진호 capillin·일당귀 falcarindiol이 속하는 계열은?", [
    ("polyacetylene", True, "국화과·미나리과·두릅나무과에 많음"), ("phthalide", False, "일당귀 ligustilide — 삼중결합 반복 아님"),
    ("coumarin", False, "참당귀 decursin"), ("sesquiterpene lactone", False, "목향 costunolide"), ("chromone", False, "방풍·승마"),
], "polyacetylene = C≡C 반복 — 인진호 capillin · 일당귀 falcarindiol · 해방풍")

Y = "20-2"
group(Y, "23", "한자명")
T = "23번 · 한자명"
_q("hanja:보골지", T, "보골지(Psoraleae Semen)의 한자명은?", [
    ("補骨脂", True, "보골지 — 뼈를 보한다"), ("骨碎補", False, "골쇄보 ⓘ"), ("地骨皮", False, "지골피(구기자 뿌리껍질) ⓘ"),
    ("白芷", False, "백지"), ("決明子", False, "결명자"),
], "Psoraleae Semen = 補骨脂(보골지)")

# 답 단어 노출 (2026-12-20 사용자: "timosaponin의 계열 → Saponin"처럼 답 단어가 지문에 있으면 안 됨).
# 답의 단어(영문 4자+, 한글 2자+)가 지문에 들어 있고 어느 오답에도 없으면 경고 → 지문을 고친다.
LEAK_STOP = {"생약", "성분", "계열", "작용", "배당체", "glycoside", "alkaloid", "이상", "없음", "같은", "모두", "으로"}
def leak(q):
    stem = _re.sub(r"^\[[^\]]*\] ", "", q["question"]).lower()
    a = q["answer"]; wr = [c.lower() for c in q["choices"] if c != a]
    ts = {t.lower().strip("-") for t in _re.findall(r"[A-Za-z][A-Za-z\-]{3,}|[가-힣]{2,}", a)} - LEAK_STOP
    return [t for t in ts if t in stem and not any(t in w for w in wr)]

# 겹침 제거 (2026-12-20 사용자: "겹치는 내용들은 다 빼줘"). 같은 사실 {생약, 성질}을 다른 족보 문항(연도+번호) 묶음에서
# 이미 물었으면 뒤의 것을 뺀다 — 같은 방향(정답 같고 지문 단어 75%+ 겹침)이든 반대 방향(서로의 답이 서로의 지문에)이든.
# 같은 족보 문항 묶음 안의 반대 방향 변형도 뺀다(2026-12-20 사용자: "중복 다 지워줘도 될듯"). 자동 판정이 틀린 것은 DUP_KEEP(지문 일부)에 적는다.
DUP_STOP = set("다음 중 것은 옳은 생약 생약은 생약의 성분 성분은 계열 계열은 대한 설명 설명으로 해당하는 해당하 주성분 주성분이 한자명이 가진 쓰는 기원식물 기원식물은 기원식물로 효능 효능은 작용 약리작용 아닌".split())
DUP_KEEP = ["덩이뿌리(괴근)를 약용 부위로"]   # 울금: 기원식물(25-2)과 다른 사실(약용부위)
def _dtoks(x):
    x = _re.sub(r"^\[[^\]]*\] ", "", x); out = set()
    for t in _re.findall(r"[A-Za-z0-9][A-Za-z0-9\-₀-₉]{2,}|[가-힣]{2,}", x):
        t = _re.sub(r"(은|는|이|가|을|를|의|에|로|으로|과|와|에서|이고|인)$", "", t) if _re.match("[가-힣]", t) else t.lower()
        if len(t) >= 2 and t not in DUP_STOP: out.add(t)
    return out
_dnorm = lambda x: _re.sub(r"\s*\(.*?\)", "", x).strip().lower()
OPP_RE = _re.compile(r"\] 다음 중 (.+)에 대한 설명으로 옳은 것은\?$|\] '(.*)'에 해당하는 생약은\?$|\] (.+)의 기원식물로 옳은 것은\?$")
def dedupe():
    kept, dropped = [], 0
    for yr, lab, qs in GROUPS:
        gid = (yr, lab.split("번")[0]); keep = []
        for q in qs:
            tk = _dtoks(q["question"]) | _dtoks(q["answer"]); a = _dnorm(q["answer"]); st = q["question"].lower()
            dup = None
            if not any(k in q["question"] for k in DUP_KEEP):
                m = OPP_RE.search(q["question"])
                if m:   # 반대 방향 문형: 대상(생약 등)을 답으로 하고 이 문항의 답이 지문에 있는 문항이 이미 있으면 중복
                    tgt = _dnorm(next(x for x in m.groups() if x))
                    dup = next((q2 for _, _, a2, st2, q2 in kept if a2 == tgt and a[:10] in st2), None)
                if not dup:
                    for g2, tk2, a2, st2, q2 in kept:
                        inter = tk & tk2
                        if len(inter) < 2 or len(inter) / min(len(tk), len(tk2)) < 0.75: continue
                        if a == a2 or (a in st2 and a2 in st): dup = q2; break
            if dup: dropped += 1; print("✂ 겹침:", q["question"][:60], "→", q["answer"][:20], "‖", dup["question"][:50])
            else: keep.append(q); kept.append((gid, tk, a, st, q))
        qs[:] = keep
    print("겹침 제거", dropped)

MERGE = {"22-2": "20-22", "21-2": "20-22", "20-2": "20-22"}   # 남은 개념이 몇 문항뿐인 연도는 한 덱으로 (2026-12-21)
def build():
    import shutil
    if os.path.isdir(OUT): shutil.rmtree(OUT)
    os.makedirs(OUT)
    paths = []
    by_year = {}
    for yr, lab, qs in GROUPS:
        if qs: by_year.setdefault(MERGE.get(yr, yr), []).append((lab, qs))
    dedupe()
    warn = 0; leaks = 0
    for yr, groups in by_year.items():
        flat = [(lab, q) for lab, qs in groups for q in qs]
        decks = [flat[i:i + MAXQ] for i in range(0, len(flat), MAXQ)]   # 덱 = 20문항 고정 (2026-12-20 사용자)
        for i, dk in enumerate(decks, 1):
            qs = [q for _, q in dk]
            for n, q in enumerate(qs, 1):
                q["id"] = n
                a = q["answer"]; others = [c for c in q["choices"] if c != a]
                if not q["question"].endswith("생약명(기원식물)은?") and len(a) >= 8 and len(a) > 1.4 * max(len(c) for c in others):
                    warn += 1; print("⚠ 긴 정답:", q["question"][:50], "|", a)
                lk = leak(q)
                if lk: leaks += 1; print("⚠ 답 단어 노출:", q["question"][:60], "|", a, "|", lk)
            nos = [lab.split("번")[0] for lab, _ in (dk[0], dk[-1])]
            nos = [nos[0].split("~")[0], nos[-1].split("~")[-1]]
            name = f"exv-{yr}-{i:02d}.json"
            deck = {"deckId": f"{FOLDER}-{name[:-5]}", "subject": SUBJECT,
                    "title": (f"20{yr} 기말 개념화 {i:02d} · {nos[0]}~{nos[-1]}번 ({len(qs)}문항)" if yr not in MERGE.values()
                              else f"2020~2022 기말 개념화 {i:02d} ({len(qs)}문항)"),
                    "questions": qs}
            json.dump(deck, open(os.path.join(OUT, name), "w"), ensure_ascii=False, indent=1)
            paths.append(f"{FOLDER}/{name}")
    idx_p = os.path.join(QUIZ, "decks", "index.json")
    idx = json.load(open(idx_p))
    idx["decks"] = paths + [p for p in idx["decks"] if not p.startswith(FOLDER + "/")]
    if FOLDER not in idx["pinned"]: idx["pinned"].insert(0, FOLDER)
    json.dump(idx, open(idx_p, "w"), ensure_ascii=False, indent=2)
    print(len(paths), "decks,", sum(len(q) for _, _, q in GROUPS), "questions, 긴 정답 경고", warn, "· 답 단어 노출", leaks)

build()
