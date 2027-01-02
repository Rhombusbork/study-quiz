"""T6 C–O 결합 절단: ether 절단과 에스터 절단 (4.3, 책 237-242쪽).
그림 11장(p122b 1장 · p123a 2장 · p123b 2장 · n240a 2장 · n241b 3장 · p124a 1장). 수율은 note 에만 적는다.
단계와 화살표는 b·c 단계에서 mechanisms 로 따로 적는다.
반응식 없이 본문에만 이름이 나오는 시약(기질이 적혀 있지 않아 반응으로 만들지 않음):
  238쪽 KI + 95% H₃PO₄ = HI 대신 · (CH₃)₂BBr, BF₃ + thiol = 산에 민감한 화합물용 온화한 Lewis 산
  238쪽 BBr₃ + dimethyl sulfide = arylmethyl ether 에 매우 효과적
  239쪽 SiH₂I₂ = TMSI 로는 느린 이차 alkyl ether 용 · phenyltrimethylsilane + I₂ = TMSI 를 반응 중에 만드는 다른 길"""
from schema import mol, rxn

# nanaomycin A 와 그 ethyl ester. 입체는 PubChem CID 442757 의 (1S,3R). 책 그림(C1 메틸 굵은선, C3 곁사슬 점선)을 읽으면
# 거울상인 (1R,3S)가 된다: 두 기가 trans 인 것은 같다. 확인할_것 36
NANA_ET = "C[C@H]1C2=C(C[C@@H](O1)CC(=O)OCC)C(=O)C3=C(C2=O)C(=CC=C3)O"
NANA_OH = "C[C@H]1C2=C(C[C@@H](O1)CC(=O)O)C(=O)C3=C(C2=O)C(=CC=C3)O"

reactions = [
    # ── 4.3.1 ether 절단: 할로젠화 수소 ──
    rxn("r01", "237", "COC(C)(C)C", "HI", "CC(C)(C)I.CO", fig="p122b_fig1",
        note="산소가 먼저 양성자화되어 oxonium 이 되고, 더 안정한 탄소양이온인 t-butyl 쪽이 끊어져 I⁻를 받는다(S_N1). "
             "methyl 쪽은 methanol 로 남는다. 그림은 둘째 단계부터 평형 화살표. "
             "HI 가 과잉이면 생긴 알코올도 이어서 아이오딘화되는 일이 흔하다(238쪽 본문). KI + 95% H₃PO₄ 로 HI 를 대신하기도 한다"),
    rxn("r02", "237", "CC(C)(C)OC(C)(C)C", "HI", "CC(C)(C)I", fig="p122b_fig1",
        note="처음에는 t-butyl iodide 와 t-butyl alcohol 이 하나씩 나오고, 그 알코올이 다시 t-butyl iodide 로 바뀐다 — "
             "ether 하나에서 할로젠화물 두 개. 할로젠 음이온이 물보다 강한 친핵체라 두 알킬이 모두 할로젠화된다(본문)"),
    rxn("r03", "237", "COc1ccccc1O", "48% HBr", "Oc1ccccc1O.CBr", cond="환류 7-8 h", fig="p122b_fig1",
        note="85-95%. aryl methyl ether 는 CH₃–O 쪽만 끊어져 페놀과 CH₃Br 이 된다. 방향족 C–O 는 끊어지지 않으므로 aryl bromide 는 나오지 않는다. "
             "methoxy 를 HI 로 정량적으로 끊는 것이 methoxy 정량법(Zeisel 법)이다(본문)"),
    rxn("r04", "237", "C1CCOC1", "HCl(g)", "OCCCCCl", cond="반응액에 포화, 환류 4 h", fig="p122b_fig1",
        note="54-57%. 4-chlorobutan-1-ol. 고리 ether 는 한 번 끊기면 한 분자 안에 Cl 과 OH 가 함께 남는다. "
             "benzyl·allyl·삼차 알킬 ether 와 고리 ether 는 HCl 기체로도 끊어진다(본문)"),
    # ── 4.3.1 ether 절단: BBr₃ ──
    rxn("r05", "238", "COc1cccc2c(F)cccc12", "i) BBr₃  ii) H₂O", "Oc1cccc2c(F)cccc12", cond="CH₂Cl₂, -80 → 25 ℃",
        fig="p123a_fig1",
        note="97%. 5-fluoro-1-naphthol. 산에 민감한 화합물에도 쓸 수 있는 온화한 조건(본문). C–F 는 그대로 남는다. "
             "BBr₃ 에 dimethyl sulfide 를 함께 쓰면 arylmethyl ether 에 매우 효과적이다(본문)"),
    rxn("r06", "238", "CCCCOCCCC", "BBr₃", "CCCCBr.CCCCOB(OCCCC)OCCCC", cond="100 ℃, 20 min", fig="p123a_fig1",
        note="n-butyl bromide 77%. 한쪽 알킬은 브로민화물, 다른 쪽은 붕산 에스터 (n-BuO)₃B 로 간다"),
    rxn("r07", "238", "CCCCOB(OCCCC)OCCCC", "10% aq. NaOH", "CCCCO", fig="p123a_fig1",
        note="62%. 붕산 에스터를 가수분해해 butanol 을 꺼낸다. 함께 나오는 것은 B(ONa)₃"),
    rxn("r08", "238", "*O*", "BBr₃", "*OB(Br)Br.*Br", fig="p123a_fig2",
        note="일반식. ether 의 산소가 붕소에 붙고(첨가생성물), Br⁻ 하나가 떨어졌다가 알킬 탄소를 공격한다. "
             "끊기는 단계는 알킬기에 따라 S_N2 또는 S_N1(본문)"),
    rxn("r09", "238", "*OB(Br)Br", "H₂O", "*O", fig="p123a_fig2",
        note="일반식의 마지막 줄. 물로 처리하면 알코올과 B(OH)₃, HBr 이 나온다. "
             "책의 계수(2H₂O, HBr 하나)는 원자 수가 맞지 않고, 맞추면 3H₂O 와 2HBr 이다 — 계수는 묻지 않는다"),
    # ── 4.3.1 ether 절단: TMSI ──
    rxn("r10", "239", "COC1CCCCC1", "TMSI", "OC1CCCCC1.CI", fig="p123b_fig1",
        note="cyclohexanol 83-89%. 산소가 규소를 공격해 silyl oxonium 이 되고, 떨어져 나온 I⁻가 덜 막힌 CH₃ 를 공격한다(S_N2). "
             "그림은 silyl ether 와 그것을 푸는 물을 생략하고 알코올을 바로 적었다. 실온에서 짧은 시간에 끝난다(본문). "
             "benzyl·t-butyl 은 매우 빠르고 이차 ether 는 느려서, 이차 alkyl ether 에는 SiH₂I₂ 를 쓴다(본문)"),
    rxn("r11", "239", "C=CCOC(C)c1ccccc1", "TMSCl, NaI", "CC(O)c1ccccc1", cond="CH₃CN, 3 min", fig="p123b_fig1",
        note="90%. TMSI 는 비싸서 TMSCl 과 NaI 로 반응 중에 만들어 쓴다(phenyltrimethylsilane 과 I₂ 도 가능, 본문). "
             "allyl–O 가 끊어지고 1-phenylethanol 이 남는다. 왜 이차 benzyl 자리 대신 allyl 이 끊기는지는 책에 없으므로 묻지 않는다"),
    # ── 4.3.1 ether 절단: 산무수물 + Lewis 산 ──
    rxn("r12", "239", "[1*]O[1*]", "(RCO)₂O, MXₙ (BF₃, FeCl₃, MgBr₂)", "*C(=O)O[1*]", fig="p123b_fig2",
        note="일반식. 산무수물이 Lewis 산과 만나 acylium 이온(강한 친전자체)이 되고, ether 산소가 이를 공격해 acyl oxonium 이 된다. "
             "X⁻가 R¹ 하나를 떼어 가면 에스터가 남는다 — 알코올이 아니라 에스터가 나오는 절단. "
             "그림의 마지막 생성물은 손가락에 가려 보이지 않고, 에스터가 된다는 것은 본문에서 확인했다. R¹X 는 X⁻가 공격한다는 데서 이끌어 낸 것이다"),
    # ── 에스터 절단: 염기(비누화) ──
    rxn("r13", "240", NANA_ET, "i) aq. NaOH  ii) H₃O⁺", NANA_OH, fig="n240a_fig1",
        note="nanaomycin A(책의 nanamycin 은 오식). 염기로 가수분해한 뒤 산성으로 바꾸는 것이 산 촉매보다 안전하다(본문). "
             "반응은 곁사슬 C=O 에서만 일어나 두 입체중심은 그대로다. 책 그림은 거울상으로 그려져 있어 R/S 는 묻지 않는다"),
    # ── 에스터 절단: 산 ──
    rxn("r14", "240", "CCOC(=O)C(Cl)c1ccccc1", "c-HCl", "OC(=O)C(Cl)c1ccccc1", cond="CH₃CO₂H, 환류 1.5 h", fig="n240a_fig2",
        note="80-82%. 염기와 반응하기 쉬운 할로젠이 α 자리에 있어 산으로 가수분해한다. 용매로 아세트산을 쓴 예"),
    rxn("r15", "240", "O=C(OCc1ccccc1)N1CCCC1C(=O)OC(c1ccccc1)c1ccccc1", "98% HCOOH",
        "O=C(OCc1ccccc1)N1CCCC1C(=O)O", cond="1 h", fig="n240a_fig2",
        note="98%. Cbz-proline 의 diphenylmethyl ester 만 끊어지고 Cbz 는 남는다. 라세미화가 염려되는 아미노산이라 산을 쓴다(본문). "
             "책 그림에는 입체 표시가 없다. 그림의 온도 220 ℃ 는 formic acid 의 끓는점보다 훨씬 높아 오식으로 의심되므로 cond 에서 뺐고 묻지 않는다"),
    rxn("r16", "240", "NC(CCC(=O)OC(C)(C)C)C(=O)N*", "CF₃CO₂H", "NC(CCC(=O)O)C(=O)N*", cond="rt, 몇 분", fig="n240a_fig2",
        note="71%. * 는 펩타이드 나머지(His-Phe-Arg-Trp-Gly-OH, 책의 Try 는 tryptophan). 글루탐산 곁사슬의 t-butyl ester 만 끊어지고 "
             "펩타이드 결합은 남는다. t-butyl ester 는 알칼리로는 가수분해가 어렵다(본문)"),
    rxn("r17", "241", "COC(=O)c1c(C)cc(C)cc1C", "i) H₂SO₄  ii) H₂O", "OC(=O)c1c(C)cc(C)cc1C", fig="n241b_fig1",
        note="methyl mesitylenecarboxylate. C=O 가 양쪽 메틸에 막혀 물이 직접 붙지 못하므로, 황산에서 acylium 이온이 먼저 생기고 "
             "그다음 넣은 물이 붙는다(본문). 수율은 그림에 없다"),
    rxn("r18", "241", "CCOC(=O)C(C)(C)Oc1ccc(Cl)cc1", "i) 0.5 N NaOH  ii) H₃O⁺", "OC(=O)C(C)(C)Oc1ccc(Cl)cc1",
        cond="EtOH, 환류 2 h", fig="n241b_fig2",
        note="clofibrate → clofibric acid. 에스터 가수분해가 대한약전의 확인시험으로 쓰이는 예(본문). aryl ether 결합은 NaOH 에 끊어지지 않는다"),
    # ── 에스터 절단: TMSI ──
    rxn("r19", "241", "*C(=O)O[1*]", "TMSI", "*C(=O)O[Si](C)(C)C.[1*]I", fig="n241b_fig3",
        note="일반식(그림의 Si(CH₃)₄ 는 TMSI 의 오식). 표, R=CH₃ 일 때 R¹: CH₃ 5 h 86% · Et 20 h 62% · i-Pr 35 h 37% · t-Bu 0.5 h 100% · "
             "PhCH₂ 0.5 h 100%. R¹=CH₃ 일 때 R: i-Pr 9 h 79% · cyclohexyl 9 h 86%. "
             "메틸→에틸→아이소프로필로 느려지면 S_N2, t-butyl 과 benzyl 에서 다시 빨라지면 S_N1 로 읽는다(본문). 산 쪽 R 의 영향은 작다"),
    rxn("r20", "241", "CC(=O)OC(C)(C)C", "TMSI", "CC(=O)O[Si](C)(C)C.CC(C)(C)I", cond="0.5 h", fig="n241b_fig3",
        note="100%. 삼차인데도 가장 빠르다: 탄소양이온을 거치는 S_N1"),
    rxn("r21", "241", "CC(=O)OC", "TMSI", "CC(=O)O[Si](C)(C)C.CI", cond="5 h", fig="n241b_fig3",
        note="86%. 가장 덜 막힌 알킬이라 S_N2 계열(메틸·에틸·아이소프로필) 중 가장 빠르다"),
    rxn("r22", "242", "*C(=O)O[Si](C)(C)C", "H₂O", "*C(=O)O", fig="p124a_fig1",
        note="TMS ester(B)는 물로 가수분해되어 카복실산과 trimethylsilanol 이 된다. "
             "앞 단계는 C=O 산소가 규소에 붙은 O-silyloxonium(A)에서 I⁻가 R¹ 을 공격하는 것"),
]

cards = {
    "이탈기_바꾸기": ("산소에 무엇을 붙여 좋은 이탈기로 바꾸는가", [
        mol("*[O:1][1*]", "ether — 그대로는 RO⁻ 가 떠나야 해서 안 끊긴다", {1: "nu"}),
        mol("*[OH+:1][1*]", "H⁺ 가 붙은 oxonium (HI, HBr) — ROH 로 떠난다", {1: "lg"}),
        mol("*[O+:1]([1*])[B-](Br)(Br)Br", "BBr₃ 첨가생성물 — Br⁻ 를 내놓고 RO–BBr₂ 로 떠난다", {1: "lg"}),
        mol("*[O+:1]([1*])[Si](C)(C)C", "silyl oxonium (TMSI) — silyl ether 로 떠난다", {1: "lg"}),
        mol("CC(=O)[O+:1](*)[1*]", "acyl oxonium (산 무수물 + Lewis 산) — 에스터로 떠난다", {1: "lg"}),
    ]),
    "에스터의_두_자리": ("에스터의 두 C–O: 어느 쪽을 공격하느냐로 끊기는 결합이 갈린다", [
        mol("*[C:1](=O)O[1*]", "아실 C–O — HO⁻ 는 C=O 탄소를 공격한다", {1: "e"}),
        mol("*C(=O)O[CH2:2][1*]", "알킬 C–O — TMSI 의 I⁻ 는 산소 옆 알킬 탄소를 공격한다", {2: "e"}),
    ]),
    "산_절단의_세_길": ("산에서 에스터가 끊기는 세 길: 가운데에 무엇이 생기는가", [
        mol("*[C:1](=[OH+])O[1*]", "보통의 에스터 — H⁺ 가 붙은 C=O 를 물이 공격한다", {1: "e"}),
        mol("C[C+:1](C)C", "t-butyl ester — t-butyl 양이온이 떨어져 나간다", {1: "e"}),
        mol("Cc1cc(C)cc(C)c1[C:1]#[O+]", "막힌 에스터 — acylium 이온에 물이 붙는다", {1: "e"}),
    ]),
    "풀어_볼_기질": ("t-Butyl 3-(4-methoxyphenyl)propanoate", [
        mol("COc1ccc(CCC(=O)OC(C)(C)C)cc1", "왼쪽은 aryl methyl ether, 오른쪽은 t-butyl ester"),
    ]),
}

THEME = dict(id="T06", name="C–O 결합 절단: ether·에스터", section="4.3", pages="237-242",
             reactions=reactions, left_out=[], mechanisms=[], concepts=[], facts=[], cells=[], compare=[], cards=cards)
