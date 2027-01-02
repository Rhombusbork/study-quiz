"""T7 아실화: 에스터 만들기 (4.4.1, 책 243-251쪽).
a1 바퀴 = 243-246쪽 그림 10장(p124b 3장 · p125a 3장 · p125b 2장 · p128a 2장). a2 바퀴에서 247-251쪽을 보탠다.
수율은 note 에만 적는다. 단계와 화살표는 b·c 단계에서 mechanisms 로 따로 적는다.
반응식 없이 본문에만 나오는 것(기질이 적혀 있지 않아 반응으로 만들지 않음):
  243쪽 SOCl₂·PCl₃·PBr₃·PCl₅ = 카복실산 → 산할로젠화물의 일반적인 방법(4.2.1 에서 이미 다룸), 단 OH 같은 산에 민감한 작용기가 있으면 피한다
  244쪽 PPh₃ + NBS 혼합물 = 산브로민화물을 얻는 다른 길 · 삼차아민(diisopropylethylamine, 1,2,2,6,6-pentamethylpiperidine) = 입체 장애가 큰 알코올에 쓰는 더 센 조건
  245쪽 imidazole = pyridine 대신 쓸 수 있으나 carbonyldiimidazole(CDI) 쪽이 더 쓰인다
  246쪽 1-cyclohexyl-3-(2-morpholinoethyl)carbodiimide metho-p-toluenesulfonate, diisopropylcarbodiimide(D-i-PC) = DCC 대신 쓰는 카보다이이미드
  246쪽 DMAP 염산염 = DCC/DMAP 에스터화가 HCl 이 있을 때 더 잘 되는 것을 이용 · 락톤화는 분자간 반응을 피하려고 묽게 한다
"""
from schema import rxn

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
]

THEME = dict(id="T07", name="아실화: 에스터 만들기", section="4.4.1", pages="243-251",
             reactions=reactions, left_out=[], mechanisms=[], concepts=[], facts=[], cells=[], compare=[])
