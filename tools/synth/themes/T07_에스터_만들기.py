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
from schema import rxn, mol, mech, step, cell, table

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

def new(smi, label="", roles=None, turn=None):
    return mol(smi, label, roles, turn, reagent=True)


PPH3 = "[P:20](c1ccccc1)(c1ccccc1)c1ccccc1"
PPH3P = "[P+:20](c1ccccc1)(c1ccccc1)c1ccccc1"
ET3N = "[N:30]([CH2:31][CH3:32])([CH2:33][CH3:34])[CH2:35][CH3:36]"
ET3NH = "[N+:30]([H:6])([CH2:31][CH3:32])([CH2:33][CH3:34])[CH2:35][CH3:36]"
# DMAP: 고리 질소(5)가 친핵체, 4번 자리의 NMe2 가 전자를 민다
DMAP = "[n:5]1ccc(N(C)C)cc1"
# imidazole 고리: 화살표가 고리 전자를 건드리므로 이중결합 자리를 적은 대로 쓴다 (A = 카보네이트에 남는 쪽, B = 아실기를 받는 쪽)
IM_A = "[N:12]1C=C[N:13]=C1"
IM_B = "[N:14]1C=C[N:15]=[CH:16]1"
IMB_CAT = "[N+:15]1=[CH:16][N:14]([H:5])C=C1"
PY = "[n:40]1ccccc1"
PYH = "[n+:40]1([H:7])ccccc1"
# Mukaiyama 시약(2-chloro-1-methylpyridinium): 2번 탄소(46)를 치면 방향족성이 잠깐 깨지므로 이중결합 자리를 적은 대로 쓴다
MUK = "[N+:40]1([CH3:41])=[C:46]([Cl:47])[CH:42]=[CH:43][CH:44]=[CH:45]1"
MUK_ADD = "[C:46]1([Cl:47])[N:40]([CH3:41])[CH:45]=[CH:44][CH:43]=[CH:42]1"
MUK_CAT = "[C:46]1=[N+:40]([CH3:41])[CH:45]=[CH:44][CH:43]=[CH:42]1"
PYONE = "[O:4]=[C:46]1[N:40]([CH3:41])[CH:45]=[CH:44][CH:43]=[CH:42]1"

mechanisms = [
    mech("T07-m01", "Oxalyl chloride 로 카복실산염을 산염화물로 바꾸기", "(COCl)₂", cond="benzene",
         start="carboxylate (R = CH₃, K⁺ 는 구경만 한다)", reactions=["r03", "r04"], page="243",
         source="교재 243쪽 그림이 carboxylate 의 공격 → 옥살릴 혼합무수물 → CO₂·CO 와 산염화물까지 그린다. "
                "마지막 조각남을 한 장으로 그린 것과 Cl⁻ 가 다시 아실 탄소를 치는 차례는 보탠 것이다(교재에 없음)",
         also="마지막 두 단계를 한 장으로 합쳐 혼합무수물이 곧바로 CO₂·CO·산염화물로 갈라지는 그림", fix=[("spread", 6), ("spread", 2)], steps=[
        step("Carboxylate 의 산소가 oxalyl chloride 를 침", "카보닐 첨가",
             [mol("[CH3:1][C:2](=[O:3])[O-:4]", "carboxylate (R = CH₃, K⁺ 는 구경만 한다)", {4: "nu"}),
              new("[Cl:5][C:6](=[O:7])[C:8](=[O:9])[Cl:10]", "oxalyl chloride", {6: "e"})],
             [mol("[CH3:1][C:2](=[O:3])[O:4][C:6]([O-:7])([Cl:5])[C:8](=[O:9])[Cl:10]", "사면체 중간체")],
             [(4, 6), ((6, 7), 7)], say="음전하를 띤 산소가 카보닐 탄소에 붙고 C=O 전자쌍은 산소로 올라간다",
             why="카복실산 그대로는 산소의 친핵성이 약하다. 염으로 만들면(또는 염기를 넣으면) 산소가 음전하를 띠어 친핵체가 된다. "
                 "산을 쓰지 않으므로 반응액이 중성으로 유지된다(243쪽)"),
        step("Cl⁻ 가 떨어져 혼합무수물이 됨", "제거 (카보닐 되생김)",
             [mol("[CH3:1][C:2](=[O:3])[O:4][C:6]([O-:7])([Cl:5])[C:8](=[O:9])[Cl:10]", "사면체 중간체", {5: "lg"})],
             [mol("[CH3:1][C:2](=[O:3])[O:4][C:6](=[O:7])[C:8](=[O:9])[Cl:10]", "옥살릴 혼합무수물-염화물"),
              mol("[Cl-:5]", "Cl⁻", {5: "nu"})],
             [(7, (6, 7)), ((6, 5), 5)], say="산소의 전자쌍이 내려와 C=O 를 다시 만들고 Cl⁻ 를 밀어낸다",
             why="여기까지가 '활성화' 다. 카복실산의 OH 자리가 떠나기 좋은 옥살릴 조각으로 바뀌었다"),
        step("Cl⁻ 가 이번에는 아실 탄소를 침", "카보닐 첨가",
             [mol("[CH3:1][C:2](=[O:3])[O:4][C:6](=[O:7])[C:8](=[O:9])[Cl:10]", "옥살릴 혼합무수물-염화물", {2: "e"}),
              mol("[Cl-:5]", "Cl⁻", {5: "nu"})],
             [mol("[CH3:1][C:2]([O-:3])([Cl:5])[O:4][C:6](=[O:7])[C:8](=[O:9])[Cl:10]", "두 번째 사면체 중간체")],
             [(5, 2), ((2, 3), 3)], say="앞 단계에서 떨어져 나온 Cl⁻ 가 친핵체로 되돌아온다",
             why="혼합무수물에는 아실 탄소가 둘이다. Cl⁻ 는 옥살릴 쪽이 아니라 우리 쪽 탄소를 쳐야 산염화물이 된다 — "
                 "옥살릴 쪽을 치면 출발물로 되돌아갈 뿐이고, 다음 단계에서 기체가 빠져나가는 쪽만 남는다"),
        step("옥살릴 조각이 떠나 산염화물이 됨", "제거 (카보닐 되생김)",
             [mol("[CH3:1][C:2]([O-:3])([Cl:5])[O:4][C:6](=[O:7])[C:8](=[O:9])[Cl:10]", "두 번째 사면체 중간체",
                  {4: "lg"})],
             [mol("[CH3:1][C:2](=[O:3])[Cl:5]", "산염화물"),
              mol("[O-:4][C:6](=[O:7])[C:8](=[O:9])[Cl:10]", "옥살릴 음이온", {4: "lg"})],
             [(3, (2, 3)), ((2, 4), 4)], say="C=O 가 되살아나며 옥살릴 음이온이 떨어져 나간다",
             why="보통의 무수물이라면 여기서 carboxylate 가 떨어져 되돌아갈 수 있다. 옥살릴 음이온은 다음 단계에서 "
                 "기체로 흩어져 버리므로 되돌아갈 길이 없다"),
        step("옥살릴 음이온이 CO₂ 를 내놓고 갈라짐", "조각남",
             [mol("[O-:4][C:6](=[O:7])[C:8](=[O:9])[Cl:10]", "옥살릴 음이온", {8: "lg"})],
             [mol("[O:4]=[C:6]=[O:7]", "CO₂ ↑"), mol("[C-:8](=[O:9])[Cl:10]", "chlorocarbonyl 음이온")],
             [(4, (4, 6)), ((6, 8), 8)],
             say="산소가 전자쌍을 밀어 CO₂ 를 만들고, C–C 전자쌍은 남는 탄소에 실린다",
             why="남은 chlorocarbonyl 음이온은 곧 Cl⁻ 를 내놓고 일산화탄소(CO)로 흩어진다(한 장 더 그리지 않았다). "
                 "기체 둘(CO₂·CO)이 반응액에서 빠져나가므로 되돌아갈 길이 없고, 부산물이 기체와 HCl 뿐이라 "
                 "뒤처리가 쉽고 산이 쌓이지 않는다 — oxalyl chloride 가 온화한 까닭이다")]),

    mech("T07-m02", "PPh₃ + Br₂ 로 산브로민화물 만들기", "Ph₃P⁺Br Br⁻ (PPh₃ + Br₂), Et₃N",
         start="카복실산 (R = CH₃CH₂)", reactions=["r06"], page="244",
         source="교재 244쪽은 Ph₃P⁺Br Br⁻ 가 생기는 것과 acyloxyphosphonium 이온을 거친다는 것을 적고 Mitsunobu 와 같은 틀이라고 말한다. "
                "염기(Et₃N)로 먼저 양성자를 떼는 단계는 보탠 것이다(교재에 없음) — 양성자가 붙은 채로는 산소가 인을 치기 어렵다. "
                "PPh₃ 가 Br₂ 를 쳐서 Ph₃P⁺–Br 가 생기는 앞 단계는 따로 그리지 않고 시약으로 적었다(244쪽이 그 이온을 시약으로 적는다)", fix=[("spread", 20)], steps=[
        step("염기가 카복실산의 양성자를 가져감", "양성자 이동",
             [mol("[CH3:1][CH2:2][C:3](=[O:4])[O:5][H:6]", "카복실산 (R = CH₃CH₂)", {6: "h"}), new(ET3N, "Et₃N", {30: "nu"})],
             [mol("[CH3:1][CH2:2][C:3](=[O:4])[O-:5]", "carboxylate", {5: "nu"}),
              mol(ET3NH, "Et₃NH⁺", {6: "h"})],
             [(30, 6), ((5, 6), 5)], say="삼차아민이 O–H 의 양성자를 받는다",
             pka="카복실산 약 4.9 · Et₃NH⁺ 10.8. 염기 쪽이 훨씬 약한 산이므로 거의 다 넘어간다",
             why="중성 카복실산의 산소가 포스포늄을 치면 양이온 둘이 겹친 꼴이 되어 값이 너무 비싸다. 먼저 음이온으로 만든다"),
        step("Carboxylate 의 산소가 인을 침", "인에서의 치환",
             [mol("[CH3:1][CH2:2][C:3](=[O:4])[O-:5]", "carboxylate", {5: "nu"}),
              new(f"[Br:21]{PPH3P}", "Ph₃P⁺–Br (PPh₃ + Br₂ 에서 생긴다)", {20: "e", 21: "lg"})],
             [mol(f"[CH3:1][CH2:2][C:3](=[O:4])[O:5]{PPH3P}", "acyloxyphosphonium 이온"),
              mol("[Br-:21]", "Br⁻", {21: "nu"})],
             [(5, 20), ((20, 21), 21)], say="산소가 인에 붙고 Br⁻ 가 떨어져 나온다",
             why="이것이 활성화다. 떠나지 못하던 HO⁻·RCO₂⁻ 자리가 '인이 붙은 산소', 곧 O=PPh₃ 로 떠날 수 있는 자리로 바뀌었다. "
                 "Mitsunobu(테마 3)에서 알코올에 했던 일을 카복실산에 하는 셈이다(244쪽)"),
        step("Br⁻ 가 아실 탄소를 침", "카보닐 첨가",
             [mol(f"[CH3:1][CH2:2][C:3](=[O:4])[O:5]{PPH3P}", "acyloxyphosphonium 이온", {3: "e"}),
              mol("[Br-:21]", "Br⁻", {21: "nu"})],
             [mol(f"[CH3:1][CH2:2][C:3]([O-:4])([Br:21])[O:5]{PPH3P}", "사면체 중간체")],
             [(21, 3), ((3, 4), 4)], say="Br⁻ 가 탄소에 붙고 C=O 전자쌍은 산소로 올라간다",
             why="Br⁻ 는 친핵성이 크지만 염기성은 약해 양성자를 떼어 가지 않는다"),
        step("O=PPh₃ 가 떠나 산브로민화물이 됨", "제거 (카보닐 되생김)",
             [mol(f"[CH3:1][CH2:2][C:3]([O-:4])([Br:21])[O:5]{PPH3P}", "사면체 중간체", {5: "lg"})],
             [mol("[CH3:1][CH2:2][C:3](=[O:4])[Br:21]", "산브로민화물"),
              mol(f"[O-:5]{PPH3P}", "Ph₃P⁺–O⁻ (= O=PPh₃, 전자쌍을 받은 그대로 적었다)", {5: "lg"})],
             [(4, (3, 4)), ((3, 5), 5)], say="C=O 가 되살아나며 산소가 인을 데리고 떠난다",
             why="몰이 힘은 아주 센 P=O 결합이다(약 544 kJ/mol). 인이 산소를 가져가 버리므로 되돌아가지 않는다 — "
                 "테마 3의 Mitsunobu, 테마 5의 인 화합물과 같은 장치다")]),

    mech("T07-m03", "Pyridine·DMAP 가 아실화를 빠르게 하는 까닭 (촉매 회전)", "DMAP 5 mol%, pyridine, 그다음 EtOH",
         start="acetyl chloride (R = CH₃, 친핵체는 에탄올로 적었다)", reactions=["r02", "r07"], page="244",
         source="교재 244쪽은 산할로젠화물 + pyridine → N-acylpyridinium 이 반응성이 큰 아실화제가 된다는 것과 DMAP 의 공명식을 싣는다. "
                "알코올이 들어와 에스터가 되고 DMAP 가 풀려나는 뒷부분은 같은 쪽의 '촉매' 라는 말을 단계로 푼 것이다(교재에 없음)", steps=[
        step("DMAP 의 고리 질소가 산염화물을 침", "카보닐 첨가",
             [mol("[CH3:1][C:2](=[O:3])[Cl:4]", "acetyl chloride (R = CH₃, 친핵체는 에탄올로 적었다)", {2: "e"}),
              new(DMAP, "DMAP (촉매)", {5: "nu"})],
             [mol(f"[CH3:1][C:2]([O-:3])([Cl:4]){DMAP.replace('[n:5]', '[n+:5]')}", "사면체 중간체")],
             [(5, 2), ((2, 3), 3)], say="고리 질소의 고립전자쌍이 카보닐 탄소에 붙는다",
             why="4번 자리 N(CH₃)₂ 의 고립전자쌍이 고리로 밀려 들어가 고리 질소를 더 친핵적으로 만든다(244쪽 공명식). "
                 "Pyridine 도 같은 일을 하지만 느리다"),
        step("Cl⁻ 가 떨어져 N-acylpyridinium 이 됨", "제거 (카보닐 되생김)",
             [mol(f"[CH3:1][C:2]([O-:3])([Cl:4]){DMAP.replace('[n:5]', '[n+:5]')}", "사면체 중간체", {4: "lg"})],
             [mol(f"[CH3:1][C:2](=[O:3]){DMAP.replace('[n:5]', '[n+:5]')}", "N-acylpyridinium 이온"),
              mol("[Cl-:4]", "Cl⁻")],
             [(3, (2, 3)), ((2, 4), 4)], say="C=O 가 되살아나며 Cl⁻ 가 떨어진다",
             why="여기가 교재가 짚는 자리다. pyridine 을 '부산물 HCl 을 없애려고' 넣는 줄 알기 쉽지만, 실제로는 먼저 "
                 "산염화물과 반응해 반응성이 더 큰 아실화제를 만든다(244쪽). 양전하를 띤 고리가 아실 탄소에서 전자를 당긴다"),
        step("알코올이 acylpyridinium 을 침", "카보닐 첨가",
             [mol(f"[CH3:1][C:2](=[O:3]){DMAP.replace('[n:5]', '[n+:5]')}", "N-acylpyridinium 이온", {2: "e"}),
              new("[CH3:10][CH2:11][O:12][H:13]", "에탄올 (친핵체)", {12: "nu"})],
             [mol(f"[CH3:1][C:2]([O-:3])([O+:12]([H:13])[CH2:11][CH3:10]){DMAP.replace('[n:5]', '[n+:5]')}",
                  "사면체 중간체")],
             [(12, 2), ((2, 3), 3)], say="알코올의 산소가 탄소에 붙는다",
             why="중성 알코올로도 충분하다. 아실화제가 양이온이라 탄소가 매우 친전자성이기 때문이다 — "
                 "산염화물을 알코올과 그냥 섞을 때보다 훨씬 빠르다"),
        step("DMAP 가 떠나 촉매로 되돌아감", "제거 (카보닐 되생김)",
             [mol(f"[CH3:1][C:2]([O-:3])([O+:12]([H:13])[CH2:11][CH3:10]){DMAP.replace('[n:5]', '[n+:5]')}",
                  "사면체 중간체", {5: "lg"})],
             [mol("[CH3:1][C:2](=[O:3])[O+:12]([H:13])[CH2:11][CH3:10]", "양성자가 남은 에스터"),
              mol(DMAP, "DMAP (되살아남)", {5: "lg"})],
             [(3, (2, 3)), ((2, 5), 5)], say="C=O 가 되살아나며 DMAP 가 중성 분자로 빠져나온다",
             why="떠나는 것이 중성의 안정한 DMAP 라 잘 떠난다. 이 단계에서 촉매가 그대로 되돌아오므로 5~20 mol% 로 충분하다(244쪽)"),
        step("Pyridine 이 남은 양성자를 받음", "양성자 이동",
             [mol("[CH3:1][C:2](=[O:3])[O+:12]([H:13])[CH2:11][CH3:10]", "양성자가 남은 에스터", {13: "h"}),
              new(PY, "pyridine (염기)", {40: "nu"})],
             [mol("[CH3:1][C:2](=[O:3])[O:12][CH2:11][CH3:10]", "에스터"),
              mol(PYH.replace("[H:7]", "[H:13]"), "pyridinium 이온", {13: "h"})],
             [(40, 13), ((12, 13), 12)], say="넣어 둔 염기가 양성자를 받아 간다",
             pka="양성자가 붙은 에스터 약 −6.5 · pyridinium 5.2. 양성자는 염기 쪽으로 간다",
             why="여기서야 pyridine 이 '산을 받는 염기' 로 움직인다. 촉매(DMAP)와 염기(pyridine)는 서로 다른 일을 한다 — "
                 "둘 다 넣는 까닭이다")]),

    mech("T07-m04", "CDI 가 카복실산을 imidazolide 로 바꾸기", "carbonyldiimidazole (CDI)",
         start="카복실산 (R = CH₃)", reactions=["r08", "r09", "r10"], page="245",
         source="교재 245쪽은 카복실산 + CDI → 1-acylimidazole + imidazole + CO₂ 와, imidazolide 가 좋은 아실화제인 까닭(N₁ 의 "
                "고립전자쌍이 고리의 6π 에 묶여 있다는 것)을 적는다. 일곱 단계의 화살표는 그 반응식을 풀어 쓴 것이다(교재에 없음). "
                "활성화가 혼합무수물(아실 카보네이트)을 거치고 부산물이 CO₂ 라는 것은 "
                "https://en.wikipedia.org/wiki/Carbonyldiimidazole 도 같게 적는다. "
                "imidazole 고리는 화살표가 고리 전자를 건드리므로 이중결합 자리를 적은 대로 그렸다",
         also="양성자가 오가는 차례를 다르게 그린 그림(실제로는 양성자 이동이 매우 빨라 차례를 정하기 어렵다)", steps=[
        step("카복실산의 산소가 CDI 의 카보닐을 침", "카보닐 첨가",
             [mol("[CH3:1][C:2](=[O:3])[O:4][H:5]", "카복실산 (R = CH₃)", {4: "nu"}),
              new(f"[O:11]=[C:10]({IM_A}){IM_B}", "CDI (carbonyldiimidazole)", {10: "e"})],
             [mol(f"[CH3:1][C:2](=[O:3])[O+:4]([H:5])[C:10]([O-:11])({IM_A}){IM_B}", "사면체 중간체")],
             [(4, 10), ((10, 11), 11)], say="중성 산소의 고립전자쌍이 탄소에 붙고 C=O 전자쌍은 산소로 올라간다",
             why="CDI 의 카보닐은 아주 친전자성이다. 양쪽에 붙은 imidazole 의 질소가 전자를 밀어 주지 못하기 때문인데, "
                 "그 까닭은 마지막 단계에서 본다"),
        step("Imidazolide 가 떨어져 혼합무수물이 됨", "제거 (카보닐 되생김)",
             [mol(f"[CH3:1][C:2](=[O:3])[O+:4]([H:5])[C:10]([O-:11])({IM_A}){IM_B}", "사면체 중간체", {14: "lg"})],
             [mol(f"[CH3:1][C:2](=[O:3])[O+:4]([H:5])[C:10](=[O:11]){IM_A}", "양성자가 남은 혼합무수물"),
              mol(IM_B.replace("[N:14]", "[N-:14]"), "imidazolide 음이온", {14: "nu"})],
             [(11, (10, 11)), ((10, 14), 14)], say="산소의 전자쌍이 내려와 C=O 를 만들고 imidazole 질소를 밀어낸다",
             why="카복실산의 OH 자리가 '카보네이트' 조각으로 바뀌었다. 이것이 활성화다"),
        step("Imidazolide 가 양성자를 받음", "양성자 이동",
             [mol(f"[CH3:1][C:2](=[O:3])[O+:4]([H:5])[C:10](=[O:11]){IM_A}", "양성자가 남은 혼합무수물", {5: "h"}),
              mol(IM_B.replace("[N:14]", "[N-:14]"), "imidazolide 음이온", {14: "nu"})],
             [mol(f"[CH3:1][C:2](=[O:3])[O:4][C:10](=[O:11]){IM_A}", "혼합무수물 (아실 카보네이트)"),
              mol(IM_B.replace("[N:14]1", "[N:14]1([H:5])"), "imidazole", {5: "h"})],
             [(14, 5), ((4, 5), 4)], say="음이온이 양성자를 받아 중성 imidazole 이 된다",
             pka="양성자가 붙은 에스터 약 −6.5 · imidazole 의 N–H 약 14.5. 양성자는 질소 쪽으로 간다",
             why="떨어져 나온 imidazole 은 버려지지 않는다. 다음 단계에서 친핵체로 되돌아온다"),
        step("Imidazole 이 이번에는 우리 쪽 아실 탄소를 침", "카보닐 첨가",
             [mol(f"[CH3:1][C:2](=[O:3])[O:4][C:10](=[O:11]){IM_A}", "혼합무수물 (아실 카보네이트)", {2: "e"}),
              mol(IM_B.replace("[N:14]1", "[N:14]1([H:5])"), "imidazole", {15: "nu"})],
             [mol(f"[CH3:1][C:2]([O-:3])([O:4][C:10](=[O:11]){IM_A}){IMB_CAT}", "두 번째 사면체 중간체")],
             [(15, 2), ((2, 3), 3)], say="다른 쪽 질소(고립전자쌍이 고리 바깥을 보는 질소)가 카보닐 탄소에 붙는다",
             why="혼합무수물에는 아실 탄소가 둘인데, 카보네이트 쪽을 치면 CDI 꼴로 되돌아갈 뿐이다. "
                 "우리 쪽을 치는 길만 다음 단계에서 CO₂ 를 내놓으며 끝까지 간다"),
        step("카보네이트 음이온이 떠남", "제거 (카보닐 되생김)",
             [mol(f"[CH3:1][C:2]([O-:3])([O:4][C:10](=[O:11]){IM_A}){IMB_CAT}", "두 번째 사면체 중간체", {4: "lg"})],
             [mol(f"[CH3:1][C:2](=[O:3]){IMB_CAT}", "양성자가 남은 1-acylimidazole"),
              mol(f"[O-:4][C:10](=[O:11]){IM_A}", "카보네이트 음이온", {4: "lg"})],
             [(3, (2, 3)), ((2, 4), 4)], say="C=O 가 되살아나며 카보네이트 음이온이 떨어져 나간다"),
        step("카보네이트 음이온이 CO₂ 를 내놓음", "조각남",
             [mol(f"[O-:4][C:10](=[O:11]){IM_A}", "카보네이트 음이온", {12: "lg"})],
             [mol("[O:4]=[C:10]=[O:11]", "CO₂ ↑"),
              mol(IM_A.replace("[N:12]", "[N-:12]"), "imidazolide 음이온", {12: "nu"})],
             [(4, (4, 10)), ((10, 12), 12)], say="산소가 전자쌍을 밀어 CO₂ 를 만들고 imidazole 질소는 음이온으로 떨어진다",
             why="여기가 되돌아갈 수 없게 만드는 자리다. CO₂ 가 기체로 빠져나가므로 반응이 끝까지 기운다(245쪽)"),
        step("남은 양성자가 빠지며 고리가 제자리로 돌아감", "양성자 이동",
             [mol(f"[CH3:1][C:2](=[O:3]){IMB_CAT}", "양성자가 남은 1-acylimidazole", {5: "h"}),
              mol(IM_A.replace("[N:12]", "[N-:12]"), "imidazolide 음이온", {12: "nu"})],
             [mol("[CH3:1][C:2](=[O:3])[N:15]1C=C[N:14]=[CH:16]1", "1-acylimidazole (아실화제)"),
              mol(IM_A.replace("[N:12]1", "[N:12]1([H:5])"), "imidazole", {5: "h"})],
             [(12, 5), ((14, 5), 14), (14, (14, 16)), ((16, 15), 15)],
             say="음이온이 양성자를 받아 가고, 질소에 남은 전자쌍이 고리로 들어가 양전하를 지운다",
             why="마지막 화살표 둘이 이 시약의 핵심을 보인다. 아실기가 붙은 질소의 고립전자쌍은 이렇게 고리 쪽으로 쓰여 "
                 "C=O 를 안정화하는 데 쓰이지 못한다(245쪽: 고리의 6π 에 묶여 있다). 그래서 보통의 아마이드와 달리 "
                 "친핵체가 치면 쉽게 끊겨 에스터·아마이드를 준다"),
    ]),

    mech("T07-m05", "DCC 로 에스터 만들기 (Steglich 에스터화)", "DCC, DMAP, EtOH", cond="실온",
         start="diphenylacetic acid", reactions=["r11", "r12"], page="246",
         source="교재 246쪽은 카복실산이 DCC 와 O-acylisourea 를 만들고 알코올이 쳐서 에스터와 요소(DCU)가 된다는 것을 적는다. "
                "양성자가 어디로 옮겨 가는지는 보탠 것이다(교재에 없음). DCU 가 몰이 힘이라는 것과 DMAP 가 N-acylurea 부반응을 "
                "막는다는 것은 https://en.wikipedia.org/wiki/Steglich_esterification 를 따랐다",
         also="DMAP 가 있을 때는 알코올 대신 DMAP 가 먼저 쳐서 acylpyridinium 을 거친 다음 알코올이 친다", fix=[("spread", 2), ("swap", 20, 21, 23)], steps=[
        step("카보다이이미드의 질소가 양성자를 받음", "양성자 이동",
             [mol("[H:5][O:4][C:2](=[O:3])[CH:1](c1ccccc1)c1ccccc1", "diphenylacetic acid", {5: "h"}, turn=(1, 2)),
              new("C1CCCCC1[N:11]=[C:10]=[N:12]C1CCCCC1", "DCC (dicyclohexylcarbodiimide)", {11: "nu"}, turn=(11, 10))],
             [mol("[O-:4][C:2](=[O:3])[CH:1](c1ccccc1)c1ccccc1", "carboxylate", {4: "nu"}),
              mol("C1CCCCC1[N+:11]([H:5])=[C:10]=[N:12]C1CCCCC1", "양성자가 붙은 DCC", {5: "h", 10: "e"})],
             [(11, 5), ((4, 5), 4)], say="카복실산이 DCC 에 양성자를 준다",
             pka="카복실산 약 4.9 · 카보다이이미드의 짝산 약 4~5. 두 쪽이 비슷해 양쪽이 함께 있다",
             why="양성자가 붙으면 가운데 탄소가 훨씬 친전자성이 되고, 동시에 carboxylate 라는 친핵체가 생긴다 — "
                 "한 걸음으로 양쪽이 준비된다"),
        step("Carboxylate 가 가운데 탄소를 쳐서 O-acylisourea 가 됨", "첨가",
             [mol("[O-:4][C:2](=[O:3])[CH:1](c1ccccc1)c1ccccc1", "carboxylate", {4: "nu"}),
              mol("C1CCCCC1[N+:11]([H:5])=[C:10]=[N:12]C1CCCCC1", "양성자가 붙은 DCC", {10: "e"})],
             [mol("[CH:1](c1ccccc1)(c1ccccc1)[C:2](=[O:3])[O:4][C:10](=[N:12]C1CCCCC1)[N:11]([H:5])C1CCCCC1",
                  "O-acylisourea", turn=(4, 2))],
             [(4, 10), ((10, 11), 11)], say="산소가 탄소에 붙고 C=N 전자쌍은 질소로 올라가 N–H 가 된다",
             why="이것이 활성화다. 이제 카복실산의 OH 자리에 '요소가 될 조각' 이 붙어 있어 알코올이 칠 수 있다. "
                 "형식으로 보면 에스터화에서 빠져나올 물을 DCC 가 미리 받아 두는 셈이다"),
        step("알코올이 아실 탄소를 침", "카보닐 첨가",
             [mol("[CH:1](c1ccccc1)(c1ccccc1)[C:2](=[O:3])[O:4][C:10](=[N:12]C1CCCCC1)[N:11]([H:5])C1CCCCC1",
                  "O-acylisourea", {2: "e"}), new("[CH3:22][CH2:23][O:20][H:21]", "에탄올 (친핵체)", {20: "nu"})],
             [mol("[CH:1](c1ccccc1)(c1ccccc1)[C:2]([O-:3])([O+:20]([H:21])[CH2:23][CH3:22])[O:4]"
                  "[C:10](=[N:12]C1CCCCC1)[N:11]([H:5])C1CCCCC1", "사면체 중간체")],
             [(20, 2), ((2, 3), 3)], say="알코올의 산소가 탄소에 붙는다",
             why="DMAP 를 넣으면 알코올 대신 DMAP 가 먼저 쳐서 acylpyridinium 을 만들고(pyridine·DMAP 메커니즘) 그쪽이 훨씬 빠르다. "
                 "DMAP 가 없으면 O-acylisourea 가 기다리는 동안 1,3-자리옮김으로 N-acylurea 가 되어 버리는데, 이것은 알코올과 더는 반응하지 않는다"),
        step("양성자가 음이온이 된 산소로 옮겨 감", "양성자 이동",
             [mol("[CH:1](c1ccccc1)(c1ccccc1)[C:2]([O-:3])([O+:20]([H:21])[CH2:23][CH3:22])[O:4]"
                  "[C:10](=[N:12]C1CCCCC1)[N:11]([H:5])C1CCCCC1", "사면체 중간체", {21: "h"})],
             [mol("[CH:1](c1ccccc1)(c1ccccc1)[C:2]([O:3][H:21])([O:20][CH2:23][CH3:22])[O:4]"
                  "[C:10](=[N:12]C1CCCCC1)[N:11]([H:5])C1CCCCC1", "중성 사면체 중간체", {21: "h"})],
             [(3, 21), ((20, 21), 20)], say="새로 붙은 산소의 양성자가 같은 탄소의 음전하를 띤 산소로 옮겨 간다",
             why="양전하와 음전하를 함께 없앤다. 다음 단계에서 밀어 줄 고립전자쌍이 준비된다"),
        step("요소 조각이 떠나 에스터가 됨", "제거 (카보닐 되생김)",
             [mol("[CH:1](c1ccccc1)(c1ccccc1)[C:2]([O:3][H:21])([O:20][CH2:23][CH3:22])[O:4]"
                  "[C:10](=[N:12]C1CCCCC1)[N:11]([H:5])C1CCCCC1", "중성 사면체 중간체", {4: "lg"})],
             [mol("[CH:1](c1ccccc1)(c1ccccc1)[C:2](=[O+:3][H:21])[O:20][CH2:23][CH3:22]", "양성자가 남은 에스터"),
              mol("[O-:4][C:10](=[N:12]C1CCCCC1)[N:11]([H:5])C1CCCCC1", "요소 음이온", {4: "lg"})],
             [(3, (2, 3)), ((2, 4), 4)], say="OH 의 산소가 전자쌍을 밀어 C=O 를 만들고 요소 조각이 떨어져 나간다",
             why="떠나는 것이 아주 안정한 dicyclohexylurea(DCU)가 될 음이온이라 잘 떠난다. "
                 "DCU 는 용매에 거의 녹지 않아 가라앉으므로 평형이 더욱 생성물 쪽으로 기운다"),
        step("요소 음이온이 양성자를 받음", "양성자 이동",
             [mol("[CH:1](c1ccccc1)(c1ccccc1)[C:2](=[O+:3][H:21])[O:20][CH2:23][CH3:22]", "양성자가 남은 에스터",
                  {21: "h"}),
              mol("[O-:4][C:10](=[N:12]C1CCCCC1)[N:11]([H:5])C1CCCCC1", "요소 음이온", {4: "nu"}, turn=(4, 10))],
             [mol("[CH:1](c1ccccc1)(c1ccccc1)[C:2](=[O:3])[O:20][CH2:23][CH3:22]", "에틸 에스터"),
              mol("[O:4]([H:21])[C:10](=[N:12]C1CCCCC1)[N:11]([H:5])C1CCCCC1", "isourea (DCU 의 토토머)", {21: "h"})],
             [(4, 21), ((3, 21), 3)], say="요소 음이온이 양성자를 받아 간다",
             why="받은 isourea 는 곧 토토머가 바뀌어 요소(DCU, 두 질소에 H 가 하나씩)가 된다 — 한 장 더 그리지 않았다. "
                 "이 단계로 두 분자가 모두 중성이 되어 반응이 끝난다")]),

    mech("T07-m06", "Mukaiyama 시약으로 에스터 만들기",
         "2-chloro-1-methylpyridinium 염 (Mukaiyama 시약), Et₃N, 그다음 EtOH",
         start="카복실산 (R = CH₃)", reactions=["r16", "r17"], page="247",
         source="교재 247쪽 그림은 카복실산이 2-chloro-1-methylpyridinium 염을 쳐서 생기는 첨가 중간체를 대괄호 안에 "
                "그리고, 친핵체가 들어와 에스터와 1-methylpyridin-2-one 이 되는 것까지 그린다. 염기로 먼저 양성자를 떼는 단계와 "
                "낱낱의 화살표는 보탠 것이다(교재에 없음). 친핵체는 에탄올로 적었다",
         also="카복실산이 양성자를 단 채로 2번 자리를 치고 나중에 염기가 양성자를 떼어 가는 차례로 그린 그림", steps=[
        step("염기가 카복실산의 양성자를 가져감", "양성자 이동",
             [mol("[CH3:1][C:2](=[O:3])[O:4][H:5]", "카복실산 (R = CH₃)", {5: "h"}),
              new(ET3N, "Et₃N", {30: "nu"})],
             [mol("[CH3:1][C:2](=[O:3])[O-:4]", "carboxylate", {4: "nu"}),
              mol(ET3NH.replace("[H:6]", "[H:5]"), "Et₃NH⁺", {5: "h"})],
             [(30, 5), ((4, 5), 4)], say="삼차아민이 O–H 의 양성자를 받는다",
             pka="카복실산 약 4.9 · Et₃NH⁺ 10.8. 염기 쪽이 훨씬 약한 산이므로 거의 다 넘어간다",
             why="양이온인 피리디늄 염을 치려면 친핵체가 음전하를 띠는 쪽이 유리하다. 테마 4의 2-fluoro-1-methylpyridinium "
                 "반응에서 알코올을 먼저 음이온으로 만들던 것과 같은 준비다"),
        step("Carboxylate 의 산소가 고리의 2번 탄소를 침", "방향족 고리에서의 첨가",
             [mol("[CH3:1][C:2](=[O:3])[O-:4]", "carboxylate", {4: "nu"}),
              new(MUK, "2-chloro-1-methylpyridinium (Mukaiyama 시약)", {46: "e"})],
             [mol(f"[CH3:1][C:2](=[O:3])[O:4]{MUK_ADD}", "첨가 중간체 (교재 그림의 대괄호 안)")],
             [(4, 46), ((46, 40), 40)], say="산소가 2번 탄소에 붙고 C=N⁺ 전자쌍은 질소로 올라간다",
             why="여기서는 카보닐이 아니라 방향족 고리의 탄소를 친다. 고리가 방향족성을 잠깐 잃는 값을 치르지만, "
                 "양전하를 띤 질소가 전자쌍을 받아 중성이 되므로 수지가 맞는다 — 질소가 전자를 받아 주는 자리이기 때문에 "
                 "2번과 4번 자리만 이렇게 반응한다"),
        step("Cl⁻ 가 떨어져 2-아실옥시피리디늄이 됨", "제거 (방향족성 되생김)",
             [mol(f"[CH3:1][C:2](=[O:3])[O:4]{MUK_ADD}", "첨가 중간체 (교재 그림의 대괄호 안)", {47: "lg"})],
             [mol(f"[CH3:1][C:2](=[O:3])[O:4]{MUK_CAT}", "1-methyl-2-아실옥시피리디늄 이온"),
              mol("[Cl-:47]", "Cl⁻")],
             [(40, (40, 46)), ((46, 47), 47)], say="질소의 전자쌍이 고리로 내려오며 Cl⁻ 를 밀어낸다",
             why="여기까지가 활성화다. 카복실산의 OH 자리가 '피리디늄이 붙은 산소' 로 바뀌었다. "
                 "되돌아가지 못하게 미는 힘은 방향족성이 되살아나는 것이다"),
        step("알코올이 아실 탄소를 침", "카보닐 첨가",
             [mol(f"[CH3:1][C:2](=[O:3])[O:4]{MUK_CAT}", "1-methyl-2-아실옥시피리디늄 이온", {2: "e"}),
              new("[CH3:10][CH2:11][O:12][H:13]", "에탄올 (친핵체)", {12: "nu"})],
             [mol(f"[CH3:1][C:2]([O-:3])([O+:12]([H:13])[CH2:11][CH3:10])[O:4]{MUK_CAT}", "사면체 중간체")],
             [(12, 2), ((2, 3), 3)], say="알코올의 산소가 탄소에 붙고 C=O 전자쌍은 산소로 올라간다",
             why="양전하를 띤 고리가 아실 탄소에서 전자를 당겨 놓았으므로 중성 알코올로도 충분히 빠르다"),
        step("1-Methylpyridin-2-one 이 떠나 에스터가 됨", "제거 (카보닐 되생김)",
             [mol(f"[CH3:1][C:2]([O-:3])([O+:12]([H:13])[CH2:11][CH3:10])[O:4]{MUK_CAT}", "사면체 중간체", {4: "lg"})],
             [mol("[CH3:1][C:2](=[O:3])[O+:12]([H:13])[CH2:11][CH3:10]", "양성자가 남은 에스터"),
              mol(PYONE, "1-methylpyridin-2-one", {4: "lg"})],
             [(3, (2, 3)), ((2, 4), 4), (4, (4, 46)), ((46, 40), 40)],
             say="C=O 가 되살아나며 산소가 떨어져 나오고, 그 산소의 전자쌍이 고리 쪽으로 들어가 양전하를 지운다",
             why="이 시약의 핵심이 화살표 넷에 다 들어 있다. 떠나는 조각이 음이온으로 남지 않고 곧바로 아주 안정한 중성 분자 "
                 "1-methylpyridin-2-one(아마이드 꼴의 락탐)이 되기 때문에 잘 떠나고 되돌아오지 않는다 — "
                 "CO₂(CDI)·DCU(DCC)와 같은 장치이고, 쓰는 수단만 '안정한 락탐' 으로 바뀐 것이다"),
        step("염기가 남은 양성자를 받음", "양성자 이동",
             [mol("[CH3:1][C:2](=[O:3])[O+:12]([H:13])[CH2:11][CH3:10]", "양성자가 남은 에스터", {13: "h"}),
              new("[N:50]([CH2:51][CH3:52])([CH2:53][CH3:54])[CH2:55][CH3:56]", "Et₃N (남은 염기)", {50: "nu"})],
             [mol("[CH3:1][C:2](=[O:3])[O:12][CH2:11][CH3:10]", "에스터"),
              mol("[N+:50]([H:13])([CH2:51][CH3:52])([CH2:53][CH3:54])[CH2:55][CH3:56]", "Et₃NH⁺", {13: "h"})],
             [(50, 13), ((12, 13), 12)], say="넣어 둔 염기가 양성자를 받아 간다",
             pka="양성자가 붙은 에스터 약 −6.5 · Et₃NH⁺ 10.8. 양성자는 염기 쪽으로 간다",
             why="락톤을 만들 때 Et₃N 을 함께 넣는 까닭이다(247쪽 δ-발레로락톤). 산이 쌓이면 알코올이 양성자를 받아 "
                 "친핵성을 잃는다")]),

    mech("T07-m07", "Disulfide 와 PPh₃ 로 pyridine-2-thioester 만들기", "2,2'-dipyridyl disulfide, PPh₃",
         start="카복실산 (R = CH₃)", reactions=["r19"], page="248",
         source="교재 248쪽 그림은 카복실산 + 2,2'-dipyridyl disulfide + PPh₃ → pyridine-2-thioester + O=PPh₃ 와, "
                "떨어져 나온 pyridine-2-thiol 이 thione 으로 바뀌어 평형을 미는 것을 적는다. 다섯 단계로 나눈 것과 화살표는 "
                "보탠 것이다(교재에 없음) — 인이 S–S 를 끊고 들어간 뒤 carboxylate 가 인을 치는 차례는 같은 쪽이 Mitsunobu·"
                "acyloxyphosphonium 과 한 틀이라고 적은 것을 따랐다", fix=[("spread", 20), ("spread", 2), ("swap", 2, 3, 1)], steps=[
        step("PPh₃ 가 S–S 결합을 끊고 들어감", "황에서의 치환",
             [new(PPH3, "PPh₃", {20: "nu"}),
              new("[S:60]([S:61]c1ccccn1)c1ccccn1", "2,2'-dipyridyl disulfide", {60: "e", 61: "lg"})],
             [mol(f"[S:60](c1ccccn1){PPH3P}", "thiophosphonium 이온"),
              mol("[S-:61]c1ccccn1", "pyridine-2-thiolate", {61: "nu"})],
             [(20, 60), ((60, 61), 61)], say="인의 고립전자쌍이 황에 붙고 S–S 전자쌍은 다른 황에 실린다",
             why="인은 부드러운 친핵체라 황을 잘 친다. 이 한 걸음으로 '활성화할 인' 과 '나중에 아실기를 받을 황 음이온' 이 "
                 "함께 만들어진다 — 시약 하나가 두 몫을 한다"),
        step("Thiolate 가 카복실산의 양성자를 가져감", "양성자 이동",
             [new("[CH3:1][C:2](=[O:3])[O:4][H:5]", "카복실산 (R = CH₃)", {5: "h"}),
              mol("[S-:61]c1ccccn1", "pyridine-2-thiolate", {61: "nu"})],
             [mol("[CH3:1][C:2](=[O:3])[O-:4]", "carboxylate", {4: "nu"}),
              mol("[S:61]([H:5])c1ccccn1", "pyridine-2-thiol", {5: "h"})],
             [(61, 5), ((4, 5), 4)], say="황 음이온이 O–H 의 양성자를 받는다",
             pka="카복실산 약 4.9 · pyridine-2-thiol 약 10. 염기 쪽이 훨씬 약한 산이므로 양성자는 황으로 간다",
             why="따로 염기를 넣지 않아도 되는 까닭이다. 시약에서 나온 thiolate 가 염기 노릇까지 한다 — "
                 "민감한 작용기가 많은 거대고리 락톤에 이 조건을 쓰는 까닭 가운데 하나다"),
        step("Carboxylate 의 산소가 인을 침", "인에서의 치환",
             [mol("[CH3:1][C:2](=[O:3])[O-:4]", "carboxylate", {4: "nu"}),
              mol(f"[S:60](c1ccccn1){PPH3P}", "thiophosphonium 이온", {20: "e", 60: "lg"})],
             [mol(f"[CH3:1][C:2](=[O:3])[O:4]{PPH3P}", "acyloxyphosphonium 이온"),
              mol("[S-:60]c1ccccn1", "pyridine-2-thiolate", {60: "nu"})],
             [(4, 20), ((20, 60), 60)], say="산소가 인에 붙고 황 음이온이 떨어져 나온다",
             why="PPh₃ + Br₂ 에서 본 그 이온이 다시 나왔다. 다른 점은 떨어져 나온 것이 Br⁻ 가 아니라 "
                 "곧 아실기를 받을 thiolate 라는 것뿐이다"),
        step("Thiolate 가 아실 탄소를 침", "카보닐 첨가",
             [mol(f"[CH3:1][C:2](=[O:3])[O:4]{PPH3P}", "acyloxyphosphonium 이온", {2: "e"}),
              mol("[S-:60]c1ccccn1", "pyridine-2-thiolate", {60: "nu"})],
             [mol(f"[CH3:1][C:2]([O-:3])([S:60]c1ccccn1)[O:4]{PPH3P}", "사면체 중간체")],
             [(60, 2), ((2, 3), 3)], say="황이 탄소에 붙고 C=O 전자쌍은 산소로 올라간다",
             why="황은 크고 무른 친핵체라 친핵성이 크면서도 염기성은 약하다 — 양성자를 빼앗아 가는 대신 탄소를 친다"),
        step("O=PPh₃ 가 떠나 thioester 가 됨", "제거 (카보닐 되생김)",
             [mol(f"[CH3:1][C:2]([O-:3])([S:60]c1ccccn1)[O:4]{PPH3P}", "사면체 중간체", {4: "lg"})],
             [mol("[CH3:1][C:2](=[O:3])[S:60]c1ccccn1", "pyridine-2-thioester"),
              mol(f"[O-:4]{PPH3P}", "Ph₃P⁺–O⁻ (= O=PPh₃)", {4: "lg"})],
             [(3, (2, 3)), ((2, 4), 4)], say="C=O 가 되살아나며 산소가 인을 데리고 떠난다",
             why="몰이 힘은 센 P=O 결합이다. 남은 thioester 는 보통 에스터보다 반응성이 커서, 나중에 알코올이나 아민을 "
                 "아실화하고 떨어져 나온 pyridine-2-thiol 이 더 안정한 thione 으로 바뀌며 그 반응까지 앞으로 민다(248쪽)")]),

    mech("T07-m08", "Thiochloroformate 로 pyridine-2-thioester 만들기",
         "pyridin-2-yl thiochloroformate, Et₃N", start="카복실산 (R = CH₃)", reactions=["r20"], page="248",
         source="교재 248쪽은 pyridin-2-yl thiochloroformate 로도 같은 thioester 를 얻는다고 적고, 부산물이 CO₂ 와 R₃N·HCl 이라는 "
                "것을 적는다. 혼합무수물을 거치는 네 단계와 화살표는 그 부산물에서 이끌어 낸 것이다(교재에 없음). "
                "마지막 조각남을 한 단계로 그린 것은 사면체 중간체를 따로 그리지 않아도 원자와 전하가 맞기 때문이다", fix=[("spread", 71)], steps=[
        step("염기가 카복실산의 양성자를 가져감", "양성자 이동",
             [mol("[CH3:1][C:2](=[O:3])[O:4][H:5]", "카복실산 (R = CH₃)", {5: "h"}),
              new(ET3N, "Et₃N", {30: "nu"})],
             [mol("[CH3:1][C:2](=[O:3])[O-:4]", "carboxylate", {4: "nu"}),
              mol(ET3NH.replace("[H:6]", "[H:5]"), "Et₃NH⁺", {5: "h"})],
             [(30, 5), ((4, 5), 4)], say="삼차아민이 O–H 의 양성자를 받는다",
             pka="카복실산 약 4.9 · Et₃NH⁺ 10.8. 거의 다 넘어간다",
             why="부산물이 R₃N·HCl 이라는 것이 염기를 넣는다는 뜻이다(248쪽). 염으로 만들어 산소를 친핵체로 쓴다"),
        step("Carboxylate 의 산소가 thiochloroformate 를 침", "카보닐 첨가",
             [mol("[CH3:1][C:2](=[O:3])[O-:4]", "carboxylate", {4: "nu"}),
              new("[Cl:70][C:71](=[O:72])[S:73]c1ccccn1", "pyridin-2-yl thiochloroformate", {71: "e"})],
             [mol("[CH3:1][C:2](=[O:3])[O:4][C:71]([O-:72])([Cl:70])[S:73]c1ccccn1", "사면체 중간체")],
             [(4, 71), ((71, 72), 72)], say="산소가 카보닐 탄소에 붙고 C=O 전자쌍은 산소로 올라간다",
             why="이 시약의 탄소에는 Cl 과 S 가 붙어 있어 아주 친전자성이다. 카복실산 쪽이 아니라 시약 쪽 탄소를 치는 것에 주의한다"),
        step("Cl⁻ 가 떨어져 혼합무수물이 됨", "제거 (카보닐 되생김)",
             [mol("[CH3:1][C:2](=[O:3])[O:4][C:71]([O-:72])([Cl:70])[S:73]c1ccccn1", "사면체 중간체", {70: "lg"})],
             [mol("[CH3:1][C:2](=[O:3])[O:4][C:71](=[O:72])[S:73]c1ccccn1", "혼합무수물 (아실 thiocarbonate)"),
              mol("[Cl-:70]", "Cl⁻")],
             [(72, (71, 72)), ((71, 70), 70)], say="산소의 전자쌍이 내려와 C=O 를 다시 만들고 Cl⁻ 를 밀어낸다",
             why="여기까지가 활성화다. Cl⁻ 는 넣어 둔 Et₃N 과 만나 Et₃N·HCl 로 가라앉는다(248쪽)"),
        step("CO₂ 가 빠지며 황이 아실 탄소로 옮겨 감", "조각남 (고리 모양으로 한 번에)",
             [mol("[CH3:1][C:2](=[O:3])[O:4][C:71](=[O:72])[S:73]c1ccccn1", "혼합무수물 (아실 thiocarbonate)",
                  {73: "nu", 2: "e"})],
             [mol("[CH3:1][C:2](=[O:3])[S:73]c1ccccn1", "pyridine-2-thioester"),
              mol("[O:4]=[C:71]=[O:72]", "CO₂ ↑")],
             [((71, 73), 2), ((2, 4), (4, 71))],
             say="황–탄소 전자쌍이 우리 쪽 아실 탄소로 새 결합을 만들고, 끊어지는 C–O 전자쌍은 CO₂ 의 두 번째 이중결합이 된다",
             why="사면체 중간체를 거치지 않고 네 원자(C·O·C·S)가 고리 모양으로 늘어선 채 한 번에 옮겨 간다고 보면 원자와 전하가 모두 맞는다. "
                 "CO₂ 가 기체로 날아가므로 되돌아갈 길이 없다(248쪽) — 앞의 CDI 와 같은 몰이 힘이고, "
                 "같은 thioester 를 얻는 길이 둘이라는 것이 이 자리의 배울 점이다")]),

    mech("T07-m09", "Yamaguchi 방법 (acylpyridinium 이온이 생기는 데까지)",
         "2,4,6-trichlorobenzoyl chloride, Et₃N, 그다음 DMAP", start="2-methylpentanoic acid",
         reactions=["r22", "r23"], page="249",
         source="교재 248-249쪽은 카복실산이 2,4,6-trichlorobenzoyl chloride 와 혼합 산무수물을 만들고, 그것이 DMAP 와 "
                "반응해 acylpyridinium 이온이 되어 에스터화된다고 적는다(같은 쪽 그림의 대괄호가 그 이온이다). "
                "다섯 단계의 화살표는 그 문장을 푼 것이다(교재에 없음)",
         also="DMAP 가 어느 쪽을 치는지의 까닭을 다르게 풀이한 그림(대칭 무수물을 거친다는 풀이도 있다) — 어느 풀이든 결과는 같다", steps=[
        step("염기가 카복실산의 양성자를 가져감", "양성자 이동",
             [mol("[CH3:1][CH2:2][CH2:3][CH:4]([CH3:5])[C:6](=[O:7])[O:8][H:9]", "2-methylpentanoic acid", {9: "h"}),
              new(ET3N, "Et₃N", {30: "nu"})],
             [mol("[CH3:1][CH2:2][CH2:3][CH:4]([CH3:5])[C:6](=[O:7])[O-:8]", "carboxylate", {8: "nu"}),
              mol(ET3NH.replace("[H:6]", "[H:9]"), "Et₃NH⁺", {9: "h"})],
             [(30, 9), ((8, 9), 8)], say="삼차아민이 O–H 의 양성자를 받는다",
             pka="카복실산 약 4.9 · Et₃NH⁺ 10.8. 거의 다 넘어간다",
             why="1단계에서 Et₃N, 2단계에서 DMAP 를 차례로 넣는 까닭이 여기 있다(249쪽 i) Et₃N  ii) DMAP). "
                 "먼저 산을 염으로 만들어 두어야 산염화물을 칠 수 있다"),
        step("Carboxylate 가 trichlorobenzoyl chloride 를 침", "카보닐 첨가",
             [mol("[CH3:1][CH2:2][CH2:3][CH:4]([CH3:5])[C:6](=[O:7])[O-:8]", "carboxylate", {8: "nu"}),
              new("[Cl:10][C:11](=[O:12])c1c(Cl)cc(Cl)cc1Cl", "2,4,6-trichlorobenzoyl chloride", {11: "e"})],
             [mol("[CH3:1][CH2:2][CH2:3][CH:4]([CH3:5])[C:6](=[O:7])[O:8][C:11]([O-:12])([Cl:10])c1c(Cl)cc(Cl)cc1Cl",
                  "사면체 중간체")],
             [(8, 11), ((11, 12), 12)], say="산소가 산염화물의 카보닐 탄소에 붙는다",
             why="입체 장애가 큰 산염화물이지만, 치는 쪽이 작은 carboxylate 산소라 붙는 데는 탈이 없다"),
        step("Cl⁻ 가 떨어져 혼합 산무수물이 됨", "제거 (카보닐 되생김)",
             [mol("[CH3:1][CH2:2][CH2:3][CH:4]([CH3:5])[C:6](=[O:7])[O:8][C:11]([O-:12])([Cl:10])c1c(Cl)cc(Cl)cc1Cl",
                  "사면체 중간체", {10: "lg"})],
             [mol("[CH3:1][CH2:2][CH2:3][CH:4]([CH3:5])[C:6](=[O:7])[O:8][C:11](=[O:12])c1c(Cl)cc(Cl)cc1Cl",
                  "혼합 산무수물"),
              mol("[Cl-:10]", "Cl⁻")],
             [(12, (11, 12)), ((11, 10), 10)], say="C=O 가 되살아나며 Cl⁻ 가 떨어진다",
             why="여기까지가 1단계다(249쪽). 혼합 산무수물에는 아실 탄소가 둘이라, 다음에 들어오는 친핵체가 "
                 "어느 쪽을 치느냐가 이 방법의 전부다"),
        step("DMAP 가 덜 막힌 쪽 아실 탄소를 침", "카보닐 첨가",
             [mol("[CH3:1][CH2:2][CH2:3][CH:4]([CH3:5])[C:6](=[O:7])[O:8][C:11](=[O:12])c1c(Cl)cc(Cl)cc1Cl",
                  "혼합 산무수물", {6: "e"}),
              new("[n:20]1ccc(N(C)C)cc1", "DMAP", {20: "nu"})],
             [mol("[CH3:1][CH2:2][CH2:3][CH:4]([CH3:5])[C:6]([O-:7])([O:8][C:11](=[O:12])c1c(Cl)cc(Cl)cc1Cl)"
                  "[n+:20]1ccc(N(C)C)cc1", "사면체 중간체")],
             [(20, 6), ((6, 7), 7)], say="DMAP 의 고리 질소가 우리 쪽 아실 탄소에 붙는다",
             why="trichlorobenzoyl 쪽 탄소는 2,6-위치의 염소 둘에 가려 친핵체가 다가가기 어렵다. 그래서 DMAP 는 우리 쪽을 친다 — "
                 "혼합 산무수물의 '어느 쪽이 아실화되나' 를 입체 장애로 푸는 장치다(249쪽)"),
        step("Trichlorobenzoate 가 떠나 acylpyridinium 이 됨", "제거 (카보닐 되생김)",
             [mol("[CH3:1][CH2:2][CH2:3][CH:4]([CH3:5])[C:6]([O-:7])([O:8][C:11](=[O:12])c1c(Cl)cc(Cl)cc1Cl)"
                  "[n+:20]1ccc(N(C)C)cc1", "사면체 중간체", {8: "lg"})],
             [mol("[CH3:1][CH2:2][CH2:3][CH:4]([CH3:5])[C:6](=[O:7])[n+:20]1ccc(N(C)C)cc1",
                  "acylpyridinium 이온 (교재 그림의 대괄호 안)"),
              mol("[O-:8][C:11](=[O:12])c1c(Cl)cc(Cl)cc1Cl", "trichlorobenzoate (짝이온)", {8: "lg"})],
             [(7, (6, 7)), ((6, 8), 8)], say="C=O 가 되살아나며 trichlorobenzoate 가 떨어져 짝이온이 된다",
             why="교재 그림의 대괄호 안이 이 이온쌍이다(249쪽). 여기서부터는 앞의 DMAP 촉매 회전과 똑같다 — "
                 "이차 알코올(i-PrOH)이 이 이온을 치고 DMAP 가 풀려나며 에스터가 된다. "
                 "아실화제가 양이온이라 막힌 알코올에도 쓸 수 있고, 거대고리 락톤화에 Yamaguchi 방법을 쓰는 까닭이 이것이다")]),

    mech("T07-m10", "TMSOTf 가 산무수물을 활성화하기 (촉매 회전)", "EtOH, TMSOTf 2 mol%", cond="0 ℃",
         start="acetic anhydride", reactions=["r29", "r30"], page="251",
         source="교재 251쪽은 TMSOTf 가 산무수물을 온화하게 활성화하는 강력한 아실화 촉매이고 이차 알코올 앞에서 일차 알코올을 "
                "고른다는 것을 적는다. 규소가 카보닐 산소에 붙어 활성화한다는 틀은 249쪽의 금속 triflate 설명(카복실산이 "
                "acyl triflate 로 활성화된다)을 따라 푼 것이고, 여섯 단계의 화살표는 보탠 것이다(교재에 없음). "
                "기질은 스테로이드 대신 에탄올로 적었다(기질을 바꿨다) — 그리는 틀은 같다", steps=[
        step("규소가 산무수물의 카보닐 산소에 붙음", "Lewis 산 활성화",
             [mol("[CH3:1][C:2](=[O:3])[O:4][C:5](=[O:6])[CH3:7]", "acetic anhydride", {3: "nu"}),
              new("[Si:10]([CH3:11])([CH3:12])([CH3:13])[O:14][S:15](=[O:16])(=[O:17])C(F)(F)F",
                  "TMSOTf (촉매)", {10: "e", 14: "lg"})],
             [mol("[CH3:1][C:2](=[O+:3][Si:10]([CH3:11])([CH3:12])[CH3:13])[O:4][C:5](=[O:6])[CH3:7]",
                  "규소가 붙은 산무수물 (활성화된 꼴)"),
              mol("[O-:14][S:15](=[O:16])(=[O:17])C(F)(F)F", "TfO⁻", {14: "nu"})],
             [(3, 10), ((10, 14), 14)], say="카보닐 산소의 고립전자쌍이 규소에 붙고 TfO⁻ 가 떨어져 나온다",
             why="triflate 는 아주 약한 염기라 잘 떠난다(테마 2에서 본 그대로다). 산소에 양전하가 실리면 카보닐 탄소가 "
                 "전자를 훨씬 세게 당기게 되어 친전자성이 커진다 — 금속 triflate 에서 금속 이온이 하는 일과 같다(249쪽)"),
        step("알코올이 활성화된 아실 탄소를 침", "카보닐 첨가",
             [mol("[CH3:1][C:2](=[O+:3][Si:10]([CH3:11])([CH3:12])[CH3:13])[O:4][C:5](=[O:6])[CH3:7]",
                  "규소가 붙은 산무수물 (활성화된 꼴)", {2: "e"}),
              new("[CH3:20][CH2:21][O:22][H:23]", "알코올 (일차 OH 자리)", {22: "nu"})],
             [mol("[CH3:1][C:2]([O:3][Si:10]([CH3:11])([CH3:12])[CH3:13])([O+:22]([H:23])[CH2:21][CH3:20])"
                  "[O:4][C:5](=[O:6])[CH3:7]", "사면체 중간체")],
             [(22, 2), ((2, 3), 3)], say="알코올의 산소가 탄소에 붙고 C=O 전자쌍은 규소가 붙은 산소로 올라간다",
             why="활성화되지 않은 산무수물이라면 중성 알코올로는 느리다. 0 ℃ 에서 몇 분 만에 끝나는 까닭이 이 활성화다(251쪽). "
                 "일차 알코올이 이차보다 덜 막혀 있어 이 단계가 빠르고, 그래서 당량을 1.1 로 맞추면 일차만 아세틸화된다"),
        step("TfO⁻ 가 양성자를 받아 감", "양성자 이동",
             [mol("[CH3:1][C:2]([O:3][Si:10]([CH3:11])([CH3:12])[CH3:13])([O+:22]([H:23])[CH2:21][CH3:20])"
                  "[O:4][C:5](=[O:6])[CH3:7]", "사면체 중간체", {23: "h"}),
              mol("[O-:14][S:15](=[O:16])(=[O:17])C(F)(F)F", "TfO⁻", {14: "nu"})],
             [mol("[CH3:1][C:2]([O:3][Si:10]([CH3:11])([CH3:12])[CH3:13])([O:22][CH2:21][CH3:20])"
                  "[O:4][C:5](=[O:6])[CH3:7]", "중성 사면체 중간체"),
              mol("[O:14]([H:23])[S:15](=[O:16])(=[O:17])C(F)(F)F", "TfOH", {23: "h"})],
             [(14, 23), ((22, 23), 22)], say="앞 단계에서 떨어져 나온 TfO⁻ 가 양성자를 받는다",
             pka="양성자가 붙은 에터 약 −3.5 · TfOH 약 −14. 센 산 쪽이 아니라 중간체 쪽에서 양성자가 나가는 것이 "
                 "평형으로는 불리하지만, 양성자는 빠르게 오가고 다음 단계가 이 꼴만 쓰기 때문에 반응은 앞으로 간다",
             why="TMSOTf 를 쓸 때 물이 조금이라도 있으면 안 되는 까닭이 여기 있다(251쪽). 물이 있으면 TfOH 가 남아 "
                 "촉매 회전이 끊기고 산에 약한 작용기가 상한다"),
        step("Acetate 가 떠나며 C=O 가 되살아남", "제거 (카보닐 되생김)",
             [mol("[CH3:1][C:2]([O:3][Si:10]([CH3:11])([CH3:12])[CH3:13])([O:22][CH2:21][CH3:20])"
                  "[O:4][C:5](=[O:6])[CH3:7]", "중성 사면체 중간체", {4: "lg"})],
             [mol("[CH3:1][C:2](=[O+:3][Si:10]([CH3:11])([CH3:12])[CH3:13])[O:22][CH2:21][CH3:20]",
                  "규소가 붙은 에스터 양이온"),
              mol("[CH3:7][C:5](=[O:6])[O-:4]", "acetate", {4: "lg"})],
             [(3, (2, 3)), ((2, 4), 4)], say="규소가 붙은 산소가 전자쌍을 밀어 C=O 를 만들고 acetate 가 떨어져 나간다",
             why="산무수물의 반쪽이 떠난다. 여기서 에스터의 골격은 다 만들어졌고, 남은 일은 규소를 떼어 내는 것뿐이다"),
        step("Acetate 가 규소를 가져감", "규소에서의 치환",
             [mol("[CH3:1][C:2](=[O+:3][Si:10]([CH3:11])([CH3:12])[CH3:13])[O:22][CH2:21][CH3:20]",
                  "규소가 붙은 에스터 양이온", {3: "lg"}),
              mol("[CH3:7][C:5](=[O:6])[O-:4]", "acetate", {4: "nu"})],
             [mol("[CH3:1][C:2](=[O:3])[O:22][CH2:21][CH3:20]", "에스터"),
              mol("[CH3:7][C:5](=[O:6])[O:4][Si:10]([CH3:11])([CH3:12])[CH3:13]", "TMS acetate")],
             [(4, 10), ((10, 3), 3)], say="acetate 의 산소가 규소에 붙고 규소–산소 전자쌍은 에스터의 산소로 돌아간다",
             why="규소는 산소를 아주 좋아해 이 자리옮김이 빠르다. 에스터는 여기서 다 만들어졌지만, 규소는 아직 "
                 "acetate 가 쥐고 있다 — 촉매가 돌아오려면 한 단계가 더 있어야 한다"),
        step("TfOH 가 규소를 되찾아 촉매가 돌아옴", "규소에서의 치환 (촉매 회전 닫기)",
             [mol("[CH3:7][C:5](=[O:6])[O:4][Si:10]([CH3:11])([CH3:12])[CH3:13]", "TMS acetate", {4: "lg"}),
              mol("[O:14]([H:23])[S:15](=[O:16])(=[O:17])C(F)(F)F", "TfOH (3단계에서 나온 것)",
                  {14: "nu", 23: "h"}, turn=(15, 14))],
             [new("[Si:10]([CH3:11])([CH3:12])([CH3:13])[O:14][S:15](=[O:16])(=[O:17])C(F)(F)F",
                  "TMSOTf (촉매로 돌아옴)"),
              mol("[CH3:7][C:5](=[O:6])[O:4][H:23]", "아세트산")],
             [(14, 10), ((10, 4), 4), (4, 23), ((14, 23), 14)],
             say="TfOH 의 산소가 규소에 붙고, 규소를 놓은 acetate 의 산소가 그 양성자를 받아 간다 (고리 모양으로 한 번에)",
             pka="아세트산 약 4.8 · TfOH 약 −14. 양성자는 센 산 쪽에서 약한 산 쪽으로 가므로 이 맞바꿈이 앞으로 간다",
             why="촉매 회전은 여기서 닫힌다: 1단계에서 쓴 TMSOTf 가 그대로 돌아오고, 버려지는 것은 아세트산뿐이다. "
                 "그래서 촉매 2 mol% 로도 기질 전부가 아세틸화된다(251쪽 정량적). "
                 "물이 있으면 물이 규소를 먼저 가져가 TfOH 가 남고 이 고리가 끊긴다")]),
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


# ── 훑기 지도 ── 카복실산을 무엇으로 올려 두고(활성화) 무엇을 넣어 내려오는가
ACID, SALT = "카복실산", "카복실산 염"
ACL, ABR, ANH = "산염화물", "산브로민화물", "산무수물"
IMID, PYRS, THIO, MIXANH = "imidazolide", "2-acyloxypyridinium 염", "pyridine-2-thioester", "혼합 산무수물"
EST, AMIDE, LAC = "에스터", "아마이드", "락톤"
ONEPOT, HOACID = "카복실산 + 알코올", "하이드록시 카복실산"
cells = [
    cell(ACID, ACL, "고전적 염소화", "SOCl₂ (PCl₃, PBr₃, PCl₅ 도 같다)", ["r01"],
         "쉽고 확실하지만 OH 처럼 산에 민감한 작용기가 있으면 쓰지 않는다"),
    cell(ACID, ACL, "oxalyl chloride", "(COCl)₂", ["r04"],
         "CO₂ 와 CO 가 빠져 되돌아가지 않고 반응액이 중성으로 남는다"),
    cell(ACID, ANH, "oxalyl chloride, 당량만 바꿔", "(COCl)₂ 1 eq. (카복실산 2 분자)", ["r05"],
         "같은 시약으로 산염화물에서 멈추지 않고 산무수물까지 간다"),
    cell(ACID, ABR, "인으로 올리기", "PPh₃ + Br₂ (또는 CCl₄, PPh₃-NBS)", ["r06"],
         "Mitsunobu 와 한 틀. 몰이 힘은 센 P=O 결합이다"),
    cell(ACID, IMID, "CDI", "carbonyldiimidazole", ["r08", "r10"],
         "CO₂ 가 날아가고 산을 전혀 쓰지 않는다. 산에 약한 화합물에 알맞다"),
    cell(ACID, PYRS, "Mukaiyama 염", "2-chloro-1-methylpyridinium 염, Et₃N", ["r16"],
         "고리 2번 자리에 첨가하고 Cl⁻ 가 빠진다(첨가-제거)"),
    cell(ACID, THIO, "황으로 올리기", "2,2'-dipyridyl disulfide + PPh₃, 또는 pyridin-2-yl thiochloroformate + R₃N", ["r19", "r20"],
         "입체 장애가 큰 에스터에는 CuSO₄ 같은 2가 구리염을 보탠다"),
    cell(ACID, MIXANH, "Yamaguchi 1단계", "2,4,6-trichlorobenzoyl chloride, Et₃N", ["r22"],
         "아실 탄소가 둘인 무수물. 염소 셋이 한쪽 탄소 앞을 막는다"),
    cell(SALT, ACL, "oxalyl chloride", "(COCl)₂ (benzene)", ["r03"],
         "rotenone 의 이중결합과 페놀 OH 를 그대로 두고 카복실만 바꾼다"),
    cell(ACL, EST, "pyridine·DMAP", "pyridine (DMAP 5~20 mol%), 그다음 R¹OH", ["r07", "r02"],
         "pyridine 은 HCl 만 받는 것이 아니라 N-acylpyridinium 을 만들어 반응을 민다"),
    cell(PYRS, EST, "친핵체 넣기", "R¹OH (아민이면 아마이드, 싸이올이면 thioester)", ["r17"],
         "1-Methylpyridin-2-one 이라는 안정한 중성 분자가 떠난다"),
    cell(MIXANH, EST, "Yamaguchi 2단계", "DMAP (당량), 그다음 알코올", ["r23"],
         "DMAP 가 덜 막힌 탄소를 쳐서 acylpyridinium 이 된다. 막힌 알코올에도 95% 이상"),
    cell(IMID, AMIDE, "친핵체 넣기", "아민 (아미노산 에스터)", ["r09"],
         "같은 아실화제라도 알코올이면 에스터, 아민이면 아마이드다(4.4.2절)"),
    cell(ONEPOT, EST, "DCC + DMAP (Steglich)", "DCC, DMAP (실온, DMAP·HCl 이면 더 잘 된다)", ["r11", "r12"],
         "몰이 힘은 아주 안정한 요소(DCU). DMAP 가 없으면 N-acylurea 로 새어 나간다"),
    cell(ONEPOT, EST, "금속 triflate", "Sc(OTf)₃ (산무수물 또는 D-i-PC·DMAP 와 함께)", ["r25", "r26", "r27"],
         "막힌 이차 알코올과 삼차 알코올까지 간다. 양쪽 입체중심이 유지된다"),
    cell(ONEPOT, EST, "금속 triflate", "Bi(OTf)₃ 3 mol% + 막힌 산무수물", ["r28"],
         "반응성이 낮은 pivalic anhydride 도 활성화한다"),
    cell("알코올", EST, "TMSOTf", "Ac₂O, TMSOTf 2 mol% (0 ℃)", ["r29", "r30"],
         "당량과 시간으로 일차 OH 만 또는 이차 OH 까지 고른다. 무수 조건이 필수다"),
    cell(HOACID, LAC, "DCC + DMAP·HCl", "DCC, DMAP·HCl (묽게)", ["r13", "r14"],
         "분자간 반응과 경쟁하므로 묽게 해서 자기 꼬리를 만날 확률을 높인다"),
    cell(HOACID, LAC, "Mukaiyama 염", "2-chloro-1-methylpyridinium iodide, Et₃N", ["r18"],
         "δ-발레로락톤 89%. 작은 고리에도 같은 시약을 쓴다"),
    cell(HOACID, LAC, "황으로 올리기", "imidazolyl disulfide, Ph₃P", ["r21"],
         "민감한 작용기가 많은 거대고리(enterobactin 삼중 락톤 70%)"),
    cell(HOACID, LAC, "Yamaguchi", "2,4,6-trichlorobenzoyl chloride, i) Et₃N  ii) DMAP", ["r24"],
         "여러 OH 가운데 한 자리만 고리를 닫는다(67%)"),
    cell("아세토나이드", "다이올", "아실화가 아니다: 보호기 제거", "Dowex 50W-8H⁺ 수지, MeOH", ["r15"],
         "락톤을 먼저 닫고 보호기는 나중에 푼다는 순서만 본다(보호기는 T9·T10)"),
]
nodes = {ACID: "*C(=O)O", SALT: "*C(=O)[O-].[K+]", ACL: "*C(=O)Cl", ABR: "*C(=O)Br", ANH: "*C(=O)OC(=O)*",
         IMID: "*C(=O)n1ccnc1", PYRS: "*C(=O)Oc1cccc[n+]1C", THIO: "*C(=O)Sc1ccccn1",
         MIXANH: "*C(=O)OC(=O)c1c(Cl)cc(Cl)cc1Cl", EST: "*C(=O)O[1*]", AMIDE: "*C(=O)N[1*]",
         LAC: "O=C1CCCCO1", "알코올": "*O"}

# ── 비교표 ── 산할로젠화물 시약 표(4소절)와 금속 triflate 표(11소절)는 원리 글에 있어 되풀이하지 않는다
compare = [
    table("비교: 에스터를 만드는 활성화 시약 고르기 (243-251쪽)",
          ["시약", "생기는 아실화제", "친핵체가 들어올 때 떠나는 조각", "쓰는 양", "고르는 때"], [
        ["SOCl₂, PCl₃, PBr₃, PCl₅", "산염화물", "Cl⁻ (또는 Br⁻)", "당량", "산에 민감한 작용기가 없을 때. 가장 쉽고 확실하다"],
        ["(COCl)₂", "산염화물 (2 : 1 이면 산무수물)", "Cl⁻ (또는 carboxylate)", "당량", "이중결합·페놀이 있어 중성 조건이 필요할 때"],
        ["PPh₃ + Br₂", "산브로민화물", "Br⁻", "당량", "산브로민화물이 필요할 때"],
        ["pyridine, DMAP", "N-acylpyridinium", "pyridine (또는 DMAP)", "DMAP 5~20 mol%", "산염화물과 알코올을 이을 때 늘 함께"],
        ["CDI", IMID, "imidazole", "당량", "산을 전혀 쓸 수 없는 기질"],
        ["DCC + DMAP", "O-acylisourea", "dicyclohexylurea", "DCC 당량, DMAP 촉매", "실온에서 끝내고 싶을 때, 펩타이드"],
        ["Mukaiyama 염 + Et₃N", PYRS, "1-methylpyridin-2-one", "당량", "에스터·락톤·thioester·아마이드에 두루"],
        ["disulfide + PPh₃", THIO, "pyridine-2-thiol → thione", "당량", "민감한 작용기가 많은 거대고리"],
        ["TCBC + DMAP (Yamaguchi)", MIXANH + " → acylpyridinium", "trichlorobenzoate", "DMAP 도 당량", "입체 장애가 큰 알코올, 거대고리"],
        ["Sc(OTf)₃·Bi(OTf)₃, TMSOTf", "혼합 무수물 또는 acyl triflate", "carboxylate", "1~3 mol% (삼차 알코올이면 0.6 eq)", "막힌 이차·삼차 알코올, 자리 선택"],
    ]),
    table("비교: 알코올이 어떤 것이냐로 고르기",
          ["알코올", "먼저 생각할 조건", "피할 조건", "교재의 예"], [
        ["보통의 일차·이차", "DCC + DMAP (실온), 또는 산염화물 + pyridine", "-", "diphenylacetic acid 의 에틸 에스터(246쪽)"],
        ["막힌 이차", "Yamaguchi, 또는 Sc(OTf)₃ + 산무수물", "그냥 산염화물만으로는 느리다", "멘톨 + propanoic acid >95%(250쪽)"],
        ["삼차", "Sc(OTf)₃ 0.6 eq + D-i-PC + DMAP", "Fischer 합성(산)은 탈수·제거로 빠진다", "t-BuOH, (20S)-camptothecin 95%(250쪽)"],
        ["일차와 이차가 함께", "Ac₂O 1.1 eq + TMSOTf 2 mol%, 0 ℃ 짧게", "과량·긴 시간이면 이차까지 아세틸화된다", "스테로이드 21-OH 만 정량적(251쪽)"],
        ["한 분자 안의 OH (락톤화)", "무엇을 쓰든 묽게", "진하면 분자간 이합체·고분자가 된다", "거대고리 락톤 95%(247쪽)"],
    ]),
    table("비교: 같은 시약인데 조건만 바꾸면 생성물이 갈린다",
          ["시약", "이 조건이면", "저 조건이면", "쪽"], [
        ["(COCl)₂", "카복실산 1 : 1 → 산염화물", "카복실산 2 : 1 → 산무수물", "243-244쪽"],
        ["Ac₂O + TMSOTf", "1.1 eq, 0 ℃, 5 분 → 일차 OH 만", "과량, 0.5 시간 → 이차 OH 까지", "251쪽"],
        ["DMAP", "촉매 5~20 mol% → 산염화물의 아실화를 빠르게", "당량 → Yamaguchi 의 acylpyridinium 을 만든다", "244·249쪽"],
        ["Sc(OTf)₃", "1 mol% + 산무수물 → 막힌 이차 알코올", "0.6 eq + D-i-PC·DMAP → 삼차 알코올", "250쪽"],
        ["DCC + DMAP", "보통 농도 → 분자간 에스터", "묽게 → 분자내 락톤", "246-247쪽"],
    ]),
    table("비교: 거대고리 락톤을 닫는 네 조건 (246-249쪽)",
          ["조건", "활성화하는 것", "교재의 예", "읽을 것"], [
        ["DCC, DMAP·HCl (묽게)", "O-acylisourea", "ω-하이드록시 카복실산 95%, colletodiol 82%(247쪽)", "HCl 이 있으면 더 잘 된다"],
        ["Mukaiyama 염, Et₃N", PYRS, "δ-발레로락톤 89%(247쪽)", "작은 고리에도 같은 시약을 쓴다"],
        ["imidazolyl disulfide, Ph₃P", "thioester", "enterobactin 삼중 락톤 70%(248쪽)", "Cbz 와 에스터 셋이 그대로 남는 온화한 조건"],
        ["TCBC, Et₃N, 그다음 DMAP", MIXANH, "거대고리 락톤 67%(249쪽)", "여러 OH 가운데 한 자리만 닫는다"],
    ]),
]


THEME = dict(id="T07", name="아실화: 에스터 만들기", section="4.4.1", pages="243-251",
             reactions=reactions,
             left_out=[("p130b_fig2", "251쪽 Schotten-Baumann 아마이드 합성 — 4.4.2 아마이드(T8)에서 다룬다")], cards=cards, mechanisms=mechanisms, concepts=[], facts=[], cells=cells, nodes=nodes, compare=compare)
