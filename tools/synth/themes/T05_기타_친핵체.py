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
        note="95%. cyanide 염은 유기용매에 잘 안 녹으므로 상이동 촉매(또는 18-crown-6)로 물 층의 CN⁻를 유기층으로 나른다. "
             "그림의 C₆H₃₃P(C₄H₉)₃는 오식이고 본문의 hexadecyl 이 C₁₆H₃₃이다(교재 오류 목록 234쪽). 촉매의 사슬 길이는 묻지 않는다"),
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
    rxn("r18", "236", THYMIDINE, "PPh₃, DEAD, dibenzyl phosphate", THY_P, fig="p122a_fig1",
        note="47%. Mitsunobu 조건. thymidine 의 5′-OH 가 PPh₃ 쪽에 붙어 이탈기가 되고, dibenzyl phosphate 음이온이 그 일차 탄소를 공격한다"
             "(책 그림의 화살표). 일차 OH 만 바뀌고 3′-OH 는 남는다. 부산물 Ph₃P=O. "
             "본문의 5-hydroxy기는 5′-hydroxy기의 오식(교재 오류 목록 235쪽)"),
    # ── (4) nitrite 치환: 두 자리가 다 친핵체인 음이온 ──
    rxn("r19", "236", "CCCCBr", "AgNO₂", "CCCC[N+](=O)[O-]", cond="ether", fig="p122a_fig2",
        note="70%(다른 생성물은 butyl nitrite 15%). nitrite 이온은 N 과 O 가 모두 친핵체라(ambident) 두 생성물이 같이 나온다. "
             "일차 할로젠화물에서는 N 쪽(nitro)이 앞선다. "
             "그림의 AgNO₃는 AgNO₂의 오식: 본문이 '금속의 아질산'이라 하고 Meyer 합성도 은 아질산염을 쓴다(교재 오류 목록 236쪽). AgNO₃와 AgNO₂를 가르는 문항은 내지 않는다"),
    rxn("r20", "236", "CC(C)Br", "AgNO₂", "CC(C)[N+](=O)[O-]", cond="ether", fig="p122a_fig2",
        note="20%(isopropyl nitrite 30%). 이차가 되면 nitro 쪽이 줄고 O 쪽이 늘어난다. r19 와 같은 오식"),
    rxn("r21", "236", "CC(C)(C)Br", "AgNO₂", "CC(C)(C)ON=O", cond="ether", fig="p122a_fig2",
        note="60%. 삼차에서는 nitro 화합물이 나오지 않고 nitrite 에스터만 나온다 — 부피가 큰 자리에서는 전하가 퍼진 O 쪽으로 붙는다. r19 와 같은 오식"),
    rxn("r22", "236", "*CBr", "NaNO₂", "*C[N+](=O)[O-]", cond="DMF 또는 DMSO",
        note="본문만. 극성 비양성자성 용매를 쓰면 nitro 쪽 비율이 올라간다",
        warn="책은 'nitrite 의 비율을 50%까지 높인다'고 적지만, 외부 자료는 NaNO₂/DMF 가 할로젠을 nitro 로 바꾸는 조건(Kornblum)이라 한다"
             "(교재 오류 목록 236쪽, RSC Adv. 2015 c5ra14798k). 어느 쪽이 느는지는 묻지 않는다"),
]

# -- 메커니즘 --------------------------------------------------------------
from schema import cell, mech, step, table   # noqa: E402


def new(smi, label="", roles=None, turn=None):
    return mol(smi, label, roles, turn, reagent=True)


PH3 = "(c1ccccc1)(c1ccccc1)c1ccccc1"
IPR = "[O:2][CH:3]([CH3:4])[CH3:5]"                      # Arbuzov 에서 다시 공격받는 isopropoxy
BNO = "(OCc1ccccc1)OCc1ccccc1"
PH3B = "(c5ccccc5)(c6ccccc6)c7ccccc7"      # THY5 안에 넣을 때 (고리 번호 겹침 막기)
BNO2 = "(OCc5ccccc5)OCc6ccccc6"                           # dibenzyl
THY5 = "Cc1cn([C@H]2C[C@H](O)[C@@H]({X})O2)c(=O)[nH]c1=O"   # thymidine, 5′ 자리만 번호를 붙인다

mechanisms = [
    mech("T05-m01", "시아노기 치환: 탄소를 하나 늘린다", "NaCN", cond="H₂O, EtOH, 환류",
         reactions=["r01"], page="233",
         source="교재에 없음: 233쪽은 반응식만 싣는다. 단계는 일반 SN2 다", steps=[
        step("CN⁻ 의 탄소가 benzyl 탄소를 공격", "SN2",
             [mol("[CH2:1]([Cl:2])c1ccccc1", "benzyl chloride", {1: "e", 2: "lg"}, turn=(1, 2)),
              new("[C-:3]#[N:4]", "CN⁻ (NaCN)", {3: "nu"})],
             [mol("[CH2:1](c1ccccc1)[C:3]#[N:4]", "benzyl cyanide"), mol("[Cl-:2]", "Cl⁻", {2: "lg"})],
             [(3, 1), ((1, 2), 2)], say="탄소 음이온이 C–Cl 반대쪽에서 들어오고 Cl⁻ 가 떠난다",
             why="붙은 탄소는 나이트릴이 되어 사슬이 하나 길어진다. 4장의 치환 가운데 탄소 골격을 키우는 길은 드물다(엔올 음이온으로 키우는 길은 2장). 질소로 붙은 아이소나이트릴은 부산물이다")]),

    mech("T05-m02", "같은 CN⁻ 가 질소로 붙으면 (부산물 아이소나이트릴)", "NaCN", page="233",
         source="교재에 없음: 교재는 부산물을 적지 않는다. 자리가 둘인 친핵체라 두 길이 있다는 것은 "
                "https://en.wikipedia.org/wiki/Kolbe_nitrile_synthesis 를 따랐다. 기질은 앞 문제와 같은 benzyl chloride 다", steps=[
        step("CN⁻ 의 질소가 공격", "SN2",
             [mol("[CH2:1]([Cl:2])c1ccccc1", "benzyl chloride", {1: "e", 2: "lg"}, turn=(1, 2)),
              new("[C-:3]#[N:4]", "CN⁻ — 질소에도 고립전자쌍이 있다", {4: "nu"})],
             [mol("[CH2:1](c1ccccc1)[N+:4]#[C-:3]", "benzyl isocyanide (부산물)"), mol("[Cl-:2]", "Cl⁻", {2: "lg"})],
             [(4, 1), ((1, 2), 2)], say="질소가 들어오면 탄소가 음전하를 지고 남는 아이소나이트릴이 된다",
             why="어느 자리로 붙을지는 짝이온과 용매가 정한다. 자유로운 CN⁻ 가 많으면 탄소 쪽(나이트릴)이 앞선다")]),

    mech("T05-m03", "Na₂S 로 thiol 을 만들면 왜 sulfide 가 섞이는가", "Na₂S", cond="aq. EtOH",
         reactions=["r08"], page="234",
         source="교재에 없음: 234쪽 본문은 'dialkyl sulfide 가 생성되는 것을 피할 수 없다'고만 적는다. 단계는 SN2 두 번이다. 물에서 S²⁻ 가 거의 HS⁻ 로 있다는 것은 https://doi.org/10.1039/C8CC00187A (검색 요약으로 봄)",
         also="S²⁻ 대신 HS⁻ 로 공격하고 생긴 thiol 이 H⁺ 를 잃는 그림 (물에서는 S²⁻ 가 거의 HS⁻ 로 있습니다)", steps=[
        step("S²⁻ 가 일차 탄소를 공격", "SN2",
             [mol("[CH3:1][CH2:2][CH2:3][Br:4]", "1-bromopropane", {3: "e", 4: "lg"}, turn=(3, 4)),
              new("[S-2:5]", "S²⁻ (Na₂S)", {5: "nu"})],
             [mol("[CH3:1][CH2:2][CH2:3][S-:5]", "propanethiolate", {5: "nu"}), mol("[Br-:4]", "Br⁻", {4: "lg"})],
             [(5, 3), ((3, 4), 4)], say="황이 C–Br 반대쪽에서 들어오고 Br⁻ 가 떠난다",
             why="HS⁻ 는 표 4.2 에서 가장 센 친핵체다(n = 5.1). 문제는 생성물도 친핵체라는 데 있다"),
        step("생긴 thiolate 가 남은 할로젠화물을 또 공격", "SN2",
             [mol("[CH3:1][CH2:2][CH2:3][S-:5]", "propanethiolate", {5: "nu"}),
              new("[CH3:11][CH2:12][CH2:13][Br:14]", "또 다른 1-bromopropane", {13: "e", 14: "lg"}, turn=(13, 14))],
             [mol("[CH3:1][CH2:2][CH2:3][S:5][CH2:13][CH2:12][CH3:11]", "dipropyl sulfide (부산물)"),
              mol("[Br-:14]", "Br⁻", {14: "lg"})],
             [(5, 13), ((13, 14), 14)], say="두 번째 치환이 일어나 sulfide 가 된다",
             why="테마 4 에서 아민이 거듭 알킬화되던 것과 같은 문제다. 친핵체를 아주 많이 넣어도 완전히 막지는 못한다")]),

    mech("T05-m04", "Thiourea 를 거쳐 thiol 만 얻기", "i) thiourea  ii) NaOH, H₂O  iii) H₃O⁺",
         reactions=["r11", "r12"], page="234",
         source="교재에 없음: 234쪽은 반응식 두 개만 싣는다. 기질은 R 대신 1-bromobutane 으로 정했고, "
                "가수분해를 부가-제거로 나눈 것과 마지막 산 처리는 보탠 것이다 "
                "(thiolate 와 urea 가 나온다는 결과는 https://en.wikipedia.org/wiki/Thiourea . 부가-제거라는 순서는 그 자료에 없고, 염기에서 제거-부가로 간다는 논문 제목도 있어 순서는 확정하지 못했다)",
         also="양성자 이동 단계들을 묶어 세 단계로 그린 그림", steps=[
        step("중성 thiourea 의 황이 공격", "SN2",
             [mol("[CH3:11][CH2:12][CH2:13][CH2:14][Br:15]", "1-bromobutane", {14: "e", 15: "lg"}, turn=(14, 15)),
              new("[NH2:1][C:4](=[S:5])[NH2:6]", "thiourea — 황이 친핵체다", {5: "nu"})],
             [mol("[NH2:1][C:4]([NH2:6])=[S+:5][CH2:14][CH2:13][CH2:12][CH3:11]", "S 에 양전하가 있는 꼴"),
              mol("[Br-:15]", "Br⁻", {15: "lg"})],
             [(5, 14), ((14, 15), 15)], say="황의 고립전자쌍이 탄소를 공격하고 Br⁻ 가 떠난다",
             why="음전하가 없어도 황은 넉넉한 친핵체다. C=S 가 남아 있어 양전하는 곧 질소로 옮겨 간다"),
        step("양전하가 질소로 옮겨 감", "공명",
             [mol("[NH2:1][C:4]([NH2:6])=[S+:5][CH2:14][CH2:13][CH2:12][CH3:11]", "S 에 양전하가 있는 꼴", {1: "nu"})],
             [mol("[NH2+:1]=[C:4]([NH2:6])[S:5][CH2:14][CH2:13][CH2:12][CH3:11]", "thiouronium 이온")],
             [(1, (1, 4)), ((4, 5), 5)], say="질소의 고립전자쌍이 C=N 을 만들고 C=S 는 단일결합이 된다",
             why="책 그림이 양전하를 질소에 적은 까닭이다. 어느 쪽으로 그려도 같은 이온이고, "
                 "중요한 것은 황이 더는 친핵체가 아니라는 점이다"),
        step("OH⁻ 가 C=N⁺ 의 탄소를 공격", "카보닐 식 부가",
             [mol("[NH2+:1]=[C:4]([NH2:6])[S:5][CH2:14][CH2:13][CH2:12][CH3:11]", "thiouronium 이온", {4: "e"}),
              new("[O-:20][H:21]", "OH⁻ (NaOH)", {20: "nu"})],
             [mol("[NH2:1][C:4]([NH2:6])([S:5][CH2:14][CH2:13][CH2:12][CH3:11])[O:20][H:21]", "사면체 중간체")],
             [(20, 4), ((4, 1), 1)], say="산소가 탄소에 붙고 C=N⁺ 전자쌍은 질소로 올라간다",
             why="양전하를 띤 탄소라 물이나 OH⁻ 를 쉽게 받아들인다"),
        step("OH⁻ 가 O–H 를 가져감", "양성자 이동",
             [mol("[NH2:1][C:4]([NH2:6])([S:5][CH2:14][CH2:13][CH2:12][CH3:11])[O:20][H:21]", "사면체 중간체", {21: "h"}),
              new("[O-:30][H:31]", "또 다른 OH⁻", {30: "nu"})],
             [mol("[NH2:1][C:4]([NH2:6])([S:5][CH2:14][CH2:13][CH2:12][CH3:11])[O-:20]", "alkoxide 중간체", {20: "nu"}),
              mol("[H:21][O:30][H:31]", "H₂O", {21: "h"})],
             [(30, 21), ((20, 21), 20)], say="염기성 수용액이라 O–H 가 떨어진다",
             pka="알코올 약 16 · 물 14. 조금만 넘어가도 다음 단계가 빨라 앞으로 간다"),
        step("C=O 가 생기며 thiolate 가 떨어져 나감", "제거",
             [mol("[NH2:1][C:4]([NH2:6])([S:5][CH2:14][CH2:13][CH2:12][CH3:11])[O-:20]", "alkoxide 중간체",
                  {20: "nu", 5: "lg"})],
             [mol("[NH2:1][C:4](=[O:20])[NH2:6]", "urea"),
              mol("[S-:5][CH2:14][CH2:13][CH2:12][CH3:11]", "butanethiolate", {5: "lg"})],
             [(20, (20, 4)), ((4, 5), 5)], say="산소가 전자쌍을 밀어 C=O 를 만들고 C–S 가 끊긴다",
             why="황이 여기서 이탈기로 빠져나온다. 남는 것은 urea 라 다시 알킬화에 끼어들지 않는다"),
        step("산으로 처리해 thiol 을 얻음", "양성자 이동",
             [mol("[S-:5][CH2:14][CH2:13][CH2:12][CH3:11]", "butanethiolate", {5: "nu"}),
              new("[H:41][O+:40]([H:42])[H:43]", "H₃O⁺ (산 처리)", {41: "h"})],
             [mol("[H:41][S:5][CH2:14][CH2:13][CH2:12][CH3:11]", "butane-1-thiol", {41: "h"}),
              mol("[O:40]([H:42])[H:43]", "H₂O")],
             [(5, 41), ((40, 41), 40)], say="thiolate 가 H⁺ 를 받아 thiol 이 된다",
             pka="thiol 약 10.5 · H₃O⁺ 0. 염기성 그대로 두면 thiolate 로 남는다")]),

    mech("T05-m05", "중성 황도 알킬화된다", "CH₃I", cond="25 ℃, 12-16 h",
         reactions=["r13"], page="235",
         source="교재에 없음: 235쪽은 반응식만 싣는다. 단계는 일반 SN2 다", steps=[
        step("sulfide 의 고립전자쌍이 CH₃I 를 공격", "SN2",
             [mol("[CH3:1][S:2][CH3:3]", "dimethyl sulfide", {2: "nu"}),
              new("[CH3:4][I:5]", "CH₃I", {4: "e", 5: "lg"}, turn=(4, 5))],
             [mol("[CH3:1][S+:2]([CH3:3])[CH3:4]", "trimethylsulfonium 이온"), mol("[I-:5]", "I⁻", {5: "lg"})],
             [(2, 4), ((4, 5), 5)], say="황이 탄소를 공격하고 I⁻ 가 떠난다",
             why="같은 자리의 ether 산소는 이렇게 되지 않는다. 3주기의 황은 전자구름이 잘 찌그러져 "
                 "중성이어도 친핵체로 일한다. 산소가 붙은 sulfoxide 도 같은 길로 가지만 72시간이 걸린다(235쪽)")]),

    mech("T05-m06", "중성 인화합물의 알킬화 (Wittig 시약 만들기)", "CH₃Br", cond="rt, 2 days",
         reactions=["r16"], page="235",
         source="교재에 없음: 235쪽은 반응식만 싣는다. 단계는 일반 SN2 다", steps=[
        step("PPh₃ 의 고립전자쌍이 CH₃Br 을 공격", "SN2",
             [mol(f"[P:1]{PH3}", "PPh₃", {1: "nu"}),
              new("[CH3:2][Br:3]", "CH₃Br", {2: "e", 3: "lg"}, turn=(2, 3))],
             [mol(f"[CH3:2][P+:1]{PH3}", "methyltriphenylphosphonium"), mol("[Br-:3]", "Br⁻", {3: "lg"})],
             [(1, 2), ((2, 3), 3)], say="인이 탄소를 공격하고 Br⁻ 가 떠난다",
             why="인도 3주기 원소라 중성인데 좋은 친핵체다. 이 염을 염기로 처리하면 3장의 Wittig 시약이 된다")]),

    mech("T05-m07", "Arbuzov 반응: phosphite 로 phosphonate 만들기", "CH₃I", reactions=["r17"], page="235",
         source="교재 235쪽 그림이 둘째 단계의 화살표(I⁻ 가 isopropyl 을 공격)를 그린다. 첫 단계는 보탠 것이다. "
                "두 단계 모두 SN2 라는 근거는 https://en.wikipedia.org/wiki/Michaelis%E2%80%93Arbuzov_reaction 다", steps=[
        step("인이 CH₃I 를 공격", "SN2",
             [mol(f"[P:1]({IPR})OC(C)C)OC(C)C".replace(")OC(C)C)OC(C)C", ")(OC(C)C)OC(C)C"),
                  "triisopropyl phosphite", {1: "nu"}),
              new("[CH3:10][I:11]", "CH₃I", {10: "e", 11: "lg"}, turn=(10, 11))],
             [mol(f"[CH3:10][P+:1]({IPR})(OC(C)C)OC(C)C", "phosphonium 중간체"),
              mol("[I-:11]", "I⁻", {11: "lg"})],
             [(1, 10), ((10, 11), 11)], say="중성 인이 메틸 탄소를 공격하고 I⁻ 가 떠난다",
             why="여기까지는 PPh₃ 의 알킬화와 같다. 다른 것은 인에 OR 이 붙어 있다는 점이다"),
        step("떨어져 나온 I⁻ 가 isopropyl 탄소를 공격", "SN2",
             [mol(f"[CH3:10][P+:1]({IPR})(OC(C)C)OC(C)C", "phosphonium 중간체", {3: "e"}),
              mol("[I-:11]", "I⁻", {11: "nu"})],
             [mol("[CH3:10][P:1](=[O:2])(OC(C)C)OC(C)C", "diisopropyl methylphosphonate"),
              mol("[I:11][CH:3]([CH3:4])[CH3:5]", "isopropyl iodide")],
             [(11, 3), ((2, 3), (1, 2))], say="I⁻ 가 isopropyl 의 탄소를 뒤에서 공격하고, C–O 전자쌍은 P=O 가 된다",
             name="Arbuzov 반응",
             why="반응을 끌고 가는 힘은 아주 강한 P=O 결합이다. 삼차 할로젠화물이나 아릴 할로젠화물로는 "
                 "첫 단계가 되지 않는다(교재에 없음)")]),

    mech("T05-m08", "Mitsunobu 조건에서 인산 에스터 만들기", "PPh₃, DEAD, dibenzyl phosphate",
         start="thymidine (5′-OH)", reactions=["r18"], page="236",
         source="교재에 없음: 236쪽 그림은 P⁺–N–N⁻ 중간체와 마지막 공격의 화살표만 싣는다. 양성자가 옮겨 가는 순서는 "
                "https://en.wikipedia.org/wiki/Mitsunobu_reaction 를 따랐다",
         also="알코올의 O 가 인을 먼저 공격하고 나서 H⁺ 를 잃는 그림", steps=[
        step("인이 DEAD 의 질소를 공격", "N=N 에 첨가",
             [new(f"[P:10]{PH3}", "PPh₃", {10: "nu"}), new("CCOC(=O)[N:11]=[N:12]C(=O)OCC", "DEAD", {11: "e"})],
             [mol(f"CCOC(=O)[N:11]([P+:10]{PH3})[N-:12]C(=O)OCC", "P⁺–N–N⁻ 중간체")],
             [(10, 11), ((11, 12), 12)], say="P 가 N 에 붙고 N=N 전자쌍 하나가 다른 N 으로 간다",
             why="인은 양전하를 잘 견디고, 끝에 강한 P=O 를 만들어 반응을 끌고 간다"),
        step("N⁻ 가 인산 다이에스터의 H⁺ 를 가져감", "양성자 이동",
             [new(f"[H:18][O:17][P:16](=[O:19]){BNO}", "dibenzyl phosphate", {18: "h"}),
              mol(f"CCOC(=O)[N:11]([P+:10]{PH3})[N-:12]C(=O)OCC", "P⁺–N–N⁻ 중간체", {12: "nu"})],
             [mol(f"[O-:17][P:16](=[O:19]){BNO}", "인산 음이온 (친핵체)", {17: "nu"}),
              mol(f"CCOC(=O)[N:11]([P+:10]{PH3})[N:12]([H:18])C(=O)OCC", "H 를 받은 중간체", {18: "h"})],
             [(12, 18), ((17, 18), 17)], say="N⁻ 가 염기로 일해 산의 H⁺ 를 받는다",
             pka="인산 다이에스터는 센 산(pKa 1~2 대, 교재에 없음) · DEAD 쪽 질소 음이온은 센 염기다"),
        step("인산 음이온이 thymidine 5′-OH 의 H⁺ 를 가져감", "양성자 이동",
             [new(THY5.format(X="[CH2:2][O:3][H:4]"), "thymidine (5′-OH)", {4: "h"}),
              mol(f"[O-:17][P:16](=[O:19]){BNO}", "인산 음이온", {17: "nu"})],
             [mol(THY5.format(X="[CH2:2][O-:3]"), "5′-alkoxide", {3: "nu"}),
              mol(f"[H:4][O:17][P:16](=[O:19]){BNO}", "dibenzyl phosphate", {4: "h"})],
             [(17, 4), ((3, 4), 3)], say="알코올의 산소가 인을 공격할 수 있게 된다",
             pka="인산 다이에스터 1~2 대 · 알코올 약 16. 아주 조금만 넘어가지만 생긴 alkoxide 를 P⁺ 가 곧바로 붙잡는다",
             why="3′-OH 도 H⁺ 를 잃을 수 있다. 그러나 부피가 큰 P⁺ 에 붙을 때도, 마지막에 뒤에서 공격받을 때도 일차인 5′ 쪽이 훨씬 빠르다"),
        step("5′-alkoxide 가 인을 공격", "인에서의 치환",
             [mol(THY5.format(X="[CH2:2][O-:3]"), "5′-alkoxide", {3: "nu"}),
              mol(f"CCOC(=O)[N:11]([P+:10]{PH3})[N:12]([H:18])C(=O)OCC", "H 를 받은 중간체", {10: "e", 11: "lg"})],
             [mol(THY5.format(X=f"[CH2:2][O:3][P+:10]{PH3B}"), "alkoxyphosphonium 염"),
              mol("CCOC(=O)[N-:11][N:12]([H:18])C(=O)OCC", "질소 음이온", {11: "lg"})],
             [(3, 10), ((10, 11), 11)], say="O–P 결합이 생기고 P–N 이 끊긴다",
             why="이 한 걸음으로 떠날 줄 모르던 5′-OH 가 Ph₃P=O 라는 아주 좋은 이탈기로 바뀐다"),
        step("질소 음이온이 남은 산의 H⁺ 를 가져감", "양성자 이동",
             [mol("CCOC(=O)[N-:11][N:12]([H:18])C(=O)OCC", "질소 음이온", {11: "nu"}),
              mol(f"[H:4][O:17][P:16](=[O:19]){BNO}", "dibenzyl phosphate", {4: "h"})],
             [mol("CCOC(=O)[N:11]([H:4])[N:12]([H:18])C(=O)OCC", "DEAD 가 H 두 개를 받은 것", {4: "h"}),
              mol(f"[O-:17][P:16](=[O:19]){BNO}", "인산 음이온 (친핵체)", {17: "nu"})],
             [(11, 4), ((4, 17), 17)], say="친핵체가 될 인산 음이온이 다시 생긴다",
             pka="인산 다이에스터 1~2 대. 질소에 붙은 H 는 이보다 훨씬 약한 산이라 넘어간다"),
        step("인산 음이온이 5′ 탄소를 뒤에서 공격", "SN2",
             [mol(f"[O-:17][P:16](=[O:19]){BNO}", "인산 음이온", {17: "nu"}),
              mol(THY5.format(X=f"[CH2:2][O:3][P+:10]{PH3B}"), "alkoxyphosphonium 염", {2: "e"})],
             [mol(THY5.format(X=f"[CH2:2][O:17][P:16](=[O:19]){BNO2}"), "thymidine 5′-dibenzyl phosphate (47%)"),
              mol(f"[O:3]=[P:10]{PH3}", "Ph₃P=O (떠나는 쪽)")],
             [(17, 2), ((2, 3), (3, 10))], say="인산 음이온이 들어오고 C–O 전자쌍은 P=O 가 된다",
             name="Mitsunobu 반응", why="공격받는 5′ 탄소는 일차라 뒤에서 들어가기 쉽다. "
                                      "이차인 3′-OH 는 그대로 남는다. 테마 3 의 Mitsunobu 와 뼈대가 같고, "
                                      "들어오는 산이 카복실산 대신 인산일 뿐이다")]),

    mech("T05-m09", "AgNO₂ 와 일차 할로젠화물 (주생성물)", "AgNO₂", cond="ether", reactions=["r19"], page="236",
         source="교재에 없음: 236쪽은 반응식과 수율만 싣는다(그림의 시약 AgNO₃ 는 AgNO₂ 의 오식이다). "
                "단계는 일반 SN2 다", steps=[
        step("NO₂⁻ 의 질소가 일차 탄소를 공격", "SN2",
             [mol("[CH3:11][CH2:12][CH2:13][CH2:14][Br:15]", "1-bromobutane", {14: "e", 15: "lg"}, turn=(14, 15)),
              new("[O:21]=[N:22][O-:23]", "NO₂⁻ (AgNO₂) — 질소와 산소가 모두 친핵체다", {22: "nu"})],
             [mol("[CH3:11][CH2:12][CH2:13][CH2:14][N+:22](=[O:21])[O-:23]", "1-nitrobutane (70%)"),
              mol("[Br-:15]", "Br⁻", {15: "lg"})],
             [(22, 14), ((14, 15), 15)], say="질소의 고립전자쌍이 탄소를 공격하고 Br⁻ 가 떠난다",
             why="막히지 않은 일차 탄소에서는 질소 쪽이 앞선다(236쪽: 70% 대 15%). "
                 "Ag⁺ 가 Br⁻ 를 AgBr 로 붙잡아 반응을 끌고 간다(교재에 없음)")]),

    mech("T05-m10", "같은 AgNO₂ 인데 기질이 삼차라면", "AgNO₂", cond="ether", reactions=["r21"], page="236",
         source="교재에 없음: 236쪽은 반응식과 수율만 싣는다. 삼차라 탄소 양이온을 거치는 길로 그렸다", steps=[
        step("C–Br 이 저절로 끊겨 삼차 탄소 양이온이 됨", "이온화 (SN1)",
             [mol("[CH3:11][C:12]([CH3:13])([CH3:14])[Br:15]", "2-bromo-2-methylpropane", {15: "lg"})],
             [mol("[CH3:11][C+:12]([CH3:13])[CH3:14]", "삼차 탄소 양이온", {12: "e"}),
              mol("[Br-:15]", "Br⁻", {15: "lg"})],
             [((12, 15), 15)], say="결합 전자쌍을 Br 이 가지고 떠난다",
             why="삼차라 양이온이 안정하고, 뒤쪽이 막혀 SN2 로는 공격할 수 없다. Ag⁺ 가 Br⁻ 를 붙잡아 돕는다"),
        step("NO₂⁻ 가 산소 쪽으로 붙음", "양이온 포획",
             [mol("[CH3:11][C+:12]([CH3:13])[CH3:14]", "삼차 탄소 양이온", {12: "e"}),
              new("[O:21]=[N:22][O-:23]", "NO₂⁻", {23: "nu"})],
             [mol("[CH3:11][C:12]([CH3:13])([CH3:14])[O:23][N:22]=[O:21]", "tert-butyl nitrite (60%)")],
             [(23, 12)], say="음전하가 퍼져 있는 산소 쪽이 양이온을 붙잡는다",
             why="막힌 자리라 236쪽 반응식에는 nitrite 만 적혀 있다. 같은 친핵체인데 기질이 생성물을 바꾼다")]),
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

# ── 문항 재료 ── 확인할_것 31·32·34·35 는 묻지 않는다: DMF·DMSO 에서 느는 쪽, thioamide 염의 짝이온, thiouronium 가수분해의
# 중간 단계, 상이동 촉매의 사슬 길이, AgNO₂ 와 AgNO₃ 구별. 다이엔 토실레이트의 사슬 길이(33)와 삼차에서 O 가 붙는 까닭도 묻지 않는다
from schema import concept, fact   # noqa: E402

RXN = {r["id"]: r for r in reactions}


def S(smi):
    return f"[[smi:{smi}]]"


def pics(*w):
    return [(S(s), why) for s, why in w]


def eq(start, above, below="", ask="주로 생기는 것은?"):
    return f"{ask}\n[[rxn:{start}>>?|{above}" + (f"|{below}]]" if below else "]]")


def made(rid, above="", ask="주로 생기는 것은?"):
    """반응 rid 의 생성물을 묻는 반응식."""
    r = RXN[rid]
    return eq(r["start"], above or r["reagent"], r["cond"], ask)


NOTB = "교재에 없음"
WHYNOT = "교재 {}쪽. 까닭은 교재에 없음"
SUB = "교재 {}쪽. 기질은 교재에 없음"
PPH3 = "c1ccc(P(c2ccccc2)c2ccccc2)cc1"
OPPH3 = "O=P(c1ccccc1)(c1ccccc1)c1ccccc1"
BNP = "(OCc8ccccc8)OCc9ccccc9"      # dibenzyl 조각 (고리 번호 겹침 막기)

concepts = [
    concept("c1", "할로젠화 알킬을 CN⁻로 치환하면 탄소 사슬이 하나 길어진다",
            "할로젠화 알킬을 CN⁻로 치환하면 탄소 수는 그대로이고 질소만 붙는다",
            "CN⁻는 주로 탄소로 공격한다. 붙은 탄소는 나이트릴이 되고 카복실산 유도체로 바꿀 수 있다", "233"),
    concept("c2", "상이동 촉매는 유기용매에 잘 녹지 않는 cyanide 염의 CN⁻를 유기층으로 옮겨 준다",
            "상이동 촉매는 물에 잘 녹지 않는 할로젠화 알킬을 수층으로 옮겨 준다",
            "옮겨지는 것은 음이온이다. 큰 양이온이 CN⁻와 짝을 이루어 기질이 있는 유기층으로 데려간다", "233"),
    concept("c3", "Chloroacetic acid는 NaHCO₃로 중화한 뒤 KCN과 반응시켜야 탈카복시화를 막을 수 있다",
            "Chloroacetic acid는 진한 산을 넣은 뒤 KCN과 반응시켜야 탈카복시화를 막을 수 있다",
            "KCN을 바로 넣으면 격렬하게 반응하고, 그 열로 CO₂가 빠진다", "233"),
    concept("c4", "방향족 고리의 할로젠은 무수 CuCN과 200 ℃ 같은 특수 조건에서 CN으로 바뀐다",
            "방향족 고리의 할로젠은 일차 할로젠화 알킬과 같은 조건에서 CN으로 바뀐다",
            "sp² 탄소는 뒤쪽에서 공격할 수 없어 보통의 SN2가 일어나지 않는다", "234"),
    concept("c5", "Na₂S로 thiol을 만들면 생긴 thiolate가 다시 공격해 dialkyl sulfide가 섞인다",
            "Na₂S로 thiol을 만들면 생긴 thiolate는 친핵성이 없어 반응이 한 번에서 멈춘다",
            "황 음이온은 알킬기가 하나 붙은 뒤에도 센 친핵체다. 아민이 거듭 알킬화되는 것과 같은 문제다", "234"),
    concept("c6", "Thiourea를 거치면 첫 알킬화 생성물이 양이온이라 dialkyl sulfide가 생기지 않는다",
            "Thiourea를 거치면 첫 알킬화 생성물이 음이온이라 dialkyl sulfide가 많이 생긴다",
            "Thiouronium 이온은 양전하를 띠어 더는 친핵체로 일하지 못한다. 그 뒤 염기성 수용액으로 가수분해해 thiol을 얻는다", "234"),
    concept("c7", "중성 dialkyl sulfide의 황은 CH₃I로 알킬화되어 sulfonium 염이 된다",
            "중성 dialkyl sulfide의 황은 ether의 산소처럼 CH₃I와 반응하지 않는다",
            "황의 고립전자쌍은 산소의 것보다 느슨해 탄소를 잘 공격한다", "235"),
    concept("c8", "Sulfoxide는 산소가 전자를 끌어 황의 친핵성이 sulfide보다 작다",
            "Sulfoxide는 산소가 전자를 밀어 주어 황의 친핵성이 sulfide보다 크다",
            "그래도 CH₃I와 반응하지만 25 ℃에서 72시간이 걸린다. Sulfide는 12-16시간이다", "235"),
    concept("c9", "PPh₃와 trialkyl phosphite는 전하가 없어도 할로젠화 알킬을 공격하는 좋은 친핵체다",
            "PPh₃와 trialkyl phosphite는 염기로 음이온을 만들어야 할로젠화 알킬을 공격한다",
            "인의 고립전자쌍이 그대로 탄소를 공격한다. 뗄 H도 없다", "235"),
    concept("c10", "Arbuzov 반응에서는 떨어져 나온 할로젠 음이온이 O–알킬의 탄소를 공격해 P=O가 생긴다",
            "Arbuzov 반응에서는 떨어져 나온 할로젠 음이온이 인을 공격해 P–C 결합이 다시 끊긴다",
            "치환이 두 번 일어난다. 첫 번째에 P–C가 생기고 두 번째에 O–C가 끊긴다", "235"),
    concept("c11", "Mitsunobu 조건에서 인산 다이에스터를 쓰면 알코올의 탄소가 인산 음이온의 공격을 받는다",
            "Mitsunobu 조건에서 인산 다이에스터를 쓰면 알코올의 산소가 인산의 인을 공격한다",
            "알코올의 산소는 PPh₃ 쪽 인에 붙어 Ph₃P=O로 떠난다. 인산의 산소가 그 탄소에 새로 붙는다", "235-236"),
    concept("c12", "AgNO₂와의 반응에서 기질이 일차에서 삼차로 갈수록 나이트로 화합물의 비율이 줄어든다",
            "AgNO₂와의 반응에서 기질이 일차에서 삼차로 갈수록 나이트로 화합물의 비율이 늘어난다",
            "교재의 예에서 나이트로는 일차 70%, 이차 20%이고 삼차에서는 아질산 에스터만 60%로 적혀 있다", "236"),
]

facts = [
    # ── ① 변환 ──
    fact("a01", "①", made("r01"), S("N#CCc1ccccc1"), pics(
        ("[C-]#[N+]Cc1ccccc1", "CN⁻가 주로 질소로 공격한다고 봄"),
        ("N#Cc1ccc(CCl)cc1", "벤젠 고리의 H가 치환된다고 봄"),
        ("NCc1ccccc1", "CN⁻를 질소만 넘겨주는 시약으로 봄"),
        ("OCc1ccccc1", "용매인 물이 먼저 치환한다고 봄")),
        "CN⁻의 탄소가 benzyl 탄소를 공격하고 Cl⁻가 떠난다. benzyl cyanide가 80-90%로 나온다", "233", "r01", "c1"),
    fact("a02", "①", made("r02"), S("N#CCCCCl"), pics(
        ("N#CCCCBr", "Cl이 Br보다 좋은 이탈기라고 봄"),
        ("N#CCCCC#N", "이탈기 둘이 같은 속도로 바뀐다고 봄"),
        ("C=CCCl", "CN⁻가 염기로 일해 HBr을 뗀다고 봄"),
        ("[C-]#[N+]CCCCl", "자리는 맞지만 질소로 붙는다고 봄")),
        "Br⁻가 Cl⁻보다 잘 떠나므로 브로민 쪽만 바뀐다. 4-chlorobutanenitrile이 40-50%로 나온다", "233", "r02"),
    fact("a03", "①", made("r03"), S("CC(C)=CCCC(C)CCC#N"), pics(
        ("CC(C)=CCCC(C)CC#N", "탄소가 하나 늘어나는 것을 놓침"),
        ("CC(C)(C#N)CCCC(C)CCBr", "이중결합에 HCN이 첨가된다고 봄"),
        ("CC(C)=CCCC(C)C=C", "일차 탄소에서도 제거가 앞선다고 봄"),
        ("CC(C)=CCCC(C)CCO", "용매인 물이 먼저 치환한다고 봄")),
        "일차 브로민화물의 C–Br만 치환된다. 전자가 많은 이중결합은 CN⁻와 반응하지 않는다", "233", "r03", "c1"),
    fact("a04", "①", made("r04", ask="산으로 처리한 뒤 주로 얻는 것은?"), S("N#CCC(=O)O"), pics(
        ("N#CC(=O)CCl", "CN⁻가 카보닐 탄소를 공격한다고 봄"),
        ("OCC(=O)O", "NaHCO₃가 Cl을 OH로 바꾼다고 봄"),
        ("OC(=O)CC(=O)O", "나이트릴의 가수분해까지 함께 일어난다고 봄"),
        ("[C-]#[N+]CC(=O)O", "CN⁻가 질소로 붙는다고 봄")),
        "NaHCO₃가 COOH를 염으로 바꾸고, 그다음 CN⁻가 C–Cl을 치환한다. cyanoacetic acid가 된다", "233", "r04", "c3"),
    fact("a05", "①", made("r05"), S("CCCCC#N"), pics(
        ("CCCC#N", "탄소가 하나 늘어나는 것을 놓침"),
        ("C=CCC", "뜨거운 CN⁻가 염기로만 일한다고 봄"),
        ("CCCC[N+]#[C-]", "CN⁻가 주로 질소로 공격한다고 봄"),
        ("CCCC[S+](C)(C)=O", "용매인 DMSO의 황이 알킬화된다고 봄")),
        "DMSO는 CN⁻를 덜 감싸므로 일차 염화물도 빠르게 치환된다. 93%로 pentanenitrile이 나온다", "234", "r05", "c1"),
    fact("a06", "①", made("r06", "NaCN, 상이동 촉매(R₄P⁺Br⁻)"), S("CCCCCCCCC#N"), pics(
        ("CCCCCCCC#N", "탄소가 하나 늘어나는 것을 놓침"),
        ("CCCCCCCCBr", "촉매의 Br⁻로 바뀐 데서 끝난다고 봄"),
        ("CCCCCCCCO", "수층의 물이 치환한다고 봄"),
        ("CCCCCCCC[P+](CCCC)(CCCC)CCCC", "촉매의 인이 친핵체로 일한다고 봄")),
        "촉매가 CN⁻를 유기층으로 나르고 거기서 C–Cl이 치환된다. 95%로 나이트릴이 된다", "233-234", "r06", "c2"),
    fact("a07", "①", made("r07"), S("N#Cc1ccccc1"), pics(
        ("N#Cc1cccc(Br)c1", "Br이 아니라 고리의 H가 바뀐다고 봄"),
        ("c1ccc(-c2ccccc2)cc1", "구리가 고리 둘을 이어 붙인다고 봄"),
        ("c1cc[n+](-c2ccccc2)cc1", "pyridine이 Br을 치환한다고 봄"),
        ("[C-]#[N+]c1ccccc1", "질소로 붙는다고 봄")),
        "방향족 할로젠은 치환되기 매우 어렵지만 무수 CuCN과 200 ℃로 가열하면 cyanobenzene이 된다", "234", "r07", "c4"),
    fact("a08", "①", "이 반응에서 propane-1-thiol과 함께 섞여 나오는 것은?\n[[rxn:CCCBr>>CCCS|Na₂S|aq. EtOH]]", S("CCCSCCC"), pics(
        ("CCCSSCCC", "황끼리 이어지는 산화가 일어난다고 봄"),
        ("CCCOCCC", "황이 아니라 산소가 두 번 알킬화된다고 봄"),
        ("CCCS(=O)CCC", "황이 산화되어 나온다고 봄"),
        ("CCCS(=O)(=O)CCC", "황이 sulfone까지 산화된다고 봄")),
        "생긴 propanethiolate가 남은 1-bromopropane을 한 번 더 공격한다. dialkyl sulfide가 섞이는 것을 피할 수 없다",
        "234", "r08", "c5"),
    fact("a09", "①", made("r09"), S("CSCCO"), pics(
        ("CSCCCl", "이탈기인 Cl이 아니라 OH가 치환된다고 봄"),
        ("CSCCSC", "Cl과 OH가 모두 치환된다고 봄"),
        ("OCCS", "황에 붙은 메틸기가 떨어진다고 봄"),
        ("COCCO", "친핵체를 CH₃O⁻로 잘못 봄")),
        "CH₃S⁻가 C–Cl만 치환한다. 생성물이 중성 sulfide라 한 번에서 거의 멈추고 75-80%가 나온다", "234", "r09"),
    fact("a10", "①", made("r10"), S(DIENE_SPH), pics(
        ("C/C=C/C=C/CCCOC", "염기인 CH₃O⁻가 친핵체로 들어간다고 봄"),
        ("C/C=C/C=C/CC=C", "토실레이트가 제거된다고 봄"),
        ("C/C=C/C=C\\CCCSc1ccccc1", "치환하면서 이중결합의 배열이 바뀐다고 봄"),
        ("Cc1ccc(S(=O)(=O)Sc2ccccc2)cc1", "thiolate가 탄소가 아니라 설포닐의 황을 공격한다고 봄")),
        "NaOCH₃가 PhSH를 thiolate로 바꾸고, 이것이 토실레이트가 붙은 일차 탄소를 공격한다. 이중결합은 그대로 남아 94%가 나온다",
        "234", "r10"),
    fact("a11", "①", eq("CCCCBr", "thiourea", ask="주로 생기는 것은? (음이온은 뺐음)"), S("CCCCSC(N)=[NH2+]"), pics(
        ("CCCCNC(N)=S", "황이 아니라 질소가 공격한다고 봄"),
        ("CCCCSCCCC", "황이 두 번 알킬화된다고 봄"),
        ("CCCCS", "가수분해 없이 바로 thiol이 된다고 봄"),
        ("CCCCN", "thiourea를 질소만 넘겨주는 시약으로 봄")),
        "중성 thiourea의 황이 C–Br을 치환한다. 생긴 thiouronium 이온은 양전하를 띠어 더 반응하지 않는다",
        SUB.format(234), "r11", "c6"),
    fact("a12", "①", eq("CCCCSC(N)=[NH2+]", "NaOH, H₂O", ask="가수분해하고 중화한 뒤 주로 얻는 것은?"), S("CCCCS"), pics(
        ("CCCCO", "알킬 탄소와 황 사이가 끊긴다고 봄"),
        ("CCCCSC(N)=O", "질소 하나만 떨어지고 멈춘다고 봄"),
        ("CCCCNC(N)=O", "알킬기가 질소로 옮겨 간다고 봄"),
        ("CCCCSSCCCC", "가수분해가 산화까지 일으킨다고 봄")),
        "황과 가운데 탄소 사이가 끊겨 thiol이 풀려난다. 알킬기와 황 사이는 그대로다", SUB.format(234), "r12", "c6"),
    fact("a13", "①", "Dimethyl sulfide에 CH₃I를 넣고 25 ℃에 12-16시간 두면 생기는 것은?", "(CH₃)₃S⁺ I⁻", [
        ("CH₃SCH₂CH₃", "황이 아니라 탄소가 메틸화된다고 봄"),
        ("(CH₃)₂S=CH₂", "염기 없이도 H⁺가 떨어져 일라이드가 된다고 봄"),
        ("CH₃SSCH₃", "황끼리 이어진다고 봄"),
        ("(CH₃)₂S=O", "황이 산화된다고 봄")],
        "중성 황의 고립전자쌍이 CH₃I의 탄소를 공격한다. trimethylsulfonium iodide가 된다", "235", "r13", "c7"),
    fact("a14", "①", made("r14", ask="주로 생기는 것은? (음이온은 뺐음)"), S("CSC1=[N+](C)CCC1"), pics(
        ("C[N+]1(C)CCCC1=S", "질소의 고립전자쌍이 공격한다고 봄"),
        ("CC1CCN(C)C1=S", "C=S 옆의 탄소가 메틸화된다고 봄"),
        ("CN1CCCC1=O", "C=S가 C=O로 바뀐다고 봄"),
        ("CSC1CCCN1C", "C=S가 환원되면서 메틸화된다고 봄")),
        "Thioamide에서는 황이 CH₃I를 공격한다. 질소의 전자쌍이 양전하를 나누어 받아 C=N⁺가 된다", "235", "r14"),
    fact("a15", "①", "DMSO에 CH₃I를 넣고 25 ℃에 72시간 두면 생기는 것은?", "(CH₃)₃S⁺=O I⁻", [
        ("(CH₃)₂S⁺–OCH₃ I⁻", "산소가 메틸화된 것이 남는다고 봄"),
        ("(CH₃)₃S⁺ I⁻", "sulfide에서 나오는 염과 혼동함"),
        ("CH₃SO₂CH₃", "황이 sulfone으로 산화된다고 봄"),
        ("CH₃S(=O)CH₂CH₃", "황 옆의 탄소가 메틸화된다고 봄")],
        "황이 CH₃I를 공격해 trimethylsulfoxonium iodide가 된다. 산소는 그대로 붙어 있다", "235", "r15", "c8"),
    fact("a16", "①", made("r16", ask="주로 생기는 것은? (음이온은 뺐음)"), S("C[P+](c1ccccc1)(c1ccccc1)c1ccccc1"), pics(
        ("Br[P+](c1ccccc1)(c1ccccc1)c1ccccc1", "인이 탄소가 아니라 Br을 공격한다고 봄"),
        ("CP(c1ccccc1)c1ccccc1", "페닐기 하나가 밀려난다고 봄"),
        (OPPH3, "인이 산화된다고 봄"),
        ("Cc1ccc(P(c2ccccc2)c2ccccc2)cc1", "벤젠 고리가 메틸화된다고 봄")),
        "중성 인이 CH₃Br의 탄소를 공격해 phosphonium 염이 된다. 이 염은 3장 Wittig 반응의 출발물이다", "235", "r16", "c9"),
    fact("a17", "①", made("r17"), S("CC(C)OP(C)(=O)OC(C)C"), pics(
        ("CC(C)O[P+](C)(OC(C)C)OC(C)C", "첫 번째 치환에서 반응이 멈춘다고 봄"),
        ("CC(C)OP(=O)(OC(C)C)OC(C)C", "인이 산화되기만 한다고 봄"),
        ("COP(OC(C)C)OC(C)C", "인이 아니라 산소가 메틸화된다고 봄"),
        ("CP(C)(=O)OC(C)C", "메틸기가 인에 두 번 붙는다고 봄")),
        "인이 CH₃I를 공격하고, 떨어져 나온 I⁻가 isopropyl 하나를 떼어 간다. P–CH₃와 P=O를 가진 phosphonate가 된다",
        "235", "r17", "c10"),
    # 정답·오답의 SMILES 순서는 폰 너비에서 글자가 크게 그려지는 것으로 골랐다 (THY_P 와 같은 분자)
    fact("a18", "①", made("r18"), S("C(OP(=O)(OC[C@H]1O[C@@H](n2cc(c(=O)[nH]c2=O)C)C[C@@H]1O)OCc1ccccc1)c1ccccc1"), pics(
        (f"Cc1cn([C@H]2C[C@H](OP(=O){BNP})[C@@H](CO)O2)c(=O)[nH]c1=O", "이차인 3′-OH가 먼저 반응한다고 봄"),
        ("O=P(O)(O)OC[C@H]1O[C@@H](n2c([nH]c(c(C)c2)=O)=O)C[C@@H]1O", "벤질기까지 이 단계에서 떨어진다고 봄"),
        ("O=c1[nH]c(=O)n([C@@H]2O[C@@H]([C@@H](O)C2)COP(OCc2ccccc2)OCc2ccccc2)cc1C", "인산이 아니라 아인산 에스터가 붙는다고 봄")),
        "일차인 5′-OH가 이탈기로 바뀌고 dibenzyl phosphate 음이온이 그 탄소를 공격한다. 47%이며 3′-OH는 남는다",
        "235-236", "r18", "c11"),
    fact("a19", "①", made("r19"), S("CCCC[N+](=O)[O-]"), pics(
        ("CCCCON=O", "일차 기질에서도 산소 쪽이 앞선다고 봄"),
        ("CCCCN=O", "산소 하나가 떨어진다고 봄"),
        ("CCCCN", "나이트로기가 환원까지 된다고 봄"),
        ("C=CCC", "아질산 이온이 염기로만 일한다고 봄")),
        "일차 브로민화물에서는 질소로 붙은 1-nitrobutane이 70%, butyl nitrite가 15%다", "236", "r19", "c12"),
    fact("a20", "①", made("r21", ask="교재가 60%로 적은 생성물은?"), S("CC(C)(C)ON=O"), pics(
        ("CC(C)(C)[N+](=O)[O-]", "일차 기질처럼 질소로 붙는다고 봄"),
        ("CC(C)(C)N=O", "산소 하나가 떨어진다고 봄"),
        ("CC(C)CON=O", "탄소 골격이 재배열한다고 봄"),
        ("CC(C)(C)OC(C)(C)C", "산소 하나에 알킬기 둘이 붙는다고 봄")),
        "삼차 브로민화물에서는 산소로 붙은 tert-butyl nitrite만 적혀 있다", "236", "r21", "c12"),
    # ── ② 시약 ──
    fact("b01", "②", "Cyanide 염을 유기용매에 녹이려고 교재가 든 18-crown-6의 구조는?", S("C1COCCOCCOCCOCCOCCO1"), pics(
        ("C1COCCOCCOCCO1", "산소가 넷인 12-crown-4와 혼동함"),
        ("C1COCCOCCOCCOCCO1", "산소가 다섯인 15-crown-5와 혼동함"),
        ("COCCOCCOCCOC", "고리가 아닌 사슬 ether로 봄"),
        ("C1CSCCSCCSCCSCCSCCS1", "산소 자리에 황이 있다고 봄")),
        "앞의 18은 고리 원자 수, 뒤의 6은 산소 수다. 가운데 구멍에 양이온을 붙잡아 CN⁻를 유기층에 풀어 준다", "233", "r06", "c2"),
    fact("b02", "②", "Bromobenzene을 cyanobenzene으로 바꿀 때 교재가 쓴 시약은?", "무수 CuCN, pyridine", [
        ("KCN, 물-에탄올", "일차 할로젠화물의 기본 조건과 혼동함"),
        ("NaCN, DMSO", "용매만 바꾸면 방향족도 된다고 봄"),
        ("NaCN, 18-crown-6", "상이동 촉매로 해결된다고 봄"),
        ("HCN, H₂SO₄", "산 촉매로 고리를 치환한다고 봄")],
        "구리 염과 200 ℃라는 특수한 조건이 필요하다. Pyridine 대신 quinoline도 쓴다", "234", "r07", "c4"),
    fact("b03", "②", "Chloroacetic acid를 KCN과 반응시키기 전에 먼저 넣는 것은?", "NaHCO₃", [
        ("SOCl₂", "산 염화물로 바꾼다고 봄"),
        ("H₂SO₄", "산성에서 치환한다고 봄"),
        ("CH₃I", "에스터로 보호한다고 봄"),
        ("LiAlH₄", "COOH를 먼저 환원한다고 봄")],
        "COOH를 카복실산 염으로 바꿔 둔 뒤 KCN을 넣는다", "233", "r04", "c3"),
    fact("b04", "②", "1-Chlorooctane과 NaCN의 물-decane 반응에서 넣은 포스포늄 염이 하는 일은?", "CN⁻를 유기층으로 나른다", [
        ("C–Cl의 Cl을 산화해 떼어 낸다", "촉매를 산화제로 봄"),
        ("인이 알킬기를 받아 CN⁻에 넘긴다", "포스포늄의 인을 친핵체로 봄"),
        ("1-chlorooctane을 물에 녹인다", "옮겨지는 쪽을 거꾸로 봄"),
        ("생긴 나이트릴을 가수분해한다", "다음 단계의 시약으로 봄")],
        "큰 유기 양이온이 CN⁻와 짝을 이루어 유기층에 녹는다. 기질은 이미 유기층에 있다", "233-234", "r06", "c2"),
    fact("b05", "②", "Thiol을 sulfide 없이 얻으려고 쓰는 thiourea의 구조는?", S("NC(N)=S"), pics(
        ("NC(N)=O", "황 자리에 산소가 있는 urea와 혼동함"),
        ("N=C(N)N", "황이 없는 guanidine과 혼동함"),
        ("CC(N)=S", "질소가 하나뿐인 thioacetamide와 혼동함"),
        ("NNC(N)=S", "질소가 하나 더 있는 thiosemicarbazide와 혼동함")),
        "C=S 양쪽에 NH₂가 하나씩 붙어 있다. 공격하는 원자는 황이다", "234", "r11", "c6"),
    fact("b06", "②", "Thiouronium 이온에서 thiol을 얻는 시약은?", "NaOH, H₂O", [
        ("Zn, CH₃CO₂H", "설폰아마이드 가리개 벗기기와 혼동함"),
        ("CH₃I", "황을 한 번 더 알킬화한다고 봄"),
        ("PPh₃, DEAD", "Mitsunobu 조건과 혼동함"),
        ("NaCN, DMSO", "황을 CN으로 바꾼다고 봄")],
        "염기성 수용액으로 가수분해한다. 황과 가운데 탄소 사이가 끊긴다", "234", "r12", "c6"),
    fact("b07", "②", "Thiouronium 이온을 NaOH 수용액으로 가수분해할 때 thiol과 함께 나오는 것은?", S("NC(N)=O"), pics(
        ("NC(N)=S", "출발 시약이 그대로 돌아온다고 봄"),
        ("N=C(N)N", "황 자리에 질소가 들어온다고 봄"),
        ("CC(N)=O", "질소가 하나뿐인 아마이드가 된다고 봄"),
        ("NNC(N)=O", "질소끼리 이어진다고 봄")),
        "황이 떨어진 자리에 산소가 들어와 urea가 된다", "교재 234쪽. urea는 교재에 없음", "r12", "c6"),
    fact("b08", "②", "2-Chloroethanol에서 CH₃SCH₂CH₂OH를 한 번에 얻는 시약은?", "CH₃SNa", [
        ("Na₂S", "황만 붙고 메틸기가 없다"),
        ("thiourea", "thiouronium 이온에서 멈춘다"),
        ("(CH₃)₂S=O", "용매로 쓰는 DMSO와 혼동함"),
        ("CH₃ONa", "황이 아니라 산소가 붙는다")],
        "메틸기가 이미 붙은 thiolate를 쓰면 C–Cl 한 번의 치환으로 끝난다", "234", "r09"),
    fact("b09", "②", "PhSH로 토실레이트를 치환할 때 교재가 함께 넣은 염기는?", "NaOCH₃", [
        ("n-BuLi", "아주 센 염기가 있어야 한다고 봄"),
        ("LDA", "엔올 음이온을 만드는 염기와 혼동함"),
        ("LiAlH₄", "환원제를 염기로 봄"),
        ("NaNH₂", "알카인의 H를 떼는 염기와 혼동함")],
        "Thiol의 S–H는 산도가 커서 alkoxide로 충분히 떨어진다", "234", "r10"),
    fact("b10", "②", "Trimethylsulfoxonium 이온의 구조는?", S("C[S+](C)(C)=O"), pics(
        ("C[S+](C)C", "산소가 없는 trimethylsulfonium과 혼동함"),
        ("CS(C)=O", "출발물인 DMSO와 혼동함"),
        ("CO[S+](C)C", "산소에 메틸기가 붙은 것으로 봄"),
        ("CS(C)(=O)=O", "산소가 둘인 dimethyl sulfone과 혼동함")),
        "이름의 ox가 황에 붙은 산소를 가리킨다. 메틸 셋과 산소 하나가 모두 황에 붙어 있다", "235", "r15", "c8"),
    fact("b11", "②", "Arbuzov 반응의 출발물인 triisopropyl phosphite의 구조는?", S("CC(C)OP(OC(C)C)OC(C)C"), pics(
        ("CC(C)OP(=O)(OC(C)C)OC(C)C", "P=O가 있는 phosphate와 혼동함"),
        ("CC(C)P(C(C)C)C(C)C", "산소가 없는 phosphine과 혼동함"),
        ("CC(C)OP(=O)(C(C)C)OC(C)C", "P–C가 있는 phosphonate와 혼동함"),
        ("CC(C)ON(OC(C)C)OC(C)C", "인 자리에 질소를 둠")),
        "P에 OR 셋이 붙고 고립전자쌍이 남아 있다. 이 전자쌍이 친핵체로 일한다", "235", "r17", "c9"),
    fact("b12", "②", "Phosphonate에 해당하는 구조는?", S("CCOP(C)(=O)OCC"), pics(
        ("CCOP(=O)(OCC)OCC", "P–C 결합이 없는 phosphate와 혼동함"),
        ("CCOP(OCC)OCC", "P=O가 없는 phosphite와 혼동함"),
        ("CCP(CC)CC", "산소가 없는 phosphine과 혼동함"),
        ("CC[P+](CC)(CC)CC", "P–C가 넷인 phosphonium과 혼동함")),
        "P=O 하나, OR 둘, P–C 하나를 가진다. Arbuzov 반응의 생성물이 이 꼴이다", SUB.format(235), "r17", "c10"),
    fact("b13", "②", "Thymidine에 인산기를 붙일 때 쓴 dibenzyl phosphate의 구조는?", S(f"O=P(O){BNP}"), pics(
        (f"O=P(OCc7ccccc7){BNP}", "벤질기가 셋이라 내놓을 H가 없다"),
        ("O=P(O)(Oc1ccccc1)Oc1ccccc1", "benzyl이 아니라 phenyl로 봄"),
        ("O=P(O)(Cc1ccccc1)Cc1ccccc1", "벤질기가 인에 바로 붙은 것으로 봄"),
        ("O=C(OCc1ccccc1)OCc1ccccc1", "인이 없는 dibenzyl carbonate와 혼동함")),
        "P–OH가 하나 남은 인산 다이에스터다. 이 산성 H가 떨어져야 친핵체가 된다", "235-236", "r18", "c11"),
    fact("b14", "②", "PPh₃, DEAD, dibenzyl phosphate 조건에서 thymidine의 5′ 탄소를 공격하는 것은?", S(f"O=P([O-]){BNP}"), pics(
        (PPH3, "인 시약이 탄소를 공격한다고 봄"),
        ("CCOC(=O)[N-]NC(=O)OCC", "DEAD에서 생긴 질소 음이온이 공격한다고 봄"),
        (OPPH3, "떠나는 쪽과 들어오는 쪽을 혼동함"),
        ("[O-]Cc1ccccc1", "인산에서 벤질옥시기만 떨어져 공격한다고 봄")),
        "인산 음이온의 산소가 공격하고 Ph₃P=O가 떠난다", "235-236", "r18", "c11"),
    fact("b15", "②", "Triisopropyl phosphite와 CH₃I의 반응에서 isopropyl 탄소를 공격하는 것은?", "떨어져 나온 I⁻", [
        ("또 다른 CH₃I", "CH₃I가 두 번 쓰인다고 봄"),
        ("인의 고립전자쌍", "첫 단계의 친핵체와 혼동함"),
        ("공기 중의 물", "가수분해로 떨어진다고 봄"),
        ("P=O의 산소", "생성물의 산소가 공격한다고 봄")],
        "첫 단계의 이탈기가 둘째 단계의 친핵체가 된다. 교재 그림도 이 화살표를 그린다", "235", "r17", "c10"),
    fact("b16", "②", "Triisopropyl phosphite와 CH₃I의 반응에서 phosphonate와 함께 나오는 것은?", S("CC(C)I"), pics(
        ("CCCI", "이차 탄소가 일차로 재배열한다고 봄"),
        ("CC(C)O", "C–O가 아니라 P–O가 끊긴다고 봄"),
        ("CC(C)C", "메틸기와 isopropyl이 이어진다고 봄"),
        ("CC(C)OC(C)C", "떨어진 alkoxide가 알킬화된다고 봄")),
        "I⁻가 isopropyl의 탄소를 공격해 C–O가 끊긴다. 2-iodopropane이 떨어진다", "235", "r17", "c10"),
    fact("b17", "②", "할로젠화 알킬에서 나이트로 화합물과 아질산 에스터를 함께 주는 이온은?", "NO₂⁻", [
        ("N₃⁻", "아자이드 이온과 혼동함"),
        ("OCN⁻", "cyanate 이온과 혼동함"),
        ("HCOO⁻", "질소가 없는 formate와 혼동함"),
        ("NO₂⁺", "친전자체인 nitronium 이온과 혼동함")],
        "Nitrite 이온은 질소와 산소가 모두 친핵체다. 질소로 붙으면 나이트로, 산소로 붙으면 아질산 에스터다", "236", "r19", "c12"),
    fact("b18", "②", "CN⁻의 질소가 benzyl chloride를 공격했을 때 생기는 부산물은?", S("[C-]#[N+]Cc1ccccc1"), pics(
        ("N#CCc1ccccc1", "탄소로 붙은 주생성물과 혼동함"),
        ("O=C=NCc1ccccc1", "산소가 더 있는 isocyanate와 혼동함"),
        ("N=Cc1ccccc1", "탄소가 늘지 않은 이민으로 봄"),
        ("N#COCc1ccccc1", "산소로 붙은 cyanate로 봄")),
        "질소로 붙으면 아이소나이트릴 R–N≡C가 된다. 보통은 탄소로 붙은 나이트릴이 주로 나온다", NOTB, "r01"),
    fact("b19", "②", "AgNO₂ 반응에서 산소로 붙은 butyl nitrite의 구조는?", S("CCCCON=O"), pics(
        ("CCCC[N+](=O)[O-]", "질소로 붙은 1-nitrobutane과 혼동함"),
        ("CCCCN=O", "산소가 하나뿐인 나이트로소로 봄"),
        ("CCCCNO", "환원된 hydroxylamine으로 봄"),
        ("CCCCOC#N", "질소만 있는 cyanate로 봄")),
        "C–O–N=O 차례로 이어진다. 1-Bromobutane에서 15%가 섞여 나온다", "236", "r19", "c12"),
    fact("b20", "②", "Pentanenitrile을 pentanoic acid로 바꾸는 시약은?", "H₃O⁺, 가열", [
        ("LiAlH₄", "나이트릴을 아민으로 환원한다"),
        ("H₂, Ni", "수소화하면 아민이 된다"),
        ("CH₃I, K₂CO₃", "알킬화 조건과 혼동함"),
        ("PPh₃, DEAD", "Mitsunobu 조건과 혼동함")],
        "나이트릴 탄소가 그대로 카복실산의 탄소가 된다. 교재는 이 치환이 카복실산 유도체를 준다고만 적는다",
        "교재 233쪽. 시약은 교재에 없음", "r05", "c1"),
    # ── ③ 조건 ──
    fact("c01", "③", "할로젠화 알킬과 cyanide 염으로 나이트릴을 만드는 교재의 기본 용매는?", "수용성 알코올", [
        ("헥세인", "염이 녹지 않는 비극성 용매다"),
        ("진한 황산", "CN⁻가 HCN으로 바뀌어 버린다"),
        ("무수 ether", "nitrite 치환의 용매와 혼동함"),
        ("CCl₄", "염이 녹지 않는 염소 용매다")],
        "염과 기질을 함께 녹일 수 있는 물-에탄올에서 가열한다", "233", "r01"),
    fact("c02", "③", "Chloroacetic acid를 염으로 바꾼 뒤 KCN과 반응시키는 까닭은?", "반응열로 CO₂가 빠지는 것을 막으려고", [
        ("COOH가 CN⁻로 치환되는 것을 막으려고", "COOH를 이탈기로 봄"),
        ("Cl을 더 좋은 이탈기로 바꾸려고", "염기가 이탈기를 바꾼다고 봄"),
        ("KCN을 유기층으로 옮겨 주려고", "상이동 촉매의 일과 혼동함"),
        ("생긴 나이트릴을 바로 가수분해하려고", "다음 단계의 목적과 혼동함")],
        "산에 KCN을 바로 넣으면 격렬하게 반응해 열이 난다. 수율보다 열을 다스리려는 단계다", "233", "r04", "c3"),
    fact("c03", "③", "1-Chlorobutane과 NaCN의 반응을 가장 빠르게 하는 용매는?", "DMSO", [
        ("물", "CN⁻를 수소결합으로 강하게 감싼다"),
        ("에탄올", "양성자성이라 CN⁻를 감싼다"),
        ("아세트산", "CN⁻가 HCN으로 바뀐다"),
        ("헥세인", "NaCN이 녹지 않는다")],
        "극성 비양성자성 용매는 양이온만 잘 감싸고 CN⁻는 풀어 둔다", "233-234", "r05"),
    fact("c04", "③", "할로젠화 알킬과 NaCN의 반응에 상이동 촉매를 넣는 까닭은?", "cyanide 염이 유기용매에 잘 녹지 않아서", [
        ("할로젠화 알킬이 물에서 분해되어서", "기질을 보호하는 일로 봄"),
        ("CN⁻가 너무 세서 속도를 늦추려고", "촉매가 반응을 누른다고 봄"),
        ("생긴 나이트릴이 물에 녹아 버려서", "생성물을 꺼내는 일로 봄"),
        ("할로젠이 이탈기로 나쁘기 때문에", "촉매가 이탈기를 바꾼다고 봄")],
        "기질과 친핵체가 서로 다른 층에 있으면 만나지 못한다. 촉매가 그 둘을 만나게 한다", "233", "r06", "c2"),
    fact("c05", "③", "Bromobenzene과 CuCN의 반응 온도는?", "200 ℃", [
        ("−78 ℃", "낮은 온도에서 음이온을 다루는 반응으로 봄"),
        ("0 ℃", "얼음물에서 하는 반응으로 봄"),
        ("25 ℃", "일차 할로젠화물처럼 쉽다고 봄"),
        ("65 ℃", "낮은 비점 용매의 환류로 봄")],
        "방향족 C–Br은 치환되기 매우 어려워 센 조건이 필요하다", "234", "r07", "c4"),
    fact("c06", "③", "PPh₃와 CH₃Br로 phosphonium 염을 만드는 교재의 조건은?", "실온, 2일", [
        ("200 ℃, 2시간", "방향족 치환처럼 센 조건이 필요하다고 봄"),
        ("NaOH 수용액, 환류", "염기가 있어야 한다고 봄"),
        ("−78 ℃, NaH", "인을 음이온으로 만들어야 한다고 봄"),
        ("진한 황산, 가열", "산이 이탈기를 바꿔야 한다고 봄")],
        "중성 인이 이미 좋은 친핵체라 염기도 가열도 필요 없다", "235", "r16", "c9"),
    fact("c07", "③", "CH₃I와의 반응이 sulfide는 12-16시간, sulfoxide는 72시간 걸리는 까닭은?", "산소가 황의 전자를 끌어당겨서", [
        ("산소가 CH₃I를 먼저 분해해서", "산소를 친핵체 경쟁자로만 봄"),
        ("sulfoxide에는 고립전자쌍이 없어서", "황의 전자쌍을 잘못 셈"),
        ("sulfoxide가 CH₃I에 녹지 않아서", "용해도 문제로 봄"),
        ("산소가 황에 전자를 밀어 주어서", "전자 효과의 방향을 거꾸로 봄")],
        "황의 친핵성이 줄어 느려진다. 그래도 반응은 끝까지 간다", "235", "r15", "c8"),
    fact("c08", "③", "PhSH로 토실레이트를 치환할 때 NaOCH₃를 함께 넣는 까닭은?", "더 센 친핵체인 PhS⁻로 바꾸려고", [
        ("토실레이트를 먼저 가수분해하려고", "염기가 이탈기를 없앤다고 봄"),
        ("이중결합의 배열을 지키려고", "염기가 이중결합에 관여한다고 봄"),
        ("PhSH가 산화되는 것을 막으려고", "염기를 환원제로 봄"),
        ("생긴 sulfide를 염으로 바꾸려고", "sulfide에 산성 H가 있다고 봄")],
        "S–H가 떨어진 thiolate는 중성 thiol보다 훨씬 센 친핵체다", WHYNOT.format(234), "r10"),
    # ── ④ 입체 ──
    fact("d01", "④", eq("CCCCCC[C@H](C)Br", "NaCN", "DMSO", ask="SN2로 치환될 때의 생성물은?"), S("CCCCCC[C@@H](C)C#N"), pics(
        ("CCCCCC[C@H](C)C#N", "배열이 유지된다고 봄"),
        ("CCCCCC(C#N)CC", "CN이 옆 탄소로 들어간다고 봄"),
        ("CCCCCC[C@@H](C)O", "반전은 맞지만 산소가 붙는다고 봄"),
        ("CCCCCC[C@@H](C)[N+]#[C-]", "반전은 맞지만 질소로 붙는다고 봄")),
        "CN⁻가 C–Br 반대쪽에서 들어와 배열이 한 번 뒤집힌다", NOTB, "r05", "c1"),
    fact("d02", "④", eq("CCCCCC[C@H](C)OS(=O)(=O)c1ccc(C)cc1", "PhSH, NaOCH₃", "CH₃OH", ask="SN2로 치환될 때의 생성물은?"),
         S("CCCCCC[C@@H](C)Sc1ccccc1"), pics(
        ("CCCCCC[C@H](C)Sc1ccccc1", "배열이 유지된다고 봄"),
        ("CCCCCC[C@@H](C)OC", "CH₃O⁻가 친핵체로 들어간다고 봄"),
        ("CCCCCC[C@H](C)O", "S–O가 끊겨 알코올로 돌아간다고 봄"),
        ("CCCCCC[C@@H](C)S", "페닐기가 떨어진다고 봄")),
        "PhS⁻가 토실레이트 반대쪽에서 탄소를 공격한다. 배열이 한 번 뒤집힌다", NOTB, "r10"),
    fact("d03", "④", "cis-1-Bromo-4-methylcyclohexane을 CH₃SNa로 SN2 치환하면 생기는 sulfide는?", "trans-4-메틸 화합물", [
        ("cis-4-메틸 화합물", "배열이 유지된다고 봄"),
        ("cis와 trans의 1:1 혼합물", "탄소 양이온을 거친다고 봄"),
        ("trans-3-메틸 화합물", "메틸기 쪽으로 자리가 옮겨 간다고 봄"),
        ("cis-3-메틸 화합물", "자리도 옮겨 가고 배열도 유지된다고 봄")],
        "황이 Br 반대쪽 면으로 들어온다. 메틸기는 그대로라 cis가 trans로 바뀐다", NOTB, "r09"),
    fact("d04", "④", eq("CCCCCC[C@H](C)O", "1) TsCl, pyridine  2) NaCN", "DMSO", ask="두 단계 뒤의 생성물은? (2단계는 SN2)"),
         S("CCCCCC[C@@H](C)C#N"), pics(
        ("CCCCCC[C@H](C)C#N", "토실화에서도 뒤집혀 두 번 반전된다고 봄"),
        ("CCCCCC[C@@H](C)OS(=O)(=O)c1ccc(C)cc1", "2단계가 일어나지 않고 1단계에서 반전된다고 봄"),
        ("CCCCC/C=C/C", "CN⁻가 염기로만 일해 알켄이 된다고 봄"),
        ("CCCCCCC(=O)CC#N", "알코올이 먼저 산화된다고 봄")),
        "토실화에서는 C–O가 끊기지 않아 배열이 그대로다. 뒤집히는 것은 CN⁻가 들어오는 한 번뿐이다", NOTB, "r05"),
    fact("d05", "④", eq("CCCC[C@H](C)Br", "1) thiourea  2) NaOH, H₂O", ask="중화한 뒤의 생성물은? (1단계는 SN2)"),
         S("CCCC[C@@H](C)S"), pics(
        ("CCCC[C@H](C)S", "가수분해에서도 뒤집혀 원래대로 돌아온다고 봄"),
        ("CCCC[C@@H](C)O", "가수분해에서 알킬 탄소의 C–S가 끊긴다고 봄"),
        ("CCCC[C@@H](C)NC(N)=S", "질소로 붙고 가수분해되지 않는다고 봄"),
        ("CCCC[C@@H](C)S[C@H](C)CCCC", "황이 두 번 알킬화된다고 봄")),
        "황이 들어올 때 한 번 뒤집힌다. 가수분해는 알킬기와 황 사이를 건드리지 않는다", NOTB, "r11", "c6"),
    fact("d06", "④", "Thiourea를 거쳐 thiol을 얻을 때 알킬 탄소의 배열이 바뀔 수 있는 단계는?", "황이 탄소를 공격하는 단계뿐", [
        ("NaOH로 가수분해하는 단계뿐", "알킬 탄소의 C–S가 끊긴다고 봄"),
        ("두 단계 모두", "단계마다 치환이 있다고 봄"),
        ("마지막에 중화하는 단계뿐", "양성자 이동이 배열을 바꾼다고 봄")],
        "알킬 탄소의 결합이 끊기고 생기는 것은 첫 단계뿐이다", NOTB, "r12", "c6"),
    fact("d07", "④", "Arbuzov 반응에서 O에 붙은 이차 알킬기가 할로젠화 알킬로 떨어질 때, 그 탄소의 배열은?", "뒤집힌다", [
        ("그대로 유지된다", "P–O가 끊긴다고 봄"),
        ("완전히 라세미화된다", "자유로운 탄소 양이온을 거친다고 봄"),
        ("두 번 뒤집혀 원래대로 돌아온다", "그 탄소에서 치환이 두 번 일어난다고 봄"),
        ("입체중심이 아니게 된다", "제거가 일어난다고 봄")],
        "할로젠 음이온이 O 반대쪽에서 공격하는 SN2다. 그 탄소에서 치환은 한 번뿐이다", NOTB, "r17", "c10"),
    fact("d08", "④", "Thymidine의 5′-OH에 Mitsunobu 조건으로 인산기를 붙일 때 당의 입체중심은?", "세 곳 모두 그대로다", [
        ("3′ 탄소만 뒤집힌다", "3′-OH가 반응한다고 봄"),
        ("4′ 탄소만 뒤집힌다", "옆 탄소까지 뒤집힌다고 봄"),
        ("1′ 탄소가 라세미화된다", "염기가 떨어졌다 붙는다고 봄"),
        ("세 곳 모두 뒤집힌다", "Mitsunobu는 늘 분자 전체를 뒤집는다고 봄")],
        "공격받는 5′ 탄소는 CH₂라 입체중심이 아니다. 나머지 탄소의 결합은 끊기지 않는다", "교재 236쪽 그림. 까닭은 교재에 없음", "r18", "c11"),
    fact("d09", "④", "(4E,6E)-다이엔 토실레이트를 PhS⁻로 치환한 뒤 이중결합은?", "(E,E) 그대로 남는다", [
        ("(Z,Z)로 바뀐다", "치환의 반전이 이중결합에도 일어난다고 봄"),
        ("하나만 (Z)로 바뀐다", "가까운 이중결합만 뒤집힌다고 봄"),
        ("황이 첨가되어 하나가 없어진다", "PhS⁻가 이중결합을 공격한다고 봄"),
        ("황 쪽으로 한 칸 옮겨 간다", "염기가 이중결합을 옮긴다고 봄")],
        "공격받는 것은 이탈기가 붙은 sp³ 탄소다. 이중결합의 탄소는 건드리지 않는다", "234", "r10"),
    fact("d10", "④", "입체중심인 삼차 탄소의 C–Br이 AgNO₂ 조건에서 먼저 끊겨 탄소 양이온이 된다면 생성물의 배열은?", "거의 라세미가 된다", [
        ("완전히 뒤집힌다", "삼차 탄소에서도 SN2라고 봄"),
        ("완전히 유지된다", "아질산 이온이 늘 같은 쪽에서 들어온다고 봄"),
        ("두 번 뒤집혀 유지된다", "은이 먼저 뒤에서 공격한다고 봄")],
        "평면 양이온은 양쪽 면에서 공격받는다. 삼차 탄소는 뒤쪽이 막혀 SN2로 가지 못한다", NOTB, "r21"),
    # ── ⑤ 한계 ──
    fact("e01", "⑤", "NaCN을 물-에탄올에서 가열해도 나이트릴로 바뀌지 않는 것은?", S("Brc1ccccc1"), pics(
        ("ClCc1ccccc1", "benzyl 자리라 오히려 잘 된다"),
        ("BrCCc1ccccc1", "고리에 바로 붙은 것이 아니라 일차 할로젠화물이다"),
        ("BrCC1CCCCC1", "일차 할로젠화물이라 느려도 치환된다"),
        ("BrCCCCl", "브로민 쪽이 치환된다")),
        "방향족 고리에 바로 붙은 할로젠은 보통 조건에서 치환되지 않는다", SUB.format(234), "r07", "c4"),
    fact("e02", "⑤", "NaSH로 할로젠화 알킬에서 thiol을 만들 때의 약점은?", "dialkyl sulfide가 섞인다", [
        ("SH⁻가 너무 약해 반응하지 않는다", "SH⁻의 친핵성을 거꾸로 봄"),
        ("산소로 붙은 알코올이 주로 나온다", "황이 아니라 물이 공격한다고 봄"),
        ("탄소 골격이 재배열한다", "탄소 양이온을 거친다고 봄"),
        ("thiouronium 염에서 멈춘다", "thiourea 길과 혼동함")],
        "생성물인 thiol이 thiolate가 되어 남은 기질을 다시 공격한다", "234", "r08", "c5"),
    fact("e03", "⑤", "Thiourea 길로 thiol을 만들기 가장 어려운 기질은?", S("CC(C)(C)Br"), pics(
        ("CCCCBr", "일차라 SN2가 잘 된다"),
        ("BrCc1ccccc1", "benzyl 자리라 잘 된다"),
        ("C=CCBr", "allyl 자리라 잘 된다"),
        ("CC(C)CCBr", "가지가 있어도 반응하는 탄소는 일차다")),
        "첫 단계가 황의 SN2라 삼차 탄소는 뒤쪽이 막혀 있다", NOTB, "r11"),
    fact("e04", "⑤", "촉매 없이 triethyl phosphite와 가열해도 Arbuzov 반응을 하지 않는 것은?", S("Ic1ccccc1"), pics(
        ("CCCCI", "일차 할로젠화물이라 잘 된다"),
        ("BrCc1ccccc1", "benzyl 자리라 잘 된다"),
        ("CCOC(=O)CBr", "카보닐 옆의 일차 탄소라 잘 된다"),
        ("C=CCBr", "allyl 자리라 잘 된다")),
        "첫 단계가 인의 SN2라 sp² 탄소에 붙은 할로젠은 치환되지 않는다", NOTB, "r17", "c9"),
    fact("e05", "⑤", "2-Bromopropane과 AgNO₂를 ether에서 반응시킨 교재의 결과는?", "두 생성물이 섞이고 수율이 낮다", [
        ("나이트로 화합물만 70% 나온다", "일차 기질의 결과와 혼동함"),
        ("아질산 에스터만 60% 나온다", "삼차 기질의 결과와 혼동함"),
        ("전혀 반응하지 않는다", "이차 탄소에서는 치환이 안 된다고 봄"),
        ("2-propanol만 나온다", "물이 친핵체라고 봄")],
        "나이트로 화합물 20%, 아질산 에스터 30%다. 일차와 삼차의 중간 모습이다", "236", "r20", "c12"),
    fact("e06", "⑤", eq("CC1(Br)CCCCC1", "NaCN", "DMSO, 가열"), S("CC1=CCCCC1"), pics(
        ("CC1(C#N)CCCCC1", "삼차 탄소에서도 SN2가 된다고 봄"),
        ("CC1(O)CCCCC1", "DMSO의 산소가 붙어 알코올이 된다고 봄"),
        ("CC1CCCCC1C#N", "CN이 옆 탄소로 들어간다고 봄"),
        ("CC1([N+]#[C-])CCCCC1", "막힌 자리에는 질소로 붙는다고 봄")),
        "삼차 탄소는 뒤쪽이 막혀 CN⁻가 염기로 일한다. HBr이 빠져 알켄이 된다", NOTB, "r05"),
    fact("e07", "⑤", "1-Bromo-3-chloropropane에서 한쪽만 나이트릴로 바꿀 수 있는 까닭은?", "Br⁻가 Cl⁻보다 잘 떠나서", [
        ("Cl이 CN⁻를 밀어내서", "전하끼리의 반발로 봄"),
        ("C–Cl 탄소가 이차라서", "두 탄소가 모두 일차임을 놓침"),
        ("Cl⁻가 떠난 뒤 다시 붙어서", "되돌아가는 반응으로 봄"),
        ("CN⁻가 Br을 산화해서", "CN⁻를 산화제로 봄")],
        "두 탄소 모두 일차라 이탈기의 차이만 남는다. 그래도 수율은 40-50%다", WHYNOT.format(233), "r02"),
    fact("e08", "⑤", "25 ℃에서 CH₃I와 염을 만들지 않는 것은?", S("CCOCC"), pics(
        ("CCSCC", "황은 중성이어도 알킬화된다"),
        ("CN1CCCC1=S", "thioamide의 황이 알킬화된다"),
        (PPH3, "중성 인은 좋은 친핵체다"),
        ("CCN(CC)CC", "아민의 질소는 쉽게 알킬화된다")),
        "Ether 산소의 고립전자쌍은 단단히 붙잡혀 있어 CH₃I를 공격하지 못한다", SUB.format(235), "r13", "c7"),
    fact("e09", "⑤", "Thymidine의 인산화에서 3′-OH가 남는 까닭은?", "이차 탄소라 5′ 쪽보다 가려 있어서", [
        ("3′-OH가 먼저 산화되어서", "DEAD가 알코올을 산화한다고 봄"),
        ("3′ 탄소에는 OH가 없어서", "deoxy 자리를 3′으로 봄"),
        ("3′-OH가 염기의 N과 결합해서", "고리 사이의 결합으로 봄"),
        ("3′ 탄소가 방향족이라서", "당과 염기 고리를 혼동함")],
        "인에 붙을 때도, 뒤에서 공격받을 때도 일차인 5′ 쪽이 빠르다. 2′ 자리에는 OH가 없다", WHYNOT.format(236), "r18", "c11"),
    fact("e10", "⑤", "CH₃SNa로 sulfide를 만들 때 과알킬화가 큰 문제가 되지 않는 까닭은?", "생성물이 중성이라 친핵성이 작아서", [
        ("생성물에 고립전자쌍이 없어서", "황의 전자쌍을 잘못 셈"),
        ("생성물이 양전하를 띠어서", "thiouronium 이온과 혼동함"),
        ("생성물이 다시 thiolate가 되어서", "sulfide에도 S–H가 있다고 봄"),
        ("CH₃SNa가 한 번 쓰이면 분해되어서", "시약의 안정성 문제로 봄")],
        "CH₃S⁻가 중성 sulfide보다 훨씬 세어 먼저 반응한다. Sulfide도 CH₃I 같은 기질과는 천천히 반응한다",
        WHYNOT.format(234), "r09"),
    # ── ⑥ 헷갈리는 짝 ──
    fact("f01", "⑥", "황 화합물과 CH₃I로 얻는 염을 바르게 짝지은 것은?", "sulfide → sulfonium, sulfoxide → sulfoxonium", [
        ("sulfide → sulfoxonium, sulfoxide → sulfonium", "두 이름을 서로 바꿔 외움"),
        ("sulfide → sulfoxide, sulfoxide → sulfone", "알킬화를 산화와 혼동함"),
        ("sulfide → thiol, sulfoxide → sulfide", "알킬기가 떨어진다고 봄"),
        ("둘 다 thiouronium 이온이 된다", "thiourea의 생성물과 혼동함")],
        "메틸기가 황에 하나 더 붙을 뿐 산소의 수는 바뀌지 않는다", "235", "r15", "c7"),
    fact("f02", "⑥", "Phosphonate와 phosphate의 차이는?", "phosphonate에는 P–C 결합이 있다", [
        ("phosphonate에는 P=O가 없다", "phosphite와 혼동함"),
        ("phosphate에는 P–C 결합이 둘 있다", "두 이름을 거꾸로 외움"),
        ("phosphate는 중성이 될 수 없다", "에스터를 생각하지 못함"),
        ("phosphonate의 인은 양전하를 띤다", "phosphonium과 혼동함")],
        "Arbuzov 반응은 P–C 결합을 만들어 phosphonate를 주고, Mitsunobu 쪽은 C–O–P를 만들어 phosphate를 준다",
        "235-236", "r17", "c10"),
    fact("f03", "⑥", "1-Bromobutane에서 sulfide가 섞이지 않은 butane-1-thiol을 얻는 길은?", "thiourea, 그다음 NaOH 수용액", [
        ("Na₂S, 물-에탄올", "생긴 thiolate가 다시 공격한다"),
        ("CH₃SNa, 물-에탄올", "메틸기가 붙은 sulfide가 된다"),
        ("DMSO, 가열", "DMSO를 thiol 공급원으로 봄"),
        ("(CH₃)₂S, 그다음 NaOH 수용액", "sulfonium 염이 thiol로 간다고 봄")],
        "첫 생성물이 양이온이라 한 번에서 멈추고, 가수분해하면 thiol만 남는다", SUB.format(234), "r11", "c6"),
    fact("f04", "⑥", "Ether 속 AgNO₂와의 반응에서 주로 나오는 것을 바르게 짝지은 것은?", "일차는 나이트로 화합물, 삼차는 아질산 에스터", [
        ("일차는 아질산 에스터, 삼차는 나이트로 화합물", "두 경우를 서로 바꿔 외움"),
        ("둘 다 나이트로 화합물", "기질이 바뀌어도 같은 쪽이라고 봄"),
        ("둘 다 아질산 에스터", "nitrite라는 이름만 보고 산소 쪽으로 봄"),
        ("일차는 나이트릴, 삼차는 아이소나이트릴", "CN⁻의 두 자리와 혼동함")],
        "1-Bromobutane은 나이트로 70%, 2-bromo-2-methylpropane은 아질산 에스터 60%다", "236", "r21", "c12"),
    fact("f05", "⑥", "PPh₃와 CH₃Br의 반응이 triisopropyl phosphite와 CH₃I의 반응과 다른 점은?", "phosphonium 염에서 멈춘다", [
        ("인이 먼저 음이온이 되어야 한다", "중성 인은 친핵체가 아니라고 봄"),
        ("P=O를 가진 생성물이 나온다", "두 반응의 생성물을 서로 바꿈"),
        ("치환이 두 번 일어난다", "Arbuzov 쪽의 특징을 거꾸로 붙임"),
        ("인이 아니라 페닐기가 공격한다", "방향족 고리를 친핵체로 봄")],
        "PPh₃에는 떼어 낼 O–알킬기가 없다. Phosphite에서는 떨어진 I⁻가 O–알킬을 공격해 P=O까지 간다",
        WHYNOT.format(235), "r16", "c10"),
    fact("f06", "⑥", "Benzyl chloride를 NaCN으로 바꾼 뒤 환원한 아민은, NaN₃로 바꾼 뒤 환원한 아민과 무엇이 다른가?", "탄소가 하나 더 많다", [
        ("질소가 하나 더 많다", "아자이드의 질소 셋이 남는다고 봄"),
        ("탄소가 하나 더 적다", "두 길을 거꾸로 봄"),
        ("아민이 아니라 아마이드가 된다", "환원과 가수분해를 혼동함"),
        ("차이가 없다", "둘 다 질소만 붙인다고 봄")],
        "나이트릴의 탄소는 사슬에 남아 2-phenylethylamine이 되고, 아자이드는 질소만 남겨 benzylamine이 된다", NOTB, "r01", "c1"),
    fact("f07", "⑥", "일차 알코올에 인산 에스터를 붙이는 조건은?", "PPh₃, DEAD, dibenzyl phosphate", [
        ("triisopropyl phosphite, CH₃I", "P–C 결합을 만드는 Arbuzov 반응과 혼동함"),
        ("PPh₃, CH₃Br", "phosphonium 염을 만드는 조건과 혼동함"),
        ("PPh₃, DEAD, phthalimide", "같은 조건이지만 질소가 붙는다"),
        ("NaCN, 포스포늄 염 촉매", "촉매의 인이 생성물에 남는다고 봄")],
        "Mitsunobu 조건에 산으로 인산 다이에스터를 넣으면 C–O–P가 생긴다", "235-236", "r18", "c11"),
    fact("f08", "⑥", "일차 할로젠화 알킬을 공격할 때 주로 붙는 원자를 바르게 짝지은 것은?", "CN⁻는 C, NO₂⁻는 N, thiourea는 S", [
        ("CN⁻는 N, NO₂⁻는 O, thiourea는 S", "앞의 두 이온을 부산물 쪽으로 외움"),
        ("CN⁻는 C, NO₂⁻는 O, thiourea는 N", "삼차 기질의 결과와 섞어 외움"),
        ("CN⁻는 N, NO₂⁻는 N, thiourea는 N", "질소가 있으면 늘 질소로 붙는다고 봄")],
        "세 친핵체 모두 공격할 수 있는 원자가 둘 이상이다. 삼차 기질에서는 NO₂⁻가 O로 붙는다", "233-236", "r19"),
]

# ── 훑기 지도 ── 무엇 → (방법·시약) → 무엇. r22 는 어느 쪽이 느는지 판정하지 못해(확인할_것 31) 뺀다
NB = "`교재에 없음`"
RX, CN, SUL, SH, TU = "할로젠화 알킬", "나이트릴", "sulfide", "thiol", "thiouronium 이온"
cells = [
    cell(RX, CN, "기본 조건", "NaCN 또는 KCN (물-에탄올, 환류)", ["r01", "r02", "r03"], "탄소가 하나 는다. Benzyl chloride 80-90%. Br과 Cl이 함께 있으면 Br 쪽만 바뀐다"),
    cell(RX, CN, "극성 비양성자성 용매", "NaCN (DMSO, 90-160 ℃)", ["r05"], "1-Chlorobutane 93%. 더 빠르다"),
    cell(RX, CN, "상이동 촉매", "NaCN, hexadecyltributylphosphonium bromide (물-decane, 105 ℃)", ["r06"], "1-Chlorooctane 95%. 촉매가 CN⁻를 유기층으로 나른다"),
    cell(RX, SUL, "만들어 둔 thiolate", "CH₃SNa, 또는 PhSH + NaOCH₃", ["r09", "r10"], "75-80%, 94%. 토실레이트도 된다. 사슬의 이중결합은 남는다"),
    cell(RX, SH, "황을 바로 붙이기", "Na₂S (aq. EtOH)", ["r08"], "생긴 thiolate가 다시 공격해 dialkyl sulfide가 섞인다"),
    cell(RX, TU, "thiourea 길 ①", "thiourea", ["r11"], "중성 황이 공격한다. 붙고 나면 양전하라 한 번에서 멈춘다"),
    cell(TU, SH, "thiourea 길 ②", "NaOH, H₂O", ["r12"], "가수분해. sulfide가 섞이지 않은 thiol을 얻는다"),
    cell("chloroacetic acid", "cyanoacetic acid", "염으로 바꾼 뒤 치환", "i) NaHCO₃  ii) KCN", ["r04"], "KCN을 바로 넣으면 격렬해서 그 열에 CO₂가 빠진다"),
    cell("bromobenzene", "cyanobenzene", "방향족의 특수 조건", "무수 CuCN, pyridine 또는 quinoline (200 ℃)", ["r07"], "보통 조건의 CN⁻로는 매우 어렵다"),
    cell("dialkyl sulfide", "sulfonium 염", "중성 황의 알킬화", "CH₃I (25 ℃, 12-16 h)", ["r13"], "산소의 고립전자쌍과 달리 황은 알킬화된다"),
    cell("thioamide", "S-메틸 이미늄 염", "중성 황의 알킬화", "CH₃I (25 ℃, 12 h)", ["r14"], "황이 공격한다. 질소에는 붙지 않는다"),
    cell("sulfoxide", "sulfoxonium 염", "중성 황의 알킬화", "CH₃I (25 ℃, 72 h)", ["r15"], "산소가 전자를 끌어 느리지만 황에 붙는다"),
    cell("삼차 phosphine", "phosphonium 염", "중성 인의 알킬화", "CH₃Br (실온, 2일)", ["r16"], "3장 Wittig 시약의 출발물"),
    cell("phosphite", "phosphonate", "Arbuzov 반응", "CH₃I", ["r17"], "인이 CH₃I를 공격하고, 떨어진 I⁻가 O–C의 탄소를 공격한다"),
    cell("일차 알코올", "인산 에스터", "Mitsunobu", "PPh₃, DEAD, dibenzyl phosphate", ["r18"], "47%. Thymidine의 5′-OH만 바뀌고 이차인 3′-OH는 남는다"),
    cell("일차 브로민화물", "나이트로 화합물", "nitrite 치환", "AgNO₂ (ether)", ["r19"], "70%. 아질산 에스터도 15% 나온다. 책 그림의 AgNO₃는 오식"),
    cell("이차 브로민화물", "나이트로 화합물과 아질산 에스터가 섞임", "nitrite 치환", "AgNO₂ (ether)", ["r20"], "나이트로 20%, 아질산 에스터 30%"),
    cell("삼차 브로민화물", "아질산 에스터", "nitrite 치환", "AgNO₂ (ether)", ["r21"], "60%. 반응식에 나이트로 화합물은 없다"),
]
nodes = {RX: "*Br", CN: "*C#N", SUL: "*S[1*]", SH: "*S", TU: "*SC(N)=[NH2+]",
         "chloroacetic acid": "O=C(O)CCl", "cyanoacetic acid": mol("OC(=O)[CH2:1][C:2]#N", turn=(1, 2)), "bromobenzene": "Brc1ccccc1", "cyanobenzene": "N#Cc1ccccc1",
         "dialkyl sulfide": "CSC", "sulfonium 염": "C[S+](C)C", "thioamide": "CN1CCCC1=S", "S-메틸 이미늄 염": "CSC1=[N+](C)CCC1",
         "sulfoxide": "CS(C)=O", "sulfoxonium 염": "C[S+](C)(C)=O", "삼차 phosphine": "c1ccc(P(c2ccccc2)c2ccccc2)cc1",
         "phosphonium 염": "C[P+](c1ccccc1)(c1ccccc1)c1ccccc1", "phosphite": "*OP(O*)O*", "phosphonate": "*OP(C)(=O)O*",
         "일차 알코올": "*CO", "인산 에스터": "*COP(=O)(O[1*])O[1*]",
         "일차 브로민화물": "CCCCBr", "이차 브로민화물": "CC(C)Br", "삼차 브로민화물": "CC(C)(C)Br",
         "나이트로 화합물": "CCCC[N+](=O)[O-]", "아질산 에스터": "CC(C)(C)ON=O"}

# ── 비교표 ── 기질별 nitrite 수율은 원리 글 5번에 있으므로 여기서 되풀이하지 않는다
compare = [
    table("비교: 나이트릴 만드는 조건 고르기 (233-234쪽)", ["이럴 때", "조건", "그렇게 하는 까닭", "책의 예"], [
        ["보통의 할로젠화 알킬", "NaCN·KCN, 물-에탄올, 환류", "염과 기질을 함께 녹인다 (" + NB + ")", "benzyl chloride 80-90%"],
        ["더 빠르게 하고 싶을 때", "NaCN, DMSO", "극성 비양성자성 용매는 CN⁻를 덜 감싼다 (211쪽)", "1-chlorobutane 93%"],
        ["사슬이 길어 물에 안 녹을 때", "NaCN, 상이동 촉매, 물-decane", "촉매가 CN⁻를 유기층으로 나른다", "1-chlorooctane 95%"],
        ["기질에 COOH가 있을 때", "NaHCO₃로 염을 만든 뒤 KCN", "격렬한 반응의 열로 탈카복시화되는 것을 막는다", "chloroacetic acid"],
        ["방향족 할로젠화물", "무수 CuCN, pyridine 또는 quinoline, 200 ℃", "방향족 할로젠의 친핵성 치환은 매우 어렵다", "bromobenzene"],
    ]),
    table("비교: 할로젠화 알킬에 황 붙이기 (234쪽)", ["황 시약", "붙은 직후", "그것이 또 공격하나", "얻는 것"], [
        ["Na₂S, NaSH", "thiolate 또는 thiol", "한다. 음전하를 띤 thiolate는 센 친핵체다", "thiol + dialkyl sulfide"],
        ["Thiourea, 그다음 NaOH", "thiouronium 이온", "못 한다. 양전하를 띤다", "thiol"],
        ["CH₃SNa, PhSH + NaOCH₃", "sulfide", "느리다. 중성 황이다 (" + NB + ")", "sulfide"],
    ]),
    table("비교: 자리가 둘 이상인 친핵체는 어느 원자로 붙나", ["친핵체", "이 절에서 붙는 원자", "생성물", "다른 원자로 붙으면"], [
        ["CN⁻", "C", "나이트릴", "N으로 붙어 아이소나이트릴 (부산물, " + NB + ")"],
        ["NO₂⁻ + 일차 브로민화물", "주로 N", "나이트로 화합물", "O로 붙어 아질산 에스터"],
        ["NO₂⁻ + 삼차 브로민화물", "O", "아질산 에스터", "N으로 붙은 것은 반응식에 없음"],
        ["Thiourea, thioamide", "S", "thiouronium 이온, S-메틸 이미늄 염", "N으로 붙은 것은 책에 없음"],
        ["DMSO + CH₃I", "S", "trimethylsulfoxonium iodide", "O로 붙은 것은 책에 없음"],
    ]),
    table("비교: 이름이 비슷한 황·인 화합물", ["이름", "뼈대", "이 절에서 하는 일"], [
        ["sulfide", "R–S–R", "CH₃I를 공격해 sulfonium 염이 된다"],
        ["sulfonium", "R₃S⁺", "sulfide를 알킬화한 생성물"],
        ["sulfoxide", "R₂S=O", "CH₃I를 72시간에 걸쳐 공격한다"],
        ["sulfoxonium", "R₃S⁺=O", "sulfoxide를 알킬화한 생성물"],
        ["phosphine", "R₃P", "할로젠화 알킬을 공격해 phosphonium 염이 된다"],
        ["phosphonium", "R₄P⁺", "phosphine을 알킬화한 생성물. 상이동 촉매로도 쓴다"],
        ["phosphite", "P(OR)₃", "Arbuzov 반응의 출발물"],
        ["phosphonate", "R–P(=O)(OR)₂", "Arbuzov 반응의 생성물. P–C 결합이 하나 있다"],
        ["phosphate", "O=P(OR)₃", "Mitsunobu 조건에서 만드는 인산 에스터. P–C 결합이 없다"],
    ]),
]

THEME = dict(id="T05", name="기타 친핵체: 시아노·황·인·nitrite", section="4.2.4", pages="233-236",
             reactions=reactions, left_out=left_out, mechanisms=mechanisms, concepts=concepts, facts=facts, cells=cells,
             nodes=nodes, compare=compare, cards=cards)
