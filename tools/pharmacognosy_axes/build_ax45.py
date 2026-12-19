# ④ 라틴 생약명 → 성분·효능 묶음 / ⑤ 효능 → 성분 덱 생성.
# 사용: python3 build_ax45.py   (출력: out/ax4, out/ax5)
# 근거: SPEC.md 의 자료만 쓴다 — study-quiz 창작 축 덱(final-ax-use/sp/notuse/comp), 카드 덱(final-w*-card-*),
#       족보 덱(pharmacognosy-refine/final-ex-*), 노트(study-system/notes/생약학), origin_data.D, fam_order.json
import json, os, re, random, sys, glob
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from origin_data import D

# ════════ 데이터 ════════
# ④·⑤ 데이터. 모든 항목은 카드 덱(final-w*-card-*)의 성분·약리·응용, 효능 축(final-ax-use/sp/notuse),
# 성분 축(final-ax-comp), 족보(final-ex-*)에서 옮김. extras = "효능|관련 성분(카드에 적힌 경우만)".
E = {}
def e(d, rep, eff, extras=(), neg=(), link="", flag=False, negnote=""):
    E[d] = dict(rep=rep, eff=eff, extras=list(extras), neg=list(neg), link=link, flag=flag, negnote=negnote)

# 콩과
e("갈근", "puerarin", "해열·발한·진경(감기약, 갈근탕)",
  ["해열·진경(papaverine의 1/3)|daidzein", "혈당강하|puerarin", "알코올섭취억제|daidzin·daidzein·puerarin",
   "뇌·심장 혈류 증가(편두통·협심증·고혈압)|isoflavonoid", "간세포 보호·항혈전|"],
  link="puerarin = 갈근 대표·지표 성분(혈당강하·알코올섭취억제). 진경은 daidzein")
e("갈화", "tectorigenin", "숙취(주독) 해소",
  ["갈증 해소|", "항비만·항지방간|isoflavone", "탈모 억제(5α-reductase 억제)|"],
  neg=["진해·거담", "지혈", "사하"], link="갈화해성탕 = 숙취 해소(족보 2025-2). 칡의 꽃 → tectorigenin, 칡의 뿌리(갈근) → puerarin")
e("감초", "glycyrrhizin", "해독·약효 조화",
  ["부신피질호르몬 유사·항염증·항알러지|glycyrrhizin·glycyrrhetic acid", "항궤양·위액분비 억제|flavonoid 분획",
   "진경|isoliquiritigenin", "간보호·항바이러스|glycyrrhizin"],
  neg=["혈압강하", "이뇨(부종 해소)", "사하"], link="독성 약물의 독성을 줄이고 여러 생약의 약효를 조화. glycyrrhizin = 감미·부신피질호르몬 유사(족보)",
  negnote="glycyrrhizin 과량 → 부종·고혈압(가성 알도스테론증) — 오히려 반대 방향(족보 2020-2·2025-2)")
e("고삼", "matrine", "해열·고미건위",
  ["살충·항원충(nicotine 유사, 가축 피부질환 외용)|matrine", "항부정맥|flavonoid·총 alkaloid·sophocarpine",
   "항진균|maackiain", "항암|matrine·oxymatrine", "이뇨|", "백선·습진 외용|"],
  neg=["진해", "거담", "지혈"], link="족보 2023-2 '해열작용', 2024-1 '해열·고미건위'(진해·거담 아님). 효능 축은 살충·구충으로 분류")
e("데리스근", "rotenone", "농업용 살충제",
  ["살충(미토콘드리아 NADH dehydrogenase 저해)|rotenone"], link="rotenone이 접촉·흡입으로 작용 → 호흡중추 마비")
e("황기", "formononetin", "지한(도한·자한)",
  ["강장(소아 키 성장·노인 강장, 보중익기탕)|", "estrogen 유사|calycosin", "면역증강|추출물", "이뇨·혈압강하|",
   "급만성 신염|", "간장 보호·항염증·항암|"], link="족보: 소아 키 성장·노인 강장(보중익기탕), 급만성 신염 → Astragali Radix")
e("결명자", "chrysophanol", "명목(눈을 밝게)",
  ["완하·이뇨|", "혈압강하·콜레스테롤 저하|", "항균(피부진균)|", "간세포 보호|naphthalene 배당체"])
e("백편두", "lablab saponin I", "식중독(조육 중독) 해독",
  ["이뇨|", "비위허약·식욕부진|"], link="대표 성분은 성분 축에 없어 카드 성분(lablab saponin I)을 씀")
e("보골지", "psoralen", "백반증(멜라닌 생성 촉진)",
  ["관상동맥 확장|", "자궁출혈 억제|", "탈모·조갑진균증|", "항균·뼈 보호|"],
  neg=["멜라닌 생성 억제(미백)", "진해·거담", "사하"], link="psoralen 광감작 → 멜라닌 생성 촉진(족보 2020-2·2022-2·2025-2)")
e("카라발두", "physostigmine", "초기 녹내장(동공 수축·안압 저하)",
  ["근무력증|physostigmine", "수술 후 장마비|physostigmine", "atropine·curare·strychnine 중독 해독|"],
  neg=["뇌졸중", "산동(동공 확대)", "부교감신경 차단"], link="physostigmine = 콜린에스터라제 억제 → 부교감신경 흥분")

# 산형과
e("강활", "nodakenin", "감기 두통·몸살",
  ["진통·항염증|notopterol", "COX 억제|phenylethyl ferulate", "5-LOX 억제|falcarindiol", "항알러지|",
   "항암|oxypeucedanin", "중풍 언어장애·골절 산통|"])
e("당귀", "decursin", "구어혈·보혈(빈혈·월경통)",
  ["진정·진통·진경|decursin·decursinol", "항암|decursinol·decursinol angelate", "뇌세포 보호|decursinol",
   "멜라닌 생성 억제·항알러지|", "부인과 질환(냉증·갱년기장애)|"],
  neg=["지한", "최토", "사하"], link="족보 2023-2·2024-1 당귀 적응증 = 구어혈. 참당귀 = decursin(pyranocoumarin)")
e("일당귀", "ligustilide", "보혈·강장·진통·진정",
  ["항 acetylcholine·항천식·진정|ligustilide", "면역(B·T 림프구 활성·항보체)|다당류(arabinogalactan)", "항암|다당류",
   "뇌신경세포 보호|falcarindiol"], link="일당귀 = phthalide(ligustilide), 참당귀 = decursin")
e("방풍", "hamaudol", "발한·해열(감기 두통)",
  ["진통|chromone(hamaudol·divaricatol·ledebouriellol)", "면역증강·항바이러스|saposhnikovan", "관절통·사지경련·파상풍|",
   "항종양|panaxynol", "혈소판 응집 억제|"])
e("백지", "oxypeucedanin", "치통·두통(해열·진통)",
  ["백반증 개선(광감작, PUVA)|psoralen·8-methoxypsoralen", "백내장 개선(aldose reductase 저해)|byakangelicin",
   "항염증(COX-2 억제)|imperatorin", "중추신경 흥분|phellopterin", "유방염·여드름(항미생물)|"])
e("시호", "saikosaponin a·d", "간세포 보호",
  ["해열|", "진정·진통|saikosaponin b·c(진통)", "항염증·항궤양|saikosaponin a·d·bupleuran", "면역증강|", "감기·기관지염·기침|"],
  neg=["혈압 상승", "지혈", "사하"], link="saikosaponin → CCl₄ 간독성 억제(간세포 보호)")
e("전호", "praeruptorin A·B", "거담·해열(감기 기침·천식)",
  ["관상동맥 혈류량 증가|praeruptorin C·E", "항알러지|praeruptorin A·B", "항암|deoxypodophyllotoxin·falcarindiol",
   "다제내성 회복|khellactone", "진정|"])
e("천궁", "ligustilide", "월경통·빈혈(부인과 질환)",
  ["진경·진정|ligustilide·cnidilide·senkyunolide", "혈관확장·혈압강하|", "혈류 개선|", "뇌세포 보호|falcarindiol",
   "면역증강|cnidirhan"], neg=["혈압 상승", "지혈", "사하"])
e("해방풍", "falcarindiol", "발한·해열·진통·진해(방풍 대용)",
  ["감기·두통·관절통|"], flag=True)

# 박과
e("괄루근", "trichosanthin", "해열·지갈(구갈)",
  ["항암(리보솜 불활성)|trichosanthin", "항 HIV-1|trichosanthin", "혈당강하|trichosan A~E",
   "멜라닌 억제(tyrosinase 저해)|cucurbitacin", "인후 종통·젖 분비|"],
  link="trichosanthin은 유산 유도 → 임부 금기(족보)")
e("괄루인", "karounidiol", "진해·거담·완하(마른기침·변비)",
  ["완하|지방유", "항암|karounidiol"])

# 초롱꽃과
e("길경", "platycodin D", "거담·진해(기침·기관지염)",
  ["배농(화농성 질환·인후통)|", "진통·소염|platycodin D", "혈당강하·콜레스테롤 저하·항지방간|"],
  link="거담 = saponin이 위점막 자극 → 기관지 분비 촉진")
e("당삼", "8β-hydroxyasterolid", "강장(비위허약·설사·피로)",
  ["조혈|", "강심(PDE 억제)|", "건위·위궤양 보호|", "혈압강하|", "면역조절|다당류"],
  neg=["최토", "살충", "사하"], link="대표 성분은 성분 축에 없어 카드 성분(8β-hydroxyasterolid)을 씀. 족보 2024-1·2025-2 강장약 = 당삼")

# 마타리과
e("길초근", "valerenic acid", "진정·항불안(히스테리·심계항진)",
  ["진정|kessylglycol diacetate", "항불안|valerenic acid", "항우울|α-kessyl alcohol", "진경·구풍|"],
  neg=["각성(중추 흥분)", "지혈", "사하"], link="족보 2025-2 길초근 효능 = 진정제. 진정 = kessylglycol diacetate, 항불안 = valerenic acid")

# 꿀풀과
e("단삼", "tanshinone IIA", "협심증(관상동맥 확장)",
  ["활혈·조경(월경부조)|", "간세포 보호|물추출물", "뇌세포 보호|salvianic acid A·tanshinone IIA",
   "알코올섭취억제|miltirone", "HIV-1 integrase 억제|lithospermic acid", "항암|tanshinone 유도체"],
  neg=["지한", "진해·거담", "사하"],
  link="족보 2025-2 단삼 적응증 = 협심증. 카드: 관상동맥 확장은 tanshinone I·IV·cryptotanshinone, tanshinone IIA는 뇌세포 보호(자료마다 다름: 성분 축 대표 성분은 tanshinone IIA)")
e("한속단", "acteoside", "강장·진통·소염(요통·타박·골절)",
  ["항알러지(histamine·IL-1β 분비 억제)|", "통증 완화·항염증|"])
e("황금", "baicalin", "소염·해열(습열성 황달·장염 등)",
  ["해열|baicalein", "이담|baicalin·baicalein(wogonin은 없음)", "진정(benzodiazepine 수용체)|oroxylin A·wogonin",
   "죽상동맥경화 방지·혈압강하|baicalein", "태동불안|", "간세포 보호|wogonin"])

# 대극과
e("대극", "ingol", "이뇨·준하(수종·흉만)",
  ["사하|ether·열탕 추출물", "HIV-1 integrase 억제|flavonol glycoside gallate", "암세포독성|diterpenoid", "항진균|tannin"],
  link="감초와 같이 쓰면 독성↑, 임부 금기(족보 2022-2·2023-2·2024-1)")
e("파두", "phorbol ester", "완고한 변비(준하제)",
  ["준하(소장 평활근 직접 작용)|croton oil", "동상 예방(피부 자극)|croton oil"],
  link="phorbol ester(TPA)는 발암 촉진제, 준하는 croton oil")

# 두릅나무과
e("독활", "kaurenoic acid", "발한·구풍·진통(관절통)",
  ["진통·진정·혈관수축|", "항염증·항천식|kaurenoic acid 등", "신경보호|oleanolic acid", "연골보호|"])
e("삼칠", "notoginsenoside R₁", "지혈",
  ["관상동맥 확장(협심증)|", "혈전용해(t-PA 증가)|notoginsenoside R₁", "심근 보호·항혈전·항부정맥|trilinolein",
   "간·위·신장 보호|", "estrogen 유사·골형성 촉진|ginsenoside Rg₁"],
  link="지혈은 알코올 추출물(성분 지정 없음). notoginsenoside R₁은 오히려 t-PA↑ 혈전용해")
e("인삼", "ginsenoside Rb₁", "자양강장",
  ["중추 억제|Rb군", "중추 흥분|Rg군", "혈당강하|총 saponin·Rb₂·panaxan", "항암|protopanaxatriol·Rh₂",
   "면역증강|다당류", "건위(소화불량·식욕부진)|"])

# 국화과
e("목향", "costunolide", "방향성 건위",
  ["담즙 분비 촉진·스트레스 위궤양 예방|costunolide", "항궤양|saussureamine", "항균|정유", "구충|추출물",
   "항 HBV|costunolide", "혈압강하(Ca²⁺ 길항)|"])
e("백출", "atractylon", "안태(임신 유지)",
  ["방향성 건위(스트레스 위궤양 예방)|atractylon", "이뇨·지한|atractylon", "진정·혈당강하|", "면역증강·간보호|"],
  neg=["강압(혈압강하)", "지혈", "고미건위"], link="족보 2023-2·2024-1 백출 효능 = 안태·방향성 건위")
e("창출", "β-eudesmol", "방향성 건위(위내정수)",
  ["건위·이뇨|β-eudesmol·hinesol", "진경·진정|β-eudesmol", "발한·정장|", "항염증·혈당강하·방부|"],
  neg=["지혈", "고미건위", "안태"], link="족보 2024-1 창출 용도 = 방향성 건위제")

# 미나리아재비과
e("백두옹", "pulsatilloside A~C", "열성 하리(이질)",
  ["아메바성 적리균 억제|전제·saponin", "트리코모나스 살충|", "항암|deoxypodophyllotoxin·pulsatilla saponin D",
   "코피·치질 출혈|", "기억력 개선|"], link="항원충 작용은 전제·saponin")
e("부자", "aconitine", "진통·강심·강장(신진대사 항진)",
  ["강심|higenamine·coryneine", "진통(mesaconitine > aconitine > hypaconitine)|mesaconitine", "항염증|aconitine류·ignavine",
   "혈당강하|aconitan A", "사지관절 마비·허약체질 복통·설사|"],
  neg=["해열", "진해·거담", "사하"], link="강심 = higenamine(족보 2022-2), 진통 = mesaconitine이 가장 강함")
e("천오", "aconitine", "진통·진경(찬 기운으로 인한 통증·저림)",
  ["강심·일시적 혈압강하|aconitine", "부종 억제|", "모르핀 의존 억제(κ-opioid receptor)|"])
e("초오", "aconitine", "진통·강심(부자와 같은 용도)",
  ["발모 촉진(Wnt/β-catenin)|"])
e("위령선", "", "목에 걸린 생선가시(골연화)",
  ["통풍(요산 용해)|", "신경통·류머티스(거풍습)|", "항진균(피부진균)|", "항당뇨(β세포 보호)|"],
  neg=["월경불순(부인과)", "진해·거담", "안태"], link="식초 추출물이 생선뼈를 연화")
e("승마", "cimigenol", "갱년기 증상",
  ["해열·진통|isoferulic acid·ferulic acid", "진경|visamminol·visnagin", "중추 억제|cimifugin", "항염증|isoferulic acid",
   "탈항·자궁하수|", "감기 두통·인후통|"],
  link="카드: 갱년기 증상 = cycloartane(cimigenol 등). 성분 축 대표 성분 cimifugin(chromone)은 중추 억제")
e("황련", "berberine", "세균성 설사(지사)",
  ["항균(장내 유해균·적리균·콜레라균)|berberine", "소염성 고미건위|", "중추 억제·항염증|",
   "혈압강하·담즙 분비·콜레스테롤 저하|berberine"],
  neg=["항말라리아", "진해·거담", "사하"], link="berberine 약리가 아닌 것 = 항말라리아(족보 2024-1·2025-2, 항말라리아는 quinine)")
e("히드라스티스근", "hydrastine", "자궁출혈·월경과다 지혈",
  ["혈관수축|hydrastine(hydrastinine이 더 강함)", "항미생물|berberine", "살균성 고미건위|", "항부정맥·기관지 확장|"],
  neg=["혈관 확장", "진해·거담", "사하"], link="족보 2024-1 = 혈관수축·자궁지혈·항미생물·고미건위")

# 박주가리과·백부과·원지과·쥐방울덩굴과·산토끼꽃과·녹나무과
e("백미", "atratoside", "해열·이뇨(열병 발열·사지 부종)",
  ["항암·항염증(NF-κB 억제)|glaucogenin C 배당체", "기억력 개선(AChE 억제)|pregnane glycoside"])
e("백부근", "stemonine", "진해·살충(백일해·폐결핵, 회충·요충)",
  ["이 살충(피부 자극 없음)|EtOH 추출물·alkaloid", "진해(호흡중추 흥분성 감퇴)|alkaloid",
   "항세균·항진균(결핵균 등)|", "항암제 내성 감소(P-gp 저해)|stemofoline"])
e("세네가", "senegin I~IV", "거담·진해(기관지염·폐렴)",
  ["이뇨|", "혈당강하|senegin II·III", "항남성호르몬|hydroxyxanthone", "항암·혈관신생 억제|saponin"])
e("원지", "onjisaponin", "자극성 거담(거담·진해)",
  ["소염|", "진정(수면 연장)|onjisaponin", "기억력 개선·뇌세포 보호(NGF 증가)|onjisaponin",
   "항우울|tenuifoliside A·disinapoylsucrose", "자궁 수축|"],
  neg=["혈압 상승", "지혈", "사하"], link="족보 2023-2·2024-1 원지 주된 효능 = 거담·진해·소염·진정")
e("세신", "methyleugenol", "해열·진통·진해(감기·축농증)",
  ["국소마취·진정|", "항알러지(5-LOX 억제)|elemicin 등", "강심·혈관확장|", "암세포독성|aristolactam III", "살충(집파리)|"])
e("속단", "loganin", "강장·진통(요통·골절·태동불안)",
  ["배농·지혈|", "유즙분비 촉진·조직재생 촉진|", "신경보호|총 saponin", "면역조절|다당류"])
e("오약", "linderane", "방향성 건위·진통(하복부 팽만 통증)",
  ["장 연동 촉진(배기탕)|", "prolyl endopeptidase 억제|linderene 등", "항류머티스|총 alkaloid", "미백(tyrosinase 억제)·구충|",
   "월경통·설사·구토|"])

# 용담과
e("용담", "gentiopicroside", "고미건위",
  ["위액 분비·위 운동 촉진|gentiopicroside", "해열|", "항염증|gentiopicroside", "간 보호|"],
  neg=["항부정맥", "진해", "사하"], link="족보 2023-2 용담 약리 = 건위·해열·항염증(항부정맥 아님)")
e("겐티아나근", "gentiopicrin", "고미건위(식욕부진·소화불량)",
  ["타액·소화액 분비 촉진(고미 강장)|amarogentin 등 쓴맛 성분", "중추 억제·위액 분비 촉진|swertiamarin"],
  link="위궤양·십이지장궤양에는 쓰지 않음")
e("진교", "gentianine", "해열·진통·이뇨(급만성 관절류머티즘)",
  ["항염증(관절염)|gentianine", "항진균·항세균|", "혈당 증가·혈압강하|gentianine", "황달·사지 마비|"],
  link="성분 축 대표 성분은 gentiopicroside(용담과 같음). 카드에서 효능과 이어지는 것은 gentianine")

# 비름과·생강과·석죽과
e("우슬", "inokosterone", "통경·구어혈(월경불순)",
  ["관절통(요슬 동통)|", "이뇨|", "항염증(관절염)|", "자궁 수축|", "혈당강하·진통|", "모기 살충|saponin"])
e("울금", "curcumin", "이담(담즙 분비)·황달",
  ["간세포 보호|", "혈소판 응집 억제|", "소염|curcumin", "항암|curcumin", "방향성 건위|", "뱀독 중화|ar-turmerone", "지혈·통경|"],
  neg=["진해·거담", "지한", "혈압 상승"], link="족보 2023-2 강황 효능 = 혈소판 응집 억제·간세포 보호·이담·소염. 진해거담약 아님(2025-2)")
e("아출", "curzerenone", "건위·구어혈·통경",
  ["흡수 촉진(위액·췌장액·담즙 분비 증가)|", "항암|curcuminoid·정유", "간세포 보호|", "진통|curcumenol"],
  neg=["진해·거담"], link="진해거담약 아님(족보 2025-2)")
e("은시호", "dichotomin", "해열·거담(진해거담약)", [],
  link="족보 2025-2 진해거담약 = 절패모·은시호")

# 협죽도과
e("인도사목", "reserpine", "고혈압(혈압강하제)",
  ["진정·정신안정|reserpine", "α 차단·뇌혈류 증가|ajmalicine", "항부정맥|ajmaline"],
  neg=["각성", "혈압 상승", "사하"], link="reserpine → catecholamine 고갈(족보 2025-2)")
e("스트로판투스", "G-strophanthin", "급성 심부전(정맥주사 강심)",
  ["심장 천식|G-strophanthin", "ouabain 원료|"], link="digitalis보다 속효성, 체내 축적 낮음")

# 지치과·작약과
e("자근", "shikonin", "습진·화상(외용 소염)",
  ["항진균|shikonin·acetylshikonin", "육아형성 촉진·항염증|shikonin·acetylshikonin", "항암|shikonin",
   "강심·해열·혈압강하|", "혈당강하|lithosperman", "항 HIV-1|"], link="족보 2023-2 항진균·육아형성 촉진 = shikonin")
e("작약", "paeoniflorin", "수렴·완화·진경·진통",
  ["진경·진정|paeoniflorin", "항경련|paeonimetaboline(장내세균 대사산물)", "혈소판 응집 억제·구어혈|",
   "항알러지|benzoylpaeoniflorin", "항균·위액분비 억제|paeonol", "혈당강하|paeoniflorin"])

# 장미과
e("지유", "sanguiin H-6", "지혈(초탄)·수렴",
  ["지사·화상(수렴)|tannin", "피부 보호(UVB 주름 억제)|", "항염증|sanguiin H-11", "DNA topoisomerase 억제|sanguiin H-6",
   "anti-thrombin|"], link="수렴·지혈은 tannin(sanguiin류 ellagitannin). 지혈에는 초탄하여 사용")
e("행인", "amygdalin", "진해·거담·평천",
  ["진해(HCN이 호흡중추 진정)|amygdalin", "윤장(통변)|", "AChE 저해|"])
e("고편도", "amygdalin", "진해·거담(행인수 대용)", [])
e("도인", "amygdalin", "소염성 구어혈(월경불순·타박상)",
  ["진해·거담|", "혈액응고 억제|1% 알코올 추출물", "항염증·해독·통변|", "관절통·산후 어혈 통증|"])
e("욱리인", "prunuside", "윤장·통변·이뇨(변비·부종)", [], flag=True)

# 현삼과
e("지황", "catalpol", "청열·양혈(생지황)",
  ["강심·이뇨·혈당강하|catalpol", "뇌세포 보호(기억력 개선)|catalpol", "간세포 보호|iridoid 배당체", "항알러지|"])
e("현삼", "harpagide", "청열해독(부종)",
  ["강심·혈압강하|", "간세포 보호|p-methoxycinnamic acid", "뇌신경 보호·기억력 개선|buergeriside·harpagoside",
   "말초혈관 확장(탈항·정맥염)|", "항독소·항알러지|"], link="족보 2023-2 뇌신경 보호 성분 = buergeriside A₁")

# 꼭두서니과
e("천초근", "alizarin", "지혈(혈액응고시간 단축)",
  ["진해·거담|전제", "항세균(포도상구균)|", "항암|RA-700 등 hexapeptide", "HBV 표면항원 분비 억제|mollugin",
   "염료|alizarin·purpurin", "월경불순·관절비통|"], link="alizarin은 붉은 색소(염료). 지혈에 연결된 성분은 카드에 없음")
e("토근", "emetine", "아메바성 이질",
  ["최토|cephaeline", "거담|emetine", "Dover's powder 원료|"],
  neg=["혈압 강하", "세균성 적리", "지사"], link="emetine = 항아메바·거담, cephaeline = 최토(족보 2023-2 용도 = 거담·아메바성 이질·최토)")
e("파극천", "monotropein", "보신·강장(임포텐스·불임)",
  ["항우울·스트레스 저항|oligosaccharide(MW-97·nystose)", "뼈 보호(파골세포 억제)|anthraquinone",
   "혈당강하·항균·항염증|", "류머티스·각기 통증|"])
e("커피두", "caffeine", "각성(중추 흥분)",
  ["강심·이뇨|caffeine", "장 연동 촉진|chlorogenic acid", "caffeine 원료|"])

# 방기과·마디풀과
e("칼룸바", "palmatine", "고미건위(소화불량)",
  ["정장지사(설사)|", "항세균(황색포도상구균)|", "항암(대장암)|columbin"],
  neg=["진정", "거담", "사하"], link="족보 2024-1 칼룸바 효능 = 건위")
e("방기", "sinomenine", "관절통·류머티즘 소염진통(부종 이뇨)",
  ["항과민·항염증(histamine 유리 억제)|sinomenine", "진통·해열·이뇨·근이완|", "혈압강하·중추 억제|", "항균·항아메바|"],
  link="족보 2025-2 부종·관절수종 소염진통약 = Sinomeni Caulis et Rhizoma")
e("하수오", "2,3,5,4′-tetrahydroxystilbene-2-O-β-D-glucoside", "사하·보혈·강장",
  ["사하(장관 연동 촉진)|anthraquinone 유도체", "강장·강심|lecithin", "콜레스테롤 저하·동맥경화 예방|", "뇌세포 보호|",
   "항산화|stilbene glucoside"], link="성분 축 정답 표기가 '2'로 잘려 있어 카드 성분명을 씀")
e("대황", "sennoside A", "대장성 사하제",
  ["소염성 건위(소량)|", "수렴|tannin", "이담·항염증·항미생물|", "화농성 종창|"],
  link="sennoside → 장내세균 → rhein anthrone(대장성 사하). 채취 후 1년 이상 지난 것 사용")

# 벼과
e("노근", "asparagine", "해열·지갈·이뇨", ["구역·딸꾹질·변비|"], link="한방에서 열을 내리는 것으로 봄(실험적 효능은 밝혀지지 않음)")
e("모근", "cylindrin", "이뇨·지혈", ["이뇨|K⁺염", "해열|"], flag=True)
e("의이인", "coixenolide", "항암·배농",
  ["혈당강하|coixan", "소염·진통·진정|", "이뇨(부종·각기·방광결석)|", "자양·강장|"], flag=True,
  link="coixenolide = 항암 성분")

# 백합과
e("대산", "alliin", "건위·살균·구충(향신료)",
  ["항세균·항진균·항트리코모나스|allicin", "콜레스테롤·중성지방 저하·혈소판 응집 억제|", "항암|S-allylcysteine·diallyl sulfide",
   "발한·이뇨·정장|", "allithiamine 생성(비타민 B₁ 흡수)|allicin"], link="alliin(무취 전구체) → alliinase → allicin(냄새·항미생물)")
e("총백", "allicin", "발한·해열(감기 초기)", [], flag=True)
e("맥문동", "ophiopogonin D", "진해·거담·자양강장",
  ["해열|", "항과민(IgM 억제)|ophiopogonin D", "혈당강하|", "뇌세포 보호(생맥산)|", "이뇨·지갈|"])
e("백합", "lilioside", "진해·거담·진정",
  ["histamine 천식 길항|", "항염증·이뇨|", "정신불안·다몽|"], neg=["혈압 상승", "지혈", "사하"], link="족보 2024-1 백합 용도 = 진해·거담·진정")
e("여로", "veratramine", "혈압강하·살충",
  ["혈압강하(혈관운동 중추 억제)|protoveratrine A·B·veratramine", "살충|veratramine", "피부질환 외용|"],
  link="성분 축 대표 성분은 jervine. 카드에서 효능과 이어지는 것은 veratramine·protoveratrine")
e("절패모", "peimine", "진해·거담(기관지염)",
  ["진해|peimine·peiminine", "혈압강하(석회 법제 후 peimine N-oxide)|", "중추 흥분 억제|", "배농|"],
  link="족보 2025-2 진해거담약 = 절패모·은시호")
e("지모", "timosaponin A-III", "해열·진정·거담(번열·구갈)",
  ["혈당강하|anemaran A~D·mangiferin", "항세균·항진균·항암|", "혈소판 응집 억제|", "이뇨·지사|"])
e("천문동", "asparacoside", "거담·진해·자양강장",
  ["간세포·뇌신경세포 보호|", "항균·살충·항종양|", "이뇨·완화|"])
e("토복령", "smilax saponin", "매독·수은 중독(해독·이뇨)",
  ["통풍(요산) 억제·신장 보호|astilbin·resveratrol", "관절통·피부병|"], link="족보 2025-2 매독에 쓰는 생약 = 토복령")
e("황정", "sibiricoside", "자양강장(병후 허약)",
  ["혈당강하|steroidal saponin PO-2", "폐결핵·당뇨|"])
e("콜히쿰자", "colchicine", "통풍 발작",
  ["유사분열 억제(tubulin 결합)|colchicine", "염색체 배가(씨 없는 수박)|colchicine"],
  link="colchicine → 백혈구의 요산 탐식·호중구 탈과립 억제")

# 천남성과·마과·흑삼릉과
e("반하", "homogentisic acid", "진토(구토 억제)",
  ["진정·거담|", "면역증강|", "기침·인후종통·임신 중 구토|"], link="생강·백반으로 법제한 반하만 진토(족보 2025-2 진정·진토·거담제)")
e("석창포", "β-asarone", "진정·진통·건위",
  ["진정·진경|정유(GABA 증가)", "항경련|α-asarone", "소화액 분비 촉진·장관 경련 이완|", "항진균·신경세포 보호|"])
e("천남성", "cerebroside", "중풍·소아경기",
  ["진경·진정|", "거담|", "간세포 보호|cerebroside", "MAO-B 억제|"],
  neg=["각기", "갑상선종", "사하"], link="대표 성분은 성분 축에 없어 카드 성분(cerebroside, 간세포 보호)을 씀. 족보 2023-2·2025-2 적응증 = 중풍·소아경기")
e("산약", "dioscin", "자양강장·지사",
  ["소화 촉진·거담|", "항산화|mucilage·dioscorin", "혈당강하|", "반합성 스테로이드 호르몬 원료|diosgenin"])
e("삼릉", "betulinic acid", "통경·구어혈",
  ["진통|", "항종양|", "건위|", "혈관신생 억제·anti-estrogenic|"],
  neg=["지혈", "안태", "진해"], link="식초 법제 → 구어혈·진통↑(족보 2020-2·2022-2·2024-1)")

# 가지과
e("스코폴리아근", "hyoscyamine", "진경(위경련·위산과다·십이지장궤양)",
  ["진정·최면|scopolamine", "위궤양 억제·소장 운동 억제|atropine", "혈압강하·담즙 분비|scopoletin", "산동·타액 분비 억제|"],
  link="부교감신경 차단 진경제(족보 2023-2·2025-2)")
e("벨라돈나근", "hyoscyamine", "진경·진통(아트로핀 원료)", [])
e("다투라엽", "hyoscyamine", "천식(흡연제)·진경", [])

# 수련과·난초과·택사과·사초과·양귀비과
e("천골", "nupharidine", "이뇨(울혈성 부종)", ["중추 억제|deoxynupharidine", "항암|thioalkaloid"], flag=True)
e("연자육", "armepavine", "자양강장·진정·지사(불면·설사)", [], flag=True)
e("천마", "gastrodin", "두통·현기증(진정·진경)",
  ["진정·진경·진통|gastrodin·4-hydroxybenzaldehyde·vanillyl alcohol", "뇌세포 보호|vanillin·p-hydroxybenzaldehyde",
   "항전간|", "히스테리·반신불수·안면마비|"])
e("택사", "alisol A·B", "이뇨·지갈",
  ["파골세포 억제(고칼슘혈증 감소)|alisol B", "다제내성 역전(P-gp 억제)|alisol B 23-acetate", "항세균·간세포 보호|",
   "위내정수·신염 수종|"])
e("향부자", "cyperene", "월경불순·월경통(부인과)",
  ["자궁 수축 억제·진통|", "위액·타액 분비 촉진(건위)|", "항염증(PG 생합성 억제)|α-cyperone",
   "항말라리아|α-cyperone·10,12-peroxycalamenene"],
  neg=["교감신경 억제", "자궁 수축 촉진", "혈압 상승"], link="족보 2025-2 Cyperi Rhizoma 약리가 아닌 것 = 교감신경 억제")
e("현호색", "corydaline", "진통(월경통·위통·복통)",
  ["진정|", "ACTH 분비 촉진|", "항궤양(위액 분비 억제)|", "중추성 진토·기억력 개선|"], link="가루의 진통 효과 = 아편의 1/100")

# 십자화과·메꽃과·이나무과·측백나무과·주목과·야자과
e("개자", "sinigrin", "피부 자극 습포제(기관지염·신경통)",
  ["거담|", "향신료|allyl isothiocyanate", "항균·미백·항산화|"], link="sinigrin → myrosinase → allyl isothiocyanate")
e("내복자", "sulphoraphene", "소화불량·복부 팽만, 기침·가래",
  ["항균|raphanin", "항암|sulphoraphene"], flag=True)
e("정력자", "helveticoside", "진해·평천·이뇨", ["강심·이뇨|"], flag=True)
e("견우자", "pharbitin", "준하(강한 사하)·이뇨",
  ["사하(수지성, 달인 것은 무효)|pharbitin"], link="pharbitin은 물에 녹지 않아 전제(달인 것)는 사하 작용 없음")
e("토사자", "hyperoside", "자양강장(발기부전·유정)", ["보신·강정|", "항산화|"], flag=True)
e("대풍자", "hydnocarpic acid", "한센병(나병)",
  ["나균 억제|cyclopentenyl 지방산", "살충·항균|", "피부병(옴·버짐) 외용|"], link="족보 2025-2 한센병 치료 = Hydnocarpi Semen")
e("백자인", "cedrol", "진정·자양·완하(불면·심계·변비)", ["완하|지방유"], flag=True,
  neg=["구충·살충"], link="족보 2025-2 구충·살충 효능이 없는 것 = 백자인")
e("비자", "linoleic acid", "촌충 구제(구충)",
  ["간세포·뇌세포 보호|lignan"], link="구충 성분은 카드에 이름 없음(페놀에 녹는 성분). 성분 축에 대표 성분이 없어 지방유 주성분 linoleic acid를 씀")
e("빈랑자", "arecoline", "조충 구제(구충)",
  ["건위·소화·수렴|", "부교감신경 흥분(muscarinic 작용약)|arecoline", "중추 흥분|", "항바이러스·항진균|"])

# 갈매나무과·협죽도과 외 씨앗
e("산조인", "sanjoinine A", "불면증(최면·진정)",
  ["진정|jujuboside A·swertisin·지방유", "면역 보강·항알러지|jujuboside", "심장질환·신경강장|"],
  link="볶은 산조인이 생 산조인보다 진정 작용이 강함")
e("아마인", "linamarin", "완하·피부 연화(습포)", ["콜레스테롤 저하|α-linolenic acid"], flag=True)
e("육두구", "myristicin", "구풍(복부 팽만)",
  ["방향성 건위|eugenol", "항암|dihydroguaiaretic acid", "항염증|myristicin·eugenol", "향미료|"],
  neg=["진해·거담", "지혈", "사하"], link="구풍·건위는 eugenol, myristicin은 환각 성분(족보 2020-2·2025-2)")
e("차전자", "plantasan", "완하(종피 점액질, 물리적)",
  ["이뇨(수분·요소·NaCl·요산 배설 증가)|", "진해|plantaginin", "소염·지사|"])
e("호미카", "strychnine", "고미건위(위장 아토니·소화불량)",
  ["위액 분비 촉진|strychnine·brucine", "중추 흥분(척수 반사 흥분성 증가)|strychnine"])

# 효능 함정·오답용 특이 효능 (라벨, 주인 생약)
FALSE_POOL = [
 ("숙취(주독) 해소", "갈화"), ("안태(임신 유지)", "백출"), ("한센병(나병)", "대풍자"), ("목에 걸린 생선가시", "위령선"),
 ("매독·수은 중독", "토복령"), ("통풍 발작", "콜히쿰자"), ("초기 녹내장", "카라발두"), ("각성(중추 흥분)", "커피두"),
 ("최토", "토근"), ("백반증(멜라닌 생성 촉진)", "보골지"), ("명목(눈을 밝게)", "결명자"), ("이담(담즙 분비)", "울금"),
 ("지한(땀을 멈춤)", "황기"), ("갱년기 증상", "승마"), ("협심증(관상동맥 확장)", "단삼"), ("농업용 살충제", "데리스근"),
 ("조충 구제", "빈랑자"), ("촌충 구제", "비자"), ("급성 심부전(정맥주사 강심)", "스트로판투스"), ("습진·화상 연고", "자근"),
 ("중풍·소아경기", "천남성"), ("피부 자극 습포제", "개자"), ("자궁출혈 지혈", "히드라스티스근"), ("대장성 사하제", "대황"),
 ("불면증(최면)", "산조인"), ("고혈압(reserpine)", "인도사목"), ("구풍(복부 팽만)", "육두구"), ("열성 이질(하리)", "백두옹"),
 ("치통·두통", "백지"), ("간세포 보호", "시호"),
]
# 동의어: 함정 라벨의 낱말이 이 생약 효능 글에 아래 말로 들어 있어도 '해당될 수 있음'으로 보고 함정에서 뺀다
SYN = {"안태": ["태동"], "지혈": ["출혈"], "이담": ["담즙", "황달"], "명목": ["눈", "시력", "안질", "안압", "녹내장", "동공"], "지한": ["땀", "도한", "자한"],
       "협심증": ["관상동맥"], "백반증": ["멜라닌"], "각성": ["중추흥분", "중추 흥분", "졸음"], "살충": ["구충", "살균"], "구충": ["살충"],
       "최토": ["구토"], "이질": ["하리", "적리", "설사", "지사"], "사하": ["준하", "변비", "완하"], "불면": ["최면", "진정", "수면"],
       "최면": ["진정", "불면"], "심부전": ["강심", "심장"], "강심": ["심부전"], "해독": ["중독"], "고혈압": ["혈압"],
       "숙취": ["알코올", "주독"], "습진": ["피부", "화상"], "화상": ["습진"], "통풍": ["요산"], "녹내장": ["안압", "동공"],
       "중풍": ["경련", "경기", "마비"], "소아경기": ["경련"], "두통": ["진통"], "치통": ["진통"], "간세포": ["간"],
       "생선가시": ["골연화"], "구풍": ["팽만"], "갱년기": ["부인과"], "습포": ["피부 자극"], "고미건위": ["건위"], "윤장": ["통변", "완하"]}
NO_TRAP = {"고편도": ["윤장·통변·이뇨(변비·부종)"]}

# 족보 원형 ㄱㄴㄷㄹ
JSETS = {
 "카라발두": [("적응증", [("초기 녹내장", True), ("근무력증", True), ("수술 후의 장마비", True), ("뇌졸중", False)], "2020-2·2022-2·2025-2")],
 "천남성": [("적응증", [("각기", False), ("중풍", True), ("갑상선종", False), ("소아경기", True)], "2023-2·2025-2")],
 "백출": [("효능", [("강압", False), ("안태", True), ("지혈", False), ("방향성 건위", True)], "2023-2")],
 "용담": [("약리", [("건위", True), ("해열", True), ("항염증", True), ("항부정맥", False)], "2023-2")],
 "토근": [("용도", [("거담", True), ("아메바성 이질 치료제", True), ("최토제", True), ("혈압 강하", False)], "2023-2")],
 "고삼": [("효능", [("해열작용", True), ("진해작용", False), ("고미건위작용", True), ("거담작용", False)], "2024-1")],
 "시호": [("약리", [("해열", True), ("진정·진통", True), ("항염증·항궤양", True), ("간세포 보호", True)], "2023-2·2024-1")],
 "천궁": [("효능", [("혈류개선", True), ("진경", True), ("진정", True), ("혈압강하", True)], "2023-2·2024-1")],
 "원지": [("주된 효능", [("거담", True), ("항염증", True), ("진정", True), ("진해", True)], "2023-2·2024-1")],
 "울금": [("효능(강황)", [("혈소판 응집 억제", True), ("간세포 보호", True), ("이담", True), ("소염", True)], "2023-2")],
 "히드라스티스근": [("효능", [("혈관수축", True), ("자궁지혈", True), ("항미생물", True), ("고미건위", True)], "2024-1")],
}

# 족보 출처(효능·관련 성분)
JOK = {
 "갈화": "2025-2(갈화해성탕 = 숙취)", "감초": "2020-2·2025-2(glycyrrhizin)", "고삼": "2023-2·2024-1", "황기": "2022-2·2023-2·2025-2",
 "보골지": "2020-2·2022-2·2025-2", "카라발두": "2020-2·2022-2·2025-2", "당귀": "2023-2·2024-1", "시호": "2023-2·2024-1",
 "천궁": "2023-2·2024-1", "괄루근": "2022-2·2023-2·2025-2(trichosanthin 임부 금기)", "당삼": "2024-1·2025-2", "길초근": "2025-2",
 "단삼": "2025-2", "대극": "2022-2·2023-2·2024-1", "백출": "2023-2·2024-1", "창출": "2024-1",
 "부자": "2022-2(higenamine 강심)·2024-1(해열 아님)·진통 순서 2022-2~2025-2", "위령선": "2022-2·2023-2·2024-1·2025-2",
 "황련": "2024-1·2025-2", "히드라스티스근": "2024-1", "원지": "2023-2·2024-1·2025-2", "용담": "2023-2", "울금": "2023-2(강황)·2025-2",
 "아출": "2025-2", "은시호": "2025-2", "절패모": "2025-2", "인도사목": "2025-2", "자근": "2023-2", "현삼": "2023-2", "토근": "2023-2",
 "칼룸바": "2024-1", "방기": "2025-2", "반하": "2025-2", "백합": "2024-1", "토복령": "2025-2", "천남성": "2023-2·2025-2",
 "삼릉": "2020-2·2022-2·2023-2·2024-1", "스코폴리아근": "2023-2·2025-2", "다투라엽": "2023-2·2025-2", "향부자": "2025-2",
 "대풍자": "2025-2", "백자인": "2025-2", "육두구": "2020-2·2025-2", "대황": "2025-2", "세신": "2022-2·2023-1·2023-2",
}

# ⑤ 효능 → 성분. dis: 오답 성분(필요하면 '성분@주인생약').
AX5 = []
def f5(drug, stem, answer, dis, why, src=""):
    AX5.append(dict(drug=drug, stem=stem, answer=answer, dis=dis, why=why, src=src))

# 콩과
f5("갈화", "숙취(주독) 해소에 쓰는 생약(갈화해성탕, 칡의 꽃봉오리)의 대표 성분은?", "tectorigenin",
   ["puerarin@갈근", "glycyrrhizin", "formononetin", "matrine"],
   "숙취 = Puerariae Flos(갈화, 칡의 꽃) → tectorigenin. 같은 칡이라도 뿌리(Puerariae Radix, 갈근)는 puerarin(알코올섭취억제 작용은 있으나 숙취 생약은 갈화)")
f5("갈근", "Puerariae Radix 에서 papaverine의 1/3 정도 되는 진경 작용을 나타내는 isoflavone 은?", "daidzein",
   ["tectorigenin", "formononetin", "calycosin", "glycyrrhizin"],
   "갈근의 해열·진경 = daidzein(papaverine의 1/3). puerarin은 혈당강하, tectorigenin은 갈화")
f5("감초", "독성 생약의 독성을 줄이고 여러 생약의 약효를 조화시키는 생약의 감미 성분(부신피질호르몬 유사 작용)은?", "glycyrrhizin",
   ["matrine", "puerarin@갈근", "rotenone", "astragaloside IV"],
   "해독·약효 조화 = Glycyrrhizae Radix et Rhizoma(감초) → glycyrrhizin(감미, 부신피질호르몬 유사; 과량이면 가성 알도스테론증)")
f5("고삼", "Sophorae Radix 에서 nicotine 같은 작용으로 항원충·살충(가축 피부질환 외용)을 나타내는 alkaloid 는?", "matrine",
   ["rotenone@데리스근", "physostigmine", "puerarin@갈근", "kurarinone"],
   "고삼의 quinolizidine alkaloid matrine = nicotine 같은 작용 → 항원충·살충. kurarinone은 고삼의 prenylated flavonoid(카드에 살충 작용 연결 없음)")
f5("고삼", "Sophorae Radix 에서 항진균 작용을 나타내는 성분은?", "maackiain",
   ["matrine", "oxymatrine", "glycyrrhizin", "rotenone@데리스근"],
   "고삼 항진균 = maackiain(카드). matrine = 항원충·살충, oxymatrine → 체내에서 matrine(항천식)")
f5("데리스근", "미토콘드리아 호흡(NADH dehydrogenase)을 저해하여 농업용 살충제로 쓰이는 rotenoid 는?", "rotenone",
   ["matrine@고삼", "physostigmine", "pharbitin", "psoralen@보골지"],
   "농업용 살충제 = Derridis Radix(데리스근) → rotenone(homoisoflavonoid)")
f5("황기", "땀 기능 부전(도한·자한)에 지한약으로 쓰는 생약에서 estrogen 유사 작용을 나타내는 isoflavonoid 는?", "calycosin",
   ["puerarin@갈근", "glycyrrhizin", "tectorigenin", "daidzein@갈근"],
   "지한 = Astragali Radix(황기). 황기 성분 중 estrogen 유사 = calycosin(카드). 대표 성분은 formononetin")
f5("카라발두", "콜린에스터라제를 억제하여 초기 녹내장·근무력증·수술 후 장마비에 쓰는 alkaloid 는?", "physostigmine",
   ["hyoscyamine", "arecoline@빈랑자", "strychnine", "reserpine"],
   "Physostigmatis Semen(카라발두) → physostigmine(eserine): ChE 억제 → 부교감신경 흥분. hyoscyamine은 반대(부교감 차단), arecoline은 muscarinic 작용약(ChE 억제 아님)")
f5("결명자", "명목(눈을 밝게)·완하에 쓰는 콩과 씨앗 생약의 대표 성분은?", "chrysophanol",
   ["sennoside A", "pharbitin", "linamarin", "psoralen@보골지"],
   "명목 = Cassiae Semen(결명자) → chrysophanol(anthraquinone)")
f5("보골지", "광감작으로 멜라닌 생성을 촉진하여 백반증에 쓰는 콩과 씨앗 생약의 furanocoumarin 은?", "psoralen",
   ["decursin", "shikonin", "curcumin", "cucurbitacin I"],
   "백반증 = Psoraleae Semen(보골지) → psoralen. decursin(당귀)·cucurbitacin(괄루근)은 오히려 멜라닌 생성 억제. (백지도 psoralen·8-methoxypsoralen으로 백반증 개선)")

# 산형과
f5("강활", "Osterici seu Notopterygii Radix et Rhizoma 에서 진통·항염증 작용을 나타내는 coumarin 은?", "notopterol",
   ["decursin", "hamaudol", "ligustilide", "praeruptorin A"],
   "강활 진통·항염증 = notopterol(카드). 대표·주성분은 nodakenin(2%)")
f5("당귀", "Angelicae Gigantis Radix 에서 진정·진통·진경 작용을 나타내는 pyranocoumarin 은?", "decursin",
   ["ligustilide", "notopterol", "praeruptorin A", "hamaudol"],
   "참당귀(Angelica gigas) 진정·진통·진경 = decursin·decursinol. 일당귀·천궁은 ligustilide(phthalide)")
f5("일당귀", "Japonicae Angelicae Radix 에서 항 acetylcholine·항천식·진정 작용을 나타내는 phthalide 는?", "ligustilide",
   ["decursin", "nodakenin", "hamaudol", "notopterol"],
   "일당귀 = phthalide(ligustilide) — 항 acetylcholine·항천식·진정. 참당귀는 decursin")
f5("방풍", "Saposhnikoviae Radix 에서 세망내피계를 활성화해 면역증강·항바이러스 작용을 나타내는 산성 다당류는?", "saposhnikovan A",
   ["hamaudol", "panaxynol", "cnidirhan", "bupleuran 2IIb"],
   "방풍 면역증강·항바이러스 = 산성 다당류 saposhnikovan(A·C). hamaudol = 진통 chromone, panaxynol = 항종양")
f5("백지", "Angelicae Dahuricae Radix 에서 aldose reductase를 저해해 백내장 개선 작용을 나타내는 furanocoumarin 은?", "byakangelicin",
   ["imperatorin", "phellopterin", "oxypeucedanin", "decursin"],
   "백지: 백내장 개선 = byakangelicin, COX-2 억제 항염증 = imperatorin, 중추신경 흥분 = phellopterin, 대표 = oxypeucedanin")
f5("백지", "Angelicae Dahuricae Radix 에서 COX-2 억제로 항염증 작용을 나타내는 furanocoumarin 은?", "imperatorin",
   ["byakangelicin", "phellopterin", "decursin", "notopterol"],
   "백지 항염증(COX-2 억제) = imperatorin(byakangelicol도 항염증). byakangelicin = 백내장, phellopterin = 중추 흥분")
f5("시호", "CCl₄ 간독성을 억제하는 간세포 보호 작용으로 족보에 나오는 산형과 생약의 대표 saponin 은?", "saikosaponin a·d",
   ["nodakenin", "decursin", "platycodin D", "hamaudol"],
   "간세포 보호 = Bupleuri Radix(시호) → saikosaponin(a·d가 항염증도 강함)")
f5("전호", "Peucedani Radix 에서 관상동맥을 이완시켜 혈류량을 늘리는 성분은?", "praeruptorin C·E",
   ["praeruptorin A·B", "deoxypodophyllotoxin", "decursin", "ligustilide"],
   "전호: 관상동맥 이완 = praeruptorin C·E, 항알러지 = praeruptorin A·B, 항암 = deoxypodophyllotoxin·falcarindiol")
f5("천궁", "Cnidii Rhizoma 에서 진경·진정 작용을 나타내는 주된 phthalide 는?", "ligustilide",
   ["nodakenin", "hamaudol", "saikosaponin a", "notopterol"],
   "천궁 진경·진정 = ligustilide·cnidilide·senkyunolide(phthalide). 족보 2023-2·2024-1 천궁 효능 = 혈류개선·진경·진정·혈압강하")

# 박과·초롱꽃과·마타리과
f5("괄루근", "리보솜 28S rRNA를 절단해 항암·항 HIV-1 작용을 나타내고 임부 금기의 원인이 되는 Trichosanthis Radix 의 단백질은?", "trichosanthin",
   ["cucurbitacin B", "karounidiol@괄루인", "trichosan A", "platycodin D"],
   "괄루근 trichosanthin = 항암·항 HIV-1·유산 유도(임부 금기, 족보). trichosan = 혈당강하 glycan, cucurbitacin = 멜라닌 억제")
f5("괄루근", "Trichosanthis Radix 에서 혈당강하 작용을 나타내는 glycan 은?", "trichosan A~E",
   ["trichosanthin", "cucurbitacin I", "panaxan A", "aconitan A"],
   "괄루근 혈당강하 = trichosan A~E(glycan). panaxan(인삼)·aconitan(부자)도 혈당강하 glycan이지만 괄루근 성분이 아님")
f5("괄루인", "Trichosanthis Semen 에서 항암 작용을 나타내는 multiflorane계 triterpenoid 는?", "karounidiol",
   ["trichosanthin@괄루근", "cucurbitacin B", "coixenolide", "betulinic acid"],
   "괄루인 항암 = karounidiol. 완하는 지방유")
f5("길경", "Platycodi Radix 에서 진통·소염 작용을 나타내는 saponin 은?", "platycodin D",
   ["onjisaponin", "senegin II", "saikosaponin a", "glycyrrhizin"],
   "길경: 거담 = saponin(위점막 자극), 진통·소염 = platycodin D")
f5("길초근", "히스테리·심계항진에 진정제로 쓰는 생약에서 진정 작용을 나타내는 sesquiterpenoid 는?", "kessylglycol diacetate",
   ["valerenic acid", "α-kessyl alcohol", "β-eudesmol", "gastrodin"],
   "진정제 = Valerianae Radix et Rhizoma(길초근, 족보 2025-2): 진정 = kessylglycol diacetate, 항불안 = valerenic acid, 항우울 = α-kessyl alcohol")
f5("길초근", "Valerianae Radix et Rhizoma 에서 항불안 작용을 나타내는 성분은?", "valerenic acid",
   ["kessylglycol diacetate", "α-kessyl alcohol", "gastrodin", "β-asarone"],
   "길초근 항불안 = valerenic acid(성분 축 대표 성분)")
f5("길초근", "Valerianae Radix et Rhizoma 에서 항우울 작용을 나타내는 성분은?", "α-kessyl alcohol",
   ["valerenic acid", "kessylglycol diacetate", "tenuifoliside A", "jujuboside A"],
   "길초근 항우울 = α-kessyl alcohol. tenuifoliside A는 원지의 항우울 성분")

# 꿀풀과
f5("단삼", "협심증(관상동맥 확장)에 쓰는 꿀풀과 생약(족보 2025-2 적응증)의 대표 성분 계열은?", "tanshinone(abietane diterpenoid quinone)",
   ["baicalin(flavone)", "acteoside(phenylethanoid)", "paeoniflorin(monoterpene glycoside)", "rosmarinic acid(phenolic acid)"],
   "협심증 = Salviae Miltiorrhizae Radix(단삼) → tanshinone류(관상동맥 확장: tanshinone I·IV·cryptotanshinone). rosmarinic acid도 단삼 성분이지만 관상동맥 확장 성분으로 적혀 있지 않음",
   src="노트(단삼 짝꿍 tanshinone)")
f5("단삼", "Salviae Miltiorrhizae Radix 에서 알코올섭취억제 작용을 나타내는 성분은?", "miltirone",
   ["lithospermic acid", "tanshinone IV", "baicalein", "puerarin@갈근"],
   "단삼: 알코올섭취억제 = miltirone, HIV-1 integrase 억제 = lithospermic acid, 관상동맥 확장 = tanshinone I·IV·cryptotanshinone. puerarin(갈근)도 알코올섭취억제지만 단삼 성분이 아님")
f5("단삼", "Salviae Miltiorrhizae Radix 에서 HIV-1 integrase 억제 작용을 나타내는 성분은?", "lithospermic acid",
   ["miltirone", "tanshinone IIA", "salvianolic acid A", "wogonin"],
   "단삼 HIV-1 integrase 억제 = lithospermic acid(카드)")
f5("황금", "Scutellariae Radix 에서 해열 작용을 나타내는 flavone 은?", "baicalein",
   ["wogonin", "oroxylin A", "acteoside", "tanshinone IIA"],
   "황금: 해열 = baicalein, 이담 = baicalin·baicalein(wogonin은 없음), 진정 = oroxylin A·wogonin(benzodiazepine 수용체)")
f5("황금", "Scutellariae Radix 성분 중 benzodiazepine 수용체에 작용해 진정 작용을 나타내는 것은?", "oroxylin A",
   ["baicalin", "chrysin", "acteoside", "salvianolic acid B"],
   "황금 진정 = oroxylin A·wogonin. baicalin = 항염증·이담")

# 대극과
f5("파두", "완고한 변비에 준하제로 쓰는 생약에서 소장 평활근에 직접 작용하는 지방유는?", "croton oil",
   ["sennoside A", "ingol@대극", "linamarin", "chrysophanol"],
   "Crotonis Semen(파두) → croton oil(소장 직접 작용, 준하). 대황 sennoside는 대장에서 장내세균이 활성화(대장성)")
f5("대극", "감초와 같이 쓰면 독성이 세지는 대극과 생약에서 HIV-1 integrase 억제 작용을 나타내는 것은?", "flavonol glycoside gallate",
   ["phorbol ester@파두", "pentagalloylglucose", "euphorbia A", "ingol"],
   "Euphorbiae Pekinensis Radix(대극, 족보 2022-2·2023-2·2024-1): HIV-1 integrase 억제 = flavonol glycoside gallate, 암세포독성 = diterpenoid(ingol 등), 항진균 = tannin")

# 두릅나무과
f5("독활", "Araliae Continentalis Radix 에서 신경보호 작용을 나타내는 triterpenoid 는?", "oleanolic acid",
   ["kaurenoic acid", "continentalic acid", "ginsenoside Rg₁", "notoginsenoside R₁"],
   "독활: 신경보호 = oleanolic acid, 항염증·항천식 = kaurenoic acid 등(kaurane diterpenoid)")
f5("삼칠", "Notoginseng Radix et Rhizoma 에서 t-PA를 늘려 혈전용해 작용을 나타내는 saponin 은?", "notoginsenoside R₁",
   ["trilinolein", "ginsenoside Rg₁", "panaxynol", "pananotin"],
   "삼칠: 혈전용해(t-PA↑) = notoginsenoside R₁, 심근 보호·항혈전·항부정맥 = trilinolein, estrogen 유사·골형성 = Rg₁, 지혈은 알코올 추출물")
f5("삼칠", "Notoginseng Radix et Rhizoma 에서 심근 보호·항혈전·항부정맥 작용을 나타내는 성분은?", "trilinolein",
   ["notoginsenoside R₁", "pananotin", "ginsenoside Rb₁", "decursin"],
   "삼칠 trilinolein = 심근 보호·항혈전·항부정맥. pananotin = 항진균 단백질")
f5("인삼", "Ginseng Radix 의 ginsenoside 중 중추 흥분 작용을 나타내는 군은?", "ginsenoside Rg군(Rg₁ 등)",
   ["ginsenoside Rb군(Rb₁ 등)", "ginsenoside Ro", "panaxan", "panaxynol"],
   "인삼: Rb군 = 중추 억제, Rg군 = 중추 흥분. 혈당강하 = 총 saponin·Rb₂·panaxan, 항암 = PPT·Rh₂")

# 국화과
f5("목향", "Aucklandiae Radix 에서 담즙 분비를 촉진하고 스트레스 위궤양을 예방하는 sesquiterpene lactone 은?", "costunolide",
   ["saussureamine A", "β-eudesmol", "linderane", "cyperene"],
   "목향 건위 = costunolide(담즙 분비·스트레스 위궤양 예방, 항 HBV·항암도). saussureamine = 항궤양(amino acid–sesquiterpene)")
f5("백출", "안태(임신 유지)에 쓰는 국화과 생약의 대표 성분(이뇨·지한·건위 성분)은?", "atractylon",
   ["β-eudesmol", "costunolide", "cyperene", "linderane"],
   "안태 = Atractylodis Rhizoma Alba(백출, 족보 2023-2·2024-1) → atractylon(건위·이뇨·지한). 창출(Atractylodis Rhizoma)은 β-eudesmol")
f5("창출", "Atractylodis Rhizoma 에서 진경·진정 작용을 나타내는 sesquiterpenoid 는?", "β-eudesmol",
   ["costunolide", "linderane", "cyperene", "gastrodin"],
   "창출: 진경·진정 = β-eudesmol, 건위·이뇨 = β-eudesmol + hinesol. 족보 2024-1 창출 용도 = 방향성 건위")

# 미나리아재비과
f5("백두옹", "열성 하리(이질)에 쓰는 Pulsatillae Radix 에서 아메바성 적리균 억제(항원충) 작용과 연결되는 성분 계열은?", "triterpene saponin(pulsatilloside 등)",
   ["lignan(deoxypodophyllotoxin)", "lactone(anemonin)", "diterpene alkaloid(aconitine)", "protoberberine alkaloid(berberine)"],
   "백두옹 항원충(아메바성 적리균 억제) = 전제·saponin(pulsatilloside A~C·pulsatilla saponin). deoxypodophyllotoxin = 항암, anemonin = 심장독. berberine(황련)은 세균성 설사 지사약 성분으로 백두옹 성분이 아님")
f5("백두옹", "Pulsatillae Radix 에서 세포독성·혈관신생 억제로 항암 작용을 나타내는 lignan 은?", "deoxypodophyllotoxin",
   ["anemonin", "ranunculin", "aconitine", "berberine"],
   "백두옹 항암 = deoxypodophyllotoxin(lignan)·pulsatilla saponin D")
f5("부자", "Aconiti Lateralis Radix Preparata 에서 강심 작용을 나타내는 benzylisoquinoline alkaloid 는?", "higenamine",
   ["aconitine", "mesaconitine", "atisine", "berberine"],
   "부자 강심 = higenamine(β 작용약 유사, diterpene alkaloid 아님; 족보 2022-2·노트). aconitine류 = 진통·독성")
f5("부자", "Aconiti Lateralis Radix Preparata 의 aconitine계 alkaloid 중 진통 작용이 가장 강한 것은?", "mesaconitine",
   ["aconitine", "hypaconitine", "higenamine", "atisine"],
   "진통: mesaconitine > aconitine > hypaconitine(족보 2022-2·2023-1·2023-2·2024-1·2025-2)")
f5("부자", "Aconiti Lateralis Radix Preparata 에서 혈당강하 작용을 나타내는 glycan 은?", "aconitan A",
   ["higenamine", "trichosan A", "panaxan", "coryneine"],
   "부자 혈당강하 = aconitan A. trichosan(괄루근)·panaxan(인삼)도 혈당강하 glycan이지만 부자 성분이 아님")
f5("승마", "갱년기 증상에 쓰는 미나리아재비과 생약에서 그 작용과 연결되는 성분 계열은?", "cycloartane계 triterpenoid",
   ["chromone", "benzyltartaric acid 유도체", "diterpene alkaloid", "protoberberine alkaloid"],
   "갱년기 = Cimicifugae Rhizoma(승마) → cycloartane(cimigenol·cimicifugoside). chromone(cimifugin = 중추 억제, visamminol = 진경)")
f5("승마", "Cimicifugae Rhizoma 에서 해열·진통·항염증 작용을 나타내는 phenolic acid 는?", "isoferulic acid",
   ["cimifugin", "visamminol", "fukinolic acid", "cimigenol"],
   "승마: 해열·진통 = isoferulic acid·ferulic acid(발한), 항염증 = isoferulic acid, 진경 = visamminol·visnagin, 중추 억제 = cimifugin")
f5("황련", "세균성 설사의 지사약으로 쓰는 생약에서 항균 작용을 나타내며, 항말라리아 작용은 없는 alkaloid 는?", "berberine",
   ["hydrastine", "emetine", "aconitine", "quinine@기나피(이 범위 밖 생약) — 항말라리아 성분(족보·노트)"],
   "세균성 설사 = Coptidis Rhizoma(황련) → berberine(항균·정장지사; 항말라리아는 아님 — 족보 2024-1·2025-2, 항말라리아는 quinine)")
f5("히드라스티스근", "자궁출혈·월경과다에 지혈제로 쓰는 생약에서 혈관수축 작용을 나타내는 alkaloid 는?", "hydrastine",
   ["berberine", "canadine", "sinomenine", "emetine"],
   "자궁 지혈 = Hydrastidis Rhizoma(히드라스티스근) → hydrastine(산화물 hydrastinine이 더 강함). berberine = 항미생물(족보 2024-1)")

# 박주가리과·백부과·원지과·쥐방울덩굴과·녹나무과
f5("백부근", "Stemonae Radix 에서 P-glycoprotein을 저해해 항암제 내성을 줄이는 alkaloid 는?", "stemofoline",
   ["stemonine", "alisol B 23-acetate", "tuberostemonine", "berberine"],
   "백부근 P-gp 저해 = stemofoline. 진해 = alkaloid(호흡중추 흥분성 감퇴). alisol B 23-acetate(택사)도 P-gp 억제지만 백부근 성분이 아님")
f5("세네가", "Senegae Radix 에서 5α-DHT 결합을 억제해 항남성호르몬 작용을 나타내는 성분은?", "hydroxyxanthone",
   ["senegin II", "methyl salicylate", "p-methoxycinnamic acid", "onjisaponin"],
   "세네가: 항남성호르몬 = hydroxyxanthone, 혈당강하 = senegin II·III, 냄새 = methyl salicylate, UV 317 nm = p-methoxycinnamic acid")
f5("원지", "Polygalae Radix 에서 NGF 분비를 늘려 기억력 개선·뇌세포 보호 작용을 나타내는 saponin 은?", "onjisaponin",
   ["senegin II", "platycodin D", "tenuifoliside A", "jujuboside A"],
   "원지: 기억력 개선·진정 = onjisaponin, 항우울 = tenuifoliside A·disinapoylsucrose. 족보: 원지 효능 = 거담·진해·소염·진정")
f5("원지", "Polygalae Radix 에서 항우울 작용을 나타내는 성분은?", "tenuifoliside A",
   ["onjisaponin", "tenuigenin A", "α-kessyl alcohol", "polygalaxanthone"],
   "원지 항우울 = tenuifoliside A·3,6′-disinapoylsucrose. α-kessyl alcohol은 길초근의 항우울 성분")
f5("세신", "Asari Radix et Rhizoma 에서 5-LOX 억제로 항알러지 작용을 나타내는 정유 성분은?", "elemicin",
   ["aristolochic acid I", "aristolactam III", "pellitorin", "safrole"],
   "세신 항알러지(5-LOX 억제) = elemicin 등. aristolactam III = 암세포독성, aristolochic acid I = 신장독성(지상부)")
f5("오약", "Linderae Radix 에서 prolyl endopeptidase 억제 작용을 나타내는 sesquiterpenoid 는?", "linderene",
   ["costunolide", "magnoflorine", "cyperene", "β-eudesmol"],
   "오약 prolyl endopeptidase 억제 = linderene 등. 대표 성분은 linderane, 항류머티스 = 총 alkaloid")

# 용담과·비름과·생강과
f5("용담", "고미건위약으로 쓰는 용담과 생약에서 위액 분비·위 운동을 촉진하는 secoiridoid 배당체는?", "gentiopicroside",
   ["gentianine", "gentisin", "loganin", "linderane"],
   "Gentianae Scabrae Radix et Rhizoma(용담) → gentiopicroside(= gentiopicrin, 쓴맛; 건위·항염증). gentisin = xanthone, gentianine = alkaloid")
f5("진교", "Gentianae Macrophyllae Radix 에서 관절염 항염증(부신피질 기능 항진) 작용을 나타내는 alkaloid 는?", "gentianine",
   ["swertiamarin", "amarogentin", "gentisin", "loganin"],
   "진교 항염증 = gentianine(혈당 증가·혈압강하도). swertiamarin = 겐티아나근 중추 억제, amarogentin = 겐티아나근 쓴맛")
f5("우슬", "Achyranthis Radix 에서 모기 살충 작용을 나타내는 성분 계열은?", "oleanolic acid계 saponin(achyranthoside)",
   ["ecdysteroid(inokosterone)", "steroid(β-sitosterol)", "K-oxalate", "rubrosterone"],
   "우슬 모기 살충 = saponin(achyranthoside, 소량). ecdysteroid(inokosterone·ecdysterone)는 곤충 탈피호르몬")
f5("울금", "이담(담즙 분비 촉진)·황달에 쓰는 생강과 생약의 황색 색소(diarylheptanoid)는?", "curcumin",
   ["ar-turmerone", "6-gingerol@생강(이 세트 범위 밖)", "curzerenone", "zingiberene@생강(이 세트 범위 밖)"],
   "이담 = 울금(강황) → curcumin(담즙 분비, 간 기능 항진; 족보 2023-2 강황 효능). 6-gingerol·zingiberene은 생강, curzerenone은 아출", src="노트(강황 지표 curcumin)")
f5("울금", "Curcumae Radix 에서 뱀독을 중화하는 정유 성분은?", "ar-turmerone",
   ["curcumin", "curcumol", "zingiberene@생강(이 세트 범위 밖; 울금 정유에도 있음 — 뱀독 중화 성분 아님)", "1,8-cineole"],
   "울금 ar-turmerone = 뱀독 중화(카드). curcumin = 이담·항암·항염증")
f5("아출", "Curcumae Rhizoma 에서 진통 작용을 나타내는 성분은?", "curcumenol",
   ["curzerenone", "germacrone", "curcumin", "ar-turmerone"],
   "아출 진통 = curcumenol, 항암 = curcuminoid·정유. 족보 2025-2 아출은 진해거담약 아님")

# 협죽도과·지치과·작약과·장미과
f5("인도사목", "말초 catecholamine을 고갈시켜 지속적인 혈압강하를 일으키는 Rauwolfiae Radix 의 indole alkaloid 는?", "reserpine",
   ["ajmaline", "ajmalicine", "physostigmine", "strychnine"],
   "인도사목 혈압강하·진정 = reserpine(족보 2025-2). ajmaline = 항부정맥, ajmalicine = α 차단·뇌혈류 증가")
f5("인도사목", "Rauwolfiae Radix 에서 항부정맥 작용을 나타내는 alkaloid 는?", "ajmaline",
   ["reserpine", "ajmalicine", "serpentine", "rescinnamine"],
   "인도사목 항부정맥 = ajmaline(현재 판매 안 됨)")
f5("스트로판투스", "급성 심부전·심장 천식에 정맥주사로 쓰는(digitalis보다 속효성) 강심배당체는?", "G-strophanthin(ouabain)",
   ["reserpine", "physostigmine", "colchicine", "strychnine"],
   "Strophanthi Semen(스트로판투스) → G-strophanthin(= ouabain)")
f5("자근", "습진·화상 외용에 쓰는 Lithospermi Radix 에서 항진균·육아형성 촉진 작용을 나타내는 naphthoquinone 은?", "shikonin",
   ["lithosperman A", "alizarin", "lithospermic acid", "curcumin"],
   "자근 = shikonin(항진균·육아형성 촉진·항암; 족보 2023-2). lithosperman = 혈당강하 glycan")
f5("작약", "Paeoniae Radix 에서 항알러지 작용을 나타내는 monoterpene glycoside 는?", "benzoylpaeoniflorin",
   ["paeoniflorin", "paeonol", "albiflorin", "pentagalloylglucose"],
   "작약: 항알러지 = benzoylpaeoniflorin, 진경·진정·혈당강하 = paeoniflorin, 항균·위액분비 억제 = paeonol")
f5("작약", "Paeoniae Radix 에서 항균·중추억제·위액분비 억제 작용을 나타내는 phenol 은?", "paeonol",
   ["paeoniflorin", "benzoylpaeoniflorin", "oxypaeoniflorin", "gallic acid"],
   "작약 paeonol = 항균·중추억제·항염증·위액분비 억제")
f5("지유", "Sanguisorbae Radix 에서 DNA topoisomerase 억제 작용을 나타내는 dimeric ellagitannin 은?", "sanguiin H-6",
   ["sanguiin H-11", "ziyuglycoside I", "catechin", "pedunculagin"],
   "지유: DNA topoisomerase 억제 = sanguiin H-6, 항염증 = sanguiin H-11, 수렴·지혈 = tannin")
f5("행인", "Armeniacae Semen 에서 가수분해로 생긴 HCN이 호흡중추를 진정시켜 진해 작용을 나타내는 청산배당체는?", "amygdalin",
   ["linamarin@아마인", "prunuside", "sinigrin", "emulsin"],
   "행인 진해 = amygdalin(→ HCN). linamarin(아마인)도 청산배당체지만 행인 성분이 아님, emulsin은 효소")

# 현삼과·꼭두서니과
f5("지황", "Rehmanniae Radix 에서 강심·이뇨·혈당강하·뇌세포 보호 작용을 나타내는 iridoid 는?", "catalpol",
   ["stachyose", "acteoside", "harpagide", "mannitol"],
   "지황 = catalpol. stachyose는 생지황에 많은 당(건지황·숙지황에서 감소)")
f5("현삼", "Scrophulariae Radix 에서 뇌신경 보호 작용으로 족보에 나온 phenylpropanoid 는?", "buergeriside A₁",
   ["harpagide", "catalpol", "aucubin", "acteoside"],
   "현삼 뇌신경 보호 = buergeriside A₁(족보 2023-2; harpagoside·p-methoxycinnamic acid도). 간세포 보호 = p-methoxycinnamic acid")
f5("천초근", "Rubiae Radix 에서 HBV 표면항원 분비를 억제하는 성분은?", "mollugin",
   ["alizarin", "purpurin", "rubiadin", "RA-700"],
   "천초근: HBV 표면항원 억제 = mollugin, 항암 = RA-700 등 hexapeptide, 항산화 = rubiadin, 염료 = alizarin·purpurin")
f5("토근", "Ipecacuanhae Radix et Rhizoma 에서 구토중추를 자극해 최토 작용을 나타내는 alkaloid 는?", "cephaeline",
   ["emetine", "psychotrine", "ipecoside", "berberine"],
   "토근: 최토 = cephaeline(ipecac syrup), 거담·항아메바 = emetine(족보 2023-2 용도 = 거담·아메바성 이질·최토)")
f5("토근", "아메바성 이질 치료제로 쓰이는 Ipecacuanhae Radix et Rhizoma 의 alkaloid(세균성 적리에는 무효)는?", "emetine",
   ["cephaeline", "berberine", "palmatine", "hydrastine"],
   "토근 emetine = 항아메바(운동성 파괴·단백질 합성 억제)·거담. 세균성 적리에는 효과 없음")
f5("파극천", "Morindae Radix 에서 항우울·강장(스트레스 저항 증가) 작용을 나타내는 성분은?", "oligosaccharide(MW-97·nystose)",
   ["monotropein", "tectoquinone", "alizarin 1-methyl ether", "asperuloside"],
   "파극천: 항우울·강장 = oligosaccharide(MW-97·nystose), 뼈 보호 = anthraquinone(파골세포 억제)")
f5("커피두", "Coffeae Semen 에서 장 연동 촉진 작용을 나타내는 성분은?", "chlorogenic acid",
   ["caffeine", "theobromine", "cafestol", "theophylline"],
   "커피두: 중추 흥분·강심·이뇨 = caffeine, 장 연동 촉진 = chlorogenic acid")

# 방기과·마디풀과
f5("칼룸바", "Calumbae Radix 에서 대장암 항암 작용을 나타내는 furanoditerpene 은?", "columbin",
   ["palmatine", "jateorrhizine", "berberine", "sinomenine"],
   "칼룸바: 항암(대장암) = columbin. 대표 alkaloid palmatine. 족보 2024-1 칼룸바 효능 = 건위")
f5("방기", "부종·관절수종에 소염진통약으로 쓰는 방기과 생약에서 histamine 유리를 억제하는 alkaloid 는?", "sinomenine",
   ["palmatine", "magnoflorine", "acutumine", "berberine"],
   "Sinomeni Caulis et Rhizoma(방기, 족보 2025-2) → sinomenine(항과민·항염증, 관절염 치료)")
f5("대황", "대장성 사하제로 쓰는 생약에서 장내세균에 의해 rhein anthrone으로 바뀌어 사하 작용을 나타내는 배당체는?", "sennoside A",
   ["chrysophanol", "rhatannin I", "emodin", "physcion"],
   "Rhei Radix et Rhizoma(대황): sennoside(dianthrone 배당체) → 장내세균 → rhein anthrone. rhatannin = 수렴 tannin")
f5("하수오", "Polygoni Multiflori Radix 에서 신경 강장·혈구 신생(강장·강심) 작용을 나타내는 성분은?", "lecithin",
   ["2,3,5,4′-tetrahydroxystilbene-2-O-β-D-glucoside", "emodin", "6,7-dihydroxyligustilide", "rhein"],
   "하수오: 강장·강심 = lecithin(3.7%), 사하 = anthraquinone, 항산화 = stilbene glucoside(지표 성분)")

# 벼과·백합과
f5("의이인", "Coicis Semen 에서 항암 작용을 나타내는 지방산 ester 는?", "coixenolide",
   ["coixol", "coixan A", "karounidiol", "sulphoraphene"],
   "의이인 항암 = coixenolide(족보), 혈당강하 = coixan(다당류)")
f5("대산", "Allii Bulbus 에서 효소의 thiol기와 반응하여 항세균·항진균·항트리코모나스 작용을 나타내는 성분은?", "allicin",
   ["alliin", "S-allylcysteine", "scorodose", "voghieroside"],
   "대산: alliin(무취 전구체) → alliinase → allicin(냄새·항미생물). S-allylcysteine = 항암. 노트: 냄새 성분은 allicin 하나", src="노트(alliin vs allicin)")
f5("맥문동", "Liriopis seu Ophiopogonis Tuber 에서 IgM 억제로 항과민 작용을 나타내는 saponin 은?", "ophiopogonin D",
   ["ophiopogonone A", "timosaponin A-III", "sibiricoside A", "asparacoside"],
   "맥문동 항과민 = ophiopogonin D")
f5("여로", "Veratri Rhizoma 에서 혈관운동 중추를 억제해 혈압강하 작용을 나타내는 alkaloid 는?", "protoveratrine A",
   ["jervine", "veratrosine", "colchicine", "peimine"],
   "여로: 혈압강하 = protoveratrine A·B·veratramine(치료량과 중독량 차이가 매우 작음), 살충 = veratramine")
f5("절패모", "진해거담약(족보 2025-2)인 Fritillariae Thunbergii Bulbus 에서 진해 작용을 나타내는 steroidal alkaloid 는?", "peimine",
   ["jervine", "protoveratrine A", "colchicine", "timosaponin A-III"],
   "절패모 진해 = peimine(verticine)·peiminine. 석회 법제 → peimine N-oxide(독성↓·혈압강하↑)")
f5("지모", "Anemarrhenae Rhizoma 에서 혈당강하 작용을 나타내는 xanthone C-glycoside 는?", "mangiferin",
   ["timosaponin A-III", "nyasol", "sarsasapogenin", "ophiopogonin D"],
   "지모 혈당강하 = anemaran A~D(glycan)·mangiferin. 지표 성분 mangiferin(노트)", src="노트(mangiferin 0.7%)")
f5("토복령", "매독·수은 중독에 쓰는 생약에서 통풍(요산) 억제·신장 보호 작용을 나타내는 flavonoid 는?", "astilbin",
   ["smilax saponin A", "dioscin", "colchicine", "engeletin"],
   "Smilacis Rhizoma(토복령, 족보 2025-2 매독): 통풍 억제·신장 보호 = astilbin·resveratrol. colchicine은 콜히쿰자의 통풍 발작 치료 성분")
f5("황정", "Polygonati Rhizoma 에서 혈당강하 작용을 나타내는 성분은?", "steroidal saponin PO-2",
   ["sibiricoside A", "kingianoside A", "mangiferin", "polygonaquinone"],
   "황정 혈당강하 = steroidal saponin PO-2. 대표 성분 sibiricoside")
f5("콜히쿰자", "통풍 발작 시 백혈구의 요산 탐식·호중구 탈과립을 억제하는 tropolone alkaloid 는?", "colchicine",
   ["astilbin", "demecolcine", "jervine", "colchicoside"],
   "Colchici Semen(콜히쿰자) → colchicine(통풍 치료, tubulin 결합 → 염색체 배가). astilbin(토복령)은 통풍(요산) 억제·신장 보호 성분. allopurinol은 합성 의약품(이 범위 생약 성분 아님)")

# 천남성과·마과·가지과·난초과·택사과·사초과·수련과
f5("석창포", "Acori Graminei Rhizoma 에서 항경련 작용을 나타내는 정유 성분은?", "α-asarone",
   ["β-asarone", "methyleugenol", "acoradin", "caryophyllene"],
   "석창포: 항경련 = α-asarone, 주성분 = β-asarone, 진정·진경 = 정유(GABA↑)")
f5("산약", "Dioscoreae Rhizoma 에서 반합성 스테로이드 호르몬 원료로 쓰이는 aglycone 은?", "diosgenin",
   ["dioscin", "batatasin I", "allantoin", "dioscorin"],
   "산약 dioscin의 aglycone = diosgenin(스테로이드 호르몬 원료)")
f5("스코폴리아근", "Scopoliae Rhizoma 에서 진정·최면 작용을 나타내는 tropane alkaloid 는?", "scopolamine",
   ["atropine", "scopoletin", "apoatropine", "physostigmine"],
   "스코폴리아근: 진정·최면 = scopolamine, 위궤양 억제·소장 운동 억제 = atropine, 혈압강하·담즙 분비 = scopoletin")
f5("천마", "두통·현기증에 진정·진경약으로 쓰는 생약의 대표 phenol 배당체는?", "gastrodin",
   ["β-asarone", "valerenic acid", "cyperene", "β-eudesmol"],
   "Gastrodiae Rhizoma(천마) → gastrodin(진정·진경·진통). 뇌세포 보호 = vanillin·p-hydroxybenzaldehyde")
f5("택사", "Alismatis Rhizoma 에서 P-gp를 억제해 다제내성(MDR)을 역전시키는 성분은?", "alisol B 23-acetate",
   ["alisol B", "alisol A", "alismol", "alismoxide"],
   "택사: P-gp 억제 = alisol B 23-acetate, 파골세포 억제(고칼슘혈증↓) = alisol B")
f5("택사", "Alismatis Rhizoma 에서 파골세포를 억제해 고칼슘혈증을 줄이는 성분은?", "alisol B",
   ["alisol B 23-acetate", "alisol C", "alismol", "alismoxide"],
   "택사 alisol B = 파골세포 억제")
f5("향부자", "Cyperi Rhizoma 에서 PG 생합성 억제(항염증)·항말라리아 작용을 나타내는 sesquiterpenoid 는?", "α-cyperone",
   ["cyperene", "cyperol", "rotundine A", "oleanolic acid"],
   "향부자: 항염증·항말라리아 = α-cyperone. 주성분 = cyperene. 족보 2025-2 약리 아닌 것 = 교감신경 억제")
f5("천골", "Nupharis Rhizoma 에서 중추 억제 작용을 나타내는 quinolizidine alkaloid 는?", "deoxynupharidine",
   ["nupharin A", "thiobinupharidine", "matrine", "sinomenine"],
   "천골: 중추 억제 = deoxynupharidine, 항암 = thioalkaloid, 이뇨(울혈성 부종). nupharin = tannin")

# 십자화과·이나무과·야자과·갈매나무과·육두구과·질경이과·마전과
f5("개자", "가루를 반죽해 피부 자극 습포제로 쓰는 생약의 glucosinolate 는?", "sinigrin",
   ["sulphoraphene", "helveticoside", "pharbitin", "linamarin"],
   "Brassicae Semen(개자) → sinigrin → myrosinase → allyl isothiocyanate. 노트: 십자화과 씨 = glucosinolate(견우자만 수지배당체)", src="노트(황 화합물 생약)")
f5("대풍자", "한센병(나병) 치료에 쓰는 생약에서 나균을 억제하는 cyclopentenyl 지방산은?", "hydnocarpic acid",
   ["coixenolide", "linoleic acid", "erucic acid", "α-linolenic acid"],
   "Hydnocarpi Semen(대풍자, 족보 2025-2) → 대풍자유의 cyclopentenyl 지방산(hydnocarpic acid·chaulmoogric acid·gorlic acid)")
f5("빈랑자", "조충 구제에 쓰는 야자과 생약에서 muscarinic 작용약으로 부교감신경을 흥분시키는 pyridine alkaloid 는?", "arecoline",
   ["physostigmine", "guvacine", "nicotine@생약 성분이 아님(고삼 matrine이 nicotine 같은 작용)", "arecatannin"],
   "Arecae Semen(빈랑자) → arecoline(muscarinic 작용약). physostigmine(카라발두)은 ChE 억제. 조충 구제 성분은 카드에 따로 적혀 있지 않음")
f5("산조인", "불면증(최면약)에 쓰는 생약의 flavonoid 중 진정 작용이 가장 강한 것은?", "swertisin",
   ["spinosin", "sanjoinine A", "gastrodin", "valerenic acid"],
   "Zizyphi Semen(산조인): 진정 = saponin(jujuboside A)·flavonoid(swertisin이 가장 강함)·지방유. 볶은 산조인이 더 강함")
f5("육두구", "구풍(복부 팽만)제로 쓰는 Myristicae Semen 에서 구풍·건위 작용을 나타내는 성분은?", "eugenol",
   ["myristicin", "safrole", "dihydroguaiaretic acid", "malabaricone A"],
   "육두구: 구풍·건위 = eugenol, 환각 = myristicin(족보), 항암 = dihydroguaiaretic acid")
f5("차전자", "Plantaginis Semen 에서 진해 작용을 나타내는 성분은?", "plantaginin",
   ["plantasan", "aucubin", "acteoside", "catalpol"],
   "차전자: 진해 = plantaginin, 완하 = 종피 점액질(plantasan)")
f5("호미카", "Strychni Semen 에서 척수 반사 흥분성을 높여 중추 흥분(중독 시 후궁반장)을 일으키는 alkaloid 는?", "strychnine",
   ["brucine", "loganin", "physostigmine", "colchicine"],
   "호미카: 중추 흥분 = strychnine, 건위(위액 분비) = strychnine·brucine. brucine은 HNO₃ 검출에도 씀")

# ════════ 생성 ════════

SQ = "/home/claude/study-quiz/decks/pharmacognosy"
FAM = json.load(open(os.path.join(HERE, "fam_order.json")))
fam_of = {d: f for d, f in FAM}
FORDER = []
for _d, _f in FAM:
    if _f not in FORDER: FORDER.append(_f)
ORDER = [d for d, _ in sorted([(d, f) for d, f in FAM if d in D], key=lambda x: (FORDER.index(x[1]), [a for a, _ in FAM].index(x[0])))]
assert set(ORDER) == set(D) == set(E), (set(D) ^ set(E))
rng = random.Random(20261219)
SUBJ = "생약학 족보"

# ── 카드 읽기(이름 가린 카드의 ○○를 생약명으로, □□는 '다른 생약'으로) ──
CARD, GRADE, JLINE = {}, {}, {}
for f in sorted(glob.glob(f"{SQ}/final-w*-card-name.json")):
    for q in json.load(open(f))["questions"]:
        d = q["answer"]
        t = q["question"].split("📇", 1)[1]
        CARD[d] = t.replace("○○", d).replace("□□", "(다른 생약)")
        for l in q["explanation"].split("\n"):
            if l.startswith("📊"): GRADE[d] = l
            if l.startswith("★ 족보"): JLINE[d] = l

def card_lines(d, keys=("약리", "응용")):
    out, cur = [], None
    for l in CARD[d].split("\n"):
        if re.match(r"^[가-힣()]+:", l) and not l.startswith("·"):
            cur = l.split(":", 1)[0]
            if cur in keys: out.append(l)
        elif l.startswith("·") and cur in keys:
            out.append(l)
    return out

def norm(s):
    s = s.lower().replace("₁", "1").replace("₂", "2").replace("₃", "3").replace("′", "'")
    return re.sub(r"[\s·,()\-]", "", s)

def comp_text(d):  # 성분+약리 줄(성분 소속 검사용)
    return norm(CARD[d])

def eff_text(d):  # 효능 진위 검사용 텍스트: 카드 약리·응용·주의 + E 데이터
    x = E[d]
    t = "\n".join(card_lines(d, ("약리", "응용", "주의", "특징"))) + " " + x["eff"] + " " + " ".join(e.split("|")[0] for e in x["extras"])
    return t

STOP = {"작용", "치료", "생성", "촉진", "억제", "분비", "증상", "구제", "연고", "효과", "질환", "개선", "보호", "강화", "사용", "원료", "정맥주사", "외용"}
PRE_STOP = {"완고", "대장", "급성", "초기", "농업", "피부", "목에", "열성", "자궁", "고혈"}
def toks(label):
    ts = [t for t in re.findall(r"[가-힣A-Za-z]{2,}", label) if t not in STOP]
    out = set(ts) | {t[:2] for t in ts if len(t) >= 3 and re.match(r"[가-힣]{2}", t[:2]) and t[:2] not in PRE_STOP}
    out |= {t[-2:] for t in ts if len(t) >= 4 and re.match(r"[가-힣]{2}", t[-2:]) and t[-2:] not in PRE_STOP}
    for t in ts:
        for k, v in SYN.items():
            if k in t: out.update(v)
    return out

def plausible_true(d, label):
    """label(다른 생약의 효능)이 d에도 해당할 수 있으면 True(→ 함정·오답으로 쓰지 않음)."""
    t = eff_text(d)
    if any(tok in t for tok in toks(label)): return True
    if label in NO_TRAP.get(d, []): return True
    return False

ALIAS = {"gentiopicroside": ["gentiopicrin"], "gentiopicrin": ["gentiopicroside"], "acteoside": ["verbascoside"],
         "peimine": ["verticine"], "G-strophanthin": ["ouabain"], "physostigmine": ["eserine"], "prunuside": ["multiflorin A"],
         "sanjoinine A": ["frangufoline"]}
def has_comp(d, comp):
    names = [comp.split("(")[0].strip()] + ALIAS.get(comp.split("(")[0].strip(), [])
    return any(len(norm(c)) >= 3 and norm(c) in comp_text(d) for c in names)

def kfam(d):  # "콩과 Leguminosae"
    return fam_of[d]
def flat(d):
    return kfam(d).split()[-1]
def head(d):
    return f"{D[d]['latin']} = {d} ({kfam(d)})"
def who(d):
    return f"{d}({D[d]['latin']})"

def src_line(d, extra=""):
    parts = []
    if JOK.get(d): parts.append("족보 " + JOK[d])
    if E[d].get("flag"): parts.append("카드(⚠ 해당 칸은 일반 지식 보충 표시 — 약전·교재 원문 미확인)")
    parts.append("창작 해설(효능 축·카드 덱)")
    if extra: parts.append(extra)
    return "근거: " + " / ".join(parts)

def tail(d):
    out = []
    if d in GRADE: out.append(GRADE[d])
    if d in JLINE: out.append(JLINE[d])
    return out

def card_block(d):
    ls = card_lines(d)
    return ["", "카드 약리·응용"] + ls if ls else []

def fam_neighbors(d):
    """같은 과 → 앞뒤 과 순으로 다른 생약."""
    fi = FORDER.index(kfam(d))
    same = [x for x in ORDER if x != d and kfam(x) == kfam(d)]
    others = sorted([x for x in ORDER if kfam(x) != kfam(d)], key=lambda x: (abs(FORDER.index(kfam(x)) - fi), ORDER.index(x)))
    return same, others

def pair(x):
    return f"{E[x]['rep']} · {E[x]['eff']}"

QS4, QS5 = [], []   # (drug, question dict)

# ── ④-1 대표 성분 · 효능 묶음 ──
def q_main(d):
    x = E[d]
    same, others = fam_neighbors(d)
    same = same[:]; rng.shuffle(same)
    cand = [y for y in same + others if E[y]["rep"] and not has_comp(d, E[y]["rep"]) and norm(E[y]["rep"]) != norm(x["rep"] or "")]
    if not x["rep"]:
        # 성분 자료 없음 → 효능만 묻는다
        ch_d, seen = [], {x["eff"]}
        for y in same + others:
            if E[y]["eff"] in seen or plausible_true(d, E[y]["eff"]): continue
            ch_d.append(y); seen.add(E[y]["eff"])
            if len(ch_d) == 4: break
        ch = [x["eff"]] + [E[y]["eff"] for y in ch_d]
        rng.shuffle(ch)
        ex = [head(d), f"정답: {x['eff']}", "※ 자료(카드·성분 축)에 이 생약의 성분이 없어 효능만 묻는다."] + card_block(d) + ["", "보기 풀이"]
        for c in ch:
            if c == x["eff"]: ex.append(f"✔ {c} → {d}")
            else:
                y = next(y for y in ch_d if E[y]["eff"] == c); ex.append(f"✗ {c} → {who(y)}의 효능")
        ex += [""] + tail(d) + [src_line(d)]
        return {"question": f"[효능 · {flat(d)}] {D[d]['latin']} 의 효능으로 옳은 것은?", "choices": ch, "answer": x["eff"], "explanation": "\n".join(ex)}
    correct = pair(d)
    # 함정 A(이 성분 + Y의 효능), 함정 B(X의 성분 + 이 효능), 그리고 X·Y의 원래 묶음.
    # → 성분·효능이 각각 두 번씩 나와 '겹치는 것 고르기'로는 정답을 못 찾게 한다.
    def okY(y):
        return (E[y]["rep"] and not has_comp(d, E[y]["rep"]) and norm(E[y]["rep"]) != norm(x["rep"])
                and E[y]["eff"] != x["eff"] and not plausible_true(d, E[y]["eff"]))
    Y = next((y for y in same + others if okY(y)), None)
    X = next((y for y in cand if y != Y and E[y]["eff"] != x["eff"] and (not Y or (E[y]["eff"] != E[Y]["eff"] and norm(E[y]["rep"]) != norm(E[Y]["rep"])))), None)
    assert X and Y, d
    opts = [("ok", d, correct), ("A", Y, f"{x['rep']} · {E[Y]['eff']}"), ("B", X, f"{E[X]['rep']} · {x['eff']}"),
            ("P", X, pair(X)), ("P", Y, pair(Y))]
    assert len({o[2] for o in opts}) == 5, (d, opts)
    rng.shuffle(opts)
    ex = [head(d), f"정답: {correct}"]
    if x.get("link"): ex.append("연결: " + x["link"])
    ex += card_block(d) + ["", "보기 풀이"]
    for k, y, t in opts:
        if k == "ok": ex.append(f"✔ {t} → {d}의 성분·효능")
        elif k == "A": ex.append(f"✗ {t} → 함정: {x['rep']}은(는) {d}의 성분이 맞지만 '{E[y]['eff']}'은(는) {who(y)}의 효능")
        elif k == "B": ex.append(f"✗ {t} → 함정: '{x['eff']}'은(는) {d}의 효능이 맞지만 {E[y]['rep']}은(는) {who(y)}의 성분")
        else: ex.append(f"✗ {t} → {who(y)}의 성분·효능")
    ex += [""] + tail(d) + [src_line(d)]
    return {"question": f"[효능 · {flat(d)}] {D[d]['latin']} 의 성분 · 효능 묶음으로 옳은 것은?",
            "choices": [o[2] for o in opts], "answer": correct, "explanation": "\n".join(ex)}

L4 = "ㄱㄴㄷㄹ"
def ans_variants(idx):
    ls = [L4[i] for i in sorted(idx)]
    return ["".join(ls), ",".join(ls), ", ".join(ls), " ".join(ls)]

def q_multi(d, stmts, stem_extra="", src_extra=""):
    """stmts: [(label, True/False, note)]"""
    lines = [f"{L4[i]}. {s[0]}" for i, s in enumerate(stmts)]
    idx = [i for i, s in enumerate(stmts) if s[1]]
    av = ans_variants(idx)
    ex = [head(d), f"정답: {av[2]}", "", "보기 풀이"]
    for i, (lab, ok, note) in enumerate(stmts):
        ex.append(f"{'✔' if ok else '✗'} {L4[i]}. {lab} → {note}")
    ex += [""] + tail(d) + [src_line(d, src_extra)]
    q = f"[효능 · {flat(d)}] {stem_extra}{D[d]['latin']} 의 효능·약리로 옳은 것을 모두 고르시오.\n" + "\n".join(lines)
    return {"question": q, "answer": av, "strict": True, "explanation": "\n".join(ex)}

def false_labels(d, n, avoid):
    out = []
    for lab in E[d]["neg"]:
        if len(out) >= n: break
        if lab in avoid: continue
        out.append((lab, False, f"{d}의 효능 아님(자료에 '효능 아님'으로 명시)")); avoid.add(lab)
    pool = [(lab, y) for lab, y in FALSE_POOL if y != d]
    rng.shuffle(pool)
    for lab, y in pool:
        if len(out) >= n: break
        if lab in avoid or plausible_true(d, lab): continue
        out.append((lab, False, f"{who(y)}의 효능")); avoid.add(lab)
    return out

def extras(d):
    res = []
    for e in E[d]["extras"]:
        lab, _, comp = e.partition("|")
        res.append((lab, comp))
    return res

def q_extras(d):
    ex = extras(d)
    if not ex: return []
    trues = ex if len(ex) >= 2 else [(E[d]["eff"], E[d]["rep"] or "")] + ex
    chunks = [trues[i:i + 3] for i in range(0, len(trues), 3)]
    if len(chunks) > 1 and len(chunks[-1]) == 1:  # 마지막 1개면 앞에서 하나 당겨 2+2
        chunks[-1].insert(0, chunks[-2].pop())
    out = []
    avoid = set()
    for ch in chunks:
        st = [(lab, True, f"{d}의 효능·약리" + (f" ({c})" if c else "")) for lab, c in ch]
        st += false_labels(d, 4 - len(st), avoid)
        rng.shuffle(st)
        out.append(q_multi(d, st))
    return out

def q_notuse(d):
    x = E[d]
    if not x["neg"]: return []
    trues = [x["eff"]] + [lab for lab, _ in extras(d)]
    trues = [t for t in trues if len(t) <= 40][:4]
    if len(trues) < 4: return []
    ans = x["neg"][0]
    ch = trues + [ans]
    rng.shuffle(ch)
    ex = [head(d), f"정답: {ans} — {d}의 효능이 아님", "", "보기 풀이"]
    for c in ch:
        ex.append(f"✔ {c} → {d}의 효능 아님" if c == ans else f"✗ {c} → {d}의 효능 맞음")
    if x.get("negnote"): ex += ["", x["negnote"]]
    ex += [""] + tail(d) + [src_line(d, "창작 해설(효능 아닌 것 축)")]
    return [{"question": f"[효능 · {flat(d)}] {x['latin_override'] if x.get('latin_override') else D[d]['latin']} 의 효능·약리로 알맞지 않은 것은?",
             "choices": ch, "answer": ans, "explanation": "\n".join(ex)}]

def q_jset(d):
    out = []
    for stem, items, yr in JSETS.get(d, []):
        st = [(lab, ok, (f"{d}의 효능" if ok else f"{d}의 효능 아님") + f" (족보 {yr})") for lab, ok in items]
        out.append(q_multi(d, st, stem_extra="[족보 원형] ", src_extra=""))
    return out

for d in ORDER:
    QS4.append((d, q_main(d)))
    for q in q_jset(d): QS4.append((d, q))
    for q in q_extras(d): QS4.append((d, q))
    for q in q_notuse(d): QS4.append((d, q))

# ── ⑤ 효능 → 성분 ──
COMPIDX = {}
def comp_section(d):
    out, on = [], False
    for l in CARD[d].split("\n"):
        if l.startswith("성분:"): on = True; continue
        if on and l.startswith("·"): out.append(l)
        elif on: break
    t = "\n".join(out).lower()
    return t.replace("₁", "1").replace("₂", "2").replace("₃", "3")

def owners(c):
    name = c.split("(")[0].strip().lower().replace("₁", "1").replace("₂", "2").replace("₃", "3")
    names = [name] + [a.lower() for a in ALIAS.get(c.split("(")[0].strip(), [])]
    pat = [re.compile(r"(?<![a-z0-9α-ω])" + re.escape(n) + r"(?![a-z])") for n in names if len(n) >= 3]
    res = [d for d in ORDER if any(p.search(comp_section(d)) for p in pat)]
    if not res:  # "platycodin D" → 카드에는 "platycodin A·C·D" 식으로 적힌 경우: 첫 낱말로 찾음
        w = re.split(r"[\s(]", name)[0]
        if len(w) >= 5:
            p1 = re.compile(r"(?<![a-z0-9α-ω])" + re.escape(w))
            res = [d for d in ORDER if p1.search(comp_section(d))]
    if not res:  # 성분 칸에 없고 약리 칸에만 적힌 성분
        res = [d for d in ORDER if any(p.search(CARD[d].lower()) for p in pat)]
    return res

for it in AX5:
    d, stem, ans, dis, why = it["drug"], it["stem"], it["answer"], it["dis"], it["why"]
    dis_names = [x.split("@")[0] for x in dis]
    ch = [ans] + dis_names
    assert len(set(ch)) == 5, it
    rng.shuffle(ch)
    ex = [head(d), f"정답: {ans}", "핵심: " + why, "", "보기 풀이"]
    for c in ch:
        if c == ans:
            ex.append(f"✔ {c} → {who(d)}")
        else:
            src = next(x for x in dis if x.split("@")[0] == c)
            if "@" in src:
                o = src.split("@", 1)[1]
                own_s = who(o) if o in D else o
            else:
                own = owners(c)
                own_s = "·".join(who(o) for o in own) if own else "이 범위 생약 카드에 없는 성분"
            ex.append(f"✗ {c} → {own_s}")
    ex += [""] + tail(d) + [src_line(d, it.get("src", ""))]
    QS5.append((d, {"question": f"[효능→성분 · {flat(d)}] {stem}", "choices": ch, "answer": ans, "explanation": "\n".join(ex)}))
QS5.sort(key=lambda t: ORDER.index(t[0]))

# ── 덱 쓰기 ──
def kfam_short(d):
    return kfam(d).split()[0]

def write(qs, outdir, prefix, label, num):
    os.makedirs(outdir, exist_ok=True)
    for f in glob.glob(os.path.join(outdir, "*.json")): os.remove(f)
    files = []
    for k in range(0, len(qs), 10):
        chunk = qs[k:k + 10]
        n = k // 10 + 1
        fams = []
        for d, _ in chunk:
            if kfam_short(d) not in fams: fams.append(kfam_short(d))
        title = f"{num} {label} {n:02d} · {'·'.join(fams)} ({k + 1}~{k + len(chunk)})"
        deck = {"deckId": f"pharmacognosy-refine-{prefix}-{n:02d}", "subject": SUBJ, "title": title, "questions": []}
        for i, (_, q) in enumerate(chunk, 1):
            deck["questions"].append({"id": i, **q})
        fn = f"{prefix}-{n:02d}.json"
        json.dump(deck, open(os.path.join(outdir, fn), "w"), ensure_ascii=False, indent=1)
        files.append(fn)
    return files

f4 = write(QS4, os.path.join(HERE, "out", "ax4"), "ax4-use", "효능", "④")
f5 = write(QS5, os.path.join(HERE, "out", "ax5"), "ax5-use2comp", "효능→성분", "⑤")
print("ax4", len(f4), "decks", len(QS4), "questions")
print("ax5", len(f5), "decks", len(QS5), "questions")
