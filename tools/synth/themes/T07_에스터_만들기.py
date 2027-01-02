"""T7 아실화: 에스터 만들기 (4.4.1, 책 243-251쪽).
a1 바퀴 = 243-246쪽 그림 10장(p124b 3장 · p125a 3장 · p125b 2장 · p128a 2장).
a2 바퀴 = 247-251쪽 그림 10장(p128b 3장 · p129a 2장 · p129b 1장 · p130a 3장 · p130b 1장, 251쪽 p130b_fig2 는 4.4.2 라 left_out).
수율은 note 에만 적는다. 단계와 화살표는 b·c 단계에서 mechanisms 로 따로 적는다.
반응식 없이 본문에만 나오는 것(기질이 적혀 있지 않아 반응으로 만들지 않음):
  243쪽 SOCl₂·PCl₃·PBr₃·PCl₅ = 카복실산 → 산할로젠화물의 일반적인 방법(4.2.1 에서 이미 다룸), 단 OH 같은 산에 민감한 작용기가 있으면 피한다
  244쪽 PPh₃ + NBS 혼합물 = 산브로민화물을 얻는 다른 길 · 삼차아민(diisopropylethylamine, 1,2,2,6,6-pentamethylpiperidine) = 입체 장애가 큰 알코올에 쓰는 더 센 조건
  245쪽 imidazole = pyridine 대신 쓸 수 있으나 carbonyldiimidazole(CDI) 쪽이 더 쓰인다
  246쪽 1-cyclohexyl-3-(2-morpholinoethyl)carbodiimide metho-p-toluenesulfonate, diisopropylcarbodiimide(D-i-PC) = DCC 대신 쓰는 카보다이이미드
  246쪽 DMAP 염산염 = DCC/DMAP 에스터화가 HCl 이 있을 때 더 잘 되는 것을 이용 · 락톤화는 분자간 반응을 피하려고 묽게 한다
  247쪽 2-chloroisoxazolium 양이온 = 2-chloropyridinium 과 같은 틀로 카복실산을 활성화한다(책 그림에 네모로 따로 그려져 있다)
  248쪽 pyridine-2-thioester 가 센 아실화제인 까닭 = 떨어져 나온 pyridine-2-thiol 이 더 안정한 토토머 pyridine-2-thione 으로 바뀌어 평형이 생성물로 기운다 ·
        CuSO₄ 같은 2가 구리염과 착물을 이루면 더 빨라져 입체 장애가 큰 에스터에 쓴다 · 거대고리 락톤에는 pyridin-2-yl, imidazol-2-yl, di(4-t-butyl-1-isopropylimidazol-2-yl) disulfide
  249쪽 ZnCl₂ 같은 Lewis 산 · Ti(IV)+TMSCl+산무수물 · 금속 triflate(Sc, Bi, Yb, Lu) = 촉매량으로 카복실산을 acyl triflate 로 활성화, DMAP 같은 염기와 DCC·D-i-PC·산무수물을 함께 쓴다
        (책의 "yitterbum triflate Yi(...)" 는 ytterbium triflate Yb(OSO₂CF₃)₃ 의 오식이다 — 교재 오류 목록 249쪽)
  250쪽 Bi(OTf)₃ = acetic anhydride 뿐 아니라 반응성이 낮은 benzoic·pivalic anhydride 도 활성화한다
  251쪽 TMSOTf = 산무수물을 온화하게 활성화하지만 물에 아주 약해 무수 조건이 필요하다
"""
from schema import rxn, mol

# simvastatin 전구체: TBDMS 로 가린 락톤 + 데칼린의 이차 알코올(책 그림의 쐐기를 따름, 자동 인식 m4).
SIMVA_OL = "C[C@@H]1C=C2C=C[C@H](C)[C@H](CC[C@@H]3C[C@@H](O[Si](C)(C)C(C)(C)C)CC(=O)O3)C2[C@@H](O)C1"
SIMVA_ES = "C[C@@H]1C=C2C=C[C@H](C)[C@H](CC[C@@H]3C[C@@H](O[Si](C)(C)C(C)(C)C)CC(=O)O3)C2[C@@H](OC(=O)C(C)(C)CC)C1"
# lovastatin 전구체: 같은 골격의 메틸 아세탈형(자동 인식 m8 의 에스터에서 아실기를 떼어 알코올로 적음)
LOVA_OL = "O[C@H]1C[C@@H](C)C=C2C=C[C@H](C)[C@H](CC[C@@H]3C[C@@H](O[Si](C)(C)C(C)(C)C)C[C@H](OC)O3)[C@H]21"
LOVA_ES = ("CC[C@H](C)C(=O)O[C@H]1C[C@@H](C)C=C2C=C[C@H](C)[C@H](CC[C@@H]3C[C@@H](O[Si](C)(C)C(C)(C)C)"
           "C[C@H](OC)O3)[C@H]21")
# rotenone 합성 중간체: 5-hydroxy-2-(prop-1-en-2-yl)-2,3-dihydrobenzofuran-4-카복실산의 칼륨염과 그 산염화물
ROT_K = "C=C(C)C1Cc2c(ccc(C(=O)[O-])c2O)O1.[K+]"
ROT_CL = "C=C(C)C1Cc2c(ccc(C(=O)Cl)c2O)O1"
# Cbz-L-valine 과 그 아마이드(4-위치 OH 를 Boc 카보네이트로 가린 아릴글라이신 에스터와 이음)
CBZ_VAL = "O=C(OCc1ccccc1)N[C@@H](C(C)C)C(=O)O"
ARGLY = "CCOC(=O)C(N)c1ccc(OC(=O)OC(C)(C)C)cc1"
DIPEP = "CCOC(=O)C(NC(=O)[C@@H](NC(=O)OCc1ccccc1)C(C)C)c1ccc(OC(=O)OC(C)(C)C)cc1"

# ── 247-251쪽 구조 ──
# ω-하이드록시 카복실산과 그 거대고리 락톤(자동 인식 p128b_m3 의 15원자 고리를 따름)
HO_ACID = "OCCCCCCCCCCCCCC(=O)O"
MACROLIDE = "O=C1CCCCCCCCCCCCCO1"
# colletodiol: 아세토나이드로 가린 seco 산 → macrodiolide → 산성 수지로 아세토나이드 제거
COLLETO_SECO = "C[C@H](C[C@H]1OC(C)(C)O[C@@H]1/C=C/C(=O)O)OC(=O)/C=C/C[C@@H](C)O"
COLLETO_PG = "C[C@@H]1C/C=C/C(=O)O[C@H](C)C[C@H]2OC(C)(C)O[C@H]2/C=C/C(=O)O1"
COLLETO = "C[C@@H]1C/C=C/C(=O)O[C@H](C)C[C@H](O)[C@H](O)/C=C/C(=O)O1"
# enterobactin 전구체: Cbz 세린 셋이 이어진 사슬과 그 삼중 락톤
ENTERO_SECO = ("O=C(N[C@@H](COC(=O)[C@H](COC(=O)[C@H](CO)NC(=O)OCc1ccccc1)NC(=O)OCc1ccccc1)C(=O)O)"
               "OCc1ccccc1")
ENTERO_TRI = ("O=C(N[C@H]1COC(=O)[C@@H](NC(=O)OCc2ccccc2)COC(=O)[C@@H](NC(=O)OCc2ccccc2)COC1=O)"
              "OCc1ccccc1")
# Yamaguchi 거대고리 락톤화의 seco 산(책 그림, 자동 인식 p129b_m6)과 그 락톤(출발물에서 닫아 적음)
YAMA_SECO = "CC[C@H](O)[C@@](C)(O)C#C[C@@](C)(O)[C@H](C)C[C@H](C)[C@H](O)C(C)C(=O)O"
YAMA_LACTONE = "CC[C@H]1[C@@](C)(O)C#C[C@@](C)(O)[C@H](C)C[C@H](C)[C@H](O)C(C)C(=O)O1"
# 멘톨과 그 에스터 · (20S)-camptothecin 과 그 20-O-아실체(Boc 은 바른 구조 N-CO-O-t-Bu 로 적음)
MENTHOL = "CC(C)[C@H]1CC[C@H](C)C[C@@H]1O"
MENTHYL_PR = "CC(C)[C@H]1CC[C@H](C)C[C@@H]1OC(=O)CC"
MENTHYL_PIV = "CC(C)[C@H]1CC[C@H](C)C[C@@H]1OC(=O)C(C)(C)C"
CAMPTO = "CC[C@@]1(O)C(=O)OCc2c1cc1n(c2=O)Cc2cc3ccccc3nc2-1"
CAMPTO_ES = "CC[C@@]1(OC(=O)C(C)NC(=O)OC(C)(C)C)C(=O)OCc2c1cc1n(c2=O)Cc2cc3ccccc3nc2-1"
# 플루오린 스테로이드: 11-OH·21-OH 를 가진 아세토나이드와 그 21-아세테이트·11,21-다이아세테이트
STEROID_DIOL = "CC1(C)O[C@@H]2C[C@@H]3C(C)(CC(O)[C@]4(F)C5(C)C=CC(=O)C=C5[C@@H](F)C[C@@]34C)[C@]2(C(=O)CO)O1"
STEROID_MONO = ("CC(=O)OCC(=O)[C@@]12OC(C)(C)O[C@@H]1C[C@H]1[C@]2(C)C[C@H](O)[C@]2(F)C3(C)C=CC(=O)"
                "C=C3[C@@H](F)C[C@@]12C")
STEROID_DI = ("CC(=O)OCC(=O)[C@@]12OC(C)(C)O[C@@H]1C[C@H]1[C@]3(C)C[C@H](F)C4=CC(=O)C=C[C@]4(C)"
              "[C@@]3(F)[C@@H](OC(C)=O)C[C@@]12C")

reactions = [
    # ── 243쪽 산할로젠화물을 만들어 바로 에스터로 ──
    rxn("r01", "243", "CCC(C)(C)C(=O)O", "SOCl₂", "CCC(C)(C)C(=O)Cl", cond="환류", fig="p124b_fig1",
        note="2,2-dimethylbutanoic acid → 그 산염화물. 카복실산의 OH 를 이탈능력이 큰 Cl 로 바꿔 아실화 시약을 만드는 첫 단계다. "
             "SOCl₂·PCl₃·PBr₃·PCl₅ 는 쉽고 확실하지만, 분자에 OH 같은 산에 민감한 작용기가 있으면 쓰지 않는다(본문). "
             "책 자동 인식 SMILES(m1)는 메틸 하나를 I 로 읽었다 — 그림대로 2,2-다이메틸로 적었다"),
    rxn("r02", "243", SIMVA_OL, "위 산염화물, 4-DMAP, pyridine", SIMVA_ES, cond="100 ℃, 4 h", fig="p124b_fig1",
        note="simvastatin 합성의 한 단계. 데칼린의 이차 알코올만 아실화되고 TBDMS 로 가린 알코올과 락톤은 그대로다. "
             "입체중심은 건드리지 않는다(아실화는 C–O 가 아니라 O–H 를 바꾼다). 그 뒤 TBDMS 를 떼면 simvastatin 이다. "
             "DMAP 는 촉매, pyridine 은 나오는 HCl 을 받는 염기다"),
    rxn("r03", "243", ROT_K, "(COCl)₂", ROT_CL, cond="benzene", fig="p124b_fig2",
        note="rotenone 합성의 한 단계. 산이나 그 염을 oxalyl chloride 와 반응시키면 반응액이 중성으로 유지되므로, "
             "이중결합·페놀 OH 처럼 민감한 작용기가 있어도 카복실산만 골라 산염화물로 바꾼다(본문). "
             "책 그림의 오른쪽 생성물은 자동 인식이 C(=O)Cl 을 CH₃ 로 읽었다(m6) — 그림대로 산염화물로 적었다"),
    rxn("r04", "243", "*C(=O)[O-].[K+]", "(COCl)₂", "*C(=O)Cl", fig="p124b_fig3",
        note="일반식(메커니즘 그림). carboxylate 음이온이 oxalyl chloride 를 공격해 옥살릴 혼합무수물-염화물이 되고, "
             "떨어진 Cl⁻ 가 카복실 쪽 C=O 를 치면 이 혼합무수물이 쪼개져 CO₂ 와 CO 를 내놓으며 산염화물이 남는다. "
             "기체가 빠져나가므로 되돌아가지 않는다"),
    # ── 244쪽 산무수물·산브로민화물 ──
    rxn("r05", "244", "*C(=O)O", "(COCl)₂ 1 eq.", "*C(=O)OC(=O)*", fig="p125a_fig1",
        note="일반식. 카복실산 두 분자에 oxalyl chloride 한 당량을 쓰면 산염화물에서 멈추지 않고 산무수물이 된다 — "
             "같은 시약이라도 당량으로 생성물이 갈린다. 함께 나오는 것은 CO₂ + CO + 2HCl"),
    rxn("r06", "244", "*C(=O)O", "Ph₃P⁺Br Br⁻ (PPh₃ + Br₂ 또는 CCl₄)", "*C(=O)Br", fig="p125a_fig2",
        note="일반식. Mitsunobu 와 같은 틀이다: 카복실산의 산소가 인에 붙어 acyloxyphosphonium 이온(B)이 되면 "
             "OH 가 O=PPh₃ 라는 아주 좋은 이탈기로 바뀌고, Br⁻ 가 C=O 를 쳐서 산브로민화물이 된다. "
             "PPh₃-NBS 혼합물로도 된다(본문). 인-산소 결합이 세다는 것이 몰이 힘이다"),
    rxn("r07", "244", "*C(=O)Cl", "pyridine, 그다음 R¹OH", "*C(=O)O[1*]", fig="p125a_fig3",
        note="일반식. pyridine 은 HCl 을 받는 염기로만 넣은 줄 알기 쉽지만, 실제로는 산염화물과 먼저 반응해 "
             "N-acylpyridinium 염(반응성이 더 큰 아실화제)을 만든다 — 그래서 반응이 빨라진다. "
             "전자 주는기가 있으면 이 역할이 더 강해져 4-dimethylaminopyridine(DMAP)은 5~20 mol% 만으로 촉매가 된다. "
             "책 그림의 공명식은 DMAP 의 질소 고립전자쌍이 고리로 밀려 들어가 고리 질소가 더 친핵적이 됨을 보인다"),
    # ── 245쪽 CDI(carbonyldiimidazole) ──
    rxn("r08", "245", "*C(=O)O", "carbonyldiimidazole (CDI)", "*C(=O)n1ccnc1", fig="p125b_fig1",
        note="일반식. 카복실산이 CDI 와 만나 1-acylimidazole(아실화제)이 되고 imidazole 과 CO₂ 가 빠진다. "
             "CO₂ 가 날아가므로 되돌아가지 않는다. imidazolide 가 좋은 아실화제인 까닭은 그 아마이드 결합이 약하기 때문이다: "
             "N₁ 의 고립전자쌍이 고리의 6π 에 묶여 있어 보통의 아마이드에서 보는 N → C=O 비편재화 안정화가 거의 없다. "
             "게다가 N₃ 가 쉽게 양성자화되어 imidazole 의 이탈성이 커진다. 산에 약한 화합물의 아실화에 알맞다(본문)"),
    rxn("r09", "245", CBZ_VAL, "i) CDI  ii) ArCH(NH₂)CO₂Et", DIPEP, fig="p125b_fig2",
        note="67%. Cbz-발린을 CDI 로 활성화한 뒤 아릴글라이신 에스터의 아민과 이어 펩타이드(아마이드)를 만든다. "
             "imidazolide 는 알코올과는 에스터, 아민과는 아마이드를 준다(본문). "
             "Cbz·Boc 카보네이트·에틸 에스터는 그대로 남는다 — 온화한 조건이라는 증거다. "
             "아릴글라이신 쪽 입체중심은 책 그림에 표시가 없어 적지 않았다"),
    rxn("r10", "245", "O=C(O)c1ccc(Br)cc1", "CDI", "O=C(c1ccc(Br)cc1)n1ccnc1", fig="p125b_fig2",
        note="4-bromobenzoic acid 의 imidazolide. 책 그림은 여기서 t-BuO… 로 이어지지만 오른쪽 아래가 찢겨 "
             "시약과 생성물이 보이지 않는다(교재 오류 목록 245쪽) — 여기 적은 단계까지만 묻고 그다음은 묻지 않는다"),
    # ── 246쪽 DCC ──
    rxn("r11", "246", "O=C(O)C(c1ccccc1)c1ccccc1", "DCC, DMAP, EtOH", "CCOC(=O)C(c1ccccc1)c1ccccc1",
        cond="실온", fig="p128a_fig1",
        note="diphenylacetic acid → 그 에틸 에스터. 카복실산이 DCC 의 N=C=N 에 붙어 O-acylisourea(A)가 되면 "
             "이탈기가 요소(dicyclohexylurea)가 되어 알코올이 쉽게 친핵성 치환을 한다. "
             "아주 안정한 DCU 가 떨어져 나오는 것이 몰이 힘이고, 그래서 실온에서 진행된다"),
    rxn("r12", "246", LOVA_OL, "(S)-2-methylbutanoic acid, DCC, DMAP", LOVA_ES, fig="p128a_fig2",
        note="lovastatin 합성의 한 단계. 데칼린의 이차 알코올만 아실화되고 TBDMS·메틸 아세탈은 남는다. "
             "DCC 는 아미노산으로 polypeptide 를 만들 때에도 많이 쓴다(본문). "
             "책 본문은 'DCC를 촉매로' 라고 적었지만 DCC 는 DCU 로 바뀌며 소모되는 짝지음 시약이고 촉매는 DMAP 다"
             "(교재 오류 목록 246쪽) — 누가 촉매인지는 묻지 않는다. "
             "그림 아래의 1-cyclohexyl-3-(2-morpholinoethyl)carbodiimide 염은 DCC 대신 쓰는 물에 잘 녹는 카보다이이미드다"),
    # ── 247쪽 DCC/DMAP·HCl 로 거대고리 락톤, 그리고 2-chloro-1-methylpyridinium(Mukaiyama) ──
    rxn("r13", "247", HO_ACID, "DCC, DMAP·HCl", MACROLIDE, fig="p128b_fig1",
        note="95%. ω-하이드록시 카복실산 한 분자의 양 끝이 만나 큰 고리 락톤이 된다(분자내 에스터화). "
             "분자간 반응(이합체·고분자)과 경쟁하므로 묽게 해서 자기 꼬리를 만날 확률을 높인다(본문 246쪽). "
             "DMAP 의 염산염을 쓰면 HCl 이 있어 더 잘 된다. 사슬의 CH₂ 개수는 책 그림으로 세기 어려워 "
             "자동 인식 생성물(15원자 고리)을 따랐고 고리 크기는 묻지 않는다"),
    rxn("r14", "247", COLLETO_SECO, "DCC, DMAP·HCl", COLLETO_PG, cond="CHCl₃", fig="p128b_fig1",
        note="82%. colletodiol 합성. 한 분자 안의 카복실산과 이차 알코올이 만나 14원자 두 에스터 고리(macrodiolide)가 된다. "
             "아세토나이드로 가린 1,2-다이올은 그대로다. 책 그림의 자동 인식은 이 아세토나이드를 t-부틸 에터 둘로 잘못 읽었다 — "
             "그림대로 아세토나이드로 적었다"),
    rxn("r15", "247", COLLETO_PG, "Dowex 50W-8H⁺ 수지, MeOH", COLLETO, fig="p128b_fig1",
        note="같은 그림의 다음 단계. 산성 수지로 아세토나이드를 떼어 다이올(colletodiol)로 만든다 — 아실화가 아니라 보호기 제거이고 "
             "보호기는 T9·T10 에서 따로 다룬다. 여기서는 '락톤을 먼저 닫고 나중에 보호기를 푼다'는 순서만 본다"),
    rxn("r16", "247", "*C(=O)O", "2-chloro-1-methylpyridinium 염 (Mukaiyama 시약)", "*C(=O)Oc1cccc[n+]1C",
        fig="p128b_fig2",
        note="일반식. 카복실산의 산소가 2번 자리를 치고(첨가) Cl⁻ 가 떨어져(제거) 1-methyl-2-acyloxypyridinium 염이 된다 — "
             "책 그림의 대괄호 안이 그 첨가 중간체다. 이탈기가 1-methylpyridin-2-one 이라는 아주 안정한 분자로 바뀌는 것이 몰이 힘이다. "
             "같은 틀의 2-chloroisoxazolium 양이온도 쓴다"),
    rxn("r17", "247", "*C(=O)Oc1cccc[n+]1C", "R¹OH (또는 아민·싸이올)", "*C(=O)O[1*]", fig="p128b_fig2",
        note="일반식. 활성화된 염이 친핵체와 만나 에스터가 되고 1-methylpyridin-2-one(Cn1ccccc1=O)이 빠진다. "
             "아민이면 아마이드, 싸이올이면 thioester 가 된다 — 친핵체만 바뀔 뿐 아실화제는 같다"),
    rxn("r18", "247", "O=C(O)CCCCO", "2-chloro-1-methylpyridinium iodide, Et₃N", "O=C1CCCCO1", cond="CH₂Cl₂",
        fig="p128b_fig3",
        note="89%. 5-hydroxypentanoic acid → δ-발레로락톤. 같은 시약이 분자내 에스터화(락톤 생성)에도 쓰인다는 예다. "
             "Et₃N 은 카복실산의 양성자를 받아 친핵성이 큰 carboxylate 로 만든다"),
    # ── 248쪽 pyridine-2-thioester ──
    rxn("r19", "248", "*C(=O)O", "2,2'-dipyridyl disulfide, PPh₃", "*C(=O)Sc1ccccn1", fig="p129a_fig1",
        note="일반식. 인이 S–S 를 끊고 들어가 카복실산을 활성화해 pyridine-2-thioester 를 만든다. "
             "함께 나오는 O=PPh₃ 의 센 P=O 결합이 몰이 힘이다(r06 과 같은 원리). "
             "이 thioester 는 보통 에스터보다 반응성이 커서, 친핵체를 아실화한 뒤 나오는 pyridine-2-thiol 이 "
             "더 안정한 토토머 pyridine-2-thione 으로 바뀌며 평형을 생성물 쪽으로 끌어당긴다"),
    rxn("r20", "248", "*C(=O)O", "pyridin-2-yl thiochloroformate, R₃N", "*C(=O)Sc1ccccn1", fig="p129a_fig1",
        note="일반식. 같은 thioester 를 얻는 다른 길. 혼합 무수물 꼴을 거쳐 CO₂ 와 R₃N·HCl 이 빠진다 — "
             "기체가 날아가므로 되돌아가지 않는다"),
    rxn("r21", "248", ENTERO_SECO, "di(4-t-butyl-1-isopropylimidazol-2-yl) disulfide, Ph₃P", ENTERO_TRI,
        fig="p129a_fig2",
        note="70%. enterobactin 합성. Cbz 로 가린 세린 세 개가 이어진 사슬의 끝 카복실산과 끝 알코올이 만나 12원자 삼중 락톤이 된다. "
             "거대고리 락톤은 항생제·천연물에 흔하고 민감한 작용기를 함께 가지므로 이런 온화한 disulfide/PPh₃ 조건을 쓴다"),
    # ── 249쪽 Yamaguchi(2,4,6-trichlorobenzoyl chloride) ──
    rxn("r22", "249", "CCCC(C)C(=O)O", "2,4,6-trichlorobenzoyl chloride, Et₃N",
        "CCCC(C)C(=O)OC(=O)c1c(Cl)cc(Cl)cc1Cl", fig="p129b_fig1",
        note="Yamaguchi 방법의 1단계. 두 카복실 사이에 혼합 산무수물을 만든다. "
             "2,4,6-위치의 염소와 그 입체 장애 때문에 다음 단계에서 친핵체는 trichlorobenzoyl 쪽이 아니라 "
             "우리가 원하는 아실 탄소를 골라 친다 — 혼합 무수물에서 '어느 쪽이 아실화되나'를 푸는 장치다"),
    rxn("r23", "249", "CCCC(C)C(=O)OC(=O)c1c(Cl)cc(Cl)cc1Cl", "DMAP, 그다음 i-PrOH", "CCCC(C)C(=O)OC(C)C",
        fig="p129b_fig1",
        note=">95%. Yamaguchi 2단계. DMAP 가 혼합 무수물을 쳐서 acylpyridinium 이온(책 그림의 대괄호)을 만들고, "
             "떨어진 trichlorobenzoate 가 짝이온이 된다. 이 이온을 이차 알코올 i-PrOH 가 쳐서 에스터가 된다. "
             "입체 장애가 큰 알코올에도 쓰는 까닭이 여기 있다(아실화제가 아주 반응성이 크다)"),
    rxn("r24", "249", YAMA_SECO, "2,4,6-trichlorobenzoyl chloride, i) Et₃N  ii) DMAP", YAMA_LACTONE,
        fig="p129b_fig1",
        note="67%. 같은 방법의 거대고리 락톤화. 여러 OH 가운데 에틸이 붙은 이차 알코올만 고리를 닫고 나머지 OH 는 남는다. "
             "책 그림의 자동 인식 생성물은 메틸 하나를 빠뜨려 출발물과 원자 수가 맞지 않았다 — 출발물 그림을 기준으로 "
             "락톤을 닫아 적었고, 이 화합물의 메틸 개수와 R/S 는 묻지 않는다"),
    # ── 250쪽 금속 triflate ──
    rxn("r25", "250", MENTHOL, "propanoic acid, Sc(OTf)₃ 1 mol%, (4-NO₂-C₆H₄CO)₂O", MENTHYL_PR, fig="p130a_fig1",
        note=">95%. 멘톨 같은 입체 장애가 큰 이차 알코올의 에스터화. Sc(OTf)₃ 는 촉매량(1 mol%)만 쓰고, "
             "실제 아실화제는 산무수물이 카복실산과 만나 만든 혼합 무수물이다 — 금속이 카보닐 산소에 붙어 탄소를 더 친전자성으로 만든다"),
    rxn("r26", "250", "CC(C)(C)O", "chloroacetic acid, Sc(OTf)₃ 0.6 eq, D-i-PC 3.0 eq, DMAP 3.0 eq",
        "CC(C)(C)OC(=O)CCl", fig="p130a_fig1",
        note="삼차 알코올(t-BuOH)의 에스터화. 삼차 알코올은 친핵성이 약하고 산이 있으면 오히려 탈수·SN1 로 빠지기 쉬운데, "
             "이 조건은 온화해서 에스터가 된다. 촉매량이 아니라 0.6 당량을 쓴 것에 주의"),
    rxn("r27", "250", CAMPTO, "N-Boc-(-)-alanine, Sc(OTf)₃ 0.6 eq, D-i-PC 3.0 eq, DMAP 3.0 eq", CAMPTO_ES,
        cond="CH₂Cl₂", stereo="양쪽 입체중심 유지(95%, 99% ee)", fig="p130a_fig2",
        note="항암제 (20S)-camptothecin 의 20번 삼차 알코올을 아실화한다 — 삼차 알코올이고 바로 옆이 락톤이라 어려운 자리다. "
             "아실화는 C–O 가 아니라 O–H 를 바꾸므로 20S 는 그대로고 아미노산 쪽도 라세미화하지 않는다(99% ee). "
             "책 그림의 보호기는 N-O-CO-t-Bu 로 그려져 있으나 Boc 은 N-CO-O-t-Bu 다(교재 오류 목록 250쪽) — 바른 구조로 적었다. "
             "(-)-알라닌의 R/S 는 책 그림만으로 정하지 않았고 묻지 않는다"),
    rxn("r28", "250", MENTHOL, "(t-BuCO)₂O, Bi(OTf)₃ 3 mol%", MENTHYL_PIV, cond="CH₂Cl₂, 25 ℃", fig="p130a_fig3",
        note="98%. Bi(OTf)₃ 는 pivalic anhydride 처럼 입체 장애가 커서 반응성이 낮은 산무수물도 활성화한다. "
             "r25 와 견주면 '촉매(금속 triflate)는 그대로, 아실화제만 바꾼' 짝이다"),
    # ── 251쪽 TMSOTf ──
    rxn("r29", "251", STEROID_DIOL, "Ac₂O 1.1 eq, TMSOTf 2 mol%", STEROID_MONO, cond="0 ℃, 5 분", fig="p130b_fig1",
        note="정량적. 스테로이드의 일차 알코올(21번 CH₂OH)만 아세틸화되고 11번 이차 알코올은 남는다 — "
             "당량(1.1)과 짧은 시간으로 고르는 자리 선택성이다. 입체 장애가 작은 일차 알코올이 빠르다"),
    rxn("r30", "251", STEROID_DIOL, "Ac₂O 과량, TMSOTf 2 mol%", STEROID_DI, cond="0 ℃, 0.5 h", fig="p130b_fig1",
        note="정량적. 같은 기질에 산무수물을 과량 쓰고 시간을 늘리면 이차 알코올까지 아세틸화된다 — "
             "r29 와 짝이 되는 '조건만 바꿔 생성물이 갈리는' 예(r01 과 r05 의 당량 차이와 같은 교훈). "
             "TMSOTf 는 물에 아주 약해 무수 조건이 필요하다"),
]

cards = {
    "반응성_사다리": ("아실 유도체의 반응성 차례 — 떠나는 것의 짝산 pKa", [
        mol("*C(=O)[Cl:1]", "산할로젠화물 — Cl⁻ (pKa −7)", {1: "lg"}),
        mol("*C(=O)[O:1]C(C)=O", "산무수물 — carboxylate (4.76)", {1: "lg"}),
        mol("*C(=O)[S:1]C", "thioester — RS⁻ (에스터보다 잘 떠난다)", {1: "lg"}),
        mol("*C(=O)[O:1]C", "에스터 — RO⁻ (15.9)", {1: "lg"}),
        mol("*C(=O)[N:1](C)C", "아마이드 — R₂N⁻ (38)", {1: "lg"}),
        mol("*C(=O)[O-]", "carboxylate — 떠날 것이 없다"),
    ]),
    "활성화된_아실화제": ("이 절의 시약이 만드는 아실화제 — 초록이 떠나는 조각", [
        mol("*C(=O)[Cl:1]", "산염화물 (SOCl₂·(COCl)₂) — Cl⁻", {1: "lg"}),
        mol("*C(=O)[O:1]C(=O)c1c(Cl)cc(Cl)cc1Cl", "혼합 무수물 (Yamaguchi) — trichlorobenzoate", {1: "lg"}),
        mol("*C(=O)[O:1][P+](c1ccccc1)(c1ccccc1)c1ccccc1", "acyloxyphosphonium (PPh₃+Br₂) — O=PPh₃", {1: "lg"}),
        mol("*C(=O)[n:1]1ccnc1", "1-acylimidazole (CDI) — imidazole", {1: "lg"}),
        mol("*C(=O)[O:1]C(=NC1CCCCC1)NC1CCCCC1", "O-acylisourea (DCC) — 요소(DCU)", {1: "lg"}),
        mol("*C(=O)[O:1]c1cccc[n+]1C", "2-acyloxypyridinium (Mukaiyama) — 1-methylpyridin-2-one", {1: "lg"}),
        mol("*C(=O)[S:1]c1ccccn1", "pyridine-2-thioester — pyridine-2-thione", {1: "lg"}),
        mol("*C(=O)[n+:1]1ccc(N(C)C)cc1", "N-acylpyridinium (DMAP) — DMAP", {1: "lg"}),
    ]),
    "풀어_볼_기질": ("3-Methylbutane-1,3-diol", [
        mol("OCCC(C)(C)O", "왼쪽은 일차 알코올, 오른쪽은 삼차 알코올"),
    ]),
}


THEME = dict(id="T07", name="아실화: 에스터 만들기", section="4.4.1", pages="243-251",
             reactions=reactions,
             left_out=[("p130b_fig2", "251쪽 Schotten-Baumann 아마이드 합성 — 4.4.2 아마이드(T8)에서 다룬다")], cards=cards, mechanisms=[], concepts=[], facts=[], cells=[], compare=[])
