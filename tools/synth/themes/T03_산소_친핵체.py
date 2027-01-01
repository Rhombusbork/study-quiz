"""T3 산소 친핵체: 알코올·ether·에스터 만들기 (4.2.2, 책 221-226쪽).
그림 13장 가운데 반응 그림 12장. 수율은 note 에만 적는다. 단계와 화살표는 mechanisms 에 따로 적는다."""
import re

from schema import cell, concept, fact, mech, mol, rxn, step, table

R_OH = "*O"   # R 은 책이 정하지 않은 알킬기, R' 은 [1*]
NMU = "N-nitroso-N-methylurea, Et₃N"   # diazomethane 을 반응 용기 안에서 만드는 전구 물질과 염기
SIDE = "[C@H](C)CCCC(C)C"              # 스테로이드 17번 곁사슬 C₈H₁₇

reactions = [
    # ── 알코올 만들기 (가수분해) ──
    rxn("r01", "221", "N#Cc1ccc(CCl)cc1", "H₂O", "N#Cc1ccc(CO)cc1", cond="K₂CO₃, 100 ℃, 2.5 h", fig="p115b_fig1",
        note="85%. 벤질 할로젠화물의 가수분해는 잘 된다(본문). 나이트릴은 그대로 남는다"),
    rxn("r02", "221", "CCCCBr", "H₂O", "CCCCO", cond="CuSO₄", fig="p115b_fig1",
        note="정량적. 지방족 브로민화물도 CuSO₄가 있으면 정량적으로 가수분해된다(본문). 온도는 책에 없음"),
    rxn("r03", "221", "C=CCBr", "H₂O", "C=CCO", cond="CuSO₄", fig="p115b_fig1", note="정량적. 알릴 브로민화물"),
    # ── ether 만들기: Williamson ──
    rxn("r04", "221", R_OH, "i) NaH  ii) R′X", "*O[1*]",
        note="지방족 알코올은 강한 염기 NaH로 alkoxide를 만든다. 알킬화 시약은 iodoalkane, alkyl tosylate·mesylate·triflate. "
             "메틸화는 CH₃I, methyl tosylate, dimethyl sulfate(본문만, 그림 없음)"),
    rxn("r05", "221", "OC1CC(c2ccc(OC)c(I)c2)N2C(=O)CCC[C@H]2C1", "i) NaH  ii) PhCH₂Br",
        "O(Cc1ccccc1)C1CC(c2ccc(OC)c(I)c2)N2C(=O)CCC[C@H]2C1", cond="DMF, 실온", fig="p115b_fig2",
        note="이차 알코올의 벤질화. 락탐(고리 아마이드)·아이오딘·메톡시는 그대로 남는다. OH 자리의 입체는 물결선(정하지 않음). "
             "생성물의 아래쪽(I·OCH₃)과 수율은 사진이 가려져 출발물에서 이어 적음"),
    rxn("r06", "221", "Oc1ccccc1", "i) NaOH  ii) (CH₃)₂SO₄", "COc1ccccc1", fig="p115b_fig2",
        note="72-75%. 생성물의 CH₃는 사진이 가려져 시약으로 정함. 페놀에는 보통 Na₂CO₃·K₂CO₃ 같은 약염기를 쓴다(본문)"),
    rxn("r07", "221", "O=[N+]([O-])c1ccccc1O", "CH₃CH₂CH₂CH₂Br", "CCCCOc1ccccc1[N+](=O)[O-]", cond="K₂CO₃, 100 ℃, 2.5 h",
        fig="p115b_fig2", note="페놀은 약염기로 충분하다. 생성물의 butyl은 사진이 가려져 시약으로 정함. "
                               "온도·시간은 같은 쪽 첫 그림 첫 줄과 글자까지 같아 묻지 않는다(확인할_것 17)"),
    rxn("r08", "222", "CO[C@H]1O[C@H](CO)[C@@H](O)[C@H](O)[C@H]1O", "PhCH₂Cl, NaH",
        "CO[C@H]1O[C@H](COCc2ccccc2)[C@@H](OCc2ccccc2)[C@H](OCc2ccccc2)[C@H]1OCc1ccccc1", cond="125 ℃, 3 h", fig="p116a_fig1",
        stereo="당의 입체중심은 반응 자리가 아니라 배열 그대로",
        note="90%. OH 네 개가 모두 벤질 ether가 되고 아세탈의 OCH₃는 그대로 남는다. SMILES는 그림대로 methyl α-D-glucopyranoside"),
    rxn("r09", "222", "*OCc1ccccc1", "H₂, 촉매", "*O",
        note="벤질 ether는 촉매적 수소화로 쉽게 끊어져 OH의 보호기로 많이 쓴다(본문만). 함께 나오는 것은 톨루엔(교재에 없음). 자세한 것은 T9"),
    # ── 고리 ether ──
    rxn("r10", "222", "OCCCOS(=O)(=O)c1ccc(C)cc1", "염기", "C1COC1", fig="p116a_fig2",
        note="표의 n = 1, 4원 고리(oxetane), 50%. 분자 안 SN2"),
    rxn("r11", "222", "OCCCCOS(=O)(=O)c1ccc(C)cc1", "염기", "C1CCOC1", fig="p116a_fig2",
        note="표의 n = 2, 5원 고리(tetrahydrofuran), 58%"),
    rxn("r12", "222", "OCCCCCOS(=O)(=O)c1ccc(C)cc1", "염기", "C1CCOCC1", fig="p116a_fig2",
        note="표의 n = 3, 그림대로 세면 6원 고리(tetrahydropyran), 5.8%",
        warn="6원 고리가 4원 고리보다 훨씬 덜 생긴다는 숫자가 일반적인 설명과 어긋난다(확인할_것 18)"),
    rxn("r13", "222", "O[C@@H]1CCCC[C@H]1Cl", "NaOH", "C1CC[C@@H]2O[C@@H]2C1", cond="H₂O", fig="p116a_fig2",
        stereo="Cl이 있던 탄소만 반전, 생성물은 cis로 붙은 고리",
        note="70-73%. 책의 출발물에는 입체 표시가 없다. O⁻가 Cl의 뒤에서 들어가야 하므로 trans로 적음(교재에 없음). "
             "출발물은 라세미체라 SMILES는 한쪽 거울상만 적음. 생성물은 메조"),
    rxn("r14", "222", r"C/C(CCl)=C\CC/C(C)=C/CCC#CCO", "EtMgBr", r"C/C1=C\CCC#CCOC/C(C)=C/CC1", cond="THF", fig="p116a_fig2",
        stereo="이중결합 두 개의 E는 그대로",
        note="77%. 13원 고리. Grignard 시약이 친핵체가 아니라 염기로 쓰여 OH의 H를 뗀다(본문). 삼중결합은 그대로 남는다"),
    # ── 아릴 ether ──
    rxn("r15", "223", "Brc1ccccc1", "t-BuOH, KOt-Bu", "CC(C)(C)Oc1ccccc1", cond="DMSO, 125-130 ℃", fig="p116b_fig1",
        note="60-70%. 책에는 메커니즘이 없다. 활성화되지 않은 할로젠화 아릴 + KOt-Bu는 벤자인을 거친다(교재에 없음, 확인할_것 19). SN2가 아니다"),
    rxn("r16", "223", "Ic1ccccc1", "PhOH, KOt-Bu", "c1ccc(Oc2ccccc2)cc1", cond="DMSO, 125-130 ℃", fig="p116b_fig1",
        note="60-70%. diphenyl ether. r15와 같은 방법(222쪽 본문)"),
    # ── 산 촉매 탈수 ──
    rxn("r17", "223", "OC(c1ccccc1)c1ccccc1", "HOCH₂CH₂Cl, H₂SO₄", "ClCCOC(c1ccccc1)c1ccccc1", cond="벤젠", fig="p116b_fig2",
        note="81-88%. 알코올 두 분자에서 물이 빠진다. 이탈기는 물. 그림은 양성자화된 알코올에 다른 알코올의 O가 들어가면서 "
             "물이 나가는 화살표를 한 그림에 함께 그렸다. C–Cl은 그대로 남는다"),
    # ── 에스터 만들기: Fischer ──
    rxn("r18", "224", "OC(=O)CCCCC(=O)O", "EtOH, H₂SO₄", "CCOC(=O)CCCCC(=O)OCC", cond="toluene, 75-80 ℃", fig="p117a_fig1",
        note="95-97%. COOH 두 개가 모두 에스터가 된다"),
    rxn("r19", "224", "O=C(O)c1ccccc1O", "CH₃OH, H₂SO₄", "COC(=O)c1ccccc1O", cond="환류", fig="p117a_fig1",
        note="95-97%. methyl salicylate. 페놀 OH는 그대로 남는다"),
    rxn("r20", "224", "Nc1ccc(C(=O)O)cc1", "i) EtOH, HCl  ii) 중화", "CCOC(=O)c1ccc(N)cc1", fig="p117a_fig1",
        note="80%. 아미노기가 산에서 염이 되므로 끝에 중화한다(까닭은 교재에 없음)"),
    rxn("r21", "224", "C=C1CC2C(=O)OC(=O)C12", "CH₃OH, ArSO₃H", "C=C1CC(C(=O)OC)C1C(=O)OC", cond="67-68 ℃", fig="p117a_fig1",
        note="80-90%. 고리 산 무수물이 열려 메틸 에스터 두 개가 된다. 입체는 책에 없음"),
    # ── 에스터 만들기: diazomethane ──
    rxn("r22", "224", "*C(=O)O", "CH₂N₂", "*C(=O)OC", fig="p117a_fig2",
        note="매우 빠르고 깨끗하다. 메커니즘 그림: 산의 H⁺가 CH₂N₂로 옮겨 가 CH₃N₂⁺와 carboxylate의 이온쌍 → N₂가 나가며 에스터. "
             "CH₂N₂는 독성과 폭발 위험이 있다(본문)"),
    rxn("r23", "224", "*C(=O)O", "(CH₃)₃SiCHN₂", "*C(=O)OC",
        note="CH₂N₂를 대신하는 안전한 시약(본문만, 용매는 책에 없음)"),
    rxn("r24", "225", "O=C(O)c1ccc([N+](=O)[O-])cc1", NMU, "COC(=O)c1ccc([N+](=O)[O-])cc1", cond="DME", fig="p117b_fig1",
        note="정량적. 염기가 전구 물질에서 CH₂N₂를 만들고, 만들어진 자리에서 바로 쓴다(224쪽 본문)"),
    rxn("r25", "225", "O=C(O)CC1CC1", NMU, "COC(=O)CC1CC1", cond="DME", fig="p117b_fig1", note="79%. 사이클로프로페인은 그대로 남는다"),
    # ── O-메틸화: diazomethane ──
    rxn("r26", "225", "O=[N+]([O-])c1ccc(O)cc1", NMU, "COc1ccc([N+](=O)[O-])cc1", cond="DME", fig="p117b_fig2",
        note="90%가 넘는다. 페놀의 O-메틸화. 산 촉매 없이 된다"),
    rxn("r27", "225", "C[C@]12CC[C@H](O)C[C@@H]1CC[C@@H]1[C@@H]2CC[C@]2(C)[C@@H]({S})CC[C@@H]12", "CH₂N₂, HBF₄",
        "C[C@]12CC[C@H](OC)C[C@@H]1CC[C@@H]1[C@@H]2CC[C@]2(C)[C@@H]({S})CC[C@@H]12", cond="CH₂Cl₂, 0 ℃, 4 h", fig="p117b_fig2",
        stereo="유지: C–O 결합은 끊어지지 않고 O에 CH₃가 붙는다",
        note="보통 알코올은 HBF₄나 BF₃–Et₂O가 있어야 한다(본문). 책 이름은 cholesterol이지만 그림에는 이중결합이 없어 "
             "3β-cholestanol로 적음(확인할_것 7과 같은 오식). 그림에 없는 입체는 천연 cholestanol 배열"),
    # ── 에스터 만들기: Mitsunobu ──
    rxn("r28", "225", "COC1OCC=C[C@@H]1O", "PhCOOH, PPh₃, DEAD", "COC1OCC=C[C@H]1OC(=O)c1ccccc1", fig="p117b_fig3",
        stereo="OH가 있던 탄소 반전: (S)→(R)", note="94%. 알릴 알코올인데도 그림에서는 이중결합 자리가 그대로다. OCH₃ 자리의 입체는 책에 없음"),
    rxn("r29", "225", "C[C@]12CC[C@H](O)C=C1CC[C@@H]1[C@@H]2CC[C@]2(C)[C@@H]({S})CC[C@@H]12", "PhCOOH, PPh₃, DEAD",
        "C[C@]12CC[C@@H](OC(=O)c3ccccc3)C=C1CC[C@@H]1[C@@H]2CC[C@]2(C)[C@@H]({S})CC[C@@H]12", fig="p117b_fig3",
        stereo="3번 탄소 반전: 3β-OH → 3α-에스터",
        note="cholest-4-en-3β-ol. 생성물 오른쪽과 수율은 사진이 가려져 출발물에서 이어 적음"),
    rxn("r30", "225", "*OC([1*])=O", "가수분해", R_OH, stereo="이 단계는 배열 그대로. Mitsunobu와 이으면 처음 알코올의 반전",
        note="본문만. 아실–O가 끊어지므로 알킬 탄소는 건드리지 않는다(까닭은 교재에 없음)"),
    rxn("r31", "226", "CC[C@H](C)O", "p-TsOH, PPh₃, DEAD", "CC[C@@H](C)OS(=O)(=O)c1ccc(C)cc1", fig="p118a_fig2",
        stereo="반전: (S)→(R)", note="설폰산 음이온이 친핵체. T2의 TsCl/pyridine은 C–O가 그대로라 배열 유지, 이 방법은 반전"),
    # ── 에스터 만들기: carboxylate 알킬화 ──
    rxn("r32", "226", "*C(=O)O", "R′X, CsF", "*C(=O)O[1*]", cond="DMF 또는 acetone",
        note="본문만. carboxylate는 약한 친핵체라 극성 비양성자성 용매나 crown ether를 쓴다. Cs⁺는 이온쌍을 잘 만들지 않아 친핵성을 키운다. "
             "입체 장애가 큰 카복실산의 에스터에 유용하고, 안전해서 대량합성에도 쓸 수 있다"),
]
for _r in reactions:
    for _k in ("start", "product"):
        _r[_k] = _r[_k].replace("{S}", SIDE)

left_out = [
    ("p118a_fig1", "쪽 머리 글자(반응 그림 아님)"),
]

# ── 메커니즘 ── 한 단계에 사건 하나. 책 그림이 여러 사건을 한 줄에 그리면 나눈 까닭을 source 에 적는다.
def new(smi, label="", roles=None, turn=None):
    return mol(smi, label, roles, turn, reagent=True)


PH3 = "(c1ccccc1)(c1ccccc1)c1ccccc1"
S_BU = "[CH3:6][CH2:5][C@H:2]([CH3:7])"      # (S)-2-뷰틸: 뒤에 산소가 온다
R_BU = "[CH3:6][CH2:5][C@@H:2]([CH3:7])"     # 한 번 반전한 것
CO3 = "[O-:36][C:37](=[O:38])[O-:39]"        # K₂CO₃ 의 CO₃²⁻
HCO3 = "[H:4][O:36][C:37](=[O:38])[O-:39]"
H2SO4 = "O[S:40](=O)(=O)[O:43][H:5]"         # H⁺를 줄 H 는 5
HSO4 = "O[S:40](=O)(=O)[O-:43]"
H2SO4_54 = "O[S:40](=O)(=O)[O:43][H:54]"   # m07 에서 산이 돌려받는 H 는 54
H2SO4_22 = "O[S:40](=O)(=O)[O:43][H:22]"   # m08 3단계에서 산이 받아 간 H
# 구경하는 고리에도 번호를 주면 단계마다 같은 방향으로 그려진다
NO2PH = "[c:70]1[cH:71][cH:72][c:73]([N+](=O)[O-])[cH:74][cH:75]1"
BENZYL_CN = "[c:70]1[cH:71][cH:72][c:73](C#N)[cH:74][cH:75]1"                  # 4-시아노페닐 (r01)
O_NO2PH = "[c:70]1[cH:71][cH:72][cH:73][cH:74][c:75]1[N+:76](=[O:77])[O-:78]"
SALICYL = "[c:70]1[cH:71][cH:72][cH:73][cH:74][c:75]1[O:30][H:31]"
# 2-뷰톡사이드를 알코올과 같은 방향으로 놓는 자리
BU = {6: (-1.73, 0), 5: (-.87, -.5), 2: (0, 0), 7: (0, 1), 3: (.87, -.5)}
BU13 = {26: BU[6], 25: BU[5], 22: BU[2], 27: BU[7], 17: BU[3]}

mechanisms = [
    mech("T03-m01", "벤질 할로젠화물의 가수분해", "H₂O", cond="K₂CO₃, 100 ℃", reactions=["r01"], page="221",
         source="교재에 없음: 221쪽은 반응식만 싣는다. 단계는 일반 SN2 메커니즘이고, 염기는 그림의 K₂CO₃를 따랐다", steps=[
        step("물이 벤질 탄소를 뒤에서 공격", "SN2",
             [mol(f"[Cl:8][CH2:2]{BENZYL_CN}", "4-(클로로메틸)benzonitrile", {2: "e", 8: "lg"}, turn=(2, 8)),
              new("[H:4][O:3][H:9]", "H₂O (친핵체)", {3: "nu"})],
             [mol(f"[H:4][O+:3]([H:9])[CH2:2]{BENZYL_CN}", "양성자가 남은 벤질 알코올"), mol("[Cl-:8]", "Cl⁻", {8: "lg"})],
             [(3, 2), ((2, 8), 8)], say="물의 산소가 C–Cl 반대쪽에서 들어오고 Cl⁻가 결합 전자를 가지고 떠난다",
             why="벤질 탄소는 옆 고리의 π가 전이 상태의 전하를 나누어 가져 치환이 빠르다. 나이트릴은 멀리 있어 그대로다"),
        step("탄산 이온이 H⁺를 받음", "양성자 이동",
             [mol(f"[H:4][O+:3]([H:9])[CH2:2]{BENZYL_CN}", "양성자가 남은 벤질 알코올", {4: "h"}), new(CO3, "CO₃²⁻ (K₂CO₃)", {36: "nu"})],
             [mol(f"[H:9][O:3][CH2:2]{BENZYL_CN}", "4-(하이드록시메틸)benzonitrile"), mol(HCO3, "HCO₃⁻", {4: "h"})],
             [(36, 4), ((3, 4), 3)], say="양전하를 띤 산소에서 H⁺가 떨어져 알코올이 된다",
             pka="HCO₃⁻ 약 10.3. 양전하를 띤 O에 붙은 H는 이보다 훨씬 센 산이라 넘어간다")]),

    mech("T03-m02", "Williamson ether 합성: 알코올 쪽 (NaH)", "i) NaH  ii) PhCH₂Br", reactions=["r04", "r05"], page="221-222",
         source="교재에 없음: 교재는 두 토막을 글로만 적는다. 기질은 입체를 보려고 (S)-2-butanol로 정했다", steps=[
        step("NaH가 O–H의 H⁺를 떼어 냄", "양성자 이동",
             [mol(f"{S_BU}[O:3][H:4]", "(S)-2-butanol", {4: "h"}), new("[H-:11].[Na+:12]", "NaH (센 염기)", {11: "nu"})],
             [mol(f"{S_BU}[O-:3]", "알콕사이드", {3: "nu"}, BU), mol("[H:11][H:4]", "H₂ (기체)", {4: "h"}), mol("[Na+:12]", "Na⁺")],
             [(11, 4), ((3, 4), 3)], say="H⁻가 H⁺를 잡아 H₂가 되고 산소에는 음전하가 남는다",
             pka="알코올 약 16 · H₂ 약 35. 차이가 커서 완전히 넘어가고, 생긴 H₂는 기체로 빠져나가 되돌아오지 못한다",
             stereo="끊긴 것은 O–H뿐이라 C의 배열은 (S) 그대로다"),
        step("알콕사이드가 벤질 브로민화물을 공격", "SN2",
             [mol(f"{S_BU}[O-:3]", "알콕사이드", {3: "nu"}, BU), new("[Br:14][CH2:13]c1ccccc1", "benzyl bromide", {13: "e", 14: "lg"}, turn=(13, 14))],
             [mol(f"{S_BU}[O:3][CH2:13]c1ccccc1", "(S)-2-benzyloxybutane"), mol("[Br-:14]", "Br⁻", {14: "lg"})],
             [(3, 13), ((13, 14), 14)], say="산소가 벤질 CH₂를 뒤에서 공격하고 Br⁻가 떠난다", name="Williamson ether 합성",
             stereo="새 C–O는 벤질 CH₂에 생긴다. 2-butanol 쪽 C의 배열은 (S) 그대로다",
             why="가지가 많은 쪽을 알콕사이드로, 적은 쪽을 할로젠화물로 둔다. 벤질 CH₂는 비어 있고 떼어 갈 이웃 H가 없어 E2가 일어나지 않는다")]),

    mech("T03-m03", "페놀의 O-알킬화 (약염기)", "i) K₂CO₃  ii) n-BuBr", cond="100 ℃", reactions=["r07"], page="221",
         source="교재에 없음: 221쪽은 반응식만 싣는다. 단계는 일반 SN2 메커니즘이다", steps=[
        step("탄산 이온이 페놀의 H⁺를 받음", "양성자 이동",
             [mol(f"[H:4][O:3]{O_NO2PH}", "2-nitrophenol", {4: "h"}), new(CO3, "CO₃²⁻ (K₂CO₃)", {36: "nu"})],
             [mol(f"[O-:3]{O_NO2PH}", "phenoxide", {3: "nu"}), mol(HCO3, "HCO₃⁻", {4: "h"})],
             [(36, 4), ((3, 4), 3)], say="약염기가 페놀의 H⁺를 가져간다",
             pka="2-nitrophenol 약 7.2 · HCO₃⁻ 약 10.3. 알코올(약 16)과 달리 약염기로도 넘어가므로 NaH가 필요 없다",
             why="나이트로기가 음전하를 나누어 가져 보통 페놀(9.89)보다 센 산이다"),
        step("Phenoxide가 1-브로모뷰테인을 공격", "SN2",
             [mol(f"[O-:3]{O_NO2PH}", "phenoxide", {3: "nu"}), new("[CH3:15]CC[CH2:13][Br:14]", "1-bromobutane", {13: "e", 14: "lg"}, turn=(13, 14))],
             [mol(f"[CH3:15]CC[CH2:13][O:3]{O_NO2PH}", "butyl 2-nitrophenyl ether"), mol("[Br-:14]", "Br⁻", {14: "lg"})],
             [(3, 13), ((13, 14), 14)], say="산소가 일차 탄소를 뒤에서 공격한다",
             why="Phenoxide는 음전하가 고리로 퍼져 알콕사이드보다 약한 친핵체지만, 일차 탄소라면 넉넉히 공격한다. "
                 "공격하는 것은 고리의 탄소가 아니라 산소다")]),

    mech("T03-m04", "분자 안 고리 닫힘 (NaOH)", "NaOH", cond="H₂O", reactions=["r13"], page="222",
         source="교재에 없음: 222쪽은 반응식만 싣는다. 책의 출발물에는 입체 표시가 없어, 뒤쪽 공격이 되는 trans로 그렸다", steps=[
        step("HO⁻가 O–H의 H⁺를 받음", "양성자 이동",
             [mol("[H:4][O:3][C@@H:1]1CCCC[C@H:2]1[Cl:8]", "trans-2-chlorocyclohexanol", {4: "h"}), new("[O-:6][H:7]", "HO⁻ (NaOH)", {6: "nu"})],
             [mol("[O-:3][C@@H:1]1CCCC[C@H:2]1[Cl:8]", "알콕사이드", {3: "nu"}), mol("[H:4][O:6][H:7]", "H₂O", {4: "h"})],
             [(6, 4), ((3, 4), 3)], say="먼저 O–H의 H⁺가 빠져 친핵체가 된다",
             pka="알코올 약 16 · 물 14. 완전히 넘어가지는 않지만 생긴 알콕사이드가 곧바로 고리를 닫는다"),
        step("O⁻가 제 분자의 C–Cl 탄소를 뒤에서 공격", "분자 안 SN2",
             [mol("[O-:3][C@@H:1]1CCCC[C@H:2]1[Cl:8]", "알콕사이드", {2: "e", 3: "nu", 8: "lg"})],
             [mol("[O:3]1[C@@H:1]2CCCC[C@H:2]12", "cyclohexene oxide (메조)"), mol("[Cl-:8]", "Cl⁻", {8: "lg"})],
             [(3, 2), ((2, 8), 8)], say="산소가 이웃 탄소의 Cl 반대쪽으로 들어가 3원 고리가 닫힌다",
             stereo="Cl이 있던 탄소만 반전: (R)→(S). 알코올 쪽 탄소는 그대로여서 생성물은 메조다",
             why="뒤쪽에서 공격해야 하므로 O와 Cl은 고리의 반대쪽(trans)에 있어야 한다. 3원 고리는 무리가 크지만 "
                 "두 원자가 바로 이웃이라 만날 확률이 매우 높아 빨리 닫힌다")]),

    mech("T03-m05", "큰 고리 ether 만들기 (EtMgBr)", "EtMgBr", cond="THF", reactions=["r14"], page="222",
         source="교재에 없음: 222쪽은 반응식만 싣는다. EtMgBr이 염기로 일한다는 것은 본문에 있다", steps=[
        step("EtMgBr의 탄소가 H⁺를 가져감", "양성자 이동",
             [mol(r"C/C([CH2:2][Cl:8])=C\CC/C(C)=C/CCC#C[CH2:18][O:3][H:4]", "13원 고리가 될 알코올", {4: "h"}),
              new("[CH3:21][CH2:11][Mg:12][Br:13]", "EtMgBr (센 염기)", {11: "nu"})],
             [mol(r"C/C([CH2:2][Cl:8])=C\CC/C(C)=C/CCC#C[CH2:18][O-:3]", "알콕사이드", {3: "nu"}),
              mol("[CH3:21][CH2:11][H:4]", "에테인", {4: "h"}), mol("[Mg+:12][Br:13]", "BrMg⁺")],
             [((12, 11), 4), ((3, 4), 3)], say="C–Mg 결합 전자가 H⁺를 잡아 에테인이 되고 알콕사이드가 남는다",
             pka="알코올 약 16 · 에테인 약 50. Grignard 시약의 탄소는 친핵체이기 전에 아주 센 염기다",
             why="C–Cl을 공격하기 전에 더 센 산인 O–H부터 없앤다"),
        step("O⁻가 제 분자의 알릴 염화물을 공격", "분자 안 SN2",
             [mol(r"C/C([CH2:2][Cl:8])=C\CC/C(C)=C/CCC#C[CH2:18][O-:3]", "알콕사이드", {2: "e", 3: "nu", 8: "lg"})],
             [mol(r"C/C1=C\CCC#C[CH2:18][O:3][CH2:2]/C(C)=C/CC1", "13원 고리 ether"), mol("[Cl-:8]", "Cl⁻", {8: "lg"})],
             [(3, 2), ((2, 8), 8)], say="사슬 반대쪽 끝의 산소가 알릴 염화물의 CH₂를 공격해 13원 고리가 된다",
             stereo="이중결합 두 개의 배치는 그대로다",
             why="공격받는 자리가 알릴 CH₂라 빠르다. 큰 고리라 두 끝이 만나기 어려우므로 묽게 해서 분자끼리의 반응을 줄인다(교재에 없음)")]),

    mech("T03-m06", "할로젠화 벤젠과 KOt-Bu", "KOt-Bu", cond="DMSO, 125-130 ℃", reactions=["r15", "r16"], page="223",
         source="교재에 없음: 223쪽에는 메커니즘이 없다. 제거-첨가(벤자인)는 OpenStax 16.7과 Clayden의 설명을 따랐다. "
                "KNH₂ 반응에서 ¹⁴C 표지가 두 탄소에 반씩 나타난 것이 대칭 중간체의 근거다 "
                "(https://openstax.org/books/organic-chemistry/pages/16-7-benzyne). bromobenzene이 DMSO 속 KOt-Bu로도 이 길을 간다는 것은 "
                "Clayden에 있다(https://almerja.com/more.php?idm=266101). H⁺가 먼저 떨어지고 Br⁻가 나중에 떠나는 순서도 Clayden을 따랐다",
         also="1단계와 2단계(H⁺가 떨어지고 Br⁻가 떠나는 일)를 한 단계로 묶은 그림", steps=[
        step("t-부톡사이드가 Br 옆자리의 H⁺를 뗌", "양성자 이동",
             [mol("[Br:8][C:1]1=[C:2]([H:4])C=CC=C1", "bromobenzene", {4: "h"}),
              new("[CH3:21][C:20]([CH3:22])([CH3:23])[O-:6]", "t-BuO⁻ (센 염기)", {6: "nu"})],
             [mol("[Br:8][C:1]1=[C-:2]C=CC=C1", "아릴 음이온"),
              mol("[CH3:21][C:20]([CH3:22])([CH3:23])[O:6][H:4]", "t-BuOH", {4: "h"})],
             [(6, 4), ((2, 4), 2)], say="C–H 전자쌍이 탄소에 남아 음전하가 된다",
             pka="t-BuOH 약 17 · 벤젠의 H 약 43. 아주 조금만 넘어가므로 높은 온도와 DMSO가 필요하다",
             why="고리 뒤쪽이 막혀 SN2가 안 되므로 먼저 H⁺를 떼어 낸다. 전자를 당기는 Br 바로 옆의 H가 가장 잘 떨어진다"),
        step("Br⁻가 떠나며 벤자인이 생김", "제거 (벤자인 생성)",
             [mol("[Br:8][C:1]1=[C-:2]C=CC=C1", "아릴 음이온", {8: "lg"})],
             [mol("[C:1]1#[C:2]C=CC=C1", "벤자인 (benzyne)"), mol("[Br-:8]", "Br⁻", {8: "lg"})],
             [(2, (2, 1)), ((1, 8), 8)],
             say="탄소의 전자쌍이 두 탄소 사이로 들어가고 Br⁻가 결합 전자를 가지고 떠난다", name="벤자인",
             why="새로 생긴 세 번째 결합은 고리 평면 안에서 옆으로 겹친 약한 결합이라 친핵체의 공격을 받는다"),
        step("t-부톡사이드가 벤자인에 붙음", "친핵체 첨가",
             [mol("[C:1]1#[C:2]C=CC=C1", "벤자인", {1: "e"}),
              new("[CH3:31][C:30]([CH3:32])([CH3:33])[O-:36]", "t-BuO⁻ (두 번째 분자)", {36: "nu"})],
             [mol("[CH3:31][C:30]([CH3:32])([CH3:33])[O:36][C:1]1=[C-:2]C=CC=C1", "아릴 음이온", {36: "nu"})],
             [(36, 1), ((1, 2), 2)], say="산소가 약한 결합을 공격하고 전자쌍은 옆 탄소에 음전하로 남는다",
             why="벤자인은 두 탄소 어느 쪽에서도 공격받을 수 있다. 치환 자리가 섞이는 까닭이 여기에 있다"),
        step("아릴 음이온이 t-BuOH의 H⁺를 받음", "양성자 이동",
             [mol("[CH3:31][C:30]([CH3:32])([CH3:33])[O:36][C:1]1=[C-:2]C=CC=C1", "아릴 음이온", {2: "nu"}),
              mol("[CH3:21][C:20]([CH3:22])([CH3:23])[O:6][H:4]", "t-BuOH", {4: "h"})],
             [mol("[CH3:31][C:30]([CH3:32])([CH3:33])[O:36][C:1]1=[C:2]([H:4])C=CC=C1", "t-butyl phenyl ether", {4: "h"}),
              mol("[CH3:21][C:20]([CH3:22])([CH3:23])[O-:6]", "t-BuO⁻", {6: "nu"})],
             [(2, 4), ((6, 4), 6)], say="1단계에서 생긴 t-BuOH가 H⁺를 돌려준다. 염기는 되살아난다",
             pka="t-BuOH 약 17 · 아릴 음이온의 짝산(벤젠) 약 43. 완전히 넘어간다")]),

    mech("T03-m07", "산을 넣어 알코올 둘을 잇기", "HOCH₂CH₂Cl, H₂SO₄", cond="벤젠", reactions=["r17"], page="223",
         source="교재에 없음: 책 그림은 물이 떠나는 일과 산소가 들어오는 일을 화살표 하나로 그린다. 여기서는 벤즈하이드릴 "
                "양이온을 거치는 길로 나눠 그렸다. 이 양이온 중간체는 제안일 뿐 확정된 것이 아니다 "
                "(https://pubs.rsc.org/en/content/articlepdf/2024/ra/d4ra04712e)",
         also="책처럼 물이 떠나는 일과 산소가 들어오는 일을 한 단계로 묶은 그림", steps=[
        step("알코올의 산소가 H⁺를 받음", "양성자 이동",
             [mol("[H:4][O:3][CH:2]([c:70]1ccccc1)[c:80]1ccccc1", "diphenylmethanol", {3: "nu"}), new(H2SO4, "H₂SO₄", {5: "h"})],
             [mol("[H:4][O+:3]([H:5])[CH:2]([c:70]1ccccc1)[c:80]1ccccc1", "ROH₂⁺", {5: "h"}), mol(HSO4, "HSO₄⁻")],
             [(3, 5), ((5, 43), 43)], say="산소가 H⁺를 받아 떠날 조각이 HO⁻에서 물로 바뀐다",
             pka="H₂SO₄ 약 −3 · ROH₂⁺ 약 −2"),
        step("물이 떠남", "C–O 이온화",
             [mol("[H:4][O+:3]([H:5])[CH:2]([c:70]1ccccc1)[c:80]1ccccc1", "ROH₂⁺", {3: "lg"})],
             [mol("[CH+:2]([c:70]1ccccc1)[c:80]1ccccc1", "벤즈하이드릴 양이온", {2: "e"}), mol("[H:4][O:3][H:5]", "H₂O", {3: "lg"})],
             [((2, 3), 3)], say="C–O 결합 전자를 산소가 가지고 떠난다",
             why="벤젠 고리 둘이 양전하를 나누어 가져 이 양이온은 꽤 안정하다. 2-chloroethanol 쪽은 그러지 못해 "
                 "양쪽이 섞이지 않고 한 가지 ether가 주로 나온다"),
        step("2-클로로에탄올의 산소가 양이온에 붙음", "친핵체 결합",
             [mol("[CH+:2]([c:70]1ccccc1)[c:80]1ccccc1", "벤즈하이드릴 양이온", {2: "e"}),
              new("[Cl:50][CH2:51][CH2:52][O:53][H:54]", "2-chloroethanol (친핵체)", {53: "nu"})],
             [mol("[Cl:50][CH2:51][CH2:52][O+:53]([H:54])[CH:2]([c:70]1ccccc1)[c:80]1ccccc1", "옥소늄 중간체")],
             [(53, 2)], say="중성인 알코올의 산소가 빈 자리로 들어간다",
             why="산 속에서는 알콕사이드가 남아 있지 못한다. 친핵체는 중성 ROH다. C–Cl은 멀리 있어 그대로다"),
        step("HSO₄⁻가 H⁺를 받음", "양성자 이동",
             [mol("[Cl:50][CH2:51][CH2:52][O+:53]([H:54])[CH:2]([c:70]1ccccc1)[c:80]1ccccc1", "옥소늄 중간체", {54: "h"}), mol(HSO4, "HSO₄⁻", {43: "nu"})],
             [mol("[Cl:50][CH2:51][CH2:52][O:53][CH:2]([c:70]1ccccc1)[c:80]1ccccc1", "benzhydryl 2-chloroethyl ether"), mol(H2SO4_54, "H₂SO₄", {54: "h"})],
             [(43, 54), ((53, 54), 53)], say="H⁺가 빠져 ether가 완성되고 산이 되살아난다. 산은 촉매다",
             pka="양성자가 붙은 ether 약 −3.5 · H₂SO₄ 약 −3. 비슷해서 H⁺가 쉽게 오간다")]),

    mech("T03-m08", "Fischer 에스터 합성", "CH₃OH, H₂SO₄", cond="환류", reactions=["r19"], page="223-224",
         source="교재에 없음: 224쪽은 반응식만 싣는다. 첨가-제거 여섯 단계는 일반 메커니즘이다 "
                "(https://openstax.org/books/organic-chemistry/pages/21-3-reactions-of-carboxylic-acids)", steps=[
        step("C=O의 산소가 H⁺를 받음", "양성자 이동",
             [mol(f"[H:4][O:3][C:2](=[O:1]){SALICYL}", "salicylic acid", {1: "nu"}), new(H2SO4, "H₂SO₄ (촉매)", {5: "h"})],
             [mol(f"[H:4][O:3][C:2](=[O+:1][H:5]){SALICYL}", "양성자화된 산", {5: "h"}), mol(HSO4, "HSO₄⁻")],
             [(1, 5), ((5, 43), 43)], say="카보닐 산소가 H⁺를 받는다",
             why="그냥 두면 옆 OH가 전자를 밀어 주어 카보닐 탄소의 δ+가 약하다. H⁺가 붙으면 탄소가 전자를 훨씬 강하게 당긴다"),
        step("메탄올의 산소가 카보닐 탄소를 공격", "카보닐 첨가",
             [mol(f"[H:4][O:3][C:2](=[O+:1][H:5]){SALICYL}", "양성자화된 산", {2: "e"}), new("[CH3:20][O:21][H:22]", "CH₃OH (친핵체)", {21: "nu"})],
             [mol(f"[H:4][O:3][C:2]([O:1][H:5])([O+:21]([H:22])[CH3:20]){SALICYL}", "사면체 중간체 (양성자 남음)")],
             [(21, 2), ((1, 2), 1)], say="알코올의 산소가 탄소에 붙고 C=O 전자쌍은 산소로 올라간다. 탄소는 sp³가 된다"),
        step("HSO₄⁻가 H⁺를 받음", "양성자 이동",
             [mol(f"[H:4][O:3][C:2]([O:1][H:5])([O+:21]([H:22])[CH3:20]){SALICYL}", "사면체 중간체 (양성자 남음)", {22: "h"}), mol(HSO4, "HSO₄⁻", {43: "nu"})],
             [mol(f"[H:4][O:3][C:2]([O:1][H:5])([O:21][CH3:20]){SALICYL}", "중성 사면체 중간체"), mol(H2SO4_22, "H₂SO₄", {22: "h"})],
             [(43, 22), ((21, 22), 21)], say="새로 붙은 산소에서 H⁺가 빠진다"),
        step("떠날 OH가 H⁺를 받음", "양성자 이동",
             [mol(f"[H:4][O:3][C:2]([O:1][H:5])([O:21][CH3:20]){SALICYL}", "중성 사면체 중간체", {3: "nu"}), mol(H2SO4_22, "H₂SO₄", {22: "h"})],
             [mol(f"[H:4][O+:3]([H:22])[C:2]([O:1][H:5])([O:21][CH3:20]){SALICYL}", "떠날 준비가 된 중간체", {22: "h"}), mol(HSO4, "HSO₄⁻")],
             [(3, 22), ((22, 43), 43)], say="원래 있던 OH가 H⁺를 받아 물이 된다. 어느 산소가 떠나는지가 여기서 정해진다",
             why="HO⁻는 떠날 수 없지만 물은 떠날 수 있다"),
        step("물이 떠남", "제거 (카보닐 되생김)",
             [mol(f"[H:4][O+:3]([H:22])[C:2]([O:1][H:5])([O:21][CH3:20]){SALICYL}", "떠날 준비가 된 중간체", {3: "lg"})],
             [mol(f"[H:5][O+:1]=[C:2]([O:21][CH3:20]){SALICYL}", "양성자화된 에스터"), mol("[H:4][O:3][H:22]", "H₂O", {3: "lg"})],
             [(1, (1, 2)), ((2, 3), 3)], say="산소가 전자쌍을 밀어 C=O를 되살리고 물이 떠난다"),
        step("HSO₄⁻가 H⁺를 받아 에스터가 완성됨", "양성자 이동",
             [mol(f"[H:5][O+:1]=[C:2]([O:21][CH3:20]){SALICYL}", "양성자화된 에스터", {5: "h"}), mol(HSO4, "HSO₄⁻", {43: "nu"})],
             [mol(f"[O:1]=[C:2]([O:21][CH3:20]){SALICYL}", "methyl salicylate"), mol(H2SO4, "H₂SO₄ (되살아남)", {5: "h"})],
             [(43, 5), ((1, 5), 1)], say="H⁺가 빠져 에스터가 되고 산 촉매가 되살아난다",
             why="모든 단계가 되돌아갈 수 있다. 알코올을 많이 넣거나 물을 없애야 에스터 쪽으로 간다")]),

    mech("T03-m09", "Diazomethane으로 메틸 에스터 만들기", "CH₂N₂", cond="DME", reactions=["r22", "r24"], page="224-225",
         source="교재 224쪽 그림이 이온쌍과 N₂ 이탈을 그린다. 여기서는 두 단계로 나눴다", steps=[
        step("산의 H⁺가 diazomethane의 탄소로 옮겨 감", "양성자 이동",
             [mol(f"[H:4][O:3][C:2](=[O:1]){NO2PH}", "p-nitrobenzoic acid", {4: "h"}),
              new("[H][C-:11]([H])[N+:12]#[N:13]", "diazomethane (CH₂N₂)", {11: "nu"})],
             [mol(f"[O-:3][C:2](=[O:1]){NO2PH}", "carboxylate", {3: "nu"}),
              mol("[H][C:11]([H])([H:4])[N+:12]#[N:13]", "methyldiazonium 이온", {4: "h"})],
             [(11, 4), ((3, 4), 3)], say="음전하를 나누어 가진 탄소가 염기로 일해 H⁺를 받는다",
             pka="카복실산 약 5. 페놀(약 10)까지는 되지만 알코올(약 15)은 센산이 따로 있어야 한다",
             why="두 조각이 이온쌍으로 나란히 있게 되어 다음 단계가 매우 빠르다"),
        step("Carboxylate가 메틸 탄소를 공격", "SN2",
             [mol(f"[O-:3][C:2](=[O:1]){NO2PH}", "carboxylate", {3: "nu"}),
              mol("[H][C:11]([H])([H:4])[N+:12]#[N:13]", "methyldiazonium 이온", {11: "e", 12: "lg"})],
             [mol(f"[H:4][C:11]([H])([H])[O:3][C:2](=[O:1]){NO2PH}", "methyl p-nitrobenzoate"), mol("[N:12]#[N:13]", "N₂ (기체)", {12: "lg"})],
             [(3, 11), ((11, 12), 12)], say="약한 친핵체인 carboxylate가 메틸 탄소를 공격하고 N₂가 떠난다",
             why="N₂는 매우 안정한 기체라 이보다 나은 이탈기가 없다. 그래서 약한 친핵체로도 깨끗하게 된다")]),

    mech("T03-m10", "Diazomethane으로 알코올을 메틸화 (HBF₄ 필요)", "CH₂N₂, HBF₄", cond="CH₂Cl₂, 0 ℃", start="(S)-2-butanol (친핵체)", reactions=["r27"], page="225",
         source="교재에 없음: 225쪽은 반응식과 '센산이 있어야 한다'는 본문뿐이다. 기질은 입체를 보려고 (S)-2-butanol로 "
                "정했다(책의 예는 스테로이드 3β-알코올). HBF₄는 흔히 파는 에테르 용액으로 보고 H⁺가 에테르의 O에 붙은 꼴로 그렸다", steps=[
        step("센산이 diazomethane에 H⁺를 줌", "양성자 이동",
             [new("[H:4][O+:60]([CH2:61][CH3:62])[CH2:63][CH3:64]", "Et₂OH⁺ (HBF₄의 H⁺)", {4: "h"}),
              new("[H][C-:11]([H])[N+:12]#[N:13]", "diazomethane", {11: "nu"})],
             [mol("[H][C:11]([H])([H:4])[N+:12]#[N:13]", "methyldiazonium 이온", {4: "h"}),
              mol("[O:60]([CH2:61][CH3:62])[CH2:63][CH3:64]", "Et₂O")],
             [(11, 4), ((4, 60), 60)], say="알코올은 H⁺를 내줄 만큼 센 산이 아니므로 산을 따로 넣는다",
             pka="알코올 약 16. 카복실산(약 5)이나 페놀(약 10)과 달리 스스로는 CH₂N₂에 H⁺를 주지 못한다"),
        step("알코올의 산소가 메틸 탄소를 공격", "SN2",
             [new(f"{S_BU}[O:3][H:9]", "(S)-2-butanol (친핵체)", {3: "nu"}),
              mol("[H][C:11]([H])([H:4])[N+:12]#[N:13]", "methyldiazonium 이온", {11: "e", 12: "lg"})],
             [mol(f"{S_BU}[O+:3]([H:9])[C:11]([H])([H])[H:4]", "양성자가 남은 ether"), mol("[N:12]#[N:13]", "N₂ (기체)", {12: "lg"})],
             [(3, 11), ((11, 12), 12)], say="중성 알코올의 산소가 메틸 탄소를 공격한다",
             stereo="끊기는 것은 C–N이고 알코올의 C–O는 그대로라 배열이 지켜진다"),
        step("에테르가 H⁺를 받음", "양성자 이동",
             [mol(f"{S_BU}[O+:3]([H:9])[C:11]([H])([H])[H:4]", "양성자가 남은 ether", {9: "h"}),
              mol("[O:60]([CH2:61][CH3:62])[CH2:63][CH3:64]", "Et₂O", {60: "nu"})],
             [mol(f"{S_BU}[O:3][C:11]([H])([H])[H:4]", "(S)-2-methoxybutane"),
              mol("[H:9][O+:60]([CH2:61][CH3:62])[CH2:63][CH3:64]", "Et₂OH⁺ (되살아남)", {9: "h"})],
             [(60, 9), ((3, 9), 3)], say="H⁺가 빠져 메틸 ether가 되고 산이 되살아난다",
             pka="양성자가 붙은 두 ether 모두 약 −3.5. 비슷해서 쉽게 오간다",
             why="짝음이온 BF₄⁻는 친핵성도 염기성도 거의 없어 그림에 넣지 않았다",
             stereo="C의 결합이 하나도 끊기지 않아 배열은 (S) 그대로다")]),

    mech("T03-m11", "Mitsunobu 반응으로 에스터 만들기", "PhCOOH, PPh₃, DEAD", start="(S)-2-butanol",
         reactions=["r28", "r31"], page="225-226",
         source="교재에 없음: 225-226쪽은 반응식만 싣는다. 기질은 226쪽의 (S)-2-butanol, 산은 225쪽의 벤조산으로 했다. "
                "산이 먼저 H⁺를 내주는 순서는 https://en.wikipedia.org/wiki/Mitsunobu_reaction 를 따랐다. "
                "테마 2의 CH₃I 조건에는 산이 없어 알코올이 H⁺를 내준다",
         also="알코올의 O가 P를 먼저 공격하고 나서 H⁺를 잃는 그림", steps=[
        step("인이 DEAD의 질소를 공격", "N=N에 첨가",
             [new(f"[P:10]{PH3}", "PPh₃", {10: "nu"}), new("CCOC(=O)[N:11]=[N:12]C(=O)OCC", "DEAD", {11: "e"})],
             [mol(f"CCOC(=O)[N:11]([P+:10]{PH3})[N-:12]C(=O)OCC", "P⁺–N–N⁻ 중간체")],
             [(10, 11), ((11, 12), 12)], say="P가 N에 붙고 N=N 전자쌍 하나가 다른 N으로 간다",
             why="생긴 음전하를 옆의 C=O가 나누어 가진다"),
        step("N⁻가 벤조산의 H⁺를 가져감", "양성자 이동",
             [new("[H:18][O:17][C:16](=[O:19])c1ccccc1", "벤조산", {18: "h"}),
              mol(f"CCOC(=O)[N:11]([P+:10]{PH3})[N-:12]C(=O)OCC", "P⁺–N–N⁻ 중간체", {12: "nu"})],
             [mol("[O-:17][C:16](=[O:19])c1ccccc1", "benzoate", {17: "nu"}),
              mol(f"CCOC(=O)[N:11]([P+:10]{PH3})[N:12]([H:18])C(=O)OCC", "P⁺–N–NH 중간체", {18: "h"})],
             [(12, 18), ((17, 18), 17)], say="N⁻가 염기로 일해 산의 H⁺를 받고, 친핵체가 될 benzoate가 생긴다",
             pka="벤조산 4.2 · 알코올 약 16. 더 센 산이 먼저 H⁺를 내준다",
             why="산의 pKa가 너무 크면 이 단계가 막혀 반응이 잘 되지 않는다"),
        step("Benzoate가 알코올의 H⁺를 받음", "양성자 이동",
             [new(f"{S_BU}[O:3][H:4]", "(S)-2-butanol", {4: "h"}), mol("[O-:17][C:16](=[O:19])c1ccccc1", "benzoate", {17: "nu"})],
             [mol(f"{S_BU}[O-:3]", "알콕사이드", {3: "nu"}, BU), mol("[H:4][O:17][C:16](=[O:19])c1ccccc1", "벤조산", {4: "h"})],
             [(17, 4), ((3, 4), 3)], say="알코올의 산소가 인을 공격할 수 있게 된다",
             pka="벤조산 4.2 · 알코올 약 16. 아주 조금만 넘어가지만, 생긴 알콕사이드를 P⁺가 곧바로 붙잡아 앞으로 간다",
             stereo="O–H만 끊겨 배열은 (S) 그대로다"),
        step("O⁻가 인을 공격", "인에서의 치환",
             [mol(f"{S_BU}[O-:3]", "알콕사이드", {3: "nu"}, BU),
              mol(f"CCOC(=O)[N:11]([P+:10]{PH3})[N:12]([H:18])C(=O)OCC", "P⁺–N–NH 중간체", {10: "e", 11: "lg"})],
             [mol(f"{S_BU}[O:3][P+:10]{PH3}", "RO–P⁺Ph₃"),
              mol("CCOC(=O)[N-:11][N:12]([H:18])C(=O)OCC", "질소 음이온", {11: "lg"})],
             [(3, 10), ((10, 11), 11)], say="O–P 결합이 생기고 P–N이 끊긴다. 여기서도 C–O는 그대로다",
             stereo="아직 C의 결합은 끊기지 않아 (S) 그대로다"),
        step("질소 음이온이 벤조산의 H⁺를 가져감", "양성자 이동",
             [mol("CCOC(=O)[N-:11][N:12]([H:18])C(=O)OCC", "질소 음이온", {11: "nu"}),
              mol("[H:4][O:17][C:16](=[O:19])c1ccccc1", "벤조산", {4: "h"})],
             [mol("CCOC(=O)[N:11]([H:4])[N:12]([H:18])C(=O)OCC", "DEAD가 H 두 개를 받은 것", {4: "h"}),
              mol("[O-:17][C:16](=[O:19])c1ccccc1", "benzoate", {17: "nu"})],
             [(11, 4), ((17, 4), 17)], say="benzoate가 다시 생겨 친핵체로 쓰인다",
             pka="벤조산 4.2. 질소에 붙은 H는 이보다 훨씬 약한 산이라 넘어간다"),
        step("Benzoate가 C를 뒤에서 공격", "SN2",
             [mol("[O-:17][C:16](=[O:19])c1ccccc1", "benzoate", {17: "nu"}),
              mol(f"{S_BU}[O:3][P+:10]{PH3}", "RO–P⁺Ph₃", {2: "e"}, turn=(2, 3))],
             [mol(f"{R_BU}[O:17][C:16](=[O:19])c1ccccc1", "(R)-2-butyl benzoate", {17: "nu"}, turn=(17, 2)),
              mol(f"[O:3]=[P:10]{PH3}", "Ph₃P=O")],
             [(17, 2), ((2, 3), (3, 10))], say="benzoate가 뒤에서 들어오고 C–O 전자는 P=O가 된다", name="Mitsunobu 반응",
             stereo="(S)→(R) 반전",
             why="강한 P=O 결합이 생기고 중성인 Ph₃P=O가 떠난다. 산을 p-TsOH로 바꾸면 TsO⁻가 같은 자리로 들어와 (R)-tosylate가 된다(226쪽)")]),

    mech("T03-m12", "Carboxylate를 할로젠화 알킬로 알킬화 (CsF)", "1-bromobutane, CsF", cond="DMF", reactions=["r32"], page="226",
         source="교재에 없음: 226쪽은 조건만 글로 적는다. 기질은 막힌 산의 보기로 pivalic acid와 1-bromobutane을 골랐고, "
                "F⁻가 염기로 일한다는 것도 보탠 것이다", steps=[
        step("F⁻가 카복실산의 H⁺를 받음", "양성자 이동",
             [mol("[H:4][O:3][C:2](=[O:1])C(C)(C)C", "pivalic acid (막힌 산)", {4: "h"}), new("[F-:6]", "F⁻ (CsF)", {6: "nu"})],
             [mol("[O-:3][C:2](=[O:1])C(C)(C)C", "carboxylate", {3: "nu"}), mol("[H:4][F:6]", "HF", {4: "h"})],
             [(6, 4), ((3, 4), 3)], say="F⁻가 염기로 일해 carboxylate를 만든다",
             pka="물에서 잰 값은 카복실산 약 5 · HF 3.2라 F⁻가 약한 염기로 보인다. DMF는 F⁻를 물처럼 감싸 주지 못해 F⁻가 훨씬 센 염기가 된다"),
        step("Carboxylate가 일차 탄소를 공격", "SN2",
             [mol("[O-:3][C:2](=[O:1])C(C)(C)C", "carboxylate", {3: "nu"}), new("[CH3:15]CC[CH2:13][Br:14]", "1-bromobutane", {13: "e", 14: "lg"}, turn=(13, 14))],
             [mol("[CH3:15]CC[CH2:13][O:3][C:2](=[O:1])C(C)(C)C", "butyl pivalate"), mol("[Br-:14]", "Br⁻", {14: "lg"})],
             [(3, 13), ((13, 14), 14)], say="carboxylate의 산소가 C–Br의 탄소를 공격한다",
             why="Carboxylate는 약한 친핵체라 DMF 같은 극성 비양성자성 용매와 Cs⁺가 필요하다. Cs⁺는 이온쌍을 잘 만들지 "
                 "않아 음이온이 자유롭다. 공격하는 쪽이 산소라 산이 아무리 막혀 있어도 방해가 적다")]),

    mech("T03-m13", "에스터 가수분해 (NaOH)", "NaOH", cond="H₂O", reactions=["r30"], page="225",
         source="교재에 없음: 225쪽 본문은 가수분해한다고만 적는다. 아실 C–O가 끊긴다는 것은 "
                "https://openstax.org/books/organic-chemistry/pages/21-6-chemistry-of-esters 를 따랐다. "
                "기질은 Mitsunobu 생성물에 이어 (R)-2-butyl benzoate로 했다", steps=[
        step("HO⁻가 카보닐 탄소를 공격", "카보닐 첨가",
             [mol("[CH3:26][CH2:25][C@@H:22]([CH3:27])[O:17][C:2](=[O:1])c1ccccc1", "(R)-2-butyl benzoate", {2: "e"}),
              new("[O-:6][H:7]", "HO⁻ (NaOH)", {6: "nu"})],
             [mol("[CH3:26][CH2:25][C@@H:22]([CH3:27])[O:17][C:2]([O-:1])([O:6][H:7])c1ccccc1", "사면체 중간체")],
             [(6, 2), ((1, 2), 1)], say="HO⁻가 카보닐 탄소에 붙고 C=O 전자쌍은 산소로 올라간다",
             stereo="알킬 쪽 C의 결합은 건드리지 않는다"),
        step("C=O가 되살아나며 알콕사이드가 떠남", "제거",
             [mol("[CH3:26][CH2:25][C@@H:22]([CH3:27])[O:17][C:2]([O-:1])([O:6][H:7])c1ccccc1", "사면체 중간체", {1: "nu", 17: "lg"})],
             [mol("[O:1]=[C:2]([O:6][H:7])c1ccccc1", "benzoic acid"),
              mol("[CH3:26][CH2:25][C@@H:22]([CH3:27])[O-:17]", "알콕사이드", {17: "lg"}, BU13)],
             [(1, (1, 2)), ((2, 17), 17)], say="산소가 전자쌍을 밀어 C=O를 되살리고 알콕사이드가 떠난다",
             stereo="끊긴 것은 아실 C–O다. 알킬 탄소의 배열은 (R) 그대로다",
             why="끊기는 자리가 알킬 C–O가 아니라 아실 C–O이므로, Mitsunobu로 한 번 뒤집은 배열이 그대로 남는다"),
        step("알콕사이드가 산의 H⁺를 가져감", "양성자 이동",
             [mol("[CH3:26][CH2:25][C@@H:22]([CH3:27])[O-:17]", "알콕사이드", {17: "nu"}, BU13),
              mol("[O:1]=[C:2]([O:6][H:7])c1ccccc1", "benzoic acid", {7: "h"})],
             [mol("[CH3:26][CH2:25][C@@H:22]([CH3:27])[O:17][H:7]", "(R)-2-butanol", {7: "h"}),
              mol("[O:1]=[C:2]([O-:6])c1ccccc1", "benzoate")],
             [(17, 7), ((6, 7), 6)], say="알코올이 나오고 산은 carboxylate가 된다",
             pka="카복실산 약 5 · 알코올 약 16. 완전히 넘어가므로 가수분해는 되돌아가지 않는다",
             stereo="(R)-2-butanol이 남는다. 처음 (S)-알코올에서 한 번만 뒤집힌 셈이다")]),
]

# Fischer: 단계가 바뀌어도 산소 셋이 자리를 바꾸지 않게 원자마다 자리를 정한다 (오른쪽 O1, 왼쪽 떠날 O3, 위로 들어오는 O21)
RING = {2: (0, 0), 70: (0, -1), 71: (-.87, -1.5), 72: (-.87, -2.5), 73: (0, -3), 74: (.87, -2.5), 75: (.87, -1.5), 30: (1.73, -1), 31: (2.6, -1.5)}
ACID = RING | {1: (.87, .5), 5: (.87, 1.5), 3: (-.87, .5), 4: (-1.73, 0)}
TETRA = RING | {1: (1, .2), 5: (1.9, .6), 3: (-1, .2), 4: (-1.9, .6), 21: (0, 1), 20: (-.87, 1.5)}
ESTER = RING | {1: (.87, .5), 5: (.87, 1.5), 21: (-.87, .5), 20: (-1.73, 0)}
for s in next(m for m in mechanisms if m["id"] == "T03-m08")["steps"]:
    for d in s["left"] + s["right"]:
        ns = set(map(int, re.findall(r":(\d+)\]", d["smi"])))
        if 70 in ns:
            at = TETRA | {22: (.87, 1.5) if "[O+:21]" in d["smi"] else (-1.6, -.6)} if {3, 21} <= ns else ACID if 3 in ns else ESTER
            d["turn"] = {n: at[n] for n in ns}

concepts, facts = [], []

# ── 지도 ── 확인 안 된 r12(6원 고리)는 넣지 않는다
OH, ETH, ARE, ACID_, EST, OHS = "알코올", "Ether", "Aryl ether", "카복실산", "에스터", "알코올 (입체중심)"
cells = [
    cell("할로젠화 알킬", OH, "가수분해", "H₂O, K₂CO₃ (100 ℃)", ["r01"], "벤질 할로젠화물에서 잘된다"),
    cell("할로젠화 알킬", OH, "가수분해", "H₂O, CuSO₄", ["r02", "r03"], "지방족과 알릴 브로민화물에서 정량적"),
    cell("벤질 ether", OH, "수소화", "H₂, 촉매", ["r09"], "쉽게 끊어져 벤질기를 OH의 보호기로 쓴다"),
    cell(EST, OH, "에스터 가수분해", "H₂O와 산 또는 염기 (시약은 교재에 없음)", ["r30"], "아실 C–O가 끊겨 알코올 탄소의 배열은 그대로 (교재에 없음)"),
    cell(OH, ETH, "Williamson", "NaH, 이어서 R¹X (X = I, Br, Cl, 설폰산 에스터)", ["r04", "r05", "r08"],
         "R¹ 탄소에서 SN2. 알코올 쪽 배열은 그대로 (교재에 없음)"),
    cell(OH, ETH, "Diazomethane", "CH₂N₂, HBF₄ 또는 BF₃–Et₂O", ["r27"], "메틸 ether만. 산이 있어야 한다. 알코올 쪽 배열은 그대로"),
    cell(OH, ETH, "산 촉매 탈수", "다른 알코올, H₂SO₄", ["r17"], "물이 이탈기. 책의 예는 벤젠 고리 둘이 붙은 알코올"),
    cell("페놀", ARE, "Williamson", "약염기 (K₂CO₃ 등) 또는 NaOH, R¹X 또는 (CH₃)₂SO₄", ["r06", "r07"], "페놀은 더 센산이라 NaH까지 필요 없다"),
    cell("페놀", ARE, "Diazomethane", "CH₂N₂ (반응 용기 안에서 만든다)", ["r26"], "메틸 ether만. 산을 넣지 않아도 된다"),
    cell("할로젠화 벤젠", ARE, "벤자인", "R¹OH, KOt-Bu, DMSO (125-130 ℃)", ["r15", "r16"],
         "SN2가 아니라 제거-첨가 (교재에 없음)"),
    cell("OH와 이탈기가 한 분자에", "고리 ether", "분자 안 Williamson", "염기 (이탈기는 OTs)", ["r10", "r11"], "고리 크기에 따라 수율이 크게 다르다"),
    cell("OH와 이탈기가 한 분자에", "고리 ether", "분자 안 Williamson", "NaOH, H₂O (이웃 탄소의 Cl)", ["r13"],
         "에폭사이드. O와 Cl이 trans여야 한다 (교재에 없음)"),
    cell("OH와 이탈기가 한 분자에", "고리 ether", "분자 안 Williamson", "EtMgBr, THF (알릴 자리의 Cl)", ["r14"],
         "13원 고리. Grignard 시약이 염기로 일한다"),
    cell(ACID_, EST, "Fischer", "R¹OH, 산 촉매 (H₂SO₄, HCl, p-TsOH)", ["r18", "r19", "r20"], "평형 반응. 산에 약한 작용기가 있으면 맞지 않다"),
    cell(ACID_, EST, "Diazomethane", "CH₂N₂", ["r22", "r24", "r25"], "메틸 에스터만. 빠르고 깨끗하다. 독성과 폭발 위험"),
    cell(ACID_, EST, "Diazomethane", "(CH₃)₃SiCHN₂", ["r23"], "메틸 에스터만. CH₂N₂를 대신한다. 독성은 크다 (교재에 없음)"),
    cell(ACID_, EST, "Carboxylate 알킬화", "R¹X, CsF, DMF 또는 acetone", ["r32"], "막힌 카복실산에도 된다. 대량합성에 쓸 수 있다"),
    cell("고리 산 무수물", "메틸 에스터 둘", "Fischer", "CH₃OH, ArSO₃H", ["r21"], "고리가 열리고, 남은 COOH도 에스터가 된다 (순서는 교재에 없음)"),
    cell(OHS, "배열이 뒤집힌 에스터", "Mitsunobu", "R²COOH, PPh₃, DEAD", ["r28", "r29"], "반전. 이어서 가수분해하면 뒤집힌 알코올"),
    cell(OHS, "배열이 뒤집힌 설폰산 에스터", "Mitsunobu", "p-TsOH, PPh₃, DEAD", ["r31"], "반전. R²가 4-methylphenyl인 tosylate. TsCl, pyridine으로 만들면 유지 (교재에 없음)"),
]
FLIP = {2: (0, 0), 1: (-.87, .5), 3: (-.87, -.5), 4: (.87, .5), 5: (.5, -.87)}   # 반전이 쐐기 하나로 보이게 세 그림의 자리를 맞춘다
nodes = {"할로젠화 알킬": "*Br", OH: "*O", "벤질 ether": "*OCc1ccccc1", EST: "*C(=O)O[1*]", ETH: "*O[1*]",
         "페놀": "Oc1ccccc1", ARE: "[1*]Oc1ccccc1", "할로젠화 벤젠": "Brc1ccccc1",
         "OH와 이탈기가 한 분자에": "OCCCCOS([1*])(=O)=O", "고리 ether": "C1CCOC1", ACID_: "*C(=O)O",
         "고리 산 무수물": "O=C1CCC(=O)O1", "메틸 에스터 둘": "COC(=O)CCC(=O)OC",
         OHS: mol("[*:1][C@:2]([H:5])([1*:3])[OH:4]", turn=FLIP),
         "배열이 뒤집힌 에스터": mol("[*:1][C@@:2]([H:5])([1*:3])[O:4][C:6]([2*:7])=[O:8]", turn=FLIP | {6: (1.73, 0), 7: (2.6, .5), 8: (1.73, -1)}),
         "배열이 뒤집힌 설폰산 에스터": mol("[*:1][C@@:2]([H:5])([1*:3])[O:4][S:6]([2*:7])(=[O:8])=[O:9]",
                                 turn=FLIP | {6: (1.87, .5), 7: (2.87, .5), 8: (1.87, 1.5), 9: (1.87, -.5)})}

# ── 비교표 ── 원리 글의 표(염기 고르기, 에스터의 새 결합, CH₂N₂의 상대)와 겹치지 않게 고르는 기준끼리 견준다
NB = "`교재에 없음`"
compare = [
    table("비교: ether 만드는 방법", ["방법", "산소를 내는 쪽", "탄소를 내는 쪽", "조건", "살필 점"], [
        ["Williamson, 알코올", "alkoxide", "R¹X", "NaH", f"R¹이 이차나 삼차이면 제거가 앞섬 ({NB})"],
        ["Williamson, 페놀", "phenoxide", "R¹X, (CH₃)₂SO₄", "K₂CO₃, Na₂CO₃ 등", f"고리에 붙은 할로젠은 이 조건에서 R¹X 노릇을 못 함 ({NB})"],
        ["Diazomethane", "페놀, 알코올", "CH₂N₂가 H⁺를 받은 CH₃N₂⁺", "페놀은 그대로, 알코올은 HBF₄나 BF₃–Et₂O", "메틸 ether만. 독성과 폭발 위험"],
        ["산 촉매 탈수", "중성인 알코올", "양성자화된 다른 알코올", "H₂SO₄", f"양전하를 잘 견디는 탄소라야 한 가지 ether가 주로 나옴 ({NB})"],
        ["할로젠화 벤젠 + KOt-Bu", "t-BuO⁻, PhO⁻", f"벤자인 ({NB})", "DMSO, 125-130 ℃", "센 염기와 높은 온도"],
    ]),
    table("비교: 에스터 만드는 방법 고르기", ["방법", "만들 수 있는 에스터", "센산", "이럴 때 고름", "살필 점"], [
        ["Fischer", "알코올에 따라 여러 가지", "씀", "산에 안정하고 알코올이 흔할 때", "평형이라 알코올을 많이 넣거나 물을 없앰 (" + NB + ")"],
        ["CH₂N₂", "메틸 에스터만", "안 씀", "적은 양을 빠르고 깨끗하게", "독성과 폭발 위험. 페놀 OH도 메틸화됨"],
        ["(CH₃)₃SiCHN₂", "메틸 에스터만", "안 씀", "CH₂N₂의 폭발 위험을 피할 때", f"독성은 여전히 큼 ({NB})"],
        ["Mitsunobu", "알코올에 따라 여러 가지", "안 씀", "알코올의 배열을 뒤집을 때", f"Ph₃P=O와 환원된 DEAD가 함께 남음 ({NB})"],
        ["RCOOH + R¹X, CsF", "R¹X에 따라 여러 가지", "안 씀", "카복실산이 막혀 있거나 대량일 때", "carboxylate가 약한 친핵체라 DMF, acetone, Cs⁺로 도움"],
    ]),
    table("비교: OH에 메틸 붙이기", ["시약", "알코올 (ROH)", "페놀 (ArOH)", "카복실산 (RCOOH)"], [
        ["CH₃I 또는 (CH₃)₂SO₄ + 염기", "NaH를 쓰면 메틸 ether", "K₂CO₃나 NaOH로 메틸 ether", "CsF, DMF에서 메틸 에스터 (226쪽 R¹X 방법)"],
        ["CH₂N₂", "HBF₄나 BF₃–Et₂O가 있어야 메틸 ether", "그대로 메틸 ether", "그대로 메틸 에스터"],
        ["CH₃OH + 산 촉매", "교재에 예 없음", "그대로 남음 (224쪽 salicylic acid)", "메틸 에스터 (Fischer)"],
    ]),
    table("비교: 어느 결합이 끊기고 배열은 어떻게 되나", ["반응", "끊기는 결합", "입체중심의 배열"], [
        ["Williamson, 알코올이던 쪽", "O–H", f"유지 ({NB})"],
        ["Williamson, R¹X이던 쪽", "C–X", f"반전 ({NB})"],
        ["알코올 + CH₂N₂, HBF₄", "O–H", "유지 (225쪽 스테로이드)"],
        ["Fischer의 알코올", "O–H. 산에서는 아실 C–O", f"유지 ({NB})"],
        ["에스터 가수분해", "아실 C–O", f"유지 ({NB})"],
        ["Mitsunobu (RCOOH 또는 p-TsOH)", "알코올의 C–O", "반전"],
        ["2-Chlorocyclohexanol + NaOH", "O–H와 C–Cl", f"Cl이 있던 탄소만 반전 ({NB})"],
    ]),
]

cards = {
    "산소_친핵체": ("산소 친핵체: 왼쪽일수록 세고, 오른쪽일수록 만들기 쉽다", [
        mol("*[O-:1]", "alkoxide (RO⁻)", {1: "nu"}), mol("[O-:1]c1ccccc1", "phenoxide", {1: "nu"}),
        mol("*C(=O)[O-:1]", "carboxylate (RCOO⁻)", {1: "nu"})]),
    "메틸화_시약": ("메틸을 주는 시약: 빨강은 공격받는 C", [
        mol("[CH3:1][I:2]", "CH₃I", {1: "e", 2: "lg"}, turn=(1, 2)),
        mol("[CH3:1][O:2]S(=O)(=O)c1ccc(C)cc1", "methyl tosylate", {1: "e", 2: "lg"}, turn=(1, 2)),
        mol("[CH3:1][O:2]S(=O)(=O)OC", "dimethyl sulfate", {1: "e", 2: "lg"}, turn=(1, 2)),
        mol("[CH3:1][N+:2]#N", "methyldiazonium 이온", {1: "e", 2: "lg"}, turn=(1, 2))]),
    "다이아조": ("파랑은 H⁺를 받는 C", [
        mol("[H][C-:1]([H])[N+]#N", "diazomethane (CH₂N₂)", {1: "nu"}),
        mol("C[Si](C)(C)[C-:1]([H])[N+]#N", "trimethylsilyldiazomethane", {1: "nu"}),
        mol("CN(N=O)C(N)=O", "N-nitroso-N-methylurea (전구 물질)")]),
}

THEME = dict(id="T03", name="산소 친핵체: 알코올·ether·에스터", section="4.2.2", pages="221-226",
             reactions=reactions, left_out=left_out, mechanisms=mechanisms, concepts=concepts, facts=facts, cells=cells,
             nodes=nodes, compare=compare, cards=cards)
