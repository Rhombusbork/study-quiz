"""T1 치환의 요인: 기질의 입체·이탈기·용매·친핵성 (4.1, 책 207-211쪽).
반응 그림은 207쪽 1장뿐이고 나머지 내용은 표와 본문이다. 표는 BOOK 에 옮겨 적었다(원본 스캔과 한 칸씩 대조).
상대 속도와 pKa 는 BOOK·note 에만 적는다. quiz=False 인 줄의 숫자는 문항에 쓰지 않는다."""
from schema import mol, rxn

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

mechanisms, concepts, facts, cells, nodes, compare = [], [], [], [], {}, []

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
