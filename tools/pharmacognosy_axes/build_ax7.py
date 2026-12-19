# ⑦ 족보 포인트 세트 생성. 사용: python3 build_ax7.py
# 근거: 족보 원본 덱(pharmacognosy-refine/final-ex-*), 창작 축 덱·카드(pharmacognosy/final-ax-*, final-w*-card-*),
#       사용자 노트(study-system/notes/생약학), origin_data.D, fam_order.json
import json, os, random, sys, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from origin_data import D

OUT = os.path.join(HERE, "out", "ax7")
FAM = json.load(open(os.path.join(HERE, "fam_order.json")))
fam_of = {d: f for d, f in FAM}
FAMS = []
for _d, _f in FAM:
    if _f not in FAMS: FAMS.append(_f)
LAT = {d: D[d]["latin"] for d in D}
LAT.update({"건강": "Zingiberis Rhizoma", "생강": "Zingiberis Rhizoma Recens",
            "숙지황": "Rehmanniae Radix Preparata", "홍삼": "Ginseng Radix Rubra"})
rng = random.Random(20261219)
LET = "ㄱㄴㄷㄹㅁㅂㅅㅇ"

def flat(d):  # "생강과 Zingiberaceae" -> "Zingiberaceae"
    return fam_of[d].split()[1]

def head(*ds):
    """해설 첫 줄: <라틴명> = <한국어> (<과 한국어 라틴>), 같은 과면 과는 한 번."""
    if not ds: return ""
    fams = {fam_of[d] for d in ds}
    if len(fams) == 1:
        return " / ".join(f"{LAT[d]} = {d}" for d in ds) + f" ({fam_of[ds[0]]})"
    return " / ".join(f"{LAT[d]} = {d} ({fam_of[d]})" for d in ds)

BLOCKS = {}   # block -> list of (sortkey, seq, q)
SEQ = [0]

def _add(block, d, q):
    SEQ[0] += 1
    key = FAMS.index(fam_of[d]) if d in fam_of else 999
    BLOCKS.setdefault(block, []).append((key, SEQ[0], q))

def tag(axis, d):
    return f"[{axis} · {flat(d) if d in fam_of else d}] "

def expl(h, body, lines, src):
    s = h + ("\n" + body if body else "")
    if lines: s += "\n\n보기 풀이\n" + "\n".join(lines)
    return s + "\n근거: " + src

def mcq(block, axis, d, stem, opts, body, src, hd=None, shuffle=True):
    """opts: [(choice, True/False, 설명)] — 정답 하나."""
    assert len(opts) == 5, stem
    ans = [c for c, ok, _ in opts if ok]; assert len(ans) == 1, stem
    o = list(opts)
    if shuffle: rng.shuffle(o)
    lines = [("✔ " if ok else "✗ ") + f"{c} → {e}" for c, ok, e in o]
    _add(block, d, {"question": tag(axis, d) + stem, "choices": [c for c, _, _ in o], "answer": ans[0],
                    "explanation": expl(hd if hd is not None else head(d), body, lines, src)})

def short(block, axis, d, stem, answers, body, src, hd=None):
    _add(block, d, {"question": tag(axis, d) + stem + " (주관식)", "answer": answers, "strict": True,
                    "explanation": expl(hd if hd is not None else head(d), body, [], src)})

def multi(block, axis, d, stem, items, body, src, hd=None, extra_kw=None):
    """모두 쓰시오: 순서 무관, 빠짐·더 씀 모두 오답."""
    _add(block, d, {"question": tag(axis, d) + stem + " (주관식, 모두 쓰시오)", "answer": " · ".join(items),
                    "keywords": list(items), "strict": True,
                    "explanation": expl(hd if hd is not None else head(d), body, [], src)})

def gnd(block, axis, d, stem, opts, body, src, hd=None):
    """ㄱㄴㄷㄹ 모두 고르기(주관식, 표기 변형 배열). opts: [(보기, True/False, 설명)]"""
    ls = [LET[i] for i in range(len(opts))]
    right = "".join(l for l, (_, ok, _) in zip(ls, opts) if ok)
    assert right, stem
    var = [right, ",".join(right), ", ".join(right), " ".join(right)]
    var = list(dict.fromkeys(var))
    q = tag(axis, d) + stem + " (ㄱㄴㄷ… 로 모두 쓰시오)\n" + "\n".join(f"{l}. {t}" for l, (t, _, _) in zip(ls, opts))
    lines = [("✔ " if ok else "✗ ") + f"{l}. {t} → {e}" for l, (t, ok, e) in zip(ls, opts)]
    _add(block, d, {"question": q, "answer": var, "strict": True,
                    "explanation": expl(hd if hd is not None else head(d), body + f"\n정답: {', '.join(right)}", lines, src)})

# ════════════════════════════════════════════════════════════════
# 1) same — 같은 식물 다른 생약·가공
# ════════════════════════════════════════════════════════════════
B, A = "same", "같은 식물"
# 콩과: 갈근 vs 갈화
short(B, A, "갈근", "Puerariae Radix(칡의 뿌리)와 같은 식물의 꽃봉오리를 약용하는 생약의 라틴 생약명을 쓰시오.",
      ["Puerariae Flos", "Pueraria Flos"],
      "칡 Pueraria lobata 한 식물에서 두 생약: 뿌리 = 갈근 Puerariae Radix, 꽃봉오리(막 피기 시작한 꽃) = 갈화 Puerariae Flos.\n"
      "갈화: 갈증 해소·주독(酒毒) 풀기 → 숙취(갈화해성탕). 갈근: 해열·발한·진경 → 감기약(갈근탕).\n"
      "Flos = 꽃, Radix = 뿌리.",
      "족보 2020-2 14번·2021-2 13번·2023-1 10번·2024-1 주6번(같은 문항 4회) / 창작 해설(갈근·갈화 카드)",
      hd=head("갈근", "갈화"))
mcq(B, A, "갈근", "Puerariae Radix 와 Puerariae Flos 의 응용을 바르게 짝지은 것은?", [
    ("Radix: 해열·발한·진경(감기) / Flos: 주독 풀기(숙취)", True, "갈근 = 갈근탕(감기), 갈화 = 갈화해성탕(숙취)"),
    ("Radix: 주독 풀기(숙취) / Flos: 해열·발한·진경(감기)", False, "두 생약의 응용을 뒤바꾼 것"),
    ("Radix: 해열·지갈 / Flos: 진해·거담·완하", False, "괄루근(해열·지갈)·괄루인(진해·거담·완하)의 짝"),
    ("Radix: 이담·건위 / Flos: 건위·구어혈", False, "울금(이담)·아출(건위·구어혈)의 짝"),
    ("Radix: 통경·구어혈 / Flos: 숙취", False, "통경·구어혈은 삼릉의 효능"),
], "칡 Pueraria lobata: 뿌리 = 갈근(해열·발한·진경, 갈근탕), 꽃봉오리 = 갈화(갈증 해소·주독 풀기, 갈화해성탕 → 숙취로 인한 구토·식욕부진).",
   "족보 2025-2 51번(갈화해성탕 → 숙취 해소)·2023-1 10번 / 창작 해설(갈근·갈화 카드)", hd=head("갈근", "갈화"))
mcq(B, A, "갈근", "Puerariae Flos 에 특징적으로 들어 있는 isoflavonoid 는?", [
    ("tectorigenin · tectoridin", True, "갈화(칡 꽃봉오리)의 isoflavonoid (+ irisolidone, kakkalide)"),
    ("puerarin · daidzin", False, "갈근(칡 뿌리)의 지표 isoflavonoid"),
    ("glycyrrhizin · liquiritigenin", False, "감초의 지표성분"),
    ("matrine · oxymatrine", False, "고삼의 quinolizidine alkaloid"),
    ("rotenone · tephrosin", False, "데리스근의 rotenoid"),
], "같은 칡이라도 부위마다 isoflavonoid가 다르다: 뿌리(갈근) = puerarin·daidzin(지표 puerarin 2.0%↑, daidzin 0.3%↑), 꽃(갈화) = tectorigenin·tectoridin·irisolidone·kakkalide.",
   "창작 해설(갈근·갈화 카드) / 족보 2023-1 2-1번(갈근 지표)", hd=head("갈근", "갈화"))
# 산형과: 참당귀 vs 일당귀·중국당귀
mcq(B, A, "당귀", "Japonicae Angelicae Radix(일본)·중국당귀(Angelica sinensis)에는 있고 Angelicae Gigantis Radix(Angelica gigas)에는 없는 성분 계열은?", [
    ("phthalide", True, "일당귀·중국당귀의 ligustilide·butylidenephthalide"),
    ("coumarin", False, "셋 모두에 있다(참당귀 decursin = pyranocoumarin, 일당귀 scopoletin·umbelliferone) → 차이점이 아님"),
    ("alkaloid", False, "당귀류의 주성분 계열이 아님"),
    ("flavonoid", False, "당귀류의 주성분 계열이 아님"),
    ("lignan", False, "당귀류의 주성분 계열이 아님"),
], "당귀 = 참당귀 Angelica gigas(한국): decursin·decursinol angelate(pyranocoumarin), 지표 nodakenin+decursin+decursinol angelate 6.0%↑.\n"
   "일당귀 A. acutiloba(일본)·중국당귀 A. sinensis: phthalide(ligustilide 등) + polyacetylene(falcarindiol·falcarinol).",
   "족보 2022-2 8번·2023-2 19번·2024-1 46·47번·2025-2 10번(5회) / 노트 9주 / 창작 해설(당귀·일당귀 카드)", hd=head("당귀", "일당귀"))
mcq(B, A, "당귀", "Angelicae Gigantis Radix 의 decursin 은 어떤 성분 계열인가?", [
    ("pyranocoumarin", True, "coumarin에 고리가 하나 더 붙은 것 — 참당귀 decursin·decursinol angelate"),
    ("phthalide", False, "일당귀·중국당귀·천궁의 ligustilide 계열"),
    ("furanocoumarin", False, "보골지 psoralen, 백지 imperatorin 계열"),
    ("polyacetylene", False, "일당귀 falcarindiol·falcarinol 계열"),
    ("chromone", False, "방풍·승마의 cimifugin·visamminol 계열"),
], "참당귀(한국 당귀) = coumarin, 그중 decursin = pyranocoumarin. 일당귀·중국당귀 = phthalide.",
   "노트 9주 / 족보 2025-2 56번 해설 / 창작 해설(당귀 카드)")
gnd(B, A, "당귀", "phthalide 계열인 것을 모두 고르시오.", [
    ("decursin", False, "참당귀의 pyranocoumarin"),
    ("cnidilide", True, "천궁의 phthalide(진경·진정)"),
    ("psoralen", False, "보골지의 furanocoumarin"),
    ("ligustilide", True, "일당귀·중국당귀·천궁의 phthalide"),
], "phthalide = 천궁(ligustilide, cnidilide, senkyunolide)·일당귀·중국당귀(ligustilide). 참당귀에는 없다 → '참당귀 vs 일당귀·중국당귀' 구별 포인트.",
   "족보 2025-2 56번 / 창작 해설(천궁·일당귀 카드)", hd=head("당귀", "일당귀", "천궁"))
# 박과: 괄루근 vs 괄루인
mcq(B, A, "괄루근", "Trichosanthis Radix 와 Trichosanthis Semen 의 응용을 바르게 짝지은 것은?", [
    ("Radix: 해열·지갈·소종 / Semen: 진해·거담·완하", True, "괄루근(뿌리) / 괄루인(씨)"),
    ("Radix: 진해·거담·완하 / Semen: 해열·지갈·소종", False, "두 생약을 뒤바꾼 것"),
    ("Radix: 해열·발한·진경 / Semen: 숙취", False, "갈근·갈화의 짝"),
    ("Radix: 이담·건위 / Semen: 건위·구어혈", False, "울금·아출의 짝"),
    ("Radix: 보혈·강장 / Semen: 진정", False, "괄루근·괄루인의 응용이 아님"),
], "하늘타리 Trichosanthes kirilowii(또는 쌍변괄루 T. rosthornii) 한 식물에서 두 생약.\n"
   "괄루근(뿌리, 별명 천화분): trichosanthin(단백질, 임부 금기)·cucurbitacin·trichosan A~E(혈당강하) → 해열·지갈(구갈)·소종·인후 종통.\n"
   "괄루인(씨): multiflorane계 triterpenoid(karounidiol)·지방유 → 진해·거담·완하(마른기침·변비).",
   "족보 2022-2 주1-3번·2024-1 주1-1번(박과 = 괄루근·괄루인) / 창작 해설(괄루근·괄루인 카드)", hd=head("괄루근", "괄루인"))
mcq(B, A, "괄루근", "Trichosanthis Semen 의 성분으로 옳은 것은?", [
    ("karounidiol(multiflorane계 triterpenoid)", True, "괄루인(씨) — 항암, + 지방유(완하)"),
    ("trichosanthin", False, "괄루근(뿌리)의 단백질 — 유산 유발, 임부 금기"),
    ("trichosan A~E", False, "괄루근의 glycan — 혈당강하"),
    ("cucurbitacin I·II", False, "괄루근의 triterpenoid"),
    ("tectorigenin", False, "갈화의 isoflavonoid"),
], "같은 하늘타리라도 뿌리(괄루근)는 단백질 trichosanthin·glycan trichosan·cucurbitacin, 씨(괄루인)는 karounidiol 같은 multiflorane계 triterpenoid와 지방유.",
   "창작 해설(괄루근·괄루인 카드)", hd=head("괄루근", "괄루인"))
# 두릅나무과: 인삼 vs 홍삼
short(B, A, "인삼", "Ginseng Radix 를 쪄서 Ginseng Radix Rubra 로 만들 때 새로 생기는 특유 ginsenoside 를 하나 쓰시오.",
      ["ginsenoside Rg3", "Rg3", "ginsenoside Rh2", "Rh2", "ginsenoside Rs1", "Rs1", "ginsenoside Rs2", "Rs2"],
      "홍삼(Ginseng Radix Rubra) = 인삼 Panax ginseng 뿌리를 찐 것. 찌는 과정에서 생기는 홍삼 특유 ginsenoside: Rh₂, 20(S)-Rg₃, 20(R)-Rg₂, 20(R)-Rh₁, Rs₁, Rs₂.\n"
      "족보 대표 답 = Rg₃·Rh₂. 항암: Rh₂(종양세포 증식 억제), Rg₃(침윤·전이 억제, P-gp 다제내성 역전).\n"
      "반대로 malonyl-ginsenoside는 수삼·건삼 특유 → 홍삼 제조 중 변환된다.",
      "족보 2020-2 22번·2022-2 주6번·2023-1 9번(3회) / 창작 해설(홍삼 카드)", hd=head("인삼", "홍삼"))
gnd(B, A, "인삼", "Ginseng Radix Rubra 를 만들 때(찌는 과정) 생기는 특유 성분을 모두 고르시오.", [
    ("ginsenoside Rg₃", True, "홍삼 특유 — 침윤·전이 억제"),
    ("ginsenoside Rh₂", True, "홍삼 특유 — 종양세포 증식 억제"),
    ("ginsenoside Rb₁", False, "인삼·홍삼 공통 지표(0.20%↑) — 찌기 전부터 있다"),
    ("malonyl-ginsenoside", False, "수삼·건삼 특유 — 홍삼 제조 중 오히려 변환되어 줄어든다"),
], "인삼 → (찌기) → 홍삼: Rh₂·Rg₃·20(R)-Rg₂·Rs₁·Rs₂ 생성, malonyl-ginsenoside 변환.",
   "족보 2020-2 22번·2022-2 주6번·2023-1 9번 / 창작 해설(인삼·홍삼 카드)", hd=head("인삼", "홍삼"))
gnd(B, A, "인삼", "약전 지표성분이 ginsenoside Rg₁ 0.10% 이상, Rb₁ 0.20% 이상인 생약 두 가지를 고르시오.", [
    ("Ginseng Radix", True, "인삼 — Rg₁ 0.10%↑ + Rb₁ 0.20%↑"),
    ("Ginseng Radix Rubra", True, "홍삼 — 인삼과 같은 기준"),
    ("Notoginseng Radix et Rhizoma", False, "삼칠 — 활혈 성분 notoginsenoside(dammarane계)"),
    ("Codonopsis Pilosulae Radix", False, "당삼(초롱꽃과) — 강장, 비위허약·설사"),
], "인삼과 홍삼은 같은 식물(Panax ginseng)이라 약전 지표 기준(Rg₁·Rb₁)이 같다. 차이는 홍삼 특유 성분(Rg₃·Rh₂ 등).",
   "족보 2022-2 주3-10번·2023-1 2-11번 / 창작 해설(지표성분 축)", hd=head("인삼", "홍삼"))
# 국화과: 백출 vs 창출
gnd(B, A, "백출", "Atractylodis Rhizoma Alba 의 기원식물을 모두 고르시오.", [
    ("Atractylodes macrocephala", True, "백출(큰꽃삽주·당백출) — 백출 기원"),
    ("Atractylodes lancea", False, "모창출 — 창출 기원"),
    ("Atractylodes japonica", True, "삽주 — 백출 기원"),
    ("Atractylodes chinensis", False, "북창출 — 창출 기원"),
], "Alba = 흰 것. 백출(Atractylodis Rhizoma Alba) = 삽주 A. japonica·백출 A. macrocephala, 창출(Atractylodis Rhizoma) = 모창출 A. lancea·북창출 A. chinensis.",
   "족보 2020-2 3번·2025-2 42번 / origin_data", hd=head("백출", "창출"))
gnd(B, A, "백출", "Atractylodis Rhizoma 의 기원식물을 모두 고르시오.", [
    ("삽주", False, "백출 기원(A. japonica)"),
    ("당백출", False, "백출 기원(A. macrocephala)"),
    ("모창출", True, "창출 기원(A. lancea)"),
    ("북창출", True, "창출 기원(A. chinensis)"),
], "창출 = 모창출·북창출(이름에 '창출'), 백출 = 삽주·당백출.",
   "족보 2022-2 1번·2023-2 2번·2024-1 52번·2025-2 43번(4회)", hd=head("창출", "백출"))
mcq(B, A, "백출", "vanillin·HCl 시액으로 Atractylodis Rhizoma Alba 와 Atractylodis Rhizoma 를 구별할 때 옳은 것은?", [
    ("Alba: 홍색~홍자색이 지속 / Rhizoma: 1분 안에 적색이 나타나지 않음", True, "백출 양성, 창출 음성"),
    ("Alba: 1분 안에 적색이 나타나지 않음 / Rhizoma: 홍색~홍자색이 지속", False, "뒤바꾼 것"),
    ("둘 다 10% KOH로 적색(Bornträger)", False, "Bornträger = anthraquinone(대황·하수오) 확인"),
    ("둘 다 발연질산으로 적자색(Vitali)", False, "Vitali = tropane(스코폴리아근) 확인"),
    ("Alba: Mayer 침전 / Rhizoma: Dragendorff 침전", False, "alkaloid 시약 — 백출·창출(sesquiterpenoid)과 무관"),
], "백출: EtOH 온침액 + vanillin·HCl → 홍색~홍자색(지속). 창출: 1분 이내에 적색~적자색이 나타나지 않음.",
   "창작 해설(백출·창출 카드)", hd=head("백출", "창출"))
gnd(B, A, "백출", "Atractylodis Rhizoma Alba 의 효능을 모두 고르시오.", [
    ("강압", False, "백출 효능 아님"),
    ("안태", True, "백출 — 진정·혈당강하·안태"),
    ("지혈", False, "백출 효능 아님"),
    ("방향성 건위", True, "백출·창출 공통(atractylon 건위)"),
], "백출: 방향성 건위·진정·이뇨·지한·자양·안태. 창출: 방향성 건위·정장·이뇨·발한(위내정수), 건위·이뇨 성분 β-eudesmol + hinesol.",
   "족보 2023-2 23번·2024-1 43번(안태)·59번(창출 = 방향성 건위제) / 창작 해설(백출·창출 카드)", hd=head("백출", "창출"))
mcq(B, A, "백출", "Atractylodis Rhizoma 의 건위·이뇨 작용 성분으로 옳은 것은?", [
    ("β-eudesmol + hinesol", True, "창출 — 건위·이뇨(β-eudesmol은 진경·진정도)"),
    ("atractan A~C", False, "백출의 다당체"),
    ("higenamine", False, "부자의 강심 성분"),
    ("6-shogaol", False, "건강의 신미 성분"),
    ("costunolide", False, "목향의 sesquiterpene lactone"),
], "같은 Atractylodes 속이라도 창출은 β-eudesmol·hinesol·atractylodin(polyacetylene), 백출은 atractylon·atractylenolide·atractan(다당체)이 특징.",
   "창작 해설(창출·백출 카드)", hd=head("창출", "백출"))
# 미나리아재비과: 부자 vs 천오 vs 초오
mcq(B, A, "부자", "Aconiti Lateralis Radix Preparata 와 Aconiti Tuber 에 대한 설명으로 틀린 것은?", [
    ("한방에서 Aconiti Lateralis Radix Preparata 는 찬 기운으로 인한 통증·저림에, Aconiti Tuber 는 양기 보충에 쓴다", True,
     "틀림 — 뒤바뀜. 부자 = 양기 보충, 오두(천오) = 찬 기운으로 인한 통증·저림"),
    ("Aconiti Lateralis Radix Preparata 는 자근, Aconiti Tuber 는 모근을 쓴다", False, "맞음 — 부자 = 자근(곁뿌리), 천오(오두) = 모근"),
    ("Aconiti Lateralis Radix Preparata 는 소금으로 장시간 법제한 뒤 몇 가지 과정이 더 있고, Aconiti Tuber 는 감초·검은콩과 5시간 이상 끓인다", False, "맞음 — 염부자 등 / 천오 법제"),
    ("세 가지 Aconitum 생약(Aconiti Lateralis Radix Preparata·Aconiti Tuber·Aconiti Ciliare Tuber) 모두 Mayer 시약으로 확인할 수 있다", False, "맞음 — diterpene alkaloid"),
    ("aconitine 중독의 사망 원인은 심한 부정맥이다", False, "맞음 — 혀끝 마비 → 부정맥(A-V node) → 24시간 내 사망"),
], "같은 오두 Aconitum carmichaeli: 자근(곁뿌리)을 가공 = 부자(Lateralis = 곁의, Preparata = 가공), 모근 = 천오(오두).\n"
   "※ 확인시험: 천오·초오 카드는 Mayer, 부자 카드는 aconitine 한도 TLC(Dragendorff) — 족보 보기는 셋 다 Mayer 가능을 '맞음'으로 둠.",
   "족보 2022-2 6번·2023-2 45번·2025-2 89번(3회) / 창작 해설(부자·천오·초오 카드) / 노트 9주", hd=head("부자", "천오"), shuffle=True)
mcq(B, A, "부자", "같은 식물(Aconitum carmichaeli)에서 오는 Aconiti Lateralis Radix Preparata 와 Aconiti Tuber 의 약용부위를 바르게 짝지은 것은?", [
    ("자근(곁뿌리)을 가공한 것 / 모근(덩이뿌리)", True, "부자 / 천오(오두)"),
    ("모근(덩이뿌리) / 자근(곁뿌리)을 가공한 것", False, "뒤바꾼 것"),
    ("뿌리줄기 / 덩이줄기", False, "Aconitum 생약은 뿌리(자근·모근)를 쓴다"),
    ("자근을 가공한 것 / 꽃", False, "천오는 꽃이 아니라 모근"),
    ("덩이줄기 / 비늘줄기", False, "Tuber·Bulbus 용어를 섞은 오답"),
], "Lateralis = 곁(옆)의 → 곁뿌리(자근), Preparata = 가공(법제)한 것. 천오(Aconiti Tuber) = 오두의 모근. 초오(Aconiti Ciliare Tuber) = 놋젓가락나물·이삭바꽃의 덩이뿌리.",
   "족보 2022-2 6번 보기(부자 자근·오두 모근) / origin_data", hd=head("부자", "천오"))
mcq(B, A, "부자", "Aconiti Tuber 의 기원식물은?", [
    ("Aconitum carmichaeli", True, "오두 — 천오(모근)·부자(자근)의 기원"),
    ("Aconitum kusnezoffii", False, "이삭바꽃 — 초오 기원"),
    ("Aconitum ciliare", False, "놋젓가락나물 — 초오 기원(라틴명 Aconiti Ciliare Tuber)"),
    ("Aconitum koreanum", False, "백부자 기원"),
    ("Quisqualis indica", False, "Aconitum이 아님(사군자 기원)"),
], "천오·부자 = A. carmichaeli 한 식물, 초오 = A. ciliare·A. kusnezoffii.",
   "족보 2024-1 29번 / origin_data(DECOY)", hd=head("천오", "초오"))
# 생강과: 울금 vs 아출 vs 강황, 건강 vs 생강
gnd(B, A, "울금", "덩이뿌리를 약용부위로 쓰는 것을 모두 고르시오.", [
    ("강황", False, "Curcuma longa의 뿌리줄기"),
    ("Zingiberis Rhizoma Recens", False, "생강 — 뿌리줄기"),
    ("Curcumae Rhizoma", False, "아출 — 뿌리줄기"),
    ("Curcumae Radix", True, "울금 — 덩이뿌리"),
], "같은 Curcuma 속이 겹친다: 울금(Curcumae Radix) = 강황 C. longa 등의 덩이뿌리, 아출(Curcumae Rhizoma) = 봉아출·광서아출·온울금의 뿌리줄기, 강황 = C. longa의 뿌리줄기.\n"
   "Radix vs Rhizoma가 곧 덩이뿌리 vs 뿌리줄기 구별.",
   "족보 2023-2 10번(원문 '덩이줄기를 쓰는 것' — 교재상 울금은 덩이뿌리라 재구성된 문항) / origin_data", hd=head("울금", "아출"))
mcq(B, A, "울금", "Curcumae Radix 와 Curcumae Rhizoma 의 응용을 바르게 짝지은 것은?", [
    ("Radix: 이담·방향성 건위(간장염·담석증·황달) / Rhizoma: 건위·구어혈·통경·진통", True, "울금 / 아출"),
    ("Radix: 건위·구어혈·통경·진통 / Rhizoma: 이담·방향성 건위(황달)", False, "뒤바꾼 것"),
    ("Radix: 해열·발한 / Rhizoma: 숙취", False, "갈근·갈화의 짝"),
    ("Radix: 해열·지갈 / Rhizoma: 진해·거담", False, "괄루근·괄루인의 짝"),
    ("Radix: 발한·진토 / Rhizoma: 온리(溫裏)", False, "생강·건강 쪽 효능"),
], "울금: curcumin(diarylheptanoid) → 담즙 분비 촉진 = 이담약, 지혈·통경약으로도. 아출: 정유 sesquiterpenoid(curzerenone·curcumol)·curcuminoid → 건위·구어혈·통경·진통.",
   "창작 해설(울금·아출 카드) / 족보 2025-2 12번(아출 = 건위·구어혈)", hd=head("울금", "아출"))
gnd(B, A, "울금", "Curcuma longa 뿌리줄기(강황)의 지표성분으로 가장 알맞은 것을 고르시오.", [
    ("yakuchinone", False, "익지인 성분(생강과)"),
    ("turmerone", False, "강황·울금의 정유 성분 — 지표성분은 아님"),
    ("6-gingerol", False, "건강(생강)의 지표"),
    ("curcumin", True, "노란 색소, diarylheptanoid(C6–C7–C6)"),
], "생강과 성분을 섞은 함정. 강황 지표 = curcumin.",
   "족보 2023-2 15번·2024-1 50번 / 노트 10주", hd=head("울금"))
mcq(B, A, "건강", "Zingiberis Rhizoma(말린 것)와 Zingiberis Rhizoma Recens(신선한 것)에 대한 설명으로 옳지 않은 것은?", [
    ("Zingiberis Rhizoma 가 Zingiberis Rhizoma Recens 보다 땀 배출로 인한 발한 효과가 더 크다", True, "틀림 — 발한은 생강 > 건강"),
    ("Zingiberis Rhizoma Recens 를 건조하는 과정에서 shogaol 의 양이 증가한다", False, "맞음 — 6-gingerol이 탈수되어 6-shogaol"),
    ("담즙 분비 증가·구토 억제 효과가 있어 멀미, 수술 후나 임산부의 구토에 효과적이다", False, "맞음 — 공통 건위·진토"),
    ("항암 효능을 가진다", False, "맞음 — 6-gingerol, 4-shogaol"),
    ("진정·진통·일과성 혈압강하 및 위운동 억제 작용이 있다", False, "맞음 — 6-gingerol·6-shogaol 공통"),
], "같은 생강 Zingiber officinale 뿌리줄기: 생강 = 신선한 것(Recens), 건강 = 주피를 벗겨 쪄서 말린 것.\n"
   "생강 = 6-gingerol 위주(6-shogaol 거의 없음) → 발한 강함(해표약, 辛溫). 건강 = 6-shogaol 많음(온리약, 辛熱), 지표 6-gingerol 0.4%↑.",
   "족보 2024-1 22번·2025-2 22번 / 노트 11주 / 창작 해설(건강·생강 카드)", hd=head("건강", "생강"))
short(B, A, "건강", "Zingiberis Rhizoma Recens 를 말리고 가열하는 동안 6-gingerol 이 탈수되어 늘어나는 성분은?",
      ["6-shogaol", "shogaol", "쇼가올", "6-쇼가올"],
      "생강(6-gingerol 위주) → 건조·가열 → 6-gingerol 탈수 → 6-shogaol 증가 = 건강. 그래서 발한은 생강 > 건강, 항염은 6-shogaol.",
      "노트 11주 / 족보 2024-1 22번·2025-2 22번 보기 / 창작 해설(건강 카드)", hd=head("건강", "생강"))
gnd(B, A, "건강", "6-gingerol·6-shogaol 의 공통 약리로 옳은 것을 모두 고르시오.", [
    ("진정", True, "공통"),
    ("진통", True, "공통"),
    ("일과성 혈압강하", True, "공통"),
    ("위운동 촉진", False, "반대 — 위운동 '억제'"),
], "6-gingerol·6-shogaol 공통: 진정·진통·일과성 혈압강하·위운동 억제. 항암 = 6-gingerol·4-shogaol, 항염 = 6-shogaol, 담즙 분비↑ = 6-gingerol.\n"
   "※ 자료마다 다름: 족보 2023-2 25번·2024-1 21번(6-gingerol 생리활성: 진통·소염·해열·위운동 억제 → 모두 정답 처리)의 '해열'은 노트·카드 목록에 없다.",
   "족보 2023-2 25번·2024-1 21번 / 노트 11주 / 창작 해설(건강 카드)", hd=head("건강", "생강"))
# 현삼과: 지황 vs 건지황 vs 숙지황
mcq(B, A, "지황", "Rehmanniae Radix(생지황)에는 많으나 건지황과 Rehmanniae Radix Preparata 에는 상대적으로 적은 성분은?", [
    ("stachyose", True, "생지황에 가장 많은 당 — 말리고 찌면 분해"),
    ("manninotriose", False, "반대 — 건지황·숙지황에 많아진다"),
    ("5-hydroxymethyl-2-furaldehyde", False, "반대 — 찔 때 생겨 숙지황 지표(0.1%↑)"),
    ("raffinose", False, "족보 오답 보기(증감 방향은 자료에 없음)"),
    ("sucrose", False, "족보 오답 보기(증감 방향은 자료에 없음)"),
], "지황 Rehmannia glutinosa 뿌리: 신선한 것 = 생지황, 말린 것 = 건지황, 술 등과 찌고 말리기를 반복 = 숙지황(Preparata).\n"
   "가공할수록 stachyose·catalpol(iridoid)↓, manninotriose↑, 5-HMF 생성. (catalpol도 줄지만 족보 대표 답은 stachyose)",
   "족보 2022-2 27번·2023-2 40번·2025-2 8번(3회) / 노트 11주 / 창작 해설(지황·숙지황 카드)", hd=head("지황", "숙지황"))
gnd(B, A, "지황", "Rehmanniae Radix 를 쪄서 Rehmanniae Radix Preparata 로 만들 때 늘어나거나 새로 생기는 성분을 모두 고르시오.", [
    ("5-hydroxymethyl-2-furaldehyde(5-HMF)", True, "찔 때 생성 — 숙지황 지표"),
    ("manninotriose", True, "숙지황에 많음"),
    ("stachyose", False, "생지황에 가장 많고 가공하면 줄어듦"),
    ("catalpol", False, "생지황보다 적어짐(iridoid 배당체 감소)"),
], "생지황 → 숙지황: stachyose·catalpol↓ / manninotriose↑ / 5-HMF 생성.",
   "족보 2022-2 27번(stachyose vs manninotriose)·2023-2 40번 / 노트 11주 / 창작 해설(숙지황 카드)", hd=head("지황", "숙지황"))
mcq(B, A, "지황", "Rehmanniae Radix Preparata 의 약전 지표성분은?", [
    ("5-hydroxymethyl-2-furaldehyde", True, "숙지황 지표 0.1%↑ — 찔 때 생김"),
    ("catalpol", False, "생지황의 대표 iridoid(숙지황에서는 감소)"),
    ("stachyose", False, "생지황에 가장 많은 당"),
    ("rehmannioside A, D", False, "지황의 iridoid 배당체"),
    ("mannitol", False, "지황의 기타 성분"),
], "숙지황 지표 = 5-HMF 0.1% 이상. 숙지황 확인시험: 물 여액 + Fehling 가열 → 적자~적갈색 침전(환원당).",
   "족보 2025-2 30번·2024-1 주2-6번·2023-1 4-5번 / 창작 해설(숙지황 카드)", hd=head("숙지황", "지황"))
short(B, A, "지황", "Rehmanniae Radix Preparata 의 지표성분인 다음 구조의 이름을 풀어 쓰시오.\n[[smi:OCc1ccc(C=O)o1]]",
      ["5-hydroxymethyl-2-furaldehyde", "5-hydroxymethylfurfural", "5-hydroxymethyl-2-furfural"],
      "5-HMF = 5-hydroxymethyl-2-furaldehyde(5-hydroxymethylfurfural). furan 고리 + CH₂OH + CHO. 지황을 찔 때(당 분해) 생겨 숙지황 지표(0.1%↑).",
      "족보 2020-2 4번·2022-2 주5번(같은 구조 2회) / 창작 해설(숙지황 카드)", hd=head("숙지황"))
mcq(B, A, "지황", "Rehmanniae Radix Preparata 에만 있고 건지황·생지황에는 없는 약리 작용은?", [
    ("말초혈관 순환 개선(적혈구 탄력성↑, 섬유소 분해 촉진)", True, "숙지황에만 — 건지황·생지황에는 없음"),
    ("혈당강하(catalpol)", False, "생지황의 약리"),
    ("뇌세포 보호(catalpol)", False, "생지황의 약리"),
    ("간세포 보호(iridoid 배당체)", False, "생지황의 약리"),
    ("항알러지", False, "지황·숙지황 모두에 있음"),
], "지황: 강심·이뇨·혈당강하(catalpol), 뇌세포·간세포 보호 → 생지황 = 청열·양혈. 숙지황: 말초혈관 순환 개선 + 보혈·강장.",
   "창작 해설(지황·숙지황 카드)", hd=head("숙지황", "지황"))
# 백합과: 대산 alliin vs allicin
short(B, A, "대산", "Allii Bulbus 를 자르거나 빻아 세포가 깨질 때 alliin 을 allicin 으로 바꾸는 효소는?",
      ["alliinase", "알리이나제", "알리나제"],
      "alliin(냄새 없는 전구체, S-allyl-L-cysteine sulfoxide) → alliinase → allicin(자극성 냄새) → diallyl disulfide.\nallicin + 비타민 B₁ → allithiamine.",
      "족보 2024-1 1번 / 노트 11주 / 창작 해설(대산 카드)")
mcq(B, A, "대산", "Allii Bulbus 의 alliin 은 어떤 아미노산에서 유래하는가?", [
    ("cysteine", True, "alliin = S-allyl-L-cysteine sulfoxide"),
    ("methionine", False, "황 함유 아미노산이지만 alliin의 모체가 아님"),
    ("tryptophan", False, "indole alkaloid(strictosidine 경로)의 출발 물질"),
    ("tyrosine", False, "isoquinoline alkaloid 계열의 출발 물질"),
    ("lysine", False, "piperidine·quinolizidine alkaloid 계열의 출발 물질"),
], "alliin은 cysteine 유래 황 화합물. alliinase에 의해 allicin으로 바뀌어 마늘 특유의 냄새를 낸다.",
   "족보 2024-1 1번(보기 미복원 — 아미노산 보기로 재구성된 문항)")
mcq(B, A, "대산", "Allii Bulbus 에서 실제로 자극성 강한 냄새를 내는 성분은?", [
    ("allicin", True, "alliinase가 만든 자극성 냄새 성분"),
    ("alliin", False, "냄새 없는 전구체"),
    ("zingiberene", False, "생강의 정유"),
    ("6-gingerol", False, "생강·건강의 신미 성분"),
    ("sinigrin", False, "개자(십자화과)의 glucosinolate — myrosinase로 allyl isothiocyanate가 됨"),
], "alliin 자체는 냄새가 없고, 세포가 깨져 alliinase가 작용해야 allicin(냄새)이 생긴다.\n"
   "※ 자료마다 다름: 족보 원본 덱은 '냄새의 원인 성분을 모두 고르시오(allicin·alliin·zingiberene·gingerol)'에 allicin+alliin을 정답으로 두었지만(원 답 없음, 'allicin만 답일 수도' 메모), 노트는 '냄새 성분은 allicin 하나'.",
   "족보 2022-2 37번·2025-2 54번 / 노트 11주 / 창작 해설(대산 카드)")

# ════════════════════════════════════════════════════════════════
# 2) tox — 법제·금기·독성
# ════════════════════════════════════════════════════════════════
B, A = "tox", "법제·독성"
gnd(B, A, "부자", "다음 중 반드시 법제해서 써야 하는 생약을 모두 고르시오.", [
    ("Aconiti Lateralis Radix Preparata", True, "부자 — aconitine, 소금물 법제(염부자) 등"),
    ("Aconiti Tuber", True, "천오 — 감초·검은콩과 5시간 이상 끓임"),
    ("Aconiti Ciliare Tuber", True, "초오 — 두통·손발저림 중독 → 반드시 법제"),
    ("Asari Radix et Rhizoma", False, "세신 — 법제가 아니라 지상부(aristolochic acid) 혼입 제한"),
], "법제 필수(aconitine) = 부자·천오·초오. 그 밖의 법제: 절패모(석회), 반하(생강·백반 / 석회수).",
   "족보 2021-2 3번(원형 주관식) / 창작 해설(금기·독성 축)", hd=head("부자", "천오", "초오"))
mcq(B, A, "부자", "Aconitum 생약의 aconitine 계열 alkaloid 를 진통 작용이 강한 순서대로 나열한 것은?", [
    ("mesaconitine > aconitine > hypaconitine", True, "메 > 아 > 하이포"),
    ("aconitine > mesaconitine > hypaconitine", False, "순서 틀림"),
    ("mesaconitine > hypaconitine > aconitine", False, "순서 틀림"),
    ("hypaconitine > mesaconitine > aconitine", False, "순서 틀림"),
    ("aconitine > hypaconitine > mesaconitine", False, "순서 틀림"),
], "진통: mesaconitine > aconitine > hypaconitine. (부정맥 작용 순서는 beiwutine > mesaconitine > aconitine > hypaconitine)",
   "족보 2022-2 28번·2023-1 7번·2023-2 43번·2024-1 6번·2025-2 21번(5회) / 창작 해설(부자 카드)", shuffle=False)
mcq(B, A, "부자", "Aconiti Lateralis Radix Preparata 의 aconitine 을 가열·감압 처리(법제)할 때 생기는 저독성 물질은?", [
    ("aconine", True, "aconitine → benzoylaconine → aconine(독성 1/2000~1/4000)"),
    ("mesaconitine", False, "진통이 가장 강한 aconitine계(맹독)"),
    ("higenamine", False, "부자의 강심 성분(benzylisoquinoline)"),
    ("synephrine", False, "부자 성분이 아님"),
    ("aconitine", False, "법제 전 맹독 성분 자체"),
], "법제(가열) → ester 결합 가수분해: aconitine → benzoylaconine → aconine. 감초·생강·원지·황기·검은콩과 달이면 독성 감소.",
   "족보 2023-2 56번·2024-1 17번·2025-2 25번(3회) / 창작 해설(부자 카드)")
short(B, A, "부자", "aconitine 이 법제로 aconine 까지 가수분해될 때 중간에 생기는 물질은?",
      ["benzoylaconine", "벤조일아코닌"],
      "aconitine → benzoylaconine → aconine. 가공부자(가압·가열)는 benzoylaconine 단계.",
      "창작 해설(부자 카드) / 족보 2025-2 25번 해설")
multi(B, A, "부자", "Aconiti Tuber 를 법제할 때 함께 5시간 이상 끓이는 두 가지는?", ["감초", "검은콩"],
      "천오(오두): 감초와 검은콩으로 5시간 이상 끓여 법제한 뒤 사용. 부자는 소금으로 장시간 법제(염부자) 후 추가 과정.",
      "족보 2022-2 6번·2023-2 45번·2025-2 89번 보기 / 창작 해설(천오 카드)", hd=head("천오"))
mcq(B, A, "부자", "Aconiti Lateralis Radix Preparata 의 성분 중 강심 효과를 갖는 benzylisoquinoline alkaloid 는?", [
    ("higenamine", True, "부자 강심 성분(β 수용체 작용약 유사) — diterpene alkaloid가 아님"),
    ("acetylshikonin", False, "자근의 naphthoquinone"),
    ("podophyllotoxin", False, "포도필린의 lignan"),
    ("alliin", False, "대산의 황 화합물"),
    ("baicalein", False, "황금의 flavone"),
], "같은 부자라도 독성·진통 = aconitine류(diterpene alkaloid), 강심 = higenamine·coryneine.",
   "족보 2020-2 6번·2021-2 11번·2022-2 9번·주9번·2023-1 12번·2023-2 20번·2025-2 15번(7회) / 노트 10주 / 창작 해설(부자 카드)")
mcq(B, A, "백두옹", "Pulsatillae Radix 의 성분 중 대량 복용 시 심장 정지를 일으키는 강력한 심장독은?", [
    ("anemonin", True, "ranunculin → protoanemonin → anemonin"),
    ("deoxypodophyllotoxin", False, "백두옹의 lignan — 암세포 독성·혈관신생 억제(항암)"),
    ("pulsatillic acid", False, "백두옹의 triterpene"),
    ("aconitine", False, "부자·천오·초오의 diterpene alkaloid(부정맥)"),
    ("higenamine", False, "부자의 강심 성분"),
], "같은 백두옹: 항암 = deoxypodophyllotoxin(족보), 심장독 = anemonin. 족보 '심장독성이 있는 생약' 주관식은 부자(aconitine 부정맥)·백두옹(anemonin) 둘 다 정답으로 처리됨.",
   "족보 2023-2 39번·2024-1 주5번 / 창작 해설(백두옹 카드)")
mcq(B, A, "대극", "임부 금기이며 Glycyrrhizae Radix et Rhizoma 와 함께 쓰면 독성이 더 세지는 생약은?", [
    ("Euphorbiae Pekinensis Radix", True, "대극 — 이뇨·준하약, 감초와 같이 쓰면 독성↑, 임부 금기"),
    ("Scutellariae Radix", False, "황금 — 소염·해열"),
    ("Stemonae Radix", False, "백부근"),
    ("Derridis Radix", False, "데리스근 — 임부 금기지만 감초 배합 금기는 아님(rotenone 최기형성)"),
    ("Aconiti Lateralis Radix Preparata", False, "부자 — 오히려 감초와 달이면 독성 감소"),
], "대극: 사하·이뇨(준하약), 허약자는 토혈, 감초와 같이 쓰면 독성↑, 임부 금기.",
   "족보 2022-2 4번·2023-2 9번·2024-1 51번(3회) / 창작 해설(대극 카드)")
mcq(B, A, "파두", "Crotonis Semen 의 성분 중 강력한 발암(촉진) 성분은?", [
    ("phorbol ester", True, "tigliane phorbol ester(TPA) — 발암 촉진"),
    ("crotin", False, "파두의 독성 단백 — 용혈(발암 아님)"),
    ("ricinoleic acid", False, "피마자유 성분"),
    ("sesamin", False, "세신·참기름의 lignan"),
    ("sennoside A", False, "대황의 사하 배당체"),
], "파두: croton oil(준하·피부 자극), phorbol ester(발암 촉진), crotin(용혈). 견우자와 배합 금기.",
   "족보 2020-2 20번·2022-2 22번·2025-2 27번(3회) / 창작 해설(파두 카드)", hd=head("파두"))
mcq(B, A, "인삼", "Ginseng Radix 장기 복용 시 주의할 점으로 옳은 것은?", [
    ("부신피질호르몬 유사 효과 → 하루 2 g 이하, 3개월 이상 연속 금지", True, "인삼 주의사항"),
    ("지상부 10% 이상 혼입 금지(신장독성)", False, "세신"),
    ("감초와 같이 쓰면 독성↑", False, "대극"),
    ("씹는 습관 → 구강암", False, "빈랑자"),
    ("반드시 생강·백반 법제", False, "반하"),
], "인삼: 음허·양항진·실열 금기, 장기 복용 → 부신피질호르몬 유사. 감초 glycyrrhizin의 가성 알도스테론증과 구별.",
   "창작 해설(인삼 카드·금기·독성 축)", hd=head("인삼"))
short(B, A, "감초", "Glycyrrhizae Radix et Rhizoma 의 성분으로, 감미를 내고 부신피질호르몬 유사 작용을 하며 과량 복용 시 부종·저칼륨혈증·고혈압(가성 알도스테론증)을 일으키는 물질은?",
      ["glycyrrhizin", "글리시리진", "glycyrrhizic acid"],
      "glycyrrhizin(oleanane계 triterpene glycoside, 3~7%) → 가수분해: glycyrrhetic acid + glucuronic acid 2분자.\n"
      "glycyrrhetic acid가 11β-HSD 억제 → cortisol 비활성화↓ → 가성 알도스테론증. 고혈압·부신피질호르몬 치료 환자 주의.",
      "족보 2020-2 9번·2021-2 14번·2022-2 주8번·2025-2 55번(4회) / 창작 해설(감초 카드)")
mcq(B, A, "감초", "Glycyrrhizae Radix et Rhizoma 의 glycyrrhizin 이 가수분해되어 생기는 비당체(aglycone)는?", [
    ("glycyrrhetinic acid", True, "glycyrrhetic acid + glucuronic acid 2분자"),
    ("oleanolic acid", False, "독활 등의 triterpenoid"),
    ("diosgenin", False, "산약 dioscin의 비당체(스테로이드 원료)"),
    ("hederagenin", False, "다른 triterpene sapogenin"),
    ("ursolic acid", False, "다른 triterpene"),
], "족보 90~91번 연결 문항: 콩과 triterpene saponin, 설탕보다 수십 배 단맛 = glycyrrhizin → aglycone = glycyrrhetinic acid.",
   "족보 2025-2 90·91번 / 창작 해설(감초 카드)")
mcq(B, A, "괄루근", "Trichosanthis Radix 는 임부 금기이다. 그 원인 성분은?", [
    ("trichosanthin", True, "234 아미노산 단백질 — 태반 융모에 작용 → 유산"),
    ("trichosan A", False, "괄루근의 glycan — 혈당강하"),
    ("cucurbitacin I", False, "괄루근의 triterpenoid — tyrosinase 저해"),
    ("karasurin B", False, "괄루근의 단백질(유산 원인으로는 trichosanthin)"),
    ("decursin", False, "참당귀의 pyranocoumarin"),
], "괄루근(천화분): 알코올 추출물이 유산 유발 → 임부 금기. 단, 전제(달인 것)는 단백질이 변성되어 무방.",
   "족보 2021-2 6번·2022-2 25번·2023-2 36번·2025-2 68번(4회) / 창작 해설(괄루근 카드)")
short(B, A, "괄루근", "유산을 유발하는 단백질이 있어 임부에게 금기인 Trichosanthis Radix 의 독성 성분은?",
      ["trichosanthin", "트리코산틴"],
      "trichosanthin: 리보솜 28S rRNA N-glycosidic 결합 절단(항암·항 HIV) + 태반 융모 → 유산·최기형성.",
      "족보 2021-2 6번(주관식) / 창작 해설(괄루근 카드)")
mcq(B, A, "감초", "다음 중 임부에게 금기가 아닌 생약은?", [
    ("Glycyrrhizae Radix et Rhizoma", True, "감초 — 임부 금기 아님(주의: 가성 알도스테론증)"),
    ("Aconiti Lateralis Radix Preparata", False, "부자 — 임부 금기"),
    ("Rhei Radix et Rhizoma", False, "대황 — 임부 금기(골반 충혈)"),
    ("Carthami Flos", False, "홍화 — 임부 금기(족보 보기)"),
    ("Achyranthis Radix", False, "우슬 — 임부 금기(낙태 위험, 월경과다 금기)"),
], "족보 보기 5종: 부자·대황·홍화·우슬 = 임부 금기, 감초 = 아님.",
   "족보 2025-2 67번 / 노트 9주 / 창작 해설(금기·독성 축)", hd=head("감초"))
mcq(B, A, "삼릉", "임부 또는 월경량이 많은 가임기 여성에게 금기인 생약은?", [
    ("Sparganii Rhizoma", True, "삼릉 — 통경·구어혈, 임부·생리량 많을 때 금기"),
    ("Puerariae Radix", False, "갈근 — 장기 복용해도 비교적 안전"),
    ("Atractylodis Rhizoma Alba", False, "백출 — 오히려 안태"),
    ("Codonopsis Pilosulae Radix", False, "당삼 — 강장"),
    ("Platycodi Radix", False, "길경 — 거담"),
], "삼릉(흑삼릉 덩이줄기): 통경·구어혈 → 임부 금기, 생리량 많을 때도 금기.\n"
   "※ 족보 원 보기의 '천화분'은 괄루근의 별명(임부 금기)이라 정답이 둘이 될 수 있어 이 문항에서는 뺐다.",
   "족보 2023-2 12번(보기 일부 교체) / 창작 해설(금기·독성 축)")
mcq(B, A, "세신", "전초(지상부)에 신장독성을 유발하는 발암성 물질이 있어 사용에 주의해야 하는 생약은?", [
    ("Asari Radix et Rhizoma", True, "세신 — 지상부 aristolochic acid"),
    ("Gentianae Scabrae Radix et Rhizoma", False, "용담 — 고미건위(지황과 배합 금기)"),
    ("Achyranthis Radix", False, "우슬 — 임부 금기"),
    ("Polygalae Radix", False, "원지 — 거담"),
    ("Clematidis Radix et Rhizoma", False, "위령선 — 거풍습·진통(물고기 가시)"),
], "세신: 뿌리·뿌리줄기를 쓰고, 지상부(잎·엽병)가 10% 이상 섞이지 않게 한다 — 지상부 aristolochic acid I = 신장독성. 정유 장기 투여 → 간암. 여로와 함께 쓰지 않음.",
   "족보 2021-2 7번·2022-2 31번·2023-1 6번·2023-2 48번(4회) / 창작 해설(세신 카드)")
short(B, A, "세신", "Asari Radix et Rhizoma 의 지상부에 많아 신장독성을 일으키는 성분은?",
      ["aristolochic acid", "아리스톨로크산", "aristolochic acid I"],
      "aristolochic acid(I) — 쥐방울덩굴과(Aristolochiaceae) 특유, 신장독성·발암.",
      "족보 2022-2 7번·2023-1 6번·2023-2 18번·2025-2 47번(4회) / 창작 해설(세신 카드)")
mcq(B, A, "세신", "Asari Radix et Rhizoma 에 섞이는 비율을 10% 미만으로 제한하는 부위와 그 이유는?", [
    ("지상부(잎·엽병) — aristolochic acid 신장독성", True, "세신 약전 순도 기준"),
    ("뿌리줄기 — methyleugenol 간독성", False, "뿌리·뿌리줄기가 약용부위"),
    ("씨 — HCN(청산)", False, "청산배당체는 아마인·행인"),
    ("지상부 — aconitine 부정맥", False, "aconitine은 Aconitum 생약"),
    ("꽃 — 환각", False, "환각은 육두구 myristicin"),
], "세신 = 뿌리·뿌리줄기. 지상부에 aristolochic acid가 많아 10% 이상 섞이면 안 됨.",
   "족보 2021-2 7번 / 창작 해설(세신 카드)")
mcq(B, A, "호미카", "Strychni Semen 과량 복용 시 나타나는 독성은?", [
    ("경련 발작 → 질식·피로로 사망(strychnine)", True, "호미카 — 후궁반장"),
    ("심실 세동", False, "스트로판투스"),
    ("환각·심계항진", False, "육두구 myristicin"),
    ("HCN(청산) 중독", False, "아마인·행인"),
    ("설사·호흡곤란(colchicine)", False, "콜히쿰자"),
], "호미카(마전 씨): strychnine → 경련 발작(후궁반장) → 질식 사망.",
   "족보 2025-2 82번 / 창작 해설(금기·독성 축)", hd=head("호미카"))
mcq(B, A, "반하", "독성이 있어 반드시 생강(·백반)으로 법제한 뒤 써야 하는 생약은?", [
    ("Pinelliae Tuber", True, "반하 — 법제하지 않으면 오히려 구토 유발"),
    ("Allii Bulbus", False, "대산 — 생마늘 과량 → 위 손상"),
    ("Sinomeni Caulis et Rhizoma", False, "방기 — 소염 진통(sinomenine)"),
    ("Rhei Radix et Rhizoma", False, "대황 — 채취 후 1년 이상 묵혀 사용"),
    ("Liriopis seu Ophiopogonis Tuber", False, "맥문동 — 진해·거담"),
], "반하: 생강·백반 법제(강반하), 석회수에 담갔다 햇빛에 말림(법반하). 법제한 반하는 자극 없이 구토 억제 → 진토·진정·거담.",
   "족보 2025-2 79번(73~81 공통 보기) / 창작 해설(반하 카드)")
mcq(B, A, "반하", "석회수에 담갔다가 햇빛에 말려 법제하는 생약은?", [
    ("Pinelliae Tuber", True, "반하 — 법반하"),
    ("Aconiti Lateralis Radix Preparata", False, "부자 — 소금물(염부자)·감초·검정콩(포부자) 법제"),
    ("Glycyrrhizae Radix et Rhizoma", False, "감초 — 법제 대상이 아니라 독성을 줄이는 배합약"),
    ("Coptidis Rhizoma", False, "황련 — 석회 법제 기록 없음"),
    ("Cnidii Rhizoma", False, "천궁 — 끓는 물에 데친 것도 약용(석회 법제 아님)"),
], "석회 법제 = 반하(석회수 → 법반하)·절패모(석회 가루 → peimine N-oxide).",
   "족보 2025-2 57번 / 창작 해설(반하·절패모 카드·금기·독성 축)")
mcq(B, A, "절패모", "Fritillariae Thunbergii Bulbus 를 석회에 담갔다 말리는(법제) 동안 생겨 독성은 줄고 혈압강하는 늘어나는 성분은?", [
    ("peimine N-oxide", True, "절패모 석회 법제 산물"),
    ("aconine", False, "부자 법제 산물"),
    ("benzoylaconine", False, "부자 법제 중간 산물"),
    ("6-shogaol", False, "생강 건조 산물"),
    ("5-hydroxymethyl-2-furaldehyde", False, "숙지황(찌기) 산물"),
], "절패모: steroidal alkaloid verticine(=peimine)·verticinone(=peiminine)·peiminoside → 진해. 석회 법제 → peimine N-oxide(독성↓·혈압강하↑).\n"
   "'peimine·peiminoside 함유 생약 = 절패모'는 족보 5회 출제.",
   "족보 2020-2 21번·2022-2 20번·2023-2 30번·2024-1 25번(peimine = 절패모) / 창작 해설(절패모 카드)", hd=head("절패모"))
mcq(B, A, "대황", "신선한 Rhei Radix et Rhizoma 에서 복통을 일으켜 채취 후 1년 이상 묵혀 쓰게 하는 성분은?", [
    ("rhein anthrone(유리형 anthrone)", True, "복통·구토 → 1년 이상 지난 대황 사용"),
    ("sennoside A", False, "사하 배당체 — 대장에서 장내세균이 rhein anthrone으로 바꿈"),
    ("rhaponticin", False, "토대황계(R. rhaponticum) 성분"),
    ("catechin", False, "tannin 구성"),
    ("chrysophanol", False, "anthraquinone(Bornträger 양성)"),
], "대황: sennoside(배당체)는 흡수되지 않고 대장으로 → rhein anthrone → 사하. 신선한 대황엔 유리형 anthrone → 복통·구토 → 1년 이상 묵힘. 임부 금기(골반 충혈).",
   "족보 2025-2 9번·77번 / 노트 12주 / 창작 해설(대황 카드)", hd=head("대황"))
mcq(B, A, "아마인", "Lini Semen 의 독성 성분 linamarin 은 어느 계열인가?", [
    ("cyanogenic glycoside(청산배당체)", True, "가수분해 → HCN"),
    ("cardiac glycoside", False, "강심배당체(스트로판투스 등)"),
    ("iridoid glycoside", False, "지황 catalpol·현삼 harpagide"),
    ("phenol glycoside", False, "천마 gastrodin"),
    ("anthraquinone glycoside", False, "대황·하수오"),
], "청산배당체: 아마인 linamarin, 행인·고편도 amygdalin → 가수분해 → HCN(청산).",
   "족보 2020-2 5번·2022-2 14번·2024-1 2번·2025-2 35번·84번(5회) / 창작 해설(금기·독성 축)")
mcq(B, A, "육두구", "Myristicae Semen 에 약한 환각 작용을 일으키는 성분은?", [
    ("myristicin", True, "15 g 이상 → 환각·심계항진"),
    ("eugenol", False, "정유 성분"),
    ("isoeugenol", False, "정유 성분"),
    ("linalool", False, "정유 성분"),
    ("borneol", False, "정유 성분"),
], "육두구 myristicin → 환각(우려할 정도는 아님). 대풍자 성분 보기의 myristicin은 함정(육두구 것).",
   "족보 2020-2 7번·2025-2 33번 / 창작 해설(금기·독성 축)")
mcq(B, A, "데리스근", "Derridis Radix 의 살충 성분이자 최기형성이 있어 임부 금기인 성분은?", [
    ("rotenone", True, "rotenoid(homoisoflavonoid) — 살충, 최기형성"),
    ("roemerine", False, "연자육 alkaloid"),
    ("nuciferine", False, "연자육 alkaloid"),
    ("evomonoside", False, "정력자 성분"),
    ("scopolamine", False, "가지과 tropane"),
], "데리스근(Tuba Radix로도 표기): rotenone·tephrosin·toxicarol → 살충. rotenone 최기형성 → 임부 금기.",
   "족보 2025-2 83번 / 창작 해설(금기·독성 축)")

# ════════════════════════════════════════════════════════════════
# 3) mark — 지표성분 % → 생약
# ════════════════════════════════════════════════════════════════
B, A = "mark", "지표"
MARK = [  # drug, 지표 문구, 족보 출처, 해설 덧붙임
 ("갈근", "puerarin 2.0% 이상 및 daidzin 0.3% 이상", "족보 2023-1 2-1번", "칡 뿌리. 갈화(꽃)는 tectorigenin계라 다름."),
 ("감초", "glycyrrhizin 2.5% 이상 및 liquiritigenin 0.7% 이상", "족보 2022-2 주3-4번·2023-1 2-2번", "glycyrrhizin = 감미·가성 알도스테론증."),
 ("고삼", "oxymatrine 및 matrine 합 1.0% 이상", "족보 2022-2 주3-2번·2023-1 2-3번", "quinolizidine alkaloid → Dragendorff 등황색 침전."),
 ("당귀", "nodakenin, decursin 및 decursinol angelate 합 6.0% 이상", "족보 2022-2 주3-3번·2023-1 2-5번·2024-1 주2-2번",
  "참당귀. ※ 자료마다 다름: 노트에 '족보 기록엔 0.6%로 적혀 있음' — 정리본·창작 해설은 6.0%."),
 ("백지", "oxypeucedanin, imperatorin 및 isoimperatorin 합 0.7% 이상", "족보 2022-2 주3-6번·2023-1 2-7번", "furanocoumarin."),
 ("시호", "saikosaponin a 0.3% 이상", "족보 2022-2 주3-8번·2023-1 2-9번", "oleanane saponin."),
 ("단삼", "salvianolic acid 4.1% 이상", "족보 2022-2 주3-9번·2023-1 2-4번·2024-1 주2-3번", "그 밖에 tanshinone(diterpene quinone) → 협심증."),
 ("황금", "baicalin, baicalein 및 wogonin 합 10.0% 이상", "족보 2023-1 2-15번", "flavone."),
 ("독활", "kaurenoic acid 및 continentalic acid 0.4% 이상", "족보 2022-2 주3-5번·2023-1 2-6번·2024-1 주2-1번", "diterpenoid(kaurane·pimarane)."),
 ("목향", "dehydrocostuslactone·costunolide 표준품(TLC 확인)", "족보 2024-1 주2-4번", "sesquiterpene lactone."),
 ("인도사목", "총 alkaloid(reserpine으로서) 0.8% 이상", "족보 2023-1 2-10번", "reserpine = 혈압강하 indole alkaloid."),
 ("작약", "albiflorin 및 paeoniflorin 합 2.3% 이상", "족보 2023-1 2-12번·2025-2 3번", "monoterpene glycoside."),
 ("토근", "총 alkaloid(emetine, cephaeline) 2.0% 이상", "족보 2023-1 2-13번·2025-2 7번", "isoquinoline alkaloid. emetine = 거담·항아메바, cephaeline = 최토."),
 ("하수오", "2,3,5,4′-tetrahydroxystilbene-2-O-β-D-glucoside 0.75% 이상, emodin·physcion 합 0.10% 이상", "족보 2023-1 2-14번·2024-1 주2-5번", "stilbene glucoside + anthraquinone(→ Bornträger)."),
 ("대황", "sennoside A 및 anthraquinone(aloe-emodin·rhein·emodin·chrysophanol·physcion) 합 1.5% 이상", "창작 해설(지표성분 축) — 족보 직접 출제 기록 없음", "dianthrone 배당체 + anthraquinone."),
 ("지모", "mangiferin 0.7% 이상", "족보 2025-2 4번", "xanthone C-glycoside. 혈당강하 = anemaran A(족보 2회)."),
 ("스코폴리아근", "총 alkaloid(hyoscyamine, scopolamine) 0.3% 이상", "족보 2025-2 5번",
  "tropane. ※ 자료마다 다름: 정리본·카드 0.29%↑, 족보 0.3%."),
 ("건강", "6-gingerol 0.4% 이상", "창작 해설(지표성분 축) — 족보에는 '6-gingerol = 건강' 성분 문항으로 출제", "생강(신선)이 아니라 말린 건강의 지표."),
]
for d, m, src, add in MARK:
    ans = [d, LAT[d]] + (["참당귀", "Angelicae Gigantis Radix"] if d == "당귀" else [])
    ans = list(dict.fromkeys(ans))
    short(B, A, d, f"대한약전 지표성분이 '{m}'인 생약을 쓰시오. (한글 생약명 또는 라틴 생약명)", ans,
          f"지표: {m}\n{add}", src + " / 창작 해설(지표성분 축·카드)")
gnd(B, A, "부자", "대한약전 지표성분 기준이 '총 alkaloid(aconitine으로서) 0.5% 이상'인 생약을 모두 고르시오.", [
    ("Aconiti Lateralis Radix Preparata", True, "부자"),
    ("Aconiti Tuber", True, "천오 — 기준 같음"),
    ("Aconiti Ciliare Tuber", True, "초오 — 기준 같음"),
    ("Pulsatillae Radix", False, "백두옹 — anemonin·deoxypodophyllotoxin(지표 기준 자료 없음)"),
], "Aconitum 3종(부자·천오·초오)은 지표 기준이 같다. 족보는 단답 '부자'로 출제.",
   "족보 2022-2 주3-7번·2023-1 2-8번 / 창작 해설(지표성분 축)", hd=head("부자", "천오", "초오"))
gnd(B, A, "우슬", "Achyranthis Radix 의 지표성분을 모두 고르시오.", [
    ("inokosterone", True, "ecdysteroid"),
    ("liquiritin", False, "감초의 flavanone"),
    ("ecdysterone(20-hydroxyecdysone)", True, "ecdysteroid — 곤충 탈피호르몬형 steroid"),
    ("valerianone", False, "길초근 정유"),
], "우슬 = ecdysteroid 2종(inokosterone·ecdysterone). 확인: 기포 시험, TLC 20-hydroxyecdysone.",
   "족보 2023-2 24번·2024-1 44번 / 노트 9주 / 창작 해설(지표성분 축)")

# ════════════════════════════════════════════════════════════════
# 4) region — 원산지 → 생약
# ════════════════════════════════════════════════════════════════
B, A = "region", "원산지"
REG = [  # drug, 문항 문구, 인정 답(한글), 출처, 덧붙임
 ("데리스근", "말레이반도·수마트라·보르네오·대만", ["데리스근"], "족보 2022-2 주4-1번·2023-1 3-1번", ""),
 ("세네가", "북미(미국 동부)", ["세네가", "히드라스티스근"], "족보 2021-2 5번·2022-2 주4-2번·2023-1 3-2번(답 = 세네가)",
  "※ 창작 산지 축은 히드라스티스근도 북아메리카 → 함께 인정. 족보는 근류 보기 중이라 세네가."),
 ("인도사목", "인도(주산지)·버마·파키스탄·스리랑카·태국", ["인도사목"], "족보 2022-2 주4-3번·2023-1 3-3번·2024-1 주3-2번", ""),
 ("칼룸바", "동부 아프리카 모잠비크 지방·마다가스카르 섬", ["칼룸바"], "족보 2023-1 3-4번·2024-1 주3-4번",
  "※ 족보 2024-1 '동부 아프리카'만 주면 스트로판투스(동·서아프리카 늪지역)도 인정됨."),
 ("토근", "브라질(Matto Grosso 주, Rio 토근)", ["토근"], "족보 2023-1 3-5번·2023-2 13번·2024-1 주3-1번·2025-2 26번(4회)", ""),
 ("일당귀", "일본", ["일당귀"], "창작 해설(산지 축)", "참당귀 = 한국, 중국당귀 = 중국."),
 ("목향", "인도·중국", ["목향"], "창작 해설(산지 축)", ""),
 ("삼칠", "중국 운남·광서(사천·호북도)", ["삼칠"], "창작 해설(산지 축)", "별명 전칠."),
 ("겐티아나근", "유럽", ["겐티아나근", "벨라돈나근"], "창작 해설(산지 축)", "※ 벨라돈나근도 유럽 → 함께 인정."),
 ("대황", "중국 사천·청해·감숙·서장·티벳 고지", ["대황"], "창작 해설(산지 축·대황 카드)", "장군풀(한국대황)은 백두산·관모봉."),
 ("대풍자", "미얀마·인도(대만 재배)", ["대풍자"], "창작 해설(산지 축)", ""),
 ("카라발두", "서아프리카", ["카라발두", "스트로판투스"], "창작 해설(산지 축)", "※ 스트로판투스는 동·서아프리카 늪지역 → 함께 인정."),
 ("고편도", "이탈리아·프랑스", ["고편도"], "창작 해설(산지 축)", ""),
]
for d, r, ans, src, add in REG:
    acc = []
    for x in ans: acc += [x, LAT[x]]
    others = [x for x in ans if x != d]
    hd = head(d) if not others else head(d) + " / " + " / ".join(head(x) for x in others)
    short(B, A, d, f"원산지(주산지)가 '{r}'인 생약은? (한글 생약명 또는 라틴 생약명)", list(dict.fromkeys(acc)),
          f"{d} → {r}" + (f"\n{add}" if add else ""), src, hd=hd)
mcq(B, A, "토근", "Ipecacuanhae Radix et Rhizoma 의 주산지는?", [
    ("브라질", True, "토근(Rio 토근) — Matto Grosso 주"),
    ("일본", False, "일당귀의 산지"),
    ("중국", False, "대황·삼칠·하수오 등"),
    ("러시아", False, "해당 없음"),
    ("유럽", False, "겐티아나근·벨라돈나근"),
], "토근: 꼭두서니과, emetine·cephaeline, Snelling 반응.",
   "족보 2023-2 13번·2025-2 26번 / 창작 해설(토근 카드)")
multi(B, A, "세네가", "원산지가 북아메리카인 생약을 범위 생약 중에서 모두 쓰시오 (2개, 한글 생약명).", ["세네가", "히드라스티스근"],
      "세네가(원지과, Polygala senega 뿌리) · 히드라스티스근(미나리아재비과, Hydrastis canadensis — berberine·hydrastine).",
      "족보 2021-2 5번·2022-2 주4-2번(세네가) / 창작 해설(산지 축)", hd=head("세네가", "히드라스티스근"))
multi(B, A, "겐티아나근", "원산지가 유럽인 생약을 범위 생약 중에서 모두 쓰시오 (2개, 한글 생약명).", ["겐티아나근", "벨라돈나근"],
      "겐티아나근(용담과, Gentiana lutea) · 벨라돈나근(가지과, Atropa belladonna).", "창작 해설(산지 축)",
      hd=head("겐티아나근", "벨라돈나근"))
multi(B, A, "칼룸바", "원산지가 아프리카인 생약을 범위 생약 중에서 모두 쓰시오 (3개, 한글 생약명).", ["칼룸바", "스트로판투스", "카라발두"],
      "칼룸바 = 동아프리카 모잠비크·마다가스카르 / 스트로판투스 = 동·서아프리카 늪지역 / 카라발두 = 서아프리카.",
      "족보 2023-1 3-4번·2024-1 주3-4번 / 창작 해설(산지 축)", hd=head("칼룸바", "스트로판투스", "카라발두"))

# ════════════════════════════════════════════════════════════════
# 5) list — 묶음 암기
# ════════════════════════════════════════════════════════════════
B, A = "list", "묶음"
from collections import OrderedDict
byfam = OrderedDict()
for d, f in FAM: byfam.setdefault(f, []).append(d)
JB_FAM = {  # 족보에 나온 과별 목록(보기 범위 안)
 "콩과 Leguminosae": "족보 2022-2 주1-1번: 콩과(8개) = 갈근·감초·고삼·데리스근·황기·결명자·백편두·카라발두(그 시험 보기 범위)",
 "산형과 Umbelliferae": "족보 2022-2 주1-2번: 미나리과(7개) = 강활·당귀·일당귀·방풍·백지·시호·천궁 / 2023-1 1-2번 해설엔 전호 포함(보기 범위 차이)",
 "박과 Cucurbitaceae": "족보 2022-2 주1-3번·2024-1 주1-1번: 박과 = 괄루근·괄루인",
 "꿀풀과 Labiatae": "족보 2022-2 주1-6번(2개: 단삼·황금)·2023-1 1-6번(단삼·황금·한속단)",
 "두릅나무과 Araliaceae": "족보 2021-2 2-3번·2023-1 1-4번: 독활·인삼·홍삼·삼칠",
 "미나리아재비과 Ranunculaceae": "족보 2021-2 2-5번·2023-1 1-3번(근류: 부자·천오·초오·백두옹·위령선)",
 "용담과 Gentianaceae": "족보 2022-2 주1-4번(2개: 용담·겐티아나근)·2023-1 1-5번(+진교)",
 "원지과 Polygalaceae": "족보 2021-2 2-7번·2023-1 1-12번: 원지·세네가",
 "초롱꽃과 Campanulaceae": "족보 2021-2 2-4번·2023-1 1-7번: 길경·당삼",
 "현삼과 Scrophulariaceae": "족보 2023-1 1-8번: 지황·숙지황·현삼",
 "생강과 Zingiberaceae": "족보 2024-1 주1-7번: 울금·아출·건강·생강",
 "가지과 Solanaceae": "족보 2022-2 주1-7번: 스코폴리아근·벨라돈나근·히요스엽(히요스엽은 범위 밖)",
 "백합과 Liliaceae": "족보 2022-2 주1-8번(근류 2개: 지모·여로)·2025-2 80번(대산·맥문동)",
 "꼭두서니과 Rubiaceae": "족보 2022-2 13번(커피두)·2025-2 13번(천초근)",
}
for f, ds in byfam.items():
    if len(ds) < 2: continue
    lat = f.split()[1]
    detail = "\n".join(f"· {d} = {LAT[d]}" for d in ds)
    _add(B, ds[0], {"question": f"[{A} · {lat}] 범위 생약(122종) 중 {lat} 에 속하는 생약을 모두 쓰시오 ({len(ds)}개, 한글 생약명) (주관식, 모두 쓰시오)",
                    "answer": " · ".join(ds), "keywords": list(ds), "strict": True,
                    "explanation": expl(f"{lat} = {f.split()[0]}", detail + ("\n" + JB_FAM[f] if f in JB_FAM else ""),
                                        [], "fam_order(과 자료) / " + ("족보 과별 분류 문항" if f in JB_FAM else "창작 해설(과 축)"))})
multi(B, A, "길경", "3대 거담 생약을 모두 쓰시오 (한글 생약명).", ["세네가", "원지", "길경"],
      "3대 거담 생약 = 세네가(Senegae Radix, 원지과) · 원지(Polygalae Radix, 원지과) · 길경(Platycodi Radix, 초롱꽃과). 셋 다 triterpene saponin 거담.\n"
      "족보 오답 보기: 반하·감초·맥문동.",
      "족보 2020-2 17번·2021-2 12번·2022-2 주7번·2023-1 8번(4회, 원형 주관식)", hd=head("세네가", "원지", "길경"))
gnd(B, A, "길경", "3대 거담 생약을 모두 고르시오.", [
    ("Senegae Radix", True, "세네가"),
    ("Polygalae Radix", True, "원지 — 자극성 거담약(onjisaponin)"),
    ("Platycodi Radix", True, "길경 — 거담, inulin 함유"),
    ("Pinelliae Tuber", False, "반하 — 진토·진정·거담이지만 3대 거담 생약은 아님"),
], "3대 거담 = 세네가·원지·길경.", "족보 2020-2 17번(반하 보기)·2021-2 12번(감초)·2022-2 주7번(맥문동)", hd=head("세네가", "원지", "길경"))
multi(B, A, "당귀", "사물탕의 구성 생약 4가지를 모두 쓰시오 (한글 생약명).", ["당귀", "천궁", "숙지황", "작약"],
      "사물탕 = 당귀 · 천궁 · 숙지황 · 작약.\n족보 오답 보기: 인삼·백출·천궁·감초 / 당귀·작약·생강·감초 / 천궁·숙지황·행인·감초 / 황기·인삼·백출·감초.",
      "족보 2022-2 21번", hd=head("당귀", "천궁") + " / " + head("숙지황") + " / " + head("작약"))
mcq(B, A, "당귀", "사물탕의 조성으로 옳은 것은?", [
    ("Angelicae Gigantis Radix · Cnidii Rhizoma · Rehmanniae Radix Preparata · Paeoniae Radix", True, "당귀·천궁·숙지황·작약"),
    ("Ginseng Radix · Atractylodis Rhizoma Alba · Cnidii Rhizoma · Glycyrrhizae Radix et Rhizoma", False, "인삼·백출·천궁·감초"),
    ("Angelicae Gigantis Radix · Paeoniae Radix · Zingiberis Rhizoma Recens · Glycyrrhizae Radix et Rhizoma", False, "당귀·작약·생강·감초"),
    ("Cnidii Rhizoma · Rehmanniae Radix Preparata · Armeniacae Semen · Glycyrrhizae Radix et Rhizoma", False, "천궁·숙지황·행인·감초"),
    ("Astragali Radix · Ginseng Radix · Atractylodis Rhizoma Alba · Glycyrrhizae Radix et Rhizoma", False, "황기·인삼·백출·감초"),
], "사물탕 = 당귀·천궁·숙지황·작약(보혈).", "족보 2022-2 21번", hd=head("당귀", "천궁") + " / " + head("숙지황") + " / " + head("작약"))
multi(B, A, "괄루근", "범위 생약 중 '임부 금기'로 정리된 생약을 모두 쓰시오 (10개, 한글 생약명).",
      ["괄루근", "길초근", "대극", "데리스근", "부자", "우슬", "대황", "삼릉", "견우자", "도인"],
      "괄루근(trichosanthin) · 길초근 · 대극(+감초 배합 독성↑) · 데리스근(rotenone 최기형성) · 부자 · 우슬(낙태 위험) · 대황(골반 충혈) · 삼릉(월경량 많을 때도) · 견우자 · 도인.\n"
      "족보 보기에 나온 홍화(Carthami Flos)도 임부 금기(범위 밖). 감초는 아님.",
      "창작 해설(금기·독성 축 '임부 금기 생약 전체') / 족보 2025-2 67번·2023-2 9·12번·2022-2 25번")
gnd(B, A, "다투라엽", "부교감신경을 차단하여 평활근 진경제로 쓰는 것을 모두 고르시오.", [
    ("Scopoliae Rhizoma", True, "스코폴리아근 — tropane(hyoscyamine·scopolamine)"),
    ("Sophorae Flos", False, "괴화(회화나무 꽃) — rutin, 지혈"),
    ("Derridis Radix", False, "데리스근 — rotenone 살충"),
    ("Daturae Folium", True, "다투라엽 — tropane"),
    ("Physostigmatis Semen", False, "카라발두 — physostigmine = 부교감 '흥분'(반대)"),
], "가지과 tropane alkaloid(스코폴리아근·벨라돈나근·다투라엽·히요스엽) = 부교감 차단 → 진경. 카라발두는 반대(AChE 억제).",
   "족보 2023-2 1번·2025-2 36번", hd=head("스코폴리아근", "다투라엽"))
gnd(B, A, "황련", "protoberberine alkaloid 를 함유한 생약을 모두 고르시오.", [
    ("Hydrastidis Rhizoma", True, "히드라스티스근 — berberine·hydrastine"),
    ("Glehniae Radix cum Rhizoma", False, "해방풍 — polyacetylene(falcarindiol)·furanocoumarin"),
    ("Coptidis Rhizoma", True, "황련 — berberine·palmatine·coptisine"),
    ("Brassicae Semen", False, "개자 — glucosinolate(sinigrin)"),
], "protoberberine = 황련·히드라스티스근(둘 다 미나리아재비과).", "족보 2023-2 60번·2024-1 13번·2025-2 16번(3회) / 노트 13주", hd=head("황련", "히드라스티스근"))
mcq(B, A, "개자", "황 화합물(sulfur containing compound)을 가진 생약이 아닌 것은?", [
    ("Pharbitidis Semen", True, "견우자(메꽃과) — 수지배당체 pharbitin(사하)"),
    ("Brassicae Semen", False, "개자 — glucosinolate(sinigrin)"),
    ("Lepidii seu Descurainiae Semen", False, "정력자 — 십자화과 glucosinolate"),
    ("Wasabiae Radix", False, "고추냉이 — 십자화과 glucosinolate"),
    ("Raphani Semen", False, "내복자 — 십자화과 glucosinolate"),
], "십자화과 씨·뿌리 = glucosinolate(sinigrin → myrosinase + H₂O → allyl isothiocyanate, 매운맛). 견우자만 메꽃과.",
   "족보 2025-2 1번 / 노트 13주", hd=head("견우자", "개자"))
gnd(B, A, "개자", "allyl isothiocyanate 의 생성과 관련된 것을 모두 고르시오.", [
    ("myrosinase", True, "효소"),
    ("sinigrin", True, "glucosinolate 전구체(개자)"),
    ("H₂O", True, "가수분해에 필요"),
    ("cyanidin", False, "anthocyanidin 색소 — 무관"),
], "sinigrin + H₂O —(myrosinase)→ allyl isothiocyanate(겨자 매운맛).", "족보 2022-2 26번 / 노트 13주", hd=head("개자"))
gnd(B, A, "절패모", "진해거담약으로 쓰는 생약을 모두 고르시오.", [
    ("Fritillariae Thunbergii Bulbus", True, "절패모 — peimine 진해"),
    ("Stellariae seu Gypsophilae Radix", True, "은시호 — 해열·진해·거담"),
    ("Curcumae Rhizoma", False, "아출 — 건위·구어혈"),
    ("Coptidis Rhizoma", False, "황련 — 지사·고미건위"),
], "※ 족보 원형은 '진해거담약으로 쓸 수 없는 것'(절패모·은시호·아출·울금·황련 중 하나)인데 쓸 수 없는 것이 셋이라 답이 하나로 안 떨어짐(노트 12주) → '쓰는 것 모두'로 재구성.",
   "족보 2025-2 12번 / 노트 12주", hd=head("절패모", "은시호"))
mcq(B, A, "백자인", "구충·살충 효능이 없는 것은?", [
    ("Thujae Semen", True, "백자인 — 진정·완하"),
    ("Hydnocarpi Semen", False, "대풍자 — 한센병·구충"),
    ("Torreyae Semen", False, "비자 — 구충"),
    ("Arecae Semen", False, "빈랑자 — 구충"),
    ("Veratri Rhizoma", False, "여로 — 살충"),
], "같은 유형: 살충·구충제로 쓸 수 없는 것 = 방풍(족보 2025-2 72번: 여로·고삼·데리스근·백부근은 살충·구충).",
   "족보 2025-2 48번·72번", hd=head("백자인"))
# 확인반응 표 (족보 2025-2 58~65 공통 보기)
TESTS = ["Liebermann-Burchard 반응", "Vitali 반응", "Bornträger 반응", "FeCl₃ 정색반응", "Snelling 반응"]
TD = {"Liebermann-Burchard 반응": "steroid·triterpene saponin(산약·지모·맥문동·독활)", "Vitali 반응": "tropane(스코폴리아근)",
      "Bornträger 반응": "anthraquinone(대황·하수오)", "FeCl₃ 정색반응": "phenol·tannin(하수오 물 여액 보라~파란색 등)", "Snelling 반응": "토근(emetine — 표백분 적색)"}
for d, t, why, n in [("스코폴리아근", "Vitali 반응", "tropane(tropic acid) → 발연질산 적자색~자색(개량 Vitali)", "58"),
                     ("산약", "Liebermann-Burchard 반응", "steroidal saponin(dioscin)", "59"),
                     ("하수오", "Bornträger 반응", "anthraquinone → NH₄OH 진한 붉은색", "60"),
                     ("지모", "Liebermann-Burchard 반응", "steroidal saponin(timosaponin) + 기포 시험", "61"),
                     ("토근", "Snelling 반응", "HCl 여액 증발 + 표백분 → 주변 적색", "62"),
                     ("대황", "Bornträger 반응", "10% KOH → 적색(anthraquinone), 승화 시험", "63"),
                     ("맥문동", "Liebermann-Burchard 반응", "steroidal saponin(ophiopogonin) — 교재 실습 표에선 saponin 기포 시험", "64"),
                     ("독활", "Liebermann-Burchard 반응", "접계면 적색, 위층 황적색", "65")]:
    mcq(B, "확인시험", d, f"{LAT[d]} 의 확인시험법으로 알맞은 것은?",
        [(x, x == t, TD[x]) for x in TESTS], f"{d}: {why}", f"족보 2025-2 {n}번(58~65 공통 보기) / 창작 해설({d} 카드)", shuffle=False)
multi(B, "확인시험", "산약", "족보 확인시험 공통 보기에서 Liebermann-Burchard 반응으로 확인하는 생약을 모두 쓰시오 (4개, 한글 생약명).",
      ["산약", "지모", "맥문동", "독활"],
      "LB 반응 = steroid·triterpene 골격: 산약(dioscin)·지모(timosaponin)·맥문동(ophiopogonin)·독활.",
      "족보 2025-2 59·61·64·65번", hd=head("산약") + " / " + head("지모", "맥문동") + " / " + head("독활"))
multi(B, "확인시험", "하수오", "Bornträger 반응으로 확인하는 생약을 모두 쓰시오 (2개, 한글 생약명).", ["대황", "하수오"],
      "Bornträger = anthraquinone(KOH·암모니아 → 적색): 대황·하수오(둘 다 마디풀과).",
      "족보 2023-2 26번·2025-2 60·63번 / 노트 9주", hd=head("하수오", "대황"))
mcq(B, "확인시험", "황금", "정색반응 실습에서 Scutellariae Radix 의 flavonoid 를 확인할 때 염산과 함께 쓰는 것은?", [
    ("Mg", True, "Mg + HCl(Shinoda 반응) → flavonoid"),
    ("Zn", False, "족보 오답 보기"),
    ("KOH", False, "10% KOH = Bornträger(anthraquinone)"),
    ("sucrose", False, "염산 + sucrose = Baudouin(참기름 lignan)"),
    ("FeCl₃", False, "phenol·tannin 정색"),
], "실습 정색반응 표: 대황 + 10% KOH → Bornträger / alkaloid(방기·황백·현호색) → Dragendorff / 황금 flavonoid → Mg + HCl / 참기름 lignan + HCl·sucrose → Baudouin(적색).",
   "족보 2023-2 실습1-1·1-2·1-4·1-6번")
mcq(B, "확인시험", "고삼", "Sophorae Radix 의 확인반응에 이용되는 시약은?", [
    ("Dragendorff 시액", True, "matrine(quinolizidine alkaloid) → 등황색 침전"),
    ("Liebermann-Burchard 시액", False, "steroid·triterpene"),
    ("Carr-Price 시액", False, "족보 오답 보기"),
    ("SbCl₃ 시액", False, "족보 오답 보기"),
    ("FeCl₃ 시액", False, "phenol·tannin"),
], "alkaloid 검출 = Dragendorff·Mayer.", "족보 2023-2 57번 / 창작 해설(고삼 카드)")

# ════════════════════════════════════════════════════════════════
# 6) etc — 기타 족보 포인트
# ════════════════════════════════════════════════════════════════
B, A = "etc", "기타"
mcq(B, A, "카라발두", "Ordeal bean 으로 불리는 생약의 기원식물은?", [
    ("Physostigma venenosum", True, "카라발두(Calabar bean, 콩과)"),
    ("Coffea arabica", False, "커피두(꼭두서니과)"),
    ("Plantago asiatica", False, "차전자(질경이과)"),
    ("Coix lacryma-jobi var. mayuen", False, "의이인(벼과)"),
    ("Myristica fragrans", False, "육두구(육두구과)"),
], "Ordeal bean = Calabar bean: 옛날 죄인 판별(시죄)에 먹인 독콩. physostigmine(= eserine).",
   "족보 2022-2 3번·2025-2 17번 / 노트 14주")
gnd(B, A, "카라발두", "Physostigmatis Semen 의 적응증으로 옳은 것을 모두 고르시오.", [
    ("초기 녹내장", True, "동공 수축·안압 저하"),
    ("근무력증", True, "AChE 억제"),
    ("뇌졸중", False, "적응증 아님"),
    ("수술 후 장마비", True, "장운동 촉진"),
], "physostigmine(콜린에스터라제 억제) → 부교감 흥분. 그 밖에 strychnine·atropine·curare 해독. 스코폴리아(부교감 차단)와 반대짝.",
   "족보 2020-2 11번·2022-2 11번·2025-2 24번(3회) / 노트 14주")
mcq(B, A, "보골지", "Psoraleae Semen 의 한자명은?", [
    ("補骨脂", True, "보골지"),
    ("骨碎補", False, "골쇄보"),
    ("地骨皮", False, "지골피"),
    ("白芷", False, "백지"),
    ("決明子", False, "결명자"),
], "보골지(콩과 Psoralea corylifolia): psoralen → 멜라닌 생성 촉진(백반증). 주의: 정자 생성 방해.",
   "족보 2020-2 23번·2022-2 24번(보기 한자는 재구성)")
mcq(B, A, "보골지", "Psoraleae Semen 의 생리활성으로 옳은 것은?", [
    ("멜라닌 생성 촉진", True, "psoralen 광감작 → 백반증"),
    ("진해거담", False, "길경·원지·세네가 등"),
    ("부교감신경 흥분", False, "카라발두"),
    ("신미성 건위", False, "건강 등"),
    ("항말라리아", False, "향부자 α-cyperone(족보 해설)"),
], "보골지: furanocoumarin psoralen·angelicin → 멜라닌 생성 촉진, 관상동맥 확장, 자궁출혈 억제.",
   "족보 2020-2 15번·2022-2 17번·2025-2 45번(3회) / 창작 해설(보골지 카드)")
mcq(B, A, "견우자", "Pharbitidis Semen 의 한자명은?", [
    ("牽牛子", True, "견우자(나팔꽃 씨)"),
    ("萊菔子", False, "내복자(무씨)"),
    ("郁李仁", False, "욱리인"),
    ("菟絲子", False, "토사자"),
    ("決明子", False, "결명자"),
], "견우자(메꽃과): 수지배당체 pharbitin → 준하. 물에 녹지 않아 전제(달인 것)는 사하 작용 없음. 파두와 배합 금기.",
   "족보 2020-2 12번·2022-2 10번·2025-2 20번(3회) / 노트 13주")
gnd(B, A, "대황", "금문계(금문대황)에 속하는 대황 식물을 모두 고르시오.", [
    ("Rheum palmatum", True, "장엽대황 — 약전 기원"),
    ("Rheum tanguticum", True, "탕구트대황 — 약전 기원"),
    ("Rheum officinale", True, "약용대황 — 약전 기원"),
    ("Rheum coreanum", True, "장군풀(조선대황) — 금문계지만 약전 기원은 아님"),
    ("Rheum rhaponticum", False, "토대황계(rhaponticin)"),
], "금문계 4종: palmatum·tanguticum·officinale·coreanum. 토대황계: rhaponticum.\n※ origin_data: R. coreanum은 약전 기원 아님 — 족보 2022-2 2번은 coreanum도 '금문계라 보기 의도상' 기원으로 본 것으로 해석됨.",
   "족보 2020-2 19번·2023-2 6번·2025-2 86번(3회)")
mcq(B, A, "대황", "다음 중 Rhei Radix et Rhizoma 의 기원식물로 옳지 않은 것은?", [
    ("Rheum ternata", True, "ternata는 반하(Pinellia ternata)의 종명 — 대황 기원 아님"),
    ("Rheum palmatum", False, "장엽대황"),
    ("Rheum tanguticum", False, "탕구트대황"),
    ("Rheum officinale", False, "약용대황"),
    ("Rheum coreanum", False, "장군풀 — 금문계(족보는 오답 처리 안 함)"),
], "약전 대황 = 장엽대황·탕구트대황·약용대황.", "족보 2022-2 2번 / origin_data")
gnd(B, A, "황정", "약전에 수재된 Polygonati Rhizoma 의 기원식물을 모두 고르시오.", [
    ("Polygonatum sibiricum", True, "층층갈고리둥굴레"),
    ("Polygonatum falcatum", True, "진황정"),
    ("Polygonatum kingianum", True, "전황정"),
    ("Polygonatum odoratum", False, "둥굴레 — 옥죽(위유)의 기원"),
], "황정 = sibiricum·falcatum·kingianum(+다화황정 cyrtonema). odoratum(둥굴레) → 옥죽.",
   "족보 2020-2 10번·2022-2 34번·2025-2 11번(3회) / 노트 13주")
gnd(B, A, "산약", "Dioscoreae Rhizoma 의 기원식물을 모두 고르시오.", [
    ("Dioscorea batatas", True, "마"),
    ("Dioscorea tokoro", False, "도꼬로마 — 기원 아님"),
    ("Dioscorea japonica", True, "참마"),
    ("Dioscorea nipponica", False, "부채마 — 기원 아님"),
], "산약 = 마·참마의 뿌리줄기(담근체). dioscin → diosgenin(스테로이드 호르몬 원료).",
   "족보 2023-2 4번 / origin_data")
gnd(B, A, "전호", "Peucedani Radix 의 기원식물 학명을 모두 고르시오.", [
    ("Angelica acutiloba", False, "일당귀"),
    ("Angelica decursiva", True, "바디나물"),
    ("Angelica koreana", False, "강활 계열 이름"),
    ("Peucedanum praeruptorum", True, "백화전호"),
], "전호 = 바디나물 A. decursiva·백화전호 P. praeruptorum.", "족보 2023-2 5번 / origin_data")
mcq(B, A, "속단", "Dipsaci Radix 의 기원식물 학명은?", [
    ("Dipsacus asperoides", True, "천속단 — 속단(산토끼꽃과)"),
    ("Phlomis umbrosa", False, "속단(식물 이름) — 한속단(꿀풀과)의 기원"),
    ("Curcuma longa", False, "강황 — 울금 기원"),
    ("Achyranthes japonica", False, "쇠무릎 — 우슬 기원"),
    ("Lindera strychnifolia", False, "오약"),
], "함정: 식물 이름이 '속단'인 Phlomis umbrosa는 한속단의 기원. 생약 속단 = Dipsacus asperoides.",
   "족보 2022-2 32번·2023-2 50번", hd=head("속단", ) + " / " + head("한속단"))
mcq(B, A, "천골", "개연꽃 및 동속식물의 뿌리줄기를 쓰는 생약은?", [
    ("Nupharis Rhizoma", True, "천골(수련과 Nuphar japonicum)"),
    ("Asparagi Tuber", False, "천문동"),
    ("Gastrodiae Rhizoma", False, "천마"),
    ("Arisaematis Rhizoma", False, "천남성"),
    ("Alismatis Rhizoma", False, "택사"),
], "이름이 '천~'인 생약 함정(천문동·천마·천남성).", "족보 2023-2 34번·2024-1 61번·2025-2 38번(3회)")
mcq(B, A, "위령선", "골연화 작용이 있어 물고기 가시가 목에 걸렸을 때 쓰는 생약은?", [
    ("Clematidis Radix et Rhizoma", True, "위령선 — 거풍습·진통, 생선 가시"),
    ("Trichosanthis Radix", False, "괄루근"),
    ("Stellariae seu Gypsophilae Radix", False, "은시호"),
    ("Rauwolfiae Radix", False, "인도사목"),
    ("Polygalae Radix", False, "원지"),
], "위령선: 신경통·류머티스·통풍, 목에 걸린 생선 가시. 부인과 질환에는 쓰지 않음(현호색·천궁·당귀·향부자와 구별).",
   "족보 2022-2 33번·2023-2 51번·2024-1 5번·2025-2 69번(4회)·2025-2 19번 / 노트 10주")
mcq(B, A, "황기", "급만성 신염에 쓰고, 소아의 키 성장과 노인 강장 목적으로 쓰이며 보중익기탕의 주요 구성 생약인 것은?", [
    ("Astragali Radix", True, "황기 — astragaloside(cycloartane형 saponin)"),
    ("Scrophulariae Radix", False, "현삼"),
    ("Scutellariae Radix", False, "황금"),
    ("Polygalae Radix", False, "원지"),
    ("Morindae Radix", False, "파극천"),
], "황기 = 소아 키 성장·노인 강장·보중익기탕.", "족보 2022-2 35번·2023-2 53번·2025-2 85번(3회)")
mcq(B, A, "당삼", "강장약으로 식욕부진·설사·사지무력·피로(비위허약)에 쓰이는 생약은?", [
    ("Codonopsis Pilosulae Radix", True, "당삼(만삼, 초롱꽃과)"),
    ("Angelicae Gigantis Radix", False, "당귀 — 보혈·구어혈"),
    ("Cnidii Rhizoma", False, "천궁"),
    ("Atractylodis Rhizoma Alba", False, "백출 — 건위·안태"),
    ("Dioscoreae Rhizoma", False, "산약 — 자양·지사(족보 오답 보기)"),
], "당삼 = 강장(피로 회복·허약·설사).", "족보 2023-2 58번·2024-1 19번·2025-2 52번(3회)")
mcq(B, A, "황금", "다음 성상에 해당하는 생약은?\n바깥면은 황갈색 또는 진한 노란색, 질은 단단하나 절단하기 쉽고, 자른 면은 노란색·중심부 적갈색. 햇수가 오래된 것은 뿌리 가운데가 썩거나 비어 어두운 갈색~적갈색. 냄새는 거의 없고 맛은 약간 쓰다.", [
    ("Scutellariae Radix", True, "황금 — 오래되어 속이 빈 것 = 고금(枯芩)"),
    ("Coptidis Rhizoma", False, "황련"),
    ("Phellodendri Cortex", False, "황백"),
    ("Astragali Radix", False, "황기"),
    ("Sophorae Radix", False, "고삼"),
], "'뿌리의 가운데가 썩음/비어 있음'이 단서 → 황금.", "족보 2025-2 87번")
gnd(B, A, "지황", "다음 구조식과 생약의 연결이 옳은 것을 모두 고르시오. (구조식 문항 묶음)", [
    ("[[smi:OCC1OC(OC2OC=CC3C(O)C4(CO)OC4C23)C(O)C(O)C1O]] (epoxide 있는 iridoid) — Rehmanniae Radix", True, "catalpol → 지황"),
    ("[[smi:OCC1OC(OC2OC=CC3(O)C(O)CC(C)(O)C23)C(O)C(O)C1O]] (epoxide 없는 iridoid) — Rehmanniae Radix", False, "harpagide → 현삼"),
    ("[[smi:CN1CCC=C(C1)C(=O)OC]] — Arecae Semen", True, "arecoline(pyridine alkaloid) → 빈랑자"),
    ("[[smi:COC(=O)c1ccccc1O]] — Polygalae Radix", False, "methyl salicylate → 세네가(특유 냄새)"),
], "epoxide 유무: catalpol(지황) vs harpagide(현삼) — 족보 3회. ※ 족보 구조식 그림은 복원되지 않아 대표 성분 구조로 다시 그린 것.",
   "족보 2023-1 4-4·4-6·4-8번·2024-1 주4-4번·2025-2 96·97번", hd=head("지황", "현삼"))
mcq(B, A, "지황", "다음 구조식(iridoid 배당체)을 포함한 생약은?\n[[smi:OCC1OC(OC2OC=CC3(O)C(O)CC(C)(O)C23)C(O)C(O)C1O]]", [
    ("Scrophulariae Radix", True, "현삼 — harpagide(epoxide 없음)·harpagoside"),
    ("Rehmanniae Radix", False, "지황 — catalpol(epoxide 있음)"),
    ("Arecae Semen", False, "빈랑자 — arecoline"),
    ("Gastrodiae Rhizoma", False, "천마 — gastrodin(phenol glycoside)"),
    ("Plantaginis Semen", False, "차전자 — catalpol 소량"),
], "cyclopentane 고리에 OH 2개, epoxide 없음 → harpagide → 현삼. 지황 catalpol은 epoxide.",
   "족보 2023-1 4-6번·2025-2 96번", hd=head("현삼", "지황"))
mcq(B, A, "데리스근", "다음 구조식의 성분을 함유한 생약은?\n[[smi:COc1cc2c(cc1OC)C1C(=O)c3ccc4OC(C(C)=C)Cc4c3OC1CO2]]", [
    ("Derridis Radix", True, "rotenone(rotenoid) → 데리스근"),
    ("Sophorae Radix", False, "고삼 — matrine"),
    ("Puerariae Radix", False, "갈근 — puerarin"),
    ("Astragali Radix", False, "황기 — astragaloside"),
    ("Glycyrrhizae Radix et Rhizoma", False, "감초 — glycyrrhizin"),
], "오답 모두 콩과 — 같은 과 안에서 구조로 구별.", "족보 2023-1 4-2번·2024-1 주4-1번")
mcq(B, A, "단삼", "다음 구조식의 성분을 함유한 생약은?\n[[smi:Cc1coc2c1C(=O)C(=O)c1c-2ccc2c1CCCC2(C)C]]", [
    ("Salviae Miltiorrhizae Radix", True, "tanshinone IIA(diterpene quinone) → 단삼"),
    ("Lithospermi Radix", False, "자근 — shikonin(naphthoquinone)"),
    ("Scrophulariae Radix", False, "현삼 — harpagide"),
    ("Scutellariae Radix", False, "황금 — baicalin"),
    ("Angelicae Dahuricae Radix", False, "백지 — imperatorin"),
], "quinone끼리 구별: tanshinone(단삼, diterpene) vs shikonin(자근, naphthoquinone).", "족보 2023-1 4-7번 / 2023-2 38번(tanshinone = diterpene)")
mcq(B, A, "자근", "다음 구조식의 성분을 함유한 생약은?\n[[smi:CC(C)=CCC(O)C1=CC(=O)c2c(O)ccc(O)c2C1=O]]", [
    ("Lithospermi Radix", True, "shikonin(naphthoquinone) → 자근 — 항진균·육아 형성 촉진"),
    ("Salviae Miltiorrhizae Radix", False, "단삼 — tanshinone"),
    ("Rhei Radix et Rhizoma", False, "대황 — anthraquinone"),
    ("Polygoni Multiflori Radix", False, "하수오 — stilbene glucoside·anthraquinone"),
    ("Sanguisorbae Radix", False, "지유 — sanguiin H-6(ellagitannin)"),
], "자근 shikonin: 항진균·육아 형성 촉진(족보 2회).", "족보 2023-1 4-15번·2023-2 46번·2025-2 46번")
mcq(B, A, "우슬", "다음 구조식의 성분을 함유한 생약은?\n[[smi:CC(C)(O)CCC(O)C(C)(O)C1CCC2(O)C3=CC(=O)C4CC(O)C(O)CC4(C)C3CCC12C]]", [
    ("Achyranthis Radix", True, "ecdysterone(곤충 탈피호르몬형 steroid) → 우슬"),
    ("Ginseng Radix", False, "인삼 — dammarane saponin"),
    ("Astragali Radix", False, "황기 — cycloartane saponin"),
    ("Glycyrrhizae Radix et Rhizoma", False, "감초 — oleanane saponin"),
    ("Rehmanniae Radix", False, "지황 — iridoid"),
], "ecdysterone = 우슬 지표.", "족보 2023-1 4-13번")
mcq(B, A, "인도사목", "다음 구조식의 성분을 함유한 생약은?\n[[smi:COC(=O)C1C(OC)C(OC(=O)c2cc(OC)c(OC)c(OC)c2)CC2CN3CCc4c([nH]c5cc(OC)ccc45)C3CC12]]", [
    ("Rauwolfiae Radix", True, "reserpine(indole alkaloid, β-carboline ester) → 인도사목"),
    ("Aconiti Lateralis Radix Preparata", False, "부자 — aconitine(diterpene alkaloid)"),
    ("Ipecacuanhae Radix et Rhizoma", False, "토근 — emetine(isoquinoline)"),
    ("Sophorae Radix", False, "고삼 — matrine(quinolizidine)"),
    ("Senegae Radix", False, "세네가 — saponin"),
], "인도사목 β-carboline ester alkaloid = reserpine·rescinnamine(족보 2회). reserpine → catecholamine 고갈 → 혈압강하.",
   "족보 2023-1 4-10번·2023-2 7번·2024-1 31번·2025-2 23번")
mcq(B, A, "백지", "다음 구조식의 성분을 함유한 생약은?\n[[smi:CC(C)=CCOc1c2occc2cc2ccc(=O)oc12]]", [
    ("Angelicae Dahuricae Radix", True, "imperatorin(furanocoumarin) → 백지(구릿대 뿌리)"),
    ("Angelicae Gigantis Radix", False, "당귀 — decursin(pyranocoumarin)"),
    ("Bupleuri Radix", False, "시호 — saikosaponin"),
    ("Platycodi Radix", False, "길경 — platycodin"),
    ("Glycyrrhizae Radix et Rhizoma", False, "감초"),
], "구릿대의 뿌리 = Angelicae Dahuricae Radix(족보 2025-2 71번).", "족보 2023-1 4-11번·2025-2 71번")
mcq(B, A, "세네가", "Senegae Radix 의 물 추출액이 자외선 흡수 스펙트럼 317 nm 부근에서 흡수 극대를 나타내는 원인 구조는?", [
    ("p-methoxycinnamic acid", True, "세네가 — 317 nm"),
    ("gentianine", False, "용담류 alkaloid"),
    ("platycodin D", False, "길경 saponin"),
    ("nigakilactone D", False, "족보 오답 보기"),
    ("catalpol", False, "지황 iridoid"),
], "세네가: 317 nm = p-methoxycinnamic acid, 특유 냄새 = methyl salicylate. 현삼에도 p-methoxycinnamic acid(기억력 개선)가 있음.",
   "족보 2022-2 30번·2023-2 47번·2024-1 7번(3회)")
short(B, A, "총론", "tryptophan 유래 tryptamine 과 geraniol 유래 secologanin 이 결합해 생기는, monoterpenoid indole alkaloid(corynanthe·iboga·aspidosperma type, vinca·quinoline alkaloid)의 공통 전구체는?",
      ["strictosidine", "스트릭토시딘"],
      "tryptamine + secologanin —(strictosidine synthase)→ strictosidine. → reserpine(인도사목), vinca alkaloid(일일초), quinine(키나), strychnine(호미카).\n카라발두 physostigmine은 indole이지만 이 경로가 아님.",
      "족보 2021-2 16번·2023-1 15번·2024-1 주8번(+22-2 중간) / 노트 9주", hd="총론: monoterpenoid indole alkaloid 생합성")
short(B, A, "총론", "True alkaloid 는 식물 유래의 ( ① )을 띠는 질소 함유 이성환 화합물로, Dragendorff 시약과 ( ② ) 시약으로 검출한다. ②에 들어갈 시약은?",
      ["Mayer", "Mayer 시약", "마이어", "Mayer 시액"],
      "① 염기성(알칼리성), ② Mayer. Aconitum 생약(천오·초오) 확인시험도 Mayer 시액(황백색 침전).",
      "족보 2023-1 14번 / 창작 해설(천오·초오 카드)", hd="총론: alkaloid 정의·검출 시약")
mcq(B, A, "총론", "DPPH assay: 보라색 DPPH radical 이 항산화 물질과 반응하면 옅은 (  )으로 변하고, (  ) nm 에서 흡광도를 측정한다.", [
    ("노란색 – 517", True, "DPPH 실습"),
    ("파란색 – 517", False, "색 틀림"),
    ("노란색 – 280", False, "파장 틀림"),
    ("빨간색 – 595", False, "둘 다 틀림"),
    ("무색 – 260", False, "둘 다 틀림"),
], "보라색 → 옅은 노란색, 517 nm.", "족보 2023-2 실습2번", hd="실습: DPPH 항산화 측정")

# ════════════════════════════════════════════════════════════════
NAMES = {"same": "같은 식물·가공", "tox": "법제·금기·독성", "mark": "지표성분 %", "region": "원산지", "list": "묶음 암기", "etc": "기타 족보 포인트"}
ORDER = ["same", "tox", "mark", "region", "list", "etc"]

def main():
    if os.path.isdir(OUT): shutil.rmtree(OUT)
    os.makedirs(OUT)
    report = {}
    for b in ORDER:
        qs = [q for _, _, q in sorted(BLOCKS[b], key=lambda x: (x[0], x[1]))]
        # 마지막 덱이 너무 짧으면(1~2문항) 그대로 둔다 — 10문항씩 자름
        n = 0
        for i in range(0, len(qs), 10):
            n += 1
            chunk = qs[i:i + 10]
            name = f"ax7-{b}-{n:02d}"
            deck = {"deckId": f"pharmacognosy-refine-{name}", "subject": "생약학 족보",
                    "title": f"⑦ {NAMES[b]} {n:02d} ({i + 1}~{i + len(chunk)})",
                    "questions": [{"id": k, **q} for k, q in enumerate(chunk, 1)]}
            for q in deck["questions"]:
                if "choices" in q:
                    assert len(q["choices"]) == 5 and len(set(q["choices"])) == 5 and q["answer"] in q["choices"], q["question"]
                else:
                    assert q.get("strict") is True, q["question"]
            json.dump(deck, open(os.path.join(OUT, name + ".json"), "w"), ensure_ascii=False, indent=1)
        report[b] = (len(qs), n)
    for b in ORDER: print(b, NAMES[b], "문항", report[b][0], "덱", report[b][1])
    print("total", sum(v[0] for v in report.values()))

if __name__ == "__main__":
    main()
