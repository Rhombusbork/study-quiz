# 약품생화학Ⅱ 기말(레닌저 22–28장) 예상 서술형. 형식은 mid.py와 같음.
Q = []
def q(th, p, stem, kw, ans):
    Q.append((th, p, stem, kw, ans))

T = "단백질 합성 저해제·독소"
q(T, "★★★", "tetracycline, streptomycin, chloramphenicol, erythromycin의 표적(리보솜 소단위)과 저해 단계를 각각 쓰시오.", "tetracycline = 30S A자리 aminoacyl-tRNA 결합 차단 · streptomycin = 30S 오독·개시 방해 · chloramphenicol = 50S peptidyl transferase · erythromycin = 50S 출구 터널(전위)",
  ["tetracycline: 30S의 A자리에 결합 → aminoacyl-tRNA가 들어오지 못함", "streptomycin(aminoglycoside): 30S에 결합 → 낮은 농도에서 암호 오독, 높으면 개시 억제", "chloramphenicol: 50S peptidyl transferase 저해(세균·미토콘드리아·엽록체), 세포질 80S는 영향 없음", "erythromycin(macrolide): 50S 출구 터널에 결합 → 전위·사슬 연장 차단"])
q(T, "★★★", "puromycin이 단백질 합성을 조기 종결시키는 기전을 구조(aminoacyl-tRNA 유사체)와 함께 설명하시오.", "tyrosyl-tRNA 3′ 끝 유사 · A자리 진입 · 펩타이드 결합 형성 · 아마이드 결합(가수분해 안 됨) · peptidyl-puromycin 방출 · 원핵·진핵 모두",
  ["puromycin은 aminoacyl-tRNA(Tyr-tRNA)의 3′ 말단 aminoacyl-adenosine과 닮았다", "A자리에 들어가 peptidyl transferase가 자라던 사슬을 puromycin의 아미노기에 옮긴다", "ester가 아닌 amide 결합이라 다음 전위가 안 되고 peptidyl-puromycin이 떨어져 나감 → 조기 종결", "원핵·진핵 리보솜 모두 저해(치료제로는 못 씀)"])
q(T, "★★★", "디프테리아 독소가 진핵세포 단백질 합성을 멈추는 기전을 쓰고, 콜레라 독소와 공통점·차이점을 비교하시오.", "NAD⁺의 ADP-ribose → eEF2 diphthamide · 전위 정지 · 촉매적(한 분자로 세포 사멸) · 콜레라 독소 = Gsα ADP-ribosylation · GTPase 억제 · cAMP↑",
  ["디프테리아 독소(A 단편)는 NAD⁺의 ADP-ribose를 eEF2의 변형 His(diphthamide)에 옮긴다", "ADP-ribosyl-eEF2는 전위를 못 해 단백질 합성 정지 → 세포 사멸, 효소라 한 분자로도 세포를 죽임", "공통점: 둘 다 NAD⁺ 의존 ADP-ribosyltransferase(A–B 독소)", "차이점: 콜레라 독소는 Gsα의 Arg을 ADP-ribosylation해 GTPase 활성을 없앰 → adenylyl cyclase 계속 활성 → cAMP↑ → CFTR Cl⁻ 유출·설사"])
q(T, "★★★", "ricin(또는 shiga toxin)이 리보솜을 불활성화하는 기전을 쓰시오.", "A–B 독소 · B 사슬 = 당 결합·세포 진입 · A 사슬 = N-glycosidase · 28S rRNA 특정 A 탈퓨린 · EF 결합 불가 · 단백질 합성 정지",
  ["ricin(피마자)은 A·B 두 사슬: B 사슬이 세포 표면 galactose에 결합해 세포 안으로 들어옴", "A 사슬은 N-glycosidase로 진핵 60S의 28S rRNA(sarcin-ricin loop)의 특정 adenine을 떼어냄", "신장인자(EF)가 결합하지 못해 단백질 합성이 멈춤", "shiga toxin(이질균)·verotoxin도 같은 기전"])
q(T, "★★", "cycloheximide, fusidic acid, kirromycin의 표적과 쓰임을 쓰시오.", "cycloheximide = 진핵 80S 60S peptidyl transferase/전위 · fusidic acid = EF-G 리보솜에 고정 · kirromycin = EF-Tu–GDP 고정",
  ["cycloheximide: 진핵 80S(60S)의 전위를 저해 → 진핵 단백질 합성 연구에 사용", "fusidic acid: EF-G·GDP가 리보솜에서 떨어지지 못하게 해 다음 단계 정지", "kirromycin: EF-Tu가 GTP 가수분해 후에도 리보솜에 붙어 있게 함(일반 지식 ⓘ)"])
q(T, "★★", "aminoglycoside(streptomycin)에 대한 세균의 내성 기전 3가지를 쓰시오. (penicillin 내성 문항 연장)", "약물 수식 효소(acetyl·phosphoryl·adenylyl transferase) · 표적(16S rRNA·S12) 돌연변이·메틸화 · 투과성 감소·유출 펌프",
  ["① 약물을 acetylation·phosphorylation·adenylylation하는 효소(플라스미드)", "② 표적 변화: ribosomal protein S12나 16S rRNA 돌연변이·메틸화", "③ 세포 안 축적 감소: 막 투과성 저하, 유출 펌프(일반 지식 ⓘ)"])

T = "단백질 합성 기전"
q(T, "★★★", "aminoacyl-tRNA synthetase의 2단계 반응과 교정(proofreading) 기전을 Ile-tRNA synthetase의 Val 배제로 설명하시오.", "aminoacyl-AMP(ATP → PPi) · tRNA 3′ A에 ester · 2단계 체(double sieve) · 가수분해 자리에서 Val-AMP·Val-tRNA 제거 · 오류 1/40,000",
  ["1단계: 아미노산 + ATP → aminoacyl-adenylate(aminoacyl-AMP) + PPi", "2단계: aminoacyl기를 tRNA 3′ 끝 A의 2′ 또는 3′-OH로 → aminoacyl-tRNA + AMP", "Ile-tRNA synthetase는 활성자리에서 큰 아미노산을 배제하고, 따로 있는 편집 자리에서 잘못 붙은 Val-AMP·Val-tRNA^Ile를 가수분해", "이 두 번 거르기로 오류율이 약 1/40,000로 낮아짐"])
q(T, "★★★", "세균 번역 개시 과정을 30S, IF-1·2·3, Shine-Dalgarno 서열, fMet-tRNA^fMet을 넣어 단계별로 쓰시오.", "IF-3 = 30S·50S 해리 · IF-1 = A자리 차단 · Shine-Dalgarno ↔ 16S rRNA 3′ 끝 · IF-2(GTP)가 fMet-tRNA를 P자리로 · 50S 결합·GTP 가수분해 → 70S 개시 복합체",
  ["IF-3가 30S를 50S에서 떼어 놓고, IF-1이 A자리를 막는다", "mRNA의 Shine-Dalgarno 서열이 16S rRNA 3′ 끝과 염기쌍 → 개시 AUG가 P자리에 놓임", "IF-2·GTP가 fMet-tRNA^fMet을 P자리 AUG로 데려옴(fMet = formyl-Met)", "50S가 붙으며 IF-2의 GTP 가수분해, 개시인자들 방출 → 70S 개시 복합체"])
q(T, "★★★", "번역 연장의 3단계(EF-Tu, peptidyl transferase, EF-G)를 GTP 사용과 함께 설명하고, peptidyl transferase가 ribozyme인 근거를 쓰시오.", "EF-Tu·GTP가 aminoacyl-tRNA → A자리 · 코돈 맞으면 GTP 가수분해·EF-Ts 재생 · 23S rRNA가 펩타이드 결합 촉매 · EF-G·GTP 전위 · 연장 1회 GTP 2개",
  ["① EF-Tu·GTP·aminoacyl-tRNA가 A자리로, 코돈–안티코돈이 맞으면 GTP 가수분해 후 EF-Tu·GDP 방출(EF-Ts가 재생)", "② peptidyl transferase: P자리 사슬을 A자리 아미노산의 아미노기로 옮겨 펩타이드 결합", "③ EF-G·GTP가 리보솜을 한 코돈 이동(전위): A → P, P → E", "펩타이드 결합 형성 자리에는 단백질이 없고 23S rRNA만 있다 → ribozyme", "연장 1회 GTP 2개 + 아미노산 활성화 ATP 2당량 = 고에너지 결합 4개"])
q(T, "★★", "유전암호의 특징(축퇴성·겹치지 않음·보편성·wobble)을 쓰고, wobble 가설로 61개 코돈을 32개보다 적은 tRNA로 읽는 이유를 설명하시오.", "삼중 코돈 · 64개 중 61 아미노산·3 종결 · 축퇴 · 코돈 3번째·안티코돈 1번째 느슨 · inosine(I) = U·C·A 짝 · 최소 32 tRNA",
  ["삼중 코돈, 겹치지 않고 띄어 읽지 않음, 64개 중 61개가 아미노산, 3개(UAA·UAG·UGA)는 종결, 거의 보편적", "축퇴: 아미노산 하나에 코돈 여러 개(대개 3번째 염기만 다름)", "wobble: 코돈 3번째와 안티코돈 1번째(5′) 염기의 짝은 느슨 — G는 U·C, inosine은 U·C·A와 짝", "그래서 tRNA 하나가 여러 코돈을 읽어 61개 코돈에 최소 32개 tRNA면 충분"])
q(T, "★★", "번역 후 단백질이 소포체로 가는 과정(신호 서열 → SRP → 수용체 → translocon)을 단계별로 쓰시오.", "N말단 신호 서열 · SRP(GTP) 결합·번역 일시 정지 · SRP 수용체(ER) · translocon(Sec61) · 신호 펩티다아제 · 공동번역 수송",
  ["N말단 소수성 신호 서열이 리보솜에서 나오면 SRP(signal recognition particle)가 결합 → 번역 일시 정지", "SRP–리보솜이 ER 막의 SRP 수용체로(둘 다 GTP 결합)", "리보솜이 translocon(Sec61)에 붙고 GTP 가수분해로 SRP 방출 → 번역 재개, 사슬이 ER 내강으로", "signal peptidase가 신호 서열 제거 → 당화·접힘 → Golgi"])
q(T, "★★★", "유비퀴틴–프로테아솜에 의한 단백질 분해 과정을 E1·E2·E3와 26S 프로테아솜으로 쓰고, bortezomib의 표적을 쓰시오.", "E1(ATP 활성화, thioester) · E2(conjugating) · E3(ligase, 기질 인식) · Lys48 다중유비퀴틴 · 26S(19S 조절 + 20S 핵심) · N-말단 규칙 · bortezomib = 20S β5 저해 · 다발성 골수종",
  ["E1: ubiquitin C말단을 ATP로 활성화해 자기 Cys와 thioester", "E2: ubiquitin을 넘겨받음", "E3: 기질 단백질을 골라 Lys에 ubiquitin 연결 → 반복해 Lys48 다중유비퀴틴 사슬", "26S 프로테아솜: 19S 조절 입자가 인식·펼침(ATP), 20S 핵심이 짧은 펩타이드로 분해", "N말단 아미노산이 반감기를 정함(N-end rule)", "bortezomib: 20S의 β5(chymotrypsin 유사) 활성을 저해 → 다발성 골수종 치료(일반 지식 ⓘ)"])
q(T, "★", "번역 후 수식 5가지를 쓰고 각각 예를 드시오.", "N-formylMet 제거 · 인산화(Ser·Thr·Tyr) · 당화 · 지질 부착(prenylation·palmitoylation, Ras) · 이황화 결합 · 단백질 분해 가공(zymogen, insulin) · γ-carboxylation(비타민 K)",
  ["N말단 fMet·Met 제거, 신호 서열 절단", "인산화(Ser·Thr·Tyr), 메틸화·아세틸화", "당화(N-연결 Asn, O-연결 Ser/Thr)", "지질 부착: farnesylation(Ras), palmitoylation, GPI anchor", "γ-carboxylation(혈액응고인자, 비타민 K, warfarin이 방해)", "단백질 분해 가공(proinsulin → insulin, zymogen 활성화), 이황화 결합"])

T = "DNA 복제·토포아이소머레이스"
q(T, "★★★", "대장균 DNA 복제 분기점에서 작용하는 효소·단백질을 순서대로 쓰고 선도가닥·지연가닥 합성을 설명하시오.", "DnaA(oriC) · DnaB helicase · SSB · DNA gyrase · primase(DnaG) · Pol III(β-sliding clamp) · Okazaki 절편 · Pol I(primer 제거, 5′→3′ exonuclease) · DNA ligase(NAD⁺)",
  ["개시: DnaA가 oriC에 결합해 DNA를 풀고 DnaB helicase를 적재", "helicase가 이중나선을 풀고 SSB가 단일가닥 보호, DNA gyrase가 앞쪽 양성 초나선 해소", "primase(DnaG)가 RNA primer 합성", "Pol III(β clamp로 연속성↑)가 5′→3′ 방향으로: 선도가닥은 연속, 지연가닥은 Okazaki 절편(1–2 kb)", "Pol I이 5′→3′ exonuclease로 primer를 제거하고 DNA로 채움 → DNA ligase(대장균은 NAD⁺)가 틈 연결"])
q(T, "★★★", "DNA polymerase의 3′→5′ exonuclease 교정 기능과 복제의 높은 정확도가 만들어지는 단계들을 쓰시오.", "염기쌍 기하 선택(10⁻⁴~10⁻⁵) · 3′→5′ exonuclease 교정(×10²~10³) · 불일치 복구(×10²~10³) · 최종 10⁻⁹~10⁻¹⁰",
  ["① 활성자리에서 올바른 염기쌍 모양만 맞음 → 오류 10⁻⁴~10⁻⁵", "② 잘못 넣으면 3′→5′ exonuclease 자리로 옮겨 제거(교정) → 100–1000배", "③ 복제 후 불일치 복구(methyl-directed mismatch repair) → 다시 100–1000배", "최종 오류 약 10⁻⁹~10⁻¹⁰ / 염기"])
q(T, "★★★", "텔로머레이스의 구조·작용 기전을 쓰고, 암과 노화에서의 의미를 설명하시오.", "역전사효소(TERT) + 내장 RNA 주형 · 3′ 돌출 연장(TTAGGG) · 끝 복제 문제 해결 · 체세포 활성 낮음 → 단축 · 암세포 재활성",
  ["선형 염색체는 지연가닥 끝 primer 자리를 채우지 못해 복제마다 짧아진다(끝 복제 문제)", "텔로머레이스 = 단백질 역전사효소(TERT) + 주형 RNA", "자기 RNA를 주형으로 3′ 돌출 끝에 TTAGGG 반복을 덧붙인다 → 지연가닥은 primase·Pol로 채움", "체세포는 활성이 낮아 텔로미어가 짧아지며 노화", "대부분의 암세포는 텔로머레이스를 재활성화해 무한 분열"])
q(T, "★★★", "topoisomerase I과 II의 작용 차이(절단 가닥·ATP·연결수 변화)를 쓰고, 각각을 표적으로 하는 약물을 쓰시오.", "topo I = 한 가닥 절단·ATP 불필요·Lk ±1 · topo II = 두 가닥 절단·ATP·Lk ±2 · gyrase = 음성 초나선 도입 · quinolone(ciprofloxacin)·novobiocin = gyrase · camptothecin·topotecan·irinotecan = topo I · etoposide·doxorubicin = topo II",
  ["topo I: 한 가닥을 잘라 회전시킨 뒤 다시 붙임, ATP 불필요, 연결수(Lk) 1씩 변화", "topo II: 두 가닥을 잘라 다른 이중나선을 통과시킴, ATP 필요, Lk 2씩 변화", "세균 DNA gyrase(topo II)는 ATP로 음성 초나선을 넣는다", "약물: ciprofloxacin·nalidixic acid(gyrase 절단 복합체 안정화), novobiocin(gyrase ATP 자리)", "항암제: camptothecin·topotecan·irinotecan(인간 topo I), etoposide·doxorubicin(인간 topo II) → 절단 복합체를 붙잡아 DNA 끊김 유발"])
q(T, "★★", "연결수(Lk), 꼬임(Tw), 감김(Wr)의 관계를 쓰고, 세포 DNA가 음성 초나선 상태인 의미를 설명하시오.", "Lk = Tw + Wr · 음성 초나선 = 덜 감김(σ ≈ −0.06) · 가닥 분리 쉬움(복제·전사) · 뉴클레오솜(진핵)",
  ["Lk = Tw + Wr, 위상 변화 없이 가닥을 끊지 않으면 Lk는 일정", "음성 초나선: Lk가 이완 상태보다 작음(세포 DNA σ ≈ −0.05~−0.07)", "덜 감긴 DNA는 가닥 분리가 쉬워 복제·전사 개시에 유리", "진핵은 뉴클레오솜에 감기며 음성 초나선을 저장"])
q(T, "★", "염색체 구조를 DNA → 뉴클레오솜 → 30 nm 섬유 → 고리 영역 순으로 쓰고, 히스톤 8량체의 구성을 쓰시오.", "히스톤 8량체 H2A·H2B·H3·H4 각 2 · 약 147 bp 감김 · H1 연결 · 30 nm · SMC(cohesin·condensin) 고리",
  ["뉴클레오솜: H2A·H2B·H3·H4 각 2분자(8량체)에 DNA 약 147 bp가 1.7바퀴 감김", "연결 DNA + H1 → 30 nm 섬유", "SMC 단백질(cohesin·condensin)이 고리 영역을 만들어 염색체로 응축"])

T = "DNA 손상·복구·질병"
q(T, "★★★", "자외선이 만드는 DNA 손상 2가지를 쓰고, 이를 고치는 세 가지 방식(광회복·NER·translesion)을 쓰시오. 색소성 건피증(XP)과도 연결하시오.", "cyclobutane pyrimidine dimer · (6-4) photoproduct · photolyase(FADH⁻, 빛) · 뉴클레오타이드 절제 복구(excinuclease, 12–13/27–29 nt) · Pol V·SOS · XP = NER 결손 · 피부암",
  ["손상: 인접 피리미딘의 cyclobutane dimer(주로 T=T), (6-4) photoproduct", "직접 복구: DNA photolyase(FADH⁻·발색단)가 빛 에너지로 dimer 고리를 끊음(사람에는 없음)", "NER: excinuclease가 손상 양쪽을 잘라 올리고(세균 12–13, 사람 27–29 nt) 제거 → Pol·ligase", "복구 전 복제되면 SOS 반응의 오류 유발 Pol V(translesion)", "색소성 건피증(XP): NER 유전자(XPA~XPG) 결손 → 햇빛에 극도로 민감, 피부암"])
q(T, "★★★", "대장균 메틸화 유도 불일치 복구를 Dam methylase, MutS, MutL, MutH로 단계별로 쓰고, 사람의 HNPCC(Lynch 증후군)와 연결하시오.", "Dam = GATC A 메틸화 · 새 가닥 일시 비메틸 · MutS 불일치 인식 · MutL · MutH = 비메틸 가닥 GATC 절단 · exonuclease·Pol III·ligase · HNPCC = MSH2·MLH1 결손 · 대장암",
  ["Dam methylase가 GATC의 A를 메틸화 → 복제 직후 새 가닥은 잠시 비메틸 → 주형/새 가닥 구별", "MutS가 불일치에 결합, MutL과 함께 가까운 반메틸 GATC를 찾음", "MutH가 비메틸(새) 가닥 GATC를 잘라 nick", "helicase II·SSB·exonuclease가 불일치까지 새 가닥 제거 → Pol III·ligase로 재합성", "사람 MSH2·MLH1 결손 → 유전성 비용종성 대장암(HNPCC)"])
q(T, "★★", "염기 절제 복구(BER)의 단계를 uracil(cytosine 탈아미노)을 예로 쓰고, DNA에 T를 쓰는 이유를 설명하시오.", "DNA glycosylase(uracil N-glycosylase) · AP site · AP endonuclease · Pol I(β) · ligase · C → U 탈아미노 구별 · T = methyl-U",
  ["cytosine이 자발 탈아미노되면 uracil", "uracil DNA glycosylase가 N-glycosidic 결합을 끊어 염기 제거 → AP(무염기) 자리", "AP endonuclease가 당-인산 골격을 자름 → Pol I(사람 Pol β)이 채우고 ligase가 연결", "DNA가 U 대신 T(5-methyl-U)를 쓰기 때문에, U가 보이면 손상으로 알아볼 수 있다"])
q(T, "★★", "O⁶-methylguanine의 직접 복구와, 알킬화 항암제·니트로사민이 DNA를 손상시키는 방식을 쓰시오.", "O⁶-methylguanine–DNA methyltransferase(MGMT) · 메틸기를 자기 Cys로 · 자살 효소(1회) · O⁶-meG = T와 짝(G→A 전이) · nitrogen mustard·nitrosamine 알킬화",
  ["알킬화제(nitrogen mustard, nitrosamine, MNNG)가 G의 O⁶·N⁷ 등에 알킬기를 붙인다", "O⁶-methylguanine은 T와 짝 → G≡C → A=T 전이 돌연변이", "O⁶-methylguanine-DNA methyltransferase가 메틸기를 자기 Cys로 옮겨 직접 복구(효소가 한 번 쓰이고 버려지는 자살 효소)", "종양에서 MGMT가 높으면 temozolomide 내성(일반 지식 ⓘ)"])
q(T, "★★", "이중가닥 절단의 두 복구 방식(상동 재조합·비상동 말단 연결)을 비교하고, BRCA1·2 결손 암에 PARP 저해제(olaparib)가 효과적인 이유를 쓰시오.", "상동 재조합 = 자매 염색분체 주형·정확(S/G2) · NHEJ = Ku·DNA-PK·오류 유발 · BRCA = HR 결손 · PARP = 단일가닥 절단 복구 · 합성치사(synthetic lethality)",
  ["상동 재조합: 자매 염색분체를 주형으로 정확히 복구(S·G2기), RecA(사람 Rad51)·BRCA1·2 참여", "비상동 말단 연결(NHEJ): Ku·DNA-PK가 끝을 바로 이어 붙임 → 빠르지만 오류", "PARP는 단일가닥 절단을 복구, 저해하면 복제 중 이중가닥 절단으로 바뀜", "정상세포는 HR로 고치지만 BRCA 결손 암세포는 고치지 못해 죽음 → 합성치사(일반 지식 ⓘ)"])
q(T, "★★", "Ames test의 원리와 발암물질 검사에서 간 추출물(S9)을 넣는 이유를 쓰시오.", "His 영양요구성 Salmonella · 역돌연변이 → His 없이 자람 · 돌연변이율 = 발암 추정 · 간 S9(CYP) = 전구발암물질 활성화",
  ["His를 못 만드는 Salmonella 돌연변이 균주를 His 없는 배지에서 키움", "시험 물질이 돌연변이를 일으키면 역돌연변이 균이 자라 집락 수 증가", "많은 발암물질은 간 CYP450에 의해 활성화되므로 간 추출물(S9)을 함께 넣음", "돌연변이원 대부분이 발암물질이라는 상관을 이용"])
q(T, "★", "삼중 반복 확장 질환(헌팅턴병, 취약 X 증후군)의 기전을 복제 미끄러짐으로 설명하시오. (poly-Q 문항 연장)", "CAG(헌팅턴, polyQ) · CGG(취약 X, FMR1 메틸화) · 복제 중 hairpin·미끄러짐 · 세대마다 확장(표현촉진)",
  ["반복 서열이 복제 중 hairpin을 만들고 Pol이 미끄러져 반복 수가 늘어남", "헌팅턴병: huntingtin 유전자 CAG 확장 → polyglutamine 응집", "취약 X 증후군: FMR1 5′ 비번역 부위 CGG 확장 → 과메틸화로 유전자 침묵", "세대를 거듭할수록 반복이 늘어 발병이 빨라지고 심해짐(표현촉진)"])

T = "전사·RNA 가공·저해제"
q(T, "★★★", "rifampicin, actinomycin D, α-amanitin의 표적과 작용을 쓰고, 각각이 연구·치료에서 어떻게 쓰이는지 쓰시오.", "rifampicin = 세균 RNA pol β 소단위 · 개시 직후(전위) 차단 · 결핵 · actinomycin D = DNA G–C 삽입 · 전사 연장 차단 · 항암 · α-amanitin = 진핵 RNA Pol II(고농도 III) · 독버섯",
  ["rifampicin: 세균 RNA polymerase β 소단위에 결합 → 처음 몇 뉴클레오타이드 뒤 진행 차단, 결핵 치료", "actinomycin D: 평면 고리가 DNA G≡C 사이에 끼어듦(삽입) → RNA pol 진행 차단(원핵·진핵), 항암·연구", "α-amanitin(알광대버섯): 진핵 RNA Pol II를 강하게 저해(Pol III는 고농도, Pol I은 무관) → 간 손상·사망", "acridine도 삽입제(일반 지식 ⓘ)"])
q(T, "★★★", "진핵 mRNA의 3가지 가공(5′ cap, splicing, 3′ poly(A))을 단계와 기능으로 설명하시오.", "5′ cap = 7-methylguanosine 5′→5′ 삼인산 · 분해 방지·번역 개시 · spliceosome(snRNP U1·U2·U4·U5·U6) · 2단계 에스터 교환 · lariat · AAUAAA → 절단 → poly(A) polymerase · CTD",
  ["5′ cap: 첫 뉴클레오타이드에 7-methylguanosine이 5′–5′ 삼인산으로 결합 → 5′ exonuclease 방어, 번역 개시 인자(eIF4E) 인식", "splicing: spliceosome(U1·U2·U4·U5·U6 snRNP)이 인트론 branch site A의 2′-OH로 5′ splice site 공격 → lariat, 다시 엑손 3′-OH로 3′ splice site 공격 → 엑손 연결", "3′: AAUAAA 하류를 endonuclease가 자르고 poly(A) polymerase가 80–250 A 추가 → 안정성·수송·번역", "모두 RNA Pol II의 CTD(인산화)에 실려 전사와 함께 일어남"])
q(T, "★★", "대체 splicing의 의미를 쓰고, β-thalassemia 일부가 splice site 돌연변이로 생기는 이유를 설명하시오.", "한 유전자 → 여러 단백질(calcitonin/CGRP) · 조직 특이 · splice site 돌연변이 → 인트론 포함·엑손 누락 → 비정상 β-globin",
  ["같은 pre-mRNA에서 엑손을 다르게 이어 여러 mRNA·단백질을 만든다(예: 갑상선 calcitonin vs 신경 CGRP)", "β-globin 유전자의 splice site 돌연변이 → 인트론이 남거나 숨은 splice site 사용 → 비정상·불안정 mRNA → β 사슬 부족(β-thalassemia)"])
q(T, "★★", "세균 RNA polymerase의 σ 인자 역할과 전사 종결 두 방식(ρ 비의존·ρ 의존)을 쓰시오.", "σ = 프로모터(−10 TATAAT·−35) 인식 · 개시 후 이탈 · ρ 비의존 = GC 많은 hairpin + U 연속 · ρ 의존 = ρ helicase(ATP)가 rut 부위 추적",
  ["σ⁷⁰ 인자가 core 효소에 붙어 프로모터 −10(TATAAT)·−35(TTGACA)를 인식, 개시 후 떨어짐", "ρ 비의존 종결: GC 많은 역반복이 hairpin을 만들고 뒤 U 연속(약한 A=U)에서 RNA 이탈", "ρ 의존 종결: ρ(ATP 의존 RNA–DNA helicase)가 rut 부위에서 RNA를 따라가 멈춘 polymerase에서 RNA를 떼어냄"])
q(T, "★★", "진핵 RNA Pol II 전사 개시에서 TATA box, TFIID(TBP), TFIIH의 역할을 쓰시오.", "TATA box(−30) · TBP가 DNA 굽힘 · TFIIB·F·E·H 순서 결합 · TFIIH = helicase(DNA 풀기)·CTD kinase(Ser5) · 개시 → 연장 전환 · NER에도 참여",
  ["TFIID의 TBP가 TATA box(−30)에 결합해 DNA를 크게 굽힘", "TFIIB → Pol II·TFIIF → TFIIE → TFIIH 순으로 전개시 복합체 형성", "TFIIH: helicase로 프로모터를 풀고, kinase로 Pol II CTD(Ser5)를 인산화 → 연장 시작", "TFIIH는 NER에도 쓰임(XP 일부와 연결)"])
q(T, "★★", "역전사효소의 세 가지 활성과 AZT(zidovudine)의 작용 기전을 쓰시오.", "RNA 의존 DNA pol · RNase H · DNA 의존 DNA pol · tRNA primer · 교정 없음(돌연변이 많음) · AZT = 3′-azido(3′-OH 없음) · 사슬 종결 · RT 선택성",
  ["역전사효소(HIV): RNA 주형 DNA 합성, RNase H로 RNA–DNA의 RNA 분해, DNA 주형 DNA 합성 → 이중가닥 DNA(통합)", "숙주 tRNA를 primer로, 3′→5′ 교정이 없어 돌연변이가 잦음 → 내성 바이러스 빠르게 출현", "AZT: thymidine의 3′-OH 대신 azido기 → 세포에서 AZT 삼인산이 되어 DNA에 들어가면 다음 뉴클레오타이드를 붙이지 못함(사슬 종결)", "숙주 DNA pol보다 RT가 AZT-TP를 훨씬 잘 써서 선택성"])
q(T, "★", "리보자임의 예 3가지를 쓰고, RNA 세계 가설의 근거를 쓰시오.", "group I·II 인트론 자가 splicing · RNase P · 리보솜 peptidyl transferase(23S rRNA) · hammerhead · 정보 + 촉매 동시",
  ["예: Tetrahymena group I 인트론(자가 splicing, guanosine 보조), RNase P(tRNA 5′ 가공), 리보솜 23S rRNA(펩타이드 결합), hammerhead ribozyme", "RNA는 유전 정보 저장과 촉매를 함께 할 수 있다", "현재도 핵심 반응(번역)의 촉매가 RNA, 보조인자(ATP·NAD·CoA)가 뉴클레오타이드 → 초기 생명은 RNA 기반이었다는 RNA 세계 가설"])

T = "유전자 발현 조절"
q(T, "★★★", "lac operon이 (1) 포도당 없고 젖당 있을 때 (2) 포도당·젖당 모두 있을 때 (3) 젖당 없을 때 어떻게 조절되는지 Lac repressor, allolactose, cAMP–CRP를 넣어 쓰시오.", "Lac repressor → operator 결합 · allolactose(유도자)가 repressor 떼어냄 · 포도당↓ → cAMP↑ → CRP 결합 → 전사 활성 · 이화물 억제 · IPTG",
  ["(3) 젖당 없음: Lac repressor가 operator에 붙어 전사 억제(음성 조절)", "(1) 포도당 없음·젖당 있음: allolactose가 repressor에 결합해 떼어내고, 포도당이 없어 cAMP↑ → cAMP–CRP가 프로모터 상류에 결합해 RNA pol 결합을 도움 → 강한 전사", "(2) 둘 다 있음: repressor는 떨어지지만 cAMP가 낮아 CRP가 없음 → 약한 전사(이화물 억제)", "IPTG: 분해되지 않는 인공 유도자"])
q(T, "★★", "trp operon의 감쇠(attenuation) 기전을 리더 펩타이드의 Trp 코돈과 RNA 2차 구조(2:3 vs 3:4)로 설명하시오.", "trp 리더 Trp 코돈 2개 · Trp 많음 → 리보솜이 빨리 진행 → 3:4 종결 hairpin · Trp 적음 → 리보솜 정지 → 2:3 antiterminator · 전사·번역 동시(원핵)",
  ["trp 리더 mRNA에는 Trp 코돈 2개가 있는 리더 펩타이드와 4개 서열(1–4)이 있다", "Trp 많음 → Trp-tRNA가 많아 리보솜이 서열 2까지 덮음 → 3:4가 짝지어 종결 hairpin → 전사 중단", "Trp 적음 → 리보솜이 Trp 코돈에서 멈춤(서열 1) → 2:3 짝(antiterminator) → 3:4 못 생김 → 전사 계속", "원핵은 전사와 번역이 동시에 일어나기 때문에 가능"])
q(T, "★★★", "진핵 유전자 발현의 후성유전 조절(DNA 메틸화, 히스톤 아세틸화)을 설명하고, HDAC 저해제·DNMT 저해제 항암제의 원리를 쓰시오.", "CpG 메틸화(DNMT) → 침묵 · HAT → Lys 아세틸화 → 염색질 열림·전사↑ · HDAC → 닫힘 · HDAC 저해제(vorinostat) · DNMT 저해제(azacitidine) · 종양억제유전자 재발현",
  ["DNA methyltransferase가 CpG의 C를 메틸화 → 메틸결합 단백질·HDAC 모집 → 유전자 침묵(유전체 각인, X 불활성화)", "histone acetyltransferase(HAT)가 히스톤 꼬리 Lys을 아세틸화 → 양전하 감소 → 염색질 느슨 → 전사 활성", "histone deacetylase(HDAC)는 반대로 닫힘", "암에서 종양억제유전자가 과메틸화·탈아세틸화로 침묵 → HDAC 저해제(vorinostat), DNMT 저해제(azacitidine)로 재발현(일반 지식 ⓘ)"])
q(T, "★★", "스테로이드 호르몬 수용체가 유전자 발현을 조절하는 과정을 쓰고, tamoxifen의 작용을 설명하시오.", "지용성 · 세포내 수용체(HSP 결합) · 리간드 결합 → 이량체 · 핵 · HRE 결합 · 공동활성인자 · tamoxifen = ER 길항(유방), 공동억제인자",
  ["스테로이드는 막을 통과해 세포질·핵의 수용체에 결합(결합 전에는 HSP와 결합)", "수용체가 이량체화해 DNA의 호르몬 반응 요소(HRE)에 결합 → 공동활성인자 모집 → 전사 조절", "tamoxifen: 유방조직의 estrogen 수용체에 결합하지만 공동활성인자 대신 공동억제인자를 모아 길항 → ER 양성 유방암"])
q(T, "★★", "miRNA와 siRNA가 유전자 발현을 억제하는 과정을 Dicer와 RISC로 설명하고, 둘의 차이를 쓰시오.", "pri-miRNA → Drosha → pre-miRNA → Dicer → 21–23 nt · RISC(Argonaute) · miRNA = 부분 상보 → 번역 억제 · siRNA = 완전 상보 → mRNA 절단 · RNAi 치료제",
  ["miRNA: 핵 Drosha가 pri-miRNA를 잘라 pre-miRNA → 세포질 Dicer → 21–23 nt 이중가닥 → 한 가닥이 RISC(Argonaute)에", "RISC가 mRNA 3′ UTR에 부분 상보 결합 → 번역 억제·분해", "siRNA: 긴 이중가닥 RNA를 Dicer가 자름, 표적과 완전 상보 → Argonaute가 mRNA 절단", "RNAi 치료제(patisiran 등)로 응용(일반 지식 ⓘ)"])
q(T, "★", "진핵 유전자 조절 부위(프로모터, enhancer, insulator)와 전사 활성인자의 구조(DNA 결합 도메인 3종)를 쓰시오.", "enhancer = 멀리서·방향 무관 · mediator · DNA 결합 모티프: helix-turn-helix · zinc finger · leucine zipper(bZIP) · helix-loop-helix · 활성화 도메인",
  ["프로모터(TATA·Inr)는 기본 전사, enhancer는 수천 bp 떨어져도·방향과 무관하게 전사를 높임(DNA 고리 + mediator)", "insulator는 enhancer의 영향 범위를 막음", "활성인자 = DNA 결합 도메인 + 활성화 도메인", "DNA 결합 모티프: helix-turn-helix(homeodomain), zinc finger, leucine zipper(bZIP), basic helix-loop-helix"])

T = "뉴클레오타이드 대사·약물"
q(T, "★★★", "methotrexate, aminopterin, trimethoprim의 표적(dihydrofolate reductase)과 억제 방식, 두 약물의 선택성 차이를 쓰시오.", "DHFR · DHF → THF · 경쟁적 저해(엽산 유사) · dTMP 합성 정지(THF 고갈) · 빠르게 분열하는 세포 · methotrexate = 인간(항암·류마티스) · trimethoprim = 세균 DHFR 선택 · leucovorin 구제",
  ["dihydrofolate reductase: dihydrofolate → tetrahydrofolate(NADPH)", "methotrexate·aminopterin은 엽산 유사체로 DHFR에 매우 강하게 결합하는 경쟁적 저해제", "thymidylate synthase가 N⁵,N¹⁰-methylene-THF를 DHF로 쓰기 때문에 THF가 재생되지 않아 dTMP·퓨린 합성 정지 → 빨리 분열하는 암세포 사멸", "trimethoprim은 세균 DHFR에 선택적(sulfonamide와 병용)", "leucovorin(folinic acid)으로 정상세포 구제(일반 지식 ⓘ)"])
q(T, "★★★", "5-fluorouracil(5-FU)이 thymidylate synthase를 저해하는 기전을 '자살 저해(mechanism-based inactivation)'로 설명하시오.", "5-FU → FdUMP · thymidylate synthase 활성자리 Cys · methylene-THF와 공유 3원 복합체 · C-5 F가 H⁺로 빠지지 않음 · 비가역 · dTMP 고갈",
  ["5-FU는 세포에서 FdUMP(fluorodeoxyuridylate)로 바뀐다", "thymidylate synthase는 정상적으로 dUMP C-6에 Cys를 붙이고 methylene-THF의 CH₂를 C-5에 옮긴 뒤 C-5의 H⁺를 떼어 반응을 끝낸다", "FdUMP는 C-5에 H 대신 F가 있어 떼어낼 수 없음 → 효소–FdUMP–THF 공유 복합체로 갇힘", "효소가 스스로 반응을 진행하다가 비가역적으로 꺼지는 자살 저해 → dTMP 부족, 'thymineless death'"])
q(T, "★★", "hydroxyurea의 표적인 ribonucleotide reductase의 반응·라디칼 기전과 다른자리 조절(활성 자리·특이성 자리)을 쓰시오.", "NDP → dNDP · thioredoxin(NADPH) · Tyr 라디칼(R2) → Cys thiyl 라디칼 · hydroxyurea = Tyr 라디칼 소거 · 활성 자리(ATP↑/dATP↓) · 특이성 자리(dNTP 균형)",
  ["ribonucleotide reductase: ADP·GDP·CDP·UDP의 2′-OH를 H로 환원 → dNDP, 전자는 thioredoxin(→ thioredoxin reductase, NADPH)", "R2 소단위의 Tyr 자유라디칼이 R1 활성자리 Cys를 thiyl 라디칼로 만들어 반응 시작", "hydroxyurea는 Tyr 라디칼을 소거 → dNTP 합성 정지(항암, 겸상적혈구 HbF 유도)", "활성 조절 자리: ATP 활성, dATP 억제 / 특이성 자리: 결합 dNTP 종류에 따라 기질 선택 → 4가지 dNTP 균형"])
q(T, "★★★", "통풍의 생화학적 원인과 allopurinol의 작용 기전(자살 저해, alloxanthine)을 쓰시오.", "요산 과다(퓨린 분해 최종 산물) · 요산나트륨 결정 · 관절 · xanthine oxidase · allopurinol = hypoxanthine 유사체 · alloxanthine(oxypurinol)이 Mo 중심에 단단히 결합 · hypoxanthine·xanthine은 수용성 배설",
  ["퓨린 → hypoxanthine → xanthine → 요산(xanthine oxidase), 사람은 요산이 최종 산물", "요산 과생산이나 배설 저하 → 요산나트륨 결정이 관절(엄지발가락)·신장에 침착 → 염증", "allopurinol은 hypoxanthine 유사체로 xanthine oxidase가 alloxanthine(oxypurinol)으로 산화 → 이것이 효소의 환원된 Mo 중심에 단단히 결합해 불활성(자살 저해)", "요산 대신 더 잘 녹는 hypoxanthine·xanthine으로 배설"])
q(T, "★★★", "Lesch-Nyhan 증후군의 결손 효소와 퓨린 구제 경로를 설명하고, 이 환자에서 요산이 증가하는 이유를 쓰시오.", "HGPRT(hypoxanthine-guanine phosphoribosyltransferase) · PRPP + hypoxanthine/guanine → IMP/GMP · PRPP 축적 → de novo 합성↑ · 요산↑ · 자해 행동·지적 장애 · X 연관",
  ["구제 경로: HGPRT가 hypoxanthine·guanine을 PRPP와 결합해 IMP·GMP로 재활용(APRT는 adenine)", "Lesch-Nyhan: HGPRT 결손(X 연관 열성)", "재활용이 안 되어 염기는 요산으로 분해되고, 쓰이지 않은 PRPP가 쌓여 de novo 퓨린 합성(glutamine-PRPP amidotransferase)을 촉진 → 요산 과다·통풍", "뇌는 구제 경로 의존이 커서 지적 장애, 강박적 자해 행동"])
q(T, "★★★", "ADA(adenosine deaminase) 결손에 의한 중증 복합 면역결핍(SCID)의 기전과 치료(최초 유전자 치료)를 쓰시오.", "adenosine/deoxyadenosine → inosine 전환 불가 · dATP 축적 · ribonucleotide reductase 억제 · 림프구(T·B) dNTP 부족 · 사멸 · 효소 대체(PEG-ADA) · 유전자 치료(1990)",
  ["ADA는 (deoxy)adenosine을 (deoxy)inosine으로 탈아미노", "결손 시 deoxyadenosine → dATP가 림프구에 축적", "dATP가 ribonucleotide reductase의 활성 자리를 억제 → 다른 dNTP 부족 → DNA 합성 불가 → T·B 림프구 사멸 → SCID", "치료: PEG-ADA 효소 대체, 1990년 최초의 인간 유전자 치료"])
q(T, "★★", "퓨린과 피리미딘 de novo 합성을 (1) 고리를 만드는 방식 (2) PRPP가 들어가는 시점 (3) 첫 뉴클레오타이드 (4) 조절 효소로 비교하시오.", "퓨린: PRPP 위에 고리 조립 · IMP · glutamine-PRPP amidotransferase(AMP·GMP·IMP 피드백) · 피리미딘: 고리 먼저(orotate) → PRPP · UMP · aspartate transcarbamoylase(세균, CTP 억제·ATP 활성)/CPS II(사람)",
  ["(1) 퓨린은 ribose 5-phosphate 위에서 원자를 하나씩 붙여 고리를 만들고, 피리미딘은 고리(orotate)를 먼저 만든 뒤 붙인다", "(2) 퓨린은 첫 단계에 PRPP, 피리미딘은 orotate 다음에 PRPP", "(3) 퓨린 = IMP(→ AMP·GMP), 피리미딘 = UMP(→ UTP → CTP, dUMP → dTMP)", "(4) 퓨린: glutamine-PRPP amidotransferase(IMP·AMP·GMP 피드백 억제), 피리미딘: 세균 aspartate transcarbamoylase(CTP 억제, ATP 활성 — 대표 다른자리 효소), 사람은 CPS II", "원자 출처: 퓨린 = Gly·Asp·Gln·formyl-THF·CO₂, 피리미딘 = carbamoyl phosphate·Asp"])
q(T, "★★", "azaserine·acivicin, 6-mercaptopurine, sulfonamide가 뉴클레오타이드(또는 엽산) 합성의 어디를 막는지 쓰시오.", "azaserine·acivicin = glutamine 유사체 → glutamine amidotransferase 비가역 · 6-MP = 퓨린 유사체(HGPRT로 활성화) → IMP 전환·PRPP amidotransferase 억제 · sulfonamide = PABA 유사 → 세균 엽산 합성(dihydropteroate synthase)",
  ["azaserine·acivicin: glutamine 유사체로, glutamine을 아미노기 공급원으로 쓰는 amidotransferase(퓨린 합성 여러 단계, CTP synthetase)를 비가역 저해", "6-mercaptopurine: HGPRT로 thio-IMP가 되어 IMP → AMP·GMP 전환과 PRPP amidotransferase 억제(백혈병)", "sulfonamide: p-aminobenzoate(PABA) 유사체로 세균의 dihydropteroate synthase 저해 → 엽산 합성 차단, 사람은 엽산을 먹어 영향 없음(일반 지식 ⓘ)"])

T = "아미노산 유래 물질·질소 고정"
q(T, "★★", "heme 합성의 첫 단계·마지막 단계 효소와 장소, 납 중독이 저해하는 효소, 포르피린증의 원인을 쓰시오.", "ALA synthase(PLP, 미토콘드리아, heme 피드백) · Gly + succinyl-CoA · ALA dehydratase(세포질) · ferrochelatase(미토콘드리아, Fe²⁺) · 납 = ALA dehydratase·ferrochelatase · 포르피린증 = 중간 효소 결손 → 전구체 축적",
  ["첫 단계: glycine + succinyl-CoA → δ-aminolevulinate (ALA synthase, PLP, 미토콘드리아, heme이 억제)", "ALA 2개 → porphobilinogen (ALA dehydratase, 세포질) → 4개 → uroporphyrinogen → … → protoporphyrin IX", "마지막: ferrochelatase가 Fe²⁺ 삽입(미토콘드리아)", "납은 ALA dehydratase와 ferrochelatase를 저해", "포르피린증: 경로 중간 효소 결손 → 전구체 축적(급성 간헐성 = PBG deaminase, 광과민·신경 증상)"])
q(T, "★★", "heme 분해 과정(biliverdin → bilirubin → 배설)과 신생아 황달·광선요법의 원리를 쓰시오.", "heme oxygenase → biliverdin + CO + Fe · biliverdin reductase → bilirubin · 알부민 운반 · 간 glucuronide 결합(UDP-glucuronyltransferase) · 담즙 · 장 urobilinogen · 신생아 효소 부족 · 광이성질화",
  ["대식세포 heme oxygenase: heme → biliverdin + CO + Fe²⁺ → biliverdin reductase(NADPH) → bilirubin(지용성)", "알부민에 실려 간으로 → UDP-glucuronyltransferase가 bilirubin diglucuronide(수용성)로 → 담즙", "장에서 세균이 urobilinogen → stercobilin(대변 갈색), 일부 소변 urobilin", "신생아는 glucuronyltransferase가 미숙해 황달 → 청색광이 bilirubin을 수용성 이성질체로 바꿔 배설"])
q(T, "★★", "arginine에서 NO가 합성되는 반응(NOS)과 NO가 혈관을 이완시키는 기전, nitroglycerin·sildenafil의 작용을 쓰시오.", "NO synthase(NADPH·O₂, BH₄) · arginine → citrulline + NO · 가용성 guanylyl cyclase · cGMP↑ · PKG · 평활근 이완 · nitroglycerin = NO 공여 · sildenafil = PDE5 저해 → cGMP 유지",
  ["NO synthase: arginine + O₂ + NADPH → citrulline + NO(5전자 산화, FAD·FMN·heme·BH₄)", "NO가 평활근으로 확산 → 가용성 guanylyl cyclase의 heme에 결합 → cGMP↑ → PKG → 평활근 이완·혈관 확장", "nitroglycerin: 체내에서 NO 방출 → 협심증", "sildenafil: cGMP 분해 효소 PDE5 저해 → cGMP 지속 → 발기부전 치료"])
q(T, "★★", "카테콜아민(dopamine·norepinephrine·epinephrine)의 Tyr로부터의 합성 경로를 효소와 함께 쓰고, 파킨슨병의 L-DOPA·carbidopa 병용 이유를 쓰시오.", "Tyr hydroxylase(BH₄, 속도조절) → L-DOPA · aromatic amino acid decarboxylase(PLP) → dopamine · dopamine β-hydroxylase(ascorbate) → NE · PNMT(SAM) → epinephrine · carbidopa = 말초 탈탄산 저해(BBB 통과 못 함)",
  ["tyrosine → L-DOPA (tyrosine hydroxylase, BH₄, 속도조절)", "L-DOPA → dopamine (aromatic L-amino acid decarboxylase, PLP)", "dopamine → norepinephrine (dopamine β-hydroxylase, ascorbate·Cu)", "norepinephrine → epinephrine (PNMT, SAM이 메틸기)", "파킨슨병: dopamine은 BBB를 못 지나므로 L-DOPA를 주고, carbidopa(BBB 통과 못 하는 탈탄산효소 저해제)로 말초 전환을 막아 뇌로 더 많이 보냄"])
q(T, "★", "serotonin, histamine, GABA가 어떤 아미노산에서 어떤 반응으로 만들어지는지 쓰시오.", "serotonin = Trp → hydroxylation(BH₄) → decarboxylation · histamine = His 탈탄산 · GABA = glutamate 탈탄산(PLP) · 모두 PLP 의존 탈탄산",
  ["serotonin: tryptophan → 5-hydroxytryptophan(tryptophan hydroxylase, BH₄) → 탈탄산 → 5-hydroxytryptamine", "histamine: histidine 탈탄산(histidine decarboxylase, PLP)", "GABA: glutamate 탈탄산(glutamate decarboxylase, PLP)"])
q(T, "★", "glutathione의 구조(구성 아미노산·특이 결합)와 기능 3가지를 쓰시오.", "γ-Glu-Cys-Gly · γ-카복실 펩타이드 결합 · 환원제(-SH) · 과산화물 제거(GPx) · 해독(GST 포합) · 아미노산 수송(γ-glutamyl 회로)",
  ["glutamate의 γ-카복실기와 cysteine이 결합한 γ-Glu-Cys-Gly 트리펩타이드", "Cys의 -SH가 환원제 → 단백질 -SH 보호, glutathione peroxidase로 H₂O₂ 제거(GSSG는 NADPH로 재환원)", "glutathione S-transferase로 약물·독성물질 포합(acetaminophen 해독)", "γ-glutamyl 회로로 아미노산 막 수송"])
q(T, "★", "질소고정 효소(nitrogenase) 복합체의 구성과 반응, O₂에 민감한 문제를 뿌리혹이 해결하는 방법을 쓰시오.", "dinitrogenase reductase(Fe) · dinitrogenase(MoFe, FeMo cofactor) · N₂ + 8e⁻ + 16 ATP → 2NH₃ + H₂ · leghemoglobin O₂ 결합 · 공생",
  ["dinitrogenase reductase(Fe 단백질)가 ATP 가수분해와 함께 전자를 dinitrogenase(MoFe 단백질, FeMo cofactor)로 전달", "N₂ + 8H⁺ + 8e⁻ + 16 ATP → 2NH₃ + H₂ + 16 ADP", "효소가 O₂에 매우 약해, 콩과 뿌리혹은 leghemoglobin으로 O₂를 붙잡아 박테로이드에 낮은 농도로 공급"])

T = "호르몬 대사 통합(23장)"
q(T, "★★★", "공복(글루카곤)과 식후(인슐린)에 간·근육·지방조직에서 일어나는 대사 변화를 표로 비교하시오.", "식후: 간 글리코젠 합성·해당·지방산 합성↑, 근육 GLUT4·글리코젠, 지방 TAG 저장·LPL · 공복: 간 글리코젠 분해·포도당신생·케톤체, 지방 hormone-sensitive lipase(PKA), 근육 지방산 사용",
  ["식후(인슐린↑): 간 — glucokinase·글리코젠 합성·해당·지방산/TAG 합성(VLDL), 근육 — GLUT4로 포도당 섭취·글리코젠·단백질 합성, 지방 — GLUT4·lipoprotein lipase로 TAG 저장", "공복(글루카곤↑): 간 — 글리코젠 분해, 포도당신생(PEPCK·FBPase), 지방산 산화·케톤체 생성, 지방 — PKA가 perilipin·hormone-sensitive lipase 인산화 → 지방분해 → 유리지방산, 근육 — 지방산·케톤체를 연료로, 단백질 분해 → alanine", "뇌는 공복이 길어지면 케톤체를 쓰며 포도당 요구를 줄임"])
q(T, "★★★", "AMPK와 mTORC1이 세포 에너지·영양 상태를 감지해 대사를 반대로 조절하는 방식을 쓰시오.", "AMPK = AMP/ATP↑ 감지 · LKB1 · 이화↑(지방산 산화·GLUT4) · 동화↓(ACC·HMG-CoA reductase 인산화) · mTORC1 = 아미노산·인슐린 감지 · 단백질 합성(S6K·4E-BP)·지질 합성↑ · AMPK가 mTORC1 억제",
  ["AMPK: AMP(ADP)/ATP가 높으면 활성(LKB1이 인산화) → ACC·HMG-CoA reductase 인산화로 지방산·콜레스테롤 합성 억제, 지방산 산화·근육 포도당 섭취 증가, 간 포도당신생 억제", "mTORC1: 아미노산(Rag GTPase)·인슐린(Akt → TSC 억제 → Rheb) 신호로 활성 → S6K·4E-BP 인산화로 단백질 합성, 지질 합성, 자가포식 억제", "에너지 부족 시 AMPK가 TSC2·raptor를 인산화해 mTORC1을 끈다 → 성장 중단", "metformin(AMPK), rapamycin(mTOR) 약물과 연결"])
q(T, "★★", "leptin의 분비 기관·표적·신호(JAK–STAT)와 식욕 조절 기전을 쓰고, 비만에서 leptin 저항성을 설명하시오.", "지방세포 분비 · 시상하부 arcuate 핵 · leptin 수용체 → JAK2 → STAT3 · POMC/α-MSH↑(식욕↓) · NPY/AgRP↓ · 교감신경·UCP1 · ob/ob·db/db 생쥐 · 저항성",
  ["지방량에 비례해 지방세포가 분비", "시상하부 arcuate 핵의 수용체 → JAK2 → STAT3 인산화 → 핵에서 POMC(α-MSH, 식욕 억제) 증가, NPY·AgRP(식욕 촉진) 감소", "교감신경을 통해 지방분해·thermogenin 증가 → 에너지 소비↑", "ob/ob(leptin 결손)·db/db(수용체 결손) 생쥐는 심한 비만", "대부분의 비만인은 leptin이 높지만 신호가 약한 leptin 저항성"])
q(T, "★★", "ghrelin, PYY₃₋₃₆, adiponectin, insulin이 식욕·대사에 주는 영향을 각각 쓰시오.", "ghrelin = 위(공복) → 식욕↑(NPY) · PYY₃₋₃₆ = 장(식후) → 식욕↓ · adiponectin = 지방 → AMPK 활성·인슐린 감수성↑(비만 시 감소) · insulin = 시상하부 식욕↓",
  ["ghrelin: 공복 시 위에서 분비 → 시상하부 NPY/AgRP 활성 → 배고픔", "PYY₃₋₃₆: 식사 후 장에서 분비 → NPY 억제 → 포만", "adiponectin: 지방세포 분비, 근육·간에서 AMPK 활성 → 지방산 산화·인슐린 감수성 증가, 비만에서 감소", "insulin: 시상하부에서도 식욕을 억제"])
q(T, "★★★", "제1형·제2형 당뇨병의 원인 차이와, 인슐린이 없을 때 고혈당·케톤산증·다뇨가 생기는 생화학적 과정을 쓰시오.", "1형 = β세포 자가면역 파괴·인슐린 결핍 · 2형 = 인슐린 저항성 + β세포 기능 저하 · GLUT4↓ · 포도당신생↑ · 지방분해 → 케톤체 · 신장 역치 초과 → 삼투 이뇨 · HbA1c",
  ["1형: 자가면역으로 β세포 파괴 → 인슐린 절대 결핍(인슐린 주사 필요)", "2형: 비만·염증으로 인슐린 저항성 + β세포 기능 저하(가장 흔함)", "인슐린 없음 → 근육·지방 GLUT4 감소, 간 포도당신생·글리코젠 분해 지속 → 고혈당", "지방분해 → 유리지방산 → 간 케톤체 과다 → 케톤산증(1형에서 심함)", "혈당이 신장 재흡수 역치를 넘어 소변으로 빠지며 물을 끌고 나감 → 다뇨·다갈", "HbA1c: 장기 혈당 지표(Hb 비효소적 당화)"])
q(T, "★★", "장기간 금식 시 연료 사용이 단계별로(글리코젠 → 포도당신생 → 케톤체) 바뀌는 과정과 뇌의 적응을 쓰시오.", "글리코젠 1일 내 고갈 · 근육 단백질 → 포도당신생 · 지방 → 케톤체 · 뇌가 케톤체 사용 → 단백질 분해 감소 · oxaloacetate 고갈",
  ["처음 수 시간: 간 글리코젠 분해로 혈당 유지(약 하루면 고갈)", "이어서 근육 단백질 아미노산·glycerol·젖산으로 간 포도당신생", "지방산 산화가 늘고 간 oxaloacetate가 포도당신생에 쓰여 acetyl-CoA가 케톤체로", "며칠 지나면 뇌가 에너지의 상당 부분을 케톤체로 충당 → 포도당 요구↓ → 근육 단백질 분해 감소(생존 연장)"])
q(T, "★", "에피네프린이 '싸움-도주' 반응에서 간·근육·지방·췌장에 일으키는 대사 효과를 쓰시오.", "β·α 수용체 · 간 글리코젠 분해·포도당신생 · 근육 글리코젠 분해·해당 · 지방 지방분해 · 췌장 글루카곤↑·인슐린↓",
  ["간: 글리코젠 분해·포도당신생 → 혈당↑", "근육: 글리코젠 분해 → 해당 → ATP(무산소 운동)", "지방: hormone-sensitive lipase 활성 → 지방산 방출", "췌장: 글루카곤 분비 촉진, 인슐린 분비 억제", "심박·혈압 증가로 연료와 O₂ 공급"])

T = "구조·명명(22–28장)"
q(T, "★★", "퓨린 고리와 피리미딘 고리를 그리고 원자 번호를 매긴 뒤, 퓨린 고리의 각 원자가 어디서 오는지 쓰시오.", "퓨린 9원자(N1 Asp · C2·C8 formyl-THF · N3·N9 Gln · C4·C5·N7 Gly · C6 CO₂) · 피리미딘 6원자(N1·C4–6 Asp · C2·N3 carbamoyl phosphate)",
  ["퓨린(이중 고리) 번호: N1, C2, N3, C4, C5, C6, N7, C8, N9", "출처: N1 = aspartate, C2·C8 = N¹⁰-formyl-THF, N3·N9 = glutamine 아마이드, C4·C5·N7 = glycine, C6 = CO₂", "피리미딘(단일 고리): N1·C4·C5·C6 = aspartate, C2·N3 = carbamoyl phosphate"])
q(T, "★", "IMP에서 AMP와 GMP가 각각 만들어지는 2단계와 에너지원(GTP vs ATP)을 쓰고, 이 교차 사용의 의미를 설명하시오.", "IMP → adenylosuccinate(Asp, GTP) → AMP · IMP → XMP(NAD⁺) → GMP(Gln, ATP) · AMP 합성에 GTP, GMP 합성에 ATP → 균형",
  ["IMP + Asp + GTP → adenylosuccinate → AMP + fumarate", "IMP + NAD⁺ → XMP → + Gln + ATP → GMP", "AMP를 만드는 데 GTP, GMP를 만드는 데 ATP를 써서 한쪽이 많으면 다른 쪽 합성이 촉진 → 두 뉴클레오타이드 균형", "AMP·GMP는 각자의 분기 첫 효소를 피드백 억제"])
q(T, "★", "cAMP, cGMP, NAD⁺, FAD, CoA 중 구조에 adenosine(ADP 또는 AMP)을 포함하는 것을 고르고 각각의 고리/결합 특징을 쓰시오.", "cAMP = 3′,5′-고리 인산 · cGMP = guanosine · NAD⁺·FAD·CoA = ADP 포함 · CoA = 3′-인산 ADP + pantothenate + β-mercaptoethylamine",
  ["cAMP: adenosine의 3′·5′-OH에 하나의 인산이 고리로 결합", "cGMP: guanosine 기반이라 adenosine 없음", "NAD⁺: nicotinamide mononucleotide + AMP(피로인산 결합)", "FAD: FMN(riboflavin) + AMP", "CoA: 3′-phospho-ADP + pantothenate + β-mercaptoethylamine(-SH 말단에 acyl기 thioester)"])
