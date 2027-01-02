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
             reactions=reactions, left_out=left_out, mechanisms=mechanisms, concepts=[], facts=[], cells=cells,
             nodes=nodes, compare=compare, cards=cards)
