# 약품생화학Ⅱ 중간(레닌저 13–21장) 예상 서술형. 근거: 생화학Ⅰ 족보 출제 방식(system/exams/2027-1_생화학2_예상문제.md).
# (주제, 가능성, 문제, 채점 키워드, [모범답안 줄])  — 내용은 레닌저 8판 표준 지식, 강의 슬라이드 나오면 대조.
Q = []
def q(th, p, stem, kw, ans):
    Q.append((th, p, stem, kw, ans))

T = "전자전달·ATP 합성 저해제"
q(T, "★★★", "rotenone과 amytal이 전자전달계에 작용하는 부위와 그 결과(O₂ 소비·ATP 합성)를 쓰시오.", "Complex I · NADH→Q 차단 · O₂ 소비↓ · ATP↓ · succinate(FADH₂ 경로)는 진행",
  ["둘 다 Complex I(NADH 탈수소효소)에서 Fe-S → ubiquinone(Q)으로 가는 전자 이동을 막는다", "NADH 기질의 산화가 멈춰 O₂ 소비와 ATP 합성이 함께 줄어든다", "Complex II로 들어오는 succinate(FADH₂)의 전자는 Q로 가므로 계속 전달된다(우회 가능)", "rotenone = 식물 유래 살충제·어독, amytal = barbiturate"])
q(T, "★★★", "antimycin A와 myxothiazol의 작용 부위를 쓰고, Q 회로에서 각각 어느 자리를 막는지 설명하시오.", "Complex III · antimycin A = Qi(N쪽) · myxothiazol = Qo(P쪽) · cyt b → c₁ 차단",
  ["둘 다 Complex III(cytochrome bc₁)를 막아 QH₂ → cytochrome c 전자 이동을 차단한다", "antimycin A: 기질(N) 쪽 Qi 자리에서 cyt bH → Q 재환원을 막는다", "myxothiazol: 막사이(P) 쪽 Qo 자리에서 QH₂ 산화를 막는다", "결과: NADH·succinate 모두의 산화, O₂ 소비, ATP 합성이 멈춘다"])
q(T, "★★★", "cyanide(CN⁻), azide(N₃⁻), 일산화탄소(CO)의 공통 표적과 작용 차이, 시안화물 중독의 해독 원리를 쓰시오.", "Complex IV(cytochrome oxidase) · heme a₃–CuB · CN⁻·N₃⁻ = Fe³⁺ 결합 · CO = Fe²⁺ 결합 · 아질산염 → methemoglobin · thiosulfate",
  ["셋 다 Complex IV의 heme a₃–CuB 이핵 중심에 결합해 O₂로의 전자 전달을 막는다 → 호흡 전체 정지", "CN⁻·N₃⁻는 산화형 Fe³⁺, CO는 환원형 Fe²⁺에 결합한다(CO는 O₂와 경쟁)", "해독: 아질산염으로 Hb 일부를 methemoglobin(Fe³⁺)으로 만들어 CN⁻을 끌어오고, thiosulfate(rhodanese)로 thiocyanate로 바꿔 배설(일반 지식 ⓘ)"])
q(T, "★★★", "oligomycin과 venturicidin, DCCD의 표적과, 이들을 넣었을 때 전자전달(O₂ 소비)이 함께 멈추는 이유를 쓰시오.", "ATP synthase F₀ · 양성자 통로 차단 · 짝지음(coupling) · 양성자 구배 과대 → 전자전달 정지 · 짝풀림제 넣으면 O₂ 소비 회복",
  ["oligomycin·venturicidin·DCCD는 ATP synthase의 F₀(양성자 통로, c-고리)에 결합해 H⁺ 유입을 막는다 → ATP 합성 정지", "전자전달과 ATP 합성은 짝지어져 있어, H⁺가 돌아오지 못하면 양성자 구배가 너무 커져 펌핑이 멈추고 O₂ 소비도 준다", "이때 짝풀림제(DNP·FCCP)를 넣으면 H⁺가 새어 들어와 O₂ 소비는 회복되지만 ATP는 만들어지지 않는다 → 짝지음의 증거"])
q(T, "★★★", "짝풀림제 2,4-dinitrophenol(DNP)과 FCCP의 작용 기전과, 이를 체중 감량제로 쓰다 사망한 이유를 쓰시오.", "약산성 소수성 · H⁺를 막 너머 운반 · 양성자 구배 소실 · ATP↓ · O₂ 소비↑ · 에너지 → 열 · 고체온",
  ["약산이면서 지용성이라 막사이 공간에서 H⁺를 받아 내막을 통과해 기질에서 내놓는다", "양성자 구배가 ATP synthase를 거치지 않고 사라져 ATP 합성은 줄고, 전자전달·O₂ 소비는 오히려 늘어난다", "산화 에너지가 열로 버려져 고체온·사망(1930년대 다이어트약 DNP)"])
q(T, "★★", "valinomycin이 미토콘드리아에서 일으키는 변화를 양성자 구동력의 두 성분(ΔpH, Δψ)으로 설명하시오.", "K⁺ 이온운반체 · Δψ(전위) 소실 · 양성자 구동력↓ · ATP↓",
  ["valinomycin은 K⁺를 막 너머로 운반하는 이온운반체(ionophore)", "K⁺가 기질로 들어와 막전위(Δψ)를 없앤다 → 양성자 구동력이 줄어 ATP 합성이 감소", "nigericin(K⁺/H⁺ 교환)은 ΔpH를 없앤다(비교, 일반 지식 ⓘ)"])
q(T, "★★★", "갈색지방의 thermogenin(UCP1)이 열을 내는 기전과, 신생아·동면 동물에서의 의미를 쓰시오.", "UCP1 · 내막 양성자 통로 · 생리적 짝풀림 · 지방산이 활성화 · 노르에피네프린 · 비떨림 열생산",
  ["thermogenin(UCP1)은 갈색지방 미토콘드리아 내막의 양성자 통로로, H⁺를 ATP synthase 없이 기질로 돌려보낸다", "산화 에너지가 ATP 대신 열이 된다(비떨림 열생산)", "추위 → 노르에피네프린 → 지방분해 → 유리지방산이 UCP1을 활성화", "신생아·동면 동물의 체온 유지"])
q(T, "★★", "atractyloside와 bongkrekic acid의 표적과, 이들이 ATP 합성을 멈추게 하는 이유를 쓰시오.", "adenine nucleotide translocase(ANT) · ATP/ADP 교환 차단 · 기질 ADP 고갈 · ATP synthase 기질 부족",
  ["둘 다 내막의 adenine nucleotide translocase(ATP–ADP 역수송체)를 막는다", "기질로 ADP가 들어오지 못해 ATP synthase가 쓸 ADP가 바닥난다 → ATP 합성 정지, 짝지음 때문에 O₂ 소비도 감소", "atractyloside는 세포질 쪽, bongkrekic acid는 기질 쪽 구조를 고정(일반 지식 ⓘ)"])
q(T, "★★", "전자전달계 저해제를 (1) 전자 전달 저해 (2) ATP synthase 저해 (3) 짝풀림제 (4) 운반체 저해로 나누어 각각 2개 이상 쓰시오.", "전자: rotenone·amytal·antimycin A·myxothiazol·CN⁻·CO·N₃⁻ · ATP synthase: oligomycin·venturicidin · 짝풀림: DNP·FCCP·UCP1 · 운반체: atractyloside·bongkrekic acid",
  ["(1) 전자 전달 차단: rotenone·amytal(I), antimycin A·myxothiazol(III), CN⁻·N₃⁻·CO(IV)", "(2) ATP synthase 저해: oligomycin, venturicidin(DCCD)", "(3) 짝풀림제: DNP, FCCP, thermogenin(생리적), valinomycin(이온운반체)", "(4) ANT 저해: atractyloside, bongkrekic acid"])

T = "해당·TCA 독소·저해제"
q(T, "★★★", "fluoroacetate(쥐약 1080)가 독성을 나타내는 과정을 '치사 합성(lethal synthesis)'의 의미와 함께 쓰시오.", "fluoroacetyl-CoA · citrate synthase · fluorocitrate · aconitase 저해 · citrate 축적 · TCA 정지",
  ["fluoroacetate는 그 자체로는 무독하지만 acetyl-CoA처럼 활성화되어 fluoroacetyl-CoA가 된다", "citrate synthase가 oxaloacetate와 축합해 fluorocitrate를 만든다", "fluorocitrate가 aconitase를 강하게 저해 → citrate 축적, TCA 정지", "몸이 스스로 독을 만들어 내므로 '치사 합성'"])
q(T, "★★★", "arsenite(As³⁺)가 저해하는 효소들과 그 공통 보조인자를 쓰고 기전을 설명하시오.", "lipoate(리포산) · 디티올(-SH 2개) 결합 · pyruvate dehydrogenase · α-ketoglutarate dehydrogenase · TCA 진입 차단",
  ["arsenite는 환원형 lipoamide의 두 -SH와 결합해 안정한 고리 화합물을 만든다", "lipoate를 쓰는 pyruvate dehydrogenase 복합체와 α-ketoglutarate dehydrogenase 복합체(branched-chain α-keto acid DH도)가 멈춘다", "pyruvate → acetyl-CoA가 막혀 TCA·산화적 인산화로 가는 연료가 끊긴다"])
q(T, "★★", "arsenate(AsO₄³⁻)가 해당과정에서 ATP 생성을 없애는 기전을 glyceraldehyde 3-phosphate dehydrogenase 반응으로 설명하시오.", "Pi 대신 arsenate · 1-arseno-3-phosphoglycerate · 자발 가수분해 · 1,3-BPG 단계 ATP 손실 · 해당은 진행(짝풀림)",
  ["GAPDH는 Pi를 넣어 1,3-bisphosphoglycerate를 만든다", "arsenate가 Pi 자리에 들어가면 1-arseno-3-phosphoglycerate가 생기고, 곧 스스로 가수분해되어 3-phosphoglycerate가 된다", "phosphoglycerate kinase 단계(기질 수준 인산화)의 ATP가 생기지 않는다 → 해당은 진행되지만 ATP는 안 생김"])
q(T, "★★", "iodoacetate와 fluoride가 해당과정에서 막는 효소와 기전을 각각 쓰시오.", "iodoacetate = GAPDH 활성자리 Cys 알킬화 · fluoride = enolase(Mg²⁺–F⁻–Pi 복합체) · 채혈관 NaF",
  ["iodoacetate: glyceraldehyde 3-phosphate dehydrogenase 활성자리 Cys의 -SH를 알킬화해 비가역 저해", "fluoride: enolase(2-PG → PEP)를 Mg²⁺·Pi와 복합체를 이뤄 저해", "그래서 혈당 측정 채혈관에 NaF를 넣어 적혈구의 해당을 멈춘다(일반 지식 ⓘ)"])
q(T, "★★", "malonate가 succinate dehydrogenase를 저해하는 방식과 Km·Vmax 변화를 쓰시오.", "경쟁적 저해 · succinate 구조 유사(디카복실산) · Km↑ · Vmax 그대로 · 기질 늘리면 극복",
  ["malonate는 succinate와 닮은 디카복실산이라 활성자리에 결합하지만 탈수소되지 않는다", "경쟁적 저해: apparent Km 증가, Vmax 불변, 기질 농도를 높이면 극복", "Krebs가 TCA를 회로로 증명할 때 쓴 저해제"])
q(T, "★", "2-deoxyglucose가 세포 내에서 해당과정을 막는 기전과 PET 진단(¹⁸F-FDG)에서의 쓰임을 쓰시오.", "hexokinase로 인산화 · 2-deoxyglucose 6-phosphate · 이성질화 불가 · 세포 안 갇힘 · 암세포 포도당 섭취↑",
  ["2-deoxyglucose는 hexokinase에 의해 2-deoxyglucose 6-phosphate가 된다", "2번 -OH가 없어 phosphohexose isomerase가 반응하지 못하고 세포 안에 쌓인다(해당 억제)", "¹⁸F-FDG도 같은 방식으로 포도당 섭취가 많은 암세포에 쌓여 PET로 보인다(Warburg 효과)"])

T = "해당·포도당신생·PPP 기전"
q(T, "★★★", "해당과정의 비가역 3단계 효소와, 포도당신생합성이 이를 우회하는 효소(장소 포함)를 쓰시오.", "hexokinase ↔ glucose 6-phosphatase(ER) · PFK-1 ↔ FBPase-1 · pyruvate kinase ↔ pyruvate carboxylase(미토콘드리아)+PEPCK",
  ["hexokinase → glucose 6-phosphatase(간·신장, 소포체 내강)", "PFK-1 → fructose 1,6-bisphosphatase-1", "pyruvate kinase → pyruvate carboxylase(미토콘드리아, biotin, acetyl-CoA로 활성) + PEP carboxykinase(GTP)", "oxaloacetate는 malate로 바뀌어 미토콘드리아를 나간다"])
q(T, "★★★", "fructose 2,6-bisphosphate의 합성·분해 효소(PFK-2/FBPase-2)가 글루카곤과 인슐린에 의해 조절되는 과정을 단계별로 쓰시오.", "이기능 효소 · 글루카곤 → cAMP → PKA → 인산화 → FBPase-2 활성 · F2,6BP↓ · 해당↓ 신생↑ · 인슐린 → 탈인산화 → PFK-2",
  ["F2,6BP는 PFK-1을 활성화하고 FBPase-1을 억제한다", "PFK-2와 FBPase-2는 한 폴리펩타이드의 이기능 효소", "글루카곤 → cAMP → PKA가 효소를 인산화 → FBPase-2 활성 → F2,6BP 감소 → 간 해당 억제·포도당신생 촉진", "인슐린 → phosphoprotein phosphatase로 탈인산화 → PFK-2 활성 → F2,6BP 증가 → 해당 촉진"])
q(T, "★★", "PFK-1의 다른자리 조절 인자를 활성화·억제로 나누어 쓰고, ATP가 기질이면서 억제제인 이유를 설명하시오.", "활성: AMP·ADP·F2,6BP · 억제: ATP·citrate·H⁺ · ATP는 조절자리에 결합해 Km 높임",
  ["활성화: AMP, ADP, fructose 2,6-bisphosphate", "억제: ATP, citrate(, 낮은 pH)", "ATP는 활성자리의 기질이지만 높은 농도에서 다른자리(조절자리)에 결합해 F6P에 대한 친화도를 낮춘다 → 에너지가 충분하면 해당을 늦춤"])
q(T, "★★", "Cori 회로와 glucose-alanine 회로를 장기·이동 물질·에너지 비용으로 비교하시오.", "Cori: 근육 젖산 → 간 포도당신생 · alanine 회로: 근육 alanine(아미노기 운반) → 간 · 간에서 ATP 소모(6 ATP/포도당)",
  ["Cori 회로: 격렬한 운동 시 근육·적혈구의 젖산 → 혈액 → 간에서 포도당 신생 → 근육으로", "glucose-alanine 회로: 근육 pyruvate가 아미노기를 받아 alanine → 간에서 pyruvate(포도당 신생) + 아미노기는 요소로", "두 회로 모두 간이 ATP를 써서(포도당 1개에 6 ATP 상당) 근육의 부담을 넘긴다"])
q(T, "★★★", "오탄당 인산 경로의 산화적 단계와 비산화적 단계에서 만들어지는 것과 각각의 쓰임을 쓰시오.", "산화: G6PD → NADPH·ribose 5-P·CO₂ · 비산화: transketolase(TPP)·transaldolase · NADPH = 환원적 생합성·glutathione",
  ["산화적 단계: glucose 6-phosphate dehydrogenase(속도조절) → 6-phosphogluconate → ribulose 5-phosphate + CO₂, NADPH 2개", "NADPH: 지방산·스테로이드 합성, glutathione 환원(산화 스트레스 방어)", "비산화적 단계: transketolase(TPP 필요)·transaldolase가 오탄당을 F6P·G3P로 되돌림 → 세포 필요(NADPH vs ribose)에 맞춤"])
q(T, "★★★", "G6PD 결핍증에서 primaquine·잠두(fava bean)가 용혈을 일으키는 기전을 NADPH와 glutathione을 넣어 설명하시오.", "G6PD 결손 · NADPH↓ · 환원형 glutathione(GSH)↓ · H₂O₂·과산화물 축적 · 적혈구막 손상·용혈 · 말라리아 저항성",
  ["적혈구는 NADPH를 오탄당 인산 경로(G6PD)로만 얻는다", "G6PD가 결손되면 NADPH가 부족해 glutathione reductase가 GSH를 재생하지 못한다", "primaquine·잠두(divicine)가 만드는 과산화물을 없애지 못해 단백질·막지질이 산화 → Heinz body·용혈", "결손은 말라리아 원충 증식을 막아 유행 지역에 흔하다"])
q(T, "★★", "갈락토오스혈증과 유전성 과당 불내증의 결손 효소와 증상, 식이 대처를 쓰시오.", "galactosemia = galactose 1-P uridylyltransferase(GALT) · 백내장(galactitol) · 간 손상 · 과당 불내증 = aldolase B · F1P 축적 · Pi 고갈 · 저혈당",
  ["갈락토오스혈증: 주로 galactose 1-phosphate uridylyltransferase 결손 → galactose 1-P 축적, galactitol로 백내장, 간 손상·지적 장애 → 유당·갈락토오스 제한", "유전성 과당 불내증: 간 aldolase B 결손 → fructose 1-phosphate 축적, Pi가 묶여 ATP 고갈, 저혈당·간 손상 → 과당·자당 제한(일반 지식 ⓘ)"])
q(T, "★", "젖산 발효와 알코올 발효의 마지막 단계(효소·보조인자)와 이 단계가 필요한 이유(NAD⁺ 재생)를 쓰시오.", "lactate dehydrogenase · pyruvate decarboxylase(TPP) · alcohol dehydrogenase · NADH → NAD⁺ 재생 · GAPDH 지속",
  ["젖산 발효: lactate dehydrogenase가 pyruvate를 NADH로 환원해 lactate", "알코올 발효(효모): pyruvate decarboxylase(TPP)로 acetaldehyde + CO₂ → alcohol dehydrogenase가 NADH로 ethanol", "목적: 산소 없을 때 NAD⁺를 재생해 GAPDH 단계(해당)가 계속 돌게 함"])

T = "글리코젠 대사"
q(T, "★★★", "에피네프린(근육)·글루카곤(간)이 글리코젠 분해를 활성화하는 신호 증폭 과정을 receptor, G protein, enzyme, second messenger를 넣어 단계별로 쓰시오.", "β-수용체/글루카곤 수용체 · Gs · adenylyl cyclase · cAMP · PKA · phosphorylase kinase · glycogen phosphorylase b → a · 효소 연쇄 증폭",
  ["호르몬 → GPCR → Gsα(GTP) → adenylyl cyclase → cAMP", "cAMP → PKA 활성 → phosphorylase kinase 인산화(활성)", "phosphorylase kinase → glycogen phosphorylase b를 Ser14 인산화해 a형(활성)으로", "동시에 PKA가 glycogen synthase를 인산화(불활성) → 합성 억제", "각 단계가 효소라 신호가 수천 배 증폭"])
q(T, "★★★", "인슐린이 글리코젠 합성을 활성화하는 과정을 GSK3와 PP1을 넣어 설명하시오.", "인슐린 수용체 · IRS-1 · PI3K · PKB(Akt) · GSK3 인산화(불활성) · PP1 활성 · glycogen synthase 탈인산화(활성)",
  ["인슐린 → 수용체 tyrosine kinase → IRS-1 → PI3K → PIP₃ → PKB(Akt)", "PKB가 GSK3를 인산화해 불활성화 → glycogen synthase가 인산화되지 않음", "PP1(phosphoprotein phosphatase 1)이 glycogen synthase를 탈인산화(활성), phosphorylase a는 b로(불활성)", "근육·지방: GLUT4가 막으로 이동해 포도당 섭취 증가"])
q(T, "★★", "glycogen phosphorylase가 근육과 간에서 다르게 조절되는 점(다른자리 조절 인자 포함)을 비교하시오.", "근육: AMP·Ca²⁺ 활성(운동) · ATP·G6P 억제 · 간: 포도당이 phosphorylase a 억제(포도당 감지) · 간은 혈당 유지, 근육은 자기 연료",
  ["근육: AMP가 phosphorylase b를 다른자리 활성화, Ca²⁺가 phosphorylase kinase를 활성화(수축과 연동), ATP·glucose 6-phosphate는 억제", "간: 혈당이 높으면 포도당이 phosphorylase a에 결합 → 탈인산화되기 쉬워져 불활성화(포도당 감지기)", "목적: 간은 혈액에 포도당을 공급, 근육은 자신의 ATP용(glucose 6-phosphatase 없음)"])
q(T, "★★", "글리코젠 합성에서 glycogenin, glycogen synthase, branching enzyme의 역할과 UDP-glucose가 쓰이는 이유를 쓰시오.", "glycogenin = 시발체(Tyr 자가 당화) · glycogen synthase = α1→4 · branching enzyme = α1→6 · UDP-glucose = 활성화 당(UTP)",
  ["UDP-glucose pyrophosphorylase: glucose 1-P + UTP → UDP-glucose + PPi(PPi 가수분해로 비가역)", "glycogenin: 자기 Tyr에 포도당을 붙여 짧은 시발 사슬을 만든다", "glycogen synthase: 비환원 끝에 α1→4 결합 연장", "branching enzyme(amylo(1→4)→(1→6) transglycosylase): 6–7잔기를 옮겨 α1→6 가지 → 용해도·분해 속도↑"])
q(T, "★★", "글리코젠 분해에서 debranching enzyme의 두 가지 활성을 설명하고 최종 산물을 쓰시오.", "transferase(3잔기 이동) · α1→6 glucosidase · glucose 1-phosphate(대부분) · 유리 glucose(가지점)",
  ["phosphorylase는 가지점 4잔기 앞에서 멈춘다(limit dextrin)", "debranching enzyme의 transferase 활성이 3잔기를 다른 가지 끝으로 옮기고, α(1→6) glucosidase 활성이 남은 1잔기를 유리 포도당으로 떼어낸다", "산물: 주로 glucose 1-phosphate(→ phosphoglucomutase → G6P), 가지점에서 일부 유리 포도당"])
q(T, "★★★", "글리코젠 저장병 von Gierke(I형), Pompe(II형), Cori(III형), Andersen(IV형), McArdle(V형), Hers(VI형)의 결손 효소와 주된 장기·증상을 쓰시오.", "I = glucose 6-phosphatase(간·저혈당) · II = 리소좀 α-glucosidase(심장) · III = debranching · IV = branching · V = 근육 phosphorylase(운동 불내) · VI = 간 phosphorylase",
  ["I형 von Gierke: glucose 6-phosphatase — 간 비대, 심한 공복 저혈당, 젖산혈증", "II형 Pompe: 리소좀 α(1→4) glucosidase — 모든 장기, 심부전", "III형 Cori: debranching enzyme — 짧은 바깥 가지 글리코젠 축적", "IV형 Andersen: branching enzyme — 긴 가지 없는 사슬, 간경변", "V형 McArdle: 근육 glycogen phosphorylase — 운동 시 경련·통증, 젖산 증가 없음", "VI형 Hers: 간 phosphorylase — 경한 저혈당"])

T = "PDH·TCA 회로"
q(T, "★★★", "pyruvate dehydrogenase 복합체의 세 효소(E1·E2·E3)와 다섯 보조인자를 반응 순서대로 쓰시오.", "E1 = pyruvate DH(TPP) · E2 = dihydrolipoyl transacetylase(lipoate·CoA) · E3 = dihydrolipoyl DH(FAD·NAD⁺) · 기질 통로(channeling)",
  ["E1(pyruvate dehydrogenase): TPP로 탈카복실화 → hydroxyethyl-TPP", "E2(dihydrolipoyl transacetylase): lipoamide가 acetyl기를 받아 CoA로 넘김 → acetyl-CoA", "E3(dihydrolipoyl dehydrogenase): 환원된 lipoamide를 FAD로 재산화, FADH₂ → NAD⁺ → NADH", "보조인자 5개: TPP, lipoate, CoA, FAD, NAD⁺(비타민 B1, 판토텐산, B2, 나이아신)", "중간체가 복합체 안에서 lipoyl 팔로 전달되는 기질 통로"])
q(T, "★★★", "PDH 복합체의 공유 수식 조절(kinase·phosphatase)과 다른자리 조절 인자를 쓰시오.", "PDH kinase → E1 인산화(불활성) · ATP·NADH·acetyl-CoA가 kinase 활성 · PDH phosphatase(Ca²⁺·인슐린) · AMP·CoA·NAD⁺ 활성",
  ["산물 억제: acetyl-CoA·NADH가 E2·E3를 억제, 높은 ATP/ADP도 억제", "PDH kinase가 E1을 인산화해 불활성 → ATP·NADH·acetyl-CoA가 kinase를 활성화, pyruvate·ADP가 억제", "PDH phosphatase가 탈인산화(활성) → Ca²⁺(근육 수축), 인슐린(간·지방)이 촉진", "AMP·CoA·NAD⁺·Ca²⁺는 복합체를 활성화"])
q(T, "★★", "티아민(비타민 B1) 결핍(각기병·Wernicke-Korsakoff)이 뇌에 특히 손상을 주는 이유를 TPP 의존 효소로 설명하시오.", "TPP · pyruvate DH · α-ketoglutarate DH · transketolase · 뇌는 포도당 의존 · 젖산·pyruvate 축적 · 알코올 중독",
  ["TPP는 pyruvate dehydrogenase, α-ketoglutarate dehydrogenase, transketolase의 보조인자", "결핍하면 포도당 → acetyl-CoA·TCA가 막혀 ATP가 부족해진다", "뇌는 거의 포도당만 쓰므로 가장 먼저 손상(각기병, 알코올 중독자의 Wernicke-Korsakoff)", "혈중 pyruvate·lactate 증가"])
q(T, "★★★", "acetyl-CoA 1분자가 TCA 회로를 한 바퀴 돌 때 생기는 산물을 쓰고, 포도당 1분자 완전 산화의 ATP 수율(30 또는 32)을 계산 과정과 함께 쓰시오.", "NADH 3·FADH₂ 1·GTP(ATP) 1·CO₂ 2 · NADH 2.5·FADH₂ 1.5 ATP · 해당 2 ATP·2 NADH · PDH 2 NADH · 셔틀에 따라 30/32",
  ["TCA 1바퀴: 3 NADH, 1 FADH₂(QH₂), 1 GTP(또는 ATP), 2 CO₂", "포도당: 해당 2 ATP + 2 NADH, PDH 2 NADH, TCA 2바퀴 6 NADH + 2 FADH₂ + 2 GTP", "NADH 10개 × 2.5 = 25(세포질 NADH 2개가 glycerol 3-P 셔틀이면 1.5씩), FADH₂ 2 × 1.5 = 3, 기질 수준 4", "malate-aspartate 셔틀 32, glycerol 3-phosphate 셔틀 30"])
q(T, "★★", "TCA 회로의 조절 단계 세 효소와 각각의 억제·활성 인자를 쓰시오.", "citrate synthase(NADH·succinyl-CoA·citrate 억제) · isocitrate DH(ADP·Ca²⁺ 활성, ATP 억제) · α-KG DH(succinyl-CoA·NADH 억제, Ca²⁺ 활성)",
  ["citrate synthase: NADH, succinyl-CoA, citrate, ATP가 억제 / ADP 활성", "isocitrate dehydrogenase: ADP·Ca²⁺ 활성, ATP 억제", "α-ketoglutarate dehydrogenase: succinyl-CoA·NADH 억제, Ca²⁺ 활성", "기질(acetyl-CoA, oxaloacetate) 공급과 NADH/NAD⁺ 비율이 전체 속도를 정한다"])
q(T, "★★", "보충 반응(anaplerotic reaction) 4가지를 쓰고, pyruvate carboxylase가 acetyl-CoA로 활성화되는 의미를 설명하시오.", "pyruvate carboxylase(biotin) · PEP carboxykinase · malic enzyme · PEP carboxylase · acetyl-CoA 많으면 oxaloacetate 보충",
  ["pyruvate + HCO₃⁻ + ATP → oxaloacetate (pyruvate carboxylase, biotin, 간·신장)", "PEP + CO₂ + GDP → oxaloacetate (PEP carboxykinase, 심장·근육)", "PEP + HCO₃⁻ → oxaloacetate (PEP carboxylase, 식물·세균)", "pyruvate + HCO₃⁻ + NAD(P)H → malate (malic enzyme)", "acetyl-CoA가 쌓였다는 것은 oxaloacetate가 부족하다는 신호 → pyruvate carboxylase 활성화로 회로 중간체 보충"])
q(T, "★", "glyoxylate 회로의 두 고유 효소와 이 회로가 식물·세균에서 지방으로부터 포도당을 만들 수 있게 하는 이유를 쓰시오.", "isocitrate lyase · malate synthase · 탈탄산 2단계 우회 · acetyl-CoA 2 → succinate · 동물은 없음",
  ["isocitrate lyase: isocitrate → succinate + glyoxylate", "malate synthase: glyoxylate + acetyl-CoA → malate", "CO₂가 빠지는 두 탈탄산 단계를 건너뛰어 acetyl-CoA 2개로 4탄소(succinate)를 만든다 → 포도당 신생 가능", "동물은 이 효소가 없어 지방산(짝수)으로 포도당을 순증가시키지 못한다"])

T = "지방산 산화"
q(T, "★★★", "카르니틴 셔틀의 단계를 쓰고, malonyl-CoA가 CPT-1(carnitine acyltransferase 1)을 억제하는 생리적 의미를 설명하시오.", "acyl-CoA synthetase(외막) · CPT-1 → acyl-carnitine · translocase · CPT-2 → acyl-CoA(기질) · malonyl-CoA 억제 · 합성·분해 동시 진행 방지",
  ["세포질: acyl-CoA synthetase가 지방산 + CoA + ATP → fatty acyl-CoA(+ AMP + PPi)", "CPT-1(외막): acyl기를 carnitine으로 → acyl-carnitine", "acyl-carnitine/carnitine cotransporter로 내막 통과", "CPT-2(기질 쪽): 다시 acyl-CoA + carnitine", "malonyl-CoA(지방산 합성 첫 산물)가 CPT-1을 억제 → 합성 중에는 새 지방산이 산화되지 않음(무익 회로 방지)"])
q(T, "★★★", "β-산화 1회전의 4단계(효소·보조인자·산물)를 순서대로 쓰시오.", "acyl-CoA DH(FAD) → trans-Δ² · enoyl-CoA hydratase → L-β-hydroxyacyl · β-hydroxyacyl-CoA DH(NAD⁺) → β-ketoacyl · thiolase(CoA) → acetyl-CoA",
  ["① acyl-CoA dehydrogenase(FAD → ETF → Q): trans-Δ²-enoyl-CoA", "② enoyl-CoA hydratase: H₂O 첨가 → L-β-hydroxyacyl-CoA", "③ β-hydroxyacyl-CoA dehydrogenase(NAD⁺ → NADH): β-ketoacyl-CoA", "④ acyl-CoA acetyltransferase(thiolase): CoA로 절단 → acetyl-CoA + 2탄소 짧아진 acyl-CoA", "1회전당 FADH₂ 1, NADH 1, acetyl-CoA 1"])
q(T, "★★★", "palmitate(16:0) 1분자의 완전 산화 ATP 수율을 계산하시오(활성화 비용 포함).", "7회전 · 8 acetyl-CoA · 7 FADH₂ · 7 NADH · 7×1.5 + 7×2.5 + 8×10 = 108 · 활성화 −2 → 106 ATP",
  ["β-산화 7회전: 7 FADH₂(×1.5 = 10.5), 7 NADH(×2.5 = 17.5) → 28 ATP", "acetyl-CoA 8개 × TCA 10 ATP = 80 ATP", "합 108 ATP, 활성화에서 ATP → AMP(고에너지 결합 2개) = −2", "순수율 106 ATP"])
q(T, "★★", "불포화 지방산(oleate, linoleate) 산화에 추가로 필요한 두 효소와 그 이유를 쓰시오.", "enoyl-CoA isomerase(cis-Δ³ → trans-Δ²) · 2,4-dienoyl-CoA reductase(NADPH) · cis 이중결합은 hydratase 기질 아님",
  ["천연 불포화 지방산은 cis 이중결합이라 enoyl-CoA hydratase가 반응하지 못한다", "Δ³,Δ²-enoyl-CoA isomerase: cis-Δ³ → trans-Δ²로 옮김(oleate)", "2,4-dienoyl-CoA reductase(NADPH): 다불포화(linoleate)의 2,4-diene을 환원", "이중결합 하나당 FADH₂ 1개가 덜 생겨 ATP가 조금 적다"])
q(T, "★★", "홀수 탄소 지방산의 마지막 산물 propionyl-CoA가 succinyl-CoA로 바뀌는 3단계와 필요한 비타민, 결손 질환을 쓰시오.", "propionyl-CoA carboxylase(biotin) · methylmalonyl-CoA epimerase · methylmalonyl-CoA mutase(B12, coenzyme B12) · 메틸말론산혈증",
  ["propionyl-CoA carboxylase(biotin, ATP): D-methylmalonyl-CoA", "methylmalonyl-CoA epimerase: L-methylmalonyl-CoA", "methylmalonyl-CoA mutase(5′-deoxyadenosylcobalamin, B12): succinyl-CoA → TCA", "B12 결핍(악성빈혈)이나 mutase 결손 → methylmalonic acidemia"])
q(T, "★★", "페록시솜 β-산화가 미토콘드리아 β-산화와 다른 점(첫 단계·기질·에너지)을 쓰고 Zellweger 증후군·X-ALD를 설명하시오.", "acyl-CoA oxidase · FAD → O₂ → H₂O₂(catalase) · 열로 손실 · 극장쇄(VLCFA) · Zellweger = 페록시솜 형성 결함 · X-ALD = VLCFA 운반체(ABCD1)",
  ["첫 단계 acyl-CoA oxidase가 전자를 O₂로 바로 넘겨 H₂O₂ 생성(catalase가 분해) → 그 에너지는 열로 손실", "탄소 26개 이상 극장쇄 지방산, 가지 지방산을 짧게 만들어 미토콘드리아로 넘김", "Zellweger 증후군: 페록시솜이 만들어지지 않음(PEX) → VLCFA 축적, 신경 손상", "X-linked adrenoleukodystrophy: VLCFA를 페록시솜으로 들이는 운반체 결손 → 부신·뇌 백질 손상"])
q(T, "★★", "phytanic acid의 α-산화가 필요한 이유와 Refsum병을 설명하시오.", "β 탄소에 methyl 가지 · β-산화 불가 · α-산화로 1탄소 제거 → pristanic acid · Refsum병 = phytanoyl-CoA hydroxylase 결손 · 신경 증상",
  ["엽록소 유래 phytanic acid는 β 탄소(C-3)에 methyl기가 있어 β-산화가 막힌다", "페록시솜 α-산화: phytanoyl-CoA hydroxylase가 α 탄소를 수산화 → 1탄소 제거 → pristanic acid → β-산화", "Refsum병: 이 효소 결손 → phytanic acid 축적 → 신경병증, 망막색소변성"])
q(T, "★★★", "MCAD 결핍증과 자메이카 구토병(hypoglycin)을 β-산화 효소와 증상(저케톤성 저혈당)으로 설명하시오.", "medium-chain acyl-CoA DH · 공복 시 저케톤성 저혈당 · 영아 돌연사 · hypoglycin(ackee 열매) → acyl-CoA DH 비가역 저해",
  ["MCAD(중쇄 acyl-CoA dehydrogenase) 결손: 6–12탄소 지방산을 산화하지 못함", "공복 시 지방산 → 케톤체·ATP를 못 만들어 저케톤성 저혈당, 포도당신생도 저하(ATP·acetyl-CoA 부족), 영아 돌연사의 원인", "자메이카 구토병: 덜 익은 ackee 열매의 hypoglycin이 acyl-CoA dehydrogenase를 비가역 저해 → 같은 증상"])
q(T, "★★★", "케톤체 합성(간)과 이용(간외 조직)의 효소를 쓰고, 간이 케톤체를 쓰지 못하는 이유와 당뇨병성 케톤산증의 기전을 설명하시오.", "thiolase · HMG-CoA synthase · HMG-CoA lyase · β-hydroxybutyrate DH · 간에 β-ketoacyl-CoA transferase(thiophorase) 없음 · oxaloacetate 고갈 · 인슐린 결핍",
  ["간 미토콘드리아: 2 acetyl-CoA → acetoacetyl-CoA(thiolase) → HMG-CoA(HMG-CoA synthase) → acetoacetate(HMG-CoA lyase) → β-hydroxybutyrate(NADH), 일부 acetone", "간외(뇌·심장·근육): β-hydroxybutyrate → acetoacetate → succinyl-CoA에서 CoA를 받아 acetoacetyl-CoA(β-ketoacyl-CoA transferase) → acetyl-CoA", "간에는 transferase가 없어 자신이 만든 케톤체를 쓰지 않는다", "인슐린 결핍: 지방분해↑, oxaloacetate는 포도당신생으로 빠짐 → acetyl-CoA가 TCA로 못 가 케톤체 과다 → 산증"])

T = "아미노산 분해·요소 회로"
q(T, "★★★", "아미노기 전이반응에서 PLP(pyridoxal phosphate)가 작용하는 기전을 ping-pong 방식으로 쓰시오.", "aminotransferase · PLP–Lys(internal aldimine) · Schiff base(external aldimine) · PMP · α-ketoglutarate → glutamate · ping-pong",
  ["PLP는 효소 Lys와 Schiff base(internal aldimine)로 붙어 있다", "아미노산이 들어와 PLP와 새 Schiff base(external aldimine) → 이성질화·가수분해 → α-케토산이 나가고 PMP(pyridoxamine phosphate)가 남음", "두 번째 기질 α-ketoglutarate가 PMP의 아미노기를 받아 glutamate가 되고 PLP가 재생", "기질 둘이 번갈아 붙는 ping-pong 기전, PLP는 전자를 끌어당기는 '전자 싱크'"])
q(T, "★★★", "요소 회로의 단계를 효소·장소(미토콘드리아/세포질)와 함께 쓰고, N-acetylglutamate의 역할을 설명하시오.", "carbamoyl phosphate synthetase I(미토콘드리아, 2 ATP) · ornithine transcarbamoylase → citrulline · argininosuccinate synthetase(세포질, ATP→AMP) · argininosuccinase → fumarate · arginase → urea · NAG = CPS I 필수 활성제",
  ["미토콘드리아: NH₄⁺ + HCO₃⁻ + 2 ATP → carbamoyl phosphate (CPS I) → ornithine과 축합 → citrulline (OTC)", "세포질: citrulline + aspartate + ATP → argininosuccinate (argininosuccinate synthetase) → arginine + fumarate (argininosuccinase)", "arginase: arginine → urea + ornithine(미토콘드리아로 돌아감)", "N-acetylglutamate(acetyl-CoA + glutamate, NAG synthase, arginine이 촉진)는 CPS I의 필수 다른자리 활성제", "fumarate는 aspartate-argininosuccinate 셔틀로 TCA와 연결(Krebs bicycle)"])
q(T, "★★★", "고암모니아혈증이 뇌에 독성을 나타내는 기전과, 요소 회로 결손 환자에게 쓰는 benzoate·phenylbutyrate 치료 원리를 쓰시오.", "α-ketoglutarate 고갈(glutamate DH 역반응) · glutamine 축적·뇌부종 · TCA·ATP↓ · GABA·glutamate 불균형 · benzoate → hippurate(glycine) · phenylbutyrate → phenylacetylglutamine",
  ["뇌에서 NH₄⁺가 α-ketoglutarate → glutamate → glutamine으로 고정되며 α-KG가 고갈 → TCA·ATP 감소", "glutamine이 쌓여 삼투성 뇌부종, glutamate·GABA 부족으로 신경 전달 이상", "치료: benzoate는 glycine과 결합해 hippurate, phenylbutyrate는 phenylacetate가 되어 glutamine과 결합해 소변으로 배설 → 질소를 요소 없이 버림", "저단백 식이, arginine 보충(일반 지식 ⓘ)"])
q(T, "★★★", "페닐케톤뇨증(PKU)의 결손 효소·보조인자, 축적 물질, 진단과 치료를 쓰시오.", "phenylalanine hydroxylase · tetrahydrobiopterin(BH₄) · phenylpyruvate·phenyllactate · 지적 장애 · 신생아 선별 · 저 Phe 식이 · Tyr 필수화 · aspartame 주의",
  ["phenylalanine hydroxylase(혼합기능 산화효소, BH₄·O₂ 필요) 결손 → Phe → Tyr 전환 불가", "Phe가 쌓이고 transamination으로 phenylpyruvate → phenylacetate·phenyllactate(소변, 쥐 냄새)", "치료하지 않으면 지적 장애, 색소 저하", "신생아 선별검사, Phe 제한 식이(Tyr는 필수 아미노산이 됨), aspartame 함유 식품 주의", "BH₄ 합성 결손형도 있음"])
q(T, "★★", "단풍당뇨병(MSUD), 알캅톤뇨증, 호모시스틴뇨증의 결손 효소와 특징을 쓰시오.", "MSUD = branched-chain α-keto acid DH(Val·Leu·Ile) · 알캅톤뇨증 = homogentisate dioxygenase(검은 소변) · 호모시스틴뇨증 = cystathionine β-synthase(B6)",
  ["단풍당뇨병: branched-chain α-keto acid dehydrogenase 복합체 결손 → Val·Ile·Leu 유래 α-케토산 축적, 단풍당 냄새 소변, 신경 손상", "알캅톤뇨증: homogentisate 1,2-dioxygenase(Phe·Tyr 분해) 결손 → homogentisate가 산화되어 소변이 검게, 관절염", "호모시스틴뇨증: cystathionine β-synthase(PLP) 결손 → homocysteine 축적, 수정체 탈구·혈전(일반 지식 ⓘ)"])
q(T, "★★", "아미노산 탄소 골격의 운명에 따라 포도당 생성·케톤 생성 아미노산으로 나누고, 순수 케톤 생성 아미노산 두 가지를 쓰시오.", "Leu·Lys = 순수 케톤 생성 · 포도당+케톤: Phe·Tyr·Trp·Ile·Thr · 진입점: pyruvate·α-KG·succinyl-CoA·fumarate·OAA vs acetyl-CoA·acetoacetyl-CoA",
  ["포도당 생성: pyruvate, α-ketoglutarate, succinyl-CoA, fumarate, oxaloacetate로 들어가는 아미노산", "케톤 생성: acetyl-CoA·acetoacetyl-CoA로 들어가는 것", "순수 케톤 생성: leucine, lysine", "둘 다: phenylalanine, tyrosine, tryptophan, isoleucine, threonine"])
q(T, "★", "glutamate dehydrogenase와 glutamine synthetase가 질소 대사에서 하는 역할을 비교하시오.", "glutamate DH = 산화적 탈아미노화(NAD⁺/NADP⁺, 간 미토콘드리아) · GTP 억제·ADP 활성 · glutamine synthetase = NH₄⁺ 고정(ATP) · glutamine = 혈중 NH₃ 운반체",
  ["glutamate dehydrogenase: glutamate → α-ketoglutarate + NH₄⁺(NAD⁺ 또는 NADP⁺를 모두 씀), 간 미토콘드리아에서 요소 회로로 NH₄⁺ 공급, GTP 억제·ADP 활성", "glutamine synthetase: glutamate + NH₄⁺ + ATP → glutamine, 조직의 독성 NH₃를 무독한 glutamine으로 묶어 간·신장으로 운반", "신장 glutaminase가 NH₄⁺를 내보내 산 배설"])

T = "산화적 인산화 기전"
q(T, "★★★", "Mitchell의 화학삼투설을 설명하고, 이를 뒷받침하는 실험적 증거 2가지를 쓰시오.", "전자전달 → H⁺ 펌핑 → 양성자 구동력(ΔpH+Δψ) → ATP synthase · 막이 닫혀야 함 · 짝풀림제 · 인공 pH 구배로 ATP 합성",
  ["전자가 Complex I·III·IV를 지나며 H⁺를 기질 → 막사이로 퍼냄(NADH 1개당 10 H⁺)", "화학적 농도차(ΔpH)와 전위차(Δψ)를 합한 양성자 구동력이 생김", "H⁺가 ATP synthase F₀를 통해 돌아오며 ADP + Pi → ATP", "증거: ① 내막이 손상되면 ATP 합성 불가 ② 짝풀림제가 구배를 없애면 합성 정지 ③ 인공적으로 pH 구배를 준 소포·미토콘드리아에서 전자전달 없이 ATP 합성"])
q(T, "★★★", "ATP synthase의 결합 변화 기전(Boyer)을 β 소단위의 세 가지 상태와 γ 소단위 회전으로 설명하시오.", "F₁ α₃β₃γ · β-ADP(loose)·β-ATP(tight)·β-empty(open) · H⁺ 흐름 → c-고리·γ 회전 · 120° 회전마다 상태 변화 · ATP 방출에 에너지",
  ["F₁은 α₃β₃ 육량체와 가운데 γ축, F₀는 a 소단위와 c-고리", "세 β 소단위는 동시에 다른 상태: β-ADP(느슨, ADP+Pi 결합), β-ATP(단단, ATP 형성), β-empty(열림, ATP 방출)", "H⁺가 a–c 사이로 흐르면 c-고리와 γ가 회전, γ가 120° 돌 때마다 각 β의 상태가 바뀜", "효소 표면에서 ATP 형성의 ΔG°는 거의 0, 에너지는 단단히 붙은 ATP를 떼어내는 데 쓰인다", "회전 증거: 형광 액틴 필라멘트 회전 관찰"])
q(T, "★★", "Complex III의 Q 회로를 설명하고 QH₂ 2개당 막사이로 나가는 H⁺ 수를 쓰시오.", "QH₂ → Qo 자리 · 전자 1개 → Fe-S → cyt c₁ → cyt c · 다른 1개 → cyt bL → bH → Qi · Q·⁻(semiquinone) · 4 H⁺ 방출·2 H⁺ 흡수",
  ["1단계: QH₂가 P쪽에서 산화, 한 전자는 Rieske Fe-S → cyt c₁ → cyt c, 다른 전자는 cyt bL → bH → N쪽 Q를 semiquinone으로, H⁺ 2개 방출", "2단계: 두 번째 QH₂가 같은 일, N쪽 semiquinone이 전자·기질 H⁺ 2개를 받아 QH₂로", "순: QH₂ 1개 산화, cyt c 2개 환원, 막사이로 4 H⁺, 기질에서 2 H⁺ 흡수"])
q(T, "★★", "세포질 NADH가 미토콘드리아로 전자를 넘기는 malate-aspartate 셔틀과 glycerol 3-phosphate 셔틀을 조직·ATP 수율로 비교하시오.", "malate-aspartate = 간·심장·신장 · malate DH·aminotransferase · NADH 그대로(2.5 ATP) · glycerol 3-P = 근육·뇌 · FAD·Q로(1.5 ATP)",
  ["NADH는 내막을 직접 통과하지 못한다", "malate-aspartate 셔틀(간·신장·심장): OAA + NADH → malate → 기질에서 다시 OAA + NADH → aspartate로 나감 → 2.5 ATP", "glycerol 3-phosphate 셔틀(골격근·뇌): DHAP + NADH → glycerol 3-P → 내막 바깥면 FAD-효소가 Q로 전자 전달 → 1.5 ATP", "그래서 포도당 수율이 32 또는 30"])
q(T, "★★", "미토콘드리아에서 활성산소(ROS)가 생기는 자리와 이를 없애는 효소, 미토콘드리아 DNA 돌연변이 질환(LHON 등)을 쓰시오.", "Complex I·III semiquinone · 초과산화물(O₂·⁻) · superoxide dismutase · glutathione peroxidase · NADPH · LHON = Complex I 유전자 · 모계 유전",
  ["Complex I·III의 semiquinone(Q·⁻)이 O₂에 전자 하나를 주어 superoxide(O₂·⁻) 생성", "superoxide dismutase → H₂O₂ → glutathione peroxidase(GSH, 셀레늄)·catalase → H₂O, GSSG는 NADPH로 재환원", "미토콘드리아 DNA는 모계로만 유전, 13개 단백질 암호", "LHON(레버 시신경병증): Complex I(ND) 유전자 점돌연변이 → 시신경 손상, MERRF: tRNA^Lys 돌연변이(일반 지식 ⓘ)"])
q(T, "★", "P/O 비가 NADH 2.5, succinate 1.5인 이유를 펌핑되는 양성자 수로 설명하시오.", "NADH: I 4 + III 4 + IV 2 = 10 H⁺ · succinate: 6 H⁺ · ATP 1개 = 4 H⁺(3 + 운반 1) · 10/4 = 2.5 · 6/4 = 1.5",
  ["NADH 1개의 전자쌍: Complex I 4 H⁺, III 4 H⁺, IV 2 H⁺ → 10 H⁺", "succinate(Complex II)는 I을 건너뛰어 6 H⁺", "ATP 1개: ATP synthase에 약 3 H⁺ + Pi·ADP 운반에 1 H⁺ = 4 H⁺", "10/4 = 2.5, 6/4 = 1.5"])

T = "지질 생합성·약물"
q(T, "★★★", "statin의 1) 표적 효소 2) 억제 방식 3) apparent Km·Vmax 변화를 이중역수 그래프와 함께 쓰고, 4) 혈중 LDL이 떨어지는 이유를 설명하시오.", "HMG-CoA reductase · 경쟁적 저해(mevalonate 전구 구조 유사) · Km↑·Vmax 불변 · y절편 같음 · 세포 콜레스테롤↓ → SREBP → LDL 수용체↑",
  ["1) HMG-CoA reductase(HMG-CoA → mevalonate, 콜레스테롤 합성 속도조절 단계)", "2) statin(lovastatin 등)은 mevalonate(전이 상태)와 닮아 기질과 경쟁하는 경쟁적 저해제", "3) apparent Km 증가, Vmax 불변 → 이중역수 그래프에서 y절편은 같고 기울기·x절편이 변함", "4) 간세포 콜레스테롤 감소 → SREBP 활성 → LDL 수용체 합성↑ → 혈중 LDL 흡수 증가"])
q(T, "★★★", "콜레스테롤 합성이 SREBP–SCAP–Insig에 의해 조절되는 과정을 콜레스테롤이 많을 때·적을 때로 나누어 설명하시오.", "SREBP–SCAP(ER) · Insig 결합(콜레스테롤 많음) · 적을 때 Golgi 이동 · S1P·S2P 절단 · 핵 → SRE · HMG-CoA reductase·LDL 수용체 유전자",
  ["SREBP는 ER 막에 SCAP과 함께 박혀 있다", "콜레스테롤이 많으면 SCAP이 Insig와 결합해 ER에 붙잡힘 → 전사 꺼짐", "적으면 SREBP–SCAP이 Golgi로 이동 → protease S1P·S2P가 잘라 N말단 전사인자를 떼어냄", "핵으로 들어가 SRE에 결합 → HMG-CoA reductase·LDL 수용체 등 전사↑", "HMG-CoA reductase 자체도 콜레스테롤 많으면 Insig–ubiquitin으로 분해, AMPK 인산화로 불활성"])
q(T, "★★★", "acetyl-CoA carboxylase(ACC)의 반응과 조절(다른자리·공유수식·호르몬)을 쓰시오.", "acetyl-CoA + HCO₃⁻ + ATP → malonyl-CoA · biotin · citrate 활성(중합) · palmitoyl-CoA 억제 · AMPK·PKA 인산화 → 불활성 · 인슐린 탈인산화 → 활성",
  ["지방산 합성의 속도조절 단계: acetyl-CoA + HCO₃⁻ + ATP → malonyl-CoA (biotin carboxylase + carboxyltransferase)", "다른자리: citrate가 활성화(필라멘트 중합), palmitoyl-CoA가 억제", "공유수식: AMPK(에너지 부족)·글루카곤/에피네프린-PKA가 인산화 → 불활성", "인슐린 → 탈인산화 → 활성", "malonyl-CoA는 CPT-1도 억제 → 합성과 산화를 반대로 묶음"])
q(T, "★★", "지방산 합성(FAS)과 β-산화를 장소, 운반체(ACP vs CoA), 전자 운반체, 중간체 입체배치, 탄소 단위로 비교하시오.", "합성: 세포질·ACP·NADPH·D-β-hydroxy·malonyl-CoA(2C, CO₂ 방출) · 분해: 미토콘드리아·CoA·FAD/NAD⁺·L-β-hydroxy·acetyl-CoA",
  ["장소: 합성 = 세포질, 분해 = 미토콘드리아 기질", "운반체: 합성 = ACP(phosphopantetheine), 분해 = CoA", "전자: 합성 = NADPH(환원), 분해 = FAD·NAD⁺(산화)", "중간체: 합성 = D-β-hydroxyacyl, 분해 = L-β-hydroxyacyl", "단위: 합성은 malonyl-CoA로 2탄소씩 더하며 CO₂가 빠짐(축합을 유리하게), 분해는 acetyl-CoA로 2탄소씩 떼냄"])
q(T, "★★", "지방산 합성에 필요한 acetyl-CoA와 NADPH가 세포질로 공급되는 citrate 셔틀을 설명하시오.", "미토콘드리아 citrate → 세포질 · citrate lyase(ATP) → acetyl-CoA + OAA · malate DH · malic enzyme → pyruvate + NADPH · PPP NADPH",
  ["acetyl-CoA는 내막을 못 지나므로 oxaloacetate와 citrate가 되어 citrate 운반체로 나간다", "세포질 citrate lyase(ATP): citrate → acetyl-CoA + oxaloacetate", "oxaloacetate → malate(malate DH, NADH) → malic enzyme → pyruvate + CO₂ + NADPH", "pyruvate는 미토콘드리아로 돌아감", "나머지 NADPH는 오탄당 인산 경로가 공급"])
q(T, "★★", "TAG와 인지질 합성의 공통 전구체(phosphatidic acid)와 갈림길, 지방세포의 glyceroneogenesis 의미를 쓰시오.", "glycerol 3-phosphate + 2 acyl-CoA → phosphatidic acid · 탈인산 → DAG → TAG · CDP-DAG/CDP-alcohol → 인지질 · glyceroneogenesis(PEPCK) · TZD",
  ["glycerol 3-phosphate + fatty acyl-CoA 2개 → phosphatidic acid", "phosphatidic acid phosphatase → diacylglycerol → acyl-CoA 하나 더 → TAG", "또는 CDP-diacylglycerol(또는 CDP-choline 등)로 활성화되어 인지질", "지방세포는 glycerol kinase가 거의 없어 pyruvate에서 PEPCK로 glycerol 3-P를 만든다(glyceroneogenesis) → 유리지방산 재에스터화", "thiazolidinedione(PPARγ)이 PEPCK를 늘려 혈중 지방산을 낮춤"])
q(T, "★★", "지단백(chylomicron, VLDL, LDL, HDL)의 생성 장소와 운반 물질, 주요 apolipoprotein을 쓰고 가족성 고콜레스테롤혈증을 설명하시오.", "chylomicron(장, 식이 TAG, apoB-48·C-II) · VLDL(간, 내인 TAG, apoB-100) · LDL(콜레스테롤 → 조직) · HDL(역수송, apoA-I, LCAT) · lipoprotein lipase · FH = LDL 수용체 결손",
  ["chylomicron: 장에서 식이 TAG 운반, apoB-48, apoC-II가 lipoprotein lipase 활성화", "VLDL: 간에서 만든 TAG·콜레스테롤, apoB-100 → IDL → LDL", "LDL: 콜레스테롤을 간외 조직으로, LDL 수용체(apoB-100 인식)로 세포내 흡입", "HDL: 조직의 콜레스테롤을 간으로 역수송, apoA-I이 LCAT 활성화", "가족성 고콜레스테롤혈증: LDL 수용체 결손 → 혈중 LDL 매우 높음 → 조기 동맥경화"])
q(T, "★★", "에탄올이 간에서 대사되는 경로(ADH·ALDH·MEOS)와 NADH 과잉이 지방간·젖산혈증을 일으키는 이유, disulfiram의 작용을 쓰시오.", "ADH → acetaldehyde · ALDH → acetate · CYP2E1(MEOS) · NADH/NAD⁺↑ · 포도당신생↓·지방산 산화↓·TAG 합성↑ · disulfiram = ALDH 저해 → acetaldehyde 축적",
  ["alcohol dehydrogenase(NAD⁺): ethanol → acetaldehyde → aldehyde dehydrogenase(NAD⁺): acetate → acetyl-CoA", "많이 마시면 CYP2E1(MEOS)도 작동(NADPH 소모, ROS)", "NADH/NAD⁺ 비가 높아져 pyruvate → lactate(젖산혈증), 포도당신생·β-산화 억제, glycerol 3-P↑ → TAG 축적(지방간)", "disulfiram은 ALDH를 저해 → acetaldehyde가 쌓여 구토·홍조(혐주 요법)(일반 지식 ⓘ)"])
q(T, "★", "eicosanoid 합성에서 COX의 두 활성과 aspirin(비가역 아세틸화)·ibuprofen(가역)·COX-2 선택적 저해제의 차이를 쓰시오.", "arachidonate(PLA₂) · cyclooxygenase + peroxidase · PGH₂ · aspirin = Ser 아세틸화 비가역 · ibuprofen = 경쟁적 가역 · celecoxib = COX-2 선택 · 스테로이드 = PLA₂ 억제",
  ["phospholipase A₂가 막인지질에서 arachidonate를 떼어냄(스테로이드가 억제)", "COX(prostaglandin H₂ synthase): cyclooxygenase 활성 → PGG₂, peroxidase 활성 → PGH₂ → prostaglandin·thromboxane", "aspirin: COX 활성자리 Ser을 아세틸화해 비가역 저해(혈소판은 핵이 없어 오래감)", "ibuprofen·naproxen: 기질과 경쟁하는 가역 저해", "celecoxib: 염증성 COX-2 선택, 위장 부작용↓"])

T = "대사 약물(23장 연계)"
q(T, "★★★", "metformin의 작용 기전을 AMPK와 간 포도당신생 억제로 설명하시오.", "AMPK 활성 · Complex I 억제 → AMP/ATP↑ · 간 포도당신생 유전자(PEPCK·G6Pase)↓ · ACC 인산화 → 지방산 산화↑ · 근육 포도당 섭취↑",
  ["미토콘드리아 Complex I을 약하게 억제 → ATP 감소, AMP/ATP 비 증가 → AMPK 활성(일부 기전 논란)", "AMPK가 간 포도당신생(PEPCK, glucose 6-phosphatase 발현)을 억제 → 공복 혈당↓", "ACC를 인산화해 malonyl-CoA↓ → 지방산 산화↑, 합성↓", "근육 GLUT4 이동 촉진"])
q(T, "★★", "thiazolidinedione(rosiglitazone 등)과 fibrate의 표적(PPAR 아형)과 작용을 비교하시오.", "TZD = PPARγ(지방조직) · 인슐린 감수성↑ · adiponectin↑ · fibrate = PPARα(간·근육) · β-산화 유전자↑ · 혈중 TAG↓",
  ["PPAR는 리간드로 활성화되는 핵수용체 전사인자", "TZD: PPARγ 작용제 → 지방세포 분화·지방산 저장(glyceroneogenesis), adiponectin 분비 → 근육·간 인슐린 감수성 증가", "fibrate: PPARα 작용제 → 간·근육의 지방산 흡수·β-산화 유전자 증가 → 혈중 TAG 감소"])
q(T, "★★", "sulfonylurea가 췌장 β세포에서 인슐린 분비를 일으키는 과정을 포도당 자극 분비 경로와 비교해 쓰시오.", "GLUT2 · glucokinase · ATP↑ · ATP 의존 K⁺ 채널(SUR1) 닫힘 · 탈분극 · 전압 개폐 Ca²⁺ 채널 · 인슐린 소포 방출 · sulfonylurea = SUR1 결합",
  ["포도당 → GLUT2 → glucokinase(포도당 감지) → 해당·산화 → ATP 증가", "ATP가 ATP 의존 K⁺ 채널을 닫음 → 막 탈분극 → 전압 개폐 Ca²⁺ 채널 열림 → Ca²⁺ 유입 → 인슐린 소포 방출", "sulfonylurea(glibenclamide)는 K⁺ 채널의 SUR1 소단위에 결합해 직접 닫음 → 포도당 없이도 분비", "glucokinase 돌연변이 → MODY2(일반 지식 ⓘ)"])
q(T, "★", "acarbose와 orlistat의 표적과, 이들이 혈당·체중을 낮추는 원리를 쓰시오.", "acarbose = 장 α-glucosidase 저해 → 이당·올리고당 분해↓ · 식후 혈당↓ · orlistat = 췌장 lipase 비가역 저해(Ser) → 지방 흡수↓",
  ["acarbose: 소장 솔가장자리 α-glucosidase(sucrase 등)를 저해 → 탄수화물 흡수 지연 → 식후 고혈당 감소", "orlistat: 췌장·위 lipase 활성자리 Ser과 공유 결합 → TAG가 분해되지 않아 흡수↓ → 체중 감소, 지방변(일반 지식 ⓘ)"])

T = "생체에너지학"
q(T, "★★", "ΔG'°와 ΔG의 차이를 쓰고, ΔG'°가 양수인 반응이 세포 안에서 일어날 수 있는 두 가지 방법을 쓰시오.", "ΔG'° = 표준 조건(1 M, pH 7) · ΔG = ΔG'° + RT ln Q · 산물 농도 낮게 유지 · 짝반응(ATP 가수분해) · ΔG 합산",
  ["ΔG'°: 모든 반응물·생성물 1 M, pH 7, 25 °C에서의 자유에너지 변화(상수)", "ΔG = ΔG'° + RT ln([산물]/[반응물]) → 실제 세포 농도에서의 값", "① 산물을 다음 반응이 바로 소비해 [산물]을 낮게 → ΔG < 0 (예: aldolase 반응)", "② ΔG'°가 큰 음수인 반응(ATP 가수분해)과 짝지어 공통 중간체로 합산 ΔG를 음수로"])
q(T, "★★", "ATP 가수분해의 ΔG'°가 큰 음수(−30.5 kJ/mol)인 화학적 이유 세 가지를 쓰시오.", "음전하 반발 완화 · 산물(ADP·Pi) 공명 안정화 · 산물 이온화(H⁺ 방출) · 산물 수화 · 세포 내 ΔG ≈ −50~−65",
  ["인산기들의 음전하 반발이 가수분해로 줄어든다", "생성된 Pi(와 ADP)는 공명 구조가 많아 안정", "ADP가 곧바로 이온화(H⁺ 방출)해 낮은 농도", "산물이 반응물보다 잘 수화된다", "세포 안 실제 ΔG(ΔGp)는 −50 ~ −65 kJ/mol"])
q(T, "★", "ATP보다 인산기 전달 퍼텐셜이 높은 화합물 3가지를 쓰고, 해당과정에서 기질 수준 인산화에 쓰이는 두 화합물을 고르시오.", "PEP(−61.9) · 1,3-bisphosphoglycerate(−49.3) · phosphocreatine(−43.0) · 해당 = 1,3-BPG·PEP",
  ["phosphoenolpyruvate(PEP) −61.9 kJ/mol: enol → keto 호변이성", "1,3-bisphosphoglycerate −49.3: 산무수물", "phosphocreatine −43.0: 근육의 ATP 완충(creatine kinase)", "해당과정 기질 수준 인산화: 1,3-BPG(phosphoglycerate kinase), PEP(pyruvate kinase)"])
q(T, "★", "NAD⁺, FAD의 구조적 공통점(구성 성분)을 쓰고, 각각 몇 개의 전자를 어떤 형태로 받는지 비교하시오.", "ADP + 비타민(nicotinamide·riboflavin) · NAD⁺ = hydride(H⁻, 전자 2) 1회 · FAD = 전자 1개 또는 2개(semiquinone 가능) · NAD = 이동성, FAD = 단단히 결합",
  ["둘 다 AMP(ADP) 부분에 비타민 유래 고리가 붙은 뉴클레오타이드", "NAD⁺(nicotinamide, 나이아신): hydride 이온(H⁻ = 2전자)을 한 번에 받아 NADH, 효소에서 떨어져 나가 다른 효소로 이동", "FAD(riboflavin, B2): 1전자(FADH· semiquinone) 또는 2전자, 효소에 단단히 결합된 보결분자단(flavoprotein)"])
