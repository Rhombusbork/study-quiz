"""T2 알코올 → 할로젠화물·설폰산 에스터 (4.2.1, 책 211-220쪽).
212-220쪽 그림 21장. 수율은 note 에만 적는다."""
from schema import rxn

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
        note="메커니즘 그림: 알킬 클로로설파이트 → Cl⁻의 후면 공격 → SO₂ + Cl⁻"),
    rxn("r09", "213", "CCCCO", "SOCl₂", "CCCCCl", cond="pyridine", fig="p110b_fig3",
        note="메커니즘 그림: bis(1-butyl) sulfite(A) → SOCl₂와 반응해 클로로설파이트 → 1-클로로뷰테인. "
             "A와 pyridine 염산염이 실제로 분리됐다(본문)"),
    rxn("r10", "214", R_OH, "SOCl₂", R_CL, cond="dioxane", fig="p111a_fig1", stereo="유지",
        note="메커니즘 그림: dioxane이 먼저 치환해 옥소늄 중간체 A → Cl⁻가 다시 치환"),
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

left_out = [
    ("p110a_fig1", "쪽 머리 장식(반응 그림 아님)"),
]

THEME = dict(id="T02", name="알코올 → 할로젠화물·설폰산 에스터", section="4.2.1", pages="211-220",
             reactions=reactions, left_out=left_out, mechanisms=[], concepts=[], facts=[], cells=[], nodes={}, compare=[])
