# 생약학Ⅱ 중간 범위(과실·전초·엽·피·화·목류) 생약 카드.
# 출처: 생약학·한약제제학 요약집 77–113쪽(Y) + 교재 생약학 개정2판 각론(T). G = 일반 지식(요약집 글자가 깨졌거나 빠진 곳), 해설에 ⓘ 표시.
# 필드: latin, grp(부), plants[(한글, 학명)], part(약용부위), fam(한글, Latin), cls(주성분 계열), comps{계열: [성분…]},
#       ph[(약리 문장, 관련 성분 또는 "")], use(응용), test(확인시험), note, src
C = {}


def c(name, latin, grp, plants, part, fam, cls, comps, ph=(), use="", test="", note="", src="Y", kind="식물", extra=False, sl=""):
    C[name] = dict(sl=sl, latin=latin, grp=grp, plants=plants, part=part, fam=fam, cls=cls, comps=comps,
                   ph=list(ph), use=use, test=test, note=note, src=src, kind=kind, extra=extra)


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

# ════════ 생약학Ⅱ 기말 범위 ════════
# 출처: 요약집 114–124쪽(Y: 수지·엑스·유액류, 은화식물류, 동물류, 유지류) + 교재 각론 14–16장(T: 식물정유류·탄수화물류·광물류, 책 779–800쪽).
# kind: 식물 / 균 / 동물 / 광물. 광물은 plants·part·fam 없이 cls = 주성분(화학식).
# ── 수지·엑스·유액류 ──
c("알로에", "Aloe", "수지", [("알로에(케이프알로에)", "Aloe ferox"), ("알로에베라", "Aloe barbadensis")], "잎의 액즙을 건조한 것", ("백합과", "Liliaceae"), "anthrone C-glycoside",
  {"anthrone C-glycoside": ["barbaloin(aloin A)", "isobarbaloin(aloin B)", "aloinoside A·B", "homonataloin"], "anthraquinone": ["aloe-emodin", "nataloe-emodin", "chrysophanol"], "chromone": ["aloesone", "aloeresin A~D"]},
  [("건위·사하작용", "barbaloin"), ("상처치유작용", "polyuronide 등 다당류")],
  "완하약, 강장약", "물추출액 + 붕사 가열 → 물에 떨어뜨리면 녹색 형광(Schoutelen 반응)", "노회라고도 함. 잎에서 얻은 액즙을 말린 것")
c("오배자", "Galla Rhois", "수지", [("붉나무", "Rhus javanica"), ("청부양", "Rhus potaninii")], "잎에 진딧물(오배자면충)이 기생하여 만든 벌레집", ("옻나무과", "Anacardiaceae"), "gallotannin",
  {"gallotannin": ["penta-m-digalloyl glucose", "pentagalloyl glucose", "gallic acid"]},
  [("수렴·지사작용", "gallotannin"), ("항세균·지혈작용", "")],
  "수렴지사약, 진해, 지혈, 지한약", "FeCl₃ 시액에 남색(tannin)", "관련생약 몰식자(Galla Halepensis). 기생 곤충은 오배자면충(면충과 Pemphigidae)")
c("큐라레", "Curare", "수지", [("큐라레", "Chondrodendron tomentosum")], "수피에서 얻은 수성 엑스", ("방기과", "Menispermaceae"), "bisbenzylisoquinoline alkaloid",
  {"bisbenzyltetrahydroisoquinoline alkaloid": ["(+)-tubocurarine"]},
  [("말초성 골격근 이완작용", "tubocurarine")],
  "말초성 근이완약")
c("아편가루", "Pulvis Opii", "수지", [("양귀비(앵속)", "Papaver somniferum")], "미숙 과실 과피에 상처를 내 얻은 유액이 굳은 아편을 균일한 가루로 한 것", ("양귀비과", "Papaveraceae"), "morphinane alkaloid",
  {"phenanthrene(morphinane) alkaloid": ["morphine", "codeine", "thebaine"], "isoquinoline alkaloid": ["papaverine", "narcotine(noscapine)"], "기타": ["meconic acid"]},
  [("진통작용", "morphine"), ("진경작용", "papaverine"), ("진해작용", "codeine·noscapine")],
  "진통, 진정, 진경, 지사, 진해약", "Marquis 시액(formalin-황산)에 적자색 → 자색(morphine·codeine)",
  "morphine 중독 3대 특징 = 혼수, 동공축소, 호흡억제")
# ── 은화식물류(균류) ──
c("동충하초", "Cordyceps", "은화", [("동충하초균", "Cordyceps sinensis"), ("박쥐나방 유충(숙주)", "Hepialus armoricanus")], "박쥐나방 유충에 기생해 자란 자실체와 유충의 몸체", ("맥각균과", "Hypocreaceae"), "nucleoside",
  {"nucleic acid 유도체": ["adenine", "adenosine", "cordycepin"], "기타": ["steroid", "다당류"]},
  [("강장·면역조절·항암 작용", ""), ("혈중 콜레스테롤 저하·혈압강하·혈관확장", ""), ("혈당강하·세포보호 작용", "")],
  "강장, 진정, 진해약", "", "균(맥각균과)이 박쥐나방과(Hepialidae) 유충에 기생한 것", src="Y+G", kind="균")
c("맥각", "Ergota", "은화", [("맥각균", "Claviceps purpurea"), ("호밀(숙주)", "Secale cereale")], "호밀 등 벼과 식물의 씨방에 맥각균이 기생해 생긴 균핵(sclerotium)", ("맥각균과", "Hypocreaceae"), "ergot alkaloid(indole)",
  {"수용성 amide alkaloid": ["ergometrine(ergonovine)", "lysergic acid amide(ergine)"], "비수용성 peptide alkaloid": ["ergotamine", "ergotoxine"], "기타": ["d-lysergic acid"]},
  [("자궁수축작용", "ergometrine"), ("말초혈관 평활근 수축(편두통 치료)", "ergotamine")],
  "산과에서 진통 촉진, 자궁출혈 지혈", "", "LSD(lysergic acid diethylamide)는 합성 향정신성의약품. 라틴명 Secale Cornutum이라고도 함", src="Y+G", kind="균")
c("복령", "Poria Sclerotium", "은화", [("복령균", "Poria cocos")], "소나무 뿌리에 기생한 균의 균핵", ("구멍장이버섯과", "Polyporaceae"), "lanostane triterpenoid",
  {"다당체": ["pachyman"], "lanostane triterpenoid": ["pachymic acid", "eburicoic acid"]},
  [("물추출물의 이뇨작용", ""), ("자양강장·진정·항염·항암 작용", "")],
  "건위, 이뇨, 진정약", "요오드 시액에 진한 적갈색(pachyman)", "관련생약 저령(Polyporus Sclerotium) = 저령(Polyporus umbellatus)의 균핵", src="Y+G", kind="균")
c("영지", "Ganoderma", "은화", [("영지", "Ganoderma lucidum")], "자실체(버섯 전체)", ("구멍장이버섯과", "Polyporaceae"), "lanostane triterpenoid",
  {"triterpene": ["ganoderic acid", "lucidenic acid"], "steroid": ["ergosterol"], "polysaccharide": ["GL-1(항종양)", "ganoderan B·C(혈당강하)"]},
  [("다당류 GL-1에 의한 항종양 작용", ""), ("혈당강하 작용", "ganoderan B·C"), ("혈소판 응집억제·강심 효과", "")],
  "강장·진정약 — 불면, 신경쇠약, 노인성 기관지염 기침 등 만성질환", "Liebermann-Burchard 반응", kind="균")
# ── 동물류 ──
c("간유", "Oleum Jecoris", "동물", [("대구", "Gadus macrocephalus"), ("명태", "Theragra chalcogramma")], "신선한 간장(또는 유문수)에서 얻은 지방유", ("대구어과", "Gadidae"), "지용성 vitamin",
  {"vitamin": ["retinol(vitamin A)", "cholecalciferol(vitamin D₃)"]},
  [("구루병·각막연화증·야맹증 치료", "vitamin A·D")],
  "vitamin A·D 결핍증 예방·치료, 자양제", "Carr-Price 반응: SbCl₃ 시액에 곧 청색, 빠르게 퇴색(vitamin A)", kind="동물")
c("녹용", "Cervi Parvum Cornu", "동물", [("매화록", "Cervus nippon"), ("마록", "Cervus elaphus")], "숫사슴의 골질화되지 않은(또는 약간 골질화된) 어린 뿔", ("사슴과", "Cervidae"), "인지질·무기염",
  {"인지질": ["lysophosphatidylcholine(LPC)"], "무기염": ["인산칼슘", "탄산칼슘"], "단백질": ["collagen"]},
  [("발육촉진·강장·조혈·강심 작용", "")],
  "강장, 보혈, 강정, 강심 흥분약 — 쇠약, 무기력, 저혈압, 갱년기 장애", "", "대록(Cervus canadensis)의 어린 뿔도 씀", kind="동물")
c("사향", "Moschus", "동물", [("사향노루", "Moschus moschiferus"), ("난쟁이사향노루", "Moschus berezovskii")], "수컷 사향선 분비물을 말린 것", ("사향노루과", "Moschidae"), "macrocyclic ketone",
  {"향기 성분": ["muscone", "normuscone", "muscopyridine"]},
  [("호흡중추와 심장 흥분", ""), ("자궁의 자발 운동성 증가", ""), ("남성호르몬 유사 작용", "")],
  "흥분, 강심, 강장, 진정, 진경, 배농, 해독약", "", "내용물만 꺼내 말린 것 = 가루사향, 주머니째 말린 것 = 주머니사향. muscone = 3-methylcyclopentadecanone", kind="동물")
c("섬수", "Bufonis Venenum", "동물", [("두꺼비", "Bufo bufo gargarizans"), ("흑광섬서", "Bufo melanostictus")], "독선의 분비물을 모은 것", ("두꺼비과", "Bufonidae"), "bufadienolide",
  {"bufadienolide 강심 steroid": ["bufalin", "bufotalin", "bufotoxin"], "cardenolide": ["digitoxigenin"], "indole alkaloid": ["bufotenine"], "기타": ["suberic acid"]},
  [("Na⁺,K⁺-ATPase 억제 강심작용 — digitalis보다 속효성, 축적 적음", "bufadienolide"), ("국소마취작용(cocaine보다 100배 이상 강함)", "bufalin"), ("환각작용", "bufotenine"), ("이뇨작용", "suberic acid")],
  "강심·이뇨약(digitalis 배당체 휴약기에 투여), 진통·지혈약", "steroid 정색반응(Salkowski, Liebermann-Burchard)", kind="동물")
c("우황", "Bezoar Bovis", "동물", [("소", "Bos taurus var. domesticus")], "담낭 속에 생긴 결석", ("소과", "Bovidae"), "담즙 성분(담즙색소 bilirubin)",
  {"담즙색소": ["bilirubin", "biliverdin"], "담즙산": ["cholic acid", "deoxycholic acid", "chenodeoxycholic acid"]},
  [("진경·진정 작용", ""), ("조혈작용", ""), ("혈압강하·담즙분비 촉진·해열", "")],
  "강심, 진정, 진경, 해열, 해독약", "", "담즙색소 bilirubin을 주성분으로 하는 결석(웅담은 말린 담즙)", kind="동물")
c("웅담", "Fel Ursi", "동물", [("불곰", "Ursus arctos")], "담즙(담낭)을 말린 것", ("곰과", "Ursidae"), "담즙 성분(담즙산 UDCA)",
  {"담즙산": ["tauro-ursodeoxycholic acid", "chenodeoxycholic acid", "cholic acid"], "기타": ["cholesterol", "bilirubin", "taurine"]},
  [("이담작용(deoxycholate > ursodeoxycholate > chenodeoxycholate)", ""), ("진경·진정 작용", "tauro-ursodeoxycholic acid")],
  "고미건위, 진통, 진경, 이담, 소염, 해열약 — 위통, 설사, 황달", "", "곰 담즙의 특징 성분 = tauro-ursodeoxycholic acid", kind="동물")
# ── 유지류 ──
c("면실유", "Oleum Gossypii", "유지", [("흰꽃목화", "Gossypium herbaceum"), ("분홍꽃목화", "Gossypium barbadense")], "목화 씨를 압착한 지방유", ("아욱과", "Malvaceae"), "sesquiterpene dimer",
  {"sesquiterpene dimer": ["gossypol", "6-methoxygossypol", "6,6'-dimethoxygossypol"], "지방산": ["sterculic acid"]},
  [("피임·항바이러스·항암 작용", "gossypol")],
  "비누 경화유, 도료, 식용", "Halphen 반응: amyl alcohol + 유황 CS₂ 용액, 수욕 가열 → 홍색(sterculic acid)")
c("참기름", "Oleum Sesami", "유지", [("참깨", "Sesamum indicum")], "참깨 씨에서 얻은 지방유", ("참깨과", "Pedaliaceae"), "lignan",
  {"지방산": ["oleic acid", "linoleic acid"], "lignan": ["sesamin", "sesamolin"]},
  [("지방 과산화 억제(항산화)", "sesamolin·sesamol·sesamolinol")],
  "연고·경고·리니멘트제 기제, 주사용 용제, 식용", "Baudouin 반응: 백당 + 염산 → 산층 담홍~적색(sesamol + sucrose)")
# ── 식물정유류(교재 14장) ──
c("계피유", "Oleum Cinnamomi", "정유", [("계피나무", "Cinnamomum cassia"), ("실론계피나무", "Cinnamomum zeylanicum")], "잎·작은 가지 등을 수증기 증류한 정유", ("녹나무과", "Lauraceae"), "phenylpropanoid(aldehyde)",
  {"aldehyde": ["cinnamaldehyde(약 85%)"], "기타": ["cinnamic alcohol"]},
  [], "교미교취제, 방향성 건위약", "질산을 넣고 흔들면 흰색~담황색 결정(cinnamaldehyde)", "정량할 때 총 aldehyde 60% 이상. 로진 혼입은 초산납 EtOH 용액으로 시험", src="T")
c("동록유", "Oleum Gaultheriae", "정유", [("동록(윈터그린)", "Gaultheria procumbens")], "신선한 잎을 수증기 증류한 정유", ("진달래과", "Ericaceae"), "salicylate ester",
  {"ester": ["methyl salicylate(약 90%)"], "배당체(잎)": ["gaultherin"]},
  [("국소를 자극해 혈류 개선 — 반사자극으로 진통", "methyl salicylate")],
  "진통·해열·소염 외용도포제, 과자·치약 향료", "FeCl₃ 시액에 자색(phenol 수산기)", "외용에만 쓰며 피부로 잘 흡수(15분 뒤 소변에서 검출). 비중 1.18로 물보다 무거움", src="T")
c("박하유", "Oleum Menthae Japonicae", "정유", [("박하", "Mentha arvensis var. piperascens")], "지상부를 수증기 증류한 기름을 냉각해 고형분을 제거한 정유", ("꿀풀과", "Labiatae"), "monoterpene alcohol",
  {"monoterpene alcohol": ["menthol(총 50% 이상)"]},
  [], "방향성 건위약, 국소자극약 원료 — 복부팽만, 근육통·신경통 외용", "", "어린아이 얼굴, 특히 코 주위에 쓰면 안 됨. 녹박하유(spearmint oil)는 (−)-carvone이 주성분이고 menthol이 없음", src="T")
c("오렌지유", "Oleum Aurantii", "정유", [("오렌지(Citrus 속)", "Citrus sinensis")], "열매껍질을 냉압해 얻은 정유", ("운향과", "Rutaceae"), "monoterpene hydrocarbon",
  {"monoterpene": ["(+)-limonene(약 90%)", "n-decylaldehyde", "citral"], "furanocoumarin(압착유)": ["auraptene"]},
  [("유방암세포 증식 억제", "(+)-limonene")],
  "교미·부향료, 청량음료·화장품", "", "압착법 = Citrus 과피처럼 정유가 많고 원료가 싼 경우, 향기가 가장 신선함", src="T")
c("유칼리유", "Oleum Eucalypti", "정유", [("유칼리나무", "Eucalyptus globulus")], "잎을 수증기 증류한 정유", ("정향나무과", "Myrtaceae"), "monoterpene ether(oxide)",
  {"monoterpene oxide": ["cineole(eucalyptol, 70~85%)"], "기타": ["p-cymene", "phellandrene"]},
  [("거담작용 — 가래 배출, 기관지 분비물 분해", "cineole"), ("방부·살충 작용", "")],
  "소염·방부·거담·함수제(가글), 감기시럽·흡입제", "인산과 흔들면 30분 안에 굳어짐(cineole phosphate 백색 결정)", "신생아·유아의 얼굴, 특히 코에 쓰지 않음. 10~30 mL 복용은 치명적", src="T")
c("장뇌", "Camphora", "정유", [("녹나무", "Cinnamomum camphora")], "목부·가지를 수증기 증류한 장뇌유를 냉각해 석출한 결정", ("녹나무과", "Lauraceae"), "monoterpene ketone",
  {"monoterpene ketone": ["d-camphor"], "장뇌유 성분": ["safrole", "cadinene"]},
  [("국소자극·방부 작용", "camphor"), ("연수의 호흡중추·혈관운동중추 흥분", "camphor")],
  "외용 연고(신경통·타박상), 호흡·혈관중추 흥분 주사", "", "강심흥분제로는 부작용이 적은 부분산화물 trans-π-oxocamphor·π-oxocamphor를 씀. 실온에서 천천히 휘산", src="T")
c("정향유", "Oleum Syzygii", "정유", [("정향나무", "Syzygium aromaticum")], "꽃봉오리 또는 잎을 수증기 증류한 정유", ("정향나무과", "Myrtaceae"), "phenylpropanoid(phenol)",
  {"phenylpropanoid": ["eugenol"]},
  [], "방부·국소마취약(치과용), vanillin 제조 원료", "Ca(OH)₂ 시액과 흔들면 솜 모양 침전(백색~담황색)", "물보다 무거운(비중 1 이상) 정유. 성분은 교재가 정향 항목 참조로만 적음 → eugenol(G)", src="T+G")
c("테레빈유", "Oleum Terebinthinae", "정유", [("소나무(Pinus 속)", "Pinus palustris")], "생송지(balsam)를 수증기 증류한 정유", ("소나무과", "Pinaceae"), "monoterpene hydrocarbon(pinene)",
  {"monoterpene": ["(−)-α-pinene", "(−)-β-pinene", "dipentene"]},
  [("피부에 바르면 충혈·발적(피부자극)", "")],
  "피부자극약·인적약 — 류머티스, 신경통 외용, paint 용제", "", "넓은 부위에 바르지 않음(신장·중추신경 손상 우려)", src="T")
c("헤노포디유", "Oleum Chenopodii", "정유", [("헤노포디", "Chenopodium ambrosioides var. anthelminticum")], "열매가 달린 신선한 전초를 수증기 증류한 정유", ("명아주과", "Chenopodiaceae"), "monoterpene peroxide",
  {"monoterpene peroxide": ["ascaridol(40~70%)"], "기타": ["p-cymene"]},
  [("회충 구제 — 충체에 강직성 경련을 일으켜 마비", "ascaridol")],
  "구충약(회충·구충·요충)", "구아약지 EtOH 액 + 황산철 → 수욕 가온 시 즉시 청자색(ascaridol)", "독성이 커서 정유보다 전초 달인 액(전제)이 더 안전", src="T")
# ── 탄수화물류(교재 15장) ──
c("아라비아고무", "Gummi Arabicum", "탄수", [("아라비아고무나무", "Acacia senegal")], "줄기·가지에서 얻은 분비물", ("콩과", "Leguminosae"), "고무질 다당류(arabic acid)",
  {"다당류": ["arabic acid(Ca·Mg·K 염)"], "효소": ["oxidase", "peroxidase"]},
  [("점막 염증 완화(위장 카타르)", "")],
  "유화제(간유유제), 환제 결합제", "TLC로 galactose·arabinose·rhamnose 확인. 순도: tannin 함유 고무는 FeCl₃에 어두운 색", "물에 투명하게 녹음, 전분 없음(트라가칸타와 구별)", src="T")
c("트라가칸타", "Tragacantha", "탄수", [("트라가칸타", "Astragalus gummifer")], "줄기에서 얻은 분비물(응결된 고무질)", ("콩과", "Leguminosae"), "고무질 다당류(bassorin·tragacanthin)",
  {"다당류": ["bassorin", "tragacanthin(tragacanthic acid)"]},
  [], "크림·리니멘트 부형제, 현탁화제, 정제·환제 결합제·붕해제", "요오드 시액으로 현미경 → 청색 전분립(아라비아고무엔 없음)",
  "bassorin(60~70%)은 물에 안 녹고 팽윤해 겔, tragacanthin(약 30%)은 물에 녹음. 물에 넣으면 약간 혼탁한 점조성 겔", src="T")
c("밀전분", "Amylum Tritici", "탄수", [("밀", "Triticum aestivum")], "씨에서 얻은 전분", ("벼과", "Gramineae"), "저장 다당류(전분)",
  {"전분": ["amylose(α1→4, 20~25%)", "amylopectin(α1→4·α1→6, 75~85%)"]},
  [], "부형제, 결합제, 붕해제, 살포제", "요오드 시액에 어두운 청자색", "현미경: 크기가 고르지 않은 구형·렌즈형 알갱이, 배꼽점(hilum)·층문이 뚜렷하지 않음", src="T")
c("옥수수전분", "Amylum Maydis", "탄수", [("옥수수", "Zea mays")], "씨에서 얻은 전분", ("벼과", "Gramineae"), "저장 다당류(전분)",
  {"전분": ["amylose", "amylopectin"]},
  [], "", "", "현미경: 대부분 단립(simple starch grain), 배꼽점은 중심성", src="T")
c("탈지면", "Gossypium Absorbens", "탄수", [("목화", "Gossypium herbaceum")], "씨의 털을 탈지·표백한 것", ("아욱과", "Malvaceae"), "cellulose",
  {"세포막 다당류": ["cellulose"]},
  [], "위생재료(의약외품)", "", "현미경: 편평하고 꼬인 속 빈 리본 모양. 암모니아동 시액(구리암모니아)에 녹음", src="T")
# ── 광물류(교재 16장) ──
c("명반", "Alumen", "광물", [], "", None, "황산알루미늄칼륨(KAl(SO₄)₂·12H₂O)",
  {"주성분": ["황산알루미늄칼륨수화물"]},
  [("수용액이 단백질을 응고시키는 수렴작용", "")],
  "수렴약(점막·피부 염증), 정수장 청징제", "", "백반이라고도 함. 명반석(alunite)을 구워 녹여 결정시킨 것. 결정수를 날린 것 = 고반(枯礬)", src="T", kind="광물")
c("석고", "Gypsum Fibrosum", "광물", [], "", None, "함수황산칼슘(CaSO₄·2H₂O)",
  {"주성분": ["함수황산칼슘"]},
  [("구갈 해소 — 목마른 동물의 음수량을 줄임", "")],
  "해열, 진정, 지갈 — 구갈, 천식(월비가출탕)", "", "섬유석고라고도 함. 소석고(Gypsum Exsiccatum)는 따로 있음", src="T", kind="광물")
c("주사", "Cinnabaris", "광물", [], "", None, "황화수은(HgS, 천연)",
  {"주성분": ["황화수은"]},
  [("대뇌 중추신경 흥분성 저하(진정)", "")],
  "진정·진통·해독약 — 정신불안증, 불면, 개선 외용", "HCl로 적셔 구리판에 문지르면 은백색 광택. 백금판 가열 → 남색 불꽃·아황산가스",
  "진사(辰砂) 광석. 곱게 갈아 수비한 뒤 자석으로 철분 제거. 과량·장기 복용 시 수은중독", src="T", kind="광물")
c("영사", "Vermilion", "광물", [], "", None, "황화수은(HgS, 합성)",
  {"주성분": ["적색 황화제이수은"]},
  [], "진정·진통·해독약(한방), 외용", "", "수은과 황으로 만든 합성품(인공 주사)", src="T", kind="광물")
c("천연규산알루미늄", "Aluminii Silicas Naturalis", "광물", [], "", None, "규산알루미늄(천연, 산성백토)",
  {"주성분": ["천연 규산알루미늄"]},
  [("위장관의 유해물질·수분·가스 흡착, 점막 보호피막 형성", "")],
  "흡착제(위장관)", "NaOH 용액과 가열하면 일부만 분해되고 대부분 안 녹음(합성품과 구별)", "산성백토에서 광물질을 골라 정제", src="T", kind="광물")
c("카올린", "Kaolinum", "광물", [], "", None, "규산알루미늄(함수, kaolinite)",
  {"주성분": ["함수규산알루미늄"]},
  [], "카올린파프(소염 외용), 설사 흡착제, 약품 부형제·화장품", "", "장석을 품은 암석이 풍화해 생김. 수비해 콜로이드카올린으로 씀", src="T", kind="광물")
c("활석", "Talcum", "광물", [], "", None, "함수규산마그네슘(3MgO·4SiO₂·H₂O)",
  {"주성분": ["함수규산마그네슘"]},
  [("상처 보호, 분비물 흡수로 딱지 생성 촉진", "")],
  "소염·이뇨·지갈약 — 구갈, 배뇨통, 급성방광염", "", "진주 같은 광택, 경도 1.0으로 매우 무름", src="T", kind="광물")

# ── 중간 범위 교재 추가(요약집에 없고 교재 각론에만 있는 생약, extra=True) ──
# 출처: 교재 OCR(ocr p = 책 − 384). 중간 요약집 덱과 따로 묶음을 만들고 그 뒤에 둔다.
SL = ""  # 교재 추가 조각 이름(build.py GROUPS_OF 4번째 칸이 이 값으로 묶음을 고름)


def t(*a, **k):
    k.setdefault("src", "T")
    c(*a, extra=True, sl=SL, **k)


# 과실류 1 (교재 392–420쪽)
SL = "과실 1"
t("구기자", "Lycii Fructus", "과실", [("구기자나무", "Lycium chinense"), ("영하구기", "Lycium barbarum")], "열매", ("가지과", "Solanaceae"), "betaine(trimethylglycine)",
  {"betaine(지표, 0.5% 이상)": ["betaine"], "carotenoid": ["physalien(zeaxanthin dipalmitate)"], "기타": ["cerebroside", "N-methylcalystegine B2"]},
  [("간세포 보호작용(간섬유화 억제)", "betaine·zeaxanthin dipalmitate"), ("혈압강하작용", "betaine"), ("신경세포 보호작용(JNK 인산화 감소)", "")],
  "이명, 고지혈증, 고혈압, 유정, 발기부전", "",
  "betaine은 choline이 산화된 대사물로 호모시스틴뇨증 치료제로 쓴다. 같은 식물의 뿌리껍질은 지골피(Lycii Radicis Cortex)")
t("복분자", "Rubi Fructus", "과실", [("복분자딸기", "Rubus coreanus")], "덜 익은 열매", ("장미과", "Rosaceae"), "triterpenoid(배당체)",
  {"triterpenoid glycoside": ["coreanoside F1", "nigaichigoside F"], "triterpenoid": ["23-hydroxytormentic acid", "fupenzic acid"]},
  [("진통·항염증 작용", "nigaichigoside F·23-hydroxytormentic acid"), ("정자형성 향상(CREM 발현 증가)", ""), ("조골세포 기능 증가, 파골세포 억제", "")],
  "청량·수렴·강장약 — 소변이 잦고 시원치 않을 때, 유정, 민간에서 당뇨병", "", "", src="T+G")
t("부소맥", "Tritici Immaturi Fructus", "과실", [("밀", "Triticum aestivum")], "불완전 성숙한 열매(물에 뜨는 것)", ("벼과", "Gramineae"), "flavonoid(flavone 배당체)",
  {"flavone glycoside": ["corymboside", "isoorientin 6\"-diglucoside", "isoorientin 6\"-rhamnoside", "tricin"]},
  [("지한작용(땀을 멎게 함)·진정작용·항이뇨작용", "")],
  "효천(천식), 기관지염", "", "덜 여문 밀알 가운데 물에 뜨는 것을 쓴다")
t("사군자", "Quisqualis Fructus", "과실", [("사군자", "Quisqualis indica")], "열매", ("사군자과", "Combretaceae"), "아미노산(quisqualic acid 칼륨염)",
  {"아미노산(구충 성분)": ["quisqualic acid(칼륨염)"], "alkaloid": ["trigonelline"], "polyphenol": ["pelargonidin-3-glucoside"]},
  [("회충 머리 부분을 마비시켜 살충(구충)작용", "quisqualic acid 칼륨염"), ("닭 원충(Eimeria tenella) 성장 억제", "")],
  "구충약 — 회충 구제(백부근과 함께 쓰면 효과가 더 좋음)", "", "많이 먹으면 딸꾹질·현기증·구토가 날 수 있다")
t("사상자", "Cnidii Fructus", "과실", [("사상자", "Torilis japonica"), ("벌사상자", "Cnidium monnieri")], "열매", ("산형과", "Umbelliferae"), "sesquiterpenoid(torilin)·coumarin(osthol)",
  {"sesquiterpenoid(사상자)": ["torilin", "torilolone"], "coumarin(벌사상자)": ["osthol", "imperatorin", "xanthotoxin", "isopimpinellin"], "biscoumarin": ["cnidimonal", "cnidimarin"]},
  [("질 Trichomonas에 의한 음부가려움증에 효과(항원충)", ""), ("음경해면체 혈관 확장", "osthol·imperatorin·xanthotoxin"),
   ("거세 동물에서 성호르몬 유사작용(난소·자궁 무게 증가)", ""), ("암세포 혈관신생·침윤 억제", "torilin"), ("testosterone 5α-reductase 억제", "torilin")],
  "소염약 — 여성 음부가려움·대하, 남성 발기부전(외용하기도 함)", "", "교재 과명은 미나리과. 중국·일본은 Cnidium monnieri의 열매만 쓴다")
t("사인", "Amomi Fructus", "과실", [("양춘사", "Amomum villosum"), ("녹각사", "Amomum villosum var. xanthioides")], "잘 익은 열매 또는 씨의 덩어리", ("생강과", "Zingiberaceae"), "정유(monoterpenoid)",
  {"정유(monoterpenoid)": ["borneol", "bornyl acetate", "camphor", "linalool", "nerolidol"], "기타": ["lyoniside"]},
  [("위궤양 치유작용", ""), ("중추·말초성 진통작용(naloxone으로 안 막힘 → opioid 수용체 비경유)", ""), ("적출 회장 이완, 항히스타민 작용", "")],
  "구풍제, 방향성 건위, 정장약 — 복부팽만, 복통, 신경성 소화불량, 태동불안", "", "A. villosum은 광동성 양춘에서 주로 나서 양춘사라 한다")
t("소두구", "Cardamomi Fructus", "과실", [("소두구", "Elettaria cardamomum")], "잘 익은 열매(쓸 때는 씨만)", ("생강과", "Zingiberaceae"), "정유(monoterpenoid)",
  {"정유 2~8%": ["terpinyl acetate", "α-terpineol", "cineole(1,8-cineole)", "limonene"]},
  [("histidine decarboxylase 억제 → histamine 생성 저해", "")],
  "향신료, 건위·구풍약 — 특히 아토니성 소화불량(cardamom tincture)", "", "")
t("백두구", "Amomi Fructus Rotundus", "과실", [("백두구", "Amomum kravanh"), ("자바백두구", "Amomum compactum")], "잘 익은 열매(쓰기 전까지 삭과 안에 든 채)", ("생강과", "Zingiberaceae"), "정유(monoterpenoid)",
  {"정유 2~4%": ["borneol", "camphor", "bornyl acetate", "cineole(1,8-cineole)", "1,4-cineole", "linalool", "nerolidol", "terpinyl acetate", "α-terpineol", "limonene"]},
  [("위액 분비·장 연동운동 촉진(건위)", ""), ("장내 이상발효 방지·진토작용", "")],
  "방향성 건위 — 소화불량, 구토, 향신료", "", "")
t("초과", "Amomi Tsao-ko Fructus", "과실", [("초과", "Amomum tsao-ko")], "잘 익은 열매", ("생강과", "Zingiberaceae"), "정유(monoterpenoid)",
  {"monoterpenoid": ["tsaokoin", "isotsaokoin"]},
  [("정유가 물추출물보다 위액 분비와 위 혈류량을 더 늘림(건위)", "정유")],
  "방향성 건위약 — 복부팽만감, 구토, 이완성 설사, 말라리아", "", "")
t("초두구", "Alpiniae Katsumadai Semen", "과실", [("초두구", "Alpinia katsumadai")], "씨의 덩어리", ("생강과", "Zingiberaceae"), "diarylheptanoid",
  {"diarylheptanoid": ["katsumadain A", "katsumadain B"], "stilbene": ["pinosylvin"], "flavonoid": ["cardamonin", "alpinetin", "helichrysetin", "7,8-dihydroxyflavanone"]},
  [("정유가 물추출물보다 위액 분비와 위 혈류량을 더 늘림(건위)", "정유"), ("진토작용(구토 억제)", "katsumadain A"),
   ("Jun-Fos 이량체의 DNA 결합 억제(세포증식 억제)", "7,8-dihydroxyflavanone"), ("수렴지사 작용", "")],
  "방향성 건위·구풍약 — 소화불량, 위장 통증, 구토", "", "")

# 과실류 2 (교재 422–443쪽)
SL = "과실 2"
t("여정실", "Ligustri Fructus", "과실", [("당광나무", "Ligustrum lucidum"), ("광나무", "Ligustrum japonicum")], "열매", ("물푸레나무과", "Oleaceae"), "iridoid(secoiridoid 배당체)",
  {"secoiridoid glycoside": ["nuezhenide", "specnuezhenide", "ligustroside", "oleuropein", "oleoside dimethylester"], "phenylethane glycoside": ["salidroside"], "triterpene": ["oleanolic acid", "ursolic acid"]},
  [("강심·이뇨 작용", "oleanolic acid"), ("간세포 보호작용(CCl₄ 간독성 억제)", "oleanolic acid"), ("RSV·parainfluenza 3 바이러스에 항바이러스작용", "oleuropein"),
   ("자유 라디칼에 의한 적혈구 용혈 억제(항산화)", "oleuropein")],
  "장양강장약 — 심계, 불면, 변비, 백발, 간음허로 인한 노인성 백내장·시력감퇴", "TLC로 oleanolic acid 확인",
  "독성이 매우 적다(토끼에 신선한 열매 75 g을 먹여도 중독증상 없음). 중국은 L. lucidum의 열매만 쓴다")
t("영실", "Rosae Multiflorae Fructus", "과실", [("찔레꽃", "Rosa multiflora")], "열매(헛열매, 위과)", ("장미과", "Rosaceae"), "flavonoid(배당체)",
  {"flavonoid glycoside": ["multiflorin A", "multiflorin B", "multinoside A", "quercetin", "rutin"], "carotenoid": ["lycopene"]},
  [("사하작용(성인 0.1 g 내복 시 3~9시간 뒤 설사)", "multiflorin A"), ("동물 사료에 섞어 주면 이뇨효과", ""), ("혈중지질 저하·진통·항염증 작용", "")],
  "이뇨·사하약 — 부종, 변비", "Mg 가루와 HCl → 연한 적자색(flavonoid 반응)",
  "flavonoid 배당체가 고농도에서 운동장애·호흡마비·심한 설사로 인한 탈수를 일으킬 수 있다")
t("예지자", "Akebiae Fructus", "과실", [("으름덩굴", "Akebia quinata")], "잘 익은 열매", ("으름덩굴과", "Lardizabalaceae"), "triterpenoid saponin",
  {"triterpenoid saponin": ["hederagenin", "collinsonidin", "kalopanaxsaponin A", "quinatoside A~D"], "triterpenoid": ["oleanolic acid"]},
  [], "한방에서 진정·거풍·해독(독사에 물린 상처) 목적 — 고약·환제로 복용, 외용하기도", "",
  "팔월찰이라고도 한다. 같은 식물의 줄기는 목통", src="T+G")
t("오매", "Mume Fructus", "과실", [("매실나무", "Prunus mume")], "덜 익은 열매를 연기에 쬔 것", ("장미과", "Rosaceae"), "유기산",
  {"유기산": ["citric acid", "malic acid", "succinic acid", "tartaric acid"], "가열 생성물": ["mumefural"], "flavonoid": ["kaempferol-3-O-rhamnoside", "quercetin-3-O-rhamnoside"], "정유(휘발성분)": ["linalool", "geraniol", "benzaldehyde", "trans-2-hexenal"], "기타": ["chlorogenic acid"]},
  [("대장균·황색포도상구균 등 항세균, Trichophyton 항진균 작용", ""), ("혈류 개선(가열 중 생긴 mumefural과 유기산)", "mumefural"),
   ("histamine shock에 의한 사망률 감소(histamine 천식에는 효과 없음)", ""), ("회충 활동성 억제", "")],
  "수렴약 — 지사, 해열, 진해, 구토 억제, 회충 구제", "물 추출액을 산성으로 하고 증발 잔류물에 시액 → 흰색 침전",
  "맛이 시다. 씨를 뺀 경우 용량이 줄어든다(1.5~4.5 g)")
t("오수유", "Evodiae Fructus", "과실", [("오수유", "Evodia rutaecarpa"), ("석호", "Evodia rutaecarpa var. officinalis")], "거의 익어 벌어지기 전의 열매", ("운향과", "Rutaceae"), "indole alkaloid",
  {"indole alkaloid(지표, 합 0.1% 이상)": ["evodiamine", "rutaecarpine", "dehydroevodiamine"], "quinolone alkaloid": ["evocarpine"], "limonoid": ["limonin", "evodol"], "기타 alkaloid": ["synephrine", "higenamine"]},
  [("vanilloid 수용체 작동(capsaicin 유사) → 감각신경 탈감작으로 진경, 항비만", "evodiamine"), ("CGRP 유리 촉진 → 혈압강하·혈관확장", "rutaecarpine"),
   ("대장 무스카린 수용체 결합 → 연동운동 억제(지사)", "evodiamine"), ("자궁 수축(강화) 작용", "dehydroevodiamine"),
   ("Helicobacter pylori 호흡 억제(항균)", "evocarpine")],
  "건위·이뇨·진토·진통약 — 두통, 구토, 각기. 살충제·욕탕료", "Dragendorff 시액 반응, TLC로 evodiamine·rutaecarpine 확인",
  "냄새가 특유하고 맛은 맵다가 쓴맛이 오래 남는다. 지표 성분 evodiamine+rutaecarpine 0.1% 이상")
t("용안육", "Longan Arillus", "과실", [("용안", "Dimocarpus longan")], "헛씨껍질(가종피)", ("무환자나무과", "Sapindaceae"), "아미노산(비단백 아미노산)",
  {"비단백 아미노산": ["hypoglycin A", "2-amino-4-methylhex-5-ynoic acid"], "nucleoside": ["adenosine", "uridine"], "tannin": ["corilagin", "gallic acid"], "당": ["glucose", "sucrose"]},
  [("불안완화(항불안)·진통 작용", "adenosine"), ("황색포도상구균 억제", "corilagin")],
  "자양강장·진정약 — 경계(가슴 두근거림), 건망, 불면", "Fehling 시액과 가열 → 적색 침전(환원당)",
  "약용부위 이름(가종피)은 교재 글자가 깨져 일반 지식", src="T+G")
t("여지핵", "Litchi Semen", "과실", [("여지", "Litchi chinensis")], "씨", ("무환자나무과", "Sapindaceae"), "아미노산(비단백 아미노산)",
  {"비단백 아미노산": ["α-methylenecyclopropyl glycine"], "기타(saponin·tannin)": ["agglutinin(lectin)", "saponin", "tannin"]},
  [], "진통·소염약 — 위통, 산통(허리·아랫배 통증)", "FeCl₃ → 어두운 보라색(tannin), 흔들면 지속성 거품(saponin)",
  "많이 먹으면 발열·열창이 생길 수 있다")
t("우방자", "Arctii Fructus", "과실", [("우엉", "Arctium lappa")], "잘 익은 열매", ("국화과", "Compositae"), "lignan",
  {"lignan": ["arctiin", "arctigenin", "lappaol A", "lappaol F"]},
  [("이뇨작용", "arctiin"), ("장내세균이 arctiin을 enterolactone 등으로 바꿔 estrogen·anti-estrogen 유사작용", "arctiin"),
   ("내복 시 해독·소염·배농", ""), ("항암·항바이러스·뇌세포 보호 작용", "arctigenin")],
  "소염·해독·배농, 건위, 황달(이담)", "", "달인 액으로 양치질하기도 한다. arctigenin은 연교에도 있다")
t("익지", "Alpiniae Oxyphyllae Fructus", "과실", [("익지", "Alpinia oxyphylla")], "열매", ("생강과", "Zingiberaceae"), "정유(sesquiterpenoid)·diarylheptanoid",
  {"정유 0.6~1.2%(sesquiterpenoid)": ["nootkatone", "β-nootkatol"], "diarylheptanoid": ["yakuchinone A", "yakuchinone B"], "flavonoid": ["tectochrysin", "chrysin", "izalpinin"], "기타": ["protocatechuic acid"]},
  [("항위궤양 작용", "nootkatone"), ("항염증, 피부암 촉진 억제(COX-2·iNOS 발현 억제)", "yakuchinone A"),
   ("tyrosinase 억제(미백)", "yakuchinone B"), ("Ca²⁺ 유입 억제 → 평활근 이완·심근 억제", "nootkatone")],
  "방향성 고미건위약(소화불량, 식욕부진), 정장약 — 사인(축사)과 같이 씀", "정유를 TLC 후 UV 254 nm에서 녹색 형광 반점",
  "yakuchinone은 curcumin과 구조가 비슷한 diarylheptanoid")

# 과실류 3 (교재 444–471쪽; 지실·진피·치자·회향·홉·팔각회향은 요약집에 있어 뺌)
SL = "과실 3"
t("자실", "Catalpae Fructus", "과실", [("개오동나무", "Catalpa ovata")], "열매", ("능소화과", "Bignoniaceae"), "iridoid(배당체)",
  {"iridoid glycoside": ["catalposide", "catalpol", "catalpin"], "prenylnaphthoquinone": ["catalpalactone", "catalponol", "deoxylapachol"], "flavonoid": ["5,6-dihydroxy-7,4'-dimethoxyflavone-6-glucoside"]},
  [("이뇨작용 — Na⁺ 배설 증가", "catalposide"), ("heme oxygenase-1 발현 촉진으로 과산화수소에 의한 신경세포 독성 억제", "catalposide"),
   ("LPS가 유도한 TNF-α·IL-1β·IL-6 생산 억제(항염증)", "catalposide")],
  "이뇨약 — 신장염·각기 등의 부종(주로 민간약)", "물 추출 → n-BuOH 추출물 TLC, UV에서 Rf 0.7·0.6 부근 붉은 반점",
  "가늘고 긴 원기둥 모양(길이 30~40 cm), 씨 양끝에 광택 나는 회색 털. 일본은 당개오동 열매도 쓴다")
t("지구자", "Hoveniae Semen seu Fructus", "과실", [("헛개나무", "Hovenia dulcis")], "열매자루가 달린 열매 또는 씨", ("갈매나무과", "Rhamnaceae"), "flavonoid·triterpenoid saponin",
  {"triterpenoid saponin": ["hovenoside I", "hovenidulcioside A₁", "hovenidulcioside B₁", "hoduloside"], "flavonoid": ["(+)-ampelopsin(dihydromyricetin)", "hovenitin I~III", "laricetrin", "dihydrokaempferol"], "alkaloid": ["perlolyrine"]},
  [("CCl₄·galactosamine/LPS 간독성으로부터 간세포 보호", "hovenitin"), ("알코올에 의한 근육 이완 억제", "(+)-ampelopsin"),
   ("histamine 유리 억제(항히스타민)", "hovenidulcioside"), ("현저한 이뇨작용(부작용 적음)", "")],
  "이뇨·해독약 — 오심, 소변불리, 소아경풍·소아황달, 수족경련, 주독(술독)을 푸는 데", "",
  "열매자루는 육질로 비대하고 꼬여 있으며 맛이 달다. 대개 다른 약과 배합하지 않고 쓴다(처방: 지구죽)")
t("청피", "Citri Unshiu Pericarpium Immaturus", "과실", [("귤나무", "Citrus unshiu"), ("귤나무", "Citrus reticulata")], "덜 익은 열매껍질", ("운향과", "Rutaceae"), "flavanone·정유",
  {"flavanone": ["hesperidin", "naringin"], "정유": ["(+)-limonene"], "기타": ["citrusin I", "aspartic acid"]},
  [("시판 추출액 주사 시 혈압 상승, 연속 투여하면 내성이 빨리 생김", ""), ("CYP1A에 강한 억제 활성", "")],
  "흉협위동통(가슴·옆구리·위 통증), 식체, 유방동통, 어혈증", "",
  "진피와 같은 귤나무에서 얻되 덜 익은 것. 청홍색이 돌고 단단하며 향이 짙은 것이 좋다. 정유 0.2 mL 이상(50 g)")
t("귤핵", "Citri Unshiu Semen", "과실", [("귤나무", "Citrus unshiu"), ("귤나무", "Citrus reticulata")], "잘 익은 씨", ("운향과", "Rutaceae"), "limonoid(고미 성분)·지방유",
  {"limonoid(고미 성분)": ["limonin"], "기타": ["지방유", "단백질"]},
  [], "음낭수종, 창독(종기) — 소금물에 섞어 누렇게 볶아(염초) 환제로 공복에 복용", "",
  "과육·과피를 없앤 씨를 말려 약한 불로 볶아 쓴다. 맛이 쓰고, 떡잎은 황록색으로 기름기가 있다")
t("등피", "Aurantii Pericarpium", "과실", [("광귤나무", "Citrus aurantium subsp. amara")], "잘 익은 열매껍질", ("운향과", "Rutaceae"), "flavanone(배당체)·정유",
  {"flavanone": ["hesperidin", "neohesperidin", "naringin", "poncirin"], "정유": ["(+)-limonene"], "limonoid": ["limonin"], "alkaloid": ["synephrine"]},
  [("70% EtOH 추출물이 침 분비 항진 — 건위 효과는 입안 미각 자극에서 온 위액 분비로 봄", ""),
   ("limonin·obacunone이 나방 유충에 섭식저해(antifeedant) 작용", "limonin")],
  "방향성 고미건위약, 구풍제 — 고미틴크·등피틴크·등피시럽", "TLC 후 2,6-dibromoquinone chlorimide 시액을 뿌리고 ammonia 기체 → naringin 반점 확인",
  "맛이 쓰고 점액성이며 약간 자극성. 같은 광귤나무의 덜 익은 열매는 지각(KHP)")
t("지각", "Aurantii Fructus Immaturus", "과실", [("광귤나무", "Citrus aurantium"), ("하귤", "Citrus natsudaidai")], "덜 익은 열매", ("운향과", "Rutaceae"), "flavanone·정유",
  {"flavanone": ["hesperidin", "naringin", "neohesperidin"], "정유": ["limonene"], "alkaloid": ["synephrine"]},
  [], "", "",
  "구형 또는 반구형(지름 3~5 cm), 겉에 과립 모양 돌기. 탱자나무(Poncirus)의 덜 익은 열매를 쓰는 지실과 기원이 다르다", src="T+G")
t("백질려", "Tribuli Fructus", "과실", [("남가새", "Tribulus terrestris")], "열매", ("남가새과", "Zygophyllaceae"), "steroidal saponin",
  {"steroidal saponin": ["terrestrinin A~B", "tribulosaponin A~B", "protodioscin"], "flavonoid": ["tribuloside", "kaempferol-3-rutinoside"], "lignanamide": ["tribulusamide A~B", "terrestribisamide"], "alkaloid": ["harman", "harmine", "tribulusterine"]},
  [("ACE 활성을 줄여 혈압강하", ""), ("Na⁺·K⁺·Cl⁻ 배설을 늘리는 이뇨작용(복수·수종, 요로결석)", ""),
   ("androgen 증가 → NO 방출로 음경해면체 압력 증가(성기능 강화)", "protodioscin"),
   ("D-galactosamine/TNF-α 간세포 독성 억제", "tribulusamide A"), ("멜라닌 생성세포 증식 촉진(백반증 개선)", "")],
  "이뇨·소염·정혈약 — 두통, 안과질환, 월경부조, 임파선종", "빙초산 가온 여액에 H₂SO₄를 천천히 → 경계면 적갈색, 위층 청자색",
  "5개 분과가 별 모양으로 모이고 가시가 있다. steroidal saponin을 양이 먹으면 geeldikkop 병, 질산칼륨이 있어 methemoglobin 질식 가능")
t("창이자", "Xanthii Fructus", "과실", [("도꼬마리", "Xanthium strumarium")], "잘 익은 열매", ("국화과", "Compositae"), "sesquiterpenoid(xanthanolide)",
  {"sesquiterpenoid(xanthanolide)": ["xanthatin", "xanthanol", "xanthumin", "tomentosin"], "alkaloid": ["xanthiazone"], "phenolic": ["1,3,5-tri-O-caffeoylquinic acid"], "독성 성분": ["carboxyatractyloside"]},
  [("methicillin 내성 황색포도상구균(MRSA)에 항균", "xanthatin"), ("iNOS·COX-2 발현 억제로 항염증", "xanthatin"),
   ("비만세포 의존성 알레르기 반응 억제", ""), ("insulin과 무관하게 포도당 소비를 늘려 혈당강하", "")],
  "해열·발한·진경약 — 두통, 비염·축농증, 류마티즘, 사지경련", "물로 온침한 여액에 FeCl₃ 1방울 → 회록색",
  "전체에 가시, 2방에 수과가 1개씩. 독성이 있어 간독성이 강하다(carboxyatractyloside, LD₅₀ 13.5 mg/kg)")
t("천련자", "Meliae Fructus", "과실", [("천련", "Melia toosendan"), ("멀구슬나무", "Melia azedarach")], "열매", ("멀구슬나무과", "Meliaceae"), "limonoid",
  {"limonoid": ["toosendanin", "meliatoxin A₁", "trichilin A", "amoorastatin", "28-deacetylsendanin"], "alkaloid": ["azaridine"]},
  [("진드기·모기 유충 살충, 곤충 섭식방해", "toosendanin"), ("HSV-1(단순포진 바이러스) 억제", "28-deacetylsendanin"),
   ("acetylcholinesterase·tyrosinase 억제(Melia azedarach 열매·잎)", "")],
  "살충·진통약 — 장내 기생충 제거, 머리 건선피부염, 복통, 고환염", "EtOH 초음파 추출 TLC, UV 365 nm에서 Rf 0.3 부근 파란 형광 반점",
  "씨는 살충력이, 과육은 진통작용이 강하다. 천련 열매는 지름 20~30 mm, 멀구슬나무 열매는 10~15 mm로 작다")
t("시라자", "Anethi Fructus", "과실", [("시라", "Anethum graveolens")], "열매", ("산형과", "Umbelliferae"), "정유(carvone)",
  {"정유": ["carvone", "limonene"]},
  [], "방향성 건위약, 구풍제", "",
  "영어 이름 dill. 정유 주성분이 carvone이다(회향은 anethole)")

# 전초류 1 (교재 479–507쪽; 당약·대마·로벨리아초·마황·박하·빈카는 요약집에 있어 뺌)
SL = "전초 1"
t("구절초", "Chrysanthemi Zawadskii Herba", "전초", [("구절초", "Chrysanthemum zawadskii var. latilobum"), ("산구절초", "Chrysanthemum zawadskii var. coreanum")], "전초", ("국화과", "Compositae"), "flavonoid",
  {"flavonoid": ["linarin"], "polyacetylene": ["crepenynic acid", "Z,Z,Z-octadeca-3,9,12-trienoic acid"]},
  [("진정작용·수면연장작용", "linarin"), ("대식세포 활성화와 NO 생산 억제로 항염증", "linarin"), ("CCl₄ 유도 간염에서 간보호", "")],
  "민간약 — 부인의 월경통, 월경불순(1회 10~15 g을 달여 복용)", "MeOH 추출 여액에 Mg-HCl 시액 → 적색(flavonoid)",
  "두상화의 설상화는 흰색, 관상화는 노란색. 우리나라 전역에 야생한다")
t("대계", "Cirsii Herba", "전초", [("엉겅퀴", "Cirsium japonicum var. ussuriense")], "전초", ("국화과", "Compositae"), "flavonoid·polyacetylene",
  {"flavonoid": ["linarin", "pectolinarin", "hispidulin 7-neohesperidoside", "cirsimaritin-4'-glucoside"], "polyacetylene": ["ciryneol A~C", "ciryneone F"], "phenylpropanoid": ["syringin", "p-coumaric acid"]},
  [("열혈에 의한 출혈·토혈을 멎게 함(지혈)", ""), ("결핵균 성장 억제(항세균)", ""), ("개·고양이·토끼의 혈압을 내림", ""),
   ("알코올 간독성으로부터 간세포 보호", "hispidulin 7-O-neohesperidoside"), ("polyacetylene류가 신경돌기 생성(neuritogenesis) 촉진", ""),
   ("streptozotocin 당뇨모델에서 항당뇨", "pectolinarin")],
  "해열·지혈·구어혈약 — 토혈, 코피, 자궁출혈, 혈뇨", "",
  "잎 가장자리에 고르지 않은 가시, 관상화는 적자색에 흰 깃털 관모. 까맣게 볶아(초탄) 쓰기도 한다")
t("소계", "Cephalonoplosi Herba", "전초", [("조뱅이", "Cephalonoplos segetum")], "전초", ("국화과", "Compositae"), "flavonoid",
  {"flavonoid": ["linarin"]},
  [], "지혈약 — 토혈, 코피, 혈뇨(대계와 비슷하게 씀)", "",
  "줄기 25~50 cm, 긴 타원상 피침형 잎이 어긋나고 작은 가시털이 있다. 맛이 조금 달다. 교재는 기원·성상만 있어 성분·용도는 일반 지식", src="T+G")
t("백굴채", "Chelidonii Herba", "전초", [("애기똥풀", "Chelidonium majus var. asiaticum")], "지상부", ("양귀비과", "Papaveraceae"), "isoquinoline alkaloid(benzophenanthridine)",
  {"benzophenanthridine alkaloid": ["chelidonine", "sanguinarine", "chelerythrine", "homochelidonine"], "protopine alkaloid": ["protopine", "allocryptopine"], "protoberberine alkaloid": ["coptisine", "berberine"], "반합성 alkaloid": ["Ukrain"]},
  [("진경작용(protopine > coptisine > chelidonine)", "protopine"), ("papaverine처럼 각종 평활근 억제, 중추 억제·약간의 진통·최면", "chelidonine"),
   ("섬유아세포 유사분열 억제로 종양 성장 억제", "chelidonine"), ("tubulin 중합을 방해해 암세포 유사분열 억제(반합성 의약품)", "Ukrain"),
   ("강한 항염증·항균 작용, 피부각질세포 성장 억제", "sanguinarine·chelerythrine")],
  "진통·진해·이뇨·해독약 — 위통, 황달, 뱀과 벌레에 물린 데", "CHCl₃ 추출 잔류물을 묽은 산에 녹여 Dragendorff 시액 → 등황색 침전",
  "유독하다 — alkaloid가 간 미토콘드리아 호흡을 억제하고 급성 간염을 일으키기도 한다")
t("사향초", "Thymi Quinquecostati Herba", "전초", [("백리향", "Thymus quinquecostatus"), ("타임", "Thymus vulgaris")], "전초", ("꿀풀과", "Labiatae"), "정유(phenol성 monoterpene)",
  {"정유(phenol성 monoterpene)": ["thymol", "carvacrol"], "정유(기타)": ["p-cymene", "(+)-borneol", "linalool"]},
  [("Helicobacter pylori·장티푸스균 성장 억제(항세균)", "thymol"), ("식물병원성 진균의 포자형성·성장 억제(항진균)", ""),
   ("기관지 진경작용", "thymol·carvacrol"), ("거담·구충 작용", "")],
  "강장·발한·이뇨, 기침·급성기관지염, 방부성 세척약 — 구충제·구중방취·치약", "",
  "기원식물 이름은 백리향. 맛이 맵고 혀를 찌르며 향기가 짙다. 유럽에서는 thymol을 방부제·감기시럽에 쓴다")
t("삼백초", "Saururi Herba", "전초", [("삼백초", "Saururus chinensis")], "지상부", ("삼백초과", "Saururaceae"), "lignan",
  {"lignan": ["sauchinone", "manassantin A", "manassantin B", "saucernetin", "saururin A"], "flavonoid": ["hyperoside", "quercitrin", "rutin"], "alkaloid": ["aristolactam AII", "saurolactam"]},
  [("IκBα 인산화 억제 → iNOS·TNF-α·COX-2 발현 억제(항염증)", "sauchinone"), ("glutamate 신경독성으로부터 대뇌피질세포 보호", ""),
   ("CCl₄ 세포독성으로부터 간세포 보호", "sauchinone"), ("백혈병 세포(HL-60) 증식 억제·분화 유도", "saucernetin-7"),
   ("PPAR-γ 활성화(혈당강하)", "manassantin"), ("LDL 산화 억제(동맥경화 예방)", "saururin A")],
  "이뇨·해독약 — 부종, 각기, 황달, 대하. 뿌리는 삼백초근", "",
  "어성초(약모밀, Houttuynia cordata)와 혼동되기 쉽다. 교재의 기원 줄이 깨져 학명·약용부위는 일반 지식", src="T+G")
t("상기생", "Loranthi Ramulus", "전초", [("뽕나무겨우살이", "Loranthus parasiticus")], "잎·줄기·가지", ("뽕나무겨우살이과", "Loranthaceae"), "flavonoid",
  {"flavonoid": ["avicularin", "quercitrin"], "triterpenoid": ["oleanolic acid", "β-amyrin"], "기타": ["lectin", "inositol"]},
  [("이뇨·혈압강하 작용", "avicularin"), ("polio·entero·coxsackie 바이러스에 항바이러스", ""), ("CCl₄·galactosamine 간독성으로부터 간세포 보호", ""), ("면역조절 작용", "lectin")],
  "류머티스, 신경통, 월경곤란, 울혈성 신염(처방: 독활기생탕)", "",
  "중국은 곡기생(Viscum coloratum) 전초를 쓴다. 독성은 매우 적으나 중독되면 발작성 경련으로 호흡이 멎을 수 있다. 과 한글명은 교재 글자가 깨져 일반 지식", src="T+G")
t("석곡", "Dendrobii Herba", "전초", [("금채석곡", "Dendrobium nobile"), ("환초석곡", "Dendrobium loddigesii"), ("철피석곡", "Dendrobium candidum")], "지상부", ("난초과", "Orchidaceae"), "sesquiterpene alkaloid",
  {"sesquiterpene alkaloid(picrotoxane)": ["dendrobine", "dendrine", "dendramine"], "sesquiterpene glycoside": ["dendroside A~G", "dendronobiloside A", "dendronobiloside B"], "phenanthrene": ["denbinobin"], "bibenzyl": ["moscatilin"], "기타": ["mucin"]},
  [("약간의 해열·진통 작용", "dendrobine"), ("폐암·난소암·백혈병 세포주에 세포독성(항종양)", "denbinobin"),
   ("aflatoxin B₁ 등 발암물질에 의한 돌연변이 억제", "moscatilin"), ("GABA·taurine 작용에 길항(picrotoxin 유사 중추흥분)", "dendrobine"),
   ("T·B 임파구 증식 조절(면역조절)", "dendroside")],
  "해열, 건위, 강장, 발기장애", "", "중독량에서 경련을 일으킬 수 있다. 신선한 석곡은 양을 두 배로 쓴다")
t("용규", "Solani Nigri Herba", "전초", [("까마중", "Solanum nigrum")], "지상부", ("가지과", "Solanaceae"), "steroidal alkaloid",
  {"steroidal alkaloid": ["solasodine", "solamargine", "solanine"]},
  [("열매의 진해·거담 작용", ""), ("cortisone처럼 혈관 투과성·hyaluronidase 활성을 낮춰 항염증", "solasodine"),
   ("ethanol 유도 위궤양 억제, CCl₄ 간독성 보호", ""), ("대장·전립선·유방암 세포주에 세포독성(가장 강함)", "solamargine"),
   ("황색포도상구균·장티푸스균·콜레라균에 항균", "")],
  "해열·이뇨·강정·강장약", "",
  "solanine은 saponin처럼 적혈구를 용혈시킨다. 덜 익은 열매를 먹고 죽은 예가 있고 싹 난 감자 중독과 같다. 잘 익은 열매에는 alkaloid가 없다")

SL = "전초 2"
t("육종용", "Cistanchis Herba", "전초", [("종용", "Cistanche deserticola"), ("관화육종용", "Cistanche tubulosa")], "육질경", ("열당과", "Orobanchaceae"), "phenylethanoid glycoside",
  {"phenylethanoid glycoside": ["echinacoside", "acteoside", "isoacteoside", "tubuloside B", "cistanoside A"], "iridoid glycoside": ["8-epi-loganic acid"]},
  [("체중 증가·수영시간 연장·무산소 내성 증가(강장)", ""), ("마취 동물의 혈압을 내림", ""),
   ("CCl₄ 유도 지질과산화 억제·간세포 보호", "acteoside"), ("hexobarbital 수면시간 연장(진정)", ""), ("항피로 효과", "phenylethanoid glycoside")],
  "강장·보정약 — 발기부전, 요슬냉통, 혈붕, 대하, 노인성 변비. 방광·신장 출혈에 지혈약", "",
  "원기둥모양 육질 줄기가 기와처럼 겹친 비늘조각으로 싸여 있다. 충실하고 갈색이며 부드러운 것이 좋다. 맛은 달고 뒤에 약간 쓰다")
t("익모초", "Leonuri Herba", "전초", [("익모초", "Leonurus japonicus")], "꽃이 피었을 때의 지상부", ("꿀풀과", "Labiatae"), "alkaloid(guanidine계)",
  {"alkaloid": ["leonurine", "stachydrine", "4-guanidinobutyric acid"], "labdane diterpenoid": ["leosibirin", "prehispanolone"], "flavonoid": ["rutin"]},
  [("실험동물의 자궁을 수축시킴(자궁강화)", "leonurine"), ("정맥주사하면 요량이 크게 늘어남(이뇨)", "leonurine"),
   ("Ca²⁺ 세포 내 유입·유리를 막아 대동맥 평활근 이완", "leonurine"), ("PAF 수용체 길항", "prehispanolone"),
   ("guanidine 화합물로 당 대사에 작용해 혈당저하", "leonurine")],
  "조경(월경 조절)·이뇨약 — 타박상, 복통. 민간약으로 많이 씀", "TLC에서 stachydrine 염산염 반점(Rf 0.15 부근) 확인",
  "줄기가 네모나고 흰 털이 빽빽하다. 건조품은 stachydrine 0.05% 이상. 임부에게는 쓰지 않는다")
t("애엽", "Artemisiae Argyi Folium", "전초", [("황해쑥", "Artemisia argyi"), ("쑥", "Artemisia princeps"), ("산쑥", "Artemisia montana")], "잎 및 어린줄기", ("국화과", "Compositae"), "flavonoid(methoxyflavone)",
  {"flavonoid": ["eupatilin", "jaceosidin"], "정유": ["1,8-cineole", "camphor", "borneol", "thujyl alcohol"]},
  [("물추출물이 혈액응고를 촉진(지혈)", ""), ("cimetidine보다 약 5배 강한 항위염·항위궤양", "eupatilin"),
   ("CCl₄·acetaminophen 간손상에서 간세포 보호", ""), ("정유의 항세균·항진균(monoterpene alcohol 분획이 가장 강함)", ""),
   ("carrageenan 유도 염증 억제", "eupatilin·jaceosidin"), ("백혈병 세포주(HL-60) 세포사멸 유도", "eupatilin"), ("적출 자궁 흥분작용", "")],
  "지혈·소염 — 외용하거나 달여 복용(3~9 g)", "MeOH 추출 잔류물의 물 여액이 자외선에서 청색 형광, NH₄OH 시액을 넣으면 황색",
  "잎 아랫면에 회백색 솜털이 빽빽해 부드럽다. 중국은 황해쑥만 쓴다", src="T+G")
t("청호", "Artemisiae Annuae Herba", "전초", [("개똥쑥", "Artemisia annua"), ("개사철쑥", "Artemisia apiacea")], "지상부", ("국화과", "Compositae"), "coumarin·sesquiterpene lactone",
  {"coumarin": ["6,7-dimethoxycoumarin", "herniarin"], "sesquiterpene lactone": ["artemisinin"], "flavonoid": ["apigenin", "casticin"], "정유": ["artemisia ketone", "1,8-cineole", "camphene"]},
  [("해열·발한·지혈 작용", ""), ("Leptospira 성장 억제(효과는 연교·황백과 비슷)", ""), ("n-BuOH 분획이 CCl₄ 간독성 동물의 간 항산화효소 수치를 높임", "")],
  "해열약 — 더위 먹은 데, 산욕열, 황달, 골증열, 말라리아. 지혈약, 옴에 외용(살충)", "",
  "중국은 개똥쑥만 쓴다. artemisinin은 항말라리아약의 원료", src="T+G")
t("자소엽", "Perillae Herba", "전초", [("차즈기", "Perilla frutescens var. acuta"), ("주름소엽", "Perilla frutescens var. crispa")], "잎 및 끝가지", ("꿀풀과", "Labiatae"), "정유(perillaldehyde)",
  {"정유": ["perillaldehyde", "(−)-limonene", "perillaketone", "elsholtziaketone"], "phenylpropanoid": ["rosmarinic acid", "caffeic acid", "myristicin", "elemicin"],
   "색소(anthocyanin)": ["cyanin"], "당단백질": ["Pf-gp6"]},
  [("물추출물의 발한·해열", ""), ("소장 연동운동 촉진", "perillaketone"), ("HIV-1의 침입·초기 복제 방해", "Pf-gp6"),
   ("항백선균·강한 방부 작용", "perillaldehyde"), ("사구체 혈관간세포 과다증식을 막아 사구체신염 억제", "rosmarinic acid"),
   ("항알러지(tranilast보다 강함)", "rosmarinic acid")],
  "발한·이뇨·해열·진해·건위약(항궤양) — 처방: 곽향정기산, 삼소음", "정유-xylene 혼합액에 빙초산과 산 1방울 → 적자색(perillaldehyde 등)",
  "잎 양면 또는 뒷면이 자색. 특유한 냄새는 perillaldehyde. 정유함량 0.2 mL 이상(50 g)")
t("어성초", "Houttuyniae Herba", "전초", [("약모밀", "Houttuynia cordata")], "지상부", ("삼백초과", "Saururaceae"), "flavonoid·정유(aldehyde)",
  {"flavonoid": ["quercitrin", "isoquercitrin", "afzelin", "rutin"], "alkaloid(aristolactam계)": ["aristolactam A", "piperolactam A", "cepharadione B"],
   "정유·기타": ["decanoylacetaldehyde", "methyl n-nonyl ketone", "lauryl aldehyde", "sodium houttuyfonate"]},
  [("포도상구균·항산성세균·피부사상균에 항균", "decanoylacetaldehyde"), ("정유의 influenza virus 등 항바이러스", "methyl n-nonyl ketone"),
   ("칼륨염과 함께 이뇨작용", "quercitrin"), ("항원과 같이 주사하면 항체 생산 증가(면역보조제)", "sodium houttuyfonate"),
   ("암세포주에 세포독성", "aristolactam A"), ("모세혈관 강화", "rutin"), ("ethyl acetate 분획이 CCl₄ 간독성 억제", "")],
  "해열·해독·소염약 — 치질 등. 민간에서는 변비, 축농증", "MeOH 여액에 Mg 가루와 HCl → 홍적색(flavonoid)",
  "잎은 펴면 심장형. 정유를 함유하므로 오래 달이지 않는다. 삼백초와 혼동하기 쉽다")
t("포공영", "Taraxaci Herba", "전초", [("민들레", "Taraxacum platycarpum"), ("흰민들레", "Taraxacum coreanum"), ("서양민들레", "Taraxacum officinale"), ("털민들레", "Taraxacum mongolicum")], "전초", ("국화과", "Compositae"), "sesquiterpenoid(guaianolide)·flavonoid",
  {"guaianolide sesquiterpenoid": ["desacetylmatricarin(austricin)"], "flavonoid": ["luteolin", "chrysoeriol", "quercetin"], "phenolic": ["caffeic acid", "chlorogenic acid"], "coumarin": ["cichoriin", "scopoletin", "esculetin"]},
  [("포도상구균·용혈성연쇄구균·폐렴쌍구균 등 살균", ""), ("다당류의 항종양·면역증강", ""),
   ("β-hexosaminidase 유리 억제(항알러지)", "desacetylmatricarin"), ("다량의 칼륨에 의한 이뇨, 이담작용", ""),
   ("acetaminophen 간독성·CCl₄ 간섬유화 억제", "")],
  "해열·발한·소염·건위·이뇨·최유약 — 위염, 황달, 급성 유선염", "",
  "긴 방추형 뿌리에 날개 모양으로 갈라진 잎이 붙는다. 맛은 쓰다. 꽃과 열매가 달린 것도 있다")
t("향유", "Elsholtziae Herba", "전초", [("향유", "Elsholtzia ciliata")], "꽃필 때의 전초", ("꿀풀과", "Labiatae"), "정유(elsholtziaketone)",
  {"정유": ["elsholtziaketone"], "정유(석향유 Mosla chinensis)": ["p-cymene", "carvacrol"]},
  [("발한·해열·이뇨 작용", ""), ("꽃향유 추출물의 항염증·진통", ""), ("장파장 자외선 아래 Sindbis·cytomegalovirus 억제(항바이러스)", "")],
  "발한·해열·이뇨약 — 감기 오한발열, 두통, 복통, 토사, 전신부종, 소변불리(처방: 향유음)", "",
  "꽃필 때 전초를 채취한다. 중국은 같은 꿀풀과의 Mosla chinensis 지상부를 대신 쓴다")
t("용아초", "Agrimoniae Herba", "전초", [("짚신나물", "Agrimonia pilosa")], "전초", ("장미과", "Rosaceae"), "tannin",
  {"tannin": ["agrimoniin", "agrimonic acid A", "ellagic acid"], "isocoumarin": ["agrimonolide"], "phenolic": ["agrimophol"], "catechin": ["pilosanol A~C"], "triterpenoid": ["tormentic acid"]},
  [("혈소판 형성을 촉진해 응고시간을 줄임(지혈)", ""), ("IL-1 분비를 촉진하는 항종양", "agrimoniin"), ("기생충(촌충) 감염증에 구충", "agrimophol")],
  "지혈·지사·소염·강장약 — 모든 출혈에 특효: 월경부조, 적백대하, 토혈, 혈변, 혈뇨", "",
  "이명 선학초·낭아. 전체에 흰 털, 꽃잎은 노란색, 우상복엽. 물추출물이 출혈시간을 늘리는 반대 결과도 있다", src="T+G")

# 엽류 (교재 539–561쪽, ocr p155–177). 상엽·아티초크엽은 교재 엽류에 없고, 백과(은행 씨)는 한 줄뿐이라 뺌
SL = "엽"
t("감다", "Hydrangeae Folium Dulcis", "엽", [("수국", "Hydrangea macrophylla var. thunbergii")], "잎 및 가지끝", ("범의귀과", "Saxifragaceae"), "dihydroisocoumarin(감미 성분)",
  {"dihydroisocoumarin": ["phyllodulcin", "hydrangenol", "thunberginol A~G"], "phenolic glycoside": ["hydrangea glucoside A~C"],
   "alkaloid": ["febrifugine", "isofebrifugine"], "iridoid glycoside": ["hydramacroside A·B"], "flavonoid": ["kaempferol", "isoquercitrin", "rutin"]},
  [("말라리아 원충에 항말라리아 작용(뿌리 열탕추출물에는 없음)", "febrifugine·isofebrifugine"), ("비만세포의 histamine 유리 억제(면역억제)", "hydramacroside A·B"),
   ("concanavalin A 유도 T 임파구·LPS 유도 B 임파구 증식 억제", "thunberginol A·hydrangenol"),
   ("피동적 피부과민반응(PCA) 억제(항알러지)", "thunberginol A·F·hydrangenol 8-O-glucoside"),
   ("adiponectin·PPARγ2·GLUT4를 높이고 IL-6을 낮춰 항비만", "hydrangenol"), ("식물 병원진균의 성장 억제", "phyllodulcin")],
  "감미료, 교미제, 구내 청량제", "ether 추출 잔류물의 EtOH 용액에 묽은 FeCl₃ → 적자색, 묽은 H₂SO₄를 넣으면 색이 없어짐(phyllodulcin)",
  "생약 속에는 phyllodulcin 8-glucoside로 있다가 가공·조제할 때 가수분해되어 단맛 성분 phyllodulcin(설탕의 약 400배)이 생긴다. 약한 냄새와 특이한 감미. 일본 산",
  src="T+G")
t("영란", "Convallariae Herba", "엽", [("은방울꽃", "Convallaria keiskei")], "전초", ("백합과", "Liliaceae"), "강심배당체(cardenolide)",
  {"강심배당체": ["convallatoxin", "convallatoxol", "convalloside"], "saponin": ["convallasaponin A~C"], "기타": ["strophanthidiol rhamnosylglucoside"]},
  [("디기탈리스처럼 심근 수축력을 높이나 장관 흡수율이 아주 낮고 배설이 빨라 축적이 극히 적음(K-strophanthin과 비슷)", "convallatoxin"),
   ("심질환 환자의 이뇨작용이 digitalis 배당체보다 우수해 수종을 없앰", ""), ("수면을 개선하고 정서불안을 줄임(진정작용)", "")],
  "강심·이뇨약 — 심부전", "",
  "유독하므로 정해진 용량을 넘기면 안 되고 급성심근염·심장내막염에는 쓰지 않는다. 중독 증상은 오심·구토·위장관 장애")
t("해총", "Scillae Bulbus", "엽", [("해총", "Urginea scilla")], "육질의 비늘잎(인편)", ("백합과", "Liliaceae"), "강심배당체(bufadienolide)",
  {"강심배당체(백색해총)": ["scillaren A", "proscillaridin A", "glucoscillaren A", "scilliglaucoside", "scillicyanoside"], "강심배당체(적색해총)": ["scilliroside", "scillirubroside"]},
  [("경구로 흡수되고 빨리 배설돼 안전한 강심배당체 — 수축력을 높여 이뇨, 심박수·자극전도 영향은 적음", "proscillaridin A")],
  "강심·이뇨약 — 심장쇠약, 부종. 유럽에서는 거담제로도 씀", "",
  "흰 품종(white squill)을 약으로 쓰고, 붉은 품종(red squill)은 독성이 심해 살서제(쥐약)로 쓴다. 지중해 연안 산. 반투명한 각질 절편으로 맛은 점성이 있고 쓰다",
  src="T+G")
t("연초", "Nicotianae Folium", "엽", [("담배", "Nicotiana tabacum")], "잎", ("가지과", "Solanaceae"), "pyridine alkaloid(nicotine)",
  {"pyridine alkaloid": ["nicotine", "nornicotine", "anabasine", "anatabine"]},
  [("중추신경에 작용해 진전·경련, 항이뇨호르몬 유리를 일으킴", "nicotine"), ("교감신경 흥분처럼 심박·박출 증가, 혈압 상승", ""),
   ("호흡을 촉진하나 중독량에서는 호흡중추를 억제", ""), ("위산분비·위장관운동 증가(부교감신경 흥분 작용)", "")],
  "기호 흡연료, nicotine sulfate(농업용 살충제) 제조 원료", "",
  "L-nicotine은 맹독성(치사량 20~160 mg). 신경절을 처음엔 흥분시킨 뒤 마비시키고, 흡액곤충에 접촉독·가스독으로 작용한다. 남미~중미 원산",
  src="T+G")
t("월귤엽", "Vitis Idaeae Folium", "엽", [("월귤", "Vaccinium vitis-idaea")], "잎(가열 건조)", ("진달래과", "Ericaceae"), "phenolic glycoside(arbutin)",
  {"phenolic glycoside": ["6-O-acetylarbutin", "2-O-caffeoylarbutin", "salidroside", "arbutin(4~6%)"], "proanthocyanidin": ["cinnamtannin B·D2", "procyanidin A-1·B-1"],
   "기타": ["vaccinin", "pyroside", "ursolic acid", "tannin(약 10%)"]},
  [("arbutin이 가수분해된 hydroquinone의 요로방부·이뇨", "arbutin"), ("치주균 Porphyromonas gingivalis·Prevotella intermedia에 항균", "proanthocyanidin 삼량체")],
  "요로질환(요로결석), 우바우르시의 대용품", "승화시험에서 hydroquinone 긴 바늘모양 결정, FeCl₃로 암자색(tannin이 많아서)",
  "잎은 길이 1 cm 안팎의 타원형으로 약간 거치가 있고 가장자리가 뒤로 말려 있어 우바우르시와 다르다. 우리나라 고산지대·일본 북부 산")
t("청대", "Indigo Pulverata Levis", "엽", [("쪽", "Persicaria tinctoria"), ("마람", "Baphicacanthus cusia")], "잎을 발효시켜 얻은 가루", ("마디풀과", "Polygonaceae"), "indigo계 색소",
  {"indigo계 색소": ["indigo", "indirubin"]},
  [("만성과립구백혈병에 효과", "indirubin"), ("Walker 종양 형성 억제(rat)", "indirubin")],
  "해독약 — 발진, 토혈, 객혈, 구창, 습진, 오래된 기침", "",
  "아주 곱고 가벼운 진한 파란색 가루. 물·묽은 산·묽은 알칼리에 녹지 않고 햇빛·공기 중에서 변하지 않는다. 염료 자원으로 재배. 마람은 쥐꼬리망초과(G)",
  src="T+G")
t("측백엽", "Thujae Orientalis Folium", "엽", [("측백나무", "Thuja orientalis")], "어린 가지와 잎", ("측백나무과", "Cupressaceae"), "diterpene(pinusolide)·flavone",
  {"diterpene": ["pinusolide", "pinusolidic acid", "15-methoxypinusolidic acid", "lambertianic acid", "totarol"], "flavone": ["hinokiflavone", "amentoflavone", "aromadendrin", "quercetin", "rutin"],
   "정유(0.6~1%)": ["thujene", "thujone", "fenchone", "cedrol"], "lignan": ["deoxypodophyllotoxin"], "phenylpropanoid": ["ethyl-p-methoxy-trans-cinnamate"]},
  [("지혈작용", "quercetin"), ("추출물에 진해·거담 작용이 있음", ""), ("강력한 혈소판활성화인자(PAF) 억제 — 항혈전", "pinusolide"), ("glutamate가 유도한 대뇌피질 세포 손상을 막음(뇌세포 보호)", "15-methoxypinusolidic acid"),
   ("PMA·calcimycin이 유도한 알러지 반응 억제", "lambertianic acid"), ("간 성상세포의 섬유화 억제(간보호)", "totarol"), ("암세포주에 대한 세포독성(in vitro)", "deoxypodophyllotoxin")],
  "수렴·진통·지혈약 — 각종 출혈(혈변·혈뇨 등). 처방: 백엽탕", "",
  "작은 가지가 납작하고 잎은 비늘 모양으로 엇갈려 마주난다. 특유한 냄새, 맛은 쓰고 약간 떫고 맵다. 우리나라 각지 산")

# 피류 (교재 569–601쪽, ocr p185–217). 지골피는 교재 피류에 없어 뺌. 상엽은 교재에서 상백피 항목 아래(ocr p198–200)에 있어 여기 넣음
SL = "피"
t("고련피", "Meliae Cortex", "피", [("천련", "Melia toosendan"), ("멀구슬나무", "Melia azedarach var. japonica")], "줄기껍질 및 뿌리껍질", ("멀구슬나무과", "Meliaceae"), "limonoid(toosendanin)",
  {"limonoid": ["toosendanin", "azedarachin A~C", "salannin", "nimbolinin B", "meliatoxin A₂", "fraxinellone"], "β-carboline alkaloid": ["4,8-dimethoxy-1-vinyl-β-carboline", "4-methoxy-1-vinyl-β-carboline"],
   "기타": ["vanillic acid", "catechin"]},
  [("피부기생충에 대한 살충작용", "toosendanin"), ("알코올추출물과 중성수지 성분이 가축의 기생충을 구제", ""), ("뿌리 EtOH 추출물의 CHCl₃ 분획에 피임작용", ""),
   ("iNOS 발현을 억제하는 항염증(RAW 264.7 세포)", "4,8-dimethoxy-1-vinyl-β-carboline"), ("잎 성분이 HSV-1 각막염을 치료하는 항바이러스", "meliacine")],
  "정장약, 조충구제약, 말라리아열 — 처방: 담도회충탕", "",
  "열매는 천련자(Meliae Fructus)라 하여 정장·진통약(복통·산통)으로, 중국에서는 구충약으로 쓴다. 절단면은 섬유성이고 층으로 된 조각처럼 떼어지며 맛은 쓰다",
  src="T+G")
t("목단피", "Moutan Radicis Cortex", "피", [("목단", "Paeonia suffruticosa")], "뿌리껍질", ("작약과", "Paeoniaceae"), "phenol(paeonol)",
  {"phenol 및 배당체": ["paeonol", "paeonoside", "apiopaeonoside", "paeonolide", "suffruticoside A~D"], "monoterpene glycoside": ["paeoniflorin", "oxypaeoniflorin", "albiflorin", "benzoylpaeoniflorin"],
   "tannin": ["pentagalloylglucose", "hexagalloylglucose"], "stilbene": ["cis-resveratrol", "suffruticosol A~C"]},
  [("충수돌기염에 대한 항세균작용", "paeonol"), ("모세혈관 투과성을 억제해 항염증", "benzoylpaeoniflorin·paeonol"),
   ("혈소판 응집을 억제하는 항혈전작용", "paeoniflorin·benzoylpaeoniflorin"), ("HSV의 부착·침투를 막는 항바이러스", "tannin"),
   ("말초혈관·관상동맥을 확장시켜 혈압강하", "paeoniflorin"), ("초파리에서 ecdysteroid 길항 활성", "suffruticosol A~C")],
  "진정·진통·구어혈약 — 두통, 복통, 배농, 월경불순·월경곤란, 특히 혈행장해가 있는 부인과 질환", "",
  "정량할 때 paeonol 1.0% 이상. 잘린 면은 연한 분홍색이고 가루성이며 안쪽에 반짝이는 결정이 보인다. 청열양혈엔 그대로, 활혈산어엔 술에 볶아(주초) 쓴다. 월경과다·임산부에게 쓰지 않는다")
t("백선피", "Dictamni Radicis Cortex", "피", [("백선", "Dictamnus dasycarpus")], "뿌리껍질", ("운향과", "Rutaceae"), "alkaloid(dictamnine)·limonoid",
  {"alkaloid": ["dictamnine", "skimmianine", "γ-fagarine", "haplopine", "8-methoxy-N-methylflindersine"], "limonoid 유도체": ["fraxinellone", "limonin", "obacunone", "dasycarpuside A·B"],
   "sesquiterpenoid": ["dictamnol", "β-elemol", "dictamnoside A~E"]},
  [("vincristine·vinblastine·taxol처럼 미세소관에 작용하는 항암제의 효력을 높임", "obacunone"), ("LPS가 유도한 염증에서 NO 생성을 억제", "8-methoxy-N-methylflindersine·skimmianine"),
   ("melanocyte 증식을 촉진하는 백반증 치유작용(물추출물)", ""), ("소량에서 개구리 적출심장을 흥분시킴", "dictamnine"),
   ("식물 병원성 곰팡이 Cladosporium cucumerinum의 성장 억제", "alkaloid·limonoid 유도체"), ("70% EtOH 추출물이 아토피성 피부염에 항알러지", "")],
  "해열·해독·진통·이담약 — 류머티즘, 신경통, 황달, 개선(옴) 등 피부질환. 처방: 백선피산·백선피탕", "",
  "신농본초경 중품. 시중에서 백선의 뿌리를 '봉황삼'이라 하여 비싸게 거래하나 위품이다. 유세포에 기름방울이 있어 빛에 비추면 반짝이는 작은 점이 보인다")
t("석류피", "Granati Cortex", "피", [("석류나무", "Punica granatum")], "줄기·가지·뿌리의 껍질(되도록 신선한 것)", ("석류나무과", "Punicaceae"), "piperidine alkaloid(pelletierine)·tannin",
  {"piperidine alkaloid": ["pelletierine", "isopelletierine", "pseudopelletierine", "methyl isopelletierine"], "tannin": ["punicalin", "granatin B", "punicacortein A", "casuarinin"],
   "flavonoid": ["daidzein", "genistein"]},
  [("0.01% 용액이 조충을 마비시켜 죽이나 다른 장내 기생충에는 훨씬 약함", "pelletierine"), ("그람음성균·피부진균 성장 억제, 구내 칸디다증에 항진균", ""),
   ("수렴작용으로 지사, carbonic anhydrase 억제", ""), ("EtOH 추출물에 살(殺)연체동물작용", "")],
  "수렴·지사·조충구제약 — alkaloid tannate로 제제화, 전제가 더 유효. 처방: 황련탕",
  "여액에 FeCl₃ → 검은색(tannin), KOH → 황적색·혼탁 후 등황색 솜 같은 침전, Dragendorff 시액 → 황적색(alkaloid)",
  "총 alkaloid(pelletierine·methyl isopelletierine) 0.4% 이상. 냄새가 없고 맛은 수렴성이며 쓰고 불쾌하다. 부작용: 오심·구토·망막장애·허탈. 중국에서는 석류의 과피(Punicae Pericarpium)를 석류피라 하여 수렴·지사약으로 쓴다",
  src="T+G")
t("저근백피", "Ailanthi Radicis Cortex", "피", [("가죽나무", "Ailanthus altissima")], "주피를 제거한 수피 또는 근피", ("소태나무과", "Simaroubaceae"), "quassinoid(고미성분)",
  {"quassinoid(고미성분)": ["ailanthone", "chaparrinone", "amarolide", "shinjulactone A~N", "ailantinol A~G"], "indole alkaloid": ["canthin-6-one", "1-methoxycanthin-6-one", "5-methoxycanthin-6-one"]},
  [("아메바에 대한 항아메바작용", "ailanthone"), ("chloroquine 내성 열대열 말라리아 원충의 생장 억제(숙주세포 독성은 낮음)", "ailanthone·6α-tigloyloxychaparrinone"),
   ("HIV-1 gp120과 T 임파구 CD4의 결합을 막아 세포 융합 억제", ""), ("항결핵작용", "shinjulactone·ailanthone")],
  "지사·지혈약. 처방: 저백피산", "",
  "자를 때 강렬한 냄새가 있고 맛은 매우 쓰다. 안쪽은 황색~황갈색으로 매끄럽고 점 모양의 혹이 많이 배열되어 있다. 근피에는 tannin이 들어 있다")
t("카스카라사그라다피", "Rhamni Purshianae Cortex", "피", [("카스카라사그라다나무", "Rhamnus purshiana")], "줄기 및 가지의 껍질(1년 경과품 또는 100 ℃ 1시간 가열품)", ("갈매나무과", "Rhamnaceae"), "anthraquinone 배당체(C-glycoside)",
  {"anthrone C-glycoside": ["cascaroside A~D", "barbaloin", "chrysaloin"], "anthraquinone": ["emodin", "chrysophanol", "physcion", "rhein"], "기타": ["rhamnol"]},
  [("내복하면 장운동을 항진시키나 병적으로 항진된 장운동은 정상으로 되돌림(사하)", "anthraquinone 배당체"), ("신선품의 환원체가 점막을 자극해 구토 등을 일으킴", "anthranol·anthrone")],
  "완하제(1~4 g), 이보다 적은 양은 건위약", "",
  "emodin을 aglycone으로 하는 O-glycoside(10~20%)와 C-glycoside(80~90%)를 함유. 신선품의 환원체는 1년이 지나면 anthraquinone으로 산화되므로 1년 경과품이나 가열품을 쓴다. 북미 서부 산, 바깥면에 지의가 붙어 회색")
t("프랑굴라피", "Frangulae Cortex", "피", [("유럽갈매나무", "Rhamnus frangula")], "줄기·가지의 껍질(1년 이상 경과품)", ("갈매나무과", "Rhamnaceae"), "anthraquinone(frangulin)",
  {"anthraquinone": ["frangulin", "emodin", "physcion", "chrysophanol", "iso-emodin", "anthranol"]},
  [], "완하제", "",
  "라틴명 Rhamni Frangulae Cortex라고도 함. 아프리카 북부·중앙아시아·러시아 산. 카스카라사그라다피와 같은 Rhamnus 속이며 적어도 1년 이상 지난 것을 쓴다. 한글 식물명 유럽갈매나무는 일반 명칭(G)", src="T+G")
t("콘두란고피", "Condurango Cortex", "피", [("콘두란고나무", "Marsdenia condurango")], "줄기껍질", ("박주가리과", "Asclepiadaceae"), "pregnane glycoside(고미성분)",
  {"pregnane glycoside(고미성분)": ["condurangoglycoside A·C·D₀", "condurangoside A·B", "sarcostin", "drevogenin-D", "marsdenin"], "기타": ["conduritol"]},
  [("타액·위액 분비를 촉진하고 lipase 기능을 높임(고미건위)", ""), ("Ehrlich 복수종양·Sarcoma 180에 항종양", "condurangoglycoside A₀·B₀·C₀·D₀"),
   ("골수성백혈병세포(M1)의 분화를 강력하게 유도", "cinnamoyl기를 가진 condurangoglycoside A")],
  "고미건위약 — 소화불량, 식욕부진(유동엑스로 만들어 염산레모네이드제에 배합)",
  "가루를 물로 냉침한 맑은 여액을 가열하면 혼탁해지고 식히면 다시 맑아짐(condurangoglycoside)",
  "덩굴성 목본, 남미 안데스 산맥 북부 원산(주산지 페루 등). 회갈색으로 질이 단단하고 특이한 방향이 있는 것이 좋다")
t("해동피", "Kalopanacis Cortex", "피", [("음나무", "Kalopanax pictus")], "줄기껍질", ("두릅나무과", "Araliaceae"), "triterpene saponin(kalopanaxsaponin)",
  {"triterpene saponin": ["kalopanaxsaponin A·B·I·K", "hederasaponin B", "pictoside A"], "lignan": ["liriodendrin"], "phenolic": ["syringin", "coniferin", "kalopanaxin A~C"]},
  [("Candida albicans·Cryptococcus neoformans의 성장 억제", "kalopanaxsaponin A·I"), ("물추출물이 열대열 말라리아 원충을 억제(in vitro)", ""),
   ("알칼리 가수분해로 얻은 α-hederin methyl ester가 염증반응을 억제하고 항관절염", "α-hederin methyl ester"),
   ("장내세균 대사로 생긴 kalopanaxsaponin A가 류머티스 관절염에 효과", "kalopanaxsaponin A"), ("혈중 콜레스테롤과 지질 수치를 낮춤(지질저하)", "kalopanaxsaponin A·hederagenin")],
  "수렴·진통약 — 살충·활혈, 류머티즘에 의한 근육마비·근육통·관절염, 옴, 타박상(붙임). 처방: 해동피산", "",
  "줄기에 못처럼 생긴 가시(길이 1~3 cm)가 있고 가시가 떨어진 자국은 노란색. MeOH 추출물 LD₅₀ 4,033 mg/kg로 독성이 비교적 낮다")
t("상엽", "Mori Folium", "엽", [("뽕나무", "Morus alba"), ("산뽕나무", "Morus bombycis")], "잎", ("뽕나무과", "Moraceae"), "flavonoid",
  {"flavonoid": ["isoquercitrin", "astragalin", "rutin", "quercetin"], "coumarin": ["scopolin", "skimmin"], "alkaloid(amino sugar)": ["1-deoxynojirimycin", "fagomine", "1,4-dideoxy-1,4-imino-D-arabinitol"],
   "기타": ["mulberroside F", "roseoside II"]},
  [("glucose uptake와 GLUT4 translocation을 늘려 혈당강하", ""), ("소장 α-glucosidase를 강하게 억제", "1-deoxynojirimycin·fagomine"),
   ("tyrosinase를 억제해 멜라닌 생성을 막는 미백작용", "mulberroside F"), ("새로 난 잎 추출물이 티푸스균·포도상구균 증식을 억제", "")],
  "해열·진해·명목약 — 감기, 기침, 두통, 안과질환, 각기, 수종", "MeOH 추출액 TLC, UV 254 nm에서 rutin 표준액과 같은 반점",
  "상백피(뽕나무 뿌리껍질)와 같은 식물의 잎. 질소함유당류가 glycosidase를 억제한다")

# 화·목류 (교재 615–672쪽; 고목·목통은 요약집에 있음)
SL = "화·목"
t("감국", "Chrysanthemi Indici Flos", "화", [("감국", "Chrysanthemum indicum")], "꽃(두상화)", ("국화과", "Compositae"), "flavonoid(acacetin)·sesquiterpene",
  {"flavonoid": ["acacetin", "acacetin-7-O-β-D-galactopyranoside"], "sesquiterpene": ["arteglasin A", "chrysetunone", "tunefulin"], "기타": ["chrysindin A~D", "chrysanthemin"]},
  [("해열작용과 모세혈관 저항성 증가", ""), ("물추출물이 관상동맥 혈류를 늘리고 EtOH 추출물이 혈압을 내림", ""),
   ("통풍과 관련된 xanthine oxidase 활성 억제(MeOH 추출물)", ""), ("aldose reductase 활성 억제", "flavone 배당체"),
   ("2,4-dinitrochlorobenzene으로 유도한 아토피성 피부염에 효과", "")],
  "해열·해독·진통·소염약 — 감기, 발열, 두통, 목적종통(눈이 붉게 붓고 아픔), 어지러움. 동맥경화·고콜레스테롤혈증에 금은화와 배합, 차로도 씀. 처방: 국화다조산·국화산",
  "가루를 EtOH와 가열한 여액에 Mg 가루와 HCl → 적자색(flavonoid)",
  "지름 0.3~3 cm의 두상화로 설상화는 1줄·노란색, 관상화는 진한 노란색. 특유한 향기가 있고 맛은 쓰다. sesquiterpene lactone류가 알러지를 일으키기도 한다")
t("금은화", "Lonicerae Flos", "화", [("인동덩굴", "Lonicera japonica")], "꽃봉오리 또는 막 피기 시작한 꽃", ("인동과", "Caprifoliaceae"), "phenolic(chlorogenic acid)·iridoid",
  {"phenolic compound": ["chlorogenic acid", "isochlorogenic acid"], "iridoid": ["loganin", "secologanin", "sweroside"],
   "flavonoid": ["luteolin", "lonicerin", "luteoloside", "ochnaflavone(biflavonoid)"], "triterpenoid saponin": ["hederagenin", "loniceroside A~C"]},
  [("알코올추출물이 장티푸스균·녹농균·대장균·황색포도상구균 등의 성장을 억제(항세균)", ""), ("influenza 감염 동물에 투여하면 증상이 호전(항바이러스)", "chlorogenic acid"),
   ("croton oil로 유도한 귀 부종 억제(항염증)", "loniceroside C"), ("phospholipase A₂ 활성 억제", "ochnaflavone"),
   ("dextran sulphate sodium으로 유도한 결장염에 효과", "")],
  "해열·해독약 — 감기 초기의 발열, 옹종(종기). 검게 구운 것은 지혈약, 민간에서는 버섯 중독 해독약. 처방: 은교산",
  "70% EtOH 추출액 TLC, UV 365 nm에서 Rf 0.3 부근 chlorogenic acid 반점",
  "인동덩굴의 잎과 덩굴성 줄기는 인동(Lonicerae Caulis et Folium, loganin 0.1% 이상)이라 한다. 줄기·잎이 5.0% 이상 섞이면 안 된다. 연한 갈색 털이 빽빽하고 수술 5개, 맛은 담담하고 약간 쓰다")
t("선복화", "Inulae Flos", "화", [("금불초", "Inula japonica"), ("구아선복화", "Inula britannica")], "꽃", ("국화과", "Compositae"), "sesquiterpene lactone",
  {"sesquiterpene lactone": ["britannilactone", "1-O-acetylbritannilactone", "inulicin", "ergolide", "bigelovin", "8-epi-helenalin"],
   "dimeric sesquiterpene lactone": ["japonicone A~T"], "flavonoid": ["patuletin", "patulitrin", "nepitrin", "axillarin"], "기타": ["taraxasterol", "taraxasteryl acetate"]},
  [("진해·거담작용과 이뇨작용", ""), ("interferon-γ 생산을 억제해 면역학적으로 유도한 간염을 예방", ""),
   ("glutamate로 유도한 대뇌피질 세포괴사를 막음(뇌신경세포 보호)", "patuletin·axillarin"),
   ("NF-κB를 억제해 iNOS·COX-2 발현을 막음(항염증)", "ergolide")],
  "건위·거담·진해·이뇨약", "가루의 EtOH 여액에 Mg-HCl → 홍색, 물 여액에 FeCl₃ → 남색",
  "납작한 구형 두상화, 총포편이 기와모양으로 배열하고 흰 융모로 덮여 있다. 3~9 g을 주머니에 싸서 달인다(포전). 한글 식물명 금불초는 일반 명칭(G)", src="T+G")
t("원화", "Genkwa Flos", "화", [("팥꽃나무", "Daphne genkwa")], "꽃봉오리", ("팥꽃나무과", "Thymelaeaceae"), "flavonoid(genkwanin)·diterpenoid",
  {"flavonoid": ["genkwanin", "3'-hydroxygenkwanin", "apigenin", "luteolin"], "biflavonoid(spirobiflavonoid)": ["genkwanol A~C"],
   "diterpenoid": ["genkwadaphnin", "yuanhuadine"], "lignan": ["zuonin B"]},
  [("체내의 물을 몰아내는 축수작용(사하·이뇨) — 감수·대극과 비슷하며 주로 상부 흉협의 수분을 내보냄", ""),
   ("폐렴구균·연쇄상구균·인플루엔자간균의 성장 억제", ""), ("사람 폐암 세포주의 증식을 억제", "yuanhuadine"),
   ("ERK1/2·JNK 경로를 거쳐 LPS 유도 염증을 억제", "zuonin B")],
  "준하·이수·거담약 — 흉수·복수 등 수종, 살충, 욕창. 처방: 십조탕",
  "EtOH 여액에 1% FeCl₃ → 곧 짙은 녹색 침전, Mg 가루와 HCl → 붉은색",
  "genkwanol A~C는 원화에서 처음 발견. 독이 많고 약성이 강해 법제하지 않거나 과량이면 심한 설사·복통. 허약자·임부 금기. 냄새가 약간 있고 맛은 맵고 아리다. 식초로 볶아(초초) 쓰기도 한다")
t("형개", "Schizonepetae Spica", "화", [("형개", "Schizonepeta tenuifolia")], "이삭(꽃이삭)", ("꿀풀과", "Labiatae"), "정유(menthone·pulegone)",
  {"정유": ["(+)-menthone", "(-)-pulegone", "(-)-isomenthone", "(+)-limonene"], "sesquiterpenoid": ["caryophyllene", "β-elemene", "β-humulene"],
   "flavonoid": ["apigenin 7-O-glucoside", "luteolin", "hesperidin", "diosmetin"], "monoterpene glycoside": ["schizonepetoside A~C"]},
  [("발한으로 체온을 내림(해열)", ""), ("결핵균의 성장 억제", ""), ("검게 태운 형개의 지용성 분획이 혈액응고를 촉진해 지혈", ""),
   ("초산으로 유도한 통증을 억제(진통)", "(+)-menthone"), ("혈관투과성 억제(항염증)", "(-)-pulegone")],
  "발한·해열·진경·구풍약 — 감기 처방, 피부질환·소염배농 처방, 산후 중풍, 혈변, 자궁출혈. 처방: 형개연교탕",
  "증류한 유액에 2,4-dinitrophenylhydrazine → 등적색 침전(aldehyde·ketone)",
  "꽃이 피면 (-)-pulegone이 줄고 (+)-menthone이 는다. 입에 넣으면 약간 시원한 느낌. 오래 끓이지 않으며 지혈에는 검게 구워 쓴다")
t("백단향", "Santali Albi Lignum", "목", [("백단", "Santalum album")], "나무줄기의 심재", ("단향과", "Santalaceae"), "sesquiterpene 정유(santalol)",
  {"정유(sesquiterpene)": ["α-santalol", "β-santalol", "teresantalol", "α·β-santalene", "santalic acid"], "flavonoid": ["vitexin", "isovitexin"],
   "lignan": ["bilagrewin", "(-)-syringaresinol", "(-)-secoisolariciresinol"]},
  [("피부암 예방 효과", "α-santalol"), ("간의 GST 활성을 높여 암예방작용", ""), ("HSV-1·2의 복제를 억제(바이러스를 죽이지 않고 숙주세포 독성도 없음)", "백단유"),
   ("Helicobacter pylori에 항균작용", "sesquiterpene"), ("백색포도상구균은 억제하나 대장균에는 작용 없음", "")],
  "건위약 — 흉복부 동통, 구토. 현재는 주로 향수 원료인 백단유의 제조 원료",
  "정유를 Indian sandalwood oil과 TLC, vanillin-H₂SO₄ 가열 → 청록색 반점",
  "정유 1.6~6.0%, 그중 santalol이 약 90%. 가로 자른 면에 기름자국이 선명하고 태우면 향기가 더 진해지며 맛은 맵다. 오스트레일리아산 S. spicatum의 정유(Swan River Sandal oil)를 백단유 대용으로 쓴다")
t("자단향", "Santalini Lignum Rubrum", "목", [("자단", "Pterocarpus santalinus")], "나무줄기의 심재", ("콩과", "Leguminosae"), "색소(santalin)·isoflavonoid",
  {"색소": ["santalin A", "santalin B", "santalin AC", "santalin Y"], "isoflavonoid": ["6-hydroxy-7,2',4',5'-tetramethoxyisoflavone", "pterolinus F~J"],
   "chalcone": ["isoliquiritigenin"], "lignan": ["savinin", "calocedrin"]},
  [("TNF-α 생산과 T 세포 증식을 억제(항염증)", "savinin"), ("EtOH 추출물이 황색포도상구균·대장균 성장 억제", ""), ("당뇨 동물의 혈당을 glibenclamide보다 효과적으로 낮춤(정상 동물은 그대로)", ""),
   ("항궤양작용, Helicobacter pylori 억제", "")],
  "지혈·진통약 — 창상 출혈, 곽란. 처방: 자단향탕",
  "물에는 붉은색이 녹아 나오지 않고 EtOH에는 붉은 색소가 녹아 나옴, ether에는 등황색 색소가 녹고 녹색 형광",
  "적갈색이고 방향이 강한 것이 좋다. 맛은 없다. 접촉성 알러지·결막 자극을 일으킬 수 있고, 고름이 이미 터졌거나 많은 경우 금기")
t("소목", "Sappan Lignum", "목", [("소목", "Caesalpinia sappan")], "심재", ("콩과", "Leguminosae"), "homoisoflavonoid(brazilin)",
  {"homoisoflavonoid": ["brazilin", "hematein", "protosappanin A·E", "sappanone A", "4-O-methylsappanol"], "chalcone": ["sappanchalcone", "3-deoxysappanchalcone"],
   "flavonoid": ["quercetin", "rhamnetin"], "lactone": ["brazilide A"]},
  [("적출심장의 수축력 증가(심장기능이 쇠약할 때 현저)", ""), ("혈관내피세포의 NO 생성 증가", "brazilin"),
   ("단핵구가 혈관내피에 붙는 것을 막아 동맥경화 개선", "hematein"), ("MRSA에 항균, 수침액이 디프테리아균·이질간균 등 억제", ""),
   ("strychnine·cocaine의 중추흥분에 길항(중추신경 억제)", "수침액")],
  "구어혈·항염증·통경·진통약 — 생리불통, 복통, 월경부조, 타박상. 염료로도 많이 씀. 처방: 팔리산",
  "EtOH 여액에 NaOH 시액 → 진한 붉은색",
  "소량에서 작은 동물에 구토·사하·최면, 대량에서 마취작용으로 사망할 수 있다. 임부·설사하는 경우 금기, 어혈 없는 빈혈에 부적합. 변재가 3.0% 이상 섞이면 안 된다")
t("조구등", "Uncariae Ramulus cum Uncus", "목", [("화구등", "Uncaria sinensis"), ("조구등", "Uncaria rhynchophylla")], "가시가 달린 어린 가지", ("꼭두서니과", "Rubiaceae"), "(oxy)indole alkaloid(rhynchophylline)",
  {"oxindole alkaloid": ["rhynchophylline", "isorhynchophylline", "corynoxeine", "isocorynoxeine"], "indole alkaloid": ["hirsutine", "hirsuteine", "geissoschizine methyl ether"],
   "indole alkaloid glucoside": ["cadambine"], "phenolic compound": ["epicatechin", "catechin", "procyanidin B-1"]},
  [("운동마비·호흡억제를 일으킴(진정·진경)", "rhynchophylline"), ("kainic acid로 유도한 간질발작에 항경련", ""),
   ("5-HT1A 수용체 작동약, 5-HT2A/2C 수용체 길항약", "geissoschizine methyl ether"), ("혈관 확장·심장 억제로 혈압강하, 심박수 감소", "hirsutine·dihydrocorynantheine"),
   ("Ca²⁺ 유입을 막아 glutamate 유도 소뇌과립세포 손상을 보호", "")],
  "해열·진정·진경약 — 고혈압 두통·현기증, 뇌동맥경화, 소아경련, 소아 야제(밤에 욺). 처방: 조등산",
  "MeOH 추출 잔류물의 여액을 여지에 떨어뜨리고 Dragendorff 시액 → 황적색(alkaloid)",
  "짧은 가지에 낚시바늘 모양으로 구부러진 가시 2개가 마주난다. 혈압강하 성분이 열에 약해 20분 이상 끓이면 일부 파괴되므로 나중에 넣어 오래 달이지 않는다. 중국은 조구등 U. rhynchophylla 등을 쓴다")
t("침향", "Aquilariae Lignum", "목", [("침향나무", "Aquilaria agallocha")], "수지가 침착된 수간목", ("팥꽃나무과", "Thymelaeaceae"), "sesquiterpenoid(agarofuran)·chromone",
  {"sesquiterpenoid": ["α-agarofuran", "agarospirol", "agarol", "dihydroagarofuran", "10-epi-γ-eudesmol"],
   "2-(2-phenylethyl)chromone": ["flindersiachromone", "6,8-dihydroxy-2-(2-phenylethyl)chromone"], "coumarinolignan": ["aquillochin"]},
  [("결핵균의 성장을 완전히 억제, 티푸스균에도 강한 항균", ""), ("침향+측백엽(침백산)을 자기 전에 먹으면 기관지 천식에 유효", ""),
   ("비만세포의 histamine 유리를 억제해 과민반응 억제(물추출물)", "")],
  "진정·해독·건위약 — 히스테리, 기체, 천식, 신장쇠약. 고급 향료 재료",
  "", "히말라야 원산, 중국은 백목향 A. sinensis의 수간목을 쓴다. 흑갈색 수지를 함유하고 불 속에 넣으면 상쾌한 향을 내며 탄다. 맛은 쓰다. 달일 때 뒤에 넣는다. 침백산 적응증 '천식'은 OCR이 깨져 추정(G)", src="T+G")

# 기말·교재 추가: 약리·용도가 서로 겹쳐 오답으로 쓰면 복수 정답이 될 수 있는 묶음(⑥⑦에서 서로 오답으로 안 씀)
OVERLAP = [{"동록유", "박하유", "장뇌", "테레빈유", "유칼리유"}, {"유칼리유", "장뇌", "정향유"}, {"계피유", "오렌지유", "동록유", "박하유"},
           {"천연규산알루미늄", "카올린"}, {"오배자", "명반"}, {"주사", "영사"}, {"우황", "웅담"}, {"동충하초", "영지", "복령"},
           {"밀전분", "옥수수전분"},
           {"사인", "소두구", "백두구", "초과", "초두구", "익지"},
           {"구기자", "여정실", "용안육"}, {"사군자", "오매"}, {"우방자", "연교"}, {"용안육", "여지핵"},
           {"지실", "진피", "청피", "등피", "지각", "귤핵"}, {"등피", "시라자", "회향", "지실"}, {"지구자", "여정실"},
           {"구절초", "대계", "소계"}, {"대계", "소계"}, {"상기생", "삼백초"},
           {"자소엽", "향유"}, {"애엽", "청호", "인진호"}, {"어성초", "삼백초"}, {"용아초", "대계", "소계"}, {"포공영", "인진호"}, {"익모초", "육종용"}, {"자소엽", "향유", "사향초", "박하", "광곽향"},
           {"애엽", "포공영"}, {"육종용", "자소엽", "구절초"},
           {"영란", "해총", "디기탈리스엽"}, {"월귤엽", "우바우르시"}, {"측백엽", "용아초", "대계", "소계"}, {"측백엽", "해총"},
           {"카스카라사그라다피", "프랑굴라피", "센나엽"}, {"고련피", "천련자", "석류피", "사군자", "용아초"}, {"석류피", "저근백피", "용아초", "측백엽"},
           {"해동피", "오가피", "백선피"}, {"상엽", "상백피"}, {"콘두란고피", "당약", "키나피", "황백"}, {"목단피", "익모초"}, {"고련피", "저근백피", "해동피", "키나피", "감다"},
           {"백단향", "자단향"}, {"자단향", "소목"}, {"감국", "금은화", "연교", "하고초"}, {"감국", "조구등", "하고초"}, {"형개", "자소엽", "향유", "박하", "카모밀라"},
           {"소목", "홍화", "목단피", "익모초", "사프란"}, {"원화", "카스카라사그라다피", "프랑굴라피", "센나엽"}, {"침향", "백단향", "정향", "신이"}, {"선복화", "감국", "카모밀라"}, {"원화", "침향"}]  # 화·목: 같은 심재 색소, 콩과 심재, 해열해독, 혈압강하, 발한, 구어혈통경, 사하, 방향 건위, 국화과, 팥꽃나무과  # 피: 사하, 구충, 수렴지사, 류머티즘, 같은 식물, 고미건위, 구어혈, 항말라리아  # 엽: 강심이뇨, arbutin 요로방부, 지혈, 거담  # 전초 2: 같은 균 항균, hexobarbital 수면 연장  # 중간 교재 추가: 생강과 방향성 건위약끼리

GROUPS = ["과실", "전초", "엽", "피", "화", "목", "수지", "은화", "동물", "유지", "정유", "탄수", "광물"]
GNAME = {"과실": "과실류", "전초": "전초류", "엽": "엽류", "피": "피류", "화": "화류", "목": "목류",
         "수지": "수지·엑스·유액류", "은화": "은화식물류", "동물": "동물류", "유지": "유지류", "정유": "식물정유류", "탄수": "탄수화물류", "광물": "광물류"}
TERM = {g: ("중간" if i < 6 else "기말") for i, g in enumerate(GROUPS)}
