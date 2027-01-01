"""T5 기타 친핵체: 시아노·황·인·nitrite 치환 (4.2.4, 책 233-236쪽).
그림 9장(p121b_fig1 · n234a 3장 · n235b 3장 · p122a 2장). 수율은 note 에만 적는다.
단계와 화살표는 b·c 단계에서 mechanisms 로 따로 적는다."""
from schema import mol, rxn

# (4E,6E)-옥타-4,6-다이엔-1-일 토실레이트 (책 그림: CH₃-CH=CH-CH=CH-CH₂CH₂CH₂-OTs, 사슬 꼭짓점을 세어 확인)
DIENE_OTS = "C/C=C/C=C/CCCOS(=O)(=O)c1ccc(C)cc1"
DIENE_SPH = "C/C=C/C=C/CCCSc1ccccc1"
# thymidine 과 그 5′-dibenzyl phosphate (책 그림의 쐐기를 따름)
THYMIDINE = "Cc1cn([C@H]2C[C@H](O)[C@@H](CO)O2)c(=O)[nH]c1=O"
THY_P = "Cc1cn([C@H]2C[C@H](O)[C@@H](COP(=O)(OCc3ccccc3)OCc3ccccc3)O2)c(=O)[nH]c1=O"

reactions = [
    # ── (1) 시아노기 치환: 탄소를 하나 늘리는 길 ──
    rxn("r01", "233", "ClCc1ccccc1", "NaCN", "N#CCc1ccccc1", cond="H₂O, EtOH, 환류 4 h", fig="p121b_fig1",
        note="80-90%. benzyl cyanide. 수용성 알코올에서 할로젠화물과 cyanide 염을 가열하는 것이 기본 조건(본문). "
             "benzyl 자리라 치환이 잘 된다"),
    rxn("r02", "233", "ClCCCBr", "KCN", "N#CCCCCl", cond="H₂O, EtOH, 환류 1.5 h", fig="p121b_fig1",
        note="40-50%. 브로민화물 쪽만 바뀌고 염화물은 남는다 — 이탈기 차이로 한쪽만 치환하는 예"),
    rxn("r03", "233", "CC(C)=CCCC(C)CCBr", "KCN", "CC(C)=CCCC(C)CCC#N", cond="H₂O, EtOH, 환류 1.5 h",
        fig="p121b_fig1",
        note="나이트릴을 거쳐 몇 단계 뒤 phytol 로 간다(책 그림의 ⇉). 이중결합은 건드리지 않는다"),
    rxn("r04", "233", "O=C(O)CCl", "i) NaHCO₃  ii) KCN", "N#CCC(=O)O", fig="p121b_fig1",
        note="cyanoacetic acid. KCN 과 바로 반응시키면 격렬해서 나오는 열에 탈카복시화되므로 NaHCO₃로 염을 만든 뒤 반응한다(본문). "
             "두 단계로 나누는 까닭이 수율이 아니라 발열 제어인 예"),
    rxn("r05", "234", "CCCCCl", "NaCN", "CCCCC#N", cond="DMSO, 90-160 ℃", fig="n234a_fig1",
        note="93%. 극성 비양성자성 용매에서 훨씬 빠르다. 본문은 일차 alkyl chloride 가 DMSO 120-140 ℃에서 1시간 안에 바뀐다고 적는다"),
    rxn("r06", "234", "CCCCCCCCCl", "NaCN, hexadecyltributylphosphonium bromide",
        "CCCCCCCCC#N", cond="H₂O, decane, 105 ℃, 2 h", fig="n234a_fig1",
        note="95%. cyanide 염은 유기용매에 잘 안 녹으므로 상이동 촉매(또는 18-crown-6)로 물 층의 CN⁻를 유기층으로 나른다",
        warn="그림의 촉매는 C₆H₃₃P(C₄H₉)₃로 찍혀 있으나 본문의 hexadecyl 이면 C₁₆H₃₃여야 한다(교재 오류 목록 234쪽). 촉매의 사슬 길이는 묻지 않는다"),
    rxn("r07", "234", "Brc1ccccc1", "CuCN, pyridine 또는 quinoline", "N#Cc1ccccc1", cond="200 ℃",
        note="본문만(그림 없음). 방향족 할로젠의 친핵성 치환은 매우 어렵지만 이 특수 조건에서는 된다. "
             "4.2 의 sp³ 치환과 달리 같은 S_N2 로 보지 않는다 — 메커니즘은 책에 없다"),
    # ── (2) 황 치환: 친핵성은 세지만 생성물도 친핵체다 ──
    rxn("r08", "234", "CCCBr", "Na₂S", "CCCS", cond="aq. EtOH", fig="n234a_fig2",
        note="SH⁻·S²⁻는 매우 강한 친핵체라 빠르게 반응하지만, 생긴 thiolate 가 다시 할로젠화물을 공격해 "
             "dialkyl sulfide 가 섞이는 것을 피할 수 없다(본문). 수율은 그림에 없다"),
    rxn("r09", "234", "OCCCl", "CH₃SNa", "CSCCO", cond="aq. EtOH", fig="n234a_fig2",
        note="75-80%. alkylthiolate 를 미리 만들어 쓰면 생성물이 sulfide 라 더 알킬화되지 않는다(중성 S 는 친핵성이 남지만 느리다)"),
    rxn("r10", "234", DIENE_OTS, "PhSH, NaOCH₃", DIENE_SPH, cond="CH₃OH", fig="n234a_fig2",
        note="94%. 토실레이트를 이탈기로 쓴 예. 염기가 PhSH 를 thiolate 로 만들고, 두 이중결합은 그대로 남는다(E 배열). "
             "할로젠화 알킬이 커지면 물에 안 녹아 상이동 촉매가 필요하기도 하다(본문)"),
    rxn("r11", "234", "*CBr", "thiourea", "*CSC(N)=[NH2+]", fig="n234a_fig3",
        note="A(thiouronium 이온, 책 그림처럼 양전하를 N 에 적었다). 중성 thiourea 의 황이 공격하고, 생성물은 양전하를 띤 S 라 더 이상 친핵체가 아니다 — "
             "dialkyl sulfide 가 섞이는 문제를 푸는 방법"),
    rxn("r12", "234", "*CSC(N)=[NH2+]", "NaOH, H₂O", "*CS", fig="n234a_fig3",
        note="염기성 수용액으로 가수분해하면 thiol 만 나온다(urea 가 떨어진다). 그림 오른쪽 아래가 조금 가려져 있으나 본문이 thiol 이라고 적는다"),
    rxn("r13", "235", "CSC", "CH₃I", "C[S+](C)C.[I-]", cond="25 ℃, 12-16 h", fig="n235b_fig1",
        note="trimethylsulfonium iodide. 황의 고립전자쌍은 산소와 달리 알킬화된다 — sulfonium 염. 산소 쪽(ether)은 이렇게 되지 않는다(본문)"),
    rxn("r14", "235", "CN1CCCC1=S", "CH₃I", "CSC1=[N+](C)CCC1.[I-]", cond="25 ℃, 12 h", fig="n235b_fig1",
        note="N-methylthiopyrrolidone 의 S-메틸화. 티오아마이드도 황 쪽에서 알킬화된다(부드러운 친핵체는 S). "
             "짝이온 I⁻는 CH₃I 에서 온 것으로 적었다(그림의 오른쪽 아래가 잘려 있다)"),
    rxn("r15", "235", "CS(C)=O", "CH₃I", "C[S+](C)(C)=O.[I-]", cond="25 ℃, 72 h", fig="n235b_fig2",
        note="trimethylsulfoxonium iodide. 산소가 전자를 끌어 친핵성이 줄어든 sulfoxide 도 황 쪽에서 알킬화된다. "
             "다만 72시간 — 느려진 것을 시간으로 읽는다(r13 은 12-16시간)"),
    # ── (3) 인 치환: 중성 인화합물이 좋은 친핵체 ──
    rxn("r16", "235", "c1ccc(P(c2ccccc2)c2ccccc2)cc1", "CH₃Br", "C[P+](c1ccccc1)(c1ccccc1)c1ccccc1.[Br-]",
        cond="rt, 2 days", fig="n235b_fig3",
        note="phosphonium 염. 삼차 인화합물은 중성인데도 좋은 친핵체다(3주기 원소라 부드럽고 분극이 크다). "
             "이 염은 3장의 Wittig 시약으로 쓰인다"),
    rxn("r17", "235", "CC(C)OP(OC(C)C)OC(C)C", "CH₃I", "CC(C)OP(C)(=O)OC(C)C", fig="n235b_fig3",
        note="Arbuzov 반응. 인이 CH₃I 를 공격해 phosphonium 중간체가 되고, 떨어져 나온 I⁻가 i-Pr 을 공격해 "
             "isopropyl iodide(CC(C)I)와 phosphonate 가 된다 — 치환이 두 번 일어나는 것이 요점"),
    rxn("r18", "236", THYMIDINE, "PPh₃, DEAD, (PhCH₂O)₂P(O)OH", THY_P, fig="p122a_fig1",
        note="47%. Mitsunobu 조건. thymidine 의 5′-OH 가 PPh₃ 쪽에 붙어 이탈기가 되고, dibenzyl phosphate 음이온이 그 일차 탄소를 공격한다"
             "(책 그림의 화살표). 일차 OH 만 바뀌고 3′-OH 는 남는다. 부산물 Ph₃P=O",
        warn="본문은 5-hydroxy기라 적었으나 바른 표기는 5′-hydroxy기(교재 오류 목록 235쪽). 표기는 묻지 않는다"),
    # ── (4) nitrite 치환: 두 자리가 다 친핵체인 음이온 ──
    rxn("r19", "236", "CCCCBr", "AgNO₂", "CCCC[N+](=O)[O-]", cond="ether", fig="p122a_fig2",
        note="70%(다른 생성물은 butyl nitrite 15%). nitrite 이온은 N 과 O 가 모두 친핵체라(ambident) 두 생성물이 같이 나온다. "
             "일차 할로젠화물에서는 N 쪽(nitro)이 앞선다",
        warn="그림의 시약은 AgNO₃로 찍혀 있으나 아질산 이온을 내는 AgNO₂여야 한다(교재 오류 목록 236쪽). 시약의 산화수는 묻지 않는다"),
    rxn("r20", "236", "CC(C)Br", "AgNO₂", "CC(C)[N+](=O)[O-]", cond="ether", fig="p122a_fig2",
        note="20%(isopropyl nitrite 30%). 이차가 되면 nitro 쪽이 줄고 O 쪽이 늘어난다",
        warn="r19 와 같은 AgNO₃/AgNO₂ 오식"),
    rxn("r21", "236", "CC(C)(C)Br", "AgNO₂", "CC(C)(C)ON=O", cond="ether", fig="p122a_fig2",
        note="60%. 삼차에서는 nitro 화합물이 나오지 않고 nitrite 에스터만 나온다 — 부피가 큰 자리에서는 전하가 퍼진 O 쪽으로 붙는다",
        warn="r19 와 같은 AgNO₃/AgNO₂ 오식"),
    rxn("r22", "236", "*CBr", "NaNO₂", "*C[N+](=O)[O-]", cond="DMF 또는 DMSO",
        note="본문만. 극성 비양성자성 용매를 쓰면 nitro 쪽 비율이 올라간다",
        warn="책은 'nitrite 의 비율을 50%까지 높인다'고 적지만, 외부 자료는 NaNO₂/DMF 가 할로젠을 nitro 로 바꾸는 조건(Kornblum)이라 한다"
             "(교재 오류 목록 236쪽, RSC Adv. 2015 c5ra14798k). 어느 쪽이 느는지는 묻지 않는다"),
]

left_out = [
    ("p121b_fig2", "233쪽 위, 4.2.3 락탐의 O-알킬화 그림이라 T4 에서 다뤘다"),
]

cards = {
    "두자리_친핵체": ("자리가 둘인 친핵체: 어느 원자가 공격하느냐로 생성물이 갈린다", [
        mol("[C-:1]#[N:2]", "cyanide 이온 — 탄소와 질소 양쪽에 고립전자쌍", {1: "nu", 2: "nu"}),
        mol("*C[C:1]#N", "탄소로 붙으면 나이트릴 (탄소가 하나 는다)"),
        mol("*C[N+:1]#[C-]", "질소로 붙으면 아이소나이트릴 (부산물)"),
        mol("[O:1]=[N:2][O-:3]", "nitrite 이온 — 질소와 산소가 모두 공격한다", {2: "nu", 3: "nu"}),
        mol("*C[N+:2](=O)[O-]", "질소로 붙으면 나이트로 화합물 (일차에서 70%)"),
        mol("*C[O:3][N:2]=O", "산소로 붙으면 아질산 에스터 (삼차에서 60%)"),
    ]),
    "황의_길": ("황: 붙고 나서도 친핵체인가가 갈림길이다", [
        mol("[SH-:1]", "HS⁻ — 표 4.2 에서 가장 센 친핵체 (n = 5.1)", {1: "nu"}),
        mol("*C[SH:1]", "thiol — 염기를 만나면 다시 친핵체가 된다", {1: "nu"}),
        mol("*C[S:1]C*", "dialkyl sulfide — 섞여 나오는 부산물", {1: "nu"}),
        mol("N[C:2](=[S:1])N", "thiourea — 중성 황이 공격한다", {1: "nu"}),
        mol("*C[S+:1]=[C:2](N)N", "thiouronium 이온 — 양전하라 더는 공격하지 않는다"),
        mol("C[S+:1](C)C", "sulfonium 염 — 중성 sulfide 도 CH₃I 에 알킬화된다"),
    ]),
    "인의_길": ("인: 중성인데도 좋은 친핵체", [
        mol("C[P:1](C)C", "삼차 인화합물 — 중성인데도 공격한다 (R 자리에 알킬·아릴·OR)", {1: "nu"}),
        mol("C[P+:1](C)(C)C", "phosphonium 염 — PPh₃ + CH₃Br 의 생성물, 3장의 Wittig 시약"),
        mol("CO[P:1](OC)OC", "phosphite — Arbuzov 반응의 출발물"),
        mol("CO[P:1](C)=O", "phosphonate — I⁻ 가 OCH₃ 의 탄소를 다시 공격한 결과"),
    ]),
}

THEME = dict(id="T05", name="기타 친핵체: 시아노·황·인·nitrite", section="4.2.4", pages="233-236",
             reactions=reactions, left_out=left_out, mechanisms=[], concepts=[], facts=[], cells=[],
             nodes={}, compare=[], cards=cards)
