"""T1 치환의 요인: 기질의 입체·이탈기·용매·친핵성 (4.1, 책 207-211쪽).
반응 그림은 207쪽 1장뿐이고 나머지 내용은 표와 본문이다. 표는 BOOK 에 옮겨 적었다(원본 스캔과 한 칸씩 대조).
상대 속도와 pKa 는 BOOK·note 에만 적는다. quiz=False 인 줄의 숫자는 문항에 쓰지 않는다."""
import re

from schema import mech, mol, rxn, step

reactions = [
    # ── 두 가지 치환 (207쪽 그림은 Nu⁻·X⁻ 일반식) ──
    rxn("r01", "207", "*CBr", "Nu⁻ (예: CH₃O⁻)", "*COC", fig="p107b_fig2",
        note="sp³ 탄소의 치환: Nu⁻ + R–C–X → R–C–Nu + X⁻. 그림은 일반식이라 SMILES는 Nu = CH₃O, X = Br, 일차로 적은 보기. "
             "SN1과 SN2로 나뉜다. SN2는 탄소 양이온을 거치지 않고 입체선택성이 있다(본문)"),
    rxn("r02", "207", "*C(=O)Cl", "Nu⁻ (예: CH₃O⁻)", "*C(=O)OC", fig="p107b_fig2",
        note="카보닐 탄소의 치환: 첨가-제거. 사면체 중간체 R–C(O⁻)(X)–Nu를 거쳐 X⁻가 나간다. SMILES는 Nu = CH₃O, X = Cl로 적은 보기"),
    # ── SN1 비교: R–Br + H₂O → R–OH + HBr (208쪽 표) ──
    rxn("r03", "208", "CC(C)(C)Br", "H₂O", "CC(C)(C)O",
        note="삼차. SN1 비교 표에서 가장 빠르다. 숫자는 책의 오식이라 쓰지 않는다(확인할_것 14)"),
    rxn("r04", "208", "CC(C)Br", "H₂O", "CC(C)O", note="이차. 상대 속도 12"),
    rxn("r05", "208", "CCBr", "H₂O", "CCO", note="일차. 상대 속도 1(기준)"),
    rxn("r06", "208", "CBr", "H₂O", "CO", note="메틸. 상대 속도 1보다 작다. 표의 끝자리일 뿐 CH₃⁺를 거친다고 묻지 않는다(확인할_것 14)"),
    # ── SN2 비교: R–Br + Cl⁻ → R–Cl + Br⁻ (208쪽 표) ──
    rxn("r07", "208", "CBr", "Cl⁻", "CCl", note="메틸. SN2 비교 표에서 가장 빠르다. 상대 속도 2,000,000"),
    rxn("r08", "208", "CCBr", "Cl⁻", "CCCl", note="일차. 상대 속도 40,000"),
    rxn("r09", "208", "CC(C)Br", "Cl⁻", "CC(C)Cl", note="이차. 상대 속도 500"),
    rxn("r10", "208", "CC(C)(C)CBr", "Cl⁻", "CC(C)(C)CCl",
        note="네오펜틸. 상대 속도 1(기준). 일차인데도 이차보다 느리다: 바로 옆 탄소의 메틸 셋이 뒤쪽을 막는다(까닭은 교재에 없음)"),
    rxn("r11", "208", "CC(C)(C)Br", "Cl⁻", "CC(C)(C)Cl", note="삼차. 상대 속도 1보다 작다",
        warn="SN2로는 사실상 일어나지 않는 짝이다. 표의 순서만 묻고 생성물은 묻지 않는다"),
]

left_out = [
    ("p107b_fig1", "장 제목 장식(반응 그림 아님)"),
    ("p108a_fig1", "쪽 머리글 '1편 총론'(반응 그림 아님)"),
    ("p109a_fig1", "쪽 머리글 '1편 총론'(반응 그림 아님)"),
    ("p109a_fig2", "crown ether·cryptand의 구조 그림이라 반응이 아니다. 구조는 BOOK['구조']에 옮김"),
]

# ── 책의 표와 본문 사실 ── b(원리)·f(비교표)·g(문항 재료)가 여기서 가져간다.
BOOK = {
    "이탈기": dict(  # 표 4.1. 상대 속도는 Br = 1
        page="209", cols=("이탈기", "떨어진 음이온", "kX/kBr", "HX의 pKa(책)", "pKa 를 써도 되나"),
        rows=[
            ("triflate (-OTf)", "[O-]S(=O)(=O)C(F)(F)F", "5×10⁸", "0.3", False),
            ("mesylate (-OMs)", "[O-]S(C)(=O)=O", "없음", "1.9", False),
            ("nosylate (-ONs)", "[O-]S(=O)(=O)c1ccc([N+](=O)[O-])cc1", "2.6×10⁴", "3.41", False),
            ("tosylate (-OTs)", "[O-]S(=O)(=O)c1ccc(C)cc1", "5×10³", "1", False),
            ("I", "[I-]", "2~3.5", "-10.7", True),
            ("Br", "[Br-]", "1", "-8", True),
            ("Cl", "[Cl-]", "2.5×10⁻²", "-7", True),
            ("p-nitrobenzoate (-OPNP)", "[O-]C(=O)c1ccc([N+](=O)[O-])cc1", "2×10⁻⁶", "3.4", True),
        ],
        warn="208쪽 본문은 RSO₃⁻와 I⁻를 비슷하게, 이 표는 설폰산 에스터를 1000배 넘게 빠르게 본다. 둘의 앞뒤는 묻지 않는다. "
             "설폰산의 pKa 네 개는 쓰지 않는다(확인할_것 15)"),
    "친핵성": dict(  # 표 4.2 n 값
        page="210", cols=("친핵체", "SMILES", "n"),
        rows=[
            ("H₂O", "O", 0.00),
            ("2,4,6-trinitrophenoxide", "[O-]c1c([N+](=O)[O-])cc([N+](=O)[O-])cc1[N+](=O)[O-]", 1.90),
            ("CH₃COO⁻", "CC(=O)[O-]", 2.72),
            ("Cl⁻", "[Cl-]", 3.04),
            ("pyridine", "c1ccncc1", 3.60),
            ("Br⁻", "[Br-]", 3.89),
            ("N₃⁻", "[N-]=[N+]=[N-]", 4.00),
            ("HO⁻", "[OH-]", 4.20),
            ("I⁻", "[I-]", 5.04),
            ("HS⁻", "[SH-]", 5.1),
        ],
        warn="각주의 기준(methanol)은 표와 맞지 않는다: 물이 0.00이므로 기준은 물이다. 기준 반응은 묻지 않는다. "
             "순서는 양성자성 용매의 것이고 극성 비양성자성 용매에서는 뒤집히기도 한다(211쪽)"),
    "용매": dict(
        page="209", cols=("용매", "보기", "이온성 친핵체에 하는 일"),
        rows=[
            ("비극성·약한 극성", "탄화수소, 할로젠화 탄화수소, ether 계열", "이온성 금속염 반응에 맞지 않는다"),
            ("염을 잘 못 녹이는 극성 용매", "acetone, acetonitrile",
             "대부분의 이온 화합물이 잘 안 녹는다. tetraalkylammonium처럼 소수성 양이온의 염을 쓰면 나아진다"),
            ("양성자성", "알코올", "음이온을 강하게 용매화해 친핵성을 낮춘다. I⁻ > Br⁻ > Cl⁻ 차이가 크다"),
            ("극성 비양성자성", "DMF, DMSO, HMPA, N,N-dimethylacetamide, N-methylpyrrolidinone",
             "염을 녹이고 양이온만 골라 용매화해 음이온의 친핵성을 높인다. 할로젠화 이온의 차이가 작아진다(DMF). "
             "물에 잘 녹고 끓는점이 높아 분리·정제가 어렵다. HMPA는 독성이 있다"),
        ],
        warn="209쪽은 DMF에서 할로젠화 이온이 '모두 비슷', 211쪽은 비양성자성 용매에서 '정반대로 나타나기도'라고 한다(확인할_것 16)"),
    "친핵성을 높이는 첨가제": dict(
        page="210", cols=("첨가제", "보기", "하는 일"),
        rows=[
            ("crown ether·cryptand", "18-crown-6, dicyclohexano-18-crown-6, [2.2.2]cryptand(그림의 A)",
             "고리의 산소가 금속 양이온을 붙잡아 음이온의 친핵성을 높인다"),
            ("상이동 촉매(phase transfer catalyst)", "4차 암모늄염, phosphonium염",
             "탄화수소기가 큰 양이온이 음이온을 수층에서 유기층으로 데려간다. 유기층의 음이온은 용매화가 약해 친핵성이 크다"),
        ],
        warn="210쪽은 스캔이 흐려 변환본이 '추측'으로 채운 말이 셋 있다. 뜻은 앞뒤 문장과 맞지만 문장 그대로 묻지 않는다"),
    "구조": dict(
        page="210", cols=("이름", "SMILES"),
        rows=[
            ("18-crown-6", "C1COCCOCCOCCOCCOCCO1"),
            ("dicyclohexano-18-crown-6", "C1CCC2OCCOCCOC3CCCCC3OCCOCCOC2C1"),
            ("[2.2.2]cryptand", "C1COCCN2CCOCCOCCN(CCO1)CCOCCOCC2"),
        ], warn=""),
}

concepts, facts, cells, nodes, compare = [], [], [], {}, []


def new(smi, label="", roles=None, turn=None):
    return mol(smi, label, roles, turn, reagent=True)


# ── 메커니즘 ── 책 207쪽은 일반식 그림 하나뿐이라 기질과 시약은 모두 보충한 것이다
WATER, WATER2 = "[H:5][O:4][H:6]", "[H:10][O:9][H:11]"
S_HEX = "[CH3:1][C@:2]({})([CH2:7][CH3:12])[CH2:8][CH2:13][CH3:14]"     # (S): {} 에 Br 이나 산소
R_HEX = S_HEX.replace("@", "@@")
PLANE = "[CH3:1][C+:2]([CH2:7][CH3:12])[CH2:8][CH2:13][CH3:14]"
# 세 단계를 같은 틀에 그린다: 나간 Br 자리에 O가 오고 나머지는 제자리라, 배열이 뒤집혔는지 쐐기만 보고 안다
FRAME = {2: (0, 0), 3: (1.5, 0), 4: (1.5, 0), 1: (.75, -1.3), 7: (-1.3, -.75), 12: (-1.3, -2.25), 8: (0, 1.5), 13: (1.3, 2.25), 14: (1.3, 3.75),
         5: (2.25, -1.3), 6: (2.8, .75)}
SN1_SRC = "교재에 없음: 208쪽은 R–Br + H₂O → R–OH + HBr의 속도 비교만 싣는다. "


def sn1(id, title, start, start_name, cation, cation_name, oxonium, product, product_name, source, stereo=("", ""), why="", **k):
    """이온화 → 물이 붙음 → 다른 물이 H⁺를 받음. stereo = (1단계, 2단계) 입체 줄."""
    def put(smi, label, roles=None):
        return mol(smi, label, roles, {n: FRAME[n] for n in map(int, re.findall(r":(\d+)\]", smi))})
    return mech(id, title, "H₂O", page="207-208", source=source, steps=[
        step("Br⁻가 떠남", "C–Br 이온화 (느린 단계)",
             [put(start, start_name, {3: "lg"})],
             [put(cation, cation_name, {2: "e"}), mol("[Br-:3]", "Br⁻", {3: "lg"})],
             [((2, 3), 3)], say="C–Br 결합 전자를 Br이 가지고 떠나 탄소 양이온이 생긴다. 물은 아직 들어오지 않았다",
             why="삼차 탄소 양이온은 이웃 C–H·C–C 결합이 전자를 나누어 주어 안정하다", stereo=stereo[0]),
        step("물이 양이온에 붙음", "친핵체 결합",
             [new(WATER, "H₂O", {4: "nu"}), put(cation, cation_name, {2: "e"})],
             [put(oxonium, "ROH₂⁺", {4: "nu"})],
             [(4, 2)], say="산소의 고립전자쌍이 탄소의 빈 궤도로 들어간다. 산소가 전자쌍을 나누어 +가 된다",
             stereo=stereo[1], why=why),
        step("다른 물이 H⁺를 받음", "양성자 이동",
             [new(WATER2, "H₂O (염기)", {9: "nu"}), put(oxonium, "ROH₂⁺", {5: "h"})],
             [put(product, product_name), mol("[H:10][O+:9]([H:11])[H:5]", "H₃O⁺ (Br⁻와 함께 HBr)", {5: "h"})],
             [(9, 5), ((4, 5), 4)], say="H⁺가 물로 넘어가 알코올이 남는다. 앞에서 떠난 Br⁻와 합치면 교재 식의 HBr이다",
             pka="ROH₂⁺ 약 −2 · H₃O⁺ 0. H₃O⁺가 더 약한 산이고 물이 훨씬 많아 H⁺가 물로 간다", name="SN1",
             stereo="C의 결합은 그대로라 배열도 그대로다" if stereo[1] else "")], **k)


TETRA = {2: (0, 0), 1: (-1.5, 0), 3: (0, 1.5), 4: (1.5, 0), 5: (0, -1.5), 6: (1.3, -2.25)}     # O⁻와 Cl 사이를 벌려 화살표 두 개가 안 겹치게

mechanisms = [
    mech("T01-m01", "이차 브로민화물과 azide 이온", "NaN₃", cond="DMF", reactions=["r01"], page="207",
         source="교재에 없음: 207쪽 그림은 Nu⁻와 R–C–X의 일반식이다. 기질과 시약은 원리 글 9번의 문제를 썼다", steps=[
        step("N₃⁻가 C를 뒤에서 공격", "SN2",
             [new("[N-:4]=[N+]=[N-]", "N₃⁻", {4: "nu"}), mol("[CH3:1][C@H:2]([Br:3])[CH2:5][CH3:6]", "(S)-2-bromobutane", {2: "e", 3: "lg"}, turn=(2, 3))],
             [mol("[CH3:1][C@@H:2]([N:4]=[N+]=[N-])[CH2:5][CH3:6]", "(R)-2-azidobutane", {4: "nu"}, turn=(4, 2)), mol("[Br-:3]", "Br⁻", {3: "lg"})],
             [(4, 2), ((2, 3), 3)], say="N의 전자쌍이 C로 들어가는 동안 C–Br 결합 전자는 Br이 가지고 떠난다. 한 단계이고 중간체가 없다",
             stereo="(S)→(R) 반전", name="SN2",
             why="C–Br을 끊으려면 전자쌍이 Br의 정반대쪽으로 들어가야 한다. DMF는 Na⁺만 붙잡아 N₃⁻가 빠르다")]),

    mech("T01-m02", "카보닐 탄소의 치환: acetyl chloride와 CH₃O⁻", "NaOCH₃", reactions=["r02"], page="207",
         source="사면체 중간체를 거치는 두 단계는 교재 207쪽 그림이다. 화살표와 기질 acetyl chloride, CH₃O⁻는 교재에 없음", steps=[
        step("CH₃O⁻가 C=O의 탄소에 붙음", "첨가",
             [new("[CH3:6][O-:5]", "CH₃O⁻", {5: "nu"}), mol("[CH3:1][C:2](=[O:3])[Cl:4]", "acetyl chloride", {2: "e"}, turn=(2, 4))],
             [mol("[CH3:1][C:2]([O-:3])([Cl:4])[O:5][CH3:6]", "사면체 중간체", {5: "nu"}, turn=TETRA)],
             [(5, 2), ((2, 3), 3)], say="새 C–O 결합이 생기고 C=O의 π 전자쌍은 산소로 올라가 O⁻가 된다. Cl은 아직 붙어 있다",
             why="π 결합이 σ 결합보다 약해서 Cl보다 먼저 자리를 내준다"),
        step("O⁻가 C=O를 되살리며 Cl⁻를 밀어냄", "제거",
             [mol("[CH3:1][C:2]([O-:3])([Cl:4])[O:5][CH3:6]", "사면체 중간체", {3: "nu", 4: "lg"}, turn=TETRA)],
             [mol("[CH3:1][C:2](=[O:3])[O:5][CH3:6]", "methyl acetate"), mol("[Cl-:4]", "Cl⁻", {4: "lg"})],
             [(3, (3, 2)), ((2, 4), 4)], say="O⁻의 전자쌍이 내려와 C=O를 다시 만들고, C–Cl 결합 전자는 Cl이 가지고 떠난다",
             name="첨가-제거", why="Cl⁻(HCl −7)가 CH₃O⁻(CH₃OH 약 15.5)보다 훨씬 약한 염기라 먼저 떠난다")]),

    sn1("T01-m03", "삼차 브로민화물과 물", "[CH3:1][C:2]([CH3:7])([CH3:8])[Br:3]", "t-butyl bromide",
        "[CH3:1][C+:2]([CH3:7])[CH3:8]", "t-butyl 양이온", "[CH3:1][C:2]([CH3:7])([CH3:8])[O+:4]([H:5])[H:6]",
        "[CH3:1][C:2]([CH3:7])([CH3:8])[O:4][H:6]", "t-butyl alcohol", SN1_SRC + "단계는 일반 SN1 메커니즘이다. 곁반응 E1은 OpenStax Organic Chemistry 11.10을 따랐다",
        reactions=["r03"],
        why="탄소의 빈 궤도를 전자쌍이 채운다. 물이 이웃 탄소의 H⁺를 떼면 알켄이 된다(곁반응 E1)"),
]
for _id, _side, _ox, _name, _st, _why in [
    ("T01-m04", "Br이 있던 쪽의 반대쪽", R_HEX, "(R)-3-methyl-3-hexanol", "평면→(R). 처음과 견주면 배열이 뒤집혔다",
     "양이온은 평면이라 양쪽이 다 열려 있다. 떠나던 Br⁻가 한쪽을 잠시 가려 이쪽이 조금 더 많을 때가 많다"),
    ("T01-m05", "Br이 있던 쪽", S_HEX, "(S)-3-methyl-3-hexanol", "평면→(S). 처음과 견주면 배열이 그대로다",
     "양이온은 평면이라 물이 이쪽으로도 들어온다. 반대쪽 생성물과 섞여 나오므로 입체가 섞인다"),
]:
    mechanisms.append(sn1(
        _id, f"SN1의 입체: 물이 {_side}에서 붙을 때", S_HEX.format("[Br:3]"), "(S)-3-bromo-3-methylhexane", PLANE, "평면인 삼차 양이온",
        _ox.format("[O+:4]([H:5])[H:6]"), _ox.format("[O:4][H:6]"), _name,
        SN1_SRC + "기질은 입체를 보려고 정했다. 입체가 섞이고 반전이 0–20% 더 많다는 것은 OpenStax Organic Chemistry 11.4를 따랐다",
        stereo=("(S)→평면", _st), why=_why))

# 자동 배치는 사슬이 엇갈려 탄소가 하나 더 있는 것처럼 보인다 → 두 N 사이에 다리 셋을 나란히 놓는다
CRYPTAND = "[N:1]1([CH2:21][CH2:22][O:23][CH2:24][CH2:25][O:26][CH2:27][CH2:28][N:2]2[CH2:11][CH2:12][O:13][CH2:14][CH2:15][O:16][CH2:17][CH2:18]1)[CH2:31][CH2:32][O:33][CH2:34][CH2:35][O:36][CH2:37][CH2:38]2"
CRYPT_XY = {1: (-4.5, -0.56), 2: (4.5, 0.56), 11: (3.5, -0.56), 12: (2.5, 0.56), 13: (1.5, -0.56), 14: (0.5, 0.56), 15: (-0.5, -0.56), 16: (-1.5, 0.56), 17: (-2.5, -0.56), 18: (-3.5, 0.56), 21: (-4.32, 0.93), 22: (-3.66, 2.28), 23: (-2.6, 3.34), 24: (-1.25, 4.0), 25: (0.24, 4.18), 26: (1.7, 3.87), 27: (2.99, 3.1), 28: (3.96, 1.96), 31: (-3.96, -1.96), 32: (-2.99, -3.1), 33: (-1.7, -3.87), 34: (-0.24, -4.18), 35: (1.25, -4.0), 36: (2.6, -3.34), 37: (3.66, -2.28), 38: (4.32, -0.93)}

cards = {
    "이탈기": ("이탈기가 떠난 뒤: 초록은 전자쌍을 떠안은 원자", [
        mol("[I-:1]", "I⁻", {1: "lg"}), mol("[Br-:1]", "Br⁻", {1: "lg"}), mol("[Cl-:1]", "Cl⁻", {1: "lg"}),
        mol("[O-:1]C(=O)c1ccc([N+](=O)[O-])cc1", "p-nitrobenzoate", {1: "lg"}),
        mol("[O-:1]S(=O)(=O)C(F)(F)F", "triflate", {1: "lg"}), mol("[O-:1]S(=O)(=O)C", "mesylate", {1: "lg"}),
        mol("[O-:1]S(=O)(=O)c1ccc(C)cc1", "tosylate", {1: "lg"}),
        mol("[O-:1]S(=O)(=O)c1ccc([N+](=O)[O-])cc1", "nosylate", {1: "lg"})]),
    "용매": ("극성 비양성자성 용매: O–H, N–H가 없다", [
        mol("CN(C)C=O", "DMF"), mol("CS(C)=O", "DMSO"), mol("CN(C)P(=O)(N(C)C)N(C)C", "HMPA"),
        mol("CN1CCCC1=O", "N-methylpyrrolidinone")]),
    "첨가제": ("양이온을 붙잡거나 짝을 바꾸는 첨가제", [
        mol("C1COCCOCCOCCOCCOCCO1", "18-crown-6"), mol("C1CCC2OCCOCCOC3CCCCC3OCCOCCOC2C1", "dicyclohexano-18-crown-6"),
        mol(CRYPTAND, "[2.2.2]cryptand", turn=CRYPT_XY), mol("CCCC[N+](CCCC)(CCCC)CCCC", "tetrabutylammonium")]),
}

THEME = dict(id="T01", name="치환의 요인: 기질·이탈기·용매·친핵체", section="4.1", pages="207-211",
             reactions=reactions, left_out=left_out, mechanisms=mechanisms, concepts=concepts, facts=facts, cells=cells,
             nodes=nodes, compare=compare, cards=cards)
