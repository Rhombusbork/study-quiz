# 생약학Ⅱ 중간 범위(과실·전초·엽·피·화·목류) 생약 카드.
# 출처: 생약학·한약제제학 요약집 77–113쪽(Y) + 교재 생약학 개정2판 각론(T). G = 일반 지식(요약집 글자가 깨졌거나 빠진 곳), 해설에 ⓘ 표시.
# 필드: latin, grp(부), plants[(한글, 학명)], part(약용부위), fam(한글, Latin), cls(주성분 계열), comps{계열: [성분…]},
#       ph[(약리 문장, 관련 성분 또는 "")], use(응용), test(확인시험), note, src
C = {}


def c(name, latin, grp, plants, part, fam, cls, comps, ph=(), use="", test="", note="", src="Y"):
    C[name] = dict(latin=latin, grp=grp, plants=plants, part=part, fam=fam, cls=cls, comps=comps,
                   ph=list(ph), use=use, test=test, note=note, src=src)


# ── 과실류 ──
c("고추", "Capsici Fructus", "과실", [("고추", "Capsicum annuum")], "열매", ("가지과", "Solanaceae"), "capsaicinoid",
  {"capsaicinoid(신미성분)": ["capsaicin", "dihydrocapsaicin", "nor-dihydrocapsaicin"], "carotenoid(붉은색)": ["capsanthin", "β-carotene", "violaxanthin"], "기타": ["capsicoside"]},
  [("소화액 분비 촉진, 소화관 운동 항진", "capsaicin"), ("발적작용(피부 자극)", ""), ("항비만·항당뇨 작용", "")],
  "피부자극약(신경통·근육통에 외용), 향신료, 신미성 건위·구풍제", "TLC로 capsaicin 확인", "capsaicinoid = vanillylamine의 acyl 유도체")
c("대추", "Zizyphi Fructus", "과실", [("대추나무", "Zizyphus jujuba var. inermis"), ("보은대추나무", "Zizyphus jujuba var. hoonensis")], "잘 익은 열매", ("갈매나무과", "Rhamnaceae"), "triterpenoid",
  {"pentacyclic triterpenoid": ["oleanolic acid", "betulinic acid"], "dammarane triterpenoid": ["zizyphus saponin"], "benzylalcohol glycoside": ["zizybeoside"], "기타": ["oleamide"]},
  [("진정작용(스트레스성 위궤양 예방)", ""), ("뇌신경세포 기능 강화", "oleamide")],
  "강장, 보혈, 완하, 진정, 진통약", "", "속명은 Ziziphus이나 약전에는 Zizyphus로 표기")
c("마리아엉겅퀴", "Silybi Mariani Fructus", "과실", [("마리아엉겅퀴", "Silybum marianum")], "열매", ("국화과", "Compositae"), "flavonolignan",
  {"flavonolignan": ["silybin(silibinin)", "isosilybin", "silychristin", "silydianin"]},
  [("간세포 보호작용", "silymarin"), ("항산화·항염증 작용", "flavonolignan")],
  "알코올 중독, 간질환, 담석증, 황달", "2,4-dinitrophenylhydrazine으로 발색(flavonolignan)",
  "silymarin = silybin·isosilybin·silychristin·silydianin 혼합물(추출물의 70%). 라틴명 Cardui Mariani Fructus라고도 함")
c("산사", "Crataegi Fructus", "과실", [("산사나무", "Crataegus pinnatifida")], "잘 익은 열매", ("장미과", "Rosaceae"), "flavonoid",
  {"flavonoid": ["quercetin glycoside", "vitexin", "pinnatifinoside"], "청산배당체": ["amygdalin"], "triterpenoid": ["crataegolic acid", "ursolic acid", "corosolic acid"]},
  [("소화액 분비 촉진", "crataegolic acid"), ("혈관 확장 → 혈압강하, 관상동맥 기능부전에 유효", "flavonoid")],
  "소화, 지사, 구어혈약 — 육체(고기 체함)에 의한 흉복통, 고혈압, 고지혈")
c("산수유", "Corni Fructus", "과실", [("산수유나무", "Cornus officinalis")], "잘 익은 열매에서 씨를 제거한 것(과육)", ("층층나무과", "Cornaceae"), "iridoid",
  {"iridoid glycoside": ["loganin", "morroniside"], "secoiridoid glycoside": ["sweroside"], "bisiridoid": ["cornuside"], "triterpenoid": ["ursolic acid", "oleanolic acid"], "기타": ["tannin", "gallic acid"]},
  [("이뇨·일시적 혈압강하(물추출물)", ""), ("혈당강하(항당뇨)", "oleanolic acid·ursolic acid")],
  "자양강장, 수렴약")
c("산초", "Zanthoxyli Pericarpium", "과실", [("초피나무", "Zanthoxylum piperitum"), ("산초나무", "Zanthoxylum schinifolium"), ("화초", "Zanthoxylum bungeanum")], "잘 익은 열매껍질(과피)", ("운향과", "Rutaceae"), "acid amide",
  {"acid amide(신미성분)": ["α-sanshool", "β-sanshool", "hydroxy-α-sanshool"], "정유": ["citronellal", "limonene"], "lignan": ["piperitol", "xanthoxylol"]},
  [("건위작용", "sanshool"), ("국소 지각마비 작용", "sanshool·sanshoamide"), ("살충·어(魚)해독 작용", "sanshool")],
  "신미성·방향성 건위약, 장내 기생충 구제, 충어독 해독, 고미틴크 원료")
c("연교", "Forsythiae Fructus", "과실", [("의성개나리", "Forsythia viridissima"), ("연교(중국개나리)", "Forsythia suspensa")], "열매", ("물푸레나무과", "Oleaceae"), "lignan",
  {"lignan": ["arctiin", "arctigenin", "matairesinol"], "caffeoyl glycoside": ["forsythiaside", "suspensoside", "acteoside"], "triterpene": ["betulinic acid", "ursolic acid"]},
  [("항세균작용", "forsythiaside·suspensoside"), ("항바이러스, 강심·이뇨, 진토", "")],
  "소염, 이뇨, 배농, 해독 — 염증성 질환·피부병, 은교산", "Liebermann-Burchard 반응 양성, Mg-HCl 반응 양성")
c("오미자", "Schisandrae Fructus", "과실", [("오미자", "Schisandra chinensis")], "잘 익은 열매", ("오미자과", "Schisandraceae"), "lignan",
  {"lignan": ["schisandrin A~C", "schisandrol A·B", "gomisin A~H", "schisantherin"], "정유": ["citral", "chamigrene"], "기타": ["citric acid", "malic acid"]},
  [("간세포 보호작용", "gomisin A·schisandrin"), ("진해·거담, 중추신경 흥분, 혈압강하", "")],
  "진해, 수렴, 지사, 자양강장약", "", "dibenzocyclooctadiene lignan")
c("지실", "Ponciri Fructus Immaturus", "과실", [("탱자나무", "Poncirus trifoliata")], "익지 않은 열매", ("운향과", "Rutaceae"), "flavanone",
  {"정유": ["(+)-limonene(주성분)", "cymene", "pinene", "myrcene"], "flavanone": ["hesperidin", "neohesperidin", "naringin", "poncirin"], "coumarin": ["umbelliferone", "imperatorin", "auraptene"]},
  [("건위 — 소화액 분비·위장 연동운동 촉진", "정유·flavonoid"), ("항알러지, 거담, 콜레스테롤 저하", "")],
  "방향성 고미건위약 — 복부창만, 위장무력성 소화불량, 위내 가스 제거", "Mg-HCl 시액에 적자색(flavonoid)")
c("진피", "Citri Unshiu Pericarpium", "과실", [("귤나무", "Citrus unshiu"), ("귤나무", "Citrus reticulata")], "잘 익은 열매껍질", ("운향과", "Rutaceae"), "flavanone",
  {"flavonoid": ["hesperidin", "naringin", "neohesperidin", "nobiletin"], "limonoid": ["nomilinic acid glucoside", "obacunone glucoside"], "alkaloid": ["synephrine"], "정유": ["(+)-limonene", "linalool", "terpineol"]},
  [("건위·구풍 작용", "정유·flavonoid"), ("모세혈관 강화, 혈중지질 저하", "hesperidin"), ("항종양 작용", "nobiletin")],
  "소화불량, 가래가 많은 기침", "Mg-HCl 시액에 적자색(flavonoid)", "청피 = 귤나무의 덜 익은 열매껍질(G)")
c("치자", "Gardeniae Fructus", "과실", [("치자나무", "Gardenia jasminoides")], "잘 익은 열매(그대로 또는 데치거나 찐 것)", ("꼭두서니과", "Rubiaceae"), "iridoid",
  {"iridoid": ["geniposide", "genipin", "gardenoside", "shanzhiside", "geniposidic acid"], "carotenoid(황색 색소)": ["crocin", "crocetin"]},
  [("이담(담즙 분비 촉진)", "genipin·crocin·crocetin"), ("간세포 보호", "geniposide·crocin"), ("혈압강하(교감신경 중추)", "EtOH 추출물")],
  "이담, 소염, 지혈, 해열, 진정약", "crocin 색소시험, TLC로 geniposide 확인")
c("홉", "Humuli Strobilus", "과실", [("홉", "Humulus lupulus")], "잘 익은 구과(球果)", ("삼과", "Cannabaceae"), "고미질(acylphloroglucinol)",
  {"고미질": ["humulone", "lupulone", "cohumulone"], "정유": ["humulene", "myrcene"], "prenylflavonoid": ["xanthohumol", "isoxanthohumol", "8-prenylnaringenin"]},
  [("광범위 항균", ""), ("수면 유도·진정", "methylbutenol"), ("phytoestrogen 작용", "8-prenylnaringenin")],
  "방향성 고미건위약, 이뇨, 진정, 맥주 향미료(방부)", "", "삼과 생약이나 생약규격집에는 뽕나무과로 잘못 기재")
c("회향", "Foeniculi Fructus", "과실", [("회향", "Foeniculum vulgare")], "잘 익은 열매", ("산형과", "Umbelliferae"), "phenylpropanoid",
  {"phenylpropanoid": ["anethole", "estragole", "chavicol"], "monoterpenoid": ["fenchone", "limonene"], "coumarin": ["scopoletin", "bergapten"]},
  [("건위·진경", ""), ("항균·살충", "(+)-fenchone"), ("에스트로겐 유사 작용", "dianethole·photoanethole")],
  "방향성 건위, 정장, 구풍, 거담, 진통약", "", "오래되면 anethole → anisaldehyde로 변해 함량 증가. 시라자(Anethi Fructus) = 소회향 Anethum graveolens 열매")
c("팔각회향", "Illicii Veri Fructus", "과실", [("팔각회향", "Illicium verum")], "열매(그대로 또는 데쳐서 말린 것)", ("붓순나무과", "Illiciaceae"), "phenylpropanoid",
  {"정유": ["anethole", "limonene", "cineole"], "sesquiterpenoid": ["veranisatin A·B"]},
  [("항세균·항진균", "")], "방향성 건위, 진통약 — 복통, 한습각기")
c("후추", "Piperis Nigri Fructus", "과실", [("후추", "Piper nigrum")], "채 익기 전의 열매", ("후추과", "Piperaceae"), "acid amide",
  {"acid amide(신미성분)": ["piperine", "piperyline", "chavicine"], "lignan": ["cubebin"], "정유": ["phellandrene", "pinene"]},
  [("건위 — 연동운동·위산분비 촉진", ""), ("살충·항세균", "piperine·retrofractamide A")],
  "향신료, 방향성 신미건위약, 구풍약", "TLC로 piperine 확인")
# ── 전초류 ──
c("광곽향", "Pogostemonis Herba", "전초", [("광곽향", "Pogostemon cablin")], "지상부", ("꿀풀과", "Labiatae"), "sesquiterpenoid",
  {"sesquiterpenoid": ["patchouli alcohol", "patchoulene"], "flavonoid": ["retusin", "pachypodol", "licochalcone A"]},
  [("건위 — 소화액 분비 촉진, 구토 억제", ""), ("진정·해열", "")],
  "방향성 건위약 — 여름철 식체·감기, 구토, 설사")
c("당약", "Swertiae Herba", "전초", [("쓴풀", "Swertia japonica")], "꽃이 필 때의 전초", ("용담과", "Gentianaceae"), "secoiridoid",
  {"secoiridoid glycoside(고미성분)": ["swertiamarin", "sweroside", "gentiopicroside", "amarogentin"], "xanthone": ["swertianin", "bellidifolin"], "flavonoid": ["swertisin", "homoorientin"]},
  [("위액·담즙·췌액 분비 증가", "swertiamarin"), ("간세포 보호", "amarogentin·bellidifolin"), ("탈모 치료(알코올 추출물)", "")],
  "고미건위약 — 소화불량, 식욕부진", "TLC로 swertiamarin 확인")
c("대마", "Cannabis Herba", "전초", [("대마", "Cannabis sativa")], "미숙 과수(암꽃이삭) 및 잎", ("삼과", "Cannabaceae"), "cannabinoid",
  {"산성 cannabinoid": ["THCA", "CBDA", "CBCA"], "중성 cannabinoid": ["Δ9-THC", "CBD", "CBC", "CBN"]},
  [("행복감·환각·감각 이상 — 약리작용은 주로 THC", "THC"), ("기관지 확장·안압 저하·진토", "THC")],
  "환각제(법으로 금지·제한), 진정·진통·최면", "", "THC는 지용성 → 11-hydroxy-THC로 대사, 일주일 뒤에도 요에서 검출. 불법품: 마리화나, 하시시, 해시 오일")
c("로벨리아초", "Lobeliae Herba", "전초", [("로벨리아", "Lobelia inflata")], "전초", ("초롱꽃과", "Campanulaceae"), "piperidine alkaloid",
  {"piperidine alkaloid": ["lobeline", "lobelidine", "lobelanine"]},
  [("호흡 흥분", "lobeline"), ("기관지 확장(β-adrenergic)", "lobeline")],
  "lobeline(호흡흥분약) 원료 — 신생아 가사, 가스·마취제 중독, 금연보조제")
c("마황", "Ephedrae Herba", "전초", [("초마황", "Ephedra sinica"), ("중마황", "Ephedra intermedia"), ("목적마황", "Ephedra equisetina")], "초질경(草質莖)", ("마황과", "Ephedraceae"), "phenylethylamine alkaloid",
  {"phenylethylamine alkaloid": ["ephedrine", "pseudoephedrine", "norephedrine", "methylephedrine"], "기타": ["ephedradine A~C"]},
  [("발한·해열·기관지 평활근 이완(진해)·혈압 상승", "ephedrine"), ("비점막 혈관 수축 → 콧물감기약", "pseudoephedrine"), ("혈압 강하 — 마황근 성분", "ephedradine")],
  "발한, 진해, 이뇨약", "", "ephedrine은 adrenaline과 구조가 비슷한 간접 교감신경 흥분제, 도핑 금지약물. 마황근 Ephedrae Radix는 반대로 혈압강하")
c("박하", "Menthae Herba", "전초", [("박하", "Mentha arvensis var. piperascens")], "지상부", ("꿀풀과", "Labiatae"), "monoterpenoid(정유)",
  {"정유": ["(-)-menthol", "(-)-menthone", "isomenthone"], "배당체": ["menthol glucoside"]},
  [("건위·구풍", "menthol"), ("국소마취·지양(가려움 억제)", "")],
  "방향성 건위·구풍약, 멘톨 원료, 구강청결제", "", "줄기가 네모나고 입에 넣으면 시원함. 약전 수재: 박하수, 박하유")
c("빈카", "Catharanthi Herba", "전초", [("일일초", "Catharanthus roseus")], "전초", ("협죽도과", "Apocynaceae"), "indole alkaloid",
  {"bisindole alkaloid": ["vinblastine", "vincristine"], "indole alkaloid": ["ajmalicine", "serpentine", "catharanthine", "vindoline"]},
  [("항암 — tubulin 결합으로 microtubule 형성 억제", "vinblastine·vincristine"), ("뇌혈류 증대(Vinca minor 성분)", "vincamine")],
  "Hodgkin병·백혈병 치료(vincristine·vinblastine), 반합성 vindesine·vinorelbine 원료", "",
  "vinblastine은 백혈구를 크게 줄여 사용량 제한. 학명 Vinca rosea라고도 함")
c("음양곽", "Epimedii Herba", "전초", [("삼지구엽초", "Epimedium koreanum"), ("음양곽", "Epimedium brevicornum")], "지상부", ("매자나무과", "Berberidaceae"), "flavonoid glycoside",
  {"flavonoid glycoside": ["icariin", "icariside", "epimedin A~C"]},
  [("성기능 흥분 — 정액 분비 촉진", "epimedin"), ("간세포 보호", "icariin"), ("관상동맥 확장 → 혈압강하", "")],
  "강정, 강심, 이뇨, 신경성 강장제 — 발기부전, 갱년기 고혈압", "TLC로 icariin 확인")
c("인진호", "Artemisiae Capillaris Herba", "전초", [("사철쑥", "Artemisia capillaris")], "지상부", ("국화과", "Compositae"), "chromone·coumarin",
  {"polyacetylene": ["capillin", "capillene"], "coumarin": ["esculetin", "scoparone"], "isocoumarin": ["capillarin"], "chromone": ["capillarisin"]},
  [("간세포 보호", "capillarisin"), ("이담작용", "scoparone·capillarisin")],
  "소염성 이뇨·이담약 — 황달, 간염, 담낭염", "",
  "관련: 한인진(더위지기 A. iwayomogi, 인진호 대용), 애엽(황해쑥·쑥 잎, 지혈·소염, eupatilin), 청호(개똥쑥 A. annua, artemisinin — 항말라리아 G)")
c("현초", "Geranii Herba", "전초", [("이질풀", "Geranium thunbergii")], "꽃 피기 전·필 때의 지상부", ("쥐손이풀과", "Geraniaceae"), "tannin",
  {"tannin": ["geraniin", "corilagin", "ellagitannin"], "flavonoid": ["quercetin", "kaempferitrin"]},
  [("정장·지사", "geraniin"), ("살균", "")],
  "건위·정장약 — 대장염 등의 설사, 수렴", "물로 끓인 여액 + FeCl3 → 흑청색(tannin)")
c("히페리시초", "Hyperici Herba", "전초", [("서양고추나물", "Hypericum perforatum")], "전초", ("물레나물과", "Hypericaceae"), "naphthodianthrone",
  {"naphthodianthrone(색소)": ["hypericin", "pseudohypericin"], "acylphloroglucinol": ["hyperforin"], "flavonoid": ["hyperoside", "rutin"]},
  [("항우울 작용", "hyperforin"), ("광감작 작용", "hypericin"), ("상처 치유·방부", "")],
  "항우울제, 국소 화상·피부소양증", "", "hypericin = 강한 홍색 형광. 햇볕 노출 전 복용 피함(St. John's wort)")
# ── 엽류 ──
c("다엽", "Theae Folium", "엽", [("차나무", "Camellia sinensis")], "잎", ("차나무과", "Theaceae"), "catechin·purine alkaloid",
  {"catechin": ["(+)-catechin", "(-)-epicatechin", "(-)-epigallocatechin gallate(EGCG)", "theaflavin"], "purine alkaloid": ["caffeine", "theophylline"]},
  [("신경 흥분·강심·이뇨", "caffeine"), ("지사", "tannin"), ("항산화·항암", "catechin")],
  "caffeine 제조원료, 기호음료, 소화불량·이질", "", "엽육에 수산칼슘 집정")
c("디기탈리스엽", "Digitalis Folium", "엽", [("디기탈리스", "Digitalis purpurea"), ("털디기탈리스", "Digitalis lanata")], "잎(60℃ 이하에서 말리고 잎자루·주맥 제거)", ("현삼과", "Scrophulariaceae"), "강심배당체(cardenolide)",
  {"강심배당체": ["digitoxin", "gitoxin", "lanatoside A~C", "digoxin"], "기타": ["digitonin(saponin)", "phenylethanoid glycoside"]},
  [("강심 — Na⁺,K⁺-ATPase 억제 → Ca²⁺ 유입 → 수축력 증가", "강심배당체"), ("이뇨", "")],
  "강심이뇨약 — 울혈성 심부전", "Keller-Kiliani 반응: 접계면 적갈색 띠, 윗층 녹색(2,6-dideoxy sugar = digitoxose)",
  "digoxin은 털디기탈리스(D. lanata)에서(G). 관련 강심배당체 생약: 복수초(cymarin), 영란(convallatoxin), 해총(scillaren A)", src="Y+G")
c("센나엽", "Sennae Folium", "엽", [("협엽번사", "Cassia angustifolia"), ("첨엽번사", "Cassia acutifolia")], "작은 잎", ("콩과", "Leguminosae"), "dianthrone glycoside",
  {"dianthrone glycoside": ["sennoside A~B", "sennoside C~G"], "anthraquinone": ["rhein", "aloe-emodin", "chrysophanol"]},
  [("사하 — rhein anthrone 배당체", "sennoside A·B"), ("소량 고미건위, 적량(3–6 g/일) 완하", "")],
  "완하제(sennoside + alginic acid 배합 제품)")
c("야보란디엽", "Jaborandi Folium", "엽", [("야보란디", "Pilocarpus jaborandi"), ("야보란디", "Pilocarpus pennatifolius")], "작은 잎", ("운향과", "Rutaceae"), "imidazole alkaloid",
  {"imidazole alkaloid": ["pilocarpine", "isopilocarpine", "pilocarpidine"]},
  [("부교감신경 말초 자극 → 땀·침·눈물 분비 항진, 동공 축소", "pilocarpine")],
  "녹내장 점안액(timolol 복합), 방사선 치료 후 구강건조증, pilocarpine HCl 원료")
c("우바우르시", "Uvae Ursi Folium", "엽", [("우바우르시", "Arctostaphylos uva-ursi")], "잎(개화기 4–6월 수집)", ("진달래과", "Ericaceae"), "phenolic glycoside",
  {"phenolic": ["arbutin", "methylarbutin", "hydroquinone", "gallic acid"], "flavonoid": ["quercetin", "hyperoside"]},
  [("요로 방부 — arbutin → hydroquinone(요가 알칼리성일 때 효과)", "arbutin·hydroquinone"), ("이뇨", "hydroquinone"), ("멜라닌 합성 저해", "")],
  "요로방부제, 잔뇨감·배뇨 불쾌감, 유동엑스 원료")
c("은행엽", "Ginkgo Folium", "엽", [("은행나무", "Ginkgo biloba")], "잎", ("은행나무과", "Ginkgoaceae"), "biflavonoid·diterpene lactone",
  {"biflavonoid": ["amentoflavone", "ginkgetin", "bilobetin"], "flavonoid": ["quercetin", "kaempferol", "isorhamnetin"], "diterpenoid(terpene lactone)": ["ginkgolide A·B·C"]},
  [("혈액순환 개선, 관상동맥 확장", ""), ("뇌세포 보호·항산화", "")],
  "진해, 거담, 활혈약 — 고지혈증, 협심증, 말초순환", "Mg-HCl 시액에 홍색(flavonoid)", "ginkgolide B = PAF 길항(G)")
c("코카엽", "Cocae Folium", "엽", [("코카", "Erythroxylon coca")], "잎", ("코카과", "Erythroxylaceae"), "tropane alkaloid",
  {"tropane alkaloid": ["(-)-cocaine", "cinnamoylcocaine", "truxilline", "tropacocaine", "benzoylecgonine"], "pyrrolidine alkaloid": ["hygrine", "cuscohygrine"]},
  [("국소·표면 마취", "cocaine"), ("강한 중추 흥분 → 정신적 의존(cocainism)", "cocaine")],
  "국소마취, 진통, 동공 확대 — 마약으로 취급")
# ── 피류 ──
c("계피", "Cinnamomi Cortex", "피", [("육계", "Cinnamomum cassia")], "줄기껍질(그대로 또는 주피를 약간 제거)", ("녹나무과", "Lauraceae"), "phenylpropanoid(정유)",
  {"정유": ["cinnamaldehyde", "cinnamyl acetate", "cinnamic acid"], "diterpenoid": ["cinnzeylanine", "cinncassiol"], "tannin": ["procyanidin B2", "cinnamtannin"]},
  [("혈액순환 개선, 항암", "cinnamaldehyde"), ("건위", "물추출물·정유")],
  "방향성 건위약, 감기약, 진통·진경약", "", "육계라고도 함. 계지 = 같은 식물의 어린 가지(G)")
c("두충", "Eucommiae Cortex", "피", [("두충", "Eucommia ulmoides")], "줄기껍질(주피 제거)", ("두충과", "Eucommiaceae"), "lignan",
  {"lignan": ["pinoresinol diglucoside", "pinoresinol", "olivil"], "iridoid": ["aucubin", "harpagide acetate"], "cyclopentenoid": ["eucommiol"]},
  [("혈압강하", "pinoresinol diglucoside"), ("진정·진통, 골다공증 치료", "")],
  "강장·강정·진통약 — 허리·무릎 동통, 고혈압, 유산 방지", "", "꺾으면 끈기 있는 흰 수지 실(gutta-percha)")
c("상백피", "Mori Radicis Cortex", "피", [("뽕나무", "Morus alba")], "뿌리껍질(주피 제거)", ("뽕나무과", "Moraceae"), "prenylflavonoid·benzofuran",
  {"prenylflavonoid": ["kuwanon G", "kuwanon H", "morusin", "mulberrin"], "benzofuran": ["mulberrofuran", "albanol"], "glycoprotein": ["moran A"], "amino sugar": ["1-deoxynojirimycin"]},
  [("이뇨·혈압강하", "kuwanon G·H, mulberrofuran C"), ("혈당강하", "moran A·1-deoxynojirimycin"), ("미백", "oxyresveratrol")],
  "혈압강하, 소염성 이뇨, 해열, 진해약", "Liebermann-Burchard 반응", "같은 식물: 상엽(잎), 상지(가지), 상심자(열매)(G)")
c("오가피", "Acanthopanacis Cortex", "피", [("오갈피나무", "Acanthopanax sessiliflorum")], "뿌리껍질 및 줄기껍질", ("두릅나무과", "Araliaceae"), "lignan·phenylpropanoid",
  {"lignan": ["syringaresinol", "eleutheroside E", "sesamin"], "triterpenoid saponin": ["eleutheroside I·K·L·M"], "phenylpropanoid": ["syringin(=eleutheroside B)", "coniferin"], "coumarin": ["isofraxidin glucoside(eleutheroside B1)"]},
  [("강장 — 인삼과 더불어 대표 강장약", ""), ("강심, 간세포 보호", "")],
  "강장, 이수, 거습, 진통약", "", "가시오가피 = Acanthopanax senticosus(=Eleutherococcus senticosus) 뿌리·뿌리줄기")
c("요힘베피", "Yohimbae Cortex", "피", [("요힘바나무", "Pausinystalia yohimbe")], "줄기껍질", ("꼭두서니과", "Rubiaceae"), "indole alkaloid",
  {"indole alkaloid": ["yohimbine", "pseudoyohimbine", "ajmalicine"]},
  [("선택적 시냅스전 α2 수용체 길항 → 말초혈관(요도해면체) 확장, 최음", "yohimbine")],
  "yohimbine HCl 원료 — 발기부전(당뇨 환자), 기립성 저혈압")
c("주목", "Taxi Cortex", "피", [("주목", "Taxus cuspidata"), ("태평양주목", "Taxus brevifolia")], "주피(서양: 줄기껍질)", ("주목과", "Taxaceae"), "diterpene alkaloid(taxane)",
  {"taxane": ["paclitaxel(taxol)", "cephalomannine", "baccatin"], "반합성품": ["docetaxel(taxotere)"]},
  [("항암 — microtubule 안정화(G)", "paclitaxel")],
  "난소암·유방암·폐암(paclitaxel, docetaxel), 이뇨·통경")
c("키나피", "Cinchonae Cortex", "피", [("키나나무", "Cinchona succirubra"), ("키나나무", "Cinchona ledgeriana")], "줄기껍질", ("꼭두서니과", "Rubiaceae"), "quinoline alkaloid",
  {"quinoline alkaloid": ["quinine", "quinidine", "cinchonine", "cinchonidine"], "기타": ["cinchona tannin", "cinchona red", "quinovin"]},
  [("말라리아 원충(schizont) 억제", "quinine"), ("부정맥 치료", "quinidine"), ("고미건위·해열", "quinine")],
  "말라리아 치료제(염산·황산퀴닌) 원료, 고미건위약",
  "Grahe 반응(가열 → 자적색 증기·적색 tar, cinchona tannin) · Thalleioquin 반응(브롬수+암모니아 → 녹색, quinine) · 알코올 추출액 청색 형광")
c("황백", "Phellodendri Cortex", "피", [("황벽나무", "Phellodendron amurense"), ("황피수", "Phellodendron chinense")], "줄기껍질(주피 제거)", ("운향과", "Rutaceae"), "protoberberine alkaloid",
  {"protoberberine alkaloid": ["berberine", "palmatine", "jatrorrhizine"], "aporphine alkaloid": ["magnoflorine"], "limonoid": ["obacunone", "limonin"]},
  [("항균·소염", "berberine")],
  "고미건위, 정장, 소염성 수렴약 — 위장염, 설사, 황달, 타박상 외용, berberine 원료", "", "성분은 요약집 글자 누락 → 교재·일반 지식(G)", src="T+G")
c("후박", "Magnoliae Cortex", "피", [("일본목련", "Magnolia obovata"), ("후박", "Magnolia officinalis")], "줄기껍질", ("목련과", "Magnoliaceae"), "neolignan",
  {"neolignan": ["magnolol", "honokiol", "obovatol"], "sesquiterpenoid 정유": ["β-eudesmol"], "isoquinoline alkaloid": ["magnocurarine", "magnoflorine"]},
  [("건위", "magnolol"), ("진정·진경·진통, 항균", "")],
  "건위소화약, 진해거담약", "Dragendorff 시액 → 황색(alkaloid)")
# ── 화류 ──
c("괴화", "Sophorae Flos", "화", [("회화나무", "Sophora japonica")], "꽃봉오리와 꽃", ("콩과", "Leguminosae"), "flavonoid",
  {"flavonoid": ["rutin", "quercetin", "isorhamnetin"], "isoflavonoid": ["sophoricoside", "biochanin A"], "triterpenoid": ["betulin", "sophoradiol"]},
  [("모세혈관 강화·지혈", "rutin"), ("항알러지", "rutin·quercetin")],
  "혈관보강약, 모세혈관성 지혈약 — 고혈압, 뇌일혈, 출혈", "Mg-HCl 시액에 적색(flavonoid), TLC로 rutin 확인")
c("사프란", "Croci Stigma", "화", [("사프란", "Crocus sativus")], "암술머리(주두)", ("붓꽃과", "Iridaceae"), "carotenoid",
  {"carotenoid(홍색 색소)": ["crocin", "crocetin"], "고미성분": ["picrocrocin"], "정유": ["safranal"]},
  [("통경·진통", ""), ("뇌세포 보호", "")],
  "진정, 진통, 통경약, 식품·화장품 착색료", "황산 → 어두운 청색→자색→적갈색(crocin·crocetin)")
c("시나화", "Cinae Flos", "화", [("시나", "Artemisia cina")], "완전히 피기 전의 소화두", ("국화과", "Compositae"), "sesquiterpene lactone",
  {"sesquiterpene lactone": ["santonin", "artemisin"], "정유": ["cineol", "limonene"]},
  [("구충 — 회충 머리 부분 신경중추 마비", "santonin")],
  "회충·요충 구제약, santonin 원료", "NaOMe/MeOH 시약 → 홍색(santonin)")
c("신이", "Magnoliae Flos", "화", [("망춘화", "Magnolia biondii"), ("백목련", "Magnolia denudata"), ("목련", "Magnolia kobus")], "꽃봉오리", ("목련과", "Magnoliaceae"), "lignan",
  {"lignan": ["magnosalin", "magnolin", "magnone A·B"], "정유": ["pinene", "methyl chavicol", "eugenol"], "alkaloid": ["magnocurarine", "coclaurine"]},
  [("항알러지 — 비만세포 히스타민 분비 억제", "lignan"), ("혈관 평활근 이완, 혈소판 응집 억제", "")],
  "진정·진통약 — 두통, 축농증, 비염, 코막힘", "Mayer 시액에 침전(alkaloid)")
c("정향", "Syzygii Flos", "화", [("정향나무", "Syzygium aromaticum")], "꽃봉오리", ("정향나무과", "Myrtaceae"), "phenylpropanoid(정유)",
  {"phenylpropanoid": ["eugenol", "acetyleugenol", "chavicol"], "sesquiterpenoid": ["caryophyllene"], "tannin": ["eugeniin"], "alkaloid": ["higenamine"]},
  [("건위 — pepsin 분비 증가, H. pylori 억제", ""), ("항세균·항진균·항바이러스", ""), ("강력한 혈소판 응집 저해", "")],
  "방향성 건위약, 치과용 국소마취(진통), 구강청정제·치약",
  "FeCl3 → 녹색(phenol) · KOH → eugenol-K염 침전 · Ca(OH)2 → 흰 솜털 침전(Ca-eugenolate, dental cement)")
c("제충국", "Pyrethri Flos", "화", [("제충국", "Chrysanthemum cinerariaefolium")], "개화기의 두상화", ("국화과", "Compositae"), "pyrethrinoid",
  {"pyrethrinoid(살충성분)": ["pyrethrin I·II", "cinerin I·II", "jasmolin I·II"]},
  [("곤충에 접촉독(온혈동물엔 해 없음), ester 결합 분해되면 살충효과 소실", "pyrethrinoid")],
  "살충제 — 농업용(pyrethrin 1.5–3.0%), 모기향(0.55%↑)")
c("카모밀라", "Chamomillae Flos", "화", [("카밀레", "Matricaria chamomilla")], "활짝 핀 두상화", ("국화과", "Compositae"), "sesquiterpenoid(정유)",
  {"정유": ["(-)-α-bisabolol", "chamazulene", "matricarine"], "coumarin": ["herniarin", "umbelliferone"], "flavonoid": ["apigenin"]},
  [("항염증", "chamazulene·α-bisabolol"), ("진경", "apigenin·α-bisabolol"), ("항궤양", "α-bisabolol")],
  "완화한 진정제, 항염증제(구강염·인후염·결막염), 욕탕료", "", "로마카모밀라(Anthemidis Flos) = Anthemis nobilis 두상화")
c("하고초", "Prunellae Spica", "화", [("꿀풀", "Prunella vulgaris var. lilacina")], "꽃대(꽃이삭, 화수)", ("꿀풀과", "Labiatae"), "triterpenoid",
  {"triterpenoid": ["ursolic acid", "oleanolic acid"], "기타": ["rutin", "rosmarinic acid", "caffeic acid"]},
  [("이뇨·혈압강하", ""), ("항바이러스(HIV-1·HSV)", "")],
  "눈 충혈, 어지럼증, 두통, 갑상선염, 결핵성 경부림프선염", "Liebermann-Burchard 반응 양성(triterpenoid)")
c("홍화", "Carthami Flos", "화", [("잇꽃", "Carthamus tinctorius")], "관상화", ("국화과", "Compositae"), "chalcone",
  {"chalcone(색소)": ["carthamin(홍색)", "safflor yellow A·B(황색)"], "flavonoid": ["carthamidin"], "serotonin 유도체": ["N-(p-coumaroyl)serotonin"]},
  [("자궁 수축", ""), ("혈관 확장·혈압강하, 항혈전", ""), ("골다공증 예방(홍화씨)", "")],
  "통경·정혈약 — 부인병, 냉증, 갱년기, 입술연지·식용 색소")
# ── 목류 ──
c("고목", "Picrasmae Lignum", "목", [("소태나무", "Picrasma quassioides")], "심재", ("소태나무과", "Simaroubaceae"), "quassinoid",
  {"quassinoid(고미)": ["nigakilactone", "picrasin", "kusulactone"], "carboline alkaloid": ["picrasidine"]},
  [("건위·항균·항염", "")], "고미건위약, 살충약")
c("목통", "Akebiae Caulis", "목", [("으름덩굴", "Akebia quinata")], "줄기(주피 제거)", ("으름덩굴과", "Lardizabalaceae"), "triterpenoid saponin",
  {"triterpenoid saponin": ["akeboside", "quinatoside A~D"], "triterpenoid": ["norarjunolic acid"]},
  [("이뇨", ""), ("진정·해열·진통", "")],
  "소염성 이뇨(소변불리), 류마티스 관절염, 월경불통, 통유", "물과 끓여 흔들면 지속성 미세 거품(saponin)")

GROUPS = ["과실", "전초", "엽", "피", "화", "목"]
GNAME = {"과실": "과실류", "전초": "전초류", "엽": "엽류", "피": "피류", "화": "화류", "목": "목류"}
