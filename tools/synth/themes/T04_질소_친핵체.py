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

concepts, facts = [], []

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
        ["Zn, CH₃CO₂H로 설폰아마이드를 벗길 때", "N–S", f"그대로 ({NB})"],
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
