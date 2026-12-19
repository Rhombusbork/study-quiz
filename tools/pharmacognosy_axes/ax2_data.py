# ② 라틴 생약명 → 성분 : 생약별 성분 목록 (build_ax2.py가 읽음)
# 출처: 창작 축 덱 카드(final-w*-card-*: "성분" 칸·약리·주의 줄), 성분 계열 축(final-ax-cls), 대표 성분 축(final-ax-comp),
#       지표성분 축(final-ax-mark), 족보 원본 덱(final-ex-*), 공부 노트. 자료에 없는 성분은 넣지 않음.
# 형식: "## 생약 | rep=대표성분 | avoid=오답으로 쓰면 안 되는 것;… | note=해설 덧붙임"
#       "계열: 성분; 성분(=다른 이름); 성분 [메모]"   (줄 앞 * = 카드 성분 칸 밖에서 온 것 → '모두 쓰시오'에 안 씀)
DATA = r"""
## 갈근 | rep=puerarin
isoflavonoid: puerarin; daidzin; daidzein; genistein; formononetin
triterpenoid saponin: soyasaponin I; kudzusaponin
*약리 줄(카드): irisolidone [카드 약리: H. pylori 억제 — 같은 칡의 꽃 갈화의 isoflavonoid로도 실림]

## 갈화 | rep=tectorigenin
isoflavonoid: tectorigenin; tectoridin; irisolidone; kakkalide
saponin: kaikasaponin I~III

## 감초 | rep=glycyrrhizin
triterpene glycoside(oleanane): glycyrrhizin [감미 성분 3~7%, 가수분해 → glycyrrhetic acid + glucuronic acid 2분자]; glycyrrhetic acid [glycyrrhizin의 aglycone]
flavanone: liquiritin; liquiritigenin
chalcone: isoliquiritin; isoliquiritigenin; licochalcone
isoflavone·isoflavan: formononetin; glabridin

## 고삼 | rep=matrine
alkaloid(quinolizidine): matrine; oxymatrine; sophoranol; anagyrine; methylcytisine; sophocarpine
flavonoid(prenylated): kurarinol; kurarinone; kushenol; sophoraflavone G; maackiain
triterpenoid: soyasaponin I

## 데리스근 | rep=rotenone
homoisoflavonoid(rotenoid): rotenone; tephrosin; toxicarol; elliptone; malaccol

## 황기 | rep=formononetin
isoflavonoid: formononetin; calycosin; astraisoflavan; astrapterocarpan
triterpene saponin: astragaloside I~IV(=astragaloside) [cycloartane형]; soyasaponin I [oleanane형]
기타: canavanine; GABA

## 결명자 | rep=chrysophanol
anthraquinone: chrysophanol; emodin; physcion; obtusifolin; aurantio-obtusin
naphthalene 유도체: torachrysone; rubrofusarin; cassiaside

## 백편두 | rep=
saponin: lablab saponin I; lablaboside A~F(=lablaboside)
steroid: dolicholide; dolichosterone
기타: phytoagglutinin A·B(=phytoagglutinin) [적혈구 응집소]

## 보골지 | rep=psoralen
coumarin(furanocoumarin): psoralen; angelicin; isopsoralen; bakuchicin
terpene phenylpropanoid: bakuchiol
coumestan: corylidin; psoralidin
isoflavone: psoralenol; corylin; daidzein

## 카라발두 | rep=physostigmine
indole alkaloid: physostigmine(=eserine); norphysostigmine; eseramine; geneserine

## 강활 | rep=nodakenin
coumarin(furanocoumarin): nodakenin; notopterol; bergaptol; isoimperatorin; oxypeucedanin
polyacetylene: falcarindiol
phenylpropanoid: phenylethyl ferulate

## 당귀 | rep=decursin | avoid=falcarindiol;falcarinol;panaxynol;panaxytriol;saikodiyne A~C;atractylodin;asparenydiol | note=참당귀(A. gigas) = pyranocoumarin(decursin). 일당귀·중국당귀에 있는 phthalide(ligustilide)는 참당귀에 없음(노트 09주).
pyranocoumarin: decursin; decursinol; decursinol angelate
coumarin: nodakenin; umbelliferone; marmesin; xanthotoxin(=8-methoxypsoralen); isoimperatorin

## 일당귀 | rep=ligustilide | note=일당귀(A. acutiloba) = phthalide. 참당귀의 decursin과 구별(노트 09주).
phthalide: ligustilide; butylidenephthalide; butylphthalide
polyacetylene: falcarindiol; falcarinol
coumarin: scopoletin; umbelliferone
다당류: arabinogalactan [항보체]

## 방풍 | rep=hamaudol
chromone: hamaudol; ledebouriellol; 5-O-methylvisamminol; cimifugin; divaricatol
coumarin(furanocoumarin): psoralen; bergapten; imperatorin; phellopterin; deltoin
산성 다당류: saposhnikovan A·C(=saposhnikovan)
polyacetylene: panaxynol

## 백지 | rep=oxypeucedanin
furanocoumarin: oxypeucedanin; imperatorin; phellopterin; byakangelicin; byakangelicol; bergapten; psoralen; xanthotoxin(=8-methoxypsoralen)
*지표(약전): isoimperatorin [지표 = oxypeucedanin + imperatorin + isoimperatorin 합 0.7%↑]
*약리 줄(카드): angelic acid [카드 약리: 중추신경 흥분]

## 시호 | rep=saikosaponin a·d(=saikosaponin a;saikosaponin d)
triterpenoid saponin(oleanane): saikosaponin a·d(=saikosaponin a;saikosaponin d) [지표: saikosaponin a 0.3%↑]; saikosaponin b·c·e·f·g [카드: saikosaponin a~g]
polyacetylene: saikodiyne A~C(=saikodiyne)
flavonoid: 6-C-glycosyl tetrahydroxyflavone
sterol: spinasterol; stigmasterol
다당류: bupleuran 2IIb(=bupleuran)

## 전호 | rep=praeruptorin A·B(=praeruptorin)
coumarin(pyranocoumarin, khellactone형): praeruptorin A·B(=praeruptorin) [백화전호]; praeruptorin C·E [백화전호]; qianhucoumarin D [백화전호]; decursin [바디나물]; nodakenin [바디나물]
lignan: podophyllotoxin; deoxypodophyllotoxin; bursehernin
polyacetylene: falcarindiol

## 천궁 | rep=ligustilide
phthalide(정유): ligustilide; butylidenephthalide; butylphthalide; cnidilide; senkyunolide
기타: falcarindiol; ferulic acid; cnidirhan [다당류]

## 해방풍 | rep=falcarindiol | note=해방풍 = polyacetylene. 방풍(chromone)과 구별.
polyacetylene: falcarindiol; panaxynol
furanocoumarin: imperatorin; bergapten; psoralen

## 괄루근 | rep=trichosanthin
단백질: trichosanthin [234 아미노산, 임부 금기의 원인 성분]; karasurin
triterpenoid: cucurbitacin I·II·B·D(=cucurbitacin)
glycan: trichosan A~E(=trichosan) [혈당강하]

## 괄루인 | rep=karounidiol
multiflorane계 triterpenoid: karounidiol; 7-oxoisomultiflorenol; bryonolol

## 길경 | rep=platycodin D
triterpenoid saponin: platycodin D; platycodin A·C·D₂·D₃; platycodigenin [platycodin의 aglycone]; polygalacin D
lupane계 triterpenoid: betulin
phytosterol: α-spinasterol(=spinasterol)
기타: inulin; apiose

## 당삼 | rep=
sesquiterpenoid: 8β-hydroxyasterolid
alkaloid: perlolyrine
기타: 5-HMF(=5-hydroxymethyl-2-furaldehyde)

## 길초근 | rep=valerenic acid
monoterpenoid: bornyl isovalerate; bornyl acetate
sesquiterpenoid: α-kessyl alcohol; kessylglycol diacetate; valerenic acid
iridoid glycoside: kanokoside A~D(=kanokoside)
alkaloid: chatinine; valerianine

## 단삼 | rep=tanshinone IIA
diterpenoid(abietane, quinone): tanshinone IIA; tanshinone I·IV; cryptotanshinone; dihydrotanshinone; miltirone
phenolic compound: rosmarinic acid; lithospermic acid A·B(=lithospermic acid); salvianolic acid A·B(=salvianolic acid) [지표: salvianolic acid 4.1%↑]
alkaloid: salviamiltamide
*약리 줄(카드): salvianic acid A [카드 약리: 뇌세포 보호]

## 한속단 | rep=acteoside
phenylethanoid: acteoside(=verbascoside); isoacteoside; forsythoside B
iridoid: shanzhiside methyl ester; phloyoside
norterpenoid: phlomisone
terpenoid: oleanolic acid; hederagenin

## 황금 | rep=baicalin
flavonoid(flavone): baicalin; baicalein; wogonin; oroxylin A; skullcapflavone I·II(=skullcapflavone); chrysin
diterpenoid: scutebaicalin

## 대극 | rep=ingol
diterpenoid: ingol; euphpekinensin
flavonoid: quercetin; kaempferol; rutin
tannin: gallic acid; pentagalloylglucose; corilagin; geraniin
식물색소: euphorbia A~C

## 파두 | rep=phorbol ester
tigliane phorbol ester(croton resin): phorbol ester; 13-O-acetylphorbol-20-linolate
독성 단백: crotin
지방유: croton oil

## 독활 | rep=kaurenoic acid
diterpenoid(kaurane·pimarane): kaurenoic acid; continentalic acid(=pimaradienoic acid); 7-oxo-sandaracopimaric acid
triterpenoid: oleanolic acid

## 삼칠 | rep=notoginsenoside R₁(=notoginsenoside)
dammarane saponin: notoginsenoside R₁(=notoginsenoside); ginsenoside Rb₁; ginsenoside Rg₁; ginsenoside Rd; ginsenoside Re
기타: trilinolein; panaxynol; pananotin [항진균 단백질]

## 인삼 | rep=ginsenoside Rb₁ | note=dammarane계 PPD : PPT = 3 : 1. ginsenoside Ro만 oleanane형. 홍삼 특유 ginsenoside(Rg₃·Rh₂ 등)는 찌는 과정에서 생김.
dammarane계 saponin(PPD): ginsenoside Rb₁; ginsenoside Ra; ginsenoside Rb₂; ginsenoside Rc; ginsenoside Rd
dammarane계 saponin(PPT): ginsenoside Rg₁; ginsenoside Re; ginsenoside Rf; ginsenoside Rg₂; ginsenoside Rh₁
oleanane계 saponin: ginsenoside Ro
polyacetylene: panaxynol; panaxytriol
기타: panacene [정유]; β-elemene [정유]; spinacine [alkaloid]; panaxagin [단백질]; panaxan [다당류]
*수삼·건삼 특유(홍삼 카드): malonyl-ginsenoside [홍삼 제조 중 변환]

## 목향 | rep=costunolide
sesquiterpene lactone: costunolide; dehydrocostuslactone; alantolactone; saussurealactone; costic acid; cynaropicrin
amino acid–sesquiterpene 결합체: saussureamine A~E(=saussureamine)
기타: ionone; shikokiol

## 백출 | rep=atractylon
sesquiterpenoid: atractylon; atractylenolide I~III(=atractylenolide)
sesquiterpene glycoside: atractyloside A·B(=atractyloside)
다당체: atractan A~C(=atractan)

## 창출 | rep=β-eudesmol
sesquiterpenoid: β-eudesmol; hinesol; atractylon; atractylenolide
sesquiterpene glycoside: atractyloside A~I(=atractyloside)
polyacetylene: atractylodin

## 백두옹 | rep=pulsatilloside A~C(=pulsatilloside)
lignan: deoxypodophyllotoxin
Pulsatilla 속 공통 성분(lactone): ranunculin; protoanemonin; anemonin [ranunculin → protoanemonin → anemonin]
triterpene saponin: pulsatilloside A~C(=pulsatilloside); pulsatilla saponin A~H; pulsatillic acid

## 부자 | rep=aconitine | note=진통: mesaconitine > aconitine > hypaconitine. 부정맥: beiwutine > mesaconitine > aconitine > hypaconitine. 강심 higenamine은 benzylisoquinoline(diterpene alkaloid 아님).
diterpene alkaloid(aconitine계, 맹독성): aconitine; hypaconitine; mesaconitine; jesaconitine
diterpene alkaloid(atisine계, 저독성): atisine; kobusine; ignavine
기타(강심): higenamine; coryneine
*약리 줄(카드): beiwutine [부정맥 작용 가장 셈]; aconitan A [glycan, 혈당강하]
*법제 산물(카드·족보): benzoylaconine; aconine [법제(가열) → aconitine이 benzoylaconine → aconine으로 가수분해, aconine 독성 1/2000~1/4000]

## 천오 | rep=aconitine
diterpene alkaloid(aconitine계): aconitine; hypaconitine; mesaconitine

## 초오 | rep=aconitine
diterpene alkaloid: aconitine; hypaconitine; mesaconitine
alkaloid: higenamine

## 승마 | rep=cimifugin
cycloartane계 triterpenoid: cimigenol; cimicifugoside; 25-O-methylcimigenol
chromone: cimifugin [고미]; visamminol; visnagin; khellol
benzyltartaric acid 유도체: fukinolic acid; cimicifugic acid
phenolic acid: ferulic acid; isoferulic acid

## 황련 | rep=berberine
isoquinoline alkaloid(protoberberine): berberine; palmatine; coptisine; jateorrhizine; worenine
lignan: woorenoside; pinoresinol
기타: magnoflorine; ferulic acid

## 히드라스티스근 | rep=berberine
isoquinoline alkaloid: β-hydrastine(=hydrastine) [산화 → hydrastinine]; hydrastinine; canadine; berberine

## 백미 | rep=atratoside(=atratoside A~D)
steroid glycoside(C21 pregnane): atratoside(=atratoside A~D); cynatratoside; glaucoside; glaucogenin; atratogenin
neolignan: tetramethoxy-bis(epoxyhydroxypropyl)biphenyl
acetophenone: acetovanillone

## 백부근 | rep=stemonine
alkaloid(Stemona alkaloid): stemonine; stemonidine; stemonamine; stemofoline; tuberostemonine; protostemonine

## 세네가 | rep=senegin I~IV(=senegin)
triterpenoid saponin: senegin I~IV(=senegin)
특정 성분: methyl salicylate [특유의 냄새]
aromatic acid: ferulic acid; sinapic acid; p-methoxycinnamic acid [물 추출액 317 nm 흡수의 원인(족보)]
당류: raffinose; stachyose; polygalitol
기타: senegose A~O(=senegose) [oligosaccharide ester]; hydroxyxanthone

## 원지 | rep=onjisaponin(=onjisaponin A~G)
triterpenoid saponin: onjisaponin(=onjisaponin A~G); tenuifolin [senegic acid의 prosapogenin]; tenuigenin A·B(=tenuigenin)
xanthone: polygalaxanthone; onjixanthone
oligosaccharide polyester: tenuifoliose A~Q(=tenuifoliose); 3,6′-disinapoylsucrose(=disinapoylsucrose)
*약리 줄(카드): tenuifoliside A [항우울]

## 세신 | rep=methyleugenol
정유: methyleugenol [정유의 50%]; asarylketone; safrole; elemicin; eucarvone; 1,8-cineol(=1,8-cineole;cineol)
acidamide: N-isobutyl-dodecatetraenamide; pellitorin
lignan: asarinin; sesamin
alkaloid: aristolactam III; higenamine
기타: aristolochic acid I(=aristolochic acid) [지상부에 많음 → 신장독성]

## 속단 | rep=loganin
iridoid: sweroside; loganin; dipsacus A; cantleyoside
triterpene saponin: asperosaponin VI(=akebia saponin D;asperosaponin); hederagenin 배당체(=hederagenin)
phenolic acid: caffeic acid; caffeoylquinic acid

## 오약 | rep=linderane
sesquiterpenoid: linderenol; linderene; linderane; lindenenone; lindestrene; linderalactone
이량체: bilindestenolide
alkaloid: higenamine; magnoflorine; norisoboldine

## 용담 | rep=gentiopicroside(=gentiopicrin) | note=자료마다 표기 다름: 카드는 gentiopicroside(= gentiopicrin)로 같은 성분이라 적고, 대표 성분 축은 용담·진교 = gentiopicroside, 겐티아나근 = gentiopicrin으로 나눠 적음.
secoiridoid glycoside(쓴맛): gentiopicroside(=gentiopicrin) [7~10%]; swertiamarin; sweroside; trifloroside
xanthone: gentisin
alkaloid: gentianine
phenolic acid: gentisic acid

## 겐티아나근 | rep=gentiopicrin(=gentiopicroside) | note=자료마다 표기 다름: 대표 성분 축은 겐티아나근 = gentiopicrin, 용담·진교 = gentiopicroside로 적지만 카드는 둘을 같은 성분(gentiopicroside = gentiopicrin)으로 적음.
secoiridoid glycoside(고미배당체): gentiopicrin(=gentiopicroside) [약 2%]; sweroside; swertiamarin; amarogentin [가장 쓴 성분]
xanthone: gentisin; isogentisin
flavonoid: isoorientin glucoside

## 진교 | rep=gentiopicroside(=gentiopicrin) | note=자료마다 표기 다름: gentiopicroside = gentiopicrin(카드). 대표 성분 축은 진교 = gentiopicroside로 적음.
secoiridoid glycoside: gentiopicroside(=gentiopicrin); sweroside; trifloroside
alkaloid: gentianine; gentianidine
flavonoid: kushenol I(=kushenol); kurarinone

## 우슬 | rep=inokosterone | note=약전 지표 = ecdysterone(20-hydroxyecdysone)(카드·지표성분 축). 족보 2023-2·2024-1 '우슬의 지표성분' 문항은 inokosterone·ecdysterone 둘 다 정답으로 처리(자료마다 다름).
ecdysteroid(곤충 탈피호르몬): inokosterone; ecdysterone(=20-hydroxyecdysone); ponasteroside A
steroid: β-sitosterol; stigmasterol; rubrosterone
oleanolic acid계 saponin(소량): achyranthoside A~F(=achyranthoside)
acid: K-succinate; K-oxalate

## 울금 | rep=curcumin(=curcumin I·II·III)
황색 색소(diarylheptanoid): curcumin(=curcumin I·II·III)
정유: turmerone; ar-turmerone; zingiberene; 1,8-cineole(=1,8-cineol;cineol)

## 아출 | rep=curzerenone
정유 sesquiterpenoid: curzerenone; ar-turmerone; zederone; curdione; curcumol; germacrone
monoterpenoid: 1,4-cineole; α-pinene; camphor
curcuminoid: curcumin; demethoxycurcumin; bisdemethoxycurcumin
*약리 줄(카드): curcumenol [진통]

## 은시호 | rep=dichotomin(=dichotomin A~I)
cyclopeptide: dichotomin(=dichotomin A~I); gypsophin
flavonoid: 6,8-di-C-galactosyl apigenin
triterpenoid saponin: gypsosaponin A~C(=gypsosaponin); quillaic acid
steroid: α-spinasterol(=spinasterol)

## 인도사목 | rep=reserpine
indole alkaloid: reserpine; deserpidine; rescinnamine; ajmaline; ajmalicine; serpentine

## 스트로판투스 | rep=G-strophanthin(=ouabain)
강심배당체(cardenolide): G-strophanthin(=ouabain); K-strophanthoside; K-strophanthin-β; cymarin

## 자근 | rep=shikonin
naphthoquinone 색소: shikonin; acetylshikonin; isobutylshikonin; alkannin; deoxyshikonin
phenol성 화합물: lithospermic acid A·B(=lithospermic acid); rosmarinic acid
glycan: lithosperman A~C(=lithosperman)

## 작약 | rep=paeoniflorin
monoterpene glycoside(benzoate): paeoniflorin; oxypaeoniflorin; benzoylpaeoniflorin; albiflorin
tannin: gallotannin; galloylpaeoniflorin; pentagalloylglucose
phenol: paeonol
산성 다당류: peonan PA·SB(=peonan)

## 지유 | rep=sanguiin H-6(=sanguiin)
tannin(ellagitannin·gallotannin): sanguiin H-6(=sanguiin) [dimeric ellagitannin, 카드: sanguiin H-1~H-11]; pedunculagin; gallic acid; catechin
triterpenoid: ziyuglycoside I·II(=ziyuglycoside); ursolic acid; sanguisoside A

## 행인 | rep=amygdalin
청산배당체: amygdalin; prunasin
steroid: estrone; α-estradiol
효소: emulsin

## 고편도 | rep=amygdalin
청산배당체: amygdalin [2.5~4%]
효소: emulsin
지방유: olein; linolein

## 도인 | rep=amygdalin
청산배당체: amygdalin
flavonoid: multiflorin A·B(=multiflorin A;multiflorin B;multiflorin;prunuside); multinoside A

## 욱리인 | rep=prunuside(=multiflorin A)
flavonoid: prunuside(=multiflorin A;multiflorin); multiflorin B; afzelin
청산배당체: amygdalin

## 지황 | rep=catalpol
iridoid: catalpol; aucubin; rehmannioside A~D(=rehmannioside); leonuride; melittoside
당류: stachyose [생지황에 가장 많음]; raffinose; sucrose; manninotriose
caffeoyl glycoside: acteoside(=verbascoside)
기타: mannitol

## 현삼 | rep=harpagide
iridoid: harpagide; harpagoside; 8-O-(p-methoxycinnamoyl)harpagide
phenylpropanoid: p-methoxycinnamic acid; buergeriside A₁·B₁·C₁(=buergeriside)

## 천초근 | rep=alizarin
anthraquinone: alizarin; purpurin; pseudopurpurin; munjistin; rubiadin
naphthoquinone·naphthohydroquinone: mollugin; furomollugin; dehydro-α-lapachol
cyclic hexapeptide: RA-I~V·VII·RA-700(=RA-700)
triterpene: rubifolic acid

## 토근 | rep=emetine
isoquinoline alkaloid: emetine; cephaeline; emetamine; psychotrine; protoemetine
monoterpenoid-isoquinoline glycoside: ipecoside; alangiside

## 파극천 | rep=monotropein | avoid=alizarin
iridoid: morindolide; monotropein; asperuloside
anthraquinone: tectoquinone; alizarin 1-methyl ether
oligosaccharide: nystose

## 커피두 | rep=caffeine
purine alkaloid: caffeine; theobromine; theophylline
기타: chlorogenic acid; caffeoylquinic acid; cafestol

## 칼룸바 | rep=palmatine | avoid=berberine;coptisine;worenine;canadine | note=자료마다 다름: 카드 성분 칸에는 berberine이 없지만, 대표 성분 축 보기 풀이와 족보 해설 일부는 칼룸바에도 berberine이 있다고 적음 → 이 덱에서는 묻지 않고 오답 보기로도 쓰지 않음.
alkaloid(protoberberine): palmatine; jateorrhizine; columbamine
furanoditerpene: columbin; isocolumbin; jateorin

## 방기 | rep=sinomenine
phenanthrene(morphinan)계 alkaloid: sinomenine; disinomenine; isosinomenine
aporphine계 alkaloid: magnoflorine; tuduranine
염소 함유 alkaloid: acutumine

## 하수오 | rep=2,3,5,4′-tetrahydroxystilbene-2-O-β-D-glucoside(=tetrahydroxystilbene glucoside;TSG) | avoid=ligustilide | note=대표 성분 축 원본 덱의 하수오 정답이 '2'로 잘려 있음(오류) → 카드·계열 축의 stilbene 배당체로 바로잡음.
stilbene glycoside: 2,3,5,4′-tetrahydroxystilbene-2-O-β-D-glucoside(=tetrahydroxystilbene glucoside;TSG) [지표 0.75%↑]
anthraquinone: chrysophanol; emodin; rhein; physcion
phthalide: 6,7-dihydroxyligustilide
기타: lecithin [3.7%]

## 대황 | rep=sennoside A
dianthrone glycoside: sennoside A [사하 주성분]; sennoside B~F
anthraquinone: chrysophanol; emodin; aloe-emodin; rhein; physcion
tannin: rhatannin I·II(=rhatannin)
*족보(2025-2): rhein anthrone [신선한 대황의 복통 성분 — 유리형 anthrone, 1년 이상 묵혀 씀]

## 노근 | rep=
아미노산: asparagine [약 0.1%]

## 모근 | rep=cylindrin
triterpenoid: cylindrin; arundoin; fernenol
lignan: imperanene; graminone A·B(=graminone)
chromone: flidersiachromone

## 의이인 | rep=coixenolide
지방산 ester: coixenolide [항암]
benzoxazinone: coixol
다당류: coixan A~C(=coixan)

## 대산 | rep=alliin
황함유 화합물: alliin [냄새 없는 전구체]; allicin [alliinase가 세포 파괴 시 alliin에서 만듦 — 자극성 냄새]; diallyl disulfide
기타 황화합물: S-allylcysteine; S-allylmercapto-L-cysteine
단백질·saponin: allivin; voghieroside
다당류: scorodose
*약리 줄(카드): diallyl sulfide [항암(CYP2E1 억제)]

## 총백 | rep=allicin
황함유 화합물: allicin [카드: allicin 계열 — 대산과 같은 황화합물 계열]

## 맥문동 | rep=ophiopogonin D
steroidal saponin: ophiopogonin D; ophiopogonin A·B
homoisoflavonoid: ophiopogonone A·B(=ophiopogonone)

## 백합 | rep=lilioside(=lilioside A~C)
glycerol glycoside: lilioside(=lilioside A~C)
carotenoid: karpoxanthin; lilixanthin

## 여로 | rep=jervine
steroidal alkaloid(jeveratrum): jervine; veratramine; veratrosine
steroidal alkaloid(ceveratrum): protoveratrine A·B(=protoveratrine); cevine

## 절패모 | rep=peimine(=verticine)
steroidal alkaloid: peimine(=verticine); peiminine(=verticinone); peiminoside; fritilline
diterpenoid: trans-communol
*법제(카드): peimine N-oxide [석회에 담갔다 말리면 생성 → 독성↓·혈압강하↑]

## 지모 | rep=timosaponin A-III(=timosaponin)
steroidal saponin: timosaponin A-III(=timosaponin) [카드: timosaponin A-I~A-IV]; sarsasapogenin [timosaponin의 aglycone]
xanthone C-glycoside: mangiferin [지표 0.7%↑]; isomangiferin
lignan: nyasol
glycan: anemaran A~D(=anemaran)

## 천문동 | rep=asparacoside
furostan glycoside: asparagus saponin(Asp-IV~VII)(=asparagus saponin)
spirostanol glycoside: asparacoside
polyacetylene: asparenydiol
phenol: nyasol
기타: 5-methoxymethylfurfural

## 토복령 | rep=smilax saponin(=smilax saponin A·B)
steroidal saponin: smilax saponin(=smilax saponin A·B); dioscin
flavonoid: astilbin; engeletin
stilbene: resveratrol; oxyresveratrol

## 황정 | rep=sibiricoside(=sibiricoside A·B)
steroidal saponin: sibiricoside(=sibiricoside A·B); kingianoside(=kingianoside A~D); diosgenin [PO-1~PO-9의 aglycone]
기타: polygonaquinone

## 콜히쿰자 | rep=colchicine
alkaloid(tropolone): colchicine; colchicoside; demecolcine; 3-demethylcolchicine

## 반하 | rep=homogentisic acid
phenol: homogentisic acid; 3,4-dihydroxybenzaldehyde
다당류: pinellian PA·G(=pinellian)

## 석창포 | rep=β-asarone
정유(phenylpropanoid): β-asarone [주성분]; α-asarone; caryophyllene; methyleugenol
lignan: acoradin

## 천남성 | rep=
기타: diacylglycerylgalactoside; cerebroside [간세포 보호]; benzoic acid; mannitol

## 산약 | rep=dioscin
steroidal saponin: dioscin; diosgenin [dioscin의 aglycone]
기타(마): batatasin I~III(=batatasin); mannan; dioscorin [단백질]
기타(참마): allantoin; dioscoran A~F(=dioscoran)

## 삼릉 | rep=betulinic acid
triterpenoid: betulinic acid; betulin

## 스코폴리아근 | rep=hyoscyamine
tropane alkaloid: hyoscyamine(=(−)-hyoscyamine) [라세미화 → atropine]; atropine; scopolamine; apoatropine
coumarin: scopolin; scopoletin

## 벨라돈나근 | rep=hyoscyamine
tropane alkaloid: hyoscyamine(=(−)-hyoscyamine); scopolamine(=(−)-scopolamine); atropine; apoatropine

## 다투라엽 | rep=hyoscyamine
tropane alkaloid: hyoscyamine(=(−)-hyoscyamine); atropine; scopolamine; metelodine

## 천골 | rep=nupharidine
quinolizidine alkaloid: nupharidine; deoxynupharidine; nupharamine
tannin: nupharin A·B(=nupharin)
dimeric sesquiterpene thioalkaloid: thiobinupharidine [왜개연꽃]

## 연자육 | rep=armepavine
alkaloid(benzylisoquinoline·aporphine): armepavine; N-methylcoclaurine; roemerine; nuciferine; liriodenine; neferine [연심]

## 천마 | rep=gastrodin
phenol 배당체: gastrodin; 4-hydroxybenzyl alcohol; vanillyl alcohol; 4-hydroxybenzaldehyde(=p-hydroxybenzaldehyde); vanillin
phytosterol: β-sitosterol; daucosterol

## 택사 | rep=alisol A·B(=alisol A;alisol B)
tetracyclic triterpenoid(protostane): alisol A·B(=alisol A;alisol B); alisol A monoacetate; alisol B 23-acetate; alisol C
sesquiterpenoid: alismol; alismoxide

## 향부자 | rep=cyperene
sesquiterpenoid(정유): cyperene [주성분]; α-cyperone; cyperol; cyperotundone; kobusone; β-selinene
triterpenoid: oleanolic acid
alkaloid: rotundine A~C(=rotundine)
*약리 줄(카드): 10,12-peroxycalamenene [항말라리아]

## 현호색 | rep=corydaline | avoid=berberine;palmatine;coptisine;jateorrhizine;columbamine;worenine;canadine | note=자료마다 다름: 대표 성분 축 보기 풀이는 berberine·palmatine을 현호색에도 있다고 적지만 카드 성분 칸에는 없음 → 묻지 않고 오답 보기로도 쓰지 않음.
isoquinoline alkaloid(protoberberine 등): corydaline; tetrahydropalmatine; tetrahydrocoptisine; dehydrocorydaline; protopine; corybulbine

## 개자 | rep=sinigrin | note=sinigrin + H₂O → (myrosinase) → allyl isothiocyanate(매운맛)(족보 2022-2·2024-1·2025-2).
유황 화합물(glucosinolate): sinigrin; allyl isothiocyanate
phytoalexin: brassinin; cyclobrassinin
기타: sinapine; sinapic acid

## 내복자 | rep=sulphoraphene
지방유: erucic acid; linoleic acid
항균 물질: raphanin
황 함유 stress metabolite: spirobrassinin; brassinin
기타: sulphoraphene [항암]

## 정력자 | rep=helveticoside
강심배당체: helveticoside; evomonoside
glucosinolate: sinigrin [카드: sinigrin 등 → isothiocyanate]

## 견우자 | rep=pharbitin
resin glycoside(수지배당체): pharbitin; pharbitic acid C·D(=pharbitic acid)

## 토사자 | rep=hyperoside | avoid=pharbitin;pharbitic acid C·D
flavonoid: hyperoside; quercetin; kaempferol

## 대풍자 | rep=hydnocarpic acid
대풍자유 cyclopentenyl 지방산: hydnocarpic acid; chaulmoogric acid; gorlic acid
flavolignan: hydnocarpin
flavonoid: apigenin; luteolin

## 백자인 | rep=cedrol
sesquiterpenoid: cedrol; α-cuparenol
diterpenoid: pinusolide
기타: thujic acid

## 비자 | rep= | note=카드에 실린 성분 중 nuciferol·torreyol은 비자나무 잎 정유, arctigenin·traxillagenin은 줄기 lignan(씨 자체 성분 아님). 씨는 지방유 35%(linoleic acid 위주).
지방유(씨): linoleic acid
*잎 정유(카드): nuciferol; torreyol
*줄기 lignan(카드): arctigenin; traxillagenin

## 빈랑자 | rep=arecoline
pyridine alkaloid: arecoline; arecaidine; guvacine; guvacoline
steroid: diosgenin
tannin: catechin; arecatannin

## 산조인 | rep=sanjoinine A(=frangufoline)
cyclopeptide alkaloid: sanjoinine A(=frangufoline); sanjoinine B·D·F·G₁; mauritine A
alkaloid: zizyphusine; nuciferine; caaverine
flavonoid(C-glycoside): swertisin; spinosin
dammarane glycoside: jujubogenin; jujuboside A~C(=jujuboside)

## 아마인 | rep=linamarin
청산배당체: linamarin
지방유: α-linolenic acid
lignan: secoisolariciresinol diglucoside

## 육두구 | rep=myristicin
phenylpropene: myristicin; trans-isoelemicin(=isoelemicin); safrole
lignan·neolignan: dihydroguaiaretic acid; fragransol
arylalkanone: malabaricone A~C(=malabaricone)
정유: α-pinene; camphene
*약리 줄(카드): eugenol [구풍·건위·항염증]

## 차전자 | rep=plantasan
mucilage: plantasan; plantago-mucilage A
iridoid: aucubin; catalpol
phenolic glycoside: acteoside(=verbascoside); plantamajoside

## 호미카 | rep=strychnine
indole alkaloid: strychnine; brucine; strychnine N-oxide
iridoid: loganin; secologanin; loganic acid
"""

# 어느 생약에서든 오답 보기로 쓰지 않는 흔한 성분(여러 식물에 두루 있어 '없다'고 단정하기 어려움)
GENERIC = """β-sitosterol; stigmasterol; spinasterol; α-spinasterol; daucosterol; quercetin; kaempferol; rutin; apigenin; luteolin;
catechin; gallic acid; ferulic acid; isoferulic acid; caffeic acid; caffeoylquinic acid; chlorogenic acid; sinapic acid;
rosmarinic acid; lithospermic acid A·B; p-methoxycinnamic acid; sucrose; raffinose; stachyose; manninotriose; mannitol;
inulin; nystose; apiose; mannan; oleanolic acid; ursolic acid; hederagenin; soyasaponin I; betulin; 1,8-cineol; 1,8-cineole;
1,4-cineole; α-pinene; camphene; camphor; caryophyllene; β-elemene; β-selinene; linoleic acid; erucic acid; α-linolenic acid;
olein; linolein; GABA; β-eudesmol; hinesol; kaurenoic acid; canavanine; dolicholide; dolichosterone; phytoagglutinin A·B; resveratrol; cerebroside; diacylglycerylgalactoside; 3,4-dihydroxybenzaldehyde; homogentisic acid; K-succinate; K-oxalate; sesamin; asarinin; pinoresinol; corilagin; geraniin; pedunculagin; betulinic acid; fernenol; arundoin; ranunculin; protoanemonin; anemonin; 6-C-glycosyl tetrahydroxyflavone; 6,8-di-C-galactosyl apigenin; isoorientin glucoside; asparagine; lecithin; 5-HMF; vanillin; benzoic acid; acteoside; isoacteoside; higenamine; magnoflorine;
nuciferine; nyasol; diosgenin; emulsin; pentagalloylglucose; gallotannin; afzelin; hyperoside; daidzein; formononetin;
zingiberene; ar-turmerone; turmerone; scopoletin; umbelliferone; scopolin; allantoin; diallyl disulfide; methyleugenol; safrole;
panaxynol; falcarindiol; falcarinol; psoralen; bergapten; imperatorin; isoimperatorin; xanthotoxin; emodin; chrysophanol;
physcion; rhein; aloe-emodin; catalpol; aucubin; loganin; sweroside; deoxypodophyllotoxin; sinigrin; brassinin; amygdalin"""

# 같은 계열이라 한 생약이 하나라도 가지면 나머지도 오답 보기로 쓰지 않는 묶음(자료에 안 적혔을 뿐 있을 수 있음)
RISK_GROUPS = [
 "berberine; palmatine; coptisine; jateorrhizine; columbamine; worenine; canadine; tetrahydropalmatine; tetrahydrocoptisine; corydaline; dehydrocorydaline; corybulbine; protopine; β-hydrastine; hydrastinine",
 "aconitine; mesaconitine; hypaconitine; jesaconitine; atisine; kobusine; ignavine; beiwutine; benzoylaconine; aconine; coryneine; aconitan A",
 "ginsenoside; notoginsenoside R₁; malonyl-ginsenoside; panaxytriol; panacene; spinacine; panaxagin; panaxan; pananotin; trilinolein",
 "hyoscyamine; scopolamine; atropine; apoatropine; metelodine",
 "nodakenin; notopterol; bergaptol; oxypeucedanin; phellopterin; byakangelicin; byakangelicol; marmesin; deltoin; angelicin; isopsoralen; bakuchicin; psoralen; bergapten; imperatorin; isoimperatorin; xanthotoxin; angelic acid",
 "decursin; decursinol; decursinol angelate; praeruptorin A·B; praeruptorin C·E; qianhucoumarin D",
 "falcarindiol; falcarinol; panaxynol; panaxytriol; saikodiyne A~C; atractylodin; asparenydiol",
 "ligustilide; butylidenephthalide; butylphthalide; cnidilide; senkyunolide; 6,7-dihydroxyligustilide",
 "chrysophanol; emodin; physcion; rhein; aloe-emodin; obtusifolin; aurantio-obtusin; alizarin; purpurin; pseudopurpurin; munjistin; rubiadin; tectoquinone; alizarin 1-methyl ether; rhein anthrone; sennoside A; sennoside B~F; torachrysone; rubrofusarin",
 "catalpol; aucubin; loganin; sweroside; harpagide; harpagoside; monotropein; asperuloside; rehmannioside A~D; leonuride; melittoside; gentiopicroside; swertiamarin; trifloroside; amarogentin; secologanin; loganic acid; morindolide; shanzhiside methyl ester; phloyoside; cantleyoside; dipsacus A; kanokoside A~D",
 "matrine; oxymatrine; sophoranol; anagyrine; methylcytisine; sophocarpine; nupharidine; deoxynupharidine; nupharamine; thiobinupharidine",
 "puerarin; daidzin; daidzein; genistein; formononetin; calycosin; tectorigenin; tectoridin; irisolidone; kakkalide; astraisoflavan; astrapterocarpan; glabridin; psoralenol; corylin; maackiain; kurarinone; kurarinol; kushenol; sophoraflavone G; liquiritin; liquiritigenin; isoliquiritin; isoliquiritigenin; licochalcone",
 "curcumin; demethoxycurcumin; bisdemethoxycurcumin; turmerone; ar-turmerone; zingiberene; germacrone; curzerenone; curdione; curcumol; zederone; curcumenol",
 "methyleugenol; safrole; myristicin; elemicin; trans-isoelemicin; β-asarone; α-asarone; eugenol; asarylketone",
 "dioscin; diosgenin; timosaponin A-III; sarsasapogenin; ophiopogonin D; ophiopogonin A·B; smilax saponin; asparacoside; asparagus saponin(Asp-IV~VII); sibiricoside; kingianoside",
 "amygdalin; prunasin; linamarin",
 "sinigrin; allyl isothiocyanate; sulphoraphene; brassinin; cyclobrassinin; spirobrassinin; sinapine; raphanin",
 "atractylon; atractylenolide; β-eudesmol; hinesol; atractyloside",
 "alliin; allicin; diallyl disulfide; diallyl sulfide; S-allylcysteine; S-allylmercapto-L-cysteine; allivin; voghieroside; scorodose",
 "saikosaponin a·d; saikosaponin b·c·e·f·g; platycodin D; platycodin A·C·D₂·D₃; platycodigenin; polygalacin D; senegin I~IV; onjisaponin; tenuifolin; tenuigenin A·B; glycyrrhizin; glycyrrhetic acid; pulsatilloside A~C; pulsatilla saponin A~H; pulsatillic acid; gypsosaponin A~C; quillaic acid; achyranthoside A~F; asperosaponin VI; jujuboside A~C; jujubogenin; kudzusaponin; kaikasaponin I~III; lablab saponin I; lablaboside A~F; astragaloside I~IV; ziyuglycoside I·II",
 "multiflorin A·B; prunuside; multiflorin B; multinoside A",
 "valerenic acid; kessylglycol diacetate; α-kessyl alcohol; bornyl isovalerate; bornyl acetate; chatinine; valerianine",
 "gentianine; gentianidine; gentisin; isogentisin; gentisic acid; isoorientin glucoside",
 "stemonine; stemonidine; stemonamine; stemofoline; tuberostemonine; protostemonine",
 "reserpine; deserpidine; rescinnamine; ajmaline; ajmalicine; serpentine; strychnine; brucine; strychnine N-oxide; physostigmine; norphysostigmine; eseramine; geneserine",
 "sanjoinine A; sanjoinine B·D·F·G₁; mauritine A; dichotomin; gypsophin; zizyphusine; caaverine",
 "armepavine; N-methylcoclaurine; roemerine; liriodenine; neferine; sinomenine; disinomenine; isosinomenine; tuduranine; acutumine; norisoboldine",
]

# 같은 식물·같은 속이라 서로 오답 보기를 빌려 쓰지 않는 생약 묶음(자료가 대비를 명시한 경우만 예외 허용: ALLOW)
SIBLINGS = [["갈근", "갈화"], ["부자", "천오", "초오"], ["인삼", "삼칠"], ["행인", "고편도", "도인", "욱리인"], ["백출", "창출"],
            ["용담", "겐티아나근", "진교"], ["스코폴리아근", "벨라돈나근", "다투라엽"], ["당귀", "일당귀", "백지"], ["울금", "아출"],
            ["대산", "총백"], ["괄루근", "괄루인"], ["세네가", "원지"], ["지황", "현삼"], ["황련", "히드라스티스근", "칼룸바", "현호색"],
            ["개자", "내복자", "정력자"], ["방풍", "해방풍"], ["산약", "토복령", "황정"], ["맥문동", "천문동"]]
# 자료가 '이 생약에는 없다'고 명시해 대비시키는 오답(형제 생약에서 빌려도 됨)
ALLOW = {"갈근": ["tectorigenin", "tectoridin", "kakkalide"], "갈화": ["puerarin", "daidzin"],
         "당귀": ["ligustilide", "butylidenephthalide", "butylphthalide"],
         "일당귀": ["decursin", "decursinol angelate", "decursinol"],
         "해방풍": ["hamaudol", "ledebouriellol"],
         "백출": ["β-eudesmol", "hinesol"], "창출": []}

# 과 안에서 흔한 계열이라 같은 과 생약끼리는 오답 보기로 쓰지 않는 것(ALLOW 예외)
FAMILY_GENERIC = {
 "산형과 Umbelliferae": "ligustilide; butylidenephthalide; butylphthalide; cnidilide; senkyunolide; nodakenin; notopterol; bergaptol; oxypeucedanin; phellopterin; byakangelicin; byakangelicol; marmesin; deltoin; psoralen; bergapten; imperatorin; isoimperatorin; xanthotoxin; angelic acid; falcarindiol; falcarinol; panaxynol; saikodiyne A~C; phenylethyl ferulate; arabinogalactan",
 "꿀풀과 Labiatae": "acteoside; isoacteoside; forsythoside B; shanzhiside methyl ester; phloyoside; phlomisone; rosmarinic acid; salvianolic acid A·B; salvianic acid A; lithospermic acid A·B",
 "국화과 Compositae": "β-eudesmol; hinesol; atractylon; atractylenolide; ionone; costunolide; dehydrocostuslactone; cynaropicrin; alantolactone; costic acid",
 "꼭두서니과 Rubiaceae": "asperuloside; monotropein; morindolide; alizarin 1-methyl ether; tectoquinone",
 "장미과 Rosaceae": "sanguiin H-6; pedunculagin; ziyuglycoside I·II; sanguisoside A",
 "벼과 Gramineae": "cylindrin; arundoin; fernenol; imperanene; graminone A·B; flidersiachromone",
 "두릅나무과 Araliaceae": "panaxynol; panaxytriol; oleanolic acid",
}
