"""T4 질소 친핵체: 1차·2차 아민의 선택적 합성 (4.2.3, 책 227-233쪽).
그림 17장(반응 그림 17). 수율은 note 에만 적는다. 단계와 화살표는 mechanisms 에 따로 적는다."""
from schema import cell, concept, fact, mech, mol, rxn, step, table

R_NH2 = "*N"          # R 은 책이 정하지 않은 알킬기, R′ 은 [1*]
TMG_N3 = "tetramethylguanidinium azide"
SIDE = "[C@H](C)CCCC(C)C"      # 스테로이드 17번 곁사슬 C₈H₁₇
STEROL = "C[C@]12CC[C@H](O)C[C@@H]1CC[C@@H]1[C@@H]2CC[C@]2(C)[C@@H]({S})CC[C@@H]12"
STER_N3 = "C[C@]12CC[C@@H](N=[N+]=[N-])C[C@@H]1CC[C@@H]1[C@@H]2CC[C@]2(C)[C@@H]({S})CC[C@@H]12"

reactions = [
    # ── 중성 아민의 알킬화: 왜 어려운가 ──
    rxn("r01", "227", R_NH2, "R′X", "*[NH2+][1*]", fig="p118b_fig3",
        note="일차 아민의 고립전자쌍이 할로젠화 알킬을 공격해 이차 암모늄염이 된다. 남아 있는 R-NH₂가 H⁺를 받아 이차 아민이 풀려 나온다"),
    rxn("r02", "227", "*N[1*]", "R′X", "*[NH+]([1*])[1*]", fig="p118b_fig3",
        note="생성된 이차 아민이 출발물인 일차 아민보다 염기성·친핵성이 커서 다시 알킬화된다(본문). 이것이 여러 번 알킬화의 까닭"),
    rxn("r03", "227", "*N([1*])[1*]", "R′X", "*[N+]([1*])([1*])[1*]", fig="p118b_fig3",
        note="삼차 아민까지 가면 사차 암모늄염이 되어 멈춘다. 알킬화제를 조금만 넣어도 섞인 생성물이 나온다",
        warn="본문은 '3차 아민이 2차 아민보다 염기성이 크다'고 하나 물에서는 2차가 가장 큰 경우가 많다(교재 오류 목록 226쪽). 염기성 차례는 묻지 않는다"),
    rxn("r04", "227", "Clc1ccc(C(c2ccccc2)N2CCNCC2)cc1", "ClCH₂CH₂OCH₂CH₂OH, Et₃N",
        "OCCOCCN1CCN(C(c2ccccc2)c2ccc(Cl)cc2)CC1", cond="toluene, 100 ℃, 15 h", fig="p118b_fig1",
        note="80%. hydroxyzine. 조건을 고르면 중성 아민의 알킬화도 쓸 수 있는 예. 피페라진의 NH 쪽만 알킬화되고 Et₃N은 나오는 HCl을 받는다"),
    # ── 1차 아민의 선택적 합성: Gabriel ──
    rxn("r05", "227", "O=C1NC(=O)c2ccccc21", "KOH", "O=C1[N-]C(=O)c2ccccc21.[K+]", fig="p118b_fig2",
        note="phthalimide 의 N-H 는 두 카보닐 사이라 산도가 커서 염기로 쉽게 떨어진다. 생긴 음이온은 친핵성이 상당하다(본문)"),
    rxn("r06", "227", "O=C1[N-]C(=O)c2ccccc21.[K+]", "CCOC(=O)C(Br)C(=O)OCC",
        "CCOC(=O)C(C(=O)OCC)N1C(=O)c2ccccc2C1=O", cond="110-140 ℃", fig="p118b_fig2",
        note="67-71%. 한 번 알킬화되면 다시 아마이드(imide)가 되어 친핵성을 잃으므로 두 번째 알킬화가 일어나지 않는다. "
             "이것이 Gabriel 방법이 일차 아민만 주는 까닭"),
    rxn("r07", "228", "CCCCCC[C@H](C)O", "phthalimide, PPh₃, DEAD", "CCCCCC[C@@H](C)N1C(=O)c2ccccc2C1=O", fig="p119a_fig1",
        stereo="반전: (S)→(R)", note="79%. (S)-(+)-octan-2-ol. Mitsunobu 조건이라 알코올을 바로 쓸 수 있고 입체가 반전된다(본문)"),
    rxn("r08", "228", "CCCCCC[C@@H](C)N1C(=O)c2ccccc2C1=O", "H₂NNH₂", "CCCCCC[C@@H](C)N", fig="p119a_fig1",
        stereo="배열 그대로 (R): C-N 결합은 끊어지지 않는다",
        note="80%. (R)-(+)-octylamine. 책 그림은 hydrazine 한 단계로 적었다. 산·염기 가수분해가 잘 안 될 때 쓰는 길(본문)"),
    rxn("r09", "228", "CCOC(=O)C(C(=O)OCC)N1C(=O)c2ccccc2C1=O", "H₂NNH₂",
        "CCOC(=O)C(N=c1[nH][nH]c(=O)c2ccccc12)C(=O)OCC", cond="EtOH, 환류", fig="p119a_fig2",
        note="하이드라진이 카보닐 하나를 공격해 고리가 열리고 다시 닫혀 phthalhydrazide 쪽 고리가 된다. 책은 []로 묶은 중간체로 그렸다"),
    rxn("r10", "228", "CCOC(=O)C(N=c1[nH][nH]c(=O)c2ccccc12)C(=O)OCC", "H₂O, HCl",
        "CCOC(=O)C(N)C(=O)OCC", fig="p119a_fig2",
        note="가수분해로 일차 아민(aminomalonate diester)과 phthalhydrazide(O=c1[nH][nH]c(=O)c2ccccc12)가 갈라진다"),
    rxn("r11", "228", "O=C(O)CCBr", "hexamethylenetetramine, NaHCO₃", "O=C(O)CC[N+]12CN3CN(CN(C3)C1)C2",
        cond="aq. EtOH", fig="p119a_fig3",
        note="Delepine 반응의 앞 단계. 육고리 아민의 질소 하나가 친핵체가 되어 사차 암모늄염이 된다"),
    rxn("r12", "228", "O=C(O)CC[N+]12CN3CN(CN(C3)C1)C2", "HCl", "NCCC(=O)O", cond="EtOH", fig="p119a_fig3",
        note="85%. β-alanine. 가수분해로 일차 아민만 나온다. 한계: 할로젠화 알킬이 allyl·benzyl·phenacyl 로 활성화되어 있어야 하고 "
             "브로민화물이나 아이오딘화물이어야 한다(본문)"),
    # ── 2차 아민의 선택적 합성: sulfonamide ──
    rxn("r13", "229", "CCCCN", "PhCH₂COCH₂SO₂Cl, pyridine", "CCCCNS(=O)(=O)CC(=O)Cc1ccccc1", fig="p119b_fig1",
        note="일차 아민을 설폰아마이드로 바꾼다. 설포닐기가 전자를 끌어 N-H 산도가 커지고 남은 고립전자쌍의 친핵성은 줄어든다",
        warn="책 본문은 시약을 phenacylsulfonyl chloride 라 하지만 그림은 PhCH₂COCH₂- 로 그렸다(교재 오류 목록 229쪽). 시약 이름은 묻지 않는다"),
    rxn("r14", "229", "CCCCNS(=O)(=O)CC(=O)Cc1ccccc1", "CH₃I, K₂CO₃", "CCCCN(C)S(=O)(=O)CC(=O)Cc1ccccc1",
        cond="acetone", fig="p119b_fig1",
        note="78%. 약염기 K₂CO₃로 충분히 탈양성자화된다. 한 번 알킬화되면 N-H 가 없어 더 알킬화되지 않는다"),
    rxn("r15", "229", "CCCCN(C)S(=O)(=O)CC(=O)Cc1ccccc1", "Zn, CH₃CO₂H", "CCCCNC", fig="p119b_fig1",
        note="75%. 발생기 수소가 C-S 결합을 끊어 이차 아민만 남긴다(본문). 가수분해로 벗겨도 된다"),
    rxn("r16", "229", "Nc1ccccc1", "(CF₃CO)₂O, Et₃N", "O=C(Nc1ccccc1)C(F)(F)F", cond="CH₂Cl₂, -78 ℃", fig="p119b_fig1",
        note="97%. 같은 생각을 아마이드로 한 것: 카보닐이 전자를 끌어 질소의 친핵성을 없앤다"),
    rxn("r17", "229", "O=C(Nc1ccccc1)C(F)(F)F", "CH₃I, K₂CO₃", "CN(C(=O)C(F)(F)F)c1ccccc1", cond="acetone", fig="p119b_fig1",
        note="94%. 아마이드 음이온의 N-알킬화. 한 번만 일어난다"),
    rxn("r18", "229", "CN(C(=O)C(F)(F)F)c1ccccc1", "LiAlH₄", "CNc1ccccc1", fig="p119b_fig1",
        note="90%. N-methylaniline. 여기서는 환원으로 보호기를 뗀다(자세한 것은 9장)"),
    # ── 2차 아민의 선택적 합성: 이민 → 이미늄 ──
    rxn("r19", "229", "CCCCN", "PhCHO", "CCCCN=Cc1ccccc1", fig="p119b_fig2",
        note="A. 일차 아민과 benzaldehyde 에서 이민을 만든다. 이민의 질소는 한 번만 알킬화된다"),
    rxn("r20", "229", "CCCCN=Cc1ccccc1", "(CH₃)₂SO₄", "CCCC[N+](C)=Cc1ccccc1", cond="benzene", fig="p119b_fig2",
        note="B. 이민 질소의 알킬화로 이미늄 염이 된다",
        warn="그림의 알킬화제는 (CH₃)₂SO₄인데 B의 짝이온은 I⁻로 그려져 있다(교재 오류 목록 229쪽). 짝이온은 묻지 않는다"),
    rxn("r21", "229", "CCCC[N+](C)=Cc1ccccc1", "H₂O, NaOH", "CCCCNC", fig="p119b_fig2",
        note="45-53%. 가수분해로 benzaldehyde 가 떨어져 나가고 이차 아민만 남는다"),
    # ── 알코올·epoxide·락톤의 아미노화 ──
    rxn("r22", "230", "CO", "NH₃, Al₂O₃", "CN", cond="400 ℃", fig="p120a_fig1",
        note="이탈능력이 거의 없는 OH 도 Lewis 산이나 강한 탈수제가 있으면 떠난다(본문). methylamine 의 공업적 제법. 물이 함께 나온다"),
    rxn("r23", "230", "C1CO1", "NH₃", "NCCO", fig="p120a_fig2",
        note="무리(strain)가 걸린 epoxide 는 고리가 열리며 치환된다. ethanolamine"),
    rxn("r24", "230", "NCCO", "C1CO1", "OCCNCCO", fig="p120a_fig2",
        note="생긴 아민이 다시 epoxide 를 열어 diethanolamine 이 된다. 여기서 몇 단계를 더 거치면 N-mustard"),
    rxn("r25", "230", "O=C1CCO1", "NH₃", "[NH3+]CCC(=O)[O-]", fig="p120a_fig3",
        note="β-lactone 도 무리가 커서 열린다. β-alanine(쯔비터 이온). r12 와 같은 화합물을 다른 길로 얻는다"),
    # ── azide: 만들기와 쓰임 ──
    rxn("r26", "231", "CCCCCI", "NaN₃", "CCCCCN=[N+]=[N-]", cond="CH₃CH₂(OCH₂CH₂)₂OH, H₂O", fig="p120b_fig1",
        note="가장 흔한 azido 화 방법은 할로젠화물 + NaN₃(DMSO·DMF 또는 끓는점 높은 알코올 용매). 상이동 촉매를 쓰기도 한다(본문)"),
    rxn("r27", "231", "BrCCc1ccccc1", "NaN₃", "[N-]=[N+]=NCCc1ccccc1", cond="EtOH", fig="p120b_fig1", note="정량적"),
    rxn("r28", "231", "COC1OC(COS(=O)(=O)c2ccc(C)cc2)C2OC(C)(C)OC12", "NaN₃",
        "COC1OC(CN=[N+]=[N-])C2OC(C)(C)OC12", cond="EtOH", fig="p120b_fig1",
        note="일차 토실레이트만 바뀌고 아세탈(OCH₃)과 아세토나이드는 그대로 남는다. 책의 자동 인식은 triflate 로 읽었으나 그림은 TsO (그림을 따름). "
             "고리의 입체는 그림에 표시가 없어 적지 않음"),
    rxn("r29", "231", "BrCCc1ccccc1", TMG_N3, "[N-]=[N+]=NCCc1ccccc1", cond="CHCl₃, 환류", fig="p120b_fig2",
        note="정량적. tetramethylguanidinium azide 는 만들기 쉽고 안정하며 CHCl₃ 같은 낮은 비점 용매에 녹는다. "
             "α-haloketone·α-haloamide·glycosyl halide 처럼 반응성이 큰 할로젠화물에 쓴다(본문)"),
    rxn("r30", "231", "CCOC(=O)CCl", TMG_N3, "CCOC(=O)CN=[N+]=[N-]", cond="CHCl₃, 환류", fig="p120b_fig2",
        note="89%. α-halo 에스터. NaN₃를 쓰기 어려운 용매에서 된다"),
    rxn("r31", "232", "OCc1ccccc1", "2-fluoro-1-methylpyridinium p-tosylate(A), Et₃N", "C[n+]1ccccc1OCc1ccccc1",
        fig="p121a_fig1",
        note="B. 알코올의 O 가 피리디늄의 2번 탄소를 치환해 2-alkoxypyridinium 이 된다. OH 를 좋은 이탈기로 바꾸는 방법"),
    rxn("r32", "232", "C[n+]1ccccc1OCc1ccccc1", "LiN₃", "[N-]=[N+]=NCc1ccccc1", fig="p121a_fig1",
        note="높은 수율. 떠나는 것은 N-methyl-2-pyridone(Cn1ccccc1=O) — 방향족성을 되찾아 좋은 이탈기가 된다"),
    rxn("r33", "232", STEROL, "i) PPh₃, DEAD  ii) NaN₃", STER_N3, fig="p121a_fig2",
        stereo="반전: 3β-OH → 3α-N₃ ((S)→(R))",
        note="Mitsunobu 식 azido화. 알코올이 alkoxytriphenylphosphonium 염이 되고 azide 가 뒤에서 공격한다(본문). NaN₃ 대신 DPPA 나 HN₃도 쓴다",
        warn="책 그림의 출발물은 C4-C5 이중결합이 있는데 중간체·생성물에는 없다(교재 오류 목록 232쪽). "
             "포화 골격으로 적었고 이중결합 유무는 묻지 않는다"),
    rxn("r34", "232", "*N=[N+]=[N-]", "환원", R_NH2,
        note="본문만. 아자이드는 일차 아민으로 쉽게 환원된다. 고리 첨가 반응에도 쓴다. 시약은 책에 없음"),
    # ── 이차 아마이드의 N-알킬화와 O-알킬화 ──
    rxn("r35", "232", "O=C1CCCCCN1", "NaH", "[Na+].O=C1CCCCC[N-]1", cond="benzene", fig="p121a_fig3",
        note="이차 아마이드의 N-H 는 imide 보다 산도가 약하지만 NaH 면 떨어진다. 생긴 음이온은 O 쪽에도 전하가 퍼져 있다(책 그림은 N 에 음전하를 적었고 그대로 따랐다)"),
    rxn("r36", "232", "[Na+].O=C1CCCCC[N-]1", "CH₃I", "CN1CCCCCC1=O", fig="p121a_fig3",
        note="N-알킬화된 락탐. 부드러운 친전자체(CH₃I)는 질소 쪽에서 반응한다"),
    rxn("r37", "233", "O=C1CCCCCN1", "Et₃O⁺BF₄⁻", "CCOC1=NCCCCC1", fig="p121b_fig2",
        note="알킬화 능력이 더 큰 시약을 쓰면 N 이 아니라 O 가 알킬화되어 iminoester 가 된다. "
             "dimethyl sulfate 도 같은 결과이고, 생긴 염을 중화하면 iminoester 를 얻는다(본문)"),
    rxn("r38", "231", "C[n+]1ccccc1O*", "thiol 또는 아민", "*S[1*]",
        note="본문만. 중간체 B 는 azide 말고 thiol·아민과도 반응해 sulfide 나 아민을 준다. 생성물 SMILES 는 thiol 쪽만 적음"),
]
for _r in reactions:
    for _k in ("start", "product"):
        _r[_k] = _r[_k].replace("{S}", SIDE)

left_out = [
    ("p121b_fig1", "4.2.4 시아노기 치환(233쪽 아래)의 그림이라 T5에서 다룬다"),
]

mechanisms, concepts, facts, cells, nodes, compare = [], [], [], [], {}, []

cards = {
    "질소_친핵체": ("질소: 가리개를 달면 조용해지고, H⁺를 떼면 되살아난다", [
        mol("*[NH2:1]", "아민 — 고립전자쌍이 탄소를 공격한다", {1: "nu"}),
        mol("*[NH:1]C(C)=O", "아마이드 — 전자쌍이 C=O 쪽으로 끌린다", {}),
        mol("O=C1[NH:1]C(=O)c2ccccc21", "phthalimide — N–H 의 산도가 가장 크다", {}),
        mol("O=C1[N-:1]C(=O)c2ccccc21", "imide 음이온 — 되살아난 친핵체", {1: "nu"})]),
    "가리개": ("2차 아민을 얻는 세 가리개 (한 번 알킬화한 뒤 모습) · 초록은 떼어 낼 자리", [
        mol("*[N:1]([CH3:3])[S:2](=O)(=O)C", "설폰아마이드 — Zn, CH₃CO₂H 로 N–S 를 끊는다", {2: "lg"}),
        mol("*[N:1]([CH3:3])[C:2](=O)C(F)(F)F", "트라이플루오로아세트아마이드 — LiAlH₄ 로 환원해 뗀다", {2: "lg"}),
        mol("*[N+:1]([CH3:3])=[CH:2]c1ccccc1", "이미늄 — 가수분해하면 benzaldehyde 가 떨어진다", {2: "lg"})]),
    "아자이드": ("아자이드: 붙을 때는 작고 센 친핵체, 쓸 때는 환원해 1차 아민", [
        mol("[N-:1]=[N+]=[N-]", "azide 이온 (N₃⁻) — 표 4.2 의 n = 4.00", {1: "nu"}),
        mol("*C[N:1]=[N+]=[N-]", "알킬 아자이드 — 더 알킬화되지 않는다", {}),
        mol("*C[NH2:1]", "환원하면 1차 아민만 나온다", {1: "nu"})]),
}

THEME = dict(id="T04", name="질소 친핵체: 1차·2차 아민의 선택적 합성", section="4.2.3", pages="227-233",
             reactions=reactions, left_out=left_out, mechanisms=mechanisms, concepts=concepts, facts=facts, cells=cells,
             nodes=nodes, compare=compare, cards=cards)
