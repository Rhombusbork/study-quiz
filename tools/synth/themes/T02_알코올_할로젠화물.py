"""T2 알코올 → 할로젠화물·설폰산 에스터 (4.2.1, 책 211-220쪽).
a1 = 212-215쪽 그림 10장. 216-220쪽은 a2 에서 이어 쓴다. 수율은 note 에만 적는다."""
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
]

left_out = [
    ("p110a_fig1", "쪽 머리 장식(반응 그림 아님)"),
]

THEME = dict(id="T02", name="알코올 → 할로젠화물·설폰산 에스터", section="4.2.1", pages="211-220",
             reactions=reactions, left_out=left_out, mechanisms=[], concepts=[], facts=[], cells=[], nodes={}, compare=[])
