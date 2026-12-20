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
MAXQ = 30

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
]:
    LAT.setdefault(d, lat); PLANT.setdefault(d, pl); fam_of.setdefault(d, fam)
INFO = {"고추냉이", "기나피", "벨라돈나엽", "디기탈리스엽", "중국당귀"}  # 교재 카드 밖

def fl(d):  # 라틴 과명
    return fam_of[d].split()[1]
def fk(d):  # 한글 과명
    return fam_of[d].split()[0]

rng = random.Random(20261220)
USED = set()          # 이미 낸 개념 key
GROUPS = []           # (year, label, [q])
cur = None

def group(year, no, label):
    global cur
    cur = (year, f"{no}번 · {label}", [])
    GROUPS.append(cur)

def _q(key, tag, question, opts, core, note=""):
    """opts: [(보기, 정답?, 풀이)]. key가 이미 쓰였으면 건너뜀."""
    if key in USED: return
    USED.add(key)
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
        opts = [(f, f == fl(d), why(f)) for f in fams]
        _q(f"fam:{d}", tag, f"{d}의 과명으로 옳은 것은?", opts, f"{d} = {fk(d)} {fl(d)}" + extra)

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
    ("중국", "중국당귀", "중국당귀(A. sinensis) — 중국"),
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
    ("목향", "방향성 건위제", "정유(costunolide 등) → 방향성 건위(백출·창출·오약도)"),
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
    ("해방풍", "falcarindiol(polyacetylene)·furanocoumarin", "산형과 — 알칼로이드 없음"),
    ("황련", "berberine·palmatine·coptisine", "미나리아재비과 — protoberberine"),
    ("개자", "sinigrin(glucosinolate)", "십자화과 — 황 화합물"),
    ("칼룸바", "palmatine·columbamine", "방기과 — protoberberine, 아프리카"),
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
    ("현호색", "정혈·진통 → 월경통", "현호색 — corydaline·tetrahydropalmatine 진통"),
    ("천궁", "진경·보혈 → 사물탕의 구성", "천궁 — ligustilide, 사물탕(당귀·천궁·작약·숙지황)"),
    ("향부자", "월경불순·월경통(α-cyperone)", "향부자 — 사초과, 부인과 요약"),
    ("위령선", "거풍습·진통, 목에 걸린 물고기 가시", "위령선 — 부인과 아님"),
    ("당귀", "보혈 → 월경불순, 사물탕의 군약", "당귀 — 보혈"),
], "{}에 쓰는 생약은?", lambda a, t: "부인과 = 현호색·천궁·당귀·향부자 / 위령선 = 거풍습·물고기 가시",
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

# ════════════════════════════════════════════════════════════
def build():
    import shutil
    if os.path.isdir(OUT): shutil.rmtree(OUT)
    os.makedirs(OUT)
    paths = []
    by_year = {}
    for yr, lab, qs in GROUPS:
        if qs: by_year.setdefault(yr, []).append((lab, qs))
    warn = 0
    for yr, groups in by_year.items():
        decks, cur_d = [], []
        for lab, qs in groups:
            while qs:
                room = MAXQ - sum(len(q) for _, q in cur_d)
                if room <= 0 or (len(qs) <= MAXQ and len(qs) > room and cur_d):
                    decks.append(cur_d); cur_d = []; continue
                cur_d.append((lab, qs[:room])); qs = qs[room:]
        if cur_d: decks.append(cur_d)
        for i, dk in enumerate(decks, 1):
            qs = []
            for lab, g in dk: qs += g
            for n, q in enumerate(qs, 1):
                q["id"] = n
                a = q["answer"]; others = [c for c in q["choices"] if c != a]
                if not q["question"].endswith("생약명(기원식물)은?") and len(a) >= 8 and len(a) > 1.4 * max(len(c) for c in others):
                    warn += 1; print("⚠ 긴 정답:", q["question"][:50], "|", a)
            nos = [lab.split("번")[0] for lab, _ in dk]
            nos = [nos[0].split("~")[0], nos[-1].split("~")[-1]]
            name = f"exv-{yr}-{i:02d}.json"
            deck = {"deckId": f"{FOLDER}-{name[:-5]}", "subject": SUBJECT,
                    "title": f"20{yr} 기말 개념화 {i:02d} · {nos[0]}~{nos[-1]}번 ({len(qs)}문항)",
                    "fixedOrder": True, "questions": qs}
            json.dump(deck, open(os.path.join(OUT, name), "w"), ensure_ascii=False, indent=1)
            paths.append(f"{FOLDER}/{name}")
    idx_p = os.path.join(QUIZ, "decks", "index.json")
    idx = json.load(open(idx_p))
    idx["decks"] = paths + [p for p in idx["decks"] if not p.startswith(FOLDER + "/")]
    if FOLDER not in idx["pinned"]: idx["pinned"].insert(0, FOLDER)
    json.dump(idx, open(idx_p, "w"), ensure_ascii=False, indent=2)
    print(len(paths), "decks,", sum(len(q) for _, _, q in GROUPS), "questions, 긴 정답 경고", warn)

build()
