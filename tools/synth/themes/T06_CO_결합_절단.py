"""T6 C–O 결합 절단: ether 절단과 에스터 절단 (4.3, 책 237-242쪽).
그림 11장(p122b 1장 · p123a 2장 · p123b 2장 · n240a 2장 · n241b 3장 · p124a 1장). 수율은 note 에만 적는다.
단계와 화살표는 b·c 단계에서 mechanisms 로 따로 적는다.
반응식 없이 본문에만 이름이 나오는 시약(기질이 적혀 있지 않아 반응으로 만들지 않음):
  238쪽 KI + 95% H₃PO₄ = HI 대신 · (CH₃)₂BBr, BF₃ + thiol = 산에 민감한 화합물용 온화한 Lewis 산
  238쪽 BBr₃ + dimethyl sulfide = arylmethyl ether 에 매우 효과적
  239쪽 SiH₂I₂ = TMSI 로는 느린 이차 alkyl ether 용 · phenyltrimethylsilane + I₂ = TMSI 를 반응 중에 만드는 다른 길"""
from schema import cell, concept, fact, mech, mol, rxn, step, table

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



# ── 메커니즘 ── 한 단계에 사건 하나. 책 그림이 여러 사건을 한 줄에 그리면 나눈 까닭을 source 에 적는다.
def new(smi, label="", roles=None, turn=None):
    return mol(smi, label, roles, turn, reagent=True)


TMS = "[Si:10]([CH3:16])([CH3:17])[CH3:18]"
MES = "c1c(C)cc(C)cc1C"                    # mesityl (구경만 하는 고리)
TFA = "[C:11](=[O:10])C(F)(F)F"            # trifluoroacetyl
H2SO4 = "O[S:40](=O)(=O)[O:5][H:6]"        # H⁺ 를 줄 H 는 6
HSO4 = "O[S:40](=O)(=O)[O-:5]"

mechanisms = [
    mech("T06-m01", "t-Butyl methyl ether 를 HI 로 끊기", "HI", reactions=["r01"], page="237-238",
         source="교재에 없음: 237쪽 그림은 양성자화와 t-butyl iodide 까지만 그린다. 양성자화 → 이온화 → 포획의 세 단계는 "
                "https://www.masterorganicchemistry.com/2014/11/19/ether-cleavage/ 를 따랐다(본문을 읽음)", steps=[
        step("산소가 H⁺ 를 받아 oxonium 이 됨", "양성자 이동",
             [mol("[CH3:1][O:2][C:3]([CH3:4])([CH3:5])[CH3:6]", "t-butyl methyl ether", {2: "nu"}),
              new("[H:7][I:8]", "HI", {7: "h"})],
             [mol("[CH3:1][O+:2]([H:7])[C:3]([CH3:4])([CH3:5])[CH3:6]", "oxonium 이온", {7: "h"}),
              mol("[I-:8]", "I⁻", {8: "nu"})],
             [(2, 7), ((7, 8), 8)], say="산소의 고립전자쌍이 H⁺ 를 받는다",
             pka="HI 약 −10 · 양성자가 붙은 ether 약 −3.5. 센 산이라 거의 다 넘어간다",
             why="이탈기가 나쁜 RO⁻ 에서 중성 ROH 로 바뀐다. 이 한 걸음이 없으면 ether 는 I⁻ 와 아무 일도 하지 않는다"),
        step("C–O 가 끊겨 삼차 탄소 양이온이 됨", "이온화 (SN1)",
             [mol("[CH3:1][O+:2]([H:7])[C:3]([CH3:4])([CH3:5])[CH3:6]", "oxonium 이온", {2: "lg"})],
             [mol("[C+:3]([CH3:4])([CH3:5])[CH3:6]", "t-butyl 양이온", {3: "e"}),
              mol("[CH3:1][O:2][H:7]", "methanol", {2: "lg"})],
             [((2, 3), 2)], say="결합 전자쌍을 산소가 가지고 떠나며 methanol 이 된다",
             why="두 쪽 가운데 더 안정한 양이온이 되는 쪽이 끊긴다. 메틸 양이온은 너무 불안정해 CH₃ 쪽은 끊기지 않는다"),
        step("I⁻ 가 양이온을 붙잡음", "친핵체 결합",
             [mol("[C+:3]([CH3:4])([CH3:5])[CH3:6]", "t-butyl 양이온", {3: "e"}), mol("[I-:8]", "I⁻", {8: "nu"})],
             [mol("[I:8][C:3]([CH3:4])([CH3:5])[CH3:6]", "t-butyl iodide")],
             [(8, 3)], say="I⁻ 의 전자쌍이 빈 자리로 들어간다", name="SN1",
             why="HI 가 남아 있으면 함께 생긴 methanol 도 CH₃I 가 된다(238쪽). 메틸 양이온은 생기지 않으므로 이쪽은 SN2 다(교재에 없음)")]),

    mech("T06-m02", "Aryl methyl ether 를 HBr 로 끊기 (guaiacol)", "48% HBr", cond="환류 7-8 h",
         reactions=["r03"], page="237", source="교재에 없음: 237쪽 그림은 반응식만 싣는다. 메틸 자리의 SN2 는 "
                "https://www.masterorganicchemistry.com/2014/11/19/ether-cleavage/ 를 따랐다(본문을 읽음)", steps=[
        step("메톡시 산소가 H⁺ 를 받음", "양성자 이동",
             [mol("[CH3:1][O:2]c1ccccc1O", "guaiacol (2-methoxyphenol)", {2: "nu"}), new("[H:3][Br:4]", "HBr", {3: "h"})],
             [mol("[CH3:1][O+:2]([H:3])c1ccccc1O", "oxonium 이온", {3: "h"}), mol("[Br-:4]", "Br⁻", {4: "nu"})],
             [(2, 3), ((3, 4), 4)], say="ether 산소가 H⁺ 를 받는다",
             pka="HBr 약 −9 · 양성자가 붙은 ether 약 −3.5",
             why="페놀의 OH 도 H⁺ 를 받을 수 있지만, 받아도 끊어질 결합이 없어 되돌아갈 뿐이다(교재에 없음)"),
        step("Br⁻ 가 메틸 탄소를 뒤에서 공격", "SN2",
             [mol("[CH3:1][O+:2]([H:3])c1ccccc1O", "oxonium 이온", {1: "e", 2: "lg"}),
              mol("[Br-:4]", "Br⁻", {4: "nu"})],
             [mol("[CH3:1][Br:4]", "CH₃Br"), mol("[O:2]([H:3])c1ccccc1O", "catechol", {2: "lg"})],
             [(4, 1), ((1, 2), 2)], say="가장 덜 막힌 메틸 탄소가 공격받고 페놀이 남는다",
             why="고리 쪽 C–O 는 끊기지 않는다. sp² 탄소는 뒤쪽이 고리로 막혀 SN2 가 안 되고 아릴 양이온은 매우 불안정하다(교재에 없음). "
                 "그래서 2-bromophenol 이 아니라 catechol 이 나온다")]),

    mech("T06-m03", "고리 ether 를 HCl 로 끊기 (THF)", "HCl(g)", cond="반응액에 포화, 환류 4 h",
         reactions=["r04"], page="237", source="교재에 없음: 237쪽 그림은 반응식만 싣는다. 단계는 앞의 ether 절단과 같다", steps=[
        step("고리 산소가 H⁺ 를 받음", "양성자 이동",
             [mol("[CH2:1]1[CH2:2][CH2:3][CH2:4][O:5]1", "THF", {5: "nu"}), new("[H:6][Cl:7]", "HCl", {6: "h"})],
             [mol("[CH2:1]1[CH2:2][CH2:3][CH2:4][O+:5]1[H:6]", "고리 oxonium 이온", {6: "h"}),
              mol("[Cl-:7]", "Cl⁻", {7: "nu"})],
             [(5, 6), ((6, 7), 7)], say="산소가 H⁺ 를 받는다", pka="HCl −7 · 양성자가 붙은 ether 약 −3.5",
             why="고리·벤질·알릴·삼차 alkyl ether 는 HCl 로도 끊긴다(237쪽). 보통의 ether 에는 잘 듣지 않는다(교재에 없음)"),
        step("Cl⁻ 가 일차 탄소를 공격해 고리가 열림", "SN2 (고리 열림)",
             [mol("[CH2:1]1[CH2:2][CH2:3][CH2:4][O+:5]1[H:6]", "고리 oxonium 이온", {1: "e", 5: "lg"}),
              mol("[Cl-:7]", "Cl⁻", {7: "nu"})],
             [mol("[Cl:7][CH2:1][CH2:2][CH2:3][CH2:4][O:5][H:6]", "4-chlorobutan-1-ol", {5: "lg"})],
             [(7, 1), ((1, 5), 5)], say="Cl 이 들어오고 C–O 가 끊기지만 두 조각은 사슬로 이어져 있다",
             why="사슬 ether 라면 두 조각으로 갈라져 알코올과 할로젠화물이 따로 나온다. 고리라서 한 분자에 둘 다 남는다")]),

    mech("T06-m04", "BBr₃ 로 ether 끊기", "BBr₃", cond="100 ℃, 20 min",
         reactions=["r06", "r08"], page="238",
         source="교재 238쪽 그림이 첨가생성물 → Br⁻ 이탈 → 알킬 공격의 세 줄을 싣는다(일반식 RO–R). 기질은 같은 쪽의 dibutyl ether 로 적었다. "
                "RO–BBr₂ 를 물로 푸는 단계는 따로 그리지 않았다(책에 적힌 물의 계수가 맞지 않는다). "
                "바깥 자료는 BBr₃ 가 붙은 분자 둘이 반응하는 길도 적는다(https://en.wikipedia.org/wiki/Boron_tribromide, 해당 문단을 읽음): 어느 길인지는 묻지 않는다", steps=[
        step("ether 산소가 붕소에 붙음", "Lewis 산-염기 첨가생성물",
             [mol("[CH3:4][CH2:3][CH2:2][CH2:1][O:5][CH2:11][CH2:12][CH2:13][CH3:14]", "dibutyl ether", {5: "nu"}),
              new("[B:20]([Br:21])([Br:22])[Br:23]", "BBr₃", {20: "e"})],
             [mol("[CH3:4][CH2:3][CH2:2][CH2:1][O+:5]([CH2:11][CH2:12][CH2:13][CH3:14])[B-:20]([Br:21])([Br:22])[Br:23]",
                  "첨가생성물")],
             [(5, 20)], say="산소의 고립전자쌍이 붕소의 빈 자리로 들어간다",
             why="붕소는 바깥 전자가 여섯뿐이라 전자쌍을 받는다. H⁺ 대신 붕소를 붙이면 센 산을 쓰지 않아도 산소가 양전하를 띤다"),
        step("붕소에서 Br⁻ 가 떨어져 나옴", "이온화",
             [mol("[CH3:4][CH2:3][CH2:2][CH2:1][O+:5]([CH2:11][CH2:12][CH2:13][CH3:14])[B-:20]([Br:21])([Br:22])[Br:23]",
                  "첨가생성물", {21: "lg"})],
             [mol("[CH3:4][CH2:3][CH2:2][CH2:1][O+:5]([CH2:11][CH2:12][CH2:13][CH3:14])[B:20]([Br:22])[Br:23]",
                  "RO⁺(R)–BBr₂"), mol("[Br-:21]", "Br⁻", {21: "nu"})],
             [((20, 21), 21)], say="붕소에 붙어 있던 Br 하나가 전자쌍을 가지고 떠난다",
             why="이 Br⁻ 가 다음 단계의 친핵체다. 시약 하나가 산소를 붙잡는 일과 친핵체를 대는 일을 함께 한다"),
        step("Br⁻ 가 알킬 탄소를 공격", "SN2",
             [mol("[CH3:4][CH2:3][CH2:2][CH2:1][O+:5]([CH2:11][CH2:12][CH2:13][CH3:14])[B:20]([Br:22])[Br:23]",
                  "RO⁺(R)–BBr₂", {1: "e", 5: "lg"}), mol("[Br-:21]", "Br⁻", {21: "nu"})],
             [mol("[CH3:4][CH2:3][CH2:2][CH2:1][Br:21]", "n-butyl bromide (77%)"),
              mol("[CH3:14][CH2:13][CH2:12][CH2:11][O:5][B:20]([Br:22])[Br:23]", "BuO–BBr₂", {5: "lg"})],
             [(21, 1), ((1, 5), 5)], say="일차 탄소가 뒤에서 공격받고 붕산 에스터가 남는다",
             why="끊기는 단계는 알킬기에 따라 SN2 이거나 SN1 이다(238쪽). 일차 butyl 이라 SN2 다. "
                 "물을 넣으면 RO–BBr₂ 가 알코올이 되고, 여기서는 (n-BuO)₃B 를 NaOH 로 풀어 butanol 을 얻는다")]),

    mech("T06-m05", "TMSI 로 ether 끊기 (물로 마무리)", "TMSI", reactions=["r10"], page="238-239",
         source="교재 239쪽 그림이 silyl oxonium 과 I⁻ 의 공격을 그린다. 책 그림은 silyl ether 와 그것을 푸는 물 단계를 생략하고 "
                "알코올을 바로 적는다(3~5단계는 보탠 것이다: https://en.wikipedia.org/wiki/Trimethylsilyl_iodide 가 "
                "'silyl ethers … that can be hydrolyzed to alcohols' 라고 적는다, 본문을 읽음). "
                "TMS ether 가 산에 가장 약한 silyl ether 라는 것은 https://pmc.ncbi.nlm.nih.gov/articles/PMC5509224 (검색 요약으로 봄). "
                "H⁺ 가 먼저 붙는 순서는 이 테마의 원리로 세운 것이고 직접 적은 자료는 찾지 못했다: 순서는 묻지 않는다",
         also="물이 규소를 먼저 공격하고 H⁺ 가 나중에 옮겨 가는 그림", steps=[
        step("산소가 규소를 공격해 silyl oxonium 이 됨", "규소에서의 치환",
             [mol("[CH3:1][O:2]C1CCCCC1", "cyclohexyl methyl ether", {2: "nu"}),
              new(f"[I:14]{TMS}", "TMSI", {10: "e", 14: "lg"})],
             [mol(f"[CH3:1][O+:2]({TMS})C1CCCCC1", "silyl oxonium 이온"), mol("[I-:14]", "I⁻", {14: "lg"})],
             [(2, 10), ((10, 14), 14)], say="산소가 규소에 붙고 I⁻ 가 떨어져 나온다",
             why="규소는 산소와 아주 강한 결합을 만든다. 여기서도 나쁜 이탈기 RO⁻ 가 silyl ether 로 바뀐다"),
        step("I⁻ 가 덜 막힌 메틸을 공격", "SN2",
             [mol(f"[CH3:1][O+:2]({TMS})C1CCCCC1", "silyl oxonium 이온", {1: "e", 2: "lg"}),
              mol("[I-:14]", "I⁻", {14: "nu"})],
             [mol("[CH3:1][I:14]", "CH₃I"), mol(f"[O:2]({TMS})C1CCCCC1", "silyl ether", {2: "lg"})],
             [(14, 1), ((1, 2), 2)], say="막힌 이차 탄소 대신 메틸이 공격받는다",
             why="메틸·벤질·t-butyl 은 빠르고 이차 alkyl ether 는 느리다(239쪽). 느릴 때는 SiH₂I₂ 를 쓴다"),
        step("silyl ether 의 산소가 H⁺ 를 받음", "양성자 이동",
             [mol(f"[O:2]({TMS})C1CCCCC1", "silyl ether", {2: "nu"}),
              new("[H:31][O+:30]([H:32])[H:33]", "H₃O⁺ (남은 HI 와 물)", {31: "h"})],
             [mol(f"[H:31][O+:2]({TMS})C1CCCCC1", "양성자가 붙은 silyl ether", {31: "h"}),
              mol("[O:30]([H:32])[H:33]", "H₂O", {30: "nu"})],
             [(2, 31), ((30, 31), 30)], say="뒤처리의 산이 산소에 H⁺ 를 준다",
             why="여기서도 RO⁻ 대신 ROH 로 떠나게 만든다. TMSI 가 물을 만나면 HI 가 생겨 산성이 된다(교재에 없음)"),
        step("물이 규소를 공격하고 알코올이 떠남", "규소에서의 치환",
             [mol(f"[H:31][O+:2]({TMS})C1CCCCC1", "양성자가 붙은 silyl ether", {10: "e", 2: "lg"}),
              mol("[O:30]([H:32])[H:33]", "H₂O", {30: "nu"})],
             [mol("[H:31][O:2]C1CCCCC1", "cyclohexanol (83-89%)", {2: "lg"}),
              mol(f"[H:32][O+:30]([H:33]){TMS}", "양성자가 붙은 silanol")],
             [(30, 10), ((10, 2), 2)], say="물의 산소가 규소에 붙고 Si–O 가 끊긴다",
             why="끊기는 것은 C–O 가 아니라 Si–O 다. 물과 새 Si–O 결합이 생기므로 강한 Si–O 도 끊길 수 있다"),
        step("silanol 이 H⁺ 를 잃음", "양성자 이동",
             [mol(f"[H:32][O+:30]([H:33]){TMS}", "양성자가 붙은 silanol", {32: "h"}),
              new("[O:20]([H:21])[H:22]", "H₂O", {20: "nu"})],
             [mol(f"[O:30]([H:33]){TMS}", "trimethylsilanol"),
              mol("[H:32][O+:20]([H:21])[H:22]", "H₃O⁺ (되살아남)", {32: "h"})],
             [(20, 32), ((30, 32), 30)], say="물이 H⁺ 를 가져가고 산이 되살아난다")]),

    mech("T06-m06", "산무수물과 Lewis 산으로 ether 끊기", "(CH₃CO)₂O, BF₃",
         start="diethyl ether", reactions=["r12"], page="239",
         source="교재 239쪽 그림은 acylium 이온이 생기는 줄과 ether 가 공격해 acyl oxonium 이 되는 줄을 싣고, 마지막 생성물은 손가락에 가려 보이지 않는다. "
                "기질은 책이 R¹–O–R¹ 로만 적어 diethyl ether 로 정했다. 책은 X⁻ 가 R¹ 을 떼어 간다고 적지만 BF₃ 에는 떨어질 X 가 없어 "
                "짝음이온의 acetate 산소가 공격하는 것으로 그렸다(교재에 없음). FeCl₃·MgBr₂ 라면 X⁻ 가 공격한다",
         also="마지막에 X⁻(FeCl₃·MgBr₂ 의 할로젠)가 R¹ 을 공격해 R¹X 가 나오는 그림 (책 그림의 방식)", steps=[
        step("산무수물의 카보닐 산소가 붕소에 붙음", "Lewis 산-염기 첨가생성물",
             [new("[CH3:1][C:2](=[O:3])[O:4][C:5](=[O:6])[CH3:7]", "acetic anhydride", {3: "nu"}),
              new("[B:30]([F:31])([F:32])[F:33]", "BF₃ (Lewis 산)", {30: "e"})],
             [mol("[CH3:1][C:2](=[O+:3][B-:30]([F:31])([F:32])[F:33])[O:4][C:5](=[O:6])[CH3:7]", "첨가생성물")],
             [(3, 30)], say="카보닐 산소의 고립전자쌍이 붕소로 들어간다",
             why="붕소가 전자를 끌어당기면 가운데 C–O 가 약해진다"),
        step("C–O 가 끊겨 acylium 이온이 생김", "이온화",
             [mol("[CH3:1][C:2](=[O+:3][B-:30]([F:31])([F:32])[F:33])[O:4][C:5](=[O:6])[CH3:7]", "첨가생성물")],
             [mol("[CH3:7][C:5]#[O+:6]", "acylium 이온", {5: "e"}),
              mol("[CH3:1][C:2](=[O:4])[O:3][B-:30]([F:31])([F:32])[F:33]", "짝음이온 [AcO–BF₃]⁻", {4: "nu"})],
             [(6, (5, 6)), ((5, 4), (4, 2)), ((2, 3), 3)], say="산소가 전자쌍을 밀어 C≡O⁺ 를 만들고, 끊긴 결합의 전자쌍은 반대쪽에서 C=O 가 된다",
             why="acylium 이온은 탄소에 양전하가 몰린 아주 센 친전자체다. 직선 모양이라 큰 기 사이로도 들어간다(교재에 없음)"),
        step("ether 산소가 acylium 을 공격", "카보닐 식 첨가",
             [new("[CH3:20][CH2:21][O:22][CH2:23][CH3:24]", "diethyl ether", {22: "nu"}),
              mol("[CH3:7][C:5]#[O+:6]", "acylium 이온", {5: "e"})],
             [mol("[CH3:7][C:5](=[O:6])[O+:22]([CH2:21][CH3:20])[CH2:23][CH3:24]", "acyl oxonium 이온")],
             [(22, 5), ((5, 6), 6)], say="ether 산소가 탄소에 붙고 C≡O⁺ 가 C=O 로 돌아온다",
             why="산소에 아실기와 알킬 둘이 붙었다. 이제 알킬 하나만 떨어지면 에스터가 남는다"),
        step("짝음이온의 산소가 에틸 탄소를 공격", "SN2",
             [mol("[CH3:1][C:2](=[O:4])[O:3][B-:30]([F:31])([F:32])[F:33]", "짝음이온", {4: "nu"}),
              mol("[CH3:7][C:5](=[O:6])[O+:22]([CH2:21][CH3:20])[CH2:23][CH3:24]", "acyl oxonium 이온", {23: "e", 22: "lg"})],
             [mol("[CH3:7][C:5](=[O:6])[O:22][CH2:21][CH3:20]", "ethyl acetate", {22: "lg"}),
              mol("[CH3:1][C:2](=[O+:4][CH2:23][CH3:24])[O:3][B-:30]([F:31])([F:32])[F:33]", "또 하나의 에스터 (BF₃ 가 붙은 채)")],
             [(4, 23), ((23, 22), 22)], say="에틸 하나가 떨어져 나가 두 조각 모두 에스터가 된다",
             why="앞의 시약들에서는 산소에 붙었던 것이 마지막에 H 로 바뀌어 알코올이 나왔다. 여기서는 아실기가 그대로 남아 에스터가 된다"),
        step("BF₃ 가 떨어져 나옴", "Lewis 산 되살아남",
             [mol("[CH3:1][C:2](=[O+:4][CH2:23][CH3:24])[O:3][B-:30]([F:31])([F:32])[F:33]", "BF₃ 가 붙은 에스터")],
             [mol("[CH3:1][C:2](=[O:3])[O:4][CH2:23][CH3:24]", "ethyl acetate"),
              mol("[B:30]([F:31])([F:32])[F:33]", "BF₃ (되살아남)")],
             [((30, 3), (3, 2)), ((2, 4), 4)], say="O–B 의 전자쌍이 C=O 가 되고 Lewis 산이 풀려난다",
             why="Lewis 산은 닳지 않고 다시 쓰인다. 촉매량으로 충분한 까닭이다(교재에 없음)")]),

    mech("T06-m07", "에스터의 비누화 (clofibrate)", "i) 0.5 N NaOH  ii) H₃O⁺", cond="EtOH, 환류 2 h",
         reactions=["r18"], page="240-241",
         source="교재에 없음: 240-241쪽은 반응식만 싣는다. 첨가-제거와 마지막 양성자 이동은 "
                "https://openstax.org/books/organic-chemistry/pages/21-6-chemistry-of-esters (해당 부분을 읽음)와 "
                "https://www.masterorganicchemistry.com/2022/10/03/saponification-of-esters/ 를 따랐다", steps=[
        step("HO⁻ 가 카보닐 탄소를 공격", "카보닐 첨가",
             [mol("[CH3:1][CH2:2][O:3][C:4](=[O:5])[C:6]([CH3:7])([CH3:8])[O:9]c1ccc(Cl)cc1", "clofibrate", {4: "e"}),
              new("[O-:10][H:11]", "HO⁻ (NaOH)", {10: "nu"})],
             [mol("[CH3:1][CH2:2][O:3][C:4]([O-:5])([O:10][H:11])[C:6]([CH3:7])([CH3:8])[O:9]c1ccc(Cl)cc1", "사면체 중간체")],
             [(10, 4), ((4, 5), 5)], say="HO⁻ 가 탄소에 붙고 C=O 전자쌍이 산소로 올라간다",
             why="ether 에는 없는 길이다. C=O 가 있어 친핵체를 받아들일 수 있으므로 산소를 먼저 활성화하지 않아도 된다. "
                 "같은 분자의 aryl ether 는 NaOH 에 끄떡없다"),
        step("C=O 가 되살아나며 ethoxide 가 떨어져 나감", "제거",
             [mol("[CH3:1][CH2:2][O:3][C:4]([O-:5])([O:10][H:11])[C:6]([CH3:7])([CH3:8])[O:9]c1ccc(Cl)cc1",
                  "사면체 중간체", {5: "nu", 3: "lg"})],
             [mol("[O:5]=[C:4]([O:10][H:11])[C:6]([CH3:7])([CH3:8])[O:9]c1ccc(Cl)cc1", "clofibric acid"),
              mol("[CH3:1][CH2:2][O-:3]", "ethoxide", {3: "lg"})],
             [(5, (4, 5)), ((4, 3), 3)], say="산소가 전자쌍을 밀어 C=O 를 되살리고 RO⁻ 가 떠난다",
             why="RO⁻ 는 나쁜 이탈기지만 여기서는 옆의 O⁻ 가 전자쌍을 밀어 주고 C=O 가 다시 생기는 이득이 있다(교재에 없음). "
                 "끊긴 것은 아실 C–O 다"),
        step("Ethoxide 가 산의 H⁺ 를 가져감", "양성자 이동",
             [mol("[CH3:1][CH2:2][O-:3]", "ethoxide", {3: "nu"}),
              mol("[O:5]=[C:4]([O:10][H:11])[C:6]([CH3:7])([CH3:8])[O:9]c1ccc(Cl)cc1", "clofibric acid", {11: "h"})],
             [mol("[CH3:1][CH2:2][O:3][H:11]", "ethanol", {11: "h"}),
              mol("[O:5]=[C:4]([O-:10])[C:6]([CH3:7])([CH3:8])[O:9]c1ccc(Cl)cc1", "carboxylate")],
             [(3, 11), ((10, 11), 10)], say="카복실산의 H⁺ 가 alkoxide 로 넘어간다",
             pka="카복실산 약 5 · 알코올 약 16. 거의 완전히 넘어간다",
             why="이 단계 때문에 비누화는 되돌아가지 않는다. 음전하를 띤 carboxylate 는 RO⁻ 를 받아들이지 않는다. "
                 "그래서 HO⁻ 는 촉매가 아니라 에스터 하나에 하나씩 쓰인다"),
        step("산을 넣어 카복실산을 꺼냄", "양성자 이동",
             [mol("[O:5]=[C:4]([O-:10])[C:6]([CH3:7])([CH3:8])[O:9]c1ccc(Cl)cc1", "carboxylate", {10: "nu"}),
              new("[H:20][O+:21]([H:22])[H:23]", "H₃O⁺ (ii 단계)", {20: "h"})],
             [mol("[O:5]=[C:4]([O:10][H:20])[C:6]([CH3:7])([CH3:8])[O:9]c1ccc(Cl)cc1", "clofibric acid", {20: "h"}),
              mol("[O:21]([H:22])[H:23]", "H₂O")],
             [(10, 20), ((20, 21), 21)], say="염을 산성으로 바꾸면 카복실산이 된다",
             pka="H₃O⁺ 0 · 카복실산 약 5",
             why="반응식의 ii) H₃O⁺ 가 이 단계다. 대한약전은 이 가수분해로 clofibrate 를 확인한다")]),

    mech("T06-m08", "산 가수분해 ①: 보통의 에스터", "c-HCl", cond="CH₃CO₂H, 환류 1.5 h",
         reactions=["r14"], page="240",
         source="교재에 없음: 240쪽은 반응식만 싣는다. 여섯 단계는 Fischer 에스터화의 역반응이다 "
                "(https://openstax.org/books/organic-chemistry/pages/21-6-chemistry-of-esters, 해당 부분을 읽음. "
                "https://en.wikipedia.org/wiki/Ester_hydrolysis 도 'the reverse of Fischer esterification' 이라고 적는다)", steps=[
        step("카보닐 산소가 H⁺ 를 받음", "양성자 이동",
             [mol("[CH3:1][CH2:2][O:3][C:4](=[O:5])[CH:6]([Cl:7])c1ccccc1", "ethyl α-chlorophenylacetate", {5: "nu"}),
              new("[H:20][O+:21]([H:22])[H:23]", "H₃O⁺ (진한 HCl)", {20: "h"})],
             [mol("[CH3:1][CH2:2][O:3][C:4](=[O+:5][H:20])[CH:6]([Cl:7])c1ccccc1", "양성자가 붙은 에스터", {20: "h"}),
              mol("[O:21]([H:22])[H:23]", "H₂O")],
             [(5, 20), ((20, 21), 21)], say="카보닐 산소가 H⁺ 를 받는다", pka="H₃O⁺ 0 · 양성자가 붙은 에스터 약 −6",
             why="염기가 아니라 산을 쓰므로 센 친핵체가 없다. 대신 탄소를 전자가 더 모자라게 해서 약한 물도 붙을 수 있게 만든다"),
        step("물이 카보닐 탄소를 공격", "카보닐 첨가",
             [mol("[CH3:1][CH2:2][O:3][C:4](=[O+:5][H:20])[CH:6]([Cl:7])c1ccccc1", "양성자가 붙은 에스터", {4: "e"}),
              new("[O:30]([H:31])[H:32]", "H₂O (친핵체)", {30: "nu"})],
             [mol("[CH3:1][CH2:2][O:3][C:4]([O:5][H:20])([O+:30]([H:31])[H:32])[CH:6]([Cl:7])c1ccccc1", "사면체 중간체 (양전하)")],
             [(30, 4), ((4, 5), 5)], say="물의 산소가 탄소에 붙고 탄소는 sp³ 가 된다",
             why="물은 약한 친핵체라 양성자화되지 않은 에스터는 거의 공격하지 못한다. 물을 많이 넣어 평형을 민다"),
        step("물이 H⁺ 를 받아 간다", "양성자 이동",
             [mol("[CH3:1][CH2:2][O:3][C:4]([O:5][H:20])([O+:30]([H:31])[H:32])[CH:6]([Cl:7])c1ccccc1",
                  "사면체 중간체 (양전하)", {31: "h"}), mol("[O:21]([H:22])[H:23]", "H₂O", {21: "nu"})],
             [mol("[CH3:1][CH2:2][O:3][C:4]([O:5][H:20])([O:30][H:32])[CH:6]([Cl:7])c1ccccc1", "중성 사면체 중간체"),
              mol("[H:31][O+:21]([H:22])[H:23]", "H₃O⁺", {31: "h"})],
             [(21, 31), ((30, 31), 30)], say="새로 붙은 산소에서 H⁺ 가 빠진다", pka="양전하를 띤 O 의 H 는 매우 센 산 · H₃O⁺ 0"),
        step("떠날 OEt 의 산소가 H⁺ 를 받음", "양성자 이동",
             [mol("[CH3:1][CH2:2][O:3][C:4]([O:5][H:20])([O:30][H:32])[CH:6]([Cl:7])c1ccccc1", "중성 사면체 중간체", {3: "nu"}),
              mol("[H:31][O+:21]([H:22])[H:23]", "H₃O⁺", {31: "h"})],
             [mol("[CH3:1][CH2:2][O+:3]([H:31])[C:4]([O:5][H:20])([O:30][H:32])[CH:6]([Cl:7])c1ccccc1",
                   "떠날 준비가 된 중간체", {31: "h"}), mol("[O:21]([H:22])[H:23]", "H₂O")],
             [(3, 31), ((31, 21), 21)], say="어느 산소가 떠날지가 여기서 정해진다",
             why="EtO⁻ 로는 떠날 수 없지만 EtOH 로는 떠날 수 있다. 산을 쓰는 길의 핵심이다"),
        step("C=O 가 되살아나며 ethanol 이 떠남", "제거",
             [mol("[CH3:1][CH2:2][O+:3]([H:31])[C:4]([O:5][H:20])([O:30][H:32])[CH:6]([Cl:7])c1ccccc1",
                  "떠날 준비가 된 중간체", {3: "lg"})],
             [mol("[H:20][O+:5]=[C:4]([O:30][H:32])[CH:6]([Cl:7])c1ccccc1", "양성자가 붙은 카복실산"),
              mol("[CH3:1][CH2:2][O:3][H:31]", "ethanol", {3: "lg"})],
             [(5, (4, 5)), ((4, 3), 3)], say="산소가 전자쌍을 밀어 C=O 를 되살리고 알코올이 떠난다",
             why="끊긴 것은 아실 C–O 다. α 자리의 Cl 은 건드리지 않는다 — 염기를 쓰지 못하는 까닭이 이 Cl 이다"),
        step("물이 H⁺ 를 가져가 카복실산이 됨", "양성자 이동",
             [mol("[H:20][O+:5]=[C:4]([O:30][H:32])[CH:6]([Cl:7])c1ccccc1", "양성자가 붙은 카복실산", {20: "h"}),
              mol("[O:21]([H:22])[H:23]", "H₂O", {21: "nu"})],
             [mol("[O:5]=[C:4]([O:30][H:32])[CH:6]([Cl:7])c1ccccc1", "α-chlorophenylacetic acid (80-82%)"),
              mol("[H:20][O+:21]([H:22])[H:23]", "H₃O⁺ (촉매 되살아남)", {20: "h"})],
             [(21, 20), ((20, 5), 5)], say="H⁺ 가 빠져 카복실산이 되고 산이 되살아난다",
             why="모든 단계가 되돌아갈 수 있다. 물을 많이 넣어야 가수분해 쪽으로 간다")]),

    mech("T06-m09", "산 가수분해 ②: t-Butyl ester", "CF₃CO₂H", cond="rt, 몇 분",
         reactions=["r16"], page="240",
         source="교재에 없음: 240쪽은 반응식만 싣고 't-butyl ester 는 알칼리성 가수분해가 어렵다'고만 적는다. "
                "기질은 책의 펩타이드 대신 t-butyl acetate 로 했다. 알킬 C–O 가 끊겨 t-butyl 양이온이 나오는 길은 "
                "https://publish.csiro.au/ch/CH9690019 (검색 요약으로 봄). 양이온의 끝은 책에 없다: 알켄이 되거나 다른 친핵체를 알킬화해, "
                "Boc 벗기기에서는 scavenger 를 넣는다(https://en.wikipedia.org/wiki/Tert-Butyloxycarbonyl_protecting_group, "
                "'the tendency of the t-butyl cation intermediate to alkylate other nucleophiles', 본문을 읽음)",
         also="양이온이 알켄이 되는 대신 anisole 같은 친핵체에 붙잡히는 그림", steps=[
        step("카보닐 산소가 H⁺ 를 받음", "양성자 이동",
             [mol("[CH3:1][C:2](=[O:3])[O:4][C:5]([CH3:6])([CH3:7])[CH2:8][H:14]", "t-butyl acetate", {3: "nu"}),
              new("[O:10]=[C:11]([O:12][H:13])C(F)(F)F", "CF₃CO₂H", {13: "h"})],
             [mol("[CH3:1][C:2](=[O+:3][H:13])[O:4][C:5]([CH3:6])([CH3:7])[CH2:8][H:14]", "양성자가 붙은 에스터", {13: "h"}),
              mol("[O:10]=[C:11]([O-:12])C(F)(F)F", "trifluoroacetate", {12: "nu"})],
             [(3, 13), ((12, 13), 12)], say="센 산이 카보닐 산소에 H⁺ 를 준다",
             pka="CF₃CO₂H 0.2 · 보통 카복실산 약 5. 불소 셋이 음전하를 나누어 받아 훨씬 센 산이다",
             why="여기까지는 ① 과 같다. 다음 단계에서 길이 갈린다"),
        step("알킬 C–O 가 끊겨 t-butyl 양이온이 떨어져 나감", "이온화",
             [mol("[CH3:1][C:2](=[O+:3][H:13])[O:4][C:5]([CH3:6])([CH3:7])[CH2:8][H:14]", "양성자가 붙은 에스터")],
             [mol("[CH3:1][C:2](=[O:4])[O:3][H:13]", "acetic acid"),
              mol("[C+:5]([CH3:6])([CH3:7])[CH2:8][H:14]", "t-butyl 양이온", {5: "e"})],
             [((5, 4), (4, 2)), ((2, 3), 3)],
             say="C–O 의 전자쌍이 C=O 가 되고, 원래 C=O 의 전자쌍은 H⁺ 가 붙은 산소로 간다",
             why="물이 공격하기를 기다리지 않는다. 삼차라 양이온이 안정해 이 길이 훨씬 빠르고, 그래서 실온 몇 분이면 끝난다. "
                 "끊긴 것은 아실 C–O 가 아니라 알킬 C–O 다 — 비누화와 정반대 자리다"),
        step("양이온이 H⁺ 를 잃어 알켄이 됨", "E1",
             [mol("[C+:5]([CH3:6])([CH3:7])[CH2:8][H:14]", "t-butyl 양이온", {5: "e", 14: "h"}),
              mol("[O:10]=[C:11]([O-:12])C(F)(F)F", "trifluoroacetate (약한 염기)", {12: "nu"})],
             [mol("[CH2:8]=[C:5]([CH3:6])[CH3:7]", "isobutene"),
              mol("[H:14][O:12][C:11](=[O:10])C(F)(F)F", "CF₃CO₂H (되살아남)", {14: "h"})],
             [(12, 14), ((8, 14), (5, 8))], say="옆 탄소의 H 가 떨어지고 그 전자쌍이 이중결합이 된다",
             why="양이온을 그대로 두면 펩타이드의 다른 자리를 알킬화한다. 그래서 Boc 를 벗길 때는 anisole 같은 "
                 "붙잡이(scavenger)를 함께 넣는다(교재에 없음)")]),

    mech("T06-m10", "산 가수분해 ③: 양옆이 막힌 방향족 에스터", "i) H₂SO₄  ii) H₂O",
         reactions=["r17"], page="241",
         source="교재 241쪽 본문이 '황산에 의하여 acylium 이온으로 변환된 다음 가해지는 물에 의하여 카복실산이 된다'고 적고 그림도 "
                "acylium 이온을 싣는다. 양성자가 어느 산소에 붙는지와 마지막 탈양성자화는 보탠 것이다(교재에 없음)",
         also="H⁺ 가 카보닐 산소에 먼저 붙은 뒤 OCH₃ 로 옮겨 가는 그림, 마지막에 HSO₄⁻ 대신 물이 H⁺ 를 가져가는 그림", steps=[
        step("알코올 쪽 산소가 H⁺ 를 받음", "양성자 이동",
             [mol(f"[CH3:20][O:4][C:2](=[O:3]){MES}", "methyl 2,4,6-trimethylbenzoate", {4: "nu"}),
              new(H2SO4, "H₂SO₄", {6: "h"})],
             [mol(f"[CH3:20][O+:4]([H:6])[C:2](=[O:3]){MES}", "양성자가 붙은 에스터", {6: "h"}), mol(HSO4, "HSO₄⁻")],
             [(4, 6), ((5, 6), 5)], say="떠날 산소 쪽에 H⁺ 가 붙는다",
             pka="H₂SO₄ 약 −3 · 양성자가 붙은 에스터 약 −6(카보닐 산소에 붙은 것의 값). 진한 황산이라 조금이라도 붙으면 다음이 빠르다",
             why="양쪽 메틸기가 C=O 를 막아 물이 다가갈 수 없다. 첨가부터 할 수 없으니 먼저 떼어 내는 수밖에 없다"),
        step("CH₃OH 가 떠나며 acylium 이온이 생김", "이온화",
             [mol(f"[CH3:20][O+:4]([H:6])[C:2](=[O:3]){MES}", "양성자가 붙은 에스터", {4: "lg"})],
             [mol(f"[C:2](#[O+:3]){MES}", "acylium 이온", {2: "e"}), mol("[CH3:20][O:4][H:6]", "methanol", {4: "lg"})],
             [(3, (2, 3)), ((2, 4), 4)], say="카보닐 산소가 전자쌍을 밀어 C≡O⁺ 를 만들고 methanol 이 떠난다",
             why="첨가-제거가 아니라 제거-첨가로 순서가 바뀌었다(교재에 없음). acylium 은 C–C≡O 가 일직선이라 "
                 "메틸기 사이에도 자리가 난다"),
        step("나중에 넣은 물이 acylium 을 공격", "카보닐 식 첨가",
             [mol(f"[C:2](#[O+:3]){MES}", "acylium 이온", {2: "e"}), new("[O:30]([H:31])[H:32]", "H₂O (ii 단계)", {30: "nu"})],
             [mol(f"[O:3]=[C:2]([O+:30]([H:31])[H:32]){MES}", "양성자가 붙은 카복실산")],
             [(30, 2), ((2, 3), 3)], say="물이 탄소에 붙고 C≡O⁺ 가 C=O 로 돌아온다",
             why="책이 물을 '나중에 가한다'고 적는 까닭이다. 처음부터 물이 많으면 황산이 묽어져 acylium 이 생기지 않는다(교재에 없음)"),
        step("HSO₄⁻ 가 H⁺ 를 가져감", "양성자 이동",
             [mol(f"[O:3]=[C:2]([O+:30]([H:31])[H:32]){MES}", "양성자가 붙은 카복실산", {31: "h"}), mol(HSO4, "HSO₄⁻", {5: "nu"})],
             [mol(f"[O:3]=[C:2]([O:30][H:32]){MES}", "2,4,6-trimethylbenzoic acid"), mol(H2SO4.replace("[H:6]", "[H:31]"), "H₂SO₄ (되살아남)", {31: "h"})],
             [(5, 31), ((30, 31), 30)], say="H⁺ 가 빠져 카복실산이 되고 산이 되살아난다",
             why="끊긴 것은 아실 C–O 다. ① 과 끊기는 자리는 같고 순서만 다르다")]),

    mech("T06-m11", "TMSI 로 에스터 끊기 (물로 마무리)", "TMSI", cond="5 h",
         reactions=["r21", "r22"], page="241-242",
         source="교재 242쪽 그림이 O-silyloxonium → I⁻ 의 공격 → TMS 에스터 → 물로 가수분해를 싣는다(시약 Si(CH₃)₄ 는 TMSI 의 오식이다). "
                "물 단계를 둘로 나눈 것과 양성자 이동은 보탠 것이다(교재에 없음)", steps=[
        step("카보닐 산소가 규소를 공격", "규소에서의 치환",
             [mol("[CH3:1][C:2](=[O:3])[O:4][CH3:5]", "methyl acetate", {3: "nu"}),
              new(f"[I:14]{TMS}", "TMSI", {10: "e", 14: "lg"})],
             [mol(f"[CH3:1][C:2](=[O+:3]{TMS})[O:4][CH3:5]", "O-silyloxonium 이온"), mol("[I-:14]", "I⁻", {14: "lg"})],
             [(3, 10), ((10, 14), 14)], say="카보닐 산소가 규소에 붙고 I⁻ 가 떨어져 나온다",
             why="ether 때와 같다. 규소가 산소를 붙잡고 I⁻ 를 댄다"),
        step("I⁻ 가 알코올 쪽 알킬 탄소를 공격", "SN2",
             [mol(f"[CH3:1][C:2](=[O+:3]{TMS})[O:4][CH3:5]", "O-silyloxonium 이온", {5: "e"}),
              mol("[I-:14]", "I⁻", {14: "nu"})],
             [mol("[CH3:5][I:14]", "CH₃I"),
              mol(f"[CH3:1][C:2](=[O:4])[O:3]{TMS}", "TMS 에스터")],
             [(14, 5), ((5, 4), (4, 2)), ((2, 3), 3)], say="공격받는 것은 카보닐 탄소가 아니라 산소 옆 알킬 탄소다",
             why="비누화와 정반대다. 표에서 CH₃ 5 h → Et 20 h → i-Pr 35 h 로 느려지는 것이 SN2 의 증거이고, "
                 "t-Bu·benzyl 이 0.5 h 로 빨라지는 것은 SN1 로 길이 바뀌었다는 뜻이다(241쪽). 산 쪽 알킬은 영향이 작다. "
                 "규소는 처음 붙은 산소에 그대로 있고, C=O 의 자리만 옆 산소로 바뀐다"),
        step("물이 규소를 공격", "규소에서의 치환",
             [mol(f"[CH3:1][C:2](=[O:4])[O:3]{TMS}", "TMS 에스터", {10: "e"}),
              new("[O:20]([H:21])[H:22]", "H₂O", {20: "nu"})],
             [mol("[CH3:1][C:2](=[O:4])[O-:3]", "acetate", {3: "nu"}),
              mol(f"[H:21][O+:20]([H:22]){TMS}", "양성자가 붙은 silanol")],
             [(20, 10), ((10, 3), 3)], say="물의 산소가 규소에 붙고 Si–O 가 끊긴다",
             why="TMS 에스터는 물에 약하다. 뒤처리만으로 카복실산이 나온다"),
        step("carboxylate 가 H⁺ 를 받아 카복실산이 됨", "양성자 이동",
             [mol("[CH3:1][C:2](=[O:4])[O-:3]", "acetate", {3: "nu"}),
              mol(f"[H:21][O+:20]([H:22]){TMS}", "양성자가 붙은 silanol", {21: "h"})],
             [mol("[CH3:1][C:2](=[O:4])[O:3][H:21]", "acetic acid", {21: "h"}),
              mol(f"[H:22][O:20]{TMS}", "trimethylsilanol")],
             [(3, 21), ((20, 21), 20)], say="카복실산과 trimethylsilanol 이 남는다",
             pka="양전하를 띤 O 의 H 는 매우 센 산 · 카복실산 약 5")]),
]

# ── 문항 재료 ──
RXN = {r["id"]: r for r in reactions}


def S(smi):
    return f"[[smi:{smi}]]"


def pics(*w):
    return [(S(s), why) for s, why in w]


def eq(start, above, below="", ask="주로 생기는 것은?"):
    return f"{ask}\n[[rxn:{start}>>?|{above}" + (f"|{below}]]" if below else "]]")


def made(rid, above="", ask="주로 생기는 것은?"):
    """반응 rid 의 생성물을 묻는 반응식."""
    r = RXN[rid]
    return eq(r["start"], above or r["reagent"], r["cond"], ask)


NOTB = "교재에 없음"
WHYNOT = "교재 {}쪽. 까닭은 교재에 없음"
SUB = "교재 {}쪽. 기질은 교재에 없음"

# 묻지 않는 것(확인할_것 36~47): nanaomycin 의 R/S, HCOOH 온도, BBr₃ 의 물 계수, allyl 이 끊기는 까닭, 산무수물 절단의 R¹X,
# benzyl 의 S_N1/S_N2, BBr₃ 의 두 분자 길, TMSI 의 전이 상태, t-butyl ester 가 염기에 버티는 까닭, TMSI 뒤 물 단계의 순서, diphenylmethyl 의 E1 끝
concepts = [
    concept("c1", "Ether는 산소에 H⁺나 Lewis 산을 붙여 이탈기를 바꿔 주어야 끊긴다",
            "Ether는 I⁻ 같은 센 친핵체만 넣으면 산이 없어도 쉽게 끊긴다",
            "RO⁻는 나쁜 이탈기다. 산소에 무언가 붙어 양전하를 띠면 훨씬 약한 염기로 떠날 수 있다", "237"),
    concept("c2", "t-Butyl methyl ether를 HI로 끊으면 I는 주로 t-butyl 쪽에 붙는다",
            "t-Butyl methyl ether를 HI로 끊으면 I는 주로 메틸 쪽에 붙는다",
            "더 안정한 탄소 양이온이 되는 쪽이 끊긴다. 메틸 쪽은 methanol로 남는다", "237-238"),
    concept("c3", "Aryl methyl ether를 HBr로 끊으면 페놀과 CH₃Br이 나온다",
            "Aryl methyl ether를 HBr로 끊으면 aryl bromide와 methanol이 나온다",
            "고리에 붙은 C–O는 끊기지 않고 메틸 쪽만 끊긴다", "237"),
    concept("c4", "BBr₃로 ether를 끊을 때 산소는 붕소에 붙고 Br은 알킬 탄소에 붙는다",
            "BBr₃로 ether를 끊을 때 산소는 Br에 붙고 붕소는 알킬 탄소에 붙는다",
            "붕소가 산소의 전자쌍을 받고, 떨어져 나온 Br⁻가 알킬 탄소를 공격한다", "238"),
    concept("c5", "TMSI로 ether를 끊을 때 산소는 규소에 붙고 I는 알킬 탄소에 붙는다",
            "TMSI로 ether를 끊을 때 산소는 I에 붙고 규소는 알킬 탄소에 붙는다",
            "산소가 규소를 공격해 silyl oxonium 이온이 되고, 밀려난 I⁻가 탄소를 공격한다", "238-239"),
    concept("c6", "산 무수물과 Lewis 산으로 ether를 끊으면 알코올이 아니라 에스터가 남는다",
            "산 무수물과 Lewis 산으로 ether를 끊으면 에스터가 아니라 알코올이 남는다",
            "Acylium 이온이 ether의 산소에 붙고 그 아실기가 끝까지 남는다", "239"),
    concept("c7", "보통의 에스터를 비누화하면 아실 C–O가 끊겨 알코올 쪽 탄소의 배열이 남는다",
            "보통의 에스터를 비누화하면 알킬 C–O가 끊겨 알코올 쪽 탄소의 배열이 뒤집힌다",
            "HO⁻는 C=O 탄소를 공격한다. 알코올의 산소는 원래 탄소에 붙은 채 떨어진다", NOTB),
    concept("c8", "비누화가 되돌아가지 않는 것은 생긴 카복실산이 carboxylate로 바뀌기 때문이다",
            "비누화가 되돌아가지 않는 것은 생긴 알코올이 alkoxide로 남아 있기 때문이다",
            "Carboxylate는 음전하를 띠어 alkoxide의 공격을 받지 않는다. 그래서 끝에 산을 넣어야 카복실산이 된다", NOTB),
    concept("c9", "염기와 반응하기 쉬운 할로젠이 있는 에스터는 산으로 가수분해한다",
            "염기와 반응하기 쉬운 할로젠이 있는 에스터는 NaOH로 가수분해한다",
            "교재는 나이트로기가 있는 에스터, α-·β-ketoester, 라세미화가 염려되는 아미노산도 산을 쓰는 예로 든다", "240"),
    concept("c10", "t-Butyl ester는 알칼리로는 끊기 어렵지만 CF₃CO₂H로는 실온에서 끊긴다",
            "t-Butyl ester는 CF₃CO₂H로는 끊기 어렵지만 알칼리로는 실온에서 끊긴다",
            "펩타이드에서도 몇 분이면 끊기고 펩타이드 결합은 남는다", "240"),
    concept("c11", "양옆이 막힌 방향족 에스터는 황산에서 acylium 이온이 된 다음 물을 받는다",
            "양옆이 막힌 방향족 에스터는 물을 먼저 받은 다음 황산에서 acylium 이온이 된다",
            "Methyl 2,4,6-trimethylbenzoate는 메틸기 둘이 C=O를 가려 물이 직접 붙지 못한다", "240-241"),
    concept("c12", "TMSI로 에스터를 끊는 속도는 산 쪽보다 알코올 쪽 알킬에 크게 좌우된다",
            "TMSI로 에스터를 끊는 속도는 알코올 쪽보다 산 쪽 알킬에 크게 좌우된다",
            "I⁻가 공격하는 탄소가 알코올 쪽에 있다. 메틸 5시간, isopropyl 35시간, t-butyl 0.5시간이다", "241"),
    concept("c13", "HI를 과잉으로 쓰면 처음 나온 알코올도 아이오딘화물이 된다",
            "HI를 과잉으로 써도 처음 나온 알코올은 그대로 남는다",
            "생긴 알코올이 남은 HI와 한 번 더 반응하는 일이 흔하다", "238"),
    concept("c14", "라세미화가 염려되는 아미노산 에스터는 산으로 가수분해한다",
            "라세미화가 염려되는 아미노산 에스터는 NaOH로 가수분해한다",
            "염기는 C=O 옆 탄소의 H를 떼어 배열을 섞을 수 있다", WHYNOT.format(240)),
]

facts = [
    # ── ① 변환 ──
    fact("a01", "①", eq("COC(C)(C)C", "HI (1당량)", ask="주로 생기는 두 물질은?"), S("CC(C)(C)I.CO"), pics(
        ("CC(C)(C)O.CI", "덜 막힌 메틸 쪽이 공격받는다고 봄"),
        ("CC(C)(C)I.CI", "HI 1당량으로 두 쪽이 모두 바뀐다고 봄"),
        ("CC(C)CI.CO", "탄소 골격이 재배열한다고 봄"),
        ("CC(C)(C)O.CO", "I⁻가 아니라 물이 공격한다고 봄")),
        "산소가 H⁺를 받은 뒤 더 안정한 t-butyl 양이온이 되는 쪽이 끊기고 I⁻가 붙는다. 메틸 쪽은 methanol로 남는다",
        "237-238", "r01", "c2"),
    fact("a02", "①", eq("CC(C)(C)OC(C)(C)C", "HI (과잉)", ask="반응이 끝까지 갔을 때 주로 얻는 것은?"), S("CC(C)(C)I"), pics(
        ("CC(C)(C)O", "한쪽만 끊기고 알코올이 남는다고 봄"),
        ("CC(C)CI", "탄소 골격이 재배열한다고 봄"),
        ("CC(C)(C)C(C)(C)C", "두 알킬기가 서로 이어진다고 봄")),
        "처음에는 t-butyl alcohol도 나오지만 남은 HI가 이것도 아이오딘화물로 바꾼다. Ether 하나에서 두 분자가 나온다", "237", "r02", "c13"),
    fact("a03", "①", made("r03", ask="벤젠 고리를 가진 주생성물은?"), S("Oc1ccccc1O"), pics(
        ("Oc1ccccc1Br", "고리 쪽 C–O가 끊긴다고 봄"),
        ("COc1ccccc1Br", "페놀의 OH가 Br로 바뀐다고 봄"),
        ("COc1ccc(Br)cc1O", "HBr이 고리를 브로민화한다고 봄"),
        ("Oc1ccccc1", "메톡시기가 통째로 떨어진다고 봄")),
        "Br⁻가 메틸 탄소를 공격해 CH₃Br로 떼어 간다. 산소는 고리에 남아 catechol이 85-95%로 나온다", "237", "r03", "c3"),
    fact("a04", "①", made("r04"), S("OCCCCCl"), pics(
        ("C=CCCO", "Cl⁻가 염기로 일해 제거된다고 봄"),
        ("OCCCCO", "Cl⁻가 아니라 물이 고리를 연다고 봄"),
        ("CC(Cl)CCO", "Cl이 이차 탄소로 옮겨 간다고 봄"),
        ("ClC1CCCO1", "고리는 남고 H가 Cl로 바뀐다고 봄")),
        "고리 산소가 H⁺를 받고 Cl⁻가 옆의 CH₂를 공격한다. 두 조각이 사슬로 이어져 있어 Cl과 OH가 한 분자에 남는다", "237", "r04", "c1"),
    fact("a05", "①", made("r05"), S("Oc1cccc2c(F)cccc12"), pics(
        ("Brc1cccc2c(F)cccc12", "고리 쪽 C–O가 끊긴다고 봄"),
        ("COc1cccc2c(Br)cccc12", "ether 대신 C–F가 Br로 바뀐다고 봄"),
        ("COc1cccc2c(O)cccc12", "F가 물로 치환된다고 봄"),
        ("Oc1cccc2c(O)cccc12", "ether와 C–F가 모두 끊긴다고 봄")),
        "메틸 쪽 C–O만 끊기고 C–F는 남는다. 5-fluoro-1-naphthol이 97%로 나온다", "238", "r05", "c4"),
    fact("a06", "①", eq("CCCCOCCCC", "BBr₃", "100 ℃, 20 min", ask="물을 넣기 전, 붕산 에스터와 함께 생기는 것은?"), S("CCCCBr"), pics(
        ("CCCCO", "물을 넣기 전에 알코올이 나온다고 봄"),
        ("CCC(C)Br", "일차 탄소에서 재배열이 일어난다고 봄"),
        ("CCCCCCCC", "두 알킬기가 서로 이어진다고 봄"),
        ("C=CCC", "Br⁻가 염기로만 일한다고 봄")),
        "한쪽 butyl은 Br⁻의 공격을 받아 butyl bromide(77%)가 되고, 다른 쪽은 산소와 함께 붕소에 남는다", "238", "r06", "c4"),
    fact("a07", "①", made("r07"), S("CCCCO"), pics(
        ("CCCCOCCCC", "ether로 되돌아간다고 봄"),
        ("CCCCBr", "앞 단계의 생성물과 혼동함"),
        ("CCCC=O", "가수분해하면서 산화된다고 봄"),
        ("CCCCB(O)O", "C–B 결합이 있다고 봄")),
        "B–O가 끊겨 butanol이 풀려난다. 이 분자에서 탄소는 붕소가 아니라 산소에 붙어 있다", "238", "r07"),
    fact("a08", "①", eq("COc1ccc(C)cc1", "i) BBr₃  ii) H₂O"), S("Cc1ccc(O)cc1"), pics(
        ("Cc1ccc(Br)cc1", "고리 쪽 C–O가 끊긴다고 봄"),
        ("COc1ccc(CBr)cc1", "벤질 자리의 H가 Br로 바뀐다고 봄"),
        ("Cc1ccc(C)cc1", "메틸기가 산소를 잃고 고리에 붙는다고 봄"),
        ("COc1ccc(O)cc1", "고리의 메틸기가 OH로 바뀐다고 봄")),
        "산소가 붕소에 붙고 Br⁻가 OCH₃의 메틸을 떼어 간다. 물을 넣으면 페놀이 된다", SUB.format(238), "r08", "c4"),
    fact("a09", "①", eq("COC1CCCCC1", "i) TMSI  ii) H₂O", ask="고리를 가진 주생성물은?"), S("OC1CCCCC1"), pics(
        ("IC1CCCCC1", "막힌 이차 탄소가 공격받는다고 봄"),
        ("C1=CCCCC1", "I⁻가 염기로 일해 제거된다고 봄"),
        ("C[Si](C)(C)C1CCCCC1", "규소가 산소가 아니라 탄소에 붙는다고 봄"),
        ("O=C1CCCCC1", "끊기면서 산화된다고 봄")),
        "I⁻가 덜 막힌 CH₃를 공격해 CH₃I로 떼어 간다. 산소는 고리에 남아 cyclohexanol이 83-89%로 나온다", "239", "r10", "c5"),
    fact("a10", "①", made("r11", ask="벤젠 고리를 가진 주생성물은?"), S("CC(O)c1ccccc1"), pics(
        ("CC(I)c1ccccc1", "allyl 쪽이 아니라 반대쪽이 끊긴다고 봄"),
        ("CC(=O)c1ccccc1", "끊기면서 산화된다고 봄"),
        ("C=CCC(C)c1ccccc1", "산소가 빠지고 두 쪽이 이어진다고 봄"),
        ("CC(OCCCI)c1ccccc1", "이중결합에 HI가 첨가된다고 봄")),
        "반응 중에 생긴 TMSI가 산소에 붙고 allyl 쪽이 끊긴다. 1-phenylethanol이 90%로 나온다", "239", "r11", "c5"),
    fact("a11", "①", eq("CCOCC", "(CH₃CO)₂O, BF₃", ask="ether의 산소가 들어 있는 주생성물은?"), S("CCOC(C)=O"), pics(
        ("CCO", "다른 시약처럼 알코올이 남는다고 봄"),
        ("CCOC(=O)OCC", "두 에톡시기가 모두 C=O에 붙는다고 봄"),
        ("CCOCC(C)=O", "아실기가 산소 옆 탄소에 붙는다고 봄")),
        "Acylium 이온 CH₃C≡O⁺가 산소에 붙고 에틸 하나가 떨어진다. 아실기가 남아 ethyl acetate가 된다", SUB.format(239), "r12", "c6"),
    fact("a12", "①", made("r18"), S("OC(=O)C(C)(C)Oc1ccc(Cl)cc1"), pics(
        ("Oc1ccc(Cl)cc1", "ether 결합이 끊긴다고 봄"),
        ("CCOC(=O)C(C)(C)Oc1ccc(O)cc1", "에스터 대신 고리의 Cl이 치환된다고 봄"),
        ("OC(=O)C(C)(C)Oc1ccc(O)cc1", "에스터와 고리의 Cl이 모두 바뀐다고 봄"),
        ("CC(C)Oc1ccc(Cl)cc1", "CO₂까지 빠진다고 봄")),
        "에스터만 가수분해되고 aryl ether와 고리의 Cl은 남는다. Clofibrate가 clofibric acid로 바뀌는 반응이다", "241", "r18", "c7"),
    fact("a13", "①", made("r14"), S("OC(=O)C(Cl)c1ccccc1"), pics(
        ("OC(=O)C(O)c1ccccc1", "α 자리의 Cl까지 OH로 바뀐다고 봄"),
        ("CCOC(=O)C(O)c1ccccc1", "에스터는 남고 Cl만 바뀐다고 봄"),
        ("O=C(Cl)C(Cl)c1ccccc1", "HCl이 산 염화물을 만든다고 봄"),
        ("ClCc1ccccc1", "CO₂까지 빠진다고 봄")),
        "산에서는 에스터만 가수분해되고 α 자리의 Cl은 남는다. 수율은 80-82%다", "240", "r14", "c9"),
    fact("a14", "①", made("r15"), S("O=C(OCc1ccccc1)N1CCCC1C(=O)O"), pics(
        ("O=C(OC(c1ccccc1)c1ccccc1)C1CCCN1", "에스터가 남고 Cbz가 떨어진다고 봄"),
        ("O=C(O)C1CCCN1", "에스터와 Cbz가 모두 떨어진다고 봄"),
        ("O=C(OCc1ccccc1)N1CCCC1", "CO₂까지 빠진다고 봄"),
        ("O=CC1CCCN1C(=O)OCc1ccccc1", "formic acid가 환원한다고 봄")),
        "Diphenylmethyl ester만 끊기고 질소의 Cbz는 남는다. 98%로 나온다", "240", "r15", "c14"),
    fact("a15", "①", made("r17"), S("Cc1cc(C)c(C(=O)O)c(C)c1"), pics(
        ("COC(=O)c1c(C)cc(C)cc1C", "C=O가 막혀 있어 반응하지 않는다고 봄"),
        ("COC(=O)c1c(C)cc(C)c(S(=O)(=O)O)c1C", "에스터는 남고 고리만 설폰화된다고 봄"),
        ("O=Cc1c(C)cc(C)cc1C", "메톡시기가 H로 바뀐다고 봄"),
        ("Cc1cc(C)c(C(=O)OO)c(C)c1", "과산이 된다고 봄")),
        "황산에서 메톡시 쪽이 먼저 떨어져 acylium 이온이 되고, 나중에 넣은 물이 붙어 카복실산이 된다", "240-241", "r17", "c11"),
    fact("a16", "①", eq("CC(=O)NC(CCC(=O)OC(C)(C)C)C(N)=O", "CF₃CO₂H", "rt, 몇 분"), S("CC(=O)NC(CCC(=O)O)C(N)=O"), pics(
        ("NC(CCC(=O)OC(C)(C)C)C(N)=O", "에스터 대신 아마이드가 끊긴다고 봄"),
        ("CC(=O)NC(CCC(=O)OC(C)(C)C)C(=O)O", "끝의 CONH₂가 가수분해된다고 봄"),
        ("CC(=O)NC(CCC(=O)OC(=O)C(F)(F)F)C(N)=O", "산이 에스터 자리에 바꿔 붙는다고 봄"),
        ("CC(=O)NC(CCC=O)C(N)=O", "에스터가 환원된다고 봄")),
        "t-Butyl ester만 끊겨 글루탐산 곁사슬의 COOH가 드러난다. 아마이드 결합은 이 조건에서 남는다", SUB.format(240), "r16", "c10"),
    fact("a17", "①", made("r20", ask="물을 넣기 전, 규소를 가진 주생성물은?"), S("CC(=O)O[Si](C)(C)C"), pics(
        ("CC(C)(C)O[Si](C)(C)C", "아실 C–O가 끊긴다고 봄"),
        ("CC(=O)[Si](C)(C)C", "규소가 산소가 아니라 탄소에 붙는다고 봄"),
        ("CC(C)(C)[Si](C)(C)C", "규소가 t-butyl 탄소에 붙는다고 봄"),
        ("CC(OC(C)(C)C)O[Si](C)(C)C", "C=O가 환원된다고 봄")),
        "C=O의 산소가 규소에 붙고 t-butyl 쪽 C–O가 끊긴다. TMS 에스터와 t-butyl iodide가 된다", "241", "r20", "c12"),
    fact("a18", "①", made("r21", ask="Trimethylsilyl 에스터와 함께 생기는 것은?"), S("CI"), pics(
        ("CC(=O)I", "I⁻가 C=O 탄소를 공격한다고 봄"),
        ("CO", "물 없이도 methanol이 떨어진다고 봄"),
        ("O=C(C)CI", "I가 α 탄소에 붙는다고 봄"),
        ("CC", "두 메틸기가 이어진다고 봄")),
        "I⁻가 알코올 쪽 메틸 탄소를 공격해 CH₃I가 된다. 알킬 C–O가 끊기는 절단이다", "241-242", "r21", "c12"),
    fact("a19", "①", eq("O=C(Cc1ccccc1)O[Si](C)(C)C", "H₂O", ask="벤젠 고리를 가진 주생성물은?"), S("O=C(O)Cc1ccccc1"), pics(
        ("OCCc1ccccc1", "가수분해가 아니라 환원된다고 봄"),
        ("O=CCc1ccccc1", "규소 쪽 산소까지 함께 떨어진다고 봄"),
        ("Cc1ccccc1", "CO₂까지 빠진다고 봄"),
        ("O=C(Cc1ccccc1)[Si](C)(C)C", "산소가 빠지고 규소가 C=O에 붙는다고 봄")),
        "TMS 에스터는 물로 쉽게 가수분해된다. 카복실산과 trimethylsilanol이 나온다", SUB.format(242), "r22"),
    fact("a20", "①", "HCl 기체로 끊었을 때 이 화합물을 주는 고리 ether는?\n" + S("OCCCCCCl"), S("C1CCOCC1"), pics(
        ("C1CCOC1", "탄소가 넷이라 4-chlorobutan-1-ol이 된다"),
        ("C1CCCOCC1", "탄소가 여섯이라 사슬이 하나 길다"),
        ("CC1CCCO1", "탄소는 다섯이지만 가지가 남는다"),
        ("C1COCCO1", "산소가 둘이라 사슬에 O가 남는다")),
        "고리 ether가 열리면 탄소 수가 그대로 사슬 길이가 된다. 탄소 다섯인 tetrahydropyran이다", SUB.format(237), "r04"),
    # ── ② 시약 ──
    fact("b01", "②", "Methoxy기의 정량법(Zeisel 법)에 쓰는 시약은?", "HI", [
        ("BBr₃", "methyl ether를 잘 끊는 Lewis 산과 혼동함"),
        ("NaOH", "염기가 ether를 끊는다고 봄"),
        ("CF₃CO₂H", "t-butyl ester를 끊는 산과 혼동함"),
        ("SiH₂I₂", "이차 alkyl ether용 시약과 혼동함")],
        "HI가 methoxy기를 정량적으로 끊는 성질을 이용한다", "237", "r01"),
    fact("b02", "②", "Ether를 끊을 때 HI 대신 쓰기도 하는 조합은?", "KI + 95% H₃PO₄", [
        ("KI + NaOH", "산이 있어야 산소에 H⁺가 붙는다"),
        ("I₂ + PPh₃", "알코올을 아이오딘화물로 바꾸는 시약과 혼동함"),
        ("NaI + acetone", "산 없이 I⁻만 넣는 할로젠 교환 조건이다"),
        ("I₂ + NaHCO₃", "이중결합에 쓰는 아이오딘 시약과 혼동함")],
        "인산이 H⁺를, KI가 I⁻를 댄다. 반응 중에 HI를 만드는 셈이다", "238", "r01", "c1"),
    fact("b03", "②", "TMSI의 구조는?", S("C[Si](C)(C)I"), pics(
        ("C[Si](C)(C)C", "떨어져 나갈 I가 없는 tetramethylsilane과 혼동함"),
        ("C[Si](C)(C)Cl", "TMSCl과 혼동함"),
        ("CC(C)(C)I", "규소 자리에 탄소를 둔 t-butyl iodide로 봄"),
        ("I[SiH2]I", "diiodosilane과 혼동함")),
        "Trimethylsilyl iodide다. 규소에 메틸 셋과 I 하나가 붙는다", "238", "r10", "c5"),
    fact("b04", "②", "비싼 TMSI를 반응 중에 만들어 쓰는 시약 짝은?", "TMSCl, NaI", [
        ("TMSCl, NaOH", "I를 댈 것이 없다"),
        ("(CH₃)₄Si, NaI", "규소에 떨어질 할로젠이 없다"),
        ("t-BuCl, NaI", "규소가 없는 짝이다"),
        ("SiH₂I₂, NaCl", "이차 alkyl ether용 시약과 혼동함")],
        "규소의 Cl이 I로 바뀐다. Phenyltrimethylsilane과 I₂로 만들기도 한다", "239", "r11", "c5"),
    fact("b05", "②", "TMSI로 오래 걸리는 이차 alkyl ether에 매우 효과적이라고 교재가 적은 시약은?", "SiH₂I₂", [
        ("(CH₃)₄Si", "떨어질 할로젠이 없는 규소 화합물이다"),
        ("TMSCl", "TMSI를 만드는 재료와 혼동함"),
        ("SiO₂", "규소가 들었을 뿐 시약이 아니다"),
        ("NaI", "산소를 붙잡을 규소가 없다")],
        "Diiodosilane이다. 메틸이나 t-butyl ether라면 TMSI로 충분하다", "239", "r10"),
    fact("b06", "②", "Aryl methyl ether를 끊을 때 BBr₃와 함께 쓰면 매우 효과적인 것은?", "dimethyl sulfide", [
        ("dimethyl sulfoxide", "이름이 비슷한 용매와 혼동함"),
        ("acetic anhydride", "acylium 이온을 만드는 길과 혼동함"),
        ("sodium iodide", "TMSCl과 짝이 되는 시약과 혼동함"),
        ("phosphoric acid", "KI와 짝이 되는 산과 혼동함")],
        "교재가 arylmethyl ether에 권하는 조합이다", "238", "r05", "c4"),
    fact("b07", "②", "BBr₃의 붕소가 ether 산소의 전자쌍을 받을 수 있는 까닭은?", "바깥 전자가 여섯뿐이라", [
        ("음전하를 띠고 있어서", "전자를 받는 쪽과 주는 쪽을 혼동함"),
        ("고립전자쌍이 하나 있어서", "질소나 인과 혼동함"),
        ("H⁺를 내놓을 수 있어서", "양성자를 주는 산과 혼동함"),
        ("Br이 먼저 모두 떨어져서", "이온으로 쪼개진 뒤 붙는다고 봄")],
        "빈 자리가 있어 전자쌍을 받는 Lewis 산이다", NOTB, "r08", "c4"),
    fact("b08", "②", "교재의 BBr₃ 메커니즘에서 ether의 알킬 탄소를 공격하는 것은?", "붕소에서 떨어진 Br⁻", [
        ("나중에 넣은 물의 산소", "마무리 단계의 시약과 혼동함"),
        ("BBr₃의 붕소", "붕소가 붙는 곳은 산소다"),
        ("또 다른 ether의 산소", "ether를 친핵체로 봄"),
        ("용매 CH₂Cl₂의 Cl", "용매가 반응한다고 봄")],
        "시약 하나가 산소를 붙잡는 일과 친핵체를 대는 일을 함께 한다", "238", "r08", "c4"),
    fact("b09", "②", "물음표에 들어갈 시약은?\n[[rxn:COc1cccc2c(F)cccc12>>Oc1cccc2c(F)cccc12|?]]", "BBr₃, 그다음 물", [
        ("NaOH 수용액, 그다음 산", "염기는 에스터만 끊는다"),
        ("NaBH₄, 그다음 물", "환원제로는 ether가 끊기지 않는다"),
        ("CH₃I, K₂CO₃", "페놀을 메틸화하는 거꾸로 된 반응이다"),
        ("H₂O₂, NaOH", "C–B 결합의 산화와 혼동함")],
        "Aryl methyl ether의 메틸을 온화하게 떼는 조건이다. 97%로 나온다", "238", "r05", "c4"),
    fact("b10", "②", "물음표에 들어갈 시약은?\n[[rxn:COC1CCCCC1>>OC1CCCCC1|?]]", "TMSI, 그다음 물", [
        ("NaI, acetone", "산소를 붙잡을 것이 없어 RO⁻가 떠나지 못한다"),
        ("TMSCl, pyridine", "알코올에 TMS를 씌우는 조건과 혼동함"),
        ("LiAlH₄, 그다음 물", "수소화물이 ether를 끊는다고 봄"),
        ("NaOH 수용액, 환류", "염기가 ether를 끊는다고 봄")],
        "규소가 산소를 붙잡고 I⁻가 CH₃를 떼어 간다. 물이 O–Si를 풀어 알코올이 된다", "239", "r10", "c5"),
    fact("b11", "②", "물음표에 들어갈 시약은?\n[[rxn:C1CCOC1>>OCCCCCl|?]]", "HCl 기체, 환류", [
        ("NaCl 수용액, 환류", "H⁺가 없어 산소가 떠나지 못한다"),
        ("Cl₂, 빛", "고리를 여는 대신 C–H를 염소화한다"),
        ("NaOCl, 물", "산화제로 고리를 연다고 봄"),
        ("CCl₄, PPh₃", "알코올을 염화물로 바꾸는 시약과 혼동함")],
        "고리 ether는 HCl 기체로도 끊긴다. 54-57%로 나온다", "237", "r04", "c1"),
    fact("b12", "②", "Acetic anhydride와 Lewis 산이 만나 생기는 acylium 이온의 구조는?", S("CC#[O+]"), pics(
        ("CC(=O)[O-]", "함께 떨어지는 음이온 쪽과 혼동함"),
        ("CC(C)=[OH+]", "양성자가 붙은 케톤과 혼동함"),
        ("C=C=O", "H⁺까지 잃은 ketene과 혼동함"),
        ("C[CH2+]", "산소가 없는 탄소 양이온으로 봄")),
        "RC≡O⁺로 그린다. 강력한 친전자체라 ether의 산소가 바로 공격한다", "239", "r12", "c6"),
    fact("b13", "②", "Ether를 끊으려고 acetic anhydride와 함께 쓰는 것으로 교재가 든 것은?", "MgBr₂", [
        ("K₂CO₃", "염기가 산 무수물을 활성화한다고 봄"),
        ("NaBr", "Br⁻만 있고 Lewis 산이 아니다"),
        ("LiAlH₄", "환원제다"),
        ("CaCl₂", "말리는 데 쓰는 염과 혼동함")],
        "교재는 BF₃, FeCl₃, MgBr₂를 든다. 모두 acylium 이온을 만드는 Lewis 산이다", "239", "r12", "c6"),
    fact("b14", "②", "에스터의 염기성 가수분해를 부르는 이름은?", "비누화", [
        ("에스터화", "거꾸로 된 반응이다"),
        ("아실화", "아실기를 붙이는 반응이다"),
        ("탈카복시화", "CO₂가 빠지는 부반응이다"),
        ("라세미화", "입체중심의 배열이 섞이는 일이다")],
        "영어로는 saponification이다", "240", "r18", "c8"),
    fact("b15", "②", "에스터의 산 가수분해에 쓰는 유기산으로 교재가 든 것은?", "formic acid", [
        ("citric acid", "세 자리 산이지만 교재에 없다"),
        ("ascorbic acid", "환원제로 쓰는 산과 혼동함"),
        ("stearic acid", "비누의 재료인 지방산과 혼동함"),
        ("picric acid", "페놀 계열의 산과 혼동함")],
        "p-TsOH와 CF₃COOH도 함께 든다. 무기산으로는 염산과 황산을 쓴다", "240", "r15", "c9"),
    fact("b16", "②", "에스터의 산 가수분해에서 물 말고 쓰기도 한다고 교재가 적은 용매는?", "아세트산", [
        ("pyridine", "염기라 산을 중화한다"),
        ("triethylamine", "염기라 산을 중화한다"),
        ("헥세인", "물과 산이 섞이지 않는다"),
        ("diethyl ether", "Grignard 시약의 용매와 혼동함")],
        "Ethyl α-chlorophenylacetate를 진한 HCl로 가수분해할 때 쓴 용매다", "240", "r14"),
    fact("b17", "②", "물음표에 들어갈 시약은?\n[[rxn:CC(=O)NC(Cc1ccccc1)C(=O)OC(C)(C)C>>CC(=O)NC(Cc1ccccc1)C(=O)O|?]]", "CF₃CO₂H, 실온", [
        ("NaOH 수용액, 실온", "t-butyl ester는 알칼리로 끊기 어렵다"),
        ("H₂, Pd/C", "benzyl ester를 끊는 조건과 혼동함"),
        ("6 N HCl, 110 ℃", "아마이드까지 끊긴다"),
        ("LiAlH₄, ether", "에스터가 알코올로 환원된다")],
        "t-Butyl ester만 끊기고 아마이드는 남는다", SUB.format(240), "r16", "c10"),
    fact("b18", "②", "Methyl acetate와 TMSI가 만나 먼저 생기는 양이온은?", S("COC(C)=[O+][Si](C)(C)C"), pics(
        ("CC(=O)[O+](C)[Si](C)(C)C", "메톡시 쪽 산소가 규소에 붙는다고 봄"),
        ("CC#[O+]", "아실 C–O가 먼저 끊긴다고 봄"),
        ("COC(C)=[OH+]", "규소가 아니라 H⁺가 붙는다고 봄"),
        ("C[Si](C)(C)[I+]C", "I가 메틸기를 받는다고 봄")),
        "C=O의 산소가 규소에 붙는다. 이 상태에서 I⁻가 메틸을 공격한다", SUB.format(242), "r21", "c12"),
    fact("b19", "②", "TMS 에스터를 물로 가수분해할 때 카복실산과 함께 나오는 것은?", S("C[Si](C)(C)O"), pics(
        ("C[Si](C)(C)I", "출발 시약이 되살아난다고 봄"),
        ("C[SiH](C)C", "산소 대신 H가 붙는다고 봄"),
        ("C[Si](C)(C)C", "메틸기가 하나 더 붙는다고 봄"),
        ("CC(C)(C)O", "규소 자리에 탄소를 둠")),
        "물의 산소가 규소에 붙어 trimethylsilanol이 된다", "242", "r22"),
    fact("b20", "②", "Clofibrate의 확인시험에서 가수분해한 뒤 확인하는 물질은?", "clofibric acid", [
        ("4-chlorophenol", "ether 결합까지 끊긴다고 봄"),
        ("4-chlorobenzoic acid", "산소가 고리에 바로 붙은 산으로 봄"),
        ("salicylic acid", "aspirin의 가수분해 산물과 혼동함"),
        ("acetic acid", "에스터의 산 쪽을 아세트산으로 봄")],
        "NaOH로 에스터를 가수분해하고 산성으로 바꿔 얻는다. 대한약전에 실린 방법이다", "241", "r18", "c7"),
    # ── ③ 조건 ──
    fact("c01", "③", "1-Fluoro-5-methoxynaphthalene을 BBr₃로 끊을 때의 온도는?", "−80 ℃에서 시작해 25 ℃까지", [
        ("25 ℃에서 시작해 −80 ℃까지", "순서를 거꾸로 외움"),
        ("처음부터 100 ℃에서 20분", "dibutyl ether의 조건과 혼동함"),
        ("처음부터 환류로 7-8시간", "48% HBr의 조건과 혼동함"),
        ("0 ℃에서 시작해 200 ℃까지", "방향족 할로젠의 치환 조건과 혼동함")],
        "낮은 온도에서 섞고 천천히 실온으로 올린다. 용매는 CH₂Cl₂다", "238", "r05", "c4"),
    fact("c02", "③", "Guaiacol을 48% HBr로 끊을 때의 조건은?", "환류, 7-8시간", [
        ("실온, 몇 분", "t-butyl ester와 CF₃CO₂H의 조건과 혼동함"),
        ("실온, 3분", "allyl ether와 TMSCl, NaI의 조건과 혼동함"),
        ("−80 ℃, 1시간", "BBr₃를 넣을 때의 온도와 혼동함"),
        ("0 ℃, 10분", "쉽게 끊기는 결합으로 봄")],
        "센 산과 함께 오래 가열해야 메틸 쪽이 끊긴다", "237", "r03", "c3"),
    fact("c03", "③", "산에 민감한 화합물의 ether를 끊을 때 HI 대신 BBr₃나 TMSI를 쓰는 까닭은?", "온화한 조건에서 끊을 수 있어서", [
        ("산소를 건드리지 않고 끊어서", "붕소와 규소가 산소에 붙는 것을 놓침"),
        ("센 염기로 일해 산을 없애서", "Lewis 산을 염기로 봄"),
        ("고리 쪽 C–O를 골라 끊어서", "아릴 쪽이 끊긴다고 봄"),
        ("알코올 대신 에스터를 주어서", "산 무수물을 쓰는 길과 혼동함")],
        "진한 할로젠화 수소는 산에 민감한 작용기까지 망가뜨린다", "238", "r05", "c1"),
    fact("c04", "③", "에스터를 NaOH로 가수분해한 뒤 H₃O⁺를 넣는 까닭은?", "카복실산 염을 카복실산으로 바꾸려고", [
        ("남은 에스터를 마저 가수분해하려고", "산을 두 번째 가수분해 시약으로 봄"),
        ("생긴 알코올을 에스터로 되돌리려고", "에스터화의 산 촉매와 혼동함"),
        ("HO⁻의 친핵성을 더 높여 주려고", "산이 염기를 돕는다고 봄"),
        ("생성물에서 CO₂를 빼내려고", "탈카복시화를 목적으로 봄")],
        "염기성에서는 생성물이 carboxylate로 녹아 있다. H⁺를 주어야 COOH가 된다", WHYNOT.format(240), "r18", "c8"),
    fact("c05", "③", "교재가 산 촉매보다 염기 가수분해 뒤 산성화가 안전하다고 적은 까닭은?", "산 촉매에서는 탈카복시화가 따라서", [
        ("산 촉매에서는 C=O가 환원되어서", "산을 환원제로 봄"),
        ("산 촉매에서는 라세미화가 심해서", "염기 쪽의 걱정과 혼동함"),
        ("산 촉매로는 에스터가 안 끊겨서", "산으로도 가수분해된다"),
        ("산 촉매에서는 아마이드가 생겨서", "질소가 없는데 아마이드가 된다고 봄")],
        "CO₂가 빠지는 부반응을 피하려는 것이다. Nanaomycin A가 그 예다", "240", "r13", "c8"),
    fact("c06", "③", "Methyl 2,4,6-trimethylbenzoate를 황산으로 가수분해할 때 물을 넣는 때는?", "acylium 이온이 생긴 뒤", [
        ("황산을 넣기 전", "물이 C=O에 직접 붙는다고 봄"),
        ("산소에 H⁺가 붙기 전", "보통의 산 가수분해처럼 봄"),
        ("카복실산이 생긴 뒤", "물이 반응물이 아니라고 봄")],
        "먼저 황산만으로 메톡시 쪽을 떼어 낸다. 그다음 넣은 물이 열린 탄소에 붙는다", "241", "r17", "c11"),
    fact("c07", "③", "펩타이드의 글루탐산 곁사슬 t-butyl ester를 CF₃CO₂H로 끊을 때의 조건은?", "실온, 몇 분", [
        ("환류, 7-8시간", "guaiacol과 HBr의 조건과 혼동함"),
        ("환류, 2시간", "clofibrate와 NaOH의 조건과 혼동함"),
        ("환류, 1.5시간", "진한 HCl과 아세트산의 조건과 혼동함"),
        ("100 ℃, 20분", "dibutyl ether와 BBr₃의 조건과 혼동함")],
        "짧고 온화해서 펩타이드 결합이 남는다. 71%로 나온다", "240", "r16", "c10"),
    fact("c08", "③", "TMSI로 끊는 데 가장 오래 걸리는 acetate는?", S("CC(=O)OC(C)C"), pics(
        ("CC(=O)OC", "5시간이다"),
        ("CC(=O)OCC", "20시간이다"),
        ("CC(=O)OC(C)(C)C", "0.5시간이다. 삼차라 가장 느리다고 보기 쉽다"),
        ("CC(=O)OCc1ccccc1", "0.5시간이다")),
        "Isopropyl은 35시간에 37%다. 메틸, 에틸, isopropyl로 갈수록 느려지고 t-butyl에서 다시 빨라진다", "241", "r19", "c12"),
    # ── ④ 입체 ──
    fact("d01", "④", eq("CCCCCC[C@H](C)OC", "i) TMSI  ii) H₂O", ask="I⁻가 메틸 탄소를 공격할 때, 물로 처리한 뒤의 생성물은?"),
         S("CCCCCC[C@H](C)O"), pics(
        ("CCCCCC[C@@H](C)O", "입체중심에서도 반전이 일어난다고 봄"),
        ("CCCCCC[C@@H](C)I", "입체중심 쪽이 SN2로 공격받는다고 봄"),
        ("CCCCCC[C@H](C)I", "입체중심 쪽이 배열을 지키며 바뀐다고 봄"),
        ("CCCCCCC(C)=O", "끊기면서 산화된다고 봄")),
        "끊기는 것은 CH₃–O다. 입체중심의 C–O는 그대로라 배열이 남는다", NOTB, "r10", "c5"),
    fact("d02", "④", eq("CCCCCC[C@H](C)OC(C)=O", "i) NaOH, H₂O  ii) H₃O⁺", ask="아세트산과 함께 얻는 알코올은?"), S("CCCCCC[C@H](C)O"), pics(
        ("CCCCCC[C@@H](C)O", "HO⁻가 알킬 탄소를 뒤에서 공격한다고 봄"),
        ("CCCCCCCCO", "OH가 끝 탄소로 옮겨 간다고 봄"),
        ("CCCCC[C@H](O)CC", "OH가 옆 탄소로 옮겨 간다고 봄"),
        ("CCCCCC[C@H](C)OO", "산소가 하나 더 붙는다고 봄")),
        "아실 C–O가 끊기므로 알코올의 산소는 입체중심에 붙은 채 떨어진다. 배열이 남는다", NOTB, "r18", "c7"),
    fact("d03", "④", "입체중심인 삼차 탄소의 C–O가 HI로 끊겨 그 탄소에 I가 붙을 때 배열은?", "거의 라세미가 된다", [
        ("완전히 뒤집힌다", "삼차 탄소에서도 SN2라고 봄"),
        ("완전히 유지된다", "I⁻가 떠난 쪽으로만 들어온다고 봄"),
        ("두 번 뒤집혀 유지된다", "물이 먼저 뒤에서 공격한다고 봄")],
        "C–O가 먼저 끊겨 평면인 탄소 양이온이 된다. I⁻는 양쪽 면에서 들어온다", NOTB, "r01", "c2"),
    fact("d04", "④", "cis-4-Methylcyclohexyl methyl ether를 BBr₃와 물로 처리할 때 Br⁻가 CH₃를 공격하면 생기는 것은?", "cis-4-methylcyclohexanol", [
        ("trans-4-methylcyclohexanol", "고리 탄소에서 반전이 일어난다고 봄"),
        ("cis-3-methylcyclohexanol", "OH가 옆 탄소로 옮겨 간다고 봄"),
        ("trans-1-bromo-4-methylcyclohexane", "고리 탄소가 공격받는다고 봄"),
        ("4-methylcyclohexanone", "끊기면서 산화된다고 봄")],
        "고리 탄소의 C–O는 끊기지 않는다. 산소가 그 자리에 남아 cis가 지켜진다", NOTB, "r08", "c4"),
    fact("d05", "④", eq("CCCCCC[C@H](C)OC(C)=O", "TMSI", ask="I⁻가 SN2로 공격할 때 생기는 아이오딘화물은?"), S("CCCCCC[C@@H](C)I"), pics(
        ("CCCCCC[C@H](C)I", "배열이 유지된다고 봄"),
        ("CCCCCC(I)CC", "I가 옆 탄소로 들어간다고 봄"),
        ("CC(=O)I", "I⁻가 C=O 탄소를 공격한다고 봄"),
        ("CCCCCCCCI", "I가 끝 탄소로 들어간다고 봄")),
        "TMSI에서는 알킬 C–O가 끊긴다. I⁻가 산소 반대쪽에서 들어와 배열이 뒤집힌다", NOTB, "r19", "c12"),
    fact("d06", "④", "Nanaomycin A의 ethyl ester를 NaOH와 H₃O⁺로 가수분해하면 고리의 두 입체중심은?", "둘 다 그대로다", [
        ("둘 다 뒤집힌다", "에스터 가수분해가 반전을 부른다고 봄"),
        ("메틸이 붙은 쪽만 뒤집힌다", "HO⁻가 고리 탄소를 공격한다고 봄"),
        ("곁사슬이 붙은 쪽만 뒤집힌다", "에스터에 가까운 쪽이 바뀐다고 봄")],
        "반응은 곁사슬의 C=O에서만 일어난다. 고리 탄소의 결합은 끊기지 않는다", "교재 240쪽 그림. 까닭은 교재에 없음", "r13", "c7"),
    fact("d07", "④", "아미노산 에스터를 염기로 가수분해할 때 α 탄소의 배열이 섞일 수 있는 까닭은?", "α 탄소의 H가 떨어졌다 다시 붙어서", [
        ("HO⁻가 α 탄소를 뒤에서 공격해서", "HO⁻가 아미노기를 밀어낸다고 봄"),
        ("아미노기가 떨어졌다 다시 붙어서", "C–N이 쉽게 끊긴다고 봄"),
        ("COOH가 떨어졌다 다시 붙어서", "탈카복시화가 되돌아간다고 봄"),
        ("C=O 탄소가 입체중심이 되어서", "사면체 중간체가 남는다고 봄")],
        "C=O 옆의 H는 염기에 떨어진다. 평면인 음이온이 H⁺를 다시 받을 때 양쪽 면이 모두 열려 있다", WHYNOT.format(240), "r15", "c14"),
    fact("d08", "④", eq("CC(=O)N[C@@H](C)C(=O)OC(C)(C)C", "CF₃CO₂H", "rt"), S("CC(=O)N[C@@H](C)C(=O)O"), pics(
        ("CC(=O)N[C@H](C)C(=O)O", "산이 α 탄소의 배열을 뒤집는다고 봄"),
        ("C[C@H](N)C(=O)OC(C)(C)C", "에스터 대신 아마이드가 끊긴다고 봄"),
        ("CC(=O)N[C@@H](C)C=O", "에스터가 환원된다고 봄")),
        "t-Butyl 쪽 C–O만 끊긴다. α 탄소의 결합은 건드리지 않아 배열이 남는다", NOTB, "r16", "c10"),
    fact("d09", "④", "알코올 쪽 탄소가 입체중심인 에스터를 비누화해도 그 배열이 남는 까닭은?", "그 탄소의 C–O가 끊기지 않아서", [
        ("그 탄소가 두 번 뒤집혀서", "반전이 두 번 일어난다고 봄"),
        ("HO⁻가 떠난 쪽으로만 들어와서", "그 탄소에서 치환이 일어난다고 봄"),
        ("그 탄소가 평면 양이온이 되어서", "양이온이면 오히려 배열이 섞인다"),
        ("그 탄소의 H가 떨어지지 않아서", "산 쪽 α 탄소의 라세미화와 혼동함")],
        "HO⁻는 C=O 탄소에 붙고 끊기는 것은 아실 C–O다", NOTB, "r18", "c7"),
    fact("d10", "④", "이차 에스터에서 카복실산과 함께, 배열이 뒤집힌 아이오딘화물을 얻는 조건은?", "TMSI, 그다음 물", [
        ("NaOH 수용액, 그다음 NaI", "알코올이 나오고, 산 없이는 I로 바뀌지 않는다"),
        ("진한 HCl, 아세트산", "I가 없는 조건이다"),
        ("NaBH₄, 그다음 I₂", "환원이 에스터를 끊는다고 봄")],
        "I⁻가 이차 탄소를 SN2로 공격하면 그 자리가 뒤집힌다. 산 쪽은 TMS 에스터를 거쳐 카복실산이 된다", NOTB, "r19", "c12"),
    # ── ⑤ 한계 ──
    fact("e01", "⑤", "NaOH 수용액과 환류해도 C–O가 끊기지 않는 것은?", S("COC1CCCCC1"), pics(
        ("CC(=O)OCC", "에스터라 비누화된다"),
        ("COC(=O)c1ccccc1", "방향족 산의 에스터도 비누화된다"),
        ("CC(=O)OC1CCCCC1", "고리 알코올의 에스터도 비누화된다"),
        ("CC(=O)Oc1ccccc1", "페놀의 에스터도 비누화된다")),
        "Ether에는 HO⁻를 받아들일 C=O가 없고 RO⁻는 나쁜 이탈기다", SUB.format(237), "r18", "c1"),
    fact("e02", "⑤", "48% HBr과 환류해도 끊기지 않는 ether는?", S("c1ccc(Oc2ccccc2)cc1"), pics(
        ("COc1ccccc1", "메틸 쪽이 끊긴다"),
        ("CCOCC", "에틸 쪽이 SN2로 끊긴다"),
        ("C1CCOC1", "고리가 열린다"),
        ("COC(C)(C)C", "t-butyl 쪽이 쉽게 끊긴다")),
        "산소 양쪽이 모두 아릴이다. sp² 탄소는 SN1도 SN2도 하지 못한다", NOTB, "r03", "c3"),
    fact("e03", "⑤", "HCl 기체로 끊기 가장 어려운 ether는?", S("CCCCOCCCC"), pics(
        ("COC(C)(C)C", "삼차 알킬이 있어 끊긴다"),
        ("C=CCOCC", "allyl기가 있어 끊긴다"),
        ("CCOCc1ccccc1", "벤질기가 있어 끊긴다"),
        ("C1CCOC1", "고리 ether라 끊긴다")),
        "교재는 벤질, 알릴, 삼차 알킬, 고리 ether를 HCl로 끊을 수 있는 예로 든다. 일차 알킬뿐이면 HI나 BBr₃를 쓴다",
        "교재 237쪽. 일차 알킬 ether가 안 되는 것은 교재에 없음", "r04", "c1"),
    fact("e04", "⑤", "알칼리성 가수분해가 가장 어려운 것은?", S("CCC(=O)OC(C)(C)C"), pics(
        ("CCC(=O)OC", "메틸 에스터라 잘 된다"),
        ("CCC(=O)OCC", "에틸 에스터라 잘 된다"),
        ("CCC(=O)OCc1ccccc1", "일차 탄소의 에스터라 잘 된다"),
        ("CCC(=O)Oc1ccccc1", "페놀이 좋은 이탈기라 오히려 빠르다")),
        "교재는 t-butyl ester를 알칼리로 가수분해하기 어려운 예로 들고 산을 쓴다", SUB.format(240), "r16", "c10"),
    fact("e05", "⑤", "Ethyl α-chlorophenylacetate를 NaOH로 가수분해하지 않는 까닭은?", "α 자리의 Cl도 염기와 반응해서", [
        ("에스터가 염기와 반응하지 않아서", "에스터는 염기에 잘 가수분해된다"),
        ("벤젠 고리가 HO⁻로 치환되어서", "고리에 바로 붙은 할로젠이 없다"),
        ("생긴 에탄올이 산화되어서", "염기를 산화제로 봄"),
        ("카복실산 염이 물에 안 녹아서", "염은 오히려 물에 잘 녹는다")],
        "염기와 반응하기 쉬운 할로젠이 있으면 산으로 가수분해한다. 여기서는 진한 HCl과 아세트산을 썼다", "240", "r14", "c9"),
    fact("e06", "⑤", "TMSI로 끊는 데 가장 오래 걸리는 ether는?", S("CC(C)OC(C)C"), pics(
        ("COCCCC", "덜 막힌 메틸이 있어 빠르다"),
        ("COC1CCCCC1", "한쪽이 이차여도 메틸이 공격받아 빠르다"),
        ("COC(C)(C)C", "t-butyl이 있어 매우 빠르다"),
        ("CC(C)OCc1ccccc1", "benzyl이 있어 매우 빠르다")),
        "양쪽이 모두 이차 알킬이라 반응 시간이 길어진다. 이럴 때 SiH₂I₂를 쓴다", SUB.format(239), "r10", "c5"),
    fact("e07", "⑤", "Methyl 2,4,6-trimethylbenzoate에 물이 직접 붙지 못하는 까닭은?", "메틸기 둘이 C=O 양옆을 막아서", [
        ("메톡시기가 먼저 산화되어서", "황산을 산화제로만 봄"),
        ("C=O 옆에 H가 하나도 없어서", "α H가 있어야 가수분해된다고 봄"),
        ("고리의 산소가 물을 밀어내서", "고리에 산소가 있다고 봄"),
        ("4번 메틸기가 C=O를 가려서", "멀리 있는 메틸기를 원인으로 봄")],
        "2번과 6번의 메틸기가 물의 길을 막는다. 그래서 황산으로 먼저 acylium 이온을 만든다", "240-241", "r17", "c11"),
    fact("e08", "⑤", "Cyclohexyl methyl ether에서 알코올을 얻으려 할 때 HI를 과잉으로 쓰면 생기는 문제는?", "알코올까지 아이오딘화물이 된다", [
        ("알코올이 케톤으로 산화된다", "HI를 산화제로 봄"),
        ("ether가 양성자화에서 멈춘다", "I⁻가 공격하지 못한다고 봄"),
        ("CH₃I가 알코올을 다시 메틸화한다", "센 산에서도 alkoxide가 있다고 봄"),
        ("고리가 열려 사슬이 된다", "고리 안에 산소가 있다고 봄")],
        "생긴 알코올이 남은 HI와 한 번 더 반응하는 일이 흔하다", SUB.format(238), "r01", "c13"),
    fact("e09", "⑤", eq("COc1ccc(CCC(=O)OC(C)(C)C)cc1", "CF₃CO₂H", "rt"), S("COc1ccc(CCC(=O)O)cc1"), pics(
        ("Oc1ccc(CCC(=O)OC(C)(C)C)cc1", "에스터 대신 aryl ether가 끊긴다고 봄"),
        ("Oc1ccc(CCC(=O)O)cc1", "aryl ether까지 끊긴다고 봄"),
        ("COc1ccc(CCC=O)cc1", "에스터가 환원된다고 봄"),
        ("CCc1ccc(OC)cc1", "CO₂까지 빠진다고 봄")),
        "t-Butyl ester는 이 조건에서 쉽게 끊긴다. Aryl methyl ether를 끊으려면 48% HBr과 환류나 BBr₃가 필요하다", NOTB, "r16", "c10"),
    fact("e10", "⑤", eq("COC(=O)Cc1ccc(OC)cc1", "i) NaOH, H₂O  ii) H₃O⁺"), S("COc1ccc(CC(=O)O)cc1"), pics(
        ("Oc1ccc(CC(=O)O)cc1", "염기가 ether까지 끊는다고 봄"),
        ("COC(=O)Cc1ccc(O)cc1", "에스터 대신 ether가 끊긴다고 봄"),
        ("COc1ccc(C)cc1", "CO₂까지 빠진다고 봄"),
        ("COc1ccc(CCO)cc1", "에스터가 환원된다고 봄")),
        "염기는 에스터만 끊는다. Ether에는 HO⁻가 공격할 C=O가 없다", NOTB, "r18", "c7"),
    # ── ⑥ 헷갈리는 짝 ──
    fact("f01", "⑥", "Ether를 끊고 알코올 대신 에스터를 얻는 조건은?", "(CH₃CO)₂O, BF₃", [
        ("BBr₃, 그다음 물", "붕소가 떨어져 알코올이 된다"),
        ("TMSI, 그다음 물", "규소가 떨어져 알코올이 된다"),
        ("BF₃, thiol", "같은 BF₃지만 아실기를 댈 것이 없다"),
        ("48% HBr, 환류", "H⁺가 붙어 알코올이나 페놀이 된다")],
        "Acylium 이온에서 온 아실기가 산소에 그대로 남는다", "238-239", "r12", "c6"),
    fact("f02", "⑥", "Isopropyl acetate를 끊을 때 시약과 끊기는 결합을 바르게 짝지은 것은?", "NaOH는 아실 C–O, TMSI는 알킬 C–O", [
        ("NaOH는 알킬 C–O, TMSI는 아실 C–O", "두 시약을 서로 바꿔 외움"),
        ("NaOH와 TMSI 모두 아실 C–O", "I⁻도 C=O 탄소를 공격한다고 봄"),
        ("NaOH와 TMSI 모두 알킬 C–O", "HO⁻도 알킬 탄소를 공격한다고 봄")],
        "HO⁻는 C=O 탄소에 붙고 I⁻는 알코올 쪽 탄소를 공격한다", "교재 242쪽. NaOH 쪽은 교재에 없음", "r19", "c7"),
    fact("f03", "⑥", "TMSI에서 isopropyl acetate는 35시간, t-butyl acetate는 0.5시간이다. 교재의 풀이는?", "t-butyl 쪽은 SN1으로 간다", [
        ("t-butyl 쪽도 SN2로 간다", "막힐수록 느려지는 SN2와 맞지 않는다"),
        ("isopropyl 쪽만 SN1으로 간다", "두 경우를 서로 바꿔 외움"),
        ("둘 다 C=O 탄소가 공격받는다", "비누화의 길과 혼동함")],
        "메틸, 에틸, isopropyl로 갈수록 느려지면 SN2다. 더 막힌 t-butyl이 빨라진 것은 길이 바뀌었다는 뜻이다", "241", "r20", "c12"),
    fact("f04", "⑥", "Ether의 산소에 먼저 붙는 것을 바르게 짝지은 것은?", "HI는 H⁺, BBr₃는 붕소, TMSI는 규소", [
        ("HI는 I⁻, BBr₃는 Br⁻, TMSI는 I⁻", "친핵체가 산소에 붙는다고 봄"),
        ("HI는 H⁺, BBr₃는 Br⁻, TMSI는 규소", "BBr₃의 역할만 거꾸로 봄"),
        ("HI는 H⁺, BBr₃는 붕소, TMSI는 I⁻", "TMSI의 역할만 거꾸로 봄")],
        "전자가 모자란 쪽이 산소에 붙고, 남은 할로젠 음이온이 탄소를 공격한다", "237-239", "r08", "c1"),
    fact("f05", "⑥", "산에서 ethyl ester와 t-butyl ester가 끊기는 길의 차이는?", "t-butyl 쪽은 탄소 양이온으로 떨어진다", [
        ("ethyl 쪽은 탄소 양이온으로 떨어진다", "두 경우를 서로 바꿔 외움"),
        ("t-butyl 쪽은 H⁺ 없이도 떨어진다", "이탈기를 바꾸는 단계를 놓침"),
        ("ethyl 쪽은 acylium 이온을 거친다", "막힌 방향족 에스터의 길과 혼동함"),
        ("t-butyl 쪽은 물이 알킬을 밀어낸다", "삼차 탄소에서 SN2가 된다고 봄")],
        "Ethyl ester는 물이 C=O 탄소에 붙어 아실 C–O가 끊긴다. t-Butyl은 안정한 양이온이라 알킬 C–O가 끊긴다", NOTB, "r16", "c10"),
    fact("f06", "⑥", eq("COC(=O)CCC(=O)OC(C)(C)C", "CF₃CO₂H", "rt"), S("COC(=O)CCC(=O)O"), pics(
        ("OC(=O)CCC(=O)OC(C)(C)C", "메틸 에스터가 먼저 끊긴다고 봄"),
        ("OC(=O)CCC(=O)O", "두 에스터가 모두 끊긴다고 봄"),
        ("COC(=O)CCC=O", "t-butyl ester가 환원된다고 봄"),
        ("COC(=O)CC", "CO₂까지 빠진다고 봄")),
        "안정한 양이온이 되는 t-butyl 쪽만 끊긴다. 메틸 에스터는 이 조건에서 남는다", NOTB, "r16", "c10"),
    fact("f07", "⑥", "물음표에 들어갈 시약은?\n[[rxn:COC(=O)CCC(=O)OC(C)(C)C>>OC(=O)CCC(=O)OC(C)(C)C|?]]", "NaOH 수용액, 그다음 약한 산", [
        ("CF₃CO₂H, 실온", "t-butyl 쪽이 끊긴다"),
        ("TMSI, 그다음 물", "t-butyl 쪽이 훨씬 빨리 끊긴다"),
        ("진한 HCl, 환류", "두 에스터가 모두 끊긴다"),
        ("98% HCOOH, 실온", "산이라 t-butyl 쪽이 먼저 끊긴다")],
        "t-Butyl ester는 알칼리에 버티므로 메틸 쪽만 비누화된다. 센 산으로 마무리하면 t-butyl 쪽이 위험하다", SUB.format(240), "r16", "c10"),
    fact("f08", "⑥", "Acylium 이온을 거치는 반응끼리 묶은 것은?", "산 무수물의 ether 절단, 막힌 에스터의 황산 처리", [
        ("BBr₃의 ether 절단, t-butyl ester의 산 처리", "각각 붕소 첨가생성물과 t-butyl 양이온을 거친다"),
        ("TMSI의 에스터 절단, clofibrate의 비누화", "각각 규소가 붙은 양이온과 사면체 중간체를 거친다"),
        ("THF의 HCl 절단, guaiacol의 HBr 절단", "둘 다 산소에 H⁺가 붙은 oxonium 이온을 거친다")],
        "한쪽은 acylium 이온을 ether의 산소가, 다른 쪽은 물이 공격한다", "239-241", "r17", "c11"),
]

# ── 훑기 지도 ── 무엇 → (방법·시약) → 무엇. 같은 출발물이 이어지게 놓는다
NB = "`교재에 없음`"
ETH, AME, EST, TMSE, ACID = "ether", "aryl methyl ether", "에스터", "trimethylsilyl 에스터", "카복실산"
ROHI, BOR, BOR3 = "알코올과 아이오딘화물", "RO–BBr₂", "붕산 에스터"
cells = [
    cell(ETH, ROHI, "할로젠화 수소", "HI", ["r01", "r02"], "안정한 탄소 양이온이 되는 쪽이 끊긴다. HI가 남으면 알코올도 아이오딘화물이 된다"),
    cell(ETH, ROHI, "규소로 끊기", "TMSI, 그다음 물", ["r10"], "Cyclohexanol 83-89%. I⁻가 덜 막힌 CH₃를 공격한다"),
    cell(ETH, ROHI, "규소로 끊기", "TMSCl, NaI (CH₃CN, 3분)", ["r11"], "90%. 비싼 TMSI를 반응 중에 만든다"),
    cell(ETH, EST, "산 무수물과 Lewis 산", "(RCO)₂O + Lewis 산 (BF₃, FeCl₃, MgBr₂ 중 하나)", ["r12"], "Acylium 이온이 산소에 붙는다. 알코올 대신 에스터가 남는다"),
    cell(ETH, BOR, "붕소로 끊기 ①", "BBr₃", ["r08"], "산소가 붕소에 붙고, 떨어진 Br⁻가 알킬을 공격한다. RBr도 나온다"),
    cell(BOR, "알코올", "붕소로 끊기 ②", "H₂O", ["r09"], "물을 넣어야 알코올이 나온다"),
    cell("dibutyl ether", BOR3, "붕소로 끊기 ①", "BBr₃ (100 ℃, 20분)", ["r06"], "Butyl bromide 77%가 함께 나온다"),
    cell(BOR3, "butanol", "붕소로 끊기 ②", "10% NaOH 수용액", ["r07"], "62%"),
    cell(AME, "페놀", "할로젠화 수소", "48% HBr (환류, 7-8시간)", ["r03"], "85-95%. CH₃–O만 끊긴다. Aryl bromide는 나오지 않는다"),
    cell(AME, "페놀", "붕소로 끊기", "i) BBr₃ (CH₂Cl₂, -80 → 25 ℃)  ii) H₂O", ["r05"], "97%. 산에 민감한 화합물에도 쓴다. C–F는 남는다"),
    cell("THF", "4-chlorobutan-1-ol", "할로젠화 수소", "HCl 기체로 포화 (환류, 4시간)", ["r04"], "54-57%. 고리가 열려 Cl과 OH가 한 분자에 남는다"),
    cell(EST, ACID, "염기(비누화)", "i) NaOH 수용액  ii) H₃O⁺", ["r13", "r18"], "아실 C–O가 끊긴다. 입체중심과 aryl ether는 남는다"),
    cell(EST, ACID, "산: 보통의 에스터", "진한 HCl (CH₃CO₂H, 환류 1.5시간)", ["r14"], "80-82%. 염기와 반응하기 쉬운 α-Cl이 있을 때"),
    cell(EST, ACID, "산: 안정한 양이온이 되는 알킬", "CF₃CO₂H (실온, 몇 분) 또는 98% HCOOH (1시간)", ["r16", "r15"], "t-Butyl, diphenylmethyl ester. 펩타이드 결합과 Cbz는 남는다"),
    cell(EST, ACID, "산: 막힌 방향족 에스터", "i) H₂SO₄  ii) H₂O", ["r17"], "Acylium 이온을 먼저 만들고 물은 나중에 넣는다"),
    cell(EST, TMSE, "규소로 끊기 ①", "TMSI", ["r19", "r20", "r21"], "알킬 C–O가 끊기고 R¹I가 나온다. t-Butyl 0.5시간, 메틸 5시간"),
    cell(TMSE, ACID, "규소로 끊기 ②", "H₂O", ["r22"], "Trimethylsilanol이 함께 나온다"),
]
nodes = {ETH: "*O[1*]", ROHI: "*O.[1*]I", EST: "*C(=O)O[1*]", BOR: "*OB(Br)Br", "알코올": "*O", "dibutyl ether": "CCCCOCCCC",
         BOR3: "*OB(O*)O*", "butanol": "CCCCO", AME: "COc1ccccc1", "페놀": "Oc1ccccc1", "THF": "C1CCOC1",
         "4-chlorobutan-1-ol": "OCCCCCl", ACID: "*C(=O)O", TMSE: "*C(=O)O[Si](C)(C)C"}

# ── 비교표 ── TMSI 의 알킬별 빠르기, 염기를 못 쓰는 에스터, TMSI 에스터 절단 시간은 원리 글(4·7·8번)에 있어 되풀이하지 않는다
compare = [
    table("비교: ether를 끊는 시약 고르기 (237-239쪽)", ["시약", "산소에 붙는 것", "알킬을 공격하는 것", "산소 쪽에 남는 것", "고르는 때"], [
        ["HI, 48% HBr", "H⁺", "I⁻, Br⁻", "알코올 또는 페놀", "센 산을 견디는 기질"],
        ["HCl 기체", "H⁺", "Cl⁻", "알코올", "벤질, 알릴, 삼차 알킬 ether와 고리 ether"],
        ["BBr₃, 그다음 물", "붕소", "떨어져 나온 Br⁻", "알코올 또는 페놀", "산에 민감한 기질, methyl ether"],
        ["TMSI, 그다음 물", "규소", "떨어져 나온 I⁻", "알코올", "메틸, 벤질, t-butyl ether. 이차 알킬이면 SiH₂I₂"],
        ["산 무수물 + Lewis 산", "아실기 (acylium 이온)", "X⁻. BF₃이면 짝음이온의 산소 (" + NB + ")", "에스터", "알코올 대신 에스터를 얻을 때"],
    ]),
    table("비교: 이 ether는 어느 쪽 C–O가 끊기나", ["기질과 시약", "끊기는 쪽", "나오는 것", "까닭"], [
        ["t-Butyl methyl ether, HI", "t-butyl 쪽", "t-butyl iodide + methanol", "더 안정한 탄소 양이온이 된다"],
        ["Cyclohexyl methyl ether, TMSI", "메틸 쪽", "CH₃I + cyclohexanol", "덜 막힌 CH₃를 I⁻가 공격한다"],
        ["Guaiacol, 48% HBr", "메틸 쪽", "CH₃Br + catechol", "고리 탄소는 S<sub>N</sub>1도 S<sub>N</sub>2도 하지 못한다 (" + NB + ")"],
        ["Allyl 1-phenylethyl ether, TMSCl + NaI", "allyl 쪽", "1-phenylethanol", "책은 결과만 싣는다"],
        ["THF, HCl", "고리의 C–O 하나", "4-chlorobutan-1-ol", "두 C–O가 같아 어느 쪽이든 같은 생성물이다"],
    ]),
    table("비교: 에스터를 끊는 조건 고르기 (240-242쪽)", ["조건", "끊기는 C–O", "도중에 생기는 것", "맞는 에스터"], [
        ["NaOH, 그다음 H₃O⁺", "아실 C–O", "사면체 중간체 (" + NB + ")", "염기에 안정한 보통의 에스터. 먼저 생각할 방법"],
        ["진한 HCl", "아실 C–O", "사면체 중간체 (" + NB + ")", "할로젠, 나이트로기가 있거나 ketoester일 때"],
        ["CF₃CO₂H", "알킬 C–O", "t-butyl 양이온 (" + NB + ")", "t-butyl ester"],
        ["H₂SO₄에 녹인 뒤 물", "아실 C–O", "acylium 이온", "C=O 양옆이 막힌 방향족 에스터"],
        ["TMSI, 그다음 물", "알킬 C–O", "C=O의 산소에 규소가 붙은 양이온", "메틸, t-butyl, benzyl ester. isopropyl은 느리다"],
    ]),
    table("비교: 같은 시약을 ether와 에스터에 쓰면", ["시약", "ether", "에스터"], [
        ["NaOH 수용액", "끊기지 않는다. Clofibrate의 aryl ether도 남는다", "아실 C–O가 끊긴다"],
        ["센 산", "H⁺가 ether의 산소에 붙고 할로젠 음이온이 알킬을 공격한다", "H⁺가 C=O의 산소에 붙고 물이 C=O 탄소를 공격한다. t-Butyl이면 양이온으로 떨어진다 (" + NB + ")"],
        ["TMSI", "ether의 산소가 규소에 붙고 I⁻가 알킬을 공격한다. 물을 넣으면 알코올", "C=O의 산소가 규소에 붙고 I⁻가 알코올 쪽 알킬을 공격한다. 물을 넣으면 카복실산"],
    ]),
]

THEME = dict(id="T06", name="C–O 결합 절단: ether·에스터", section="4.3", pages="237-242",
             reactions=reactions, left_out=[], mechanisms=mechanisms, concepts=concepts, facts=facts, cells=cells,
             nodes=nodes, compare=compare, cards=cards)
