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

# -- 메커니즘 --------------------------------------------------------------
def new(smi, label="", roles=None, turn=None):
    return mol(smi, label, roles, turn, reagent=True)


PH3 = "(c1ccccc1)(c1ccccc1)c1ccccc1"
PH3B = "(c5ccccc5)(c6ccccc6)c7ccccc7"   # 스테로이드 고리 번호와 겹치지 않게
BU = "[CH3:11][CH2:12][CH2:13][CH2:14]"          # n-butyl
OCTYL = "[C@H:31]([CH3:32])[CH2:33]CCCCC"                       # (R)-octan-2-일: 앞에 질소가 온다 (r08)
STER3 = "[CH3:41][C@:42]12CC[C@H:2]({X})C[C@@H:43]1CC[C@@H]1[C@@H]2CC[C@]2(C)[C@@H](" + SIDE + ")CC[C@@H]12"
STER_O = STER3.format(X="[O:3][H:4]")
STER_ALK = STER3.format(X="[O:3][P+:10]" + PH3B)
STER_AZ = ("[CH3:41][C@:42]12CC[C@@H:2]([N:21]=[N+:22]=[N-:23])C[C@@H:43]1CC[C@@H]1[C@@H]2CC[C@]2(C)[C@@H]("
           + SIDE + ")CC[C@@H]12")
STEROID = {42: (0, .75), 43: (0, -.75), 2: (-2.6, -.75), 41: (0, 2.25)}    # 스테로이드를 그리는 관례 방향 (C10, C5, C3, C19), T02 와 같음

mechanisms = [
    mech("T04-m01", "중성 아민은 왜 멈추지 않는가 (거듭되는 알킬화)", "CH₃I", reactions=["r01", "r02"], page="227",
         source="교재에 없음: 227쪽 본문은 글로만 적는다. 기질은 229쪽에 나오는 n-butylamine과 CH₃I로 정했다", steps=[
        step("아민의 고립전자쌍이 CH₃I를 공격", "SN2",
             [mol(f"{BU}[NH2:1]", "n-butylamine", {1: "nu"}),
              new("[CH3:2][I:3]", "CH₃I", {2: "e", 3: "lg"}, turn=(2, 3))],
             [mol(f"{BU}[NH2+:1][CH3:2]", "이차 암모늄 이온"), mol("[I-:3]", "I⁻", {3: "lg"})],
             [(1, 2), ((2, 3), 3)], say="질소가 탄소를 뒤에서 공격하고 I⁻가 결합 전자를 가지고 떠난다",
             why="중성 아민도 넉넉한 친핵체다. 문제는 여기서 멈추지 않는다는 데 있다"),
        step("남아 있는 아민이 H⁺를 가져가 이차 아민이 풀려남", "양성자 이동",
             [mol(f"{BU}[N+:1]([H:4])([H:5])[CH3:2]", "이차 암모늄 이온", {4: "h"}),
              new("[CH3:21][CH2:22][CH2:23][CH2:24][NH2:6]", "또 다른 n-butylamine", {6: "nu"})],
             [mol(f"{BU}[N:1]([H:5])[CH3:2]", "N-methylbutylamine (이차 아민)", {1: "nu"}),
              mol("[CH3:21][CH2:22][CH2:23][CH2:24][NH2+:6][H:4]", "butylammonium", {4: "h"})],
             [(6, 4), ((1, 4), 1)], say="출발물인 아민이 염기로 일해 H⁺를 받고, 자유로운 이차 아민이 풀려 나온다",
             pka="아민의 짝산끼리라 pKa가 비슷해(둘 다 약 10-11) H⁺는 쉽게 오간다",
             why="풀려 나온 이차 아민은 출발물 못지않은 친핵체라 1단계와 똑같이 또 알킬화된다. "
                 "알킬화제를 조금만 넣어도 1·2·3차 아민과 사차 암모늄염이 섞이는 까닭이다")]),

    mech("T04-m02", "Gabriel 방법: phthalimide에 알킬기 달기", "i) KOH  ii) BrCH(CO₂Et)₂", cond="110-140 ℃",
         reactions=["r05", "r06"], page="227",
         source="교재에 없음: 227쪽은 반응식만 싣는다. 단계는 일반 SN2이고 염기는 그림의 KOH를 따랐다", steps=[
        step("염기가 imide의 N–H를 떼어 냄", "양성자 이동",
             [mol("[O:5]=[C:2]1[N:1]([H:4])[C:7](=[O:8])c2ccccc21", "phthalimide", {4: "h"}),
              new("[O-:6][H:19]", "HO⁻ (KOH)", {6: "nu"})],
             [mol("[O:5]=[C:2]1[N-:1][C:7](=[O:8])c2ccccc21", "imide 음이온", {1: "nu"}),
              mol("[H:4][O:6][H:19]", "H₂O", {4: "h"})],
             [(6, 4), ((1, 4), 1)], say="카보닐 두 개 사이의 N–H가 떨어져 질소에 음전하가 남는다",
             pka="phthalimide 약 8.3 · 물 14. 보통 아마이드(약 17)나 아민(약 35)과 달리 약한 염기로도 넘어간다",
             why="음전하가 질소에만 있지 않고 양쪽 카보닐 산소로 퍼져 안정하다. 이것이 imide를 고른 까닭이다"),
        step("Imide 음이온이 할로젠화 알킬을 공격", "SN2",
             [mol("[O:5]=[C:2]1[N-:1][C:7](=[O:8])c2ccccc21", "imide 음이온", {1: "nu"}),
              new("CCOC(=O)[CH:15]([Br:16])C(=O)OCC", "diethyl bromomalonate", {15: "e", 16: "lg"}, turn=(15, 16))],
             [mol("CCOC(=O)[CH:15](C(=O)OCC)[N:1]1[C:2](=[O:5])c2ccccc2[C:7]1=[O:8]", "N-알킬 phthalimide"),
              mol("[Br-:16]", "Br⁻", {16: "lg"})],
             [(1, 15), ((15, 16), 16)], say="질소가 C–Br 반대쪽에서 들어오고 Br⁻가 떠난다",
             name="Gabriel 합성",
             why="알킬기가 붙는 순간 질소는 다시 중성 imide가 되어 고립전자쌍이 카보닐로 끌려간다. "
                 "그래서 두 번째 알킬화가 일어나지 않고, 일차 아민만 얻는다")]),

    mech("T04-m03", "하이드라진으로 phthalimide 벗기기 (Ing-Manske)", "H₂NNH₂", cond="EtOH, 환류",
         reactions=["r08"], page="228",
         source="교재에 없음: 228쪽은 반응식만 싣는다. 두 번 더해 고리를 바꿔 다는 길은 "
                "https://en.wikipedia.org/wiki/Gabriel_synthesis 의 Ing-Manske 설명을 따랐다. "
                "N과 O 사이의 양성자 이동은 하이드라진 한 분자가 나르는 것으로 그렸다",
         also="양성자 이동 단계들을 묶어 4단계로 그린 그림", steps=[
        step("하이드라진의 질소가 카보닐 탄소를 공격", "카보닐 첨가",
             [mol(f"[O:5]=[C:2]1[N:1]({OCTYL})[C:7](=[O:8])c2ccccc21", "N-알킬 phthalimide", {2: "e"}),
              new("[H:12][N:11]([H:13])[N:10]([H:14])[H:15]", "하이드라진 (친핵체)", {10: "nu"})],
             [mol(f"[O-:5][C:2]1([N+:10]([H:14])([H:15])[N:11]([H:12])[H:13])[N:1]({OCTYL})[C:7](=[O:8])c2ccccc21",
                  "쯔비터 이온 사면체 중간체")],
             [(10, 2), ((2, 5), 5)], say="질소가 카보닐 탄소에 붙고 C=O 전자쌍은 산소로 올라간다",
             why="하이드라진은 옆 질소의 고립전자쌍 덕에 보통 아민보다 센 친핵체다(α 효과)",
             stereo="공격받는 자리는 카보닐 탄소라 알킬 쪽 C의 배열은 건드리지 않는다"),
        step("C=O가 되살아나며 imide 고리가 열림", "제거 (고리 열림)",
             [mol(f"[O-:5][C:2]1([N+:10]([H:14])([H:15])[N:11]([H:12])[H:13])[N:1]({OCTYL})[C:7](=[O:8])c2ccccc21",
                  "사면체 중간체", {5: "nu", 1: "lg"})],
             [mol(f"[H:12][N:11]([H:13])[N+:10]([H:14])([H:15])[C:2](=[O:5])c1ccccc1[C:7](=[O:8])[N-:1]({OCTYL})",
                  "고리가 열린 쯔비터 이온", {1: "lg"})],
             [(5, (5, 2)), ((2, 1), 1)], say="산소가 전자쌍을 밀어 C=O를 되살리고, 고리의 C–N이 끊겨 아마이드 음이온이 된다",
             why="아마이드 음이온은 카보닐로 음전하가 퍼져 떠날 수 있는 이탈기다. 여기서 질소는 아직 고리에 붙어 있다"),
        step("하이드라진이 N⁺–H를 가져감", "양성자 이동",
             [mol(f"[H:12][N:11]([H:13])[N+:10]([H:14])([H:15])[C:2](=[O:5])c1ccccc1[C:7](=[O:8])[N-:1]({OCTYL})",
                  "쯔비터 이온", {15: "h"}),
              new("[H:22][N:21]([H:23])[N:20]([H:24])[H:25]", "또 다른 하이드라진 (염기)", {20: "nu"})],
             [mol(f"[H:12][N:11]([H:13])[N:10]([H:14])[C:2](=[O:5])c1ccccc1[C:7](=[O:8])[N-:1]({OCTYL})",
                  "하이드라지드 + 아마이드 음이온", {1: "nu"}),
              mol("[H:22][N:21]([H:23])[N+:20]([H:24])([H:25])[H:15]", "하이드라지늄", {15: "h"})],
             [(20, 15), ((10, 15), 10)], say="양전하를 띤 질소에서 H⁺가 떨어져 중성 하이드라지드가 된다",
             pka="하이드라지늄 약 8. 아실기가 붙은 N⁺–H는 이보다 훨씬 센 산이라 넘어간다"),
        step("아마이드 음이온이 H⁺를 받음", "양성자 이동",
             [mol(f"[H:12][N:11]([H:13])[N:10]([H:14])[C:2](=[O:5])c1ccccc1[C:7](=[O:8])[N-:1]({OCTYL})",
                  "아마이드 음이온", {1: "nu"}),
              mol("[H:22][N:21]([H:23])[N+:20]([H:24])([H:25])[H:15]", "하이드라지늄", {15: "h"})],
             [mol(f"[H:12][N:11]([H:13])[N:10]([H:14])[C:2](=[O:5])c1ccccc1[C:7](=[O:8])[N:1]([H:15]){OCTYL}",
                  "두 자리 모두 중성인 중간체", {15: "h"}),
              mol("[H:22][N:21]([H:23])[N:20]([H:24])[H:25]", "하이드라진 (되살아남)", {20: "nu"})],
             [(1, 15), ((20, 15), 20)],
             say="앞 단계에서 생긴 하이드라지늄이 H⁺를 돌려준다"),
        step("하이드라지드의 NH₂가 남은 카보닐을 분자 안에서 공격", "분자 안 카보닐 첨가",
             [mol(f"[H:12][N:11]([H:13])[N:10]([H:14])[C:2](=[O:5])c1ccccc1[C:7](=[O:8])[N:1]([H:15]){OCTYL}",
                  "중간체", {11: "nu", 7: "e"})],
             [mol(f"[O-:8][C:7]1([N:1]([H:15]){OCTYL})[N+:11]([H:12])([H:13])[N:10]([H:14])[C:2](=[O:5])c2ccccc21",
                  "6원 고리 사면체 중간체")],
             [(11, 7), ((7, 8), 8)], say="끝 질소가 같은 분자의 다른 카보닐을 공격해 6원 고리가 닫힌다",
             why="같은 분자 안이라 서로 만날 확률이 매우 높다. 이 고리가 phthalhydrazide가 된다"),
        step("고리가 굳으며 아민이 떨어져 나감", "제거",
             [mol(f"[O-:8][C:7]1([N:1]([H:15]){OCTYL})[N+:11]([H:12])([H:13])[N:10]([H:14])[C:2](=[O:5])c2ccccc21",
                  "사면체 중간체", {8: "nu", 1: "lg"})],
             [mol("[O:8]=[C:7]1[N+:11]([H:12])([H:13])[N:10]([H:14])[C:2](=[O:5])c2ccccc21", "phthalhydrazide (양성자 하나 남음)"),
              mol(f"[N-:1]([H:15]){OCTYL}", "아민 음이온", {1: "lg"})],
             [(8, (8, 7)), ((7, 1), 1)], say="산소가 밀어 C=O를 되살리고 C–N이 끊겨 아민이 떨어진다",
             why="여기서 그린 아민 음이온은 실제로는 오래 살지 못하고, 끊기는 것과 거의 동시에 "
                 "옆의 N–H에서 H⁺를 받는다. 두 일을 나누어 그린 것뿐이다",
             stereo="끊기는 것은 아실 C–N이다. 알킬 쪽 C의 배열은 (R) 그대로다"),
        step("아민 음이온이 H⁺를 받아 일차 아민이 됨", "양성자 이동",
             [mol(f"[N-:1]([H:15]){OCTYL}", "아민 음이온", {1: "nu"}),
              mol("[O:8]=[C:7]1[N+:11]([H:12])([H:13])[N:10]([H:14])[C:2](=[O:5])c2ccccc21", "phthalhydrazide 양이온", {13: "h"})],
             [mol(f"[N:1]([H:15])([H:13]){OCTYL}", "(R)-octan-2-amine", {13: "h"}),
              mol("[O:8]=[C:7]1[N:11]([H:12])[N:10]([H:14])[C:2](=[O:5])c2ccccc21", "phthalhydrazide")],
             [(1, 13), ((11, 13), 11)], say="H⁺가 옮겨 가 중성 일차 아민과 phthalhydrazide가 남는다",
             pka="아민의 짝산 약 10 · 아실기 둘 사이의 N–H는 그보다 센 산이라 넘어간다",
             stereo="처음부터 끝까지 C–N 결합은 한 번도 끊기지 않아 배열은 (R) 그대로다")]),

    mech("T04-m04", "Delepine 반응: 할로젠화물과 고리 아민의 첫 반응", "hexamethylenetetramine, NaHCO₃", cond="aq. EtOH",
         reactions=["r11"], page="228",
         source="교재에 없음: 228쪽은 반응식만 싣는다. 가수분해 단계(r12)는 책에도 메커니즘이 없고 "
                "폼알데하이드가 여러 번 떨어져 나가는 긴 길이라 그리지 않았다",
         also="NaHCO₃로 산을 먼저 중화하지 않고 카복실산 그대로 알킬화한 그림", steps=[
        step("NaHCO₃가 카복실산의 H⁺를 받음", "양성자 이동",
             [mol("[H:6][O:1][C:2](=[O:3])[CH2:4][CH2:5][Br:7]", "3-bromopropanoic acid", {6: "h"}),
              new("[O-:36][C:37](=[O:38])[O:39][H:40]", "HCO₃⁻ (NaHCO₃)", {36: "nu"})],
             [mol("[O-:1][C:2](=[O:3])[CH2:4][CH2:5][Br:7]", "carboxylate"),
              mol("[H:6][O:36][C:37](=[O:38])[O:39][H:40]", "H₂CO₃ (→ CO₂ + H₂O)", {6: "h"})],
             [(36, 6), ((1, 6), 1)], say="약염기로도 카복실산은 쉽게 carboxylate가 된다",
             pka="카복실산 약 4.9 · H₂CO₃ 6.4. 생긴 H₂CO₃가 CO₂로 빠져나가 되돌아오지 않는다",
             why="산 쪽을 먼저 없애 두어야 아민이 염기로 낭비되지 않는다"),
        step("고리 아민의 질소가 탄소를 공격", "SN2",
             [mol("[O-:1][C:2](=[O:3])[CH2:4][CH2:5][Br:7]", "carboxylate", {5: "e", 7: "lg"}, turn=(5, 7)),
              new("C1[N:21]2CN3CN1CN(C2)C3", "hexamethylenetetramine", {21: "nu"})],
             [mol("[O-:1][C:2](=[O:3])[CH2:4][CH2:5][N+:21]12CN3CN(CN(C3)C1)C2", "사차 암모늄염 (쯔비터 이온)"),
              mol("[Br-:7]", "Br⁻", {7: "lg"})],
             [(21, 5), ((5, 7), 7)], say="질소 네 개 가운데 하나가 C–Br을 공격해 사차 암모늄염이 된다",
             name="Delepine 반응",
             why="질소가 사차가 되면 더는 친핵체가 아니므로 거기서 멈춘다. 이것을 가수분해하면 일차 아민만 나온다. "
                 "할로젠화물이 활성화되어 있어야 하고 브로민화물·아이오딘화물이어야 한다는 한계가 있다(본문)")]),

    mech("T04-m05", "설폰아마이드를 거쳐 이차 아민 만들기: 알킬화까지", "i) RSO₂Cl, pyridine  ii) CH₃I, K₂CO₃",
         reactions=["r14"], page="229",
         source="교재에 없음: 229쪽은 반응식만 싣는다. 황에서의 치환은 부가-제거로 그렸다(교재에 없음). "
                "Zn/CH₃CO₂H로 C–S를 끊는 마지막 단계(r15)는 발생기 수소가 끼어드는 길이라 그리지 않았다", steps=[
        step("아민의 질소가 설포닐 황을 공격", "황에 부가",
             [mol(f"{BU}[NH2:1]", "n-butylamine", {1: "nu"}),
              new("[O:4]=[S:2](=[O:5])([Cl:3])[CH2:6][C:7](=[O:8])[CH2:9]c1ccccc1", "sulfonyl chloride", {2: "e"})],
             [mol(f"{BU}[NH2+:1][S:2]([O-:4])(=[O:5])([Cl:3])[CH2:6][C:7](=[O:8])[CH2:9]c1ccccc1",
                  "S에 붙은 쯔비터 이온 중간체")],
             [(1, 2), ((2, 4), 4)], say="질소가 황에 붙고 S=O 전자쌍 하나가 산소로 올라간다",
             why="황은 탄소보다 크고 빈 자리가 많아 친핵체를 쉽게 받아들인다"),
        step("S=O가 되살아나며 Cl⁻가 떠남", "제거",
             [mol(f"{BU}[NH2+:1][S:2]([O-:4])(=[O:5])([Cl:3])[CH2:6][C:7](=[O:8])[CH2:9]c1ccccc1",
                  "중간체", {4: "nu", 3: "lg"})],
             [mol(f"{BU}[NH2+:1][S:2](=[O:4])(=[O:5])[CH2:6][C:7](=[O:8])[CH2:9]c1ccccc1", "양성자가 남은 설폰아마이드"),
              mol("[Cl-:3]", "Cl⁻", {3: "lg"})],
             [(4, (4, 2)), ((2, 3), 3)], say="산소가 전자쌍을 밀어 S=O를 되살리고 Cl⁻가 떠난다"),
        step("Pyridine이 H⁺를 가져감", "양성자 이동",
             [mol(f"{BU}[N+:1]([H:15])([H:16])[S:2](=[O:4])(=[O:5])[CH2:6][C:7](=[O:8])[CH2:9]c1ccccc1",
                  "양성자가 남은 설폰아마이드", {15: "h"}),
              new("c1cc[n:20]cc1", "pyridine (염기)", {20: "nu"})],
             [mol(f"{BU}[N:1]([H:16])[S:2](=[O:4])(=[O:5])[CH2:6][C:7](=[O:8])[CH2:9]c1ccccc1", "설폰아마이드"),
              mol("[H:15][n+:20]1ccccc1", "pyridinium", {15: "h"})],
             [(20, 15), ((1, 15), 1)], say="pyridine이 반응에서 나오는 HCl을 받아 낸다",
             pka="pyridinium 5.2. 양전하를 띤 질소의 H는 이보다 훨씬 센 산이라 넘어간다"),
        step("약염기 K₂CO₃가 설폰아마이드의 N–H를 떼어 냄", "양성자 이동",
             [mol(f"{BU}[N:1]([H:16])[S:2](=[O:4])(=[O:5])[CH2:6][C:7](=[O:8])[CH2:9]c1ccccc1",
                  "설폰아마이드", {16: "h"}),
              new("[O-:36][C:37](=[O:38])[O-:39]", "CO₃²⁻ (K₂CO₃)", {36: "nu"})],
             [mol(f"{BU}[N-:1][S:2](=[O:4])(=[O:5])[CH2:6][C:7](=[O:8])[CH2:9]c1ccccc1", "설폰아마이드 음이온", {1: "nu"}),
              mol("[H:16][O:36][C:37](=[O:38])[O-:39]", "HCO₃⁻", {16: "h"})],
             [(36, 16), ((1, 16), 1)], say="설포닐기가 전자를 끌어 N–H가 센 산이 되어 있다",
             pka="설폰아마이드 약 10 · HCO₃⁻ 약 10.3. 아민(약 35)과 달리 약염기로도 음이온이 된다",
             why="친핵성을 잃었던 질소가 음이온이 되어 되살아난다"),
        step("설폰아마이드 음이온이 CH₃I를 공격", "SN2",
             [mol(f"{BU}[N-:1][S:2](=[O:4])(=[O:5])[CH2:6][C:7](=[O:8])[CH2:9]c1ccccc1", "설폰아마이드 음이온", {1: "nu"}),
              new("[CH3:25][I:26]", "CH₃I", {25: "e", 26: "lg"}, turn=(25, 26))],
             [mol(f"{BU}[N:1]([CH3:25])[S:2](=[O:4])(=[O:5])[CH2:6][C:7](=[O:8])[CH2:9]c1ccccc1",
                  "N,N-dialkylsulfonamide"), mol("[I-:26]", "I⁻", {26: "lg"})],
             [(1, 25), ((25, 26), 26)], say="질소가 CH₃I를 뒤에서 공격한다",
             why="알킬기가 붙으면 N–H가 없어져 더는 음이온이 되지 못한다. 그래서 딱 한 번만 알킬화되고, "
                 "설포닐기를 떼면 이차 아민만 남는다")]),

    mech("T04-m06", "이민을 거쳐 이차 아민 만들기", "i) (CH₃)₂SO₄  ii) H₂O, NaOH",
         reactions=["r19", "r21"], page="229", start="N-butylbenzaldimine",
         source="교재에 없음: 229쪽은 반응식만 싣는다. 이민을 만드는 앞 단계(아민 + benzaldehyde)는 카보닐 화학이라 "
                "여기서는 이민에서 시작했다. 이미늄의 가수분해 순서는 "
                "https://en.wikipedia.org/wiki/Iminium 와 일반 카보닐 화학을 따랐다",
         also="물이 들어온 뒤 양성자가 O에서 N으로 바로 옮겨 가는 것으로 묶어 그린 그림", steps=[
        step("이민의 질소가 dimethyl sulfate를 공격", "SN2",
             [mol(f"{BU}[N:1]=[CH:2]c1ccccc1", "N-butylbenzaldimine", {1: "nu"}),
              new("[CH3:15][O:16][S:17](=[O:18])(=[O:19])[O:20][CH3:21]", "(CH₃)₂SO₄", {15: "e", 16: "lg"},
                  turn=(15, 16))],
             [mol(f"{BU}[N+:1]([CH3:15])=[CH:2]c1ccccc1", "이미늄 염"),
              mol("[O-:16][S:17](=[O:18])(=[O:19])[O:20][CH3:21]", "methyl sulfate", {16: "lg"})],
             [(1, 15), ((15, 16), 16)], say="이민 질소의 고립전자쌍이 메틸기를 가져온다",
             why="이민의 질소는 한 번 알킬화되면 C=N⁺가 되어 고립전자쌍이 없다. 그래서 두 번째 알킬화가 일어나지 않는다"),
        step("물이 이미늄 탄소를 공격", "카보닐 식 첨가",
             [mol(f"{BU}[N+:1]([CH3:15])=[CH:2]c1ccccc1", "이미늄 염", {2: "e"}),
              new("[H:22][O:23][H:24]", "H₂O (친핵체)", {23: "nu"})],
             [mol(f"{BU}[N:1]([CH3:15])[CH:2]([O+:23]([H:22])[H:24])c1ccccc1", "양성자가 남은 aminol")],
             [(23, 2), ((1, 2), 1)], say="C=N⁺의 탄소는 카보닐 탄소처럼 전자가 모자라 물도 공격할 수 있다",
             why="질소가 양전하를 띠고 있어 탄소가 훨씬 친전자적이다"),
        step("HO⁻가 O⁺–H를 떼어 냄", "양성자 이동",
             [mol(f"{BU}[N:1]([CH3:15])[CH:2]([O+:23]([H:22])[H:24])c1ccccc1", "양성자가 남은 aminol", {22: "h"}),
              new("[O-:25][H:26]", "HO⁻ (NaOH)", {25: "nu"})],
             [mol(f"{BU}[N:1]([CH3:15])[CH:2]([O:23][H:24])c1ccccc1", "aminol (반쪽 아미날)"),
              mol("[H:22][O:25][H:26]", "H₂O", {22: "h"})],
             [(25, 22), ((23, 22), 23)], say="양전하를 띤 산소에서 H⁺가 떨어져 중성 aminol이 된다",
             pka="양전하를 띤 O의 H는 매우 센 산이라 물로도 떨어진다"),
        step("질소가 H⁺를 받아 이탈기로 바뀜", "양성자 이동",
             [mol(f"{BU}[N:1]([CH3:15])[CH:2]([O:23][H:24])c1ccccc1", "aminol", {1: "nu"}),
              mol("[H:22][O:25][H:26]", "H₂O", {22: "h"})],
             [mol(f"{BU}[N+:1]([H:22])([CH3:15])[CH:2]([O:23][H:24])c1ccccc1", "양성자가 붙은 aminol"),
              mol("[O-:25][H:26]", "HO⁻", {25: "nu"})],
             [(1, 22), ((22, 25), 25)], say="질소가 H⁺를 받으면 중성 아민으로 떠날 수 있게 된다",
             pka="아민의 짝산 약 10 · 물 14. 염기 쪽으로 치우쳐 있지만 양성자가 붙은 것만 앞으로 간다",
             why="양성자를 받지 않으면 질소는 아민 음이온(짝산 pKa 약 35)으로 떠나야 해서 길이 막힌다"),
        step("C–N이 끊기며 benzaldehyde가 생김", "제거",
             [mol(f"{BU}[N+:1]([H:22])([CH3:15])[CH:2]([O:23][H:24])c1ccccc1", "양성자가 붙은 aminol",
                  {23: "nu", 1: "lg"})],
             [mol("[H:24][O+:23]=[CH:2]c1ccccc1", "양성자가 붙은 benzaldehyde"),
              mol(f"{BU}[N:1]([H:22])[CH3:15]", "N-methylbutylamine (이차 아민)", {1: "lg"})],
             [(23, (23, 2)), ((2, 1), 1)], say="산소가 전자쌍을 밀어 C=O를 만들고 이차 아민이 떠난다",
             why="여기서 얻으려던 이차 아민이 나온다. benzaldehyde는 처음에 넣은 그대로 돌아온다"),
        step("HO⁻가 H⁺를 떼어 benzaldehyde가 됨", "양성자 이동",
             [mol("[H:24][O+:23]=[CH:2]c1ccccc1", "양성자가 붙은 benzaldehyde", {24: "h"}),
              mol("[O-:25][H:26]", "HO⁻", {25: "nu"})],
             [mol("[O:23]=[CH:2]c1ccccc1", "benzaldehyde"), mol("[H:24][O:25][H:26]", "H₂O", {24: "h"})],
             [(25, 24), ((23, 24), 23)], say="benzaldehyde가 그대로 되돌아 나온다",
             why="아민 쪽만 가려내는 '가리개'로 쓰인 셈이다")]),

    mech("T04-m07", "Epoxide의 아미노화", "NH₃", reactions=["r23"], page="230",
         source="교재에 없음: 230쪽은 반응식만 싣는다. 단계는 일반 epoxide 열림이다", steps=[
        step("암모니아가 epoxide의 탄소를 공격", "SN2 (고리 열림)",
             [mol("[CH2:2]1[O:3][CH2:4]1", "ethylene oxide", {2: "e", 3: "lg"}),
              new("[N:6]([H:7])([H:8])[H:9]", "NH₃ (친핵체)", {6: "nu"})],
             [mol("[H:7][N+:6]([H:8])([H:9])[CH2:2][CH2:4][O-:3]", "쯔비터 이온", {3: "lg"})],
             [(6, 2), ((2, 3), 3)], say="질소가 탄소를 공격하고 C–O가 끊기며 고리가 열린다",
             why="3원 고리는 결합각이 눌려 있어(무리) 이탈능력이 나쁜 alkoxide라도 떠난다. "
                 "고리가 열리며 무리가 풀리는 것이 미는 힘이다"),
        step("암모니아가 N⁺–H를 가져감", "양성자 이동",
             [mol("[H:7][N+:6]([H:8])([H:9])[CH2:2][CH2:4][O-:3]", "쯔비터 이온", {7: "h"}),
              new("[N:10]([H:11])([H:12])[H:13]", "또 다른 NH₃", {10: "nu"})],
             [mol("[N:6]([H:8])([H:9])[CH2:2][CH2:4][O-:3]", "alkoxide", {3: "nu"}),
              mol("[H:7][N+:10]([H:11])([H:12])[H:13]", "NH₄⁺", {7: "h"})],
             [(10, 7), ((6, 7), 6)], say="양전하를 띤 질소에서 H⁺가 떨어진다",
             pka="NH₄⁺ 9.2. 암모니아가 넉넉히 들어 있어 H⁺를 받아 준다"),
        step("alkoxide가 H⁺를 받음", "양성자 이동",
             [mol("[N:6]([H:8])([H:9])[CH2:2][CH2:4][O-:3]", "alkoxide", {3: "nu"}),
              mol("[H:7][N+:10]([H:11])([H:12])[H:13]", "NH₄⁺", {7: "h"})],
             [mol("[N:6]([H:8])([H:9])[CH2:2][CH2:4][O:3][H:7]", "ethanolamine", {7: "h"}),
              mol("[N:10]([H:11])([H:12])[H:13]", "NH₃ (되살아남)", {10: "nu"})],
             [(3, 7), ((7, 10), 10)], say="alkoxide가 H⁺를 받아 ethanolamine이 된다",
             pka="알코올 약 16 · NH₄⁺ 9.2. 완전히 넘어간다",
             why="생긴 ethanolamine은 암모니아보다 센 친핵체라 epoxide를 또 열어 diethanolamine이 된다(230쪽)")]),

    mech("T04-m08", "β-lactone의 아미노화", "NH₃", reactions=["r25"], page="230",
         source="교재에 없음: 230쪽은 반응식만 싣는다. 암모니아가 아실 탄소가 아니라 β-탄소를 공격해 "
                "β-alanine이 나오는 것으로 그렸다. 카보닐 탄소를 공격하면 아마이드가 되므로 책의 생성물과 맞지 않는다", steps=[
        step("암모니아가 β-탄소를 공격해 고리가 열림", "SN2 (고리 열림)",
             [mol("[O:1]=[C:2]1[O:3][CH2:4][CH2:5]1", "β-propiolactone", {4: "e", 3: "lg"}),
              new("[N:6]([H:7])([H:8])[H:9]", "NH₃ (친핵체)", {6: "nu"})],
             [mol("[H:7][N+:6]([H:8])([H:9])[CH2:4][CH2:5][C:2](=[O:1])[O-:3]", "β-alanine (쯔비터 이온)", {3: "lg"})],
             [(6, 4), ((4, 3), 3)], say="4원 고리의 알킬 쪽 C–O가 끊기며 carboxylate가 남는다",
             why="4원 고리도 무리가 커서 열린다. 떠나는 산소가 carboxylate가 되어 안정해지는 것이 미는 힘이다. "
                 "양전하와 음전하가 한 분자에 남아 쯔비터 이온이 된다")]),

    mech("T04-m09", "할로젠화물의 azido화", "NaN₃", cond="높은 끓는점 알코올, H₂O", reactions=["r26"], page="231",
         source="교재에 없음: 231쪽은 반응식만 싣는다. 단계는 일반 SN2다", steps=[
        step("아자이드 이온이 일차 탄소를 공격", "SN2",
             [mol("[CH3:30]CCC[CH2:11][I:12]", "1-iodopentane", {11: "e", 12: "lg"}, turn=(11, 12)),
              new("[N-:1]=[N+:2]=[N-:3]", "N₃⁻ (친핵체)", {1: "nu"})],
             [mol("[CH3:30]CCC[CH2:11][N:1]=[N+:2]=[N-:3]", "pentyl azide"), mol("[I-:12]", "I⁻", {12: "lg"})],
             [(1, 11), ((11, 12), 12)], say="끝 질소가 C–I 반대쪽에서 들어오고 I⁻가 떠난다",
             why="N₃⁻는 작고 센 친핵체(표 4.2의 n = 4.00)지만 염기성은 약해(HN₃ pKa 4.7) 제거 반응이 거의 없다. "
                 "붙고 나면 질소는 더 알킬화되지 않으므로, 환원하면 일차 아민만 얻는다")]),

    mech("T04-m10", "Mitsunobu 식 azido화 (알코올을 바로 아자이드로)", "i) PPh₃, DEAD  ii) NaN₃",
         page="232", start="3β-hydroxy 스테로이드",
         source="교재에 없음: 232쪽 본문은 alkoxytriphenylphosphonium 염이 생기고 azide가 후면에서 공격한다고만 적는다. "
                "DEAD 음이온이 알코올의 H⁺를 받는 순서는 https://en.wikipedia.org/wiki/Mitsunobu_reaction 를 따랐다. "
                "책 그림의 출발물에만 있는 C4-C5 이중결합은 빼고 포화 골격으로 그렸다",
         also="알코올의 O가 인을 먼저 공격하고 나서 H⁺를 잃는 그림", steps=[
        step("인이 DEAD의 질소를 공격", "N=N에 첨가",
             [new(f"[P:10]{PH3}", "PPh₃", {10: "nu"}), new("CCOC(=O)[N:11]=[N:12]C(=O)OCC", "DEAD", {11: "e"})],
             [mol(f"CCOC(=O)[N:11]([P+:10]{PH3})[N-:12]C(=O)OCC", "P⁺–N–N⁻ 중간체")],
             [(10, 11), ((11, 12), 12)], say="P가 N에 붙고 N=N 전자쌍 하나가 다른 N으로 간다",
             why="인은 3주기 원소라 양전하를 잘 견디고, 나중에 강한 P=O를 만들어 반응을 끌고 간다"),
        step("N⁻가 알코올의 H⁺를 가져감", "양성자 이동",
             [new(STER_O, "3β-hydroxy 스테로이드", {4: "h"}, turn=STEROID),
              mol(f"CCOC(=O)[N:11]([P+:10]{PH3})[N-:12]C(=O)OCC", "P⁺–N–N⁻ 중간체", {12: "nu"})],
             [mol(STER3.format(X="[O-:3]"), "alkoxide", {3: "nu"}),
              mol(f"CCOC(=O)[N:11]([P+:10]{PH3})[N:12]([H:4])C(=O)OCC", "P⁺–N–NH 중간체", {4: "h"})],
             [(12, 4), ((3, 4), 3)], say="DEAD 쪽 질소 음이온이 염기로 일한다",
             stereo="O–H만 끊겨 C3의 배열은 그대로다"),
        step("alkoxide가 인을 공격", "인에서의 치환",
             [mol(STER3.format(X="[O-:3]"), "alkoxide", {3: "nu"}),
              mol(f"CCOC(=O)[N:11]([P+:10]{PH3})[N:12]([H:4])C(=O)OCC", "P⁺–N–NH 중간체", {10: "e", 11: "lg"})],
             [mol(STER_ALK, "alkoxytriphenylphosphonium 염"),
              mol("CCOC(=O)[N-:11][N:12]([H:4])C(=O)OCC", "질소 음이온", {11: "lg"})],
             [(3, 10), ((10, 11), 11)], say="O–P 결합이 생기고 P–N이 끊긴다",
             stereo="아직 C–O는 그대로라 C3의 배열도 그대로다",
             why="이 한 걸음으로 떠날 줄 모르던 OH가 Ph₃P=O라는 아주 좋은 이탈기로 바뀐다"),
        step("아자이드가 뒤에서 공격", "SN2",
             [mol(STER_ALK, "alkoxytriphenylphosphonium 염", {2: "e"}),
              new("[N-:21]=[N+:22]=[N-:23]", "N₃⁻ (NaN₃)", {21: "nu"})],
             [mol(STER_AZ, "3α-azido 스테로이드"), mol(f"[O:3]=[P:10]{PH3}", "Ph₃P=O (떠나는 쪽)")],
             [(21, 2), ((2, 3), (3, 10))], say="아자이드가 이탈기 반대쪽에서 들어오고 C–O 전자쌍은 P=O가 된다",
             name="Mitsunobu 식 azido화", stereo="반전: (S)→(R) (3β-OH → 3α-N₃)",
             why="뒤에서만 공격할 수 있으므로 배열이 반드시 뒤집힌다. 3β-OH가 3α-N₃가 되는 것이 그 증거다")]),

    mech("T04-m11", "2-fluoropyridinium으로 알코올을 바로 azide로", "i) 2-fluoro-1-methylpyridinium p-tosylate, Et₃N  ii) LiN₃",
         reactions=["r31", "r32"], page="232",
         source="교재에 없음: 232쪽은 반응식만 싣는다. 방향족 고리에서의 치환은 부가-제거(SNAr)로 그렸고, "
                "Et₃N이 양성자를 받는 자리는 보탠 것이다. 짝음이온 tosylate는 구경만 하므로 그리지 않았다", steps=[
        step("알코올의 산소가 피리디늄 2번 탄소를 공격", "SNAr 부가",
             [mol("[H:4][O:3][CH2:2]c1ccccc1", "benzyl alcohol", {3: "nu"}),
              new("[CH3:20][N+:21]1=[C:22]([F:23])[CH:24]=[CH:25][CH:26]=[CH:27]1",
                  "2-fluoro-1-methylpyridinium", {22: "e"})],
             [mol("[CH3:20][N:21]1[C:22]([F:23])([O+:3]([H:4])[CH2:2]c3ccccc3)[CH:24]=[CH:25][CH:26]=[CH:27]1",
                  "부가 중간체")],
             [(3, 22), ((21, 22), 21)], say="산소가 2번 탄소에 붙고 C=N⁺ 전자쌍은 질소로 간다",
             why="질소의 양전하가 고리를 전자가 모자라게 만들어, 보통 방향족 고리와 달리 친핵체를 받아들인다"),
        step("Et₃N이 O⁺–H를 떼어 냄", "양성자 이동",
             [mol("[CH3:20][N:21]1[C:22]([F:23])([O+:3]([H:4])[CH2:2]c3ccccc3)[CH:24]=[CH:25][CH:26]=[CH:27]1",
                  "부가 중간체", {4: "h"}),
              new("CC[N:30](CC)CC", "Et₃N (염기)", {30: "nu"})],
             [mol("[CH3:20][N:21]1[C:22]([F:23])([O:3][CH2:2]c3ccccc3)[CH:24]=[CH:25][CH:26]=[CH:27]1", "중성 부가 중간체"),
              mol("CC[N+:30]([H:4])(CC)CC", "Et₃NH⁺", {4: "h"})],
             [(30, 4), ((3, 4), 3)], say="양전하를 띤 산소에서 H⁺가 떨어진다",
             pka="Et₃NH⁺ 10.7. 양전하를 띤 O의 H는 이보다 훨씬 센 산이라 넘어간다"),
        step("F⁻가 떠나며 방향족성이 되살아남", "SNAr 제거",
             [mol("[CH3:20][N:21]1[C:22]([F:23])([O:3][CH2:2]c3ccccc3)[CH:24]=[CH:25][CH:26]=[CH:27]1",
                  "중성 부가 중간체", {23: "lg"})],
             [mol("[CH3:20][N+:21]1=[C:22]([O:3][CH2:2]c3ccccc3)[CH:24]=[CH:25][CH:26]=[CH:27]1",
                  "2-alkoxypyridinium"), mol("[F-:23]", "F⁻", {23: "lg"})],
             [(21, (21, 22)), ((22, 23), 23)], say="질소가 전자쌍을 밀어 C=N⁺를 되살리고 F⁻가 떠난다",
             why="방향족성을 되찾는 것이 미는 힘이다. 이제 알코올의 산소는 좋은 이탈기에 붙어 있다"),
        step("아자이드가 벤질 탄소를 공격", "SN2",
             [mol("[CH3:20][N+:21]1=[C:22]([O:3][CH2:2]c3ccccc3)[CH:24]=[CH:25][CH:26]=[CH:27]1",
                  "2-alkoxypyridinium", {2: "e"}, turn=(2, 3)),
              new("[N-:31]=[N+:32]=[N-:33]", "N₃⁻ (LiN₃)", {31: "nu"})],
             [mol("[CH2:2]([N:31]=[N+:32]=[N-:33])c1ccccc1", "benzyl azide"),
              mol("[CH3:20][N:21]1[C:22](=[O:3])[CH:24]=[CH:25][CH:26]=[CH:27]1", "N-methyl-2-pyridone", {3: "lg"})],
             [(31, 2), ((2, 3), (3, 22)), ((21, 22), 21)], say="아자이드가 들어오고 C–O 전자쌍은 C=O가 되어 pyridone이 떨어진다",
             why="떠나는 쪽이 중성 N-methyl-2-pyridone이라 아주 좋은 이탈기다. OH를 한 번에 좋은 이탈기로 "
                 "바꿔 주므로 알코올에서 바로 아자이드를 얻을 수 있다")]),

    mech("T04-m12", "락탐과 CH₃I (센 염기를 쓸 때)", "i) NaH  ii) CH₃I", cond="benzene",
         reactions=["r35", "r36"], page="232",
         source="교재에 없음: 232쪽은 반응식만 싣는다. 음이온을 N에 음전하로 그린 것은 책 그림을 따랐다", steps=[
        step("NaH가 락탐의 N–H를 떼어 냄", "양성자 이동",
             [mol("[O:1]=[C:2]1[N:3]([H:4])CCCCC1", "ε-caprolactam", {4: "h"}),
              new("[H-:5].[Na+:6]", "NaH (센 염기)", {5: "nu"})],
             [mol("[O:1]=[C:2]1[N-:3]CCCCC1", "아마이드 음이온", {3: "nu"}),
              mol("[H:5][H:4]", "H₂ (기체)", {4: "h"}), mol("[Na+:6]", "Na⁺")],
             [(5, 4), ((3, 4), 3)], say="H⁻가 H⁺를 잡아 H₂가 되고 질소에 음전하가 남는다",
             pka="이차 아마이드 약 17 · H₂ 약 35. imide(8.3)만큼 세지는 않아 NaH 같은 센 염기가 필요하다",
             why="생긴 H₂가 기체로 빠져나가 되돌아오지 못한다"),
        step("아마이드 음이온의 질소가 CH₃I를 공격", "SN2",
             [mol("[O:1]=[C:2]1[N-:3]CCCCC1", "아마이드 음이온", {3: "nu"}),
              new("[CH3:11][I:12]", "CH₃I", {11: "e", 12: "lg"}, turn=(11, 12))],
             [mol("[O:1]=[C:2]1[N:3]([CH3:11])CCCCC1", "N-methyl 락탐"), mol("[I-:12]", "I⁻", {12: "lg"})],
             [(3, 11), ((11, 12), 12)], say="질소 쪽에서 반응해 N-알킬 락탐이 된다",
             why="음전하는 N과 O에 퍼져 있어 두 자리 모두 공격할 수 있다. 부드러운 친전자체인 CH₃I는 "
                 "부드러운 쪽인 질소와 만난다(HSAB)")]),

    mech("T04-m13", "같은 락탐과 Et₃O⁺ (염기 없이)", "Et₃O⁺BF₄⁻", reactions=["r37"], page="233",
         source="교재에 없음: 233쪽은 반응식만 싣는다. 산소가 공격하는 것과 질소가 전자쌍을 미는 것을 한 단계로 "
                "묶어 그렸다. 중화에 쓰는 염기는 책에 없어 HO⁻로 적었다",
         also="양이온을 O⁺=C 쪽 공명 구조로 그린 그림", steps=[
        step("락탐의 산소가 Et₃O⁺의 에틸을 가져옴", "SN2 (O-알킬화)",
             [mol("[O:1]=[C:2]1[N:3]([H:4])CCCCC1", "ε-caprolactam", {1: "nu"}),
              new("[CH3:11][CH2:12][O+:13]([CH2:14][CH3:15])[CH2:16][CH3:17]", "Et₃O⁺ (센 알킬화제)",
                  {12: "e", 13: "lg"}, turn=(12, 13))],
             [mol("[CH3:11][CH2:12][O:1][C:2]1=[N+:3]([H:4])CCCCC1", "O-에틸 이미늄 양이온"),
              mol("[CH3:15][CH2:14][O:13][CH2:16][CH3:17]", "Et₂O", {13: "lg"})],
             [(1, 12), ((12, 13), 13), (3, (3, 2)), ((1, 2), 1)],
             say="산소가 에틸을 가져오고, 질소가 전자쌍을 밀어 C=N⁺가 된다",
             why="Et₃O⁺는 CH₃I보다 훨씬 센(딱딱한) 알킬화제라, 음전하가 더 많이 모여 있는 산소 쪽에서 반응한다. "
                 "여기서는 염기를 쓰지 않아 N–H가 그대로 있다"),
        step("염을 중화하면 iminoester가 됨", "양성자 이동",
             [mol("[CH3:11][CH2:12][O:1][C:2]1=[N+:3]([H:4])CCCCC1", "O-에틸 이미늄 양이온", {4: "h"}),
              new("[O-:20][H:21]", "HO⁻ (중화)", {20: "nu"})],
             [mol("[CH3:11][CH2:12][O:1][C:2]1=[N:3]CCCCC1", "iminoester"),
              mol("[H:4][O:20][H:21]", "H₂O", {4: "h"})],
             [(20, 4), ((3, 4), 3)], say="N⁺–H에서 H⁺가 떨어져 중성 iminoester가 남는다",
             pka="양전하를 띤 이미늄의 N–H는 센 산이라 쉽게 떨어진다",
             why="N-알킬화 생성물(아마이드)과 달리 C=N과 C–O가 남아, 탄소 하나에 산소와 질소가 함께 붙은 꼴이 된다")]),
]

# ── 문항 재료 ── 확인할_것 24-30은 묻지 않거나 좁혀 묻는다: 아민의 염기성 차례(24), 설폰아마이드 시약 이름(25),
# 이미늄의 짝이온(26), 스테로이드의 이중결합(27, 반전만 묻는다), 당의 이탈기 종류(28), DEAD 대체 조합(29),
# Zn 벗기기에서 끊기는 결합(30, 하는 일만 묻는다). 책에 없는 기질·까닭은 page 에 적는다
RX = {r["id"]: r for r in reactions}


def S(smi):
    return f"[[smi:{smi}]]"


def pics(*w):
    return [(S(s), why) for s, why in w]


def eq(start, above, below="", ask="주로 생기는 것은?", product="?"):
    return f"{ask}\n[[rxn:{start}>>{product}|{above}" + (f"|{below}]]" if below else "]]")


def made(rid, above="", below=None):
    """반응 rid 의 생성물을 묻는 반응식."""
    r = RX[rid]
    return eq(r["start"], above or r["reagent"], r["cond"] if below is None else below)


NOTB = "교재에 없음"
WHYNOT = "교재 {}쪽. 까닭은 교재에 없음"
SUB = "교재 {}쪽. 기질은 교재에 없음"

TS9 = "S(=O)(=O)c9ccc(C)cc9"
PPH3 = "c1ccc(P(c2ccccc2)c2ccccc2)cc1"
OPPH3 = "O=P(c1ccccc1)(c1ccccc1)c1ccccc1"
DEAD = "CCOC(=O)N=NC(=O)OCC"

concepts = [
    concept("c1", "아민을 알킬화하면 생성물도 출발물과 같은 친핵체라 반응이 한 번에서 멈추지 않는다",
            "아민을 알킬화하면 생성물은 친핵성을 잃으므로 반응이 한 번에서 멈춘다",
            "R-NH-R′의 질소에도 고립전자쌍이 그대로 있다. 남은 알킬화제는 출발물과 생성물을 가리지 않고 공격한다", "227"),
    concept("c2", "Gabriel 방법에서는 알킬화된 질소가 다시 imide가 되어 두 번째 알킬화가 일어나지 않는다",
            "Gabriel 방법에서는 알킬화된 N-알킬프탈이미드의 질소가 남은 할로젠화물을 한 번 더 공격한다",
            "카보닐 둘이 질소의 고립전자쌍을 끌어당겨 친핵성을 없앤다. 그래서 1차 아민만 얻는다", "227"),
    concept("c3", "Phthalimide의 N–H는 카보닐 둘 사이에 있어 KOH 정도의 염기로도 떨어진다",
            "Phthalimide의 N–H는 산도가 작아 NaH 같은 센 염기라야 떨어진다",
            "전자를 끄는 기가 둘이면 짝염기의 음전하를 나누어 받는다. NaH가 필요한 쪽은 2차 아마이드다", "227-232"),
    concept("c4", "질소 옆에 카보닐이나 설포닐을 붙이면 친핵성은 줄고 N–H의 산도는 커진다",
            "질소 옆에 카보닐이나 설포닐을 붙이면 친핵성과 N–H의 산도가 함께 줄어든다",
            "같은 전자 끌기가 고립전자쌍은 붙잡고 짝염기의 음전하는 나누어 받는다. 그래서 두 성질이 반대로 움직인다", "227"),
    concept("c5", "하이드라진으로 프탈이미드를 벗길 때는 카보닐 탄소가 공격받으므로 입체중심의 배열이 그대로 남는다",
            "하이드라진으로 프탈이미드를 벗길 때는 입체중심의 C–N이 끊기므로 배열이 뒤집힌다",
            "끊기는 것은 카보닐의 C–N이다. 알킬기가 붙은 탄소는 건드리지 않는다", "228"),
    concept("c6", "Mitsunobu 조건으로 알코올 자리에 질소를 붙이면 그 탄소의 배열이 반전된다",
            "Mitsunobu 조건으로 알코올 자리에 질소를 붙이면 그 탄소의 배열이 유지된다",
            "산소가 인에 붙어 떠나고 질소 친핵체가 뒤에서 들어온다. SN2이므로 한 번 뒤집힌다", "228"),
    concept("c7", "Delepine 반응은 활성화된 브로민화물이나 아이오딘화물에만 쓸 수 있다",
            "Delepine 반응은 활성화되지 않은 1차 염화물에도 널리 쓸 수 있다",
            "육고리 아민은 질소가 서로 막고 있어 친핵성이 약하다. 교재는 allyl·benzyl·phenacyl 브로민화물과 아이오딘화물을 든다", "228"),
    concept("c8", "설폰아마이드의 N–H는 산도가 커서 acetone 속 K₂CO₃로도 음이온이 된다",
            "설폰아마이드의 N–H는 산도가 작아 acetone 속에서도 NaH를 써야 음이온이 된다",
            "SO₂가 전자를 강하게 끌어 짝염기를 안정하게 만든다. 약염기로 충분한 것이 이 방법의 편한 점이다", "229"),
    concept("c9", "가리개를 씌우는 2차 아민 합성은 질소에 붙일 자리를 하나만 남겨 알킬화를 한 번으로 끝낸다",
            "가리개를 씌우는 2차 아민 합성은 질소에 자리를 둘 남기므로 알킬화가 두 번 일어난다",
            "설폰아마이드·아마이드·이민 모두 질소의 한 자리를 미리 채운다. 알킬화 뒤에는 뗄 N–H가 없다", "229"),
    concept("c10", "알킬 아자이드의 질소는 더 알킬화되지 않으므로 환원하면 1차 아민만 나온다",
            "알킬 아자이드의 질소는 다시 알킬화되므로 환원하면 2차 아민이 섞여 나온다",
            "아자이드의 질소에는 쓸 수 있는 고립전자쌍이 없다. 질소를 나중에 푸는 것이 azide 방법의 뼈대다", "231"),
    concept("c11", "2-Alkoxypyridinium에서 떠나는 N-methyl-2-pyridone은 방향족성을 되찾으므로 좋은 이탈기다",
            "2-Alkoxypyridinium에서 떠나는 N-methyl-2-pyridone은 방향족성을 잃으므로 나쁜 이탈기다",
            "떠난 뒤가 안정할수록 좋은 이탈기다. 알코올의 OH를 이렇게 바꾸어 치환할 수 있게 만든다", WHYNOT.format(232)),
    concept("c12", "락탐 음이온은 CH₃I와는 질소 쪽에서, Et₃O⁺와는 산소 쪽에서 반응한다",
            "락탐 음이온은 CH₃I와는 산소 쪽에서, Et₃O⁺와는 질소 쪽에서 반응한다",
            "음전하는 질소와 산소에 퍼져 있다. 알킬화 능력이 더 큰 시약이면 산소 쪽에서 반응한다", "232-233"),
    concept("c13", "알킬화될 자리가 하나뿐이면 중성 아민을 그대로 알킬화해도 된다",
            "중성 아민을 알킬화하면 자리가 하나뿐이어도 반드시 사차 암모늄염까지 간다",
            "남은 N–H가 하나뿐이면 붙을 데가 한 군데다. 생성물이 삼차 아민이라 그 뒤는 느리다(hydroxyzine 80%)", "227"),
]

facts = [
    # ── ① 변환 ──
    fact("a01", "①", made("r04"), S("O(CCO)CCN1CCN(C(c2ccccc2)c2ccc(Cl)cc2)CC1"), pics(
        ("O(CCCl)CCN1CCN(C(c2ccccc2)c2ccc(Cl)cc2)CC1", "이탈기인 Cl이 아니라 OH 쪽 탄소가 공격받는다고 봄"),
        ("C(OCCO)COc1ccc(C(c2ccccc2)N2CCNCC2)cc1", "고리에 붙은 Cl이 치환된다고 봄"),
        ("O(CCO)CC[N+]1(CCN(C(c2ccc(cc2)Cl)c2ccccc2)CC1)CCOCCO", "질소 둘이 모두 알킬화된다고 봄"),
        ("CC[N+](CC)(CC)CCOCCO", "염기로 넣은 Et₃N이 알킬화된다고 봄")),
        "피페라진에서 N–H로 남은 질소만 알킬화되어 hydroxyzine이 된다. 고리에 붙은 Cl은 치환되지 않는다", "227", "r04", "c13"),
    fact("a02", "①", eq("CCOC(=O)C(Br)C(=O)OCC", "potassium phthalimide", RX["r06"]["cond"]), S(RX["r06"]["product"]), pics(
        ("CCOC(=O)C(OC1=NC(=O)c2ccccc21)C(=O)OCC", "음전하가 퍼진 산소 쪽에서 반응한다고 봄"),
        ("CCOC(=O)C(Br)C(=O)N1C(=O)c2ccccc2C1=O", "질소가 에스터의 카보닐 탄소를 공격한다고 봄"),
        ("O=C1N(Br)C(=O)c2ccccc21", "질소가 탄소가 아니라 브로민을 공격한다고 봄"),
        ("CCOC(=O)C(N)C(=O)OCC", "이 단계에서 바로 1차 아민이 나온다고 봄")),
        "Imide 음이온의 질소가 브로민이 붙은 탄소를 공격한다. 생성물은 N-알킬프탈이미드다", "227", "r06", "c2"),
    fact("a03", "①", made("r07"), S(RX["r07"]["product"]), pics(
        ("CCCCCC[C@H](C)N1C(=O)c2ccccc2C1=O", "배열이 유지된다고 봄"),
        ("CCCCCC[C@H](C)OC(=O)c1ccccc1C(N)=O", "알코올이 카보닐 탄소를 공격해 에스터가 된다고 봄"),
        ("CC=CCCCCC", "DEAD를 제거 시약으로 봄"),
        ("CCCCCC[C@@H](C)N", "한 단계에서 1차 아민까지 나온다고 봄")),
        "Mitsunobu 조건에서 imide 음이온이 알코올이던 탄소를 뒤에서 공격한다. (S)-octan-2-ol에서 (R)-N-알킬프탈이미드가 79%로 나온다",
        "228", "r07", "c6"),
    fact("a04", "①", made("r08"), S(RX["r08"]["product"]), pics(
        ("CCCCCC[C@H](C)N", "벗기는 단계에서 배열이 뒤집힌다고 봄"),
        ("CCCCCC[C@@H](C)NC(=O)c1ccccc1C(=O)NN", "고리가 열린 데서 멈춘다고 봄"),
        ("CCCCCC[C@@H](C)O", "알킬기의 C–N이 끊겨 알코올로 돌아간다고 봄"),
        ("CCCCCC[C@@H](C)NN", "하이드라진이 알킬기 쪽으로 옮겨 온다고 봄")),
        "하이드라진이 카보닐 탄소를 공격해 고리가 열렸다 닫히면서 1차 아민이 풀려난다. 배열은 (R) 그대로다", "228", "r08", "c5"),
    fact("a05", "①", made("r10"), S(RX["r10"]["product"]), pics(
        ("NC(C(=O)O)C(=O)O", "에스터까지 함께 가수분해된다고 봄"),
        ("c1cccc2c(=O)[nH][nH]c(=O)c21", "떨어져 나오는 쪽을 생성물로 봄"),
        ("CCOC(=O)CN", "에스터 하나가 떨어져 나간다고 봄"),
        ("CCOC(=O)C(O)C(=O)OCC", "질소 자리가 OH로 바뀐다고 봄")),
        "가수분해로 1차 아민과 phthalhydrazide가 갈라진다. 말론산 에스터 두 개는 그대로 남는다", "228", "r10"),
    fact("a06", "①", made("r11"), S(RX["r11"]["product"]), pics(
        ("NCCC(=O)O", "가수분해까지 한 단계로 일어난다고 봄"),
        ("O=C1CCO1", "제 분자의 카복실레이트가 공격해 락톤이 된다고 봄"),
        ("O=C(O)CCO", "NaHCO₃가 Br을 OH로 바꾼다고 봄"),
        ("C=CC(=O)O", "염기가 HBr을 떼는 제거로 봄")),
        "육고리 아민의 질소 하나가 탄소를 공격해 사차 암모늄염이 된다. NaHCO₃는 생기는 산을 받는다", "228", "r11", "c7"),
    fact("a07", "①", made("r12"), S("NCCC(=O)O"), pics(
        ("NCCC(=O)OCC", "용매인 EtOH가 에스터를 만든다고 봄"),
        ("O=C(O)CCO", "질소 자리가 가수분해로 OH가 된다고 봄"),
        ("O=CNCCC(=O)O", "고리에서 나온 폼알데하이드가 질소에 남는다고 봄"),
        ("O=C(O)CC[N+](C)(C)C", "고리가 메틸기 셋으로 바뀐다고 봄")),
        "사차 암모늄염을 산으로 가수분해하면 알킬기에 붙어 있던 질소 하나만 아민으로 남는다. β-alanine이 85%로 나온다",
        "228", "r12", "c7"),
    fact("a08", "①", made("r14"), S(RX["r14"]["product"]), pics(
        ("CCCCNS(=O)(=O)C(C)C(=O)Cc1ccccc1", "설폰아마이드가 아니라 케톤의 α 자리가 알킬화된다고 봄"),
        ("CCCCN=S(=O)(OC)CC(=O)Cc1ccccc1", "설포닐의 산소가 알킬화된다고 봄"),
        ("CCCC[N+](C)(C)S(=O)(=O)CC(=O)Cc1ccccc1", "질소가 한 번 더 알킬화된다고 봄"),
        ("CCCCNC", "이 단계에서 가리개가 함께 벗겨진다고 봄")),
        "약염기가 산도가 커진 N–H를 떼고, 생긴 음이온이 CH₃I를 공격한다. 78%로 한 번만 알킬화된다", "229", "r14", "c8"),
    fact("a09", "①", made("r15"), S("CCCCNC"), pics(
        ("CCCCN", "끊기는 자리를 N–CH₃로 봄"),
        ("CCCCN(C)S(=O)(=O)C", "설포닐의 곁사슬만 잘려 나간다고 봄"),
        ("CCCCN(C)S(=O)(=O)CC(O)Cc1ccccc1", "Zn이 케톤만 환원한다고 봄"),
        ("O=S(=O)(O)CC(=O)Cc1ccccc1", "떨어져 나오는 쪽을 생성물로 봄")),
        "Zn과 초산이 가리개를 벗겨 2차 아민만 남긴다. 알킬기 둘은 그대로 질소에 남는다", "229", "r15", "c9"),
    fact("a10", "①", made("r16"), S(RX["r16"]["product"]), pics(
        ("Nc1ccc(C(=O)C(F)(F)F)cc1", "벤젠 고리가 아실화된다고 봄"),
        ("O=C(N(C(=O)C(F)(F)F)c1ccccc1)C(F)(F)F", "질소가 두 번 아실화된다고 봄"),
        ("CC(=O)Nc1ccccc1", "CF₃가 아니라 CH₃가 붙는다고 봄"),
        ("CC[N+](CC)(CC)C(=O)C(F)(F)F", "염기로 넣은 Et₃N이 아실화된다고 봄")),
        "아닐린의 질소가 무수물의 카보닐을 공격해 아마이드가 된다. 97%로 한 번만 아실화된다", "229", "r16", "c4"),
    fact("a11", "①", made("r17"), S(RX["r17"]["product"]), pics(
        ("Cc1ccc(NC(=O)C(F)(F)F)cc1", "벤젠 고리가 메틸화된다고 봄"),
        ("COC(=Nc1ccccc1)C(F)(F)F", "아마이드의 산소가 메틸화된다고 봄"),
        ("CNc1ccccc1", "이 단계에서 가리개가 함께 벗겨진다고 봄"),
        ("C[N+](C)(C(=O)C(F)(F)F)c1ccccc1", "질소가 두 번 메틸화된다고 봄")),
        "아마이드 음이온의 질소가 CH₃I를 공격한다. 94%로 한 번만 알킬화된다", "229", "r17", "c9"),
    fact("a12", "①", made("r18"), S(RX["r18"]["product"]), pics(
        ("Nc1ccccc1", "N–CH₃까지 함께 끊긴다고 봄"),
        ("CN(CC(F)(F)F)c1ccccc1", "카보닐이 CH₂로 환원되어 알킬기가 남는다고 봄"),
        ("OCC(F)(F)F", "떨어져 나오는 쪽을 생성물로 봄"),
        ("CNC1CCCCC1", "벤젠 고리까지 환원된다고 봄")),
        "환원으로 가리개가 떨어져 90%에서 N-methylaniline이 나온다. 질소에는 메틸 하나만 남는다", "229", "r18", "c9"),
    fact("a13", "①", made("r21"), S("CCCCNC"), pics(
        ("CCCCN", "붙여 둔 메틸기가 떨어진다고 봄"),
        ("CCCCN=Cc1ccccc1", "가수분해가 일어나지 않는다고 봄"),
        ("CCCCN(C)Cc1ccccc1", "C=N이 환원되어 벤질기가 남는다고 봄"),
        ("O=Cc1ccccc1", "떨어져 나오는 쪽을 생성물로 봄")),
        "물이 C=N 탄소를 공격해 benzaldehyde가 떨어져 나가고 2차 아민이 45-53%로 남는다", "229", "r21", "c9"),
    fact("a14", "①", "메탄올과 암모니아를 Al₂O₃ 위에서 400 ℃로 가열하면 주로 생기는 것은?", "CH₃NH₂", [
        ("CH₃OCH₃", "암모니아 없이 탈수만 일어난다고 봄"),
        ("HCHO", "Al₂O₃를 산화 촉매로 봄"),
        ("HCONH₂", "탈수소까지 일어나 폼아마이드가 된다고 봄"),
        ("(CH₃)₂NH", "거듭 알킬화된 것이 주된 생성물이라고 봄")],
        "Lewis 산 위에서 센 조건을 주면 이탈능력이 거의 없는 OH도 떠난다. methylamine의 공업적 제법이다", "230", "r22"),
    fact("a15", "①", made("r23"), S("NCCO"), pics(
        ("OCCO", "암모니아가 아니라 물이 고리를 연다고 봄"),
        ("NCCN", "암모니아가 양쪽 탄소를 모두 공격한다고 봄"),
        ("C1CN1", "산소 자리를 질소가 차지한다고 봄"),
        ("CC(N)=O", "고리가 열리지 않고 아마이드가 된다고 봄")),
        "무리가 걸린 3원 고리라 이탈기가 좋지 않아도 열린다. 생성물은 ethanolamine이다", "230", "r23"),
    fact("a16", "①", made("r24", "ethylene oxide"), S(RX["r24"]["product"]), pics(
        ("OCCN(CCO)CCO", "세 번째까지 붙은 것이 주된 생성물이라고 봄"),
        ("OCCOCCO", "아민이 아니라 OH가 고리를 연다고 봄"),
        ("C1COCCN1", "분자 안에서 고리가 닫힌다고 봄"),
        ("NCCOCCO", "질소가 아니라 산소 쪽이 이어진다고 봄")),
        "생긴 아미노 알코올의 질소가 다시 epoxide를 연다. 아민 알킬화의 거듭되는 성질이 여기서도 나타난다", "230", "r24", "c1"),
    fact("a17", "①", made("r25"), S(RX["r25"]["product"]), pics(
        ("NC(=O)CCO", "카보닐 탄소가 공격받는다고 봄"),
        ("O=C(O)CCO", "암모니아가 아니라 물이 고리를 연다고 봄"),
        ("O=C1CCN1", "산소 자리를 질소가 차지한다고 봄"),
        ("[NH3+]CC(=O)[O-]", "고리의 탄소를 하나 적게 셈")),
        "무리가 걸린 4원 고리에서 질소가 산소에 붙은 탄소를 공격해 알킬–산소 결합이 끊긴다. β-alanine 쯔비터 이온이 된다",
        "230", "r25"),
    fact("a18", "①", made("r28"), S(RX["r28"]["product"]), pics(
        ("COC1OC(CO)C2OC(C)(C)OC12", "이탈기가 가수분해되어 알코올이 된다고 봄"),
        ("[N-]=[N+]=NC1OC(CO" + TS9 + ")C2OC(C)(C)OC12", "아세탈의 OCH₃ 자리가 치환된다고 봄"),
        ("COC1OC(CN)C2OC(C)(C)OC12", "아자이드 대신 아민이 바로 붙는다고 봄"),
        ("COC1OC(CN=[N+]=[N-])C(O)C1O", "아세토나이드까지 벗겨진다고 봄")),
        "1차 탄소의 이탈기만 N₃로 바뀐다. 아세탈과 아세토나이드는 건드리지 않는다", "231", "r28", "c10"),
    fact("a19", "①", made("r30"), S(RX["r30"]["product"]), pics(
        ("CCOC(=O)CN", "아자이드가 이 단계에서 아민이 된다고 봄"),
        ("CCOC(=O)CO", "가수분해로 OH가 된다고 봄"),
        ("N#CCC(=O)OCC", "아자이드 이온을 시아노 이온으로 봄"),
        ("CCOC(=O)CN=C(N(C)C)N(C)C", "구아니딘의 질소가 알킬기를 받는다고 봄")),
        "반응성이 큰 α-halo 에스터에 낮은 비점 용매에서 쓸 수 있는 아자이드 시약이다. 89%로 알킬 아자이드가 된다",
        "231", "r30", "c10"),
    fact("a20", "①", made("r32"), S(RX["r32"]["product"]), pics(
        ("Cn1ccccc1=O", "떠나는 쪽을 생성물로 봄"),
        ("OCc1ccccc1", "알코올로 되돌아간다고 봄"),
        ("C[n+]1ccccc1N=[N+]=[N-]", "아자이드가 고리의 2번 탄소를 공격한다고 봄"),
        ("NCc1ccccc1", "아자이드가 이 단계에서 아민이 된다고 봄")),
        "N₃⁻가 벤질 탄소를 공격하고 N-methyl-2-pyridone이 떠난다. 알코올에서 두 단계로 아자이드를 얻은 셈이다",
        "232", "r32", "c11"),
    # ── ② 시약 ──
    fact("b01", "②", "Gabriel 방법에서 질소를 내놓는 시약의 구조는?", S("O=C1NC(=O)c2ccccc21"), pics(
        ("O=C1CCC(=O)N1", "방향족 고리가 없는 succinimide와 혼동함"),
        ("O=C1OC(=O)c2ccccc21", "질소 자리에 산소가 있는 산 무수물과 혼동함"),
        ("NC(=O)c1ccccc1", "카보닐이 하나뿐인 아마이드와 혼동함"),
        ("c1cccc2c(=O)[nH][nH]c(=O)c21", "벗길 때 떨어져 나오는 phthalhydrazide와 혼동함")),
        "벤젠 고리에 붙은 카보닐 둘 사이에 N–H가 있다. 이 자리가 산성이라 음이온 친핵체를 만들 수 있다", "227", "r05", "c3"),
    fact("b02", "②", "교재가 phthalimide의 N–H를 떼는 데 쓴 염기는?", "KOH", [
        ("NaH", "2차 아마이드만큼 센 염기가 있어야 한다고 봄"),
        ("Et₃N", "아민 염기로도 imide 음이온이 된다고 봄"),
        ("LiAlH₄", "염기가 아니라 환원제다"),
        ("PPh₃", "Mitsunobu 시약과 혼동함")],
        "카보닐 둘 사이의 N–H는 산도가 커서 수산화물로 충분히 떨어진다", "227", "r05", "c3"),
    fact("b03", "②", "N-알킬프탈이미드를 벗겨 1차 아민을 내놓는 시약의 구조는?", S("NN"), pics(
        ("N", "암모니아로도 벗겨진다고 봄"),
        ("ON", "hydroxylamine과 혼동함"),
        ("CNN", "메틸기가 붙은 methylhydrazine과 혼동함"),
        ("NC(N)=O", "요소와 혼동함")),
        "질소 둘이 이어진 hydrazine이다. 한 질소가 카보닐을 공격하고 다른 질소가 고리를 닫는다", "228", "r08", "c5"),
    fact("b04", "②", "Delepine 반응에서 질소를 내놓는 시약의 구조는?", S("C1N2CN3CN1CN(C2)C3"), pics(
        ("C1CNCCN1", "질소가 둘인 piperazine과 혼동함"),
        ("CCN(CC)CC", "고리가 아닌 3차 아민으로 봄"),
        ("c1ncncn1", "방향족 고리인 triazine으로 봄"),
        ("C1COCCN1", "산소가 든 morpholine과 혼동함")),
        "질소 넷이 든 새장 꼴의 hexamethylenetetramine이다. 질소 하나만 알킬화되고 나머지는 서로 막고 있다", "228", "r11", "c7"),
    fact("b05", "②", "Delepine 반응의 사차 암모늄염을 1차 아민으로 푸는 시약은?", "HCl, EtOH", [
        ("H₂NNH₂, 그다음 산", "Gabriel 방법의 벗기기와 혼동함"),
        ("Zn, CH₃CO₂H", "설폰아마이드 벗기기와 혼동함"),
        ("LiAlH₄", "아마이드 벗기기와 혼동함"),
        ("H₂, 촉매", "수소화로 C–N을 끊는다고 봄")],
        "산성 알코올에서 가수분해하면 고리가 조각나고 알킬기에 붙은 질소만 아민으로 남는다", "228", "r12", "c7"),
    fact("b06", "②", "Mitsunobu 조건에 쓰는 DEAD의 구조는?", S(DEAD), pics(
        ("CCOC(=O)NNC(=O)OCC", "반응이 끝난 뒤 환원된 꼴과 혼동함"),
        ("CCOC(=O)CC(=O)OCC", "질소 자리에 탄소가 있는 말론산 에스터와 혼동함"),
        ("NC(=O)N=NC(=O)N", "에스터가 아니라 아마이드로 봄"),
        ("CCOC(=O)OCC", "질소가 없는 carbonate와 혼동함")),
        "N=N 양쪽에 ethyl ester가 붙어 있다. 반응에서 PPh₃를 산화시키며 제 N=N은 환원된다", "228", "r07"),
    fact("b07", "②", "Mitsunobu 조건에서 알코올의 산소가 붙는 시약은?", S(PPH3), pics(
        (DEAD, "산소가 DEAD의 질소에 붙는다고 봄"),
        (OPPH3, "반응이 끝난 뒤 산화된 꼴과 혼동함"),
        ("N(c1ccccc1)(c1ccccc1)c1ccccc1", "인 자리에 질소가 있는 것으로 봄"),
        ("ClP(Cl)Cl", "인 시약이면 아무것이나 된다고 봄")),
        "산소가 인에 붙어 alkoxyphosphonium 염이 되고, 떠날 때 Ph₃P=O가 된다", "228", "r07", "c6"),
    fact("b08", "②", "Mitsunobu 조건에 phthalimide를 넣었을 때 알코올이던 탄소를 공격하는 것은?",
         S("O=C1[N-]C(=O)c2ccccc21"), pics(
        ("O=C1NC(=O)c2ccccc21", "중성 분자가 그대로 공격한다고 봄"),
        (PPH3, "인 시약이 탄소를 공격한다고 봄"),
        ("CCOC(=O)[N-]NC(=O)OCC", "DEAD에서 생긴 질소 음이온이 공격한다고 봄"),
        (OPPH3, "떠나는 쪽과 들어오는 쪽을 혼동함")),
        "DEAD가 만든 염기가 N–H를 떼고, 생긴 음이온이 친핵체로 일한다", "228", "r07", "c6"),
    fact("b09", "②", "설폰아마이드를 acetone 속에서 알킬화할 때 쓰는 염기는?", "K₂CO₃", [
        ("NaH", "센 염기가 있어야 한다고 봄"),
        ("n-BuLi", "아주 센 염기를 써야 한다고 봄"),
        ("Na 금속", "알코올처럼 금속으로 음이온을 만든다고 봄"),
        ("피리딘", "설폰아마이드를 만들 때 쓴 염기를 그대로 쓴다고 봄")],
        "SO₂가 전자를 끌어 N–H의 산도를 키웠으므로 약염기로도 음이온이 된다", "229", "r14", "c8"),
    fact("b10", "②", "설폰아마이드를 알킬화한 뒤 Zn과 CH₃CO₂H가 하는 일은?", "가리개를 떼어 2차 아민을 내놓는다", [
        ("질소에 알킬기를 하나 더 붙인다", "알킬화제로 봄"),
        ("N–H를 떼어 음이온을 만든다", "염기로 봄"),
        ("곁사슬의 케톤을 알코올로 바꾼다", "환원제라는 말만 보고 C=O를 환원한다고 봄"),
        ("질소에 카보닐을 붙여 조용하게 만든다", "가리개를 씌우는 단계와 혼동함")],
        "발생기 수소가 설포닐 쪽을 끊어 2차 아민이 75%로 남는다. 가수분해로 벗겨도 된다",
        "교재 229쪽. 끊기는 결합의 자리는 본문과 그림이 엇갈려 묻지 않음", "r15", "c9"),
    fact("b11", "②", "아닐린의 질소에 가리개를 씌우는 데 쓴 시약의 구조는?", S("O=C(OC(=O)C(F)(F)F)C(F)(F)F"), pics(
        ("OC(=O)C(F)(F)F", "무수물이 아니라 산 자체로 봄"),
        ("CC(=O)OC(C)=O", "CF₃가 없는 acetic anhydride와 혼동함"),
        ("O=C(Cl)C(F)(F)F", "산 염화물과 혼동함"),
        ("O=S(=O)(OS(=O)(=O)C(F)(F)F)C(F)(F)F", "설폰산 무수물과 혼동함")),
        "CF₃가 붙은 카보닐 둘이 산소 하나를 사이에 둔 무수물이다. 질소가 카보닐을 공격하면 아마이드가 된다", "229", "r16", "c4"),
    fact("b12", "②", "트라이플루오로아세트아마이드 가리개를 떼는 시약은?", "LiAlH₄", [
        ("Zn, CH₃CO₂H", "설폰아마이드 벗기기와 혼동함"),
        ("H₂NNH₂", "프탈이미드 벗기기와 혼동함"),
        ("H₂O, NaOH", "이민 쪽 가수분해와 혼동함"),
        ("NaH", "염기로 뗀다고 봄")],
        "교재의 이 예에서는 환원으로 가리개를 뗀다. 90%로 N-methylaniline이 나온다", "229", "r18", "c9"),
    fact("b13", "②", "1차 아민에 이민 가리개를 씌울 때 쓴 카보닐 화합물의 구조는?", S("O=Cc1ccccc1"), pics(
        ("CC(=O)c1ccccc1", "acetophenone과 혼동함"),
        ("CC(C)=O", "교재의 예를 케톤으로 기억함"),
        ("OC(=O)c1ccccc1", "benzoic acid로 봄"),
        ("OCc1ccccc1", "알코올로 봄")),
        "Benzaldehyde다. 질소와 C=N을 만들면 질소에 H가 남지 않는다", "229", "r19", "c9"),
    fact("b14", "②", "이미늄 염에서 2차 아민을 풀어내는 조건은?", "H₂O, NaOH", [
        ("NaBH₄", "환원해서 3차 아민으로 만든다고 봄"),
        ("PPh₃, DEAD", "Mitsunobu 조건과 혼동함"),
        ("NaN₃", "아자이드로 푼다고 봄"),
        ("H₂, 촉매", "수소화로 벗긴다고 봄")],
        "물이 C=N 탄소를 공격해 benzaldehyde가 떨어져 나간다", "229", "r21", "c9"),
    fact("b15", "②", "Azide 이온의 구조는?", S("[N-]=[N+]=[N-]"), pics(
        ("N#N", "질소 분자와 혼동함"),
        ("NN", "hydrazine과 혼동함"),
        ("[O-]N=O", "아질산 이온과 혼동함"),
        ("[C-]#N", "시아노 이온과 혼동함")),
        "질소 셋이 한 줄로 이어진 음이온이다. 작고 센 친핵체로 표 4.2의 n 값이 4.00이다", "231", "r26", "c10"),
    fact("b16", "②", "Tetramethylguanidinium azide를 NaN₃ 대신 쓰는 까닭은?", "낮은 비점 용매에 녹기 때문", [
        ("아자이드 이온을 내놓지 않아서", "이름만 보고 아자이드가 없다고 봄"),
        ("환원까지 한 번에 되어서", "환원 단계가 필요 없다고 봄"),
        ("입체가 유지되어서", "치환인데도 배열이 그대로라고 봄"),
        ("물에서만 반응해서", "수용액이 꼭 필요하다고 봄")],
        "만들기 쉽고 안정하며 CHCl₃ 같은 용매에 녹는다. 반응성이 큰 할로젠화물에 쓴다", "231", "r29", "c10"),
    fact("b17", "②", "2-Fluoro-1-methylpyridinium p-tosylate가 알코올에 하는 일은?", "떠날 수 있는 꼴로 바꾼다", [
        ("산화해 카보닐로 만든다", "산화제로 봄"),
        ("H⁺를 떼어 음이온으로 만든다", "염기로 봄"),
        ("아자이드로 바로 바꾼다", "질소를 내놓는 시약으로 봄"),
        ("보호해 반응하지 않게 한다", "보호기 시약으로 봄")],
        "알코올의 산소가 고리의 2번 탄소를 치환해 2-alkoxypyridinium이 된다. 그다음 N₃⁻가 들어온다", "232", "r31", "c11"),
    fact("b18", "②", "락탐의 산소 쪽을 알킬화해 iminoester를 주는 시약은?", "Et₃O⁺BF₄⁻", [
        ("CH₃I", "부드러운 시약도 산소를 친다고 봄"),
        ("NaH", "염기를 알킬화제로 봄"),
        ("CH₂N₂", "카복실산 메틸화 시약과 혼동함"),
        ("PhCH₂Br", "벤질 할로젠화물이면 산소 쪽이라고 봄")],
        "알킬화 능력이 더 큰 시약이면 음전하가 더 모인 산소 쪽에서 반응한다. dimethyl sulfate도 같은 결과다",
        "232-233", "r37", "c12"),
    fact("b19", "②", "2차 아마이드인 락탐의 N–H를 떼는 데 쓴 시약은?", "NaH", [
        ("K₂CO₃", "설폰아마이드만큼 산도가 크다고 봄"),
        ("KOH", "imide와 같은 염기로 된다고 봄"),
        ("Et₃N", "아민 염기로 충분하다고 봄"),
        ("NaN₃", "아자이드를 염기로 봄")],
        "2차 아마이드의 N–H는 imide만큼 산성이 아니다. 생긴 H₂가 빠져나가 되돌아오지 않는다", "232", "r35", "c3"),
    fact("b20", "②", "교재가 Gabriel 알킬화에 쓴 할로젠화물의 구조는?", S("CCOC(=O)C(Br)C(=O)OCC"), pics(
        ("CCOC(=O)CC(=O)OCC", "브로민이 없는 말론산 에스터와 혼동함"),
        ("CCOC(=O)CBr", "에스터가 하나뿐인 것으로 봄"),
        ("CCOC(=O)C(C)Br", "에스터 하나에 메틸이 붙은 것으로 봄"),
        ("Brc1ccccc1", "치환되지 않는 아릴 브로민화물로 봄")),
        "에스터 둘 사이의 탄소에 브로민이 붙어 있어 친핵체가 공격하기 쉽다", "227", "r06", "c2"),
    # ── ③ 조건 ──
    fact("c01", "③", "교재의 Gabriel 알킬화(imide 음이온 + 브로모말론산 에스터)가 진행되는 온도는?", "110-140 ℃", [
        ("−78 ℃", "낮은 온도가 필요하다고 봄"),
        ("0 ℃", "얼음물에서 하는 반응으로 봄"),
        ("실온", "가열이 필요 없다고 봄"),
        ("250 ℃ 이상", "고온 기상 반응으로 봄")],
        "가열해야 치환이 충분히 빨라진다. 67-71%로 N-알킬프탈이미드가 나온다", "227", "r06"),
    fact("c02", "③", "설폰아마이드를 CH₃I로 알킬화할 때 교재가 쓴 용매와 염기는?", "acetone, K₂CO₃", [
        ("DMSO, NaH", "센 염기가 있어야 한다고 봄"),
        ("물, NaOH", "수용액에서 한다고 봄"),
        ("THF, n-BuLi", "아주 센 염기를 써야 한다고 봄"),
        ("benzene, NaH", "락탐을 알킬화하는 조건과 혼동함")],
        "산도가 커진 N–H라 약염기로 충분하고, CH₃I가 잘 섞이는 용매를 쓴다", "229", "r14", "c8"),
    fact("c03", "③", "아닐린을 (CF₃CO)₂O와 Et₃N으로 아실화할 때의 용매와 온도는?", "CH₂Cl₂, −78 ℃", [
        ("물, 100 ℃", "수용액에서 끓인다고 봄"),
        ("toluene, 환류", "높은 온도가 필요하다고 봄"),
        ("DMF, 150 ℃", "극성 비양성자성 용매에서 가열한다고 봄"),
        ("EtOH, 실온", "알코올 용매를 써도 된다고 봄")],
        "무수물이 아주 반응성이 커서 낮은 온도에서 97%로 끝난다. 알코올 용매는 무수물과 반응한다(교재에 없음)",
        "229", "r16"),
    fact("c04", "③", "Hydroxyzine을 만들 때 Et₃N을 함께 넣는 까닭은?", "생기는 HCl을 받으려고", [
        ("알킬화제의 OH를 음이온으로 만들려고", "염기라면 알코올을 활성화한다고 봄"),
        ("C–Cl을 더 좋은 이탈기로 바꾸려고", "염기가 이탈기를 바꾼다고 봄"),
        ("제 질소가 알킬기를 먼저 받아 넘겨주려고", "3차 아민이 알킬기를 전달한다고 봄"),
        ("반응 온도를 낮추려고", "염기를 용매처럼 봄")],
        "치환이 일어날 때마다 HCl이 생긴다. 그대로 두면 아민이 염이 되어 친핵성을 잃는다", WHYNOT.format(227), "r04"),
    fact("c05", "③", "할로젠화물과 NaN₃로 아자이드를 만들 때 교재가 든 용매는?", "DMSO·DMF 또는 끓는점 높은 알코올", [
        ("CCl₄ 같은 비극성 염소 용매", "염소 용매면 된다고 봄"),
        ("hexane 같은 탄화수소 용매", "비극성 용매에서 된다고 봄"),
        ("에터만 쓴 무수 조건", "낮은 비점 용매에서 된다고 봄"),
        ("진한 황산을 넣은 산성 조건", "산을 촉매로 봄")],
        "아자이드 염이 녹고 치환이 빠른 용매라야 한다. 상이동 촉매를 쓰기도 한다", "231", "r26"),
    fact("c06", "③", "Tetramethylguanidinium azide를 쓸 때 교재의 조건은?", "CHCl₃, 환류", [
        ("물, 0 ℃", "수용액에서 한다고 봄"),
        ("DMSO, 150 ℃", "NaN₃와 같은 조건이라고 봄"),
        ("toluene, −78 ℃", "낮은 온도가 필요하다고 봄"),
        ("진한 HCl, 환류", "산에서 한다고 봄")],
        "낮은 비점 용매에 녹는 것이 이 시약을 쓰는 까닭이다", "231", "r29", "c10"),
    fact("c07", "③", "프탈이미드를 hydrazine으로 벗기는 교재의 조건은?", "EtOH 환류, 그다음 산성 수용액", [
        ("CH₂Cl₂, −78 ℃", "낮은 온도에서 한다고 봄"),
        ("물, 실온", "가열 없이 된다고 봄"),
        ("DMF, 150 ℃", "아주 높은 온도가 필요하다고 봄"),
        ("acetone, K₂CO₃", "알킬화 조건과 혼동함")],
        "하이드라진과 가열해 고리를 연 뒤 산으로 처리해 아민을 푼다. 가수분해가 잘 안 될 때 쓰는 길이다", "228", "r09", "c5"),
    fact("c08", "③", "메탄올과 암모니아로 methylamine을 만들 때의 촉매와 온도는?", "Al₂O₃, 400 ℃", [
        ("Pd/C, 25 ℃", "수소화 촉매와 혼동함"),
        ("H₂SO₄, 0 ℃", "산 촉매를 낮은 온도에서 쓴다고 봄"),
        ("NaOH, 환류", "염기가 필요하다고 봄"),
        ("BF₃-Et₂O, −78 ℃", "Lewis 산이면 낮은 온도라고 봄")],
        "이탈능력이 거의 없는 OH를 떠나게 하려면 Lewis 산과 높은 온도가 있어야 한다", "230", "r22"),
    # ── ④ 입체 ──
    fact("d01", "④", "(S)-Octan-2-ol에 phthalimide, PPh₃, DEAD를 쓰면 생기는 N-알킬프탈이미드의 배열은?", "(R) — 반전", [
        ("(S) — 유지", "산소가 그대로 남는다고 봄"),
        ("(R)과 (S)가 반반 — 라세미화", "탄소 양이온을 거친다고 봄"),
        ("입체중심이 없어진다", "평면 중간체가 남는다고 봄"),
        ("(S) — 두 번 뒤집혀 돌아옴", "치환이 두 번 일어난다고 봄")],
        "산소가 인에 붙어 떠나고 친핵체가 뒤에서 들어오는 SN2다. 한 번만 뒤집힌다", "228", "r07", "c6"),
    fact("d02", "④", "(R)-N-알킬프탈이미드를 hydrazine으로 벗기면 아민의 배열은?", "(R) 그대로", [
        ("(S)로 뒤집힌다", "알킬기의 C–N이 끊긴다고 봄"),
        ("라세미 혼합물이 된다", "평면 중간체를 거친다고 봄"),
        ("입체중심이 사라진다", "탄소가 카보닐이 된다고 봄"),
        ("(R)과 (S)가 3:1로 나온다", "일부만 뒤집힌다고 봄")],
        "공격받는 것은 카보닐 탄소다. 입체중심의 C–N은 끊기지 않는다", "228", "r08", "c5"),
    fact("d03", "④", "(S)-Octan-2-ol에서 (R)-octylamine을 얻는 두 단계 가운데 배열이 뒤집히는 단계는?",
         "질소를 붙이는 Mitsunobu 단계", [
        ("하이드라진으로 벗기는 단계", "벗기는 쪽에서 C–N이 끊긴다고 봄"),
        ("두 단계 모두", "뒤집힘이 두 번이면 결과가 유지인 것을 놓침"),
        ("어느 단계에서도 뒤집히지 않는다", "반전 없이 배열 표기만 바뀐다고 봄")],
        "뒤집히는 횟수가 한 번이라 (S) 알코올에서 (R) 아민이 나온다", "228", "r07", "c6"),
    fact("d04", "④", "Mitsunobu 조건이 알코올이던 탄소의 배열을 뒤집는 까닭은?", "산소가 떠나는 쪽이 되고 친핵체가 반대쪽에서 들어와서", [
        ("알코올이 먼저 양이온이 되어서", "탄소 양이온을 거친다고 봄"),
        ("PPh₃가 탄소에 붙었다 떨어져서", "인이 탄소에 붙는다고 봄"),
        ("DEAD가 탄소를 두 번 공격해서", "치환이 두 번 일어난다고 봄"),
        ("산소와 질소가 같은 쪽에서 자리를 바꿔서", "한쪽 면에서 교환된다고 봄")],
        "산소가 인에 붙어 이탈기가 되고, 친핵체는 그 반대쪽에서 들어온다. 뒤집힘은 한 번이다", WHYNOT.format(228), "r07", "c6"),
    fact("d05", "④", "배열이 정해진 2차 할로젠화물에 NaN₃를 쓰면 그 탄소의 배열은?", "반전된다", [
        ("유지된다", "아자이드가 앞쪽에서 들어온다고 봄"),
        ("라세미화된다", "탄소 양이온을 거친다고 봄"),
        ("이중결합이 생긴다", "제거가 앞선다고 봄"),
        ("두 탄소가 모두 뒤집힌다", "이웃 탄소도 바뀐다고 봄")],
        "작고 센 친핵체가 뒤에서 들어오는 SN2다. 배열은 한 번 뒤집힌다", NOTB, "r26", "c10"),
    fact("d06", "④", "암모니아가 epoxide 고리를 열 때 배열은 어떻게 되나?", "공격받은 탄소만 뒤집힌다", [
        ("두 탄소가 모두 뒤집힌다", "고리가 통째로 뒤집힌다고 봄"),
        ("공격받은 탄소는 그대로다", "고리 열기는 치환이 아니라고 봄"),
        ("산소가 붙어 있던 다른 탄소가 뒤집힌다", "공격받는 자리를 반대로 봄"),
        ("두 탄소 모두 그대로다", "무리가 풀리기만 한다고 봄")],
        "질소가 덜 가린 탄소를 뒤에서 공격하고 C–O가 끊긴다. 다른 탄소는 건드리지 않는다", NOTB, "r23"),
    fact("d07", "④", "Zn과 CH₃CO₂H로 설폰아마이드 가리개를 뗄 때 질소가 붙은 탄소의 배열은?", "바뀌지 않는다", [
        ("뒤집힌다", "그 탄소에서 치환이 일어난다고 봄"),
        ("라세미화된다", "양이온을 거친다고 봄"),
        ("이중결합이 된다", "제거가 함께 일어난다고 봄"),
        ("질소가 떨어져 없어진다", "아민까지 끊긴다고 봄")],
        "끊기는 자리는 설포닐 쪽이다. 질소에 붙은 탄소는 건드리지 않는다", NOTB, "r15", "c9"),
    fact("d08", "④", "LiAlH₄로 트라이플루오로아세트아마이드 가리개를 뗄 때 아민 쪽 탄소의 배열은?", "그대로 남는다", [
        ("뒤집힌다", "알킬기의 C–N이 끊긴다고 봄"),
        ("라세미 혼합물이 된다", "평면 중간체를 거친다고 봄"),
        ("이중결합이 생긴다", "환원제가 제거를 일으킨다고 봄"),
        ("새 입체중심이 하나 더 생긴다", "카보닐이 알코올로 남는다고 봄")],
        "환원되어 끊기는 것은 카보닐의 C–N이다. 알킬기가 붙은 탄소는 그대로다", NOTB, "r18", "c5"),
    fact("d09", "④", "Imide 음이온이 배열이 정해진 2차 할로젠화물을 공격한다면 그 탄소의 배열은?", "뒤집힌다", [
        ("그대로 유지된다", "음이온이 앞쪽에서 들어온다고 봄"),
        ("라세미화된다", "할로젠화물이 먼저 양이온이 된다고 봄"),
        ("제거만 일어나 배열이 없어진다", "치환이 전혀 안 된다고 봄"),
        ("배열이 절반만 뒤집힌다", "치환과 양이온 경로가 반반이라고 봄")],
        "Gabriel 알킬화는 SN2다. 다만 2차 할로젠화물에서는 느려서 대개 실패한다", NOTB, "r06", "c2"),
    fact("d10", "④", "2-Alkoxypyridinium을 LiN₃로 치환할 때 그 탄소의 배열은?", "뒤집힌다 (SN2)", [
        ("유지된다 (SNi)", "이탈기와 친핵체가 같은 쪽에서 움직인다고 봄"),
        ("라세미화된다", "피리디늄이 떠나면서 양이온이 된다고 봄"),
        ("고리 쪽으로 옮겨 간다", "질소가 고리에 붙는다고 봄"),
        ("이중결합이 생긴다", "염기가 제거를 일으킨다고 봄")],
        "아자이드가 뒤에서 들어오고 N-methyl-2-pyridone이 떠난다", WHYNOT.format(232), "r32", "c11"),
    # ── ⑤ 한계 ──
    fact("e01", "⑤", "Gabriel 방법을 쓰기 어려운 기질은?", "막혀 있는 2차 할로젠화물", [
        ("1차 브로민화물", "SN2가 가장 잘 되는 기질이다"),
        ("benzyl 브로민화물", "활성화되어 있어 잘 된다"),
        ("브로모말론산 에스터", "교재의 예가 바로 이것이다"),
        ("1차 tosylate", "좋은 이탈기라 잘 된다")],
        "부피 큰 imide 음이온이 뒤에서 들어와야 하므로 막힌 탄소에서는 느리다. 특별히 반응성이 큰 것이 아니면 대개 실패한다",
        NOTB, "r06", "c2"),
    fact("e02", "⑤", "Delepine 반응에 쓸 수 있는 할로젠화물은?", "benzyl 브로민화물", [
        ("1-클로로뷰테인", "활성화되지 않은 염화물이라 안 된다"),
        ("염화 아릴", "치환되지 않는 자리다"),
        ("3차 브로민화물", "뒤가 막혀 치환되지 않는다"),
        ("플루오린화 알킬", "플루오린은 이탈기가 나쁘다")],
        "육고리 아민의 친핵성이 약해 활성화된 브로민화물·아이오딘화물이라야 한다", "228", "r11", "c7"),
    fact("e03", "⑤", "1차 아민을 알킬화제와 바로 반응시킬 때 생기는 문제는?", "여러 번 알킬화되어 섞인다", [
        ("질소가 전혀 반응하지 않는다", "중성 아민이 약한 친핵체라고 봄"),
        ("탄소 골격이 재배열한다", "양이온을 거친다고 봄"),
        ("알킬기가 산소 쪽에 붙는다", "자리가 둘인 친핵체로 봄"),
        ("이중결합이 주로 생긴다", "제거만 일어난다고 봄")],
        "생성물도 출발물과 같은 친핵체라 1차·2차·3차 아민과 사차 암모늄염이 함께 나온다", "227", "r01", "c1"),
    fact("e04", "⑤", "알킬 아자이드를 다룰 때 조심할 점은?", "저분자 아자이드는 폭발한다", [
        ("공기에 닿으면 바로 탄다", "자연 발화한다고 봄"),
        ("물에 닿으면 HN₃를 내며 끓는다", "물과 격하게 반응한다고 봄"),
        ("빛을 받으면 아민으로 바뀐다", "저절로 환원된다고 봄"),
        ("염기에 닿으면 질소가 떨어진다", "염기에 약하다고 봄")],
        "질소 셋이 한꺼번에 빠져나갈 수 있어 작은 분자일수록 위험하다. 교재에는 이 경고가 없다", NOTB, "r26", "c10"),
    fact("e05", "⑤", "설폰아마이드 가리개의 불편한 점은?", "벗기려면 금속이나 가수분해가 필요하다", [
        ("알킬화가 두 번 일어난다", "자리가 둘 남는다고 봄"),
        ("센 염기라야 음이온이 된다", "N–H의 산도가 작다고 봄"),
        ("질소가 친핵성을 잃지 않는다", "설포닐이 전자를 끌지 않는다고 봄"),
        ("1차 아민에는 씌울 수 없다", "출발물을 2차 아민으로 봄")],
        "씌우고 알킬화하는 것은 쉽지만 떼는 데 Zn과 초산 같은 조건이 든다. 단계가 셋으로 늘어난다",
        WHYNOT.format(229), "r15", "c9"),
    fact("e06", "⑤", "이민 가리개를 거쳐 2차 아민을 얻는 길의 약점은?", "마지막 두 단계의 수율이 45-53%로 낮다", [
        ("이민이 아예 만들어지지 않는다", "카보닐과 아민이 반응하지 않는다고 봄"),
        ("질소가 두 번 알킬화되어 섞인다", "이민에도 N–H가 있다고 봄"),
        ("가리개를 떼어 낼 방법이 없다", "가수분해가 안 된다고 봄"),
        ("3차 아민이 주로 나와 버린다", "이미늄에서 알킬기가 더 붙는다고 봄")],
        "알킬화와 가수분해를 거치며 잃는 양이 많다. 같은 쪽의 아마이드 길은 90% 위로 나온다", "229", "r21", "c9"),
    fact("e07", "⑤", "당의 1차 이탈기 자리만 NaN₃로 바꿀 수 있는 까닭은?", "아세탈과 아세토나이드는 치환되지 않아서", [
        ("고리의 산소가 질소로 바뀌기 때문", "고리가 통째로 바뀐다고 봄"),
        ("아자이드가 아세탈을 먼저 공격하기 때문", "공격 순서를 거꾸로 봄"),
        ("용매가 아세탈을 보호하기 때문", "EtOH가 보호기로 일한다고 봄"),
        ("1차 자리에만 OH가 남아 있기 때문", "이탈기가 OH라고 봄")],
        "치환은 이탈기가 붙은 1차 탄소에서만 일어난다. 보호된 자리는 그대로 남는다", "231", "r28"),
    fact("e08", "⑤", "암모니아로 epoxide를 열 때 잘 생기는 문제는?", "생긴 아민이 다시 고리를 연다", [
        ("고리가 전혀 열리지 않는다", "무리가 걸린 고리도 안 열린다고 봄"),
        ("산소 쪽이 질소로 바뀐다", "고리 자체가 바뀐다고 봄"),
        ("이중결합이 생긴다", "제거가 일어난다고 봄"),
        ("암모니아가 산화된다", "암모니아가 산화제와 만난다고 봄")],
        "아미노 알코올의 질소도 친핵체라 diethanolamine까지 간다. 중성 아민 알킬화와 같은 문제다", "230", "r24", "c1"),
    fact("e09", "⑤", "알코올의 OH를 바꾸지 않고 그대로 암모니아로 치환하려면?", "Lewis 산과 높은 온도가 있어야 한다", [
        ("약염기만 넣으면 된다", "OH가 쉽게 떠난다고 봄"),
        ("낮은 온도에서 오래 두면 된다", "시간만 주면 된다고 봄"),
        ("물을 넣어 주면 된다", "물이 이탈을 돕는다고 봄"),
        ("아무 조건 없이도 된다", "OH도 좋은 이탈기라고 봄")],
        "OH는 이탈능력이 거의 없다. 교재의 예도 Al₂O₃ 위 400 ℃라는 센 조건이다", "230", "r22"),
    fact("e10", "⑤", "락탐 음이온을 알킬화할 때 생기는 선택의 문제는?", "질소와 산소 두 자리가 경쟁한다", [
        ("고리가 열려 버린다", "음이온이 고리를 끊는다고 봄"),
        ("알킬화가 두 번 일어난다", "자리가 둘이면 둘 다 붙는다고 봄"),
        ("고리 탄소가 알킬화된다", "α 자리가 반응한다고 봄"),
        ("음이온이 만들어지지 않는다", "N–H가 떨어지지 않는다고 봄")],
        "음전하가 질소와 산소에 퍼져 있어 시약에 따라 붙는 자리가 달라진다", "232-233", "r36", "c12"),
    # ── ⑥ 헷갈리는 짝 ──
    fact("f01", "⑥", "교재에서 β-alanine을 주는 두 길은?", "Delepine 반응과 β-lactone 고리 열기", [
        ("Gabriel 방법과 Delepine 반응", "1차 아민을 주는 길끼리 묶음"),
        ("Azide 치환과 epoxide 고리 열기", "아자이드에서 β-alanine이 나온다고 봄"),
        ("이민 가리개와 설폰아마이드 가리개", "2차 아민을 주는 길과 혼동함"),
        ("Mitsunobu와 고온 암모니아", "알코올에서 가는 길로 봄")],
        "브로모프로피온산의 Delepine 경로와 β-lactone에 암모니아를 넣는 경로가 같은 화합물을 준다", "228-230", "r25"),
    fact("f02", "⑥", "같은 락탐 음이온에 CH₃I를 쓸 때와 Et₃O⁺를 쓸 때의 차이는?", "붙는 자리가 질소와 산소로 갈린다", [
        ("붙는 알킬기의 개수가 다르다", "한쪽은 두 번 붙는다고 봄"),
        ("한쪽은 고리가 열린다", "센 시약이 고리를 끊는다고 봄"),
        ("한쪽은 반응하지 않는다", "Et₃O⁺가 약한 시약이라고 봄"),
        ("배열이 뒤집히는지가 다르다", "입체중심이 있다고 봄")],
        "CH₃I는 질소 쪽에서, 알킬화 능력이 더 큰 Et₃O⁺는 산소 쪽에서 반응한다", "232-233", "r37", "c12"),
    fact("f03", "⑥", "1차 아민이 아니라 2차 아민을 얻고 싶을 때 고르는 것은?", "1차 아민에 가리개를 씌우고 한 번 알킬화", [
        ("phthalimide를 알킬화한 뒤 벗기기", "1차 아민만 주는 길이다"),
        ("할로젠화물을 NaN₃로 바꾼 뒤 환원", "1차 아민만 주는 길이다"),
        ("Delepine 반응 뒤 가수분해", "1차 아민만 주는 길이다"),
        ("알코올을 암모니아와 400 ℃로 가열", "1차 아민을 주는 공업적 방법이다")],
        "2차 아민은 질소에 자리를 하나만 남기는 가리개(설폰아마이드·아마이드·이민)로 만든다", "227-229", "r14", "c9"),
    fact("f04", "⑥", "Gabriel 방법과 Delepine 반응에서 질소를 내놓는 쪽을 바르게 짝지은 것은?",
         "Gabriel은 phthalimide, Delepine은 hexamethylenetetramine", [
        ("Gabriel은 hexamethylenetetramine, Delepine은 phthalimide", "두 시약을 서로 바꿔 외움"),
        ("둘 다 phthalimide를 쓴다", "벗기는 방법만 다르다고 봄"),
        ("Gabriel은 NaN₃, Delepine은 phthalimide", "azide 방법과 섞어 외움"),
        ("둘 다 암모니아를 쓴다", "질소원을 모두 암모니아로 봄")],
        "둘 다 1차 아민만 주지만 질소를 내놓는 쪽과 푸는 방법이 다르다", "227-228", "r11", "c7"),
    fact("f05", "⑥", "할로젠화물에 NaN₃를 쓰는 길과 피리디늄을 거치는 길의 차이는?", "출발물이 할로젠화물이냐 알코올이냐", [
        ("생성물이 아자이드냐 아민이냐", "한쪽은 환원까지 끝난다고 봄"),
        ("배열이 뒤집히느냐 유지되느냐", "한쪽은 SNi라고 봄"),
        ("질소가 하나냐 셋이냐", "붙는 질소의 개수가 다르다고 봄"),
        ("한 단계냐 세 단계냐", "단계 수를 잘못 셈")],
        "둘 다 알킬 아자이드를 주는 SN2다. 피리디늄 쪽은 알코올의 OH를 먼저 이탈기로 바꾼다", WHYNOT.format(232), "r32", "c11"),
    fact("f06", "⑥", "알코올의 OH를 떠나게 하는 두 방법에서 실제로 떠나는 것을 바르게 짝지은 것은?",
         "Mitsunobu는 Ph₃P=O, 피리디늄 쪽은 N-methyl-2-pyridone", [
        ("Mitsunobu는 N-methyl-2-pyridone, 피리디늄 쪽은 Ph₃P=O", "두 이탈기를 서로 바꿔 외움"),
        ("둘 다 물이 떠난다", "OH가 그대로 물로 떠난다고 봄"),
        ("Mitsunobu는 DEAD, 피리디늄 쪽은 F⁻", "반응에 쓰인 시약을 이탈기로 봄"),
        ("둘 다 Ph₃P=O가 떠난다", "두 방법의 차이를 없앰")],
        "떠난 뒤가 안정한 쪽으로 간다. 하나는 인–산소 결합, 하나는 방향족성이다", "228-232", "r32", "c11"),
    fact("f07", "⑥", "α-Haloketone처럼 반응성이 큰 할로젠화물을 아자이드로 바꿀 때 교재가 고른 시약은?",
         "tetramethylguanidinium azide", [
        ("물에 녹인 NaN₃와 상이동 촉매", "수용액에서도 같다고 봄"),
        ("끓는점 높은 알코올 속 NaN₃", "일반적인 조건이면 된다고 봄"),
        ("LiN₃와 2-fluoropyridinium 염", "알코올에서 가는 길과 혼동함"),
        ("PPh₃와 DEAD에 이어 NaN₃", "Mitsunobu 조건과 혼동함")],
        "CHCl₃ 같은 낮은 비점 용매에 녹아 반응성이 큰 기질을 부드럽게 다룰 수 있다", "231", "r29", "c10"),
    fact("f08", "⑥", "가리개와 떼는 방법을 바르게 짝지은 것은?", "설폰아마이드-Zn, 아마이드-LiAlH₄, 이민-가수분해", [
        ("설폰아마이드-LiAlH₄, 아마이드-Zn, 이민-가수분해", "금속과 수소화물을 서로 바꿔 외움"),
        ("설폰아마이드-가수분해, 아마이드-Zn, 이민-LiAlH₄", "세 쌍을 돌려 외움"),
        ("셋 다 hydrazine으로 뗀다", "프탈이미드 벗기기와 섞어 외움"),
        ("셋 다 가수분해로만 뗀다", "모든 가리개가 같은 방법으로 떨어진다고 봄")],
        "교재의 예에서 설폰아마이드는 Zn과 초산, 트라이플루오로아세트아마이드는 LiAlH₄, 이민은 H₂O와 NaOH로 뗀다",
        "229", "r15", "c9"),
]


# ── 훑기 지도 ── warn 없는 반응 34개가 한 칸씩
AM1, AM2, AM3 = "일차 아민", "이차 아민", "삼차 아민"
PHN, PHA = "N-알킬 프탈이미드", "고리가 열린 중간체"
SULF, SULFN = "설폰아마이드", "알킬기가 붙은 설폰아마이드"
TFA, TFAN = "CF₃CO 아마이드", "알킬기가 붙은 CF₃CO 아마이드"
RX, ROH, RN3 = "할로젠화 알킬", "알코올", "알킬 아자이드"
PYR, LAC = "2-alkoxypyridinium", "락탐"
NB = "`교재에 없음`"
cells = [
    cell(AM1, AM2, "그대로 알킬화", "R′X", ["r01"], "생성물도 같은 친핵체라 여기서 멈추지 않는다"),
    cell(AM1, "이민", "가리개 씌우기", "benzaldehyde", ["r19"], "질소에 H가 남지 않아 알킬화가 한 번으로 끝난다"),
    cell(AM1, TFA, "가리개 씌우기", "(CF₃CO)₂O, Et₃N (CH₂Cl₂, −78 ℃)", ["r16"], "97%. 설폰아마이드로 씌우는 길은 시약 표기가 엇갈려 뺌(229쪽)"),
    cell(AM2, AM3, "그대로 알킬화", "R′X, Et₃N (toluene, 100 ℃)", ["r02", "r04"], "알킬화될 자리가 하나뿐이면 쓸 수 있다 (hydroxyzine 80%)"),
    cell("phthalimide", "imide 음이온", "탈양성자화", "KOH", ["r05"], "카보닐 둘 사이의 N–H라 약염기로도 떨어진다"),
    cell("imide 음이온", PHN, "Gabriel 알킬화", "활성 할로젠화물 (110-140 ℃)", ["r06"], "67-71%. 붙고 나면 다시 imide라 두 번째 알킬화가 없다"),
    cell(ROH, PHN, "Mitsunobu", "phthalimide, PPh₃, DEAD", ["r07"], "79%. 반전 ((S)→(R))"),
    cell(ROH, PYR, "이탈기로 바꾸기", "2-fluoro-1-methylpyridinium p-tosylate, Et₃N", ["r31"], "OH가 떠날 수 있는 꼴이 된다. Mitsunobu 식 azido화(232쪽)는 그림의 이중결합이 어긋나 뺌"),
    cell(ROH, AM1, "고온 암모니아", "NH₃, Al₂O₃ (400 ℃)", ["r22"], "methylamine의 공업적 제법. 물이 함께 나온다"),
    cell(PHN, AM1, "하이드라진으로 벗기기", "H₂NNH₂", ["r08"], "80%. C–N이 끊기지 않아 배열은 그대로"),
    cell(PHN, PHA, "하이드라진으로 벗기기", "H₂NNH₂ (EtOH, 환류)", ["r09"], "하이드라진이 카보닐 하나를 공격해 고리가 열렸다 닫힌다"),
    cell(PHA, AM1, "가수분해", "H₂O, HCl", ["r10"], "phthalhydrazide가 갈라져 나온다"),
    cell(RX, "사차 암모늄염", "Delepine", "hexamethylenetetramine, NaHCO₃ (aq. EtOH)", ["r11"], "고리 안의 나머지 질소는 서로 막혀 더 알킬화되지 않는다"),
    cell(RX, RN3, "azido화", "NaN₃ (DMSO·DMF 또는 끓는점 높은 알코올)", ["r26", "r27", "r28"], "가장 일반적. 당의 일차 토실레이트만 바뀌고 아세탈은 남는다"),
    cell(RX, RN3, "azido화", "tetramethylguanidinium azide (CHCl₃, 환류)", ["r29", "r30"], "α-haloketone·α-halo 에스터처럼 반응성이 큰 할로젠화물에"),
    cell("사차 암모늄염", AM1, "가수분해", "HCl (EtOH)", ["r12"], "85%. 할로젠화물이 allyl·benzyl·phenacyl 브로민화물이나 아이오딘화물이어야 한다"),
    cell(SULF, SULFN, "음이온 알킬화", "CH₃I, K₂CO₃ (acetone)", ["r14"], "78%. 설포닐이 전자를 끌어 K₂CO₃ 정도로 충분하다"),
    cell(SULFN, AM2, "가리개 벗기기", "Zn, CH₃CO₂H", ["r15"], "75%. C–S가 끊긴다. 가수분해로 벗겨도 된다"),
    cell(TFA, TFAN, "음이온 알킬화", "CH₃I, K₂CO₃ (acetone)", ["r17"], "94%. 한 번만 일어난다"),
    cell(TFAN, AM2, "환원으로 벗기기", "LiAlH₄", ["r18"], "90%. N-methylaniline"),
    cell("이미늄 염", AM2, "가수분해", "H₂O, NaOH", ["r21"], "45-53%. benzaldehyde가 떨어져 나간다. 이민의 알킬화는 짝이온 표기가 어긋나 뺌(229쪽)"),
    cell("epoxide", "아미노 알코올", "무리 걸린 고리 열기", "NH₃", ["r23"], "ethanolamine. 생긴 아민이 다시 공격한다"),
    cell("아미노 알코올", "다이알칸올아민", "무리 걸린 고리 열기", "epoxide", ["r24"], "거듭되는 알킬화가 여기서도 그대로 나타난다"),
    cell("β-lactone", "β-아미노산", "무리 걸린 고리 열기", "NH₃", ["r25"], "β-alanine. Delepine 반응과 같은 화합물을 다른 길로 얻는다"),
    cell(PYR, RN3, "치환", "LiN₃", ["r32"], "떠나는 것은 N-methyl-2-pyridone. 방향족성을 되찾아 좋은 이탈기"),
    cell(PYR, "설파이드 또는 아민", "치환", "thiol 또는 아민", ["r38"], "본문만. 같은 중간체를 azide 말고 다른 친핵체에도 쓴다"),
    cell(RN3, AM1, "환원", f"환원제는 책에 적히지 않음 ({NB}: LiAlH₄)", ["r34"], "질소가 더 알킬화되지 않으므로 일차 아민만 나온다"),
    cell(LAC, "락탐 음이온", "탈양성자화", "NaH (benzene)", ["r35"], "imide보다 산도가 약해 NaH가 필요하다"),
    cell(LAC, "iminoester", "O-알킬화", "Et₃O⁺BF₄⁻ 또는 dimethyl sulfate", ["r37"], "알킬화 능력이 더 큰 시약이면 산소 쪽에서 반응한다"),
    cell("락탐 음이온", "N-알킬 락탐", "N-알킬화", "CH₃I", ["r36"], "같은 음이온인데 시약에 따라 붙는 자리가 달라진다"),
]
nodes = {AM1: "*N", AM2: "*N[1*]", AM3: "*N([1*])[1*]", "이민": "*N=Cc1ccccc1", "이미늄 염": "*[N+]([1*])=Cc1ccccc1",
         TFA: "*NC(=O)C(F)(F)F", TFAN: "*N([1*])C(=O)C(F)(F)F", SULF: "*NS(=O)(=O)[1*]", SULFN: "*N(C)S(=O)(=O)[1*]",
         "phthalimide": "O=C1NC(=O)c2ccccc21", "imide 음이온": "O=C1[N-]C(=O)c2ccccc21", PHN: "O=C1N(*)C(=O)c2ccccc21",
         ROH: "*O", RX: "*Br", RN3: "*N=[N+]=[N-]", "사차 암모늄염": "*[N+]12CN3CN(CN(C3)C1)C2",
         "epoxide": "C1CO1", "아미노 알코올": "NCCO", "다이알칸올아민": "OCCNCCO",
         "β-lactone": "O=C1CCO1", "β-아미노산": "[NH3+]CCC(=O)[O-]", PYR: "C[n+]1ccccc1O*",
         "설파이드 또는 아민": "*S[1*]", LAC: "O=C1CCCCCN1", "락탐 음이온": "O=C1CCCCC[N-]1",
         "N-알킬 락탐": "*N1CCCCCC1=O", "iminoester": "CCOC1=NCCCCC1"}

# ── 비교표 ── 원리 글의 표(azide 만드는 네 길, 락탐의 N/O 알킬화)와 겹치지 않게 고르는 기준끼리 견준다
compare = [
    table("비교: 일차 아민만 얻는 세 길 (227-228·231-232쪽)", ["길", "질소를 내는 쪽", "붙일 때 필요한 것", "푸는 법", "한계"], [
        ["Gabriel", "phthalimide", "KOH로 음이온을 만든다", "가수분해, 또는 H₂NNH₂ 뒤 산 처리", f"이차 할로젠화물에서는 대개 실패한다 ({NB})"],
        ["Delepine", "hexamethylenetetramine", "그대로 넣는다", "HCl, EtOH로 가수분해", "allyl·benzyl·phenacyl 브로민화물이나 아이오딘화물만"],
        ["Azide", "N₃⁻", "NaN₃나 LiN₃를 넣는다", "환원한다", f"저분자 알킬 아자이드는 폭발한다 ({NB})"],
    ]),
    table("비교: 이차 아민을 얻는 세 가리개 (229쪽)", ["가리개", "씌우는 시약", "알킬화 조건", "벗기는 법", "책의 수율"], [
        ["설폰아마이드", "sulfonyl chloride, pyridine", "CH₃I, K₂CO₃ (acetone)", "Zn, CH₃CO₂H 또는 가수분해", "알킬화 78% · 벗기기 75%"],
        ["트라이플루오로아세트아마이드", "(CF₃CO)₂O, Et₃N (−78 ℃)", "CH₃I, K₂CO₃ (acetone)", "LiAlH₄로 환원", "씌우기 97% · 알킬화 94% · 벗기기 90%"],
        ["이민", "benzaldehyde", "(CH₃)₂SO₄ (benzene)", "H₂O, NaOH로 가수분해", "마지막 두 단계 45-53%"],
    ]),
    table("비교: 알코올에서 바로 C–N 만들기", ["방법", "OH를 무엇으로 바꾸나", "떠나는 것", "넣는 질소 친핵체", "배열"], [
        ["Mitsunobu + phthalimide", "alkoxyphosphonium 염", "Ph₃P=O", "imide 음이온", "반전 (228쪽)"],
        ["Mitsunobu + NaN₃", "alkoxyphosphonium 염", "Ph₃P=O", "N₃⁻", "반전 (232쪽 스테로이드)"],
        ["2-fluoropyridinium + LiN₃", "2-alkoxypyridinium", "N-methyl-2-pyridone", "N₃⁻", f"반전 ({NB})"],
        ["NH₃, Al₂O₃ (400 ℃)", "바꾸지 않는다", "물", "NH₃", f"책의 예는 methanol ({NB})"],
    ]),
    table("비교: 어느 단계에서 배열이 바뀌나", ["단계", "끊기는 결합", "입체중심의 배열"], [
        ["Mitsunobu로 질소를 붙일 때", "알코올의 C–O", "반전"],
        ["할로젠화물 + NaN₃", "C–X", f"반전 ({NB})"],
        ["하이드라진으로 프탈이미드를 벗길 때", "카보닐의 C–N", "그대로 (228쪽 (R)-octylamine)"],
        ["Zn, CH₃CO₂H로 설폰아마이드를 벗길 때", f"설포닐 쪽 (본문은 C–S, 그림으로는 가릴 수 없음) ({NB})", f"그대로 ({NB})"],
        ["LiAlH₄로 아마이드를 벗길 때", "카보닐의 C–N", f"그대로 ({NB})"],
        ["epoxide 고리 열기", "공격받는 탄소의 C–O", f"그 탄소만 반전 ({NB})"],
    ]),
]

cards = {
    "질소_친핵체": ("질소: 가리개를 달면 조용해지고, H⁺를 떼면 되살아난다", [
        mol("*[NH2:1]", "아민 — 고립전자쌍이 탄소를 공격한다", {1: "nu"}),
        mol("*[NH:1]C(C)=O", "아마이드 — 전자쌍이 C=O 쪽으로 끌린다", {}),
        mol("O=C1[NH:1]C(=O)c2ccccc21", "phthalimide — N–H 의 산도가 가장 크다", {}),
        mol("O=C1[N-:1]C(=O)c2ccccc21", "imide 음이온 — 되살아난 친핵체", {1: "nu"})]),
    "가리개": ("2차 아민을 얻는 세 가리개 (한 번 알킬화한 뒤 모습) · 초록은 떼어 낼 자리", [
        mol("*[N:1]([CH3:3])[S:2](=O)(=O)C", "설폰아마이드 — Zn, CH₃CO₂H 로 설포닐 가리개를 떼어 낸다", {2: "lg"}),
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
