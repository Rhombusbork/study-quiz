"""T3 산소 친핵체: 알코올·ether·에스터 만들기 (4.2.2, 책 221-226쪽).
그림 13장 가운데 반응 그림 12장. 수율은 note 에만 적는다. 단계와 화살표는 mechanisms 에 따로 적는다."""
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

mechanisms, concepts, facts, cells, nodes, compare = [], [], [], [], {}, []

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
