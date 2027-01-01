"""T2 알코올 → 할로젠화물·설폰산 에스터 (4.2.1, 책 211-220쪽).
212-220쪽 그림 21장. 수율은 note 에만 적는다."""
from schema import cell, concept, fact, mech, mol, rxn, step, table

R_OH, R_CL, R_BR = "*O", "*Cl", "*Br"   # R 은 책이 정하지 않은 알킬기

reactions = [
    # ── HX 를 쓰는 방법 ──
    rxn("r01", "212", "CC1(O)CCCCC1", "HCl(g)", "CC1(Cl)CCCCC1", cond="Et₂O, 0 ℃", fig="p110a_fig2",
        note="삼차 알코올: 매우 빠르다(211쪽 본문). 90%. HBr(g)도 같은 조건으로 된다(본문)"),
    rxn("r02", "212", "C[C@]1(O)C[C@H]2CC[C@@H]1C2", "HCl(g)", "C[C@@]1(Cl)C[C@H]2CC[C@@H]1C2", cond="Et₂O, 0 ℃", fig="p110a_fig2",
        stereo="OH는 endo, 생성물의 Cl은 exo",
        note="삼차 알코올. 88%. exo/endo는 그림의 자리로 읽었다(본문 설명 없음). 라세미체, SMILES는 한쪽 거울상만 적음"),
    rxn("r03", "212", "COc1ccc(CO)cc1", "진한 HCl", "COc1ccc(CCl)cc1", fig="p110a_fig2",
        note="벤질 알코올은 일차여도 진한 염산으로 된다(211쪽 본문)"),
    rxn("r04", "212", R_OH, "고농도 HCl(g)", R_CL, cond="고온 또는 ZnCl₂ 촉매",
        note="일차·이차 알코올. HBr(g)은 ZnBr₂로 같은 방식(본문). 산에 안정한 화합물만. 보통 SN1이라 제거·재배열이 문제(본문만, 그림 없음)"),
    # ── SOCl₂·SOBr₂ ──
    rxn("r05", "213", "CSCCO", "SOCl₂", "CSCCCl", cond="CHCl₃, 환류, 6 h", fig="p110b_fig1", note="75-85%"),
    rxn("r06", "213", "O=C(c1ccccc1)C(O)c1ccccc1", "SOCl₂", "O=C(c1ccccc1)C(Cl)c1ccccc1", cond="pyridine",
        fig="p110b_fig1", note="90%. 케톤은 그대로 남는다"),
    rxn("r07", "213", "OCC1CCCO1", "SOCl₂", "ClCC1CCCO1", cond="pyridine, 60 ℃", fig="p110b_fig1",
        note="73-75%. 고리 ether는 그대로 남는다"),
    rxn("r08", "213", R_OH, "SOCl₂", R_CL, cond="불활성 용매", fig="p110b_fig2", stereo="반전",
        note="메커니즘 그림: 알킬 클로로설파이트 → Cl⁻의 후면 공격 → SO₂ + Cl⁻",
        warn="책은 불활성 용매에서 반전이라 하지만 다른 교재는 염기가 없으면 유지, pyridine이 있으면 반전이라 한다(확인할_것 13)"),
    rxn("r09", "213", "CCCCO", "SOCl₂", "CCCCCl", cond="pyridine", fig="p110b_fig3",
        note="메커니즘 그림: bis(1-butyl) sulfite(A) → SOCl₂와 반응해 클로로설파이트 → 1-클로로뷰테인. "
             "A와 pyridine 염산염이 실제로 분리됐다(본문)"),
    rxn("r10", "214", R_OH, "SOCl₂", R_CL, cond="dioxane", fig="p111a_fig1", stereo="유지",
        note="메커니즘 그림: dioxane이 먼저 치환해 oxonium 중간체 A → Cl⁻가 다시 치환"),
    rxn("r11", "214", "C=C(C)CCC(O)C(=C)C", "SOCl₂", "C=C(C)CC/C=C(C)/CCl", cond="Et₂O, 25 ℃", fig="p111a_fig2",
        stereo="새 이중결합 E", note="알릴 알코올: 이중결합 자리가 옮겨 간다. 고리 모양 전자 이동으로 그려져 있다"),
    rxn("r12", "214", "CCN(CC)CCCCC(C)O", "SOBr₂", "CCN(CC)CCCCC(C)Br", cond="벤젠, 환류", fig="p111a_fig3", note="88%"),
    # ── PBr₃ ──
    rxn("r13", "214", "CC(C)CO", "PBr₃", "CC(C)CBr", cond="0 ℃ → 실온, 4 h", fig="p111a_fig3", note="55-60%. 부산물 P(OH)₃"),
    rxn("r14", "214", "OCC(CO)(CO)CO", "PBr₃", "BrCC(CBr)(CBr)CBr", cond="170-180 ℃, 20 h", fig="p111a_fig3",
        note="59-65%. OH 네 개가 모두 바뀐다"),
    rxn("r15", "214", "CCOCCO", "PBr₃", "CCOCCBr", fig="p111a_fig3",
        note="65-66%. ether는 그대로 남는다(본문). 온도·시간은 윗줄과 글자까지 같아 의심스럽다 → cond 비움, 문항에 쓰지 않음(확인할_것 1)"),
    rxn("r16", "215", R_OH, "PBr₃", R_BR, fig="p111b_fig1", stereo="반전(SN2)",
        note="메커니즘 그림: P(OR)₃ + 3 HBr → 양성자화 → Br⁻가 알킬기를 하나씩 공격 → H₃PO₃. 추진력은 P=O 형성"),
    rxn("r17", "215", R_OH, "PBr₃", "*OP(O*)O*", cond="HBr을 중화할 아민", fig="p111b_fig1",
        note="아민이 HBr을 없애면 trialkyl phosphite에서 멈춘다(본문)"),
    rxn("r18", "215", "CCC(C)O", "PBr₃", "CCC(C)Br", stereo="주로 반전, 10-13%는 라세미화",
        note="적은 양의 t-뷰틸 브로마이드도 생긴다(본문만, 그림 없음)"),
    rxn("r19", "215", "CC(C)(C)CO", "PBr₃", "CC(C)(C)CBr", cond="quinoline", fig="p111b_fig2",
        note="주생성물 63%. 재배열 생성물 CCC(C)(C)Br 26%, CC(C)C(C)Br 11%. 가지가 많을수록 자리 옮김이 는다"),
    # ── PPh₃ + 할로젠 양이온(X⁺)을 내는 시약 ──
    rxn("r20", "216", "CCCCO", "Br₂, PPh₃", "CCCCBr", cond="DMF, 55 ℃", fig="p113a_fig1", note="91%. 부산물 Ph₃P=O, HBr"),
    rxn("r21", "216", "O[C@H]1C[C@H]2CC[C@@H]1C2", "Br₂, PPh₃", "Br[C@@H]1C[C@H]2CC[C@@H]1C2", fig="p113a_fig1",
        stereo="반전: endo-OH → exo-Br",
        note="62%. 중간체 알콕시포스포늄을 Br⁻가 뒤에서 공격. 라세미체, SMILES는 한쪽 거울상만 적음"),
    rxn("r22", "216", "C[C@H](CO)COC(C)(C)C", "NBS, PPh₃", "C[C@H](CBr)COC(C)(C)C", fig="p113a_fig2",
        stereo="입체중심은 반응 자리가 아니라 배열 그대로",
        note="R/S 표기만 R→S로 바뀐다(우선순위가 달라져서). t-뷰틸 ether는 그대로 남는다"),
    rxn("r23", "216", "CCCCCCCCCCCC[C@@H](O)[C@@H]1CCC(=O)O1", "2,4,4,6-tetrabromocyclohexa-2,5-dienone, PPh₃",
        "CCCCCCCCCCCC[C@H](Br)[C@@H]1CCC(=O)O1", fig="p113a_fig2", stereo="OH가 있던 탄소만 반전",
        note="락톤(고리 에스터)과 그 입체중심은 그대로 남는다"),
    rxn("r24", "216", "CCC(=O)c1cn2c(c1CC)CCC[C@@H]2CCO", "I₂, PPh₃", "CCC(=O)c1cn2c(c1CC)CCC[C@@H]2CCI",
        cond="imidazole, CH₂Cl₂", fig="p113a_fig2", stereo="입체중심은 반응 자리가 아니라 배열 그대로",
        note="91%. 케톤과 피롤 고리는 그대로 남는다. 할로젠을 내는 것은 I₂이고 imidazole이 아니다(책 본문 오류)"),
    rxn("r25", "217", R_OH, "Br₂, PPh₃", R_BR, fig="p113b_fig1", stereo="반전(SN2)",
        note="메커니즘 그림: Ph₃PBr₂(5가) → ROH가 Br⁻를 밀어내 RO-P⁺Ph₃ + HBr → Br⁻의 후면 공격 → Ph₃P=O"),
    # ── PPh₃ + CX₄ ──
    rxn("r26", "217", "CC(C)=CCC/C(C)=C/CO", "CCl₄, PPh₃", "CC(C)=CCC/C(C)=C/CCl", fig="p113b_fig2",
        note="일차 알릴 알코올(geraniol). 이중결합의 자리와 E 배열이 그대로다. 부산물 Ph₃P=O, HCCl₃"),
    rxn("r27", "217", "C=CC(C)O", "CCl₄, PPh₃", "C=CC(C)Cl", fig="p113b_fig2", note="이차 알릴 알코올. 그림에는 자리 옮김이 없다(확인할_것 5)"),
    rxn("r28", "217", "COc1cccc(CO)c1", "CCl₄, PPh₃", "COc1cccc(CCl)c1", fig="p113b_fig2", note="벤질 알코올. 메톡시기는 그대로 남는다"),
    rxn("r29", "217", "O=C1C=C(O)CCC1", "CCl₄, PPh₃", "O=C1C=C(Cl)CCC1", fig="p113b_fig3", note="85%. 엔올 → vinyl halide"),
    rxn("r30", "217", "CC1=C(O)CCC1=O", "CBr₄, PPh₃", "CC1=C(Br)CCC1=O", fig="p113b_fig3", note="75%. 엔올 → vinyl halide"),
    rxn("r31", "217", "CC1=C(O)CCCC1=O", "I₂, PPh₃", "CC1=C(I)CCCC1=O", fig="p113b_fig3", note="73%. 엔올 → vinyl halide"),
    rxn("r32", "218", R_OH, "CCl₄, PPh₃", R_CL, fig="p114a_fig1", stereo="반전(SN2)",
        note="메커니즘 그림(CX₄, X = Cl·Br·I): X-P⁺Ph₃ + ⁻CX₃ → ROH가 X를 밀어내 RO-P⁺Ph₃ → X⁻가 R을 공격 → Ph₃P=O. "
             "그림은 빠지는 것을 HX로 적지만 217쪽 그림의 부산물은 HCCl₃다(확인할_것 6)"),
    rxn("r33", "217", R_OH, "hexachloroacetone, PPh₃", R_CL, note="CCl₄와 비슷한 메커니즘(218쪽). 본문만, 그림 없음"),
    # ── Mitsunobu: PPh₃ + DEAD ──
    rxn("r34", "218", "C[C@@]12CCCC[C@H]1C[C@@H](O)CC2", "1) PPh₃, DEAD 2) CH₃I", "C[C@@]12CCCC[C@H]1C[C@H](I)CC2",
        fig="p114a_fig2", stereo="반전: 3β-OH → 3α-I",
        note="90%. 책은 스테로이드의 A·B 고리만 그렸다. SMILES도 나머지를 잘라 낸 두 고리로 적음"),
    rxn("r35", "218", R_OH, "PPh₃, DEAD, CH₃I", "*I", fig="p114a_fig3", stereo="반전(SN2)",
        note="메커니즘 그림: PPh₃가 DEAD의 N에 붙음 → 음이온 N이 ROH의 H를 받고 O가 P를 공격 → RO-P⁺Ph₃(A). "
             "남은 N 음이온이 CH₃I에 메틸화되며 I⁻를 내놓고 I⁻가 R을 공격. 그림 속 P⁺PH₃는 P⁺Ph₃의 오식"),
    rxn("r36", "218", R_OH, "PPh₃, DEAD, N₃⁻", "*N=[N+]=[N-]", stereo="반전(SN2)",
        note="본문만, 그림 없음. 중간체 A는 azide 말고도 carboxylate, arylsulfonate, sulfonamide와 반응한다"),
    # ── benzoxazolium ──
    rxn("r37", "219", "CC(C)CCC[C@@H](C)[C@H]1CC[C@H]2[C@@H]3CC[C@H]4C[C@@H](O)CC[C@]4(C)[C@H]3CC[C@]12C",
        "2-chloro-3-ethylbenzoxazolium BF₄⁻", "CC(C)CCC[C@@H](C)[C@H]1CC[C@H]2[C@@H]3CC[C@H]4C[C@H](Cl)CC[C@]4(C)[C@H]3CC[C@]12C",
        cond="CH₂Cl₂, 0 ℃, 4 h", fig="p114b_fig1", stereo="반전: 3β-OH → 3α-Cl",
        note="O가 C2의 Cl을 치환 → 떨어진 Cl⁻가 뒤에서 공격 → 3-ethylbenzoxazolinone. 책 이름은 cholesterol이지만 "
             "그림에는 이중결합이 없어 3β-cholestanol로 적음(확인할_것 7). 그림에 없는 입체는 천연 cholestanol 배열"),
    # ── 설폰산 에스터를 거치는 할로젠화 ──
    rxn("r38", "219", "CC(C)=CCO", "1) MeLi 2) p-TsCl 3) LiCl", "CC(C)=CCCl", fig="p114b_fig2",
        note="중간체 알릴 토실레이트. 재배열하기 쉬운 알릴 알코올에서 재배열을 피하는 길"),
    rxn("r39", "219", "CCCC(=CCO)CCC", "1) CH₃SO₂Cl 2) LiCl, DMF", "CCCC(=CCCl)CCC", fig="p114b_fig2",
        note="83%. 중간체 메실레이트. 책 그림에는 1단계의 염기가 없다"),
    # ── 설폰산 에스터 만들기 (R¹ 은 SMILES 에서 두 번째 *) ──
    rxn("r40", "220", R_OH, "R¹SO₂Cl", "*OS(*)(=O)=O", cond="pyridine", fig="p115a_fig1",
        note="tosyl·nosyl·brosyl·mesyl기를 붙이는 일반 방법"),
    rxn("r41", "220", R_OH, "1) MeLi 또는 n-BuLi 2) R¹SO₂Cl", "*OS(*)(=O)=O", fig="p115a_fig1", note="ROLi를 거친다"),
    rxn("r42", "220", R_OH, "(CF₃SO₂)₂O", "*OS(=O)(=O)C(F)(F)F", cond="pyridine 또는 trialkylamine",
        note="triflate. 염기는 친핵성 치환을 하지 않는 아민(본문). 그림 대신 글자 반응식"),
]

# ── 메커니즘 ── 한 단계에 사건 하나. 책 그림은 여러 사건을 한 줄에 그리므로, 나눈 단계는 source 에 적는다.
def new(smi, label="", roles=None, turn=None):
    return mol(smi, label, roles, turn, reagent=True)


PH3 = "(c1ccccc1)(c1ccccc1)c1ccccc1"
S_BU = "[CH3:6][CH2:5][C@H:2]([CH3:7])"      # (S)-2-뷰틸: 뒤에 산소가 온다
R_BU = "[CH3:6][CH2:5][C@@H:2]([CH3:7])"     # 한 번 반전한 것
PYR, PYRH = "[n:15]1ccccc1", "[nH0+:15]1([H:4])ccccc1"
STEROID = {22: (0, .75), 23: (0, -.75), 2: (-2.6, -.75), 21: (0, 2.25)}    # 스테로이드를 그리는 관례 방향 (C10, C5, C3, C19)
CCL4 = {12: (0, 0), 11: (-1.5, 0), 13: (.5, 1.45), 14: (.5, -1.45), 15: (1.5, 0)}
CCL3 = {12: (0, 0), 13: (0, 1.5), 14: (-1.3, -.75), 15: (1.3, -.75)}     # 오른쪽 위를 비워 음전하가 보이게
SPLIT = "교재에 없음: 교재 그림은 O–S 결합 생성과 H⁺ 이탈을 한 줄로 그린다. 여기서는 두 단계로 나눴다"


def chlorosulfite(r, label, base=False, turn=None):
    """ROH + SOCl₂ → 클로로설파이트 두 단계. r = 산소 앞까지의 SMILES, base: pyridine 이 H⁺를 받는다."""
    first = step("알코올의 산소가 황을 공격", "황에서의 치환",
                 [mol(f"{r}[O:3][H:4]", label, {3: "nu"}, turn=turn),
                  new("[Cl:8][S:9](=[O:10])[Cl:11]", "SOCl₂ (S가 친전자 자리)", {9: "e", 11: "lg"})],
                 [mol(f"{r}[O+:3]([H:4])[S:9](=[O:10])[Cl:8]", "양성자가 남은 중간체"), mol("[Cl-:11]", "Cl⁻", {11: "lg"})],
                 [(3, 9), ((9, 11), 11)],
                 say="산소의 고립전자쌍이 S로 가고, S–Cl 결합 전자는 Cl로 떠난다",
                 why="S는 O 하나와 Cl 둘에게 전자를 빼앗겨 δ+다. 이때 C–O 결합은 그대로다")
    if base:
        second = step("Pyridine이 H⁺를 받음", "양성자 이동",
                      [mol(f"{r}[O+:3]([H:4])[S:9](=[O:10])[Cl:8]", "양성자가 남은 중간체", {4: "h"}), new(PYR, "pyridine (염기)", {15: "nu"})],
                      [mol(f"{r}[O:3][S:9](=[O:10])[Cl:8]", "알킬 클로로설파이트"), mol(PYRH, "pyridinium (Cl⁻와 염)", {4: "h"})],
                      [(15, 4), ((3, 4), 3)], say="Pyridine의 N이 H⁺를 떼어 가고 O–H 결합 전자는 O에 남는다",
                      pka="pyridinium 약 5. 양전하를 띤 O에 붙은 H는 이보다 훨씬 강한 산이다")
    else:
        second = step("Cl⁻가 H⁺를 받음", "양성자 이동",
                      [mol(f"{r}[O+:3]([H:4])[S:9](=[O:10])[Cl:8]", "양성자가 남은 중간체", {4: "h"}), mol("[Cl-:11]", "Cl⁻", {11: "nu"})],
                      [mol(f"{r}[O:3][S:9](=[O:10])[Cl:8]", "알킬 클로로설파이트"), mol("[Cl:11][H:4]", "HCl", {4: "h"})],
                      [(11, 4), ((3, 4), 3)], say="H⁺가 떨어져 HCl이 되고 O–H 결합 전자는 O에 남는다")
    return [first, second]


def sulfite_out(r_in, nu, nu_left, nu_right, say, **k):
    """친핵체(nu)가 클로로설파이트의 C2 를 뒤에서 공격 → SO₂ + Cl⁻."""
    return step(k.pop("title"), "SN2",
                [nu_left, mol(f"{r_in}[O:3][S:9](=[O:10])[Cl:8]", "알킬 클로로설파이트", {2: "e", 8: "lg"}, turn=(2, 3))],
                [nu_right, mol("[O:3]=[S:9]=[O:10]", "SO₂ (기체)"), mol("[Cl-:8]", "Cl⁻", {8: "lg"})],
                [(nu, 2), ((2, 3), (3, 9)), ((9, 8), 8)], say=say, **k)


mechanisms = [
    mech("T02-m01", "삼차 알코올의 염화물 만들기 (HCl)", "HCl(g)", cond="Et₂O, 0 ℃", reactions=["r01"], page="211-212",
         source="교재에 없음: 212쪽은 반응식만 싣는다. 단계는 일반 SN1 메커니즘이다", steps=[
        step("OH가 H⁺를 받음", "양성자 이동",
             [mol("[CH3:1][C:2]1([O:3][H:4])CCCCC1", "1-methylcyclohexanol", {3: "nu"}), new("[H:5][Cl:6]", "HCl", {5: "h"})],
             [mol("[CH3:1][C:2]1([O+:3]([H:4])[H:5])CCCCC1", "ROH₂⁺", {5: "h"}), mol("[Cl-:6]", "Cl⁻")],
             [(3, 5), ((5, 6), 6)], say="산소의 고립전자쌍이 H⁺를 받는다. 떠날 조각이 HO⁻에서 H₂O로 바뀐다",
             pka="HCl −7. ROH₂⁺는 약 −2라서 H⁺가 산소로 넘어간다"),
        step("물이 떠남", "C–O 이온화 (느린 단계)",
             [mol("[CH3:1][C:2]1([O+:3]([H:4])[H:5])CCCCC1", "ROH₂⁺", {3: "lg"})],
             [mol("[CH3:1][C+:2]1CCCCC1", "삼차 탄소양이온", {2: "e"}), mol("[H:4][O:3][H:5]", "H₂O", {3: "lg"})],
             [((2, 3), 3)], say="C–O 결합 전자를 O가 가지고 떠나 탄소양이온이 생긴다",
             why="삼차 탄소양이온은 이웃 C–H·C–C 결합이 전자를 나누어 주어 안정하다"),
        step("Cl⁻가 양이온에 붙음", "친핵체 결합",
             [mol("[CH3:1][C+:2]1CCCCC1", "삼차 탄소양이온", {2: "e"}), mol("[Cl-:6]", "Cl⁻", {6: "nu"})],
             [mol("[CH3:1][C:2]1([Cl:6])CCCCC1", "1-chloro-1-methylcyclohexane", {6: "nu"})],
             [(6, 2)], say="Cl⁻의 전자쌍이 빈 자리로 들어간다", name="SN1")]),

    mech("T02-m02", "HX 방법의 부반응: 재배열", "HCl", reactions=["r04"], page="212",
         source="교재에 없음: 212쪽 본문은 재배열이 생길 수 있다고만 한다. 기질 3-methyl-2-butanol과 단계는 보충한 것이다", steps=[
        step("OH가 H⁺를 받음", "양성자 이동",
             [mol("[CH3:1][CH:2]([O:3][H:4])[C:7]([H:8])([CH3:9])[CH3:10]", "3-methyl-2-butanol", {3: "nu"}), new("[H:5][Cl:6]", "HCl", {5: "h"})],
             [mol("[CH3:1][CH:2]([O+:3]([H:4])[H:5])[C:7]([H:8])([CH3:9])[CH3:10]", "ROH₂⁺", {5: "h"}), mol("[Cl-:6]", "Cl⁻")],
             [(3, 5), ((5, 6), 6)], say="산소가 H⁺를 받아 떠날 조각이 물이 된다", pka="HCl −7 · ROH₂⁺ 약 −2"),
        step("물이 떠남", "C–O 이온화",
             [mol("[CH3:1][CH:2]([O+:3]([H:4])[H:5])[C:7]([H:8])([CH3:9])[CH3:10]", "ROH₂⁺", {3: "lg"})],
             [mol("[CH3:1][CH+:2][C:7]([H:8])([CH3:9])[CH3:10]", "이차 탄소양이온", {2: "e"}), mol("[H:4][O:3][H:5]", "H₂O", {3: "lg"})],
             [((2, 3), 3)], say="물이 떠나고 이차 탄소양이온이 생긴다"),
        step("이웃의 H가 전자쌍째 옮겨 옴", "1,2-수소 음이온 이동",
             [mol("[CH3:1][CH+:2][C:7]([H:8])([CH3:9])[CH3:10]", "이차 탄소양이온", {2: "e", 8: "h"})],
             [mol("[CH3:1][CH:2]([H:8])[C+:7]([CH3:9])[CH3:10]", "삼차 탄소양이온", {7: "e", 8: "h"})],
             [((7, 8), 2)], say="C–H 결합 전자쌍이 H와 함께 옆 탄소로 간다. 양전하는 H가 떠난 자리로 옮겨진다",
             why="이차 양이온보다 삼차 양이온이 안정하다"),
        step("Cl⁻가 붙음", "친핵체 결합",
             [mol("[CH3:1][CH:2]([H:8])[C+:7]([CH3:9])[CH3:10]", "삼차 탄소양이온", {7: "e"}), mol("[Cl-:6]", "Cl⁻", {6: "nu"})],
             [mol("[CH3:1][CH:2]([H:8])[C:7]([Cl:6])([CH3:9])[CH3:10]", "2-chloro-2-methylbutane", {6: "nu"})],
             [(6, 7)], say="Cl은 OH가 있던 탄소가 아니라 그 옆 탄소에 붙는다")]),

    mech("T02-m03", "HX 방법의 부반응: 제거", "HCl", reactions=["r04"], page="212",
         source="교재에 없음: 212쪽 본문은 제거가 생길 수 있다고만 한다. 기질 cyclohexanol과 단계는 보충한 것이다", steps=[
        step("OH가 H⁺를 받음", "양성자 이동",
             [mol("[CH2:1]1[CH:2]([O:3][H:4])[CH:7]([H:8])CCC1", "cyclohexanol", {3: "nu"}), new("[H:5][Cl:6]", "HCl", {5: "h"})],
             [mol("[CH2:1]1[CH:2]([O+:3]([H:4])[H:5])[CH:7]([H:8])CCC1", "ROH₂⁺", {5: "h"}), mol("[Cl-:6]", "Cl⁻")],
             [(3, 5), ((5, 6), 6)], say="산소가 H⁺를 받아 떠날 조각이 물이 된다", pka="HCl −7 · ROH₂⁺ 약 −2"),
        step("물이 떠남", "C–O 이온화",
             [mol("[CH2:1]1[CH:2]([O+:3]([H:4])[H:5])[CH:7]([H:8])CCC1", "ROH₂⁺", {3: "lg"})],
             [mol("[CH2:1]1[CH+:2][CH:7]([H:8])CCC1", "이차 탄소양이온", {2: "e"}), mol("[H:4][O:3][H:5]", "H₂O", {3: "lg"})],
             [((2, 3), 3)], say="물이 떠나고 탄소양이온이 생긴다"),
        step("이웃 탄소의 H⁺가 빠짐", "E1 제거",
             [mol("[CH2:1]1[CH+:2][CH:7]([H:8])CCC1", "이차 탄소양이온", {8: "h"}), mol("[H:4][O:3][H:5]", "H₂O (염기)", {3: "nu"})],
             [mol("[CH2:1]1[CH:2]=[CH:7]CCC1", "cyclohexene"), mol("[H:4][O+:3]([H:5])[H:8]", "H₃O⁺", {8: "h"})],
             [(3, 8), ((7, 8), (7, 2))], say="물이 H⁺를 받고, 남은 C–H 결합 전자가 C=C가 된다", name="E1",
             why="염기가 탄소가 아니라 이웃한 H를 잡으면 치환 대신 제거가 된다")]),

    mech("T02-m04", "SOCl₂로 염화물 만들기: pyridine과 함께", "SOCl₂", cond="pyridine", reactions=["r06", "r07"], page="213",
         source=SPLIT + ". 기질은 입체를 보려고 (S)-2-butanol로 정했다. Cl⁻의 후면 공격은 교재 213쪽 그림이고, "
         "pyridine이 있을 때 반전이라는 것은 원리 글의 참고한 자료 [3]을 따랐다",
         steps=chlorosulfite(S_BU, "(S)-2-butanol", base=True) + [
        sulfite_out(S_BU, 18, new("[Cl-:18]", "Cl⁻ (pyridinium 염에서 온 것)", {18: "nu"}),
                    mol(f"{R_BU}[Cl:18]", "(R)-2-chlorobutane", {18: "nu"}, turn=(18, 2)),
                    "Cl⁻가 C를 뒤에서 공격한다. C–O 전자는 S=O가 되고, S–Cl 전자는 Cl⁻로 떠난다",
                    title="Cl⁻가 C를 뒤에서 공격", stereo="(S)→(R) 반전. 뒤에서 한 번 공격했다",
                    why="SO₂는 안정한 중성 분자이고 기체라 빠져나간다")]),

    mech("T02-m05", "1-Butanol과 SOCl₂에서 bis(1-butyl) sulfite가 생기는 길", "SOCl₂", cond="pyridine", reactions=["r09"], page="213",
         source=SPLIT + ". 이 sulfite가 클로로설파이트로 돌아가는 단계는 교재에 화살표가 없고 외부 근거도 못 찾아 그리지 않았다",
         steps=chlorosulfite("[CH3:1]CC[CH2:2]", "1-butanol", base=True, turn=(2, 3)) + [
        step("두 번째 알코올이 황을 공격", "황에서의 치환",
             [new("[CH3:21]CC[CH2:22][O:23][H:24]", "1-butanol (두 번째)", {23: "nu"}, turn=(22, 23)),
              mol("[CH3:1]CC[CH2:2][O:3][S:9](=[O:10])[Cl:8]", "butyl chlorosulfite", {9: "e", 8: "lg"})],
             [mol("[CH3:1]CC[CH2:2][O:3][S:9](=[O:10])[O+:23]([H:24])[CH2:22]CC[CH3:21]", "양성자가 남은 중간체"), mol("[Cl-:8]", "Cl⁻", {8: "lg"})],
             [(23, 9), ((9, 8), 8)], say="1단계와 같은 일이 남은 S–Cl에서 한 번 더 일어난다"),
        step("Pyridine이 H⁺를 받음", "양성자 이동",
             [mol("[CH3:1]CC[CH2:2][O:3][S:9](=[O:10])[O+:23]([H:24])[CH2:22]CC[CH3:21]", "양성자가 남은 중간체", {24: "h"}),
              new("[n:25]1ccccc1", "pyridine (염기)", {25: "nu"})],
             [mol("[CH3:1]CC[CH2:2][O:3][S:9](=[O:10])[O:23][CH2:22]CC[CH3:21]", "bis(1-butyl) sulfite"),
              mol("[nH0+:25]1([H:24])ccccc1", "pyridinium (Cl⁻와 염)", {24: "h"})],
             [(25, 24), ((23, 24), 23)], say="H⁺가 빠져 bis(1-butyl) sulfite가 된다. 교재는 이것과 pyridine 염산염이 함께 분리됐다고 적는다",
             pka="pyridinium 약 5")]),

    mech("T02-m06", "SOCl₂로 염화물 만들기: dioxane 속", "SOCl₂", cond="dioxane", reactions=["r10"], page="214",
         source=SPLIT + ". 기질은 입체를 보려고 (S)-2-butanol로 정했다",
         steps=chlorosulfite(S_BU, "(S)-2-butanol") + [
        sulfite_out(S_BU, 20, new("O1CC[O:20]CC1", "dioxane", {20: "nu"}),
                    mol(f"{R_BU}[O+:20]1CCOCC1", "oxonium 중간체", {20: "nu"}, turn=(20, 2)),
                    "Dioxane의 산소가 C를 뒤에서 공격하고 SO₂와 Cl⁻가 떨어진다",
                    title="Dioxane이 C를 뒤에서 공격", stereo="(S)→(R) 반전. 첫 번째"),
        step("Cl⁻가 dioxane을 밀어냄", "SN2",
             [mol("[Cl-:8]", "Cl⁻", {8: "nu"}), mol(f"{R_BU}[O+:20]1CCOCC1", "oxonium 중간체", {2: "e", 20: "lg"}, turn=(2, 20))],
             [mol(f"{S_BU}[Cl:8]", "(S)-2-chlorobutane", {8: "nu"}, turn=(8, 2)), mol("O1CC[O:20]CC1", "dioxane", {20: "lg"})],
             [(8, 2), ((2, 20), 20)], say="Cl⁻가 다시 뒤에서 들어오고 dioxane이 중성 분자로 떠난다",
             stereo="(R)→(S) 반전. 두 번째. 두 번 뒤집혀 처음 배열로 돌아온다",
             why="O⁺에 묶인 dioxane은 떠나면 전하 없는 분자가 되므로 좋은 이탈기다")]),

    mech("T02-m07", "알릴 알코올과 SOCl₂: 이중결합 자리 옮김", "SOCl₂", cond="Et₂O, 25 ℃", reactions=["r11"], page="214",
         source=SPLIT, steps=chlorosulfite("C=C(C)CC[CH:2]([C:12](=[CH2:13])[CH3:14])", "알릴 알코올") + [
        step("고리 모양으로 전자 세 쌍이 함께 이동", "SNi′ (분자 안 치환 + 자리 옮김)",
             [mol("C=C(C)CC[CH:2]([C:12](=[CH2:13])[CH3:14])[O:3][S:9](=[O:10])[Cl:8]", "알릴 클로로설파이트", {13: "e", 8: "nu"})],
             [mol("C=C(C)CC/[CH:2]=[C:12](/[CH2:13][Cl:8])[CH3:14]", "자리 옮긴 알릴 염화물", {8: "nu"}), mol("[O:3]=[S:9]=[O:10]", "SO₂")],
             [((9, 8), 13), ((12, 13), (12, 2)), ((2, 3), (3, 9))],
             say="Cl이 이중결합의 끝 탄소에 붙고, 이중결합은 한 칸 옮겨 가고, C–O가 끊기며 SO₂가 나온다",
             stereo="새 이중결합 →(E)", why="Cl–S–O–C–C=C가 여섯 원자 고리 모양으로 모여 Cl이 먼 쪽 탄소에 닿는다")]),

    mech("T02-m08", "알코올과 PBr₃: phosphite 만들기", "PBr₃", reactions=["r13", "r16", "r17"], page="214-215",
         source="교재에 없음: 교재는 P(OR)₃ + 3 HBr을 화살표 하나로 적는다. 나눈 단계는 보충한 것이다", steps=[
        step("알코올의 산소가 인을 공격", "인에서의 치환",
             [mol("[CH3:1][CH:7]([CH3:8])[CH2:2][O:3][H:4]", "2-methyl-1-propanol", {3: "nu"}),
              new("[P:9]([Br:10])([Br:11])[Br:12]", "PBr₃ (P가 친전자 자리)", {9: "e", 10: "lg"})],
             [mol("[CH3:1][CH:7]([CH3:8])[CH2:2][O+:3]([H:4])[P:9]([Br:11])[Br:12]", "양성자가 남은 중간체"), mol("[Br-:10]", "Br⁻", {10: "lg"})],
             [(3, 9), ((9, 10), 10)], say="산소의 전자쌍이 P로 가고 Br⁻ 하나가 떠난다", why="P는 Br 셋에게 전자를 빼앗겨 δ+다"),
        step("Br⁻가 H⁺를 받음", "양성자 이동",
             [mol("[CH3:1][CH:7]([CH3:8])[CH2:2][O+:3]([H:4])[P:9]([Br:11])[Br:12]", "양성자가 남은 중간체", {4: "h"}), mol("[Br-:10]", "Br⁻", {10: "nu"})],
             [mol("[CH3:1][CH:7]([CH3:8])[CH2:2][O:3][P:9]([Br:11])[Br:12]", "ROPBr₂"), mol("[H:4][Br:10]", "HBr", {4: "h"})],
             [(10, 4), ((3, 4), 3)], say="HBr이 나온다. 두 단계가 두 번 더 되풀이되어 P(OR)₃와 HBr 세 분자가 된다")]),

    mech("T02-m09", "Phosphite에서 브로민화물로", "HBr", reactions=["r13", "r16"], page="215",
         source="교재에 없음: 교재는 P의 양성자화와 Br⁻의 공격을 한 줄에 그리고, 그다음은 HBr만 적는다. 3-4단계의 화살표는 보충한 것이다", steps=[
        step("인이 H⁺를 받음", "양성자 이동",
             [mol("[CH3:1][CH:7]([CH3:8])[CH2:2][O:3][P:9](OCC(C)C)[O:13][CH2:14][CH:15]([CH3:16])[CH3:17]", "P(OR)₃", {9: "nu"}),
              new("[H:4][Br:10]", "HBr", {4: "h"})],
             [mol("[CH3:1][CH:7]([CH3:8])[CH2:2][O:3][P+:9]([H:4])(OCC(C)C)[O:13][CH2:14][CH:15]([CH3:16])[CH3:17]", "양성자화된 phosphite", {4: "h"}), mol("[Br-:10]", "Br⁻")],
             [(9, 4), ((4, 10), 10)], say="P의 고립전자쌍이 H⁺를 받는다",
             why="P가 양전하를 띠어야 C–O 결합 전자를 받아들일 수 있다. 아민이 HBr을 없애면 이 단계가 막힌다"),
        step("Br⁻가 C를 공격", "SN2",
             [mol("[Br-:10]", "Br⁻", {10: "nu"}),
              mol("[CH3:1][CH:7]([CH3:8])[CH2:2][O:3][P+:9]([H:4])(OCC(C)C)[O:13][CH2:14][CH:15]([CH3:16])[CH3:17]", "양성자화된 phosphite", {2: "e"}, turn=(2, 3))],
             [mol("[CH3:1][CH:7]([CH3:8])[CH2:2][Br:10]", "1-bromo-2-methylpropane", {10: "nu"}),
              mol("[O:3]=[P:9]([H:4])(OCC(C)C)[O:13][CH2:14][CH:15]([CH3:16])[CH3:17]", "HP(=O)(OR)₂")],
             [(10, 2), ((2, 3), (3, 9))], say="Br⁻가 C를 뒤에서 공격하고 C–O 결합 전자는 P=O가 된다",
             why="강한 P=O 결합이 생기는 것이 C–O를 끊는 원동력이다(교재 215쪽)",
             stereo="여기서는 CH₂라 변화가 보이지 않는다. 2-butanol이면 주로 뒤집힌다"),
        step("P=O가 H⁺를 받음", "양성자 이동",
             [mol("[O:3]=[P:9]([H:4])(OCC(C)C)[O:13][CH2:14][CH:15]([CH3:16])[CH3:17]", "HP(=O)(OR)₂", {3: "nu"}), new("[H:18][Br:19]", "HBr (두 번째)", {18: "h"})],
             [mol("[H:18][O:3][P+:9]([H:4])(OCC(C)C)[O:13][CH2:14][CH:15]([CH3:16])[CH3:17]", "양성자화된 중간체", {18: "h"}), mol("[Br-:19]", "Br⁻")],
             [((9, 3), 18), ((18, 19), 19)], say="P=O 결합 전자쌍이 H⁺를 받아 P가 다시 양전하를 띤다"),
        step("Br⁻가 두 번째 알킬기를 공격", "SN2",
             [mol("[Br-:19]", "Br⁻", {19: "nu"}),
              mol("[H:18][O:3][P+:9]([H:4])(OCC(C)C)[O:13][CH2:14][CH:15]([CH3:16])[CH3:17]", "양성자화된 중간체", {14: "e"}, turn=(14, 13))],
             [mol("[CH3:17][CH:15]([CH3:16])[CH2:14][Br:19]", "1-bromo-2-methylpropane", {19: "nu"}), mol("[H:18][O:3][P:9]([H:4])(OCC(C)C)=[O:13]", "HP(=O)(OH)(OR)")],
             [(19, 14), ((14, 13), (13, 9))], say="2단계와 같다. 한 번 더 되풀이하면 세 알킬기가 모두 RBr이 되고 H₃PO₃가 남는다")]),

    mech("T02-m10", "Neopentyl alcohol과 PBr₃: 재배열 생성물이 생기는 길", "HBr", reactions=["r19"], page="215",
         source="교재에 없음: 교재는 생성물과 비율만 싣는다. 메틸 이동은 일반 탄소양이온 재배열로 보충했다", steps=[
        step("인이 H⁺를 받음", "양성자 이동",
             [mol("[CH3:1][C:7]([CH3:8])([CH3:5])[CH2:2][O:3][P:9](OCC(C)(C)C)OCC(C)(C)C", "trineopentyl phosphite", {9: "nu"}), new("[H:4][Br:10]", "HBr", {4: "h"})],
             [mol("[CH3:1][C:7]([CH3:8])([CH3:5])[CH2:2][O:3][P+:9]([H:4])(OCC(C)(C)C)OCC(C)(C)C", "양성자화된 phosphite", {4: "h"}), mol("[Br-:10]", "Br⁻")],
             [(9, 4), ((4, 10), 10)], say="여기까지는 보통의 PBr₃ 반응과 같다"),
        step("메틸기가 전자쌍째 옮겨 오며 C–O가 끊김", "1,2-메틸 이동",
             [mol("[CH3:1][C:7]([CH3:8])([CH3:5])[CH2:2][O:3][P+:9]([H:4])(OCC(C)(C)C)OCC(C)(C)C", "양성자화된 phosphite", {2: "e", 5: "nu"}, turn=(2, 3))],
             [mol("[CH3:1][C+:7]([CH3:8])[CH2:2][CH3:5]", "삼차 탄소양이온", {7: "e"}), mol("[O:3]=[P:9]([H:4])(OCC(C)(C)C)OCC(C)(C)C", "HP(=O)(OR)₂")],
             [((7, 5), 2), ((2, 3), (3, 9))], say="옆 탄소의 CH₃가 결합 전자쌍과 함께 CH₂로 옮겨 가고 C–O가 끊긴다",
             why="뒤쪽이 메틸 세 개에 막혀 Br⁻의 공격이 느리다. 일차 양이온은 불안정해서 따로 생기지 않고, 이동과 절단이 함께 일어난다"),
        step("Br⁻가 붙음", "친핵체 결합",
             [mol("[CH3:1][C+:7]([CH3:8])[CH2:2][CH3:5]", "삼차 탄소양이온", {7: "e"}), mol("[Br-:10]", "Br⁻", {10: "nu"})],
             [mol("[CH3:1][C:7]([Br:10])([CH3:8])[CH2:2][CH3:5]", "2-bromo-2-methylbutane", {10: "nu"})],
             [(10, 7)], say="재배열한 삼차 브로민화물이 된다. 주생성물은 재배열하지 않은 neopentyl bromide다")]),

    mech("T02-m11", "PPh₃와 Br₂로 브로민화물 만들기", "PPh₃, Br₂", start="(S)-2-butanol", reactions=["r25"], page="216-217",
         source="교재에 없음: 교재는 Ph₃PBr₂를 P–Br 결합이 둘인 5가로 그리고 알코올이 Br⁻를 밀어낸다고 한 줄로 적는다. "
                "여기서는 이온쌍 Ph₃P⁺–Br·Br⁻로 그리고, 2-4단계로 나눴다", steps=[
        step("인이 Br₂를 공격", "Br에서의 치환",
             [new(f"[P:10]{PH3}", "PPh₃", {10: "nu"}), new("[Br:11][Br:12]", "Br₂", {11: "e", 12: "lg"})],
             [mol(f"[P+:10]([Br:11]){PH3}", "Ph₃PBr₂ (이온쌍으로 그림)", {10: "e"}), mol("[Br-:12]", "Br⁻", {12: "lg"})],
             [(10, 11), ((11, 12), 12)], say="P의 고립전자쌍이 Br을 공격한다. 친핵체였던 P가 친전자체로 바뀐다"),
        step("알코올의 산소가 인에 붙음", "인에 첨가",
             [new(f"{S_BU}[O:3][H:4]", "(S)-2-butanol", {3: "nu"}), mol(f"[P+:10]([Br:11]){PH3}", "Ph₃PBr₂ (이온쌍으로 그림)", {10: "e"})],
             [mol(f"{S_BU}[O+:3]([H:4])[P:10]([Br:11]){PH3}", "결합이 다섯인 P")],
             [(3, 10)], say="산소의 전자쌍이 P로 간다. C–O 결합은 그대로다"),
        step("Br⁻가 H⁺를 받음", "양성자 이동",
             [mol(f"{S_BU}[O+:3]([H:4])[P:10]([Br:11]){PH3}", "결합이 다섯인 P", {4: "h"}), mol("[Br-:12]", "Br⁻", {12: "nu"})],
             [mol(f"{S_BU}[O:3][P:10]([Br:11]){PH3}", "RO–PBrPh₃"), mol("[H:4][Br:12]", "HBr", {4: "h"})],
             [(12, 4), ((3, 4), 3)], say="O에 남은 H⁺가 빠져 HBr이 된다"),
        step("인에서 Br⁻가 떨어짐", "P–Br 이온화",
             [mol(f"{S_BU}[O:3][P:10]([Br:11]){PH3}", "RO–PBrPh₃", {11: "lg"})],
             [mol(f"{S_BU}[O:3][P+:10]{PH3}", "RO–P⁺Ph₃ (alkoxyphosphonium)"), mol("[Br-:11]", "Br⁻", {11: "lg"})],
             [((10, 11), 11)], say="P가 양전하를 띤 alkoxyphosphonium 이온이 된다. 이제 산소가 떠날 준비가 됐다"),
        step("Br⁻가 C를 뒤에서 공격", "SN2",
             [mol("[Br-:11]", "Br⁻", {11: "nu"}), mol(f"{S_BU}[O:3][P+:10]{PH3}", "RO–P⁺Ph₃", {2: "e"}, turn=(2, 3))],
             [mol(f"{R_BU}[Br:11]", "(R)-2-bromobutane", {11: "nu"}, turn=(11, 2)), mol(f"[O:3]=[P:10]{PH3}", "Ph₃P=O")],
             [(11, 2), ((2, 3), (3, 10))], say="Br⁻가 C에 붙고 C–O 결합 전자는 P=O가 된다",
             stereo="(S)→(R) 반전", why="강한 P=O 결합이 생기고 중성인 Ph₃P=O가 떠난다")]),

    mech("T02-m12", "PPh₃와 CCl₄로 염화물 만들기", "PPh₃, CCl₄", start="geraniol", reactions=["r26", "r32"], page="217-218",
         source="교재에 없음: 교재 218쪽 그림은 둘째 단계를 'ROH, −HX'로만 적는다. ⁻CCl₃가 H⁺를 받아 HCCl₃가 되는 길은 "
                "217쪽 그림의 부산물 HCCl₃와 Appel 반응의 일반 설명(https://en.wikipedia.org/wiki/Appel_reaction, 검색 요약으로 봄)을 따랐다", steps=[
        step("인이 CCl₄의 Cl을 공격", "Cl에서의 치환",
             [new(f"[P:10]{PH3}", "PPh₃", {10: "nu"}), new("[Cl:11][C:12]([Cl:13])([Cl:14])[Cl:15]", "CCl₄", {11: "e", 12: "lg"}, turn=CCL4)],
             [mol(f"[P+:10]([Cl:11]){PH3}", "Cl–P⁺Ph₃", {10: "e"}), mol("[C-:12]([Cl:13])([Cl:14])[Cl:15]", "⁻CCl₃", {12: "lg"}, turn=CCL3)],
             [(10, 11), ((11, 12), 12)], say="P는 탄소가 아니라 Cl을 공격한다. C–Cl 결합 전자는 탄소에 남는다",
             why="Cl 셋이 음전하를 나누어 가져 ⁻CCl₃가 떨어져 나올 수 있다"),
        step("⁻CCl₃가 알코올의 H⁺를 가져감", "양성자 이동",
             [mol("[C-:12]([Cl:13])([Cl:14])[Cl:15]", "⁻CCl₃ (염기)", {12: "nu"}, turn=CCL3), new("CC(C)=CCC/[C:7]([CH3:8])=[CH:5]/[CH2:2][O:3][H:4]", "geraniol", {4: "h"})],
             [mol("[C:12]([H:4])([Cl:13])([Cl:14])[Cl:15]", "HCCl₃", {4: "h"}), mol("CC(C)=CCC/[C:7]([CH3:8])=[CH:5]/[CH2:2][O-:3]", "alkoxide", {3: "nu"})],
             [(12, 4), ((3, 4), 3)], say="⁻CCl₃가 H⁺를 받아 클로로폼이 되고 산소는 O⁻가 된다"),
        step("O⁻가 인을 공격", "인에서의 치환",
             [mol("CC(C)=CCC/[C:7]([CH3:8])=[CH:5]/[CH2:2][O-:3]", "alkoxide", {3: "nu"}), mol(f"[P+:10]([Cl:11]){PH3}", "Cl–P⁺Ph₃", {10: "e", 11: "lg"})],
             [mol(f"CC(C)=CCC/[C:7]([CH3:8])=[CH:5]/[CH2:2][O:3][P+:10]{PH3}", "RO–P⁺Ph₃"), mol("[Cl-:11]", "Cl⁻", {11: "lg"})],
             [(3, 10), ((10, 11), 11)], say="O–P 결합이 생기고 Cl⁻가 떠난다"),
        step("Cl⁻가 C를 공격", "SN2",
             [mol("[Cl-:11]", "Cl⁻", {11: "nu"}), mol(f"CC(C)=CCC/[C:7]([CH3:8])=[CH:5]/[CH2:2][O:3][P+:10]{PH3}", "RO–P⁺Ph₃", {2: "e"}, turn=(2, 3))],
             [mol("CC(C)=CCC/[C:7]([CH3:8])=[CH:5]/[CH2:2][Cl:11]", "geranyl chloride", {11: "nu"}), mol(f"[O:3]=[P:10]{PH3}", "Ph₃P=O")],
             [(11, 2), ((2, 3), (3, 10))], say="Cl⁻가 O가 붙어 있던 CH₂를 공격한다. 이중결합의 자리와 배열은 그대로다",
             stereo="CH₂라 변화가 보이지 않는다. 입체중심이면 뒤집힌다", why="강한 P=O 결합이 생기고 중성인 Ph₃P=O가 떠난다")]),

    mech("T02-m13", "PPh₃·DEAD·CH₃I로 아이오딘화물 만들기", "PPh₃, DEAD", start="3β-알코올", cond="CH₃I", reactions=["r34", "r35"], page="218",
         source="교재에 없음: 교재는 둘째와 셋째 단계를 그림 하나에 함께 그린다. 여기서는 나눴다", steps=[
        step("인이 DEAD의 질소를 공격", "N=N에 첨가",
             [new(f"[P:10]{PH3}", "PPh₃", {10: "nu"}), new("CCOC(=O)[N:11]=[N:12]C(=O)OCC", "DEAD", {11: "e"})],
             [mol(f"CCOC(=O)[N:11]([P+:10]{PH3})[N-:12]C(=O)OCC", "P⁺–N–N⁻ 중간체")],
             [(10, 11), ((11, 12), 12)], say="P가 N에 붙고 N=N 전자쌍 하나가 다른 N으로 간다",
             why="생긴 음전하를 옆의 C=O가 나누어 가진다"),
        step("N⁻가 알코올의 H⁺를 가져감", "양성자 이동",
             [new("[CH3:21][C@@:22]12CCCC[C@H:23]1C[C@@H:2]([O:3][H:4])CC2", "3β-알코올", {4: "h"}, turn=STEROID),
              mol(f"CCOC(=O)[N:11]([P+:10]{PH3})[N-:12]C(=O)OCC", "P⁺–N–N⁻ 중간체", {12: "nu"})],
             [mol(f"CCOC(=O)[N:11]([P+:10]{PH3})[N:12]([H:4])C(=O)OCC", "P⁺–N–NH 중간체", {4: "h"}), mol("[CH3:21][C@@:22]12CCCC[C@H:23]1C[C@@H:2]([O-:3])CC2", "alkoxide", {3: "nu"})],
             [(12, 4), ((3, 4), 3)], say="N⁻가 염기로 일해 H⁺를 받는다"),
        step("O⁻가 인을 공격", "인에서의 치환",
             [mol("[CH3:21][C@@:22]12CCCC[C@H:23]1C[C@@H:2]([O-:3])CC2", "alkoxide", {3: "nu"}),
              mol(f"CCOC(=O)[N:11]([P+:10]{PH3})[N:12]([H:4])C(=O)OCC", "P⁺–N–NH 중간체", {10: "e", 11: "lg"})],
             [mol(f"[CH3:21][C@@:22]12CCCC[C@H:23]1C[C@@H:2]([O:3][P+:10]{PH3})CC2", "RO–P⁺Ph₃"), mol("CCOC(=O)[N-:11][N:12]([H:4])C(=O)OCC", "질소 음이온", {11: "lg"})],
             [(3, 10), ((10, 11), 11)], say="O–P 결합이 생기고 P–N이 끊긴다. C–O 결합은 그대로다"),
        step("질소 음이온이 CH₃I를 공격", "SN2 (I⁻를 만드는 단계)",
             [mol("CCOC(=O)[N-:11][N:12]([H:4])C(=O)OCC", "질소 음이온", {11: "nu"}), new("[CH3:13][I:14]", "CH₃I", {13: "e", 14: "lg"})],
             [mol("CCOC(=O)[N:11]([CH3:13])[N:12]([H:4])C(=O)OCC", "N-메틸 생성물"), mol("[I-:14]", "I⁻", {14: "lg"})],
             [(11, 13), ((13, 14), 14)], say="N이 메틸화되면서 I⁻가 나온다. 이 I⁻가 다음 단계의 친핵체다"),
        step("I⁻가 C를 뒤에서 공격", "SN2",
             [mol(f"[CH3:21][C@@:22]12CCCC[C@H:23]1C[C@@H:2]([O:3][P+:10]{PH3})CC2", "RO–P⁺Ph₃", {2: "e"}), mol("[I-:14]", "I⁻", {14: "nu"})],
             [mol("[CH3:21][C@@:22]12CCCC[C@H:23]1C[C@H:2]([I:14])CC2", "3α-아이오딘화물", {14: "nu"}), mol(f"[O:3]=[P:10]{PH3}", "Ph₃P=O")],
             [(14, 2), ((2, 3), (3, 10))], say="I⁻가 C에 붙고 C–O 결합 전자는 P=O가 된다", name="Mitsunobu 반응",
             stereo="(S)→(R) 반전: 3β → 3α. 고리의 다른 입체중심은 그대로다", why="강한 P=O 결합이 생기고 중성인 Ph₃P=O가 떠난다")]),

    mech("T02-m14", "Benzoxazolium 시약으로 염화물 만들기", "2-chloro-3-ethylbenzoxazolium BF₄⁻", cond="Et₃N(교재에 없음), CH₂Cl₂, 0 ℃",
         reactions=["r37"], page="219",
         source="교재에 없음: 교재는 고리에 O가 붙은 중간체와 Cl⁻만 그린다. 1-3단계로 나눈 것과 염기 Et₃N은 보충했다"
                "(TCI 실험법 https://www.tcichemicals.com/CA/en/p/C0905). 기질은 스테로이드의 A·B 고리만 그렸다", steps=[
        step("알코올의 산소가 고리의 C2에 붙음", "C=N⁺에 첨가",
             [mol("[CH3:21][C@@:22]12CCCC[C@H:23]1C[C@@H:2]([O:3][H:4])CC2", "3β-알코올", {3: "nu"}, turn=STEROID),
              new("CC[N+:11]1=[C:10]([Cl:12])[O:13]c2ccccc21", "benzoxazolium 시약", {10: "e"})],
             [mol("[CH3:21][C@@:22]12CCCC[C@H:23]1C[C@@H:2]([O+:3]([H:4])[C:10]1([Cl:12])[O:13]c3ccccc3[N:11]1CC)CC2", "첨가 중간체")],
             [(3, 10), ((10, 11), 11)], say="산소의 전자쌍이 C2로 가고 C=N⁺ 전자쌍은 N으로 간다",
             why="C2는 O, N⁺, Cl 사이에 끼어 전자가 몹시 모자란다"),
        step("염기가 H⁺를 받음", "양성자 이동",
             [new("CC[N:15](CC)CC", "Et₃N (염기)", {15: "nu"}),
              mol("[CH3:21][C@@:22]12CCCC[C@H:23]1C[C@@H:2]([O+:3]([H:4])[C:10]1([Cl:12])[O:13]c3ccccc3[N:11]1CC)CC2", "첨가 중간체", {4: "h"})],
             [mol("[CH3:21][C@@:22]12CCCC[C@H:23]1C[C@@H:2]([O:3][C:10]1([Cl:12])[O:13]c3ccccc3[N:11]1CC)CC2", "중성 중간체"), mol("CC[N+:15]([H:4])(CC)CC", "Et₃NH⁺", {4: "h"})],
             [(15, 4), ((3, 4), 3)], say="산소에 남은 H⁺를 아민이 받는다", pka="Et₃NH⁺ 약 11. 양전하를 띤 O에 붙은 H는 이보다 훨씬 강한 산이다"),
        step("N이 전자를 밀어 Cl⁻가 떠남", "이탈",
             [mol("[CH3:21][C@@:22]12CCCC[C@H:23]1C[C@@H:2]([O:3][C:10]1([Cl:12])[O:13]c3ccccc3[N:11]1CC)CC2", "중성 중간체", {11: "nu", 12: "lg"})],
             [mol("[CH3:21][C@@:22]12CCCC[C@H:23]1C[C@@H:2]([O:3][C:10]1=[N+:11](CC)c3ccccc3[O:13]1)CC2", "활성화된 알코올"), mol("[Cl-:12]", "Cl⁻", {12: "lg"})],
             [(11, (11, 10)), ((10, 12), 12)], say="N의 고립전자쌍이 C=N⁺로 돌아오고 Cl⁻가 떨어진다. 이 Cl⁻가 다음 단계의 친핵체다"),
        step("Cl⁻가 C를 뒤에서 공격", "SN2",
             [mol("[CH3:21][C@@:22]12CCCC[C@H:23]1C[C@@H:2]([O:3][C:10]1=[N+:11](CC)c3ccccc3[O:13]1)CC2", "활성화된 알코올", {2: "e"}), mol("[Cl-:12]", "Cl⁻", {12: "nu"})],
             [mol("[CH3:21][C@@:22]12CCCC[C@H:23]1C[C@H:2]([Cl:12])CC2", "3α-염화물", {12: "nu"}), mol("[O:3]=[C:10]1[N:11](CC)c2ccccc2[O:13]1", "3-ethylbenzoxazolinone")],
             [(12, 2), ((2, 3), (3, 10)), ((10, 11), 11)], say="Cl⁻가 C에 붙고, C–O 전자는 C=O가 되고, C=N⁺ 전자는 N으로 돌아간다",
             stereo="(S)→(R) 반전: 3β → 3α. 고리의 다른 입체중심은 그대로다", why="중성인 3-ethylbenzoxazolinone이 떠난다")]),

    mech("T02-m15", "Tosylate를 만들고 Br⁻로 치환하기", "1) TsCl, pyridine", cond="2) LiBr", reactions=["r40"], page="219-220",
         source="교재에 없음: 220쪽은 첫 반응의 반응식만 싣는다. 단계 나눔, 기질, LiBr 치환은 보충한 것이다(219쪽의 LiCl 예와 같은 방식)", steps=[
        step("알코올의 산소가 황을 공격", "황에서의 치환",
             [mol(f"{S_BU}[O:3][H:4]", "(S)-2-butanol", {3: "nu"}), new("[Cl:11][S:9](=O)(=O)c1ccc(C)cc1", "TsCl", {9: "e", 11: "lg"})],
             [mol(f"{S_BU}[O+:3]([H:4])[S:9](=O)(=O)c1ccc(C)cc1", "양성자가 남은 중간체"), mol("[Cl-:11]", "Cl⁻", {11: "lg"})],
             [(3, 9), ((9, 11), 11)], say="O–S 결합이 생기고 Cl⁻가 떠난다. 끊긴 것은 S–Cl이고 C–O는 그대로다"),
        step("Pyridine이 H⁺를 받음", "양성자 이동",
             [mol(f"{S_BU}[O+:3]([H:4])[S:9](=O)(=O)c1ccc(C)cc1", "양성자가 남은 중간체", {4: "h"}), new(PYR, "pyridine (염기)", {15: "nu"})],
             [mol(f"{S_BU}[O:3][S:9](=O)(=O)c1ccc(C)cc1", "(S)-tosylate"), mol(PYRH, "pyridinium", {4: "h"})],
             [(15, 4), ((3, 4), 3)], say="H⁺가 빠져 tosylate가 완성된다", pka="pyridinium 약 5",
             stereo="C의 결합이 하나도 끊기지 않아 배열은 (S) 그대로다"),
        step("Br⁻가 C를 뒤에서 공격", "SN2",
             [new("[Br-:16]", "Br⁻ (LiBr)", {16: "nu"}), mol(f"{S_BU}[O:3][S:9](=O)(=O)c1ccc(C)cc1", "(S)-tosylate", {2: "e", 3: "lg"}, turn=(2, 3))],
             [mol(f"{R_BU}[Br:16]", "(R)-2-bromobutane", {16: "nu"}, turn=(16, 2)), mol("[O-:3][S:9](=O)(=O)c1ccc(C)cc1", "TsO⁻", {3: "lg"})],
             [(16, 2), ((2, 3), 3)], say="Br⁻가 들어오고 TsO⁻가 C–O 결합 전자를 가지고 떠난다",
             stereo="(S)→(R) 반전", why="TsO⁻는 음전하를 산소 세 개가 나누어 가져 안정하다")]),

    mech("T02-m16", "알릴 알코올을 자리 옮김 없이 염화물로", "1) MeLi  2) p-TsCl", cond="3) LiCl", reactions=["r38", "r41"], page="219-220",
         source="교재에 없음: 교재는 시약과 중간체 tosylate만 그린다. 화살표는 보충한 것이다", steps=[
        step("MeLi가 H⁺를 가져감", "양성자 이동",
             [mol("[CH3:6][C:7]([CH3:8])=[CH:5][CH2:2][O:3][H:4]", "3-methyl-2-buten-1-ol", {4: "h"}), new("[CH3:11][Li:12]", "MeLi (센 염기)", {11: "nu"})],
             [mol("[CH3:6][C:7]([CH3:8])=[CH:5][CH2:2][O-:3]", "alkoxide", {3: "nu"}), mol("[CH3:11][H:4]", "CH₄", {4: "h"}), mol("[Li+:12]", "Li⁺")],
             [((12, 11), 4), ((3, 4), 3)], say="C–Li 결합 전자가 H⁺를 잡아 메테인이 되고 ROLi가 남는다",
             pka="ROH 약 16 · CH₄ 약 50. 차이가 커서 완전히 넘어간다"),
        step("O⁻가 황을 공격", "황에서의 치환",
             [mol("[CH3:6][C:7]([CH3:8])=[CH:5][CH2:2][O-:3]", "alkoxide", {3: "nu"}), new("[Cl:13][S:9](=O)(=O)c1ccc(C)cc1", "TsCl", {9: "e", 13: "lg"})],
             [mol("[CH3:6][C:7]([CH3:8])=[CH:5][CH2:2][O:3][S:9](=O)(=O)c1ccc(C)cc1", "알릴 tosylate"), mol("[Cl-:13]", "Cl⁻", {13: "lg"})],
             [(3, 9), ((9, 13), 13)], say="O–S 결합이 생기고 Cl⁻가 떠난다. 이미 H가 없으므로 따로 염기가 필요 없다"),
        step("Cl⁻가 CH₂를 공격", "SN2",
             [new("[Cl-:14]", "Cl⁻ (LiCl)", {14: "nu"}), mol("[CH3:6][C:7]([CH3:8])=[CH:5][CH2:2][O:3][S:9](=O)(=O)c1ccc(C)cc1", "알릴 tosylate", {2: "e", 3: "lg"}, turn=(2, 3))],
             [mol("[CH3:6][C:7]([CH3:8])=[CH:5][CH2:2][Cl:14]", "1-chloro-3-methyl-2-butene", {14: "nu"}), mol("[O-:3][S:9](=O)(=O)c1ccc(C)cc1", "TsO⁻", {3: "lg"})],
             [(14, 2), ((2, 3), 3)], say="Cl⁻가 O가 붙어 있던 CH₂를 공격한다. 이중결합은 움직이지 않는다",
             why="CH₂는 덜 막혔고, 반대쪽 끝 탄소에는 메틸이 둘 있어 막혀 있다")]),

    mech("T02-m17", "Triflate 만들기", "(CF₃SO₂)₂O", cond="pyridine", reactions=["r42"], page="220",
         source="교재에 없음: 220쪽은 반응식만 싣는다. 단계와 기질 1-butanol은 보충한 것이다", steps=[
        step("알코올의 산소가 황을 공격", "황에서의 치환",
             [mol("[CH3:1]CC[CH2:2][O:3][H:4]", "1-butanol", {3: "nu"}), new("FC(F)(F)[S:9](=O)(=O)[O:11][S:12](=O)(=O)C(F)(F)F", "Tf₂O", {9: "e", 11: "lg"})],
             [mol("[CH3:1]CC[CH2:2][O+:3]([H:4])[S:9](=O)(=O)C(F)(F)F", "양성자가 남은 중간체"), mol("[O-:11][S:12](=O)(=O)C(F)(F)F", "TfO⁻", {11: "lg"})],
             [(3, 9), ((9, 11), 11)], say="O–S 결합이 생기고 TfO⁻가 떠난다", why="TfO⁻는 음전하가 산소 셋에 퍼지고 CF₃가 전자를 당겨 매우 안정하다"),
        step("Pyridine이 H⁺를 받음", "양성자 이동",
             [mol("[CH3:1]CC[CH2:2][O+:3]([H:4])[S:9](=O)(=O)C(F)(F)F", "양성자가 남은 중간체", {4: "h"}), new(PYR, "pyridine (염기)", {15: "nu"})],
             [mol("[CH3:1]CC[CH2:2][O:3][S:9](=O)(=O)C(F)(F)F", "butyl triflate"), mol(PYRH, "pyridinium", {4: "h"})],
             [(15, 4), ((3, 4), 3)], say="H⁺가 빠져 triflate가 완성된다", pka="pyridinium 약 5")]),
]

cards = {
    "시약": ("시약의 어디가 전자를 받는가", [
        mol("[S:1](=O)(Cl)Cl", "SOCl₂", {1: "e"}), mol("[P:1](Br)(Br)Br", "PBr₃", {1: "e"}),
        mol("O=C1CCC(=O)N1[Br:1]", "NBS", {1: "e"}), mol("CCOC(=O)[N:1]=[N:2]C(=O)OCC", "DEAD", {1: "e"}),
        mol("CC[N+]1=[C:1](Cl)Oc2ccccc21", "2-chloro-3-ethylbenzoxazolium", {1: "e"}),
        mol("Cc1ccc(cc1)[S:1](=O)(=O)Cl", "TsCl", {1: "e"}), mol("C[S:1](=O)(=O)Cl", "MsCl", {1: "e"}),
        mol("FC(F)(F)[S:1](=O)(=O)OS(=O)(=O)C(F)(F)F", "Tf₂O", {1: "e"})]),
    "활성화": ("산소를 고쳐 놓은 모습: 빨강은 공격받는 C, 초록은 C–O 전자를 가지고 떠나는 O", [
        mol("*[CH2:1][O+:2]([H])[H]", "HX", {1: "e", 2: "lg"}, turn=(1, 2)), mol("*[CH2:1][O:2]S(=O)Cl", "SOCl₂", {1: "e", 2: "lg"}, turn=(1, 2)),
        mol("*[CH2:1][O:2][P+]([H])(O*)O*", "PBr₃", {1: "e", 2: "lg"}, turn=(1, 2)),
        mol("*[CH2:1][O:2][P+](c1ccccc1)(c1ccccc1)c1ccccc1", "PPh₃ 계열", {1: "e", 2: "lg"}, turn=(1, 2)),
        mol("*[CH2:1][O:2]C1=[N+](CC)c2ccccc2O1", "benzoxazolium", {1: "e", 2: "lg"}, turn=(1, 2)),
        mol("*[CH2:1][O:2]S(=O)(=O)c1ccc(C)cc1", "TsCl (tosylate)", {1: "e", 2: "lg"}, turn=(1, 2))]),
}

# ── 지도 ── 확인 안 된 r08(불활성 용매의 입체)은 넣지 않는다
A, AL, CL, BR = "알코올", "알릴 알코올", "염화 알킬", "브로민화 알킬"
cells = [
    cell(A, CL, "할로젠화 수소", "HCl (일차·이차는 고온 또는 ZnCl₂)", ["r01", "r02", "r03", "r04"],
         "삼차와 벤질에서 잘된다. 센산 조건이고 재배열·제거가 따라올 수 있다"),
    cell(A, CL, "황 시약", "SOCl₂ (흔히 pyridine을 함께)", ["r05", "r06", "r07", "r09"],
         "일차·이차에 가장 흔히 쓴다. pyridine을 넣으면 반전 (교재에 없음)"),
    cell(A, CL, "황 시약", "SOCl₂, dioxane", ["r10"], "두 번 뒤집혀 유지"),
    cell(A, CL, "PPh₃ 계열", "PPh₃ + CCl₄ 또는 hexachloroacetone", ["r28", "r32", "r33"], "온화하다. 반전"),
    cell(A, CL, "고리 시약", "2-chloro-3-ethylbenzoxazolium", ["r37"], "온화하다. 반전"),
    cell(A, BR, "황 시약", "SOBr₂", ["r12"], "PBr₃보다 덜 쓴다"),
    cell(A, BR, "할로젠화 인", "PBr₃", ["r13", "r14", "r15", "r16", "r18", "r19"],
         "주로 반전. HBr이 나와 센산 조건이 된다. 가지가 많으면 재배열"),
    cell(A, BR, "PPh₃ 계열", "PPh₃ + Br₂, NBS 또는 tetrabromocyclohexadienone", ["r20", "r21", "r22", "r23", "r25"], "온화하다. 반전"),
    cell(A, "아이오딘화 알킬", "PPh₃ 계열", "PPh₃ + I₂, imidazole", ["r24"], "온화하다"),
    cell(A, "아이오딘화 알킬", "Mitsunobu", "PPh₃ + DEAD, CH₃I", ["r34", "r35"], "온화하다. 반전"),
    cell(A, "알킬 azide", "Mitsunobu", "PPh₃ + DEAD, N₃⁻", ["r36"], "반전. 할로젠 말고 다른 친핵체도 들어간다"),
    cell(A, "trialkyl phosphite", "할로젠화 인", "PBr₃, HBr을 중화할 아민", ["r17"], "양성자화가 안 되면 여기서 멈춘다. 늘 멈추지는 않는다"),
    cell(A, "설폰산 에스터", "설폰일 염화물", "R¹SO₂Cl, pyridine (TsCl, MsCl 등)", ["r40"], "C–O가 안 끊겨 배열 유지 (교재에 없음)"),
    cell(A, "설폰산 에스터", "ROLi를 거쳐", "1) MeLi 또는 n-BuLi  2) R¹SO₂Cl", ["r41"], "C–O가 안 끊겨 배열 유지 (교재에 없음)"),
    cell(A, "설폰산 에스터", "설폰산 무수물", "(CF₃SO₂)₂O, pyridine 또는 trialkylamine", ["r42"], "Triflate. 특히 잘 떠나는 이탈기"),
    cell(AL, "자리가 옮겨진 알릴 염화물", "황 시약", "SOCl₂, Et₂O", ["r11"], "이중결합 자리가 옮겨 간다"),
    cell(AL, "자리를 지킨 알릴 염화물", "설폰산 에스터를 거쳐", "1) 설폰산 에스터로  2) LiCl", ["r38", "r39"], "자리 옮김을 피하는 길"),
    cell(AL, "자리를 지킨 알릴 염화물", "PPh₃ 계열", "PPh₃ + CCl₄", ["r26", "r27"], "책의 두 예에서는 자리가 그대로다"),
    cell("엔올", "Vinyl halide", "PPh₃ 계열", "PPh₃ + CCl₄, CBr₄ 또는 I₂", ["r29", "r30", "r31"], "sp² 탄소라 SN2로 설명할 수 없다 (교재에 없음)"),
]
nodes = {A: "*O", CL: "*Cl", BR: "*Br", "아이오딘화 알킬": "*I", "알킬 azide": "*N=[N+]=[N-]", "trialkyl phosphite": "*OP(O*)O*",
         "설폰산 에스터": "*OS([1*])(=O)=O", AL: "*C(O)C=C", "자리가 옮겨진 알릴 염화물": "*/C=C/CCl",
         "자리를 지킨 알릴 염화물": "*C(Cl)C=C", "엔올": "*C(O)=C*", "Vinyl halide": "*C(Cl)=C*"}

# ── 비교표 ── md 로 나가므로 아래첨자는 <sub>
SN1, SN2, NB = "S<sub>N</sub>1", "S<sub>N</sub>2", "`교재에 없음`"
compare = [
    table("비교: OH를 Cl로", ["시약", "산소가 바뀐 모습", "입체중심에서 반응하면", "조건", "살필 점"], [
        ["HCl (ZnCl₂)", "R–OH₂⁺, 또는 아연에 붙은 산소", f"{SN1}이면 섞임 ({NB})", "센산", "재배열과 제거. 산에 약한 작용기가 있으면 못 씀"],
        ["SOCl₂ + pyridine", "RO–S(=O)Cl", f"반전 ({NB}: 교재는 불활성 용매로 설명)", "HCl을 pyridine이 잡음", "알릴 알코올은 이중결합 자리가 옮겨 갈 수 있음"],
        ["SOCl₂ + dioxane", "RO–S(=O)Cl, 이어서 oxonium 중간체", "유지 (반전 두 번)", "HCl이 나옴", "유지라고 해서 한 번에 들어간 것이 아님"],
        ["PPh₃ + CCl₄", "RO–P⁺Ph₃", "반전", "온화함", "Ph₃P=O가 함께 나옴"],
        ["2-chloro-3-ethylbenzoxazolium", "고리에 붙은 산소", "반전", "온화함 (0 ℃)", "3-ethylbenzoxazolinone이 함께 나옴"],
        ["설폰산 에스터를 만든 뒤 LiCl", "RO–SO₂R¹", f"반전 (만들 때 유지, LiCl에서 반전) ({NB})", "두 단계", "알릴 알코올에서 자리 옮김을 피할 때 씀"],
    ]),
    table("비교: OH를 Br로", ["시약", "산소가 바뀐 모습", "입체중심에서 반응하면", "조건", "살필 점"], [
        ["HBr (ZnBr₂)", "R–OH₂⁺, 또는 아연에 붙은 산소", f"{SN1}이면 섞임 ({NB})", "센산", "재배열과 제거"],
        ["PBr₃", "양성자화된 P(OR)₃", "주로 반전. 2-butanol에서 10-13% 라세미화", "센산 (HBr이 나옴)", "보통의 ether는 남음. 가지가 많으면 재배열"],
        ["PPh₃ + Br₂, NBS 등", "RO–P⁺Ph₃", "반전", "온화함", "PPh₃만으로는 반응하지 않고 짝 시약이 있어야 함"],
    ]),
    table("비교: PBr₃와 PPh₃ + Br₂", ["견줄 점", "PBr₃", "PPh₃ + Br₂"], [
        ["인은 처음에", "친전자체. 알코올의 산소가 바로 공격", "친핵체. Br₂를 먼저 공격해 Ph₃PBr₂가 됨"],
        ["인에 붙는 RO", "세 개까지", "한 개"],
        ["C–O를 끊기 전에", "HBr이 인을 양성자화해야 함", f"이미 P⁺라서 양성자화가 필요 없음 ({NB})"],
        ["남는 인 화합물", "H₃PO₃", "Ph₃P=O"],
        ["산에 약한 작용기", "맞지 않음", "더 온화해서 이쪽을 고름. HBr은 한 분자 나옴"],
    ]),
    table("비교: 설폰산 에스터의 종류", ["이름", "R¹", "만드는 시약", "언제 쓰나"], [
        ["tosylate (OTs)", "4-methylphenyl", "TsCl, pyridine", "주로 쓰는 것"],
        ["mesylate (OMs)", "CH₃", "CH₃SO₂Cl, pyridine", "주로 쓰는 것"],
        ["brosylate (OBs)", "4-bromophenyl", "해당 설폰일 염화물, pyridine", "특히 좋은 이탈기가 있어야 할 때"],
        ["nosylate (ONs)", "4-nitrophenyl", "해당 설폰일 염화물, pyridine", "특히 좋은 이탈기가 있어야 할 때"],
        ["triflate (OTf)", "CF₃", "(CF₃SO₂)₂O, pyridine 또는 trialkylamine", "특히 좋은 이탈기가 있어야 할 때. 209쪽 표에서 가장 빠름"],
    ]),
]

# ── 문항 재료 ── 확인할_것.md 1-13 은 묻지 않는다. 구조와 반응식은 되도록 위 reactions 에서 꺼내 쓴다.
RX = {r["id"]: r for r in reactions}
TSO, PPH3 = "OS(=O)(=O)c1ccc(C)cc1", "[P+](c1ccccc1)(c1ccccc1)c1ccccc1"


def S(smi):
    return f"[[smi:{smi}]]"


def made(rid, ask="주로 생기는 것은?", above=""):
    """반응 rid 의 생성물을 묻는 반응식."""
    r = RX[rid]
    return f"{ask}\n[[rxn:{r['start']}>>?|{above or r['reagent']}" + (f"|{r['cond']}]]" if r["cond"] else "]]")


def start(rid, ask="출발물은?"):
    r = RX[rid]
    return f"{ask} 시약은 {r['reagent']}이고 생성물은 아래와 같다.\n{S(r['product'])}"


def how(rid, ask="알맞은 시약은?"):
    r = RX[rid]
    return f"{ask}\n[[rxn:{r['start']}>>{r['product']}|?]]"


def pics(*w):
    return [(S(s), why) for s, why in w]


NOTB = "교재에 없음"
concepts = [
    concept("c1", "알코올의 산소는 H⁺, S, P 같은 것이 붙어 모습이 바뀐 뒤에야 잘 떠난다", "알코올에 센 친핵체를 넣으면 산소가 HO⁻로 쉽게 떠난다",
            "HO⁻는 센 염기라 이탈기로 나쁘다. 그래서 시약이 산소부터 고쳐 놓는다", "211"),
    concept("c2", "HX 방법은 삼차 알코올에서 빠르지만 산에 안정한 화합물에만 쓸 수 있다", "HX 방법은 삼차 알코올에서 빠르고 산에 약한 작용기가 있어도 쓸 수 있다",
            "분자 전체가 센산에 잠기므로 산에 약한 작용기가 함께 망가진다", "211-212"),
    concept("c3", "SOCl₂와 알코올이 알킬 클로로설파이트가 될 때 C–O 결합은 그대로 있다", "SOCl₂와 알코올이 알킬 클로로설파이트가 될 때 C–O 결합이 끊긴다",
            "산소가 황을 공격하고 S–Cl이 끊긴다. C–O는 그다음에 탄소가 공격받을 때 끊긴다", "213"),
    concept("c4", "Dioxane 속의 SOCl₂ 반응은 반전이 두 번 일어나 처음 배열로 돌아온다", "Dioxane 속의 SOCl₂ 반응은 Cl⁻가 산소 쪽에서 한 번 공격해 배열이 유지된다",
            "dioxane이 뒤에서 한 번, Cl⁻가 다시 뒤에서 한 번 공격한다", "214"),
    concept("c5", "PBr₃ 반응에서는 HBr이 phosphite를 양성자화해야 Br⁻가 알킬기를 공격한다", "PBr₃ 반응에서는 HBr을 모두 없애야 Br⁻가 phosphite의 알킬기를 공격한다",
            "P(OR)₃ 그대로는 잘 떠나지 않고, 양성자화된 뒤에 알킬기가 공격받는다", "215"),
    concept("c6", "PBr₃는 주로 반전을 일으키지만 라세미화와 재배열이 조금 섞일 수 있다", "PBr₃는 완전한 반전만 일으키고 라세미화와 재배열은 일어나지 않는다",
            "2-butanol에서도 일부가 라세미화되고, 가지가 많으면 재배열이 는다", "215"),
    concept("c7", "PPh₃ 계열은 짝 시약이 달라도 모두 alkoxyphosphonium 이온(RO–P⁺Ph₃)을 거친다", "PPh₃ 계열은 모두 알코올의 탄소가 인에 바로 붙은 이온(R–P⁺Ph₃)을 거친다",
            "인에 붙는 것은 알코올의 산소다. 그래서 Ph₃P=O가 떠날 수 있다", "215-218"),
    concept("c8", "PPh₃의 인은 친핵체여서 짝 시약이 있어야 알코올의 산소를 받아들인다", "PPh₃의 인은 친전자체여서 짝 시약이 없어도 알코올의 산소를 받아들인다",
            "짝 시약이 인의 전자쌍을 받아 가서 인을 친전자체로 바꾼다", "216-218"),
    concept("c9", "PBr₃ 방법에서 C–O 결합을 끊는 원동력은 센 P=O 결합이 생기는 것이다", "PBr₃ 방법에서 C–O 결합을 끊는 원동력은 센 P–Br 결합이 생기는 것이다",
            "알킬기가 떨어질 때마다 인과 산소 사이가 P=O가 된다. P–Br은 오히려 끊기는 결합이다", "215"),
    concept("c10", "Mitsunobu 반응은 친핵체를 바꾸면 할로젠화물 말고 다른 작용기도 만든다", "Mitsunobu 반응은 친핵체를 바꾸어도 할로젠화물 한 가지만 만든다",
            "중간체 RO–P⁺Ph₃를 azide, carboxylate, arylsulfonate, sulfonamide도 공격한다", "218"),
    concept("c11", "알코올을 설폰산 에스터로 만들 때 입체중심의 배열은 유지된다", "알코올을 설폰산 에스터로 만들 때 입체중심의 배열은 반전된다",
            "알코올의 산소가 황을 공격하므로 탄소의 결합은 하나도 끊기지 않는다", NOTB),
    concept("c12", "알릴 알코올은 설폰산 에스터로 바꾼 뒤 치환하면 이중결합의 자리를 지키기 쉽다", "알릴 알코올은 설폰산 에스터를 거치지 않고 직접 할로젠화해야 이중결합의 자리를 지킨다",
            "직접 할로젠화하면 이중결합 자리가 옮겨 간 생성물이 나올 수 있다", "219"),
]

facts = [
    # ── ① 변환 ──
    fact("a01", "①", made("r01"), S("CC1(Cl)CCCCC1"), pics(
        ("CC1=CCCCC1", "센산이면 언제나 제거가 이긴다고 봄"), ("CC1CCCCC1Cl", "Cl이 이웃 탄소에 붙는다고 봄"),
        ("ClCC1CCCCC1", "Cl이 메틸기 탄소에 붙는다고 봄"), ("CCOC1(C)CCCCC1", "용매인 ether가 친핵체로 들어간다고 봄")),
        "삼차 알코올은 HCl 기체와 빠르게 반응해 OH 자리에 Cl이 들어간다", "211-212", "r01", "c2"),
    fact("a02", "①", made("r03"), S("COc1ccc(CCl)cc1"), pics(
        ("COc1ccc(CO)cc1Cl", "HCl이 벤젠 고리를 염소화한다고 봄"), ("OCc1ccc(Cl)cc1", "메톡시기가 Cl로 바뀐다고 봄"),
        ("COc1ccc(C)cc1", "벤질 자리가 환원된다고 봄"), ("COc1ccc(C=O)cc1", "벤질 알코올이 산화된다고 봄")),
        "벤질 알코올은 일차여도 진한 염산으로 염화물이 된다", "211-212", "r03", "c2"),
    fact("a03", "①", made("r05"), S("CSCCCl"), pics(
        ("OCCCl", "황 쪽이 이탈기로 떠난다고 봄"), ("CS(=O)CCO", "SOCl₂가 황을 산화한다고 봄"),
        ("CSC=C", "치환 대신 제거가 일어난다고 봄"), ("CSCCS(=O)Cl", "탄소가 황에 바로 붙는다고 봄")),
        "OH만 Cl로 바뀌고 sulfide는 그대로 남는다", "213", "r05", "c3"),
    fact("a04", "①", made("r06"), S("O=C(c1ccccc1)C(Cl)c1ccccc1"), pics(
        ("OC(c1ccccc1)C(Cl)(Cl)c1ccccc1", "SOCl₂가 케톤을 공격한다고 봄"), ("O=C(c1ccccc1)C(=O)c1ccccc1", "알코올이 산화된다고 봄"),
        ("O=C(Cc1ccccc1)c1ccccc1", "OH가 H로 환원된다고 봄"), ("O=C(Cl)c1ccccc1", "두 탄소 사이가 끊긴다고 봄")),
        "OH만 Cl로 바뀌고 케톤은 남는다", "213", "r06", "c3"),
    fact("a05", "①", made("r07"), S("ClCC1CCCO1"), pics(
        ("OCC(O)CCCCl", "고리 ether가 먼저 열린다고 봄"), ("ClCC(Cl)CCCCl", "C–O 결합이 모두 C–Cl이 된다고 봄"),
        ("C=C1CCCO1", "pyridine이 제거를 일으킨다고 봄"), ("ClC1CCCCO1", "고리가 넓어지며 재배열한다고 봄")),
        "일차 OH만 Cl로 바뀌고 고리 ether는 남는다", "213", "r07", "c3"),
    fact("a06", "①", made("r11"), S(RX["r11"]["product"]), pics(
        ("C=C(C)CCC(Cl)C(=C)C", "알릴 알코올에서도 Cl이 OH 자리에 들어간다고 봄"), ("CC(C)(Cl)CCC(O)C(=C)C", "떨어져 있는 이중결합에 HCl이 첨가된다고 봄"),
        ("C=C(C)CC/C=C(C)/CO", "OH가 자리만 옮기고 남는다고 봄"), ("C=C(C)CCC(=O)C(=C)C", "알릴 알코올이 산화된다고 봄")),
        "알릴 클로로설파이트에서 Cl이 이중결합 끝 탄소에 붙고 이중결합 자리가 옮겨 간다", "214", "r11", "c12"),
    fact("a07", "①", made("r12"), S("CCN(CC)CCCCC(C)Br"), pics(
        ("CCN(CC)CCCC=CC", "치환 대신 제거가 일어난다고 봄"), ("CCN(CC)CCCCC(C)OS(=O)Br", "중간체에서 멈춘다고 봄"),
        ("CCN(CC)CCCCC(C)=O", "이차 알코올이 케톤으로 산화된다고 봄"), ("CCN(CC)CCCCC(C)Cl", "SOBr₂를 SOCl₂로 잘못 읽음")),
        "SOBr₂는 SOCl₂와 같은 일을 하고 Br를 넣는다", "214", "r12", "c3"),
    fact("a08", "①", made("r13"), S("CC(C)CBr"), pics(
        ("CC(C)(C)Br", "탄소양이온을 거쳐 모두 재배열한다고 봄"), ("CC(C)=C", "제거가 주로 일어난다고 봄"),
        ("CCC(C)Br", "메틸기가 옮겨 간다고 봄"), ("CC(C)COP(OCC(C)C)OCC(C)C", "HBr이 있는데도 phosphite에서 멈춘다고 봄")),
        "Br⁻가 일차 탄소를 공격해 OH 자리에 Br가 들어간다", "214", "r13", "c5"),
    fact("a09", "①", made("r14", above="PBr₃ (충분한 양)"), S("BrCC(CBr)(CBr)CBr"), pics(
        ("OCC(CO)(CO)CBr", "OH 하나만 바뀐다고 봄"), ("OCC(CBr)(CBr)CBr", "PBr₃의 Br가 셋이니 세 개만 바뀐다고 봄"),
        ("BrCC1(CBr)COC1", "남은 OH끼리 ether 고리를 만든다고 봄"), ("CC(CBr)(CBr)CBr", "OH 하나가 H로 환원된다고 봄")),
        "네 OH가 모두 일차이고 같은 처지라 시약이 충분하면 모두 바뀐다", "214", "r14", "c5"),
    fact("a10", "①", made("r26"), S(RX["r26"]["product"]), pics(
        ("C=CC(C)(Cl)CCC=C(C)C", "알릴 자리에서 이중결합이 옮겨 간다고 봄"), ("CC(C)=CCC/C(C)=C\\CCl", "이중결합의 E 배열이 Z로 바뀐다고 봄"),
        ("CC(C)=CCC/C(C)=C/C(Cl)(Cl)Cl", "CCl₃가 탄소에 붙는다고 봄"), ("CC(C)(Cl)CCC/C(C)=C/CO", "HCl이 다른 이중결합에 첨가된다고 봄")),
        "이 예에서는 OH가 Cl로 바뀌고 이중결합의 자리와 배열이 그대로다", "217", "r26", "c7"),
    fact("a11", "①", made("r29"), S("O=C1C=C(Cl)CCC1"), pics(
        ("O=C1C(Cl)=C(O)CCC1", "엔올의 탄소가 Cl을 받는다고 봄"), ("ClC1=CC(Cl)=CCC1", "카보닐의 산소까지 바뀐다고 봄"),
        ("O=C1C=C(C(Cl)(Cl)Cl)CCC1", "CCl₃가 탄소에 붙는다고 봄"), ("O=C1C=CCCC1", "OH가 H로 환원된다고 봄")),
        "엔올의 OH가 Cl로 바뀌어 vinyl halide가 된다. 카보닐은 남는다", "217", "r29"),
    fact("a12", "①", made("r38"), S("CC(C)=CCCl"), pics(
        ("C=CC(C)(C)Cl", "이중결합 자리가 옮겨 간다고 봄"), ("CC(C)=CCC", "MeLi의 메틸기가 OH를 밀어낸다고 봄"),
        ("CC(C)=CCOC", "산소에 메틸기가 붙는다고 봄"), ("CC(C)=CC" + TSO, "LiCl이 tosylate를 치환하지 못한다고 봄")),
        "ROLi → 알릴 tosylate → Cl⁻의 치환. 이중결합은 제자리에 있다", "219", "r38", "c12"),
    fact("a13", "①", "아민이 HBr을 중화해 반응이 중간에서 멈출 때, ethanol과 PBr₃에서 생기는 인 화합물은?", S("CCOP(OCC)OCC"), pics(
        ("CCOP(=O)(OCC)OCC", "phosphite와 phosphate를 혼동함"), ("O=[PH](O)O", "알킬기가 모두 떨어진 마지막 물질과 혼동함"),
        ("CCP(CC)CC", "탄소가 인에 바로 붙는다고 봄"), ("CCP(=O)(OCC)OCC", "C–P 결합이 생긴 phosphonate와 혼동함")),
        "산소가 인을 세 번 공격해 P(OR)₃, trialkyl phosphite가 된다. 양성자화가 안 되면 알킬기가 공격받지 않는다", "215", "r17", "c5"),
    fact("a14", "①", "주로 생기는 것은?\n[[rxn:CCCCO>>?|p-TsCl|pyridine]]", S("CCCC" + TSO), pics(
        ("CCCCS(=O)(=O)c1ccc(C)cc1", "탄소가 황에 바로 붙는다고 봄"), ("CCCCOS(=O)c1ccc(C)cc1", "S=O가 하나인 에스터와 혼동함"),
        ("CCCCOc1ccc(C)cc1", "산소가 벤젠 고리를 공격한다고 봄"), ("CCCCOCCCC", "알코올끼리 ether가 된다고 봄")),
        "알코올의 산소가 황을 공격하고 Cl⁻가 떠나 tosylate가 된다", "219-220", "r40", "c11"),
    fact("a15", "①", "주로 생기는 것은?\n[[rxn:CCCCO>>?|(CF₃SO₂)₂O|pyridine]]", S("CCCCOS(=O)(=O)C(F)(F)F"), pics(
        ("CCCCC(F)(F)F", "CF₃가 탄소에 붙는다고 봄"), ("CCCCOC(=O)C(F)(F)F", "trifluoroacetic anhydride와 혼동함"),
        ("CCCCOS(=O)(=O)C", "mesylate와 혼동함"), ("CCCCF", "F⁻가 나와 치환한다고 봄")),
        "무수물의 황을 알코올의 산소가 공격해 triflate가 된다", "220", "r42", "c11"),
    fact("a16", "①", how("r20"), "Br₂, PPh₃", [
        ("Br₂", "PPh₃ 없이도 OH가 Br로 바뀐다고 봄"), ("PPh₃", "Br를 내는 시약이 빠진 것을 놓침"),
        ("NaBr", "HO⁻가 그대로 떠난다고 봄"), ("NBS, 빛", "알릴 자리를 라디칼로 브로민화하는 조건과 혼동함")],
        "PPh₃와 Br₂가 Ph₃PBr₂가 되고, 알코올의 산소가 인에 붙은 뒤 Br⁻가 탄소를 공격한다", "216-217", "r20", "c8"),
    fact("a17", "①", how("r30"), "CBr₄, PPh₃", [
        ("CCl₄, PPh₃", "할로젠의 종류를 놓침"), ("CH₃I, PPh₃, DEAD", "I가 들어가는 조건과 혼동함"),
        ("CBr₄", "PPh₃ 없이도 산소가 떠난다고 봄"), ("NaBr", "엔올의 OH가 HO⁻로 떠난다고 봄")],
        "PPh₃와 CBr₄는 엔올의 OH도 Br로 바꾸어 vinyl bromide를 만든다", "217", "r30"),
    fact("a18", "①", how("r24"), "I₂, PPh₃, imidazole", [
        ("I₂, imidazole", "PPh₃가 산소를 활성화하는 것을 놓침"), ("CH₃I, imidazole", "CH₃I만으로 OH가 I로 바뀐다고 봄"),
        ("NaI, 아세톤", "HO⁻가 그대로 떠난다고 봄"), ("PPh₃, imidazole", "I를 내는 시약이 빠진 것을 놓침")],
        "I₂가 PPh₃를 활성화하고 I⁻가 탄소를 공격한다. 케톤과 피롤 고리는 남는다", "216", "r24", "c8"),
    fact("a19", "①", start("r28"), S("COc1cccc(CO)c1"), pics(
        ("COc1cccc(C)c1", "벤질 자리의 라디칼 염소화와 혼동함"), ("COc1cccc(C=O)c1", "알데하이드도 같은 시약으로 CH₂Cl이 된다고 봄"),
        ("COc1cccc(C(=O)O)c1", "카복실산도 CH₂Cl이 된다고 봄"), ("COc1cccc(COC)c1", "ether의 C–O도 바뀐다고 봄")),
        "PPh₃와 CCl₄는 알코올의 OH를 Cl로 바꾼다. 탄소의 산화 단계는 그대로다", "217", "r28", "c7"),
    fact("a20", "①", start("r39"), S("CCCC(=CCO)CCC"), pics(
        ("CCCC(=CCCO)CCC", "탄소 수가 하나 줄어든다고 봄"), ("CCCC(CCO)CCC", "이중결합이 새로 생긴다고 봄"),
        ("CCCC(=CC=O)CCC", "알데하이드가 바로 염화물이 된다고 봄"), ("CCCC(=CCOC)CCC", "ether가 CH₃SO₂Cl과 반응한다고 봄")),
        "OH가 mesylate가 되고 Cl⁻가 그 자리를 치환한다. 이중결합은 제자리에 있다", "219", "r39", "c12"),
    # ── ② 시약 ──
    fact("b01", "②", "Thionyl chloride의 구조는?", S("O=S(Cl)Cl"), pics(
        ("O=S(=O)(Cl)Cl", "sulfuryl chloride와 혼동함"), ("ClSCl", "S=O를 빠뜨림"), ("O=P(Cl)(Cl)Cl", "POCl₃와 혼동함"), ("CS(=O)(=O)Cl", "methanesulfonyl chloride와 혼동함")),
        "SOCl₂는 S=O 하나와 S–Cl 둘이다", "212"),
    fact("b02", "②", f"이 시약의 이름은?\n{S('CCOC(=O)N=NC(=O)OCC')}", "diethyl azodicarboxylate (DEAD)", [
        ("diethyl hydrazodicarboxylate", "N=N이 N–N으로 환원된 것과 혼동함"), ("azobisisobutyronitrile (AIBN)", "N=N이 있는 라디칼 개시제와 혼동함"),
        ("diethyl dicarbonate", "질소가 없는 무수물과 혼동함"), ("dicyclohexylcarbodiimide (DCC)", "N=C=N이 있는 짝지음 시약과 혼동함")],
        "N=N(azo) 양쪽에 에틸 에스터가 붙어 있다. Mitsunobu 반응에서 PPh₃와 함께 쓴다", "218"),
    fact("b03", "②", "Mitsunobu 반응에서 DEAD가 하는 일은?", "PPh₃를 활성화해 알코올의 산소가 인에 붙게 한다", [
        ("알코올의 탄소에 붙어 스스로 이탈기가 된다", "활성화되는 것이 인이라는 점을 놓침"), ("알코올을 산화해 카보닐 화합물로 바꾼다", "N=N을 산화제로만 봄"),
        ("I⁻를 내놓아 알코올의 탄소를 공격하게 한다", "CH₃I가 하는 일과 혼동함"), ("PPh₃를 산화하고 반응에서 빠져나간다", "중간체에 관여하지 않는다고 봄")],
        "DEAD의 질소가 인의 전자쌍을 받아 인이 친전자체가 된다", "218", "r35", "c8"),
    fact("b04", "②", "PPh₃, DEAD로 알코올을 아이오딘화물로 바꿀 때 CH₃I가 하는 일은?", "질소 음이온에 메틸기를 주고 I⁻를 내놓는다", [
        ("알코올의 산소에 메틸기를 붙여 떠나게 한다", "산소를 고치는 것이 PPh₃라는 점을 놓침"), ("PPh₃의 인에 메틸기를 붙여 활성화한다", "인을 활성화하는 것이 DEAD라는 점을 놓침"),
        ("I⁺를 내놓아 PPh₃와 먼저 반응한다", "I₂가 하는 일과 혼동함")],
        "DEAD에서 온 질소 음이온이 CH₃I에 메틸화되고, 나온 I⁻가 알킬기의 탄소를 공격한다", "218", "r35", "c10"),
    fact("b05", "②", "N-Bromosuccinimide(NBS)의 구조는?", S("O=C1CCC(=O)N1Br"), pics(
        ("O=C1CCC(=O)N1Cl", "NCS와 혼동함"), ("O=C1CCC(=O)N1", "Br를 내준 뒤의 succinimide와 혼동함"),
        ("O=C1c2ccccc2C(=O)N1Br", "phthalimide 고리와 혼동함"), ("O=C1CC(Br)C(=O)N1", "Br가 탄소에 붙었다고 봄")),
        "succinimide의 질소에 Br가 붙어 있다", "216"),
    fact("b06", "②", "PPh₃와 함께 쓸 때 NBS가 하는 일은?", "Br⁺를 내주어 PPh₃의 인을 친전자체로 바꾼다", [
        ("라디칼 Br·을 내어 알릴 자리를 브로민화한다", "빛을 쓰는 알릴 브로민화와 혼동함"), ("알코올의 산소에 Br를 붙여 RO–Br를 만든다", "먼저 반응하는 것이 PPh₃라는 점을 놓침"),
        ("염기로 일하며 생긴 HBr을 모두 중화한다", "아민이 하는 일과 혼동함")],
        "인의 전자쌍이 Br를 받아 P⁺가 되고, 알코올의 산소가 그 인을 공격한다", "216", "r22", "c8"),
    fact("b07", "②", "PPh₃와 함께 넣어도 알코올의 OH를 Br로 바꾸지 못하는 것은?", "NaBr", [
        ("NBS", "Br⁺를 내어 PPh₃를 활성화한다"), ("Br₂", "PPh₃와 Ph₃PBr₂를 만든다"), ("CBr₄", "PPh₃에 Br를 넘겨 Ph₃P⁺–Br를 만든다"),
        (S("O=C1C(Br)=CC(Br)(Br)C=C1Br"), "2,4,4,6-tetrabromocyclohexa-2,5-dienone. NBS처럼 Br⁺를 낸다")],
        "NaBr의 Br⁻는 이미 전자가 많아 인의 전자쌍을 받지 못한다. 인이 활성화되지 않는다 (교재에 없음)", "216-217", "", "c8"),
    fact("b08", "②", "Ethanol을 PPh₃ 계열로 할로젠화할 때 공통으로 거치는 중간체는?", S("CCO" + PPH3), pics(
        ("CC" + PPH3, "탄소가 인에 바로 붙는다고 봄"), ("Br" + PPH3, "알코올이 붙기 전 단계와 혼동함"),
        ("O=P(c1ccccc1)(c1ccccc1)c1ccccc1", "마지막에 떠나는 부산물과 혼동함"), ("CCOP(OCC)OCC", "PBr₃ 반응의 중간체와 혼동함")),
        "alkoxyphosphonium 이온이다. 친핵체가 탄소를 공격하면 Ph₃P=O가 떠난다", "215-218", "r25", "c7"),
    fact("b09", "②", "Ethanol과 SOCl₂에서 생기는 알킬 클로로설파이트의 구조는?", S("CCOS(=O)Cl"), pics(
        ("CCOS(=O)(=O)Cl", "S=O가 둘인 클로로설페이트와 혼동함"), ("CCS(=O)Cl", "탄소가 황에 바로 붙는다고 봄"),
        ("CCOS(=O)OCC", "알코올이 둘 붙은 sulfite와 혼동함"), ("CCOCl", "황이 먼저 빠진다고 봄")),
        "산소가 황을 공격하고 Cl⁻ 하나가 떠난 모습이다. S–Cl이 하나 남아 있다", "213", "r09", "c3"),
    fact("b10", "②", "CCl₄ 대신 PPh₃와 함께 써서 알코올을 염화물로 바꾸는 hexachloroacetone의 구조는?", S("O=C(C(Cl)(Cl)Cl)C(Cl)(Cl)Cl"), pics(
        ("O=CC(Cl)(Cl)Cl", "chloral과 혼동함"), ("O=C(Cl)C(=O)Cl", "oxalyl chloride와 혼동함"), ("O=C(Cl)Cl", "phosgene과 혼동함"), ("ClC(Cl)(Cl)C(Cl)(Cl)Cl", "카보닐이 없는 hexachloroethane과 혼동함")),
        "acetone의 H 여섯 개가 모두 Cl로 바뀐 것이다. CCl₄와 비슷한 메커니즘으로 반응한다", "217-218", "r33", "c7"),
    fact("b11", "②", "2-Chloro-3-ethylbenzoxazolium 이온의 구조는?", S("CC[n+]1c(Cl)oc2ccccc21"), pics(
        ("CC[n+]1c(Cl)sc2ccccc21", "산소 대신 황이 든 고리와 혼동함"), ("CC[n+]1coc2cc(Cl)ccc21", "Cl이 벤젠 고리에 있다고 봄"),
        ("Clc1nc2ccccc2o1", "질소의 에틸기와 양전하를 빠뜨림"), ("CCc1[n+](Cl)c2ccccc2o1", "에틸기와 Cl의 자리를 바꿔 봄")),
        "O와 N⁺ 사이의 2번 탄소에 Cl이 있다. 알코올의 산소가 이 탄소에 붙는다", "219", "r37"),
    fact("b12", "②", "2-Chloro-3-ethylbenzoxazolium 시약으로 알코올을 염화물로 바꿀 때 함께 나오는 것은?", S("CCN1C(=O)Oc2ccccc21"), pics(
        ("CCc1nc2ccccc2o1", "에틸기가 2번 탄소에 있다고 봄"), ("CCNc1ccccc1O", "고리가 열린다고 봄"),
        ("Clc1nc2ccccc2o1", "에틸기가 떨어져 나간다고 봄"), ("O=C1Nc2ccccc2O1", "질소의 에틸기를 빠뜨림")),
        "알코올의 산소가 고리의 C=O가 되어 3-ethylbenzoxazolinone으로 떠난다", "219", "r37"),
    fact("b13", "②", "일차·이차 알코올과 HCl의 반응에서 ZnCl₂가 하는 일은?", "산소의 전자쌍을 받아 C–O 결합을 약하게 한다", [
        ("염기로 일해 생기는 HCl을 중화한다", "Lewis 산을 염기로 봄"), ("알코올에서 H⁺를 떼어 RO⁻로 만든다", "산소를 더 나쁜 이탈기로 바꾸는 방향으로 봄"),
        ("생긴 알켄에 HCl을 다시 첨가한다", "제거와 첨가를 거친다고 봄")],
        "ZnCl₂는 Lewis 산 촉매다. 아연이 산소에 붙어 떠나기 쉽게 한다", "교재 212쪽. C–O가 약해진다는 설명은 교재에 없음", "r04", "c1"),
    fact("b14", "②", "SOCl₂나 TsCl로 알코올을 바꿀 때 pyridine을 함께 넣는 주된 까닭은?", "생기는 HCl을 받아 중화한다", [
        ("알코올의 OH를 직접 밀어낸다", "OH가 이탈기로 나쁜 것을 놓침"), ("황의 산소를 떼어 낸다", "pyridine을 환원제로 봄"),
        ("탄소양이온을 안정하게 한다", "SN1을 돕는 것으로 봄"), ("Cl⁺를 내어 알코올을 공격한다", "염소를 내는 시약으로 봄")],
        "할로젠화 시약의 부산물 HX를 아민이 잡는다", "212·220"),
    fact("b15", "②", "4-Dimethylaminopyridine(DMAP)의 구조는?", S("CN(C)c1ccncc1"), pics(
        ("Cc1cc(C)nc(C)c1", "collidine과 혼동함"), ("CN(C)c1ccccc1", "고리의 질소를 빠뜨림"), ("CN(C)c1ccccn1", "치환된 자리를 2번으로 봄"), ("CNc1ccncc1", "메틸기 하나를 빠뜨림")),
        "pyridine의 4번 자리에 N(CH₃)₂가 붙어 있다. HX를 잡는 아민으로 쓴다", "212"),
    fact("b16", "②", "알코올을 mesylate로 만들 때 쓰는 설폰일 염화물은?", S("CS(=O)(=O)Cl"), pics(
        ("CS(=O)Cl", "S=O가 하나인 sulfinyl chloride와 혼동함"), ("Cc1ccc(S(=O)(=O)Cl)cc1", "tosylate를 만드는 TsCl과 혼동함"),
        ("O=S(=O)(Cl)C(F)(F)F", "triflyl chloride와 혼동함"), ("CC(=O)Cl", "acetyl chloride와 혼동함")),
        "mesyl은 CH₃SO₂다", "219-220", "r39"),
    fact("b17", "②", f"이 설폰산 에스터의 이름은?\n{S('CCOS(=O)(=O)c1ccc([N+](=O)[O-])cc1')}", "nosylate", [
        ("tosylate", "고리에 CH₃가 있는 것"), ("brosylate", "고리에 Br가 있는 것"), ("mesylate", "고리 없이 CH₃만 있는 것"), ("triflate", "고리 없이 CF₃만 있는 것")],
        "4-nitrobenzenesulfonate를 nosylate라고 한다", "219"),
    fact("b18", "②", "Ethyl brosylate의 구조는?", S("CCOS(=O)(=O)c1ccc(Br)cc1"), pics(
        ("CC" + TSO, "tosylate와 혼동함"), ("CCOC(=O)c1ccc(Br)cc1", "설폰산이 아니라 카복실산의 에스터로 봄"),
        ("CCOS(=O)(=O)CBr", "bro를 bromomethyl로 읽음"), ("CCS(=O)(=O)c1ccc(Br)cc1", "C–O–S의 산소를 빠뜨림")),
        "4-bromobenzenesulfonate를 brosylate라고 한다", "219"),
    fact("b19", "②", "알코올을 1) MeLi 2) TsCl로 처리할 때 MeLi가 하는 일은?", "알코올의 H⁺를 떼어 ROLi로 만든다", [
        ("메틸기로 알코올의 OH를 치환한다", "MeLi를 탄소 친핵체로만 봄"), ("TsCl의 황에 먼저 메틸기를 붙인다", "넣는 순서를 놓침"),
        ("산소에 메틸기를 붙여 ether로 만든다", "CH₃I가 하는 일과 혼동함"), ("알코올을 환원해 알케인으로 만든다", "유기리튬을 환원제로 봄")],
        "MeLi는 센 염기다. 생긴 lithium 염이 TsCl의 황을 공격한다", "220", "r41", "c11"),
    fact("b20", "②", "알코올을 triflate로 만들 때 쓰는 trifluoromethanesulfonic anhydride의 구조는?", S("O=S(=O)(OS(=O)(=O)C(F)(F)F)C(F)(F)F"), pics(
        ("O=S(=O)(O)C(F)(F)F", "무수물이 아닌 산과 혼동함"), ("O=C(OC(=O)C(F)(F)F)C(F)(F)F", "trifluoroacetic anhydride와 혼동함"),
        ("CS(=O)(=O)OS(C)(=O)=O", "불소가 없는 methanesulfonic anhydride와 혼동함"), ("O=S(=O)(OC(F)(F)F)C(F)(F)F", "SO₂ 하나를 빠뜨림")),
        "CF₃SO₂ 둘이 산소 하나로 이어져 있다", "220", "r42"),
    # ── ③ 조건 ──
    fact("d01", "③", "일차나 이차 알코올을 HCl(g)로 염화물로 만들 때 알맞은 조건은?", "고온 또는 ZnCl₂ 촉매", [
        ("ether 속 0 ℃", "삼차 알코올의 조건과 혼동함"), ("pyridine을 충분히 넣음", "산이 필요한 반응인데 산을 없앰"), ("빛을 쬐어 줌", "라디칼 할로젠화와 혼동함"), ("NaOH 수용액", "염기 조건에서도 HO⁻가 떠난다고 봄")],
        "삼차보다 C–O가 끊기기 어려우므로 온도를 높이거나 Lewis 산을 쓴다", "212", "r04", "c2"),
    fact("d02", "③", "Ether 속 0 ℃에서 HCl(g)와 빠르게 반응해 염화물이 되는 것은?", S("CC1(O)CCCCC1"), pics(
        ("CCCCO", "일차 알코올은 고온이나 ZnCl₂가 필요하다"), ("OC1CCCCC1", "이차 알코올도 고온이나 ZnCl₂가 필요하다"),
        ("OCC1CCCCC1", "고리가 있어도 OH가 붙은 탄소는 일차다"), ("CC(O)C1CCCCC1", "가지가 많아 보여도 OH가 붙은 탄소는 이차다")),
        "OH가 붙은 탄소가 삼차인 것은 하나뿐이다. 삼차 탄소양이온이 안정해 물이 쉽게 떠난다", "211-212", "r01", "c2"),
    fact("d03", "③", "SOCl₂ 반응에서 용매 dioxane이 입체에 영향을 주는 까닭은?", "dioxane의 산소가 탄소를 먼저 공격한다", [
        ("dioxane이 탄소양이온을 오래 살려 둔다", "SN1로 봄"), ("dioxane이 HCl을 모두 중화한다", "pyridine이 하는 일과 혼동함"),
        ("dioxane이 Cl⁻를 산소 쪽에 붙들어 둔다", "유지를 앞쪽 공격으로 봄"), ("dioxane이 황에 붙어 반응을 멈춘다", "공격하는 자리를 황으로 봄")],
        "dioxane은 반응에 끼어드는 용매다. oxonium 중간체가 생기고 Cl⁻가 이것을 다시 치환한다", "214", "r10", "c4"),
    fact("d04", "③", "Triflate를 만들 때 염기로 친핵성이 낮은 아민을 쓰는 까닭은?", "생긴 triflate의 탄소를 아민이 공격하지 않게 하려고", [
        ("알코올을 모두 RO⁻로 바꾸어 두려고", "약한 염기인 아민을 센 염기로 봄"), ("생긴 triflate에서 SO₂가 빠지지 않게 하려고", "SOCl₂ 반응과 혼동함"),
        ("CF₃기의 불소가 치환되지 않게 하려고", "이탈하는 자리를 C–F로 봄"), ("알코올의 산소가 황을 공격하지 못하게 하려고", "필요한 단계를 막는 것으로 봄")],
        "triflate는 아주 잘 떠나므로 친핵성이 큰 아민이 있으면 탄소가 공격받는다", "교재 220쪽. 까닭은 교재에 없음", "r42"),
    fact("d05", "③", "PBr₃ 반응에서 trialkyl phosphite가 알킬 브로민화물로 넘어가는 데 필요한 것은?", "중화되지 않고 남은 HBr", [
        ("HBr을 모두 잡을 만큼의 아민", "아민이 반응을 앞당긴다고 봄"), ("함께 넣은 PPh₃", "PPh₃ 계열과 혼동함"), ("빛이나 라디칼 개시제", "라디칼 반응으로 봄"), ("phosphite를 산화할 산화제", "P=O가 산화제로 생긴다고 봄")],
        "HBr이 phosphite를 양성자화하고 Br⁻가 알킬기를 공격한다", "215", "r16", "c5"),
    fact("d06", "③", "알코올에 SOCl₂와 pyridine을 쓸 때, 기체로 빠져나가 반응이 되돌아가기 어렵게 하는 것은?", "SO₂", [
        ("Cl₂", "염소가 산화되어 나온다고 봄"), ("SO₃", "황의 산화 단계를 잘못 셈"), ("H₂", "산과 금속의 반응과 혼동함"), ("CO₂", "oxalyl chloride 같은 시약과 혼동함")],
        "클로로설파이트가 깨지며 SO₂와 Cl⁻가 나온다. HCl은 pyridine이 염으로 붙잡는다", "교재 213쪽. 되돌아가기 어렵다는 설명은 교재에 없음", "r06", "c3"),
    fact("d07", "③", "이중결합 자리를 지키며 염화물로 바꾸려고 한다. 1) CH₃SO₂Cl 다음에 넣을 것은?\n[[rxn:CCCC(=CCO)CCC>>CCCC(=CCCl)CCC|1) CH₃SO₂Cl 2) ?]]", "LiCl, DMF", [
        ("LiOH, H₂O", "들어갈 친핵체가 Cl⁻라는 점을 놓침"), ("CCl₄", "PPh₃가 없으면 Cl을 내지 못하는 것을 놓침"), ("NaCl, 헥세인", "염이 녹지 않는 용매를 고름"), ("MeLi", "1단계 전에 쓰는 염기와 혼동함")],
        "mesylate를 Cl⁻가 치환한다. DMF는 염을 녹이고 음이온을 덜 둘러싸 친핵성을 높인다", "209·219", "r39", "c12"),
    fact("d08", "③", "PPh₃와 CCl₄를 쓰는 방법의 조건이 온화하다고 하는 까닭은?", "센산이나 높은 온도 없이 산소가 좋은 이탈기로 바뀐다", [
        ("안정한 탄소양이온이 생겨 낮은 온도에서도 빠르다", "SN1로 봄"), ("HCl 기체를 CCl₄가 녹여 묽게 만들어 준다", "HX 방법의 용매로 봄"),
        ("라디칼 사슬 반응이라 산이나 염기가 필요 없다", "CCl₄를 라디칼 시약으로 봄"), ("알코올이 RO⁻가 되어 CCl₄를 직접 공격한다", "PPh₃가 먼저 반응하는 것을 놓침")],
        "산소가 P⁺에 붙어 Ph₃P=O로 떠난다. 그래서 여러 작용기가 있는 알코올에 쓴다", "217", "r32", "c7"),
    # ── ⑥ 헷갈리는 짝 ──
    fact("g01", "⑥", "PBr₃와 PPh₃의 인이 처음에 하는 일을 바르게 견준 것은?", "PBr₃는 친전자체, PPh₃는 친핵체", [
        ("PBr₃는 친핵체, PPh₃는 친전자체", "둘을 뒤바꿈"), ("둘 다 친전자체", "PPh₃도 알코올이 바로 공격한다고 봄"), ("둘 다 친핵체", "PBr₃의 인이 δ+인 것을 놓침")],
        "PBr₃의 인은 Br 셋에게 전자를 빼앗겨 알코올의 산소를 바로 받는다. PPh₃는 고립전자쌍으로 짝 시약을 먼저 공격한다", "215-217", "", "c8"),
    fact("g02", "⑥", "PBr₃로 알코올을 모두 브로민화물로 바꾼 뒤 남는 인 화합물은?", "H₃PO₃", [
        ("Ph₃P=O", "PPh₃ 계열의 부산물과 혼동함"), ("H₃PO₄", "인이 더 산화된 것과 혼동함"), ("PH₃", "인이 환원된다고 봄"), ("P(OR)₃", "알킬기가 아직 떨어지지 않은 중간체와 혼동함")],
        "phosphite의 알킬기 셋이 모두 Br⁻에게 공격받아 떨어진 모습이다", "215", "r16", "c9"),
    fact("g03", "⑥", "PPh₃와 CCl₄가 먼저 반응해 생기는 한 쌍은?", "Ph₃P⁺–Cl 과 ⁻CCl₃", [
        ("Ph₃P⁺–CCl₃ 과 Cl⁻", "인이 염소가 아니라 탄소를 공격한다고 봄"), ("Ph₃P⁺–OR 과 Cl⁻", "알코올이 들어온 다음 단계와 혼동함"), ("Ph₃P=O 과 CHCl₃", "반응이 모두 끝난 뒤의 부산물과 혼동함")],
        "인의 전자쌍이 Cl을 잡고 ⁻CCl₃가 떨어진다. 이 halophosphonium 이온을 알코올의 산소가 공격한다", "218", "r32", "c7"),
    fact("g04", "⑥", "PPh₃·DEAD·CH₃I 방법을 바꾸어 아이오딘화물 대신 알킬 azide를 얻으려면?", "CH₃I 자리에 azide 이온을 낼 시약을 넣는다", [
        ("DEAD 자리에 azide 이온을 낼 시약을 넣는다", "DEAD가 PPh₃를 활성화하는 것을 놓침"), ("PPh₃ 자리에 azide 이온을 낼 시약을 넣는다", "산소를 데려갈 인이 없어지는 것을 놓침"),
        ("CH₃I를 그대로 두고 DEAD를 두 배로 넣는다", "azide가 DEAD의 질소에서 온다고 봄")],
        "PPh₃와 DEAD는 산소를 활성화하고, 탄소에 들어갈 친핵체는 따로 넣는다", "218", "r36", "c10"),
    fact("g05", "⑥", "SN2에서 떠나는 속도가 빠른 것부터 늘어놓은 것은?", "triflate > nosylate > tosylate > Br⁻", [
        ("tosylate > nosylate > triflate > Br⁻", "전자를 당기는 기가 없을수록 잘 떠난다고 봄"), ("Br⁻ > triflate > nosylate > tosylate", "할로젠이 설폰산 에스터보다 빠르다고 봄"),
        ("nosylate > triflate > tosylate > Br⁻", "NO₂가 CF₃보다 효과가 크다고 봄"), ("triflate > tosylate > nosylate > Br⁻", "NO₂가 음전하를 안정하게 하는 것을 놓침")],
        "209쪽 표의 값은 triflate 5×10⁸, nosylate 2.6×10⁴, tosylate 5×10³, Br 1이다", "209"),
    fact("g06", "⑥", "알릴 알코올을 SOCl₂로 바로 바꾸지 않고 tosylate를 거쳐 LiCl로 바꾸는 까닭은?", "바로 바꾸면 이중결합 자리가 옮겨 갈 수 있어서", [
        ("알릴 알코올은 SOCl₂와 반응하지 않아서", "반응은 하지만 자리가 문제인 것을 놓침"), ("SOCl₂가 이중결합에 Cl₂를 첨가해서", "SOCl₂를 Cl₂를 내는 시약으로 봄"),
        ("tosylate를 거쳐야 배열이 두 번 뒤집혀서", "dioxane의 이중 반전과 혼동함"), ("SOCl₂가 알릴 알코올을 산화해서", "SOCl₂를 산화제로 봄")],
        "설폰산 에스터를 만들 때는 이중결합이 그대로이고, 그다음 Cl⁻가 이탈기 자리를 치환한다", "214·219", "r38", "c12"),
    fact("g07", "⑥", "알코올과 반응할 때 탄소와 산소 사이의 결합이 끊기지 않는 것은?", "TsCl, pyridine", [
        ("SOCl₂, pyridine", "염화물이 되면서 SO₂ 쪽이 산소를 가져간다"), ("PBr₃", "브로민화물이 되면서 인 쪽이 산소를 가져간다"),
        ("PPh₃, CCl₄", "염화물이 되면서 Ph₃P=O가 산소를 가져간다"), ("HCl, ZnCl₂", "염화물이 되면서 물이 산소를 가져간다")],
        "tosylate에는 알코올의 산소가 그대로 남아 있다. O–H와 S–Cl이 끊긴다", "교재 220쪽. 끊기는 자리 설명은 교재에 없음", "r40", "c11"),
    fact("g08", "⑥", "시약과, 알킬기의 C–O가 끊길 때 산소를 가지고 나가는 것을 잘못 짝지은 것은?", "PPh₃, CBr₄ / H₃PO₃", [
        ("SOCl₂ / SO₂", "클로로설파이트가 깨지며 나온다"), ("HBr / H₂O", "ROH₂⁺에서 물이 떠난다"), ("PPh₃, DEAD / Ph₃P=O", "alkoxyphosphonium에서 떠난다"), ("TsCl 다음 LiBr / TsO⁻", "tosylate에서 떠난다")],
        "PPh₃를 쓰면 Ph₃P=O가 나간다. H₃PO₃는 PBr₃를 썼을 때 남는다", "212-219", "", "c1"),
    # ── ④ 입체 ──
    fact("e01", "④", "주로 생기는 것은?\n[[rxn:CC[C@H](C)O>>?|Br₂, PPh₃]]", S("CC[C@@H](C)Br"), pics(
        ("CC[C@H](C)Br", "Br⁻가 산소가 있던 쪽에서 들어간다고 봄"), ("CC(C)(C)Br", "탄소양이온을 거쳐 재배열한다고 봄"), ("CCCCBr", "덜 막힌 끝 탄소에 붙는다고 봄")),
        "C–O가 남은 alkoxyphosphonium을 Br⁻가 뒤에서 한 번 공격한다. (S)에서 (R)로 반전된다", "216-217", "r25", "c7"),
    fact("e02", "④", "(S)-2-Butanol을 dioxane 속에서 SOCl₂와 반응시킬 때 생성물과 그 까닭은?", "(S)-2-chlorobutane, 반전이 두 번", [
        ("(R)-2-chlorobutane, 반전이 한 번", "dioxane의 공격을 세지 않음"), ("(S)-2-chlorobutane, 앞쪽에서 한 번 공격", "결과만 보고 반전이 없다고 봄"), ("라세미체, 탄소양이온을 거침", "SN1로 봄")],
        "dioxane이 뒤에서 들어와 (R)형 oxonium이 되고, Cl⁻가 다시 뒤에서 들어와 (S)로 돌아온다", "214", "r10", "c4"),
    fact("e03", "④", "주로 생기는 것은?\n[[rxn:CCCCCC[C@H](C)O>>?|SOCl₂|pyridine]]", S("CCCCCC[C@@H](C)Cl"), pics(
        ("CCCCCC[C@H](C)Cl", "dioxane 속 반응처럼 유지된다고 봄"), ("CCCCCC[C@H](C)OS(=O)Cl", "클로로설파이트에서 멈춘다고 봄"), ("CCCCCCCCCl", "끝 탄소에 붙는다고 봄")),
        "pyridinium 염의 Cl⁻가 뒤에서 한 번 공격해 반전된다", "교재에 없음 (원리 글의 참고한 자료 [3])", "r06", "c3"),
    fact("e04", "④", "endo-2-Norbornanol(OH가 짧은 다리의 반대쪽을 향함)을 Br₂, PPh₃로 처리할 때 주로 생기는 것은?", "exo-2-norbornyl bromide", [
        ("endo-2-norbornyl bromide", "OH가 있던 endo 쪽에 Br가 들어간다고 봄"), ("7-norbornyl bromide", "다리 탄소에 붙는다고 봄"), ("1-norbornyl bromide", "다리목 탄소에 붙는다고 봄")],
        "endo에 있던 산소의 반대쪽에서 Br⁻가 들어와 exo-norbornyl bromide가 된다", "215-216", "r21", "c7"),
    fact("e05", "④", "3β-OH가 있는 스테로이드(cholestanol)를 2-chloro-3-ethylbenzoxazolium 시약과 반응시키면 3번 탄소는?", "3α-Cl이 된다", [
        ("3β-Cl이 된다", "산소가 있던 쪽에 Cl이 들어간다고 봄"), ("3α-Cl과 3β-Cl이 반씩 된다", "탄소양이온을 거친다고 봄"), ("3α-OH가 된다", "배열만 바뀌고 Cl은 안 들어간다고 봄")],
        "고리에 붙은 산소의 반대쪽에서 Cl⁻가 공격한다. β에서 α로 반전된다", "219", "r37"),
    fact("e06", "④", "주로 생기는 것은? (TBCD는 2,4,4,6-tetrabromocyclohexa-2,5-dienone)\n[[rxn:CCC[C@@H](O)[C@@H]1CCC(=O)O1>>?|TBCD, PPh₃]]", S("CCC[C@H](Br)[C@@H]1CCC(=O)O1"), pics(
        ("CCC[C@@H](Br)[C@@H]1CCC(=O)O1", "OH가 있던 탄소의 배열이 유지된다고 봄"), ("CCC[C@H](Br)[C@H]1CCC(=O)O1", "반응하지 않은 락톤 탄소까지 뒤집힌다고 봄"),
        ("CCC[C@@H](Br)[C@H]1CCC(=O)O1", "반응한 자리를 락톤 탄소로 봄")),
        "C–O가 끊긴 탄소만 반전된다. 락톤의 탄소는 결합이 끊기지 않아 그대로다. 교재의 반응물은 사슬이 탄소 12개인데 그림이 작아져 3개로 줄여 그렸다", "216", "r23", "c7"),
    fact("e07", "④", f"이 반응에서 입체중심의 기호는 R에서 S로 바뀐다. 까닭은?\n[[rxn:{RX['r22']['start']}>>{RX['r22']['product']}|NBS, PPh₃]]", "배열은 그대로이고 치환기의 우선순위만 바뀌었다", [
        ("Br⁻가 입체중심을 뒤에서 공격해 배열이 뒤집혔다", "반응한 탄소를 입체중심으로 봄"), ("입체중심이 탄소양이온이 되어 배열이 섞였다", "SN1로 봄"), ("입체중심의 H가 빠졌다가 반대쪽에 다시 붙었다", "산·염기 반응으로 봄")],
        "반응한 곳은 입체중심 옆의 CH₂다. CH₂OH가 CH₂Br가 되어 우선순위가 올라갔다", "교재 216쪽. 기호 설명은 교재에 없음", "r22"),
    fact("e08", "④", "광학 활성 2-butanol을 PBr₃로 브로민화할 때 입체는?", "주로 반전되고 10-13%는 라세미화된다", [
        ("모두 반전되고 라세미화는 없다", "완전한 SN2로 봄"), ("주로 유지되고 10-13%만 반전된다", "앞쪽 공격으로 봄"), ("모두 라세미화되어 활성을 잃는다", "SN1로 봄")],
        "Br⁻의 후면 공격이 주된 길이지만 라세미화가 함께 일어난다", "215", "r18", "c6"),
    fact("e09", "④", "주로 생기는 것은?\n[[rxn:CC[C@H](C)O>>?|p-TsCl|pyridine]]", S("CC[C@H](C)" + TSO), pics(
        ("CC[C@@H](C)" + TSO, "에스터를 만들 때 이미 반전된다고 봄"), ("CC[C@@H](C)Cl", "Cl⁻가 바로 치환까지 한다고 봄"), ("CC[C@H](C)S(=O)(=O)c1ccc(C)cc1", "산소 없이 탄소가 황에 붙는다고 봄")),
        "산소가 황을 공격하므로 C–O는 그대로다. (S)가 유지된다", "교재에 없음 (원리 글의 참고한 자료 [2])", "r40", "c11"),
    fact("e10", "④", "주로 생기는 것은?\n[[rxn:CCCCCC[C@@H](C)O>>?|1) TsCl, pyridine 2) LiBr]]", S("CCCCCC[C@H](C)Br"), pics(
        ("CCCCCC[C@@H](C)Br", "두 단계에서 모두 뒤집힌다고 봄"), ("CCCCCCCCBr", "끝 탄소에 붙는다고 봄"), ("CCCCCC[C@@H](C)" + TSO, "Br⁻가 tosylate를 치환하지 못한다고 봄")),
        "1단계는 유지, 2단계는 반전이다. 뒤집히는 것은 한 번이라 (R)에서 (S)가 된다", NOTB, "r40", "c11"),
    # ── ⑤ 한계 ──
    fact("f01", "⑤", "t-Butyl ether를 남기면서 OH만 Br로 바꾸기에 가장 알맞은 것은?\n[[rxn:C[C@H](CO)COC(C)(C)C>>C[C@H](CBr)COC(C)(C)C|?]]", "NBS, PPh₃", [
        ("HBr(g), ZnBr₂", "센산이 t-butyl ether를 끊는 것을 놓침"), ("진한 HBr, 가열", "일차 알코올에 맞는 조건만 보고 작용기를 놓침"),
        ("PBr₃", "HBr이 생겨 센산 조건이 되는 것을 놓침"), ("NaBr", "HO⁻가 떠나지 못하는 것을 놓침")],
        "t-butyl ether는 산에 약하다. PPh₃ 계열은 온화해서 남길 수 있다", "교재 215-216쪽. t-butyl ether가 산에 약하다는 설명은 교재에 없음", "r22", "c7"),
    fact("f02", "⑤", "Neopentyl alcohol을 PBr₃로 브로민화할 때, 메틸기가 옮겨 가서 함께 생기는 것은?", S("CCC(C)(C)Br"), pics(
        ("CC(C)(C)CBr", "재배열하지 않은 주생성물과 혼동함"), ("CCCCCBr", "가지가 모두 펴진다고 봄"), ("CC(C)(C)Br", "탄소 하나가 떨어져 나간다고 봄"), ("CC(C)CCBr", "Br가 삼차 자리가 아닌 끝에 붙는다고 봄")),
        "일차 탄소의 뒤쪽이 막혀 있어, 이웃한 메틸기가 옮겨 와 삼차 자리에 Br가 붙은 것이 섞인다", "215", "r19", "c6"),
    fact("f03", "⑤", "3-Methyl-2-butanol을 HCl, ZnCl₂로 처리할 때 H가 옮겨 가서 생기는 재배열 염화물은?", S("CCC(C)(C)Cl"), pics(
        ("CC(C)C(C)Cl", "재배열하지 않은 염화물과 혼동함"), ("CC(C)CCCl", "일차 자리에 Cl이 붙는다고 봄"), ("CC(C)(C)CCl", "골격의 탄소가 옮겨 간다고 봄"), ("CCCC(C)Cl", "가지가 펴진다고 봄")),
        "이차 탄소양이온의 이웃에서 H가 전자쌍째 옮겨 와 삼차 탄소양이온이 된다", "교재 212쪽. 이 기질은 교재에 없음", "r04", "c2"),
    fact("f04", "⑤", "Cyclohexanol을 HCl과 가열할 때 제거로 생기는 부산물은?", S("C1=CCCCC1"), pics(
        ("ClC1CCCCC1", "치환 생성물과 혼동함"), ("c1ccccc1", "제거가 세 번 일어난다고 봄"), ("C1CCCCC1", "환원으로 봄"), ("O=C1CCCCC1", "산화로 봄")),
        "물이 떠난 탄소양이온의 이웃에서 H⁺가 빠지면 알켄이 된다", "교재 212쪽. 이 기질은 교재에 없음", "r04", "c2"),
    fact("f05", "⑤", "2-Butanol을 PBr₃로 브로민화할 때 골격이 바뀌어 조금 생기는 것은?", S("CC(C)(C)Br"), pics(
        ("CCC(C)Br", "골격이 그대로인 주생성물과 혼동함"), ("CCCCBr", "골격은 그대로이고 자리만 바뀐 것"), ("CC(C)CBr", "일차 자리에 Br가 붙는다고 봄"), ("CC(C)=C", "브로민화물이 아니라 알켄으로 봄")),
        "t-butyl bromide가 적은 양 생긴다. PBr₃에서도 재배열이 섞일 수 있다", "215", "r18", "c6"),
    fact("f06", "⑤", made("r15"), S("CCOCCBr"), pics(
        ("OCCBr", "ether가 끊기고 OH가 남는다고 봄"), ("BrCCBr", "ether와 OH가 모두 바뀐다고 봄"), ("CCOC=C", "제거가 일어난다고 봄"), ("CCOCCOCCOCC", "알코올끼리 ether가 된다고 봄")),
        "PBr₃는 보통의 ether를 건드리지 않고 OH만 바꾼다", "214", "r15", "c5"),
    fact("f07", "⑤", "1-Butanol에 NaBr만 넣으면 1-bromobutane이 생기지 않는다. 까닭은?", "HO⁻가 센 염기라 이탈기로 나쁘다", [
        ("Br⁻에 친핵체가 될 전자쌍이 없다", "Br⁻가 좋은 친핵체인 것을 놓침"), ("일차 탄소는 막혀 있어 공격받지 못한다", "일차가 SN2에 가장 유리한 쪽인 것을 놓침"),
        ("C–O의 탄소가 전자를 많이 가지고 있다", "탄소가 δ+인 것을 놓침"), ("Br⁻가 알코올의 H⁺를 모두 떼어 간다", "약한 염기인 Br⁻를 센 염기로 봄")],
        "약한 염기인 Br⁻가 센 염기인 HO⁻를 밀어내야 하므로 반응이 가지 않는다. 산소를 먼저 고쳐야 한다", "211", "", "c1"),
    fact("f08", "⑤", "Triflate가 아주 좋은 이탈기인데도 보통은 tosylate나 mesylate를 쓰는 까닭은?", "반응성이 너무 크면 반응이 복잡해질 수 있다", [
        ("triflate는 만들 때 배열이 뒤집힌다", "C–O가 남는 것을 놓침"), ("triflate는 알코올에서 만들 수 없다", "(CF₃SO₂)₂O로 만드는 것을 놓침"),
        ("triflate는 친핵체와 반응하지 않는다", "이탈기의 좋고 나쁨을 거꾸로 봄"), ("tosylate가 triflate보다 빨리 떠난다", "209쪽 표의 순서를 거꾸로 봄")],
        "이탈기는 필요한 만큼만 좋으면 된다. 특히 좋은 이탈기가 있어야 할 때 triflate를 쓴다", "209·219", "r42"),
    fact("f09", "⑤", "PPh₃와 CCl₄로 엔올을 vinyl chloride로 바꾸는 반응을 SN2로 설명할 수 없는 까닭은?", "OH가 붙은 탄소가 sp²라 뒤쪽 공격이 안 된다", [
        ("엔올의 산소에는 고립전자쌍이 없다", "산소가 인에 붙을 수 있는 것을 놓침"), ("엔올에서는 Ph₃P=O가 생기지 못한다", "산소를 인이 가져가는 것을 놓침"),
        ("엔올의 탄소는 삼차라 너무 막혀 있다", "막힌 정도의 문제로 봄"), ("vinyl chloride는 친핵체가 없어야 생긴다", "Cl⁻가 들어가는 것을 놓침")],
        "후면 공격은 sp³ 탄소의 이야기다. 이 반응의 자세한 길은 교재에 나오지 않는다", "교재 217쪽. 까닭은 교재에 없음", "r29"),
    fact("f10", "⑤", "1-Butanol에 PPh₃만 넣으면 아무 일도 일어나지 않는다. 까닭은?", "산소와 인이 둘 다 친핵체라서", [
        ("산소와 인이 둘 다 친전자체라서", "고립전자쌍이 있는 것을 놓침"), ("PPh₃의 인에 고립전자쌍이 없어서", "인의 전자쌍을 빠뜨림"),
        ("1-butanol의 탄소가 막혀 있어서", "일차 탄소가 덜 막힌 것을 놓침"), ("PPh₃가 1-butanol보다 센 산이라서", "인 화합물을 산으로 봄")],
        "전자쌍을 받을 자리가 없다. Br₂, CCl₄, DEAD 같은 짝 시약이 인을 친전자체로 바꾸어야 한다", "교재 216-218쪽. 까닭은 교재에 없음", "", "c8"),
]

left_out = [
    ("p110a_fig1", "쪽 머리 장식(반응 그림 아님)"),
]

THEME = dict(id="T02", name="알코올 → 할로젠화물·설폰산 에스터", section="4.2.1", pages="211-220",
             reactions=reactions, left_out=left_out, mechanisms=mechanisms, concepts=concepts, facts=facts, cells=cells, nodes=nodes, compare=compare, cards=cards)
