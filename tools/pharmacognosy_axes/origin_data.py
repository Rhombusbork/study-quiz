# 생약 기원식물 표 (1번 축). 근거 표기: KP=식약처 약전/생약규격집 원문 확인, J=족보 보기·정답으로 확인,
# N=사용자 노트(study-system notes/생약학), P=논문 속 KP 표(JAKO201707464563416), G=일반 지식(약전 원문 미확인)
# plants: [(한글명, 학명)], 첫째가 대표. part: 약용부위(한글). note: 해설용 덧붙임.
D = {}
def a(drug, latin, plants, part, src, note=""):
    D[drug] = dict(latin=latin, plants=plants, part=part, src=src, note=note)

# 콩과 Leguminosae
a("갈근","Puerariae Radix",[("칡","Pueraria lobata")],"뿌리(그대로 또는 주피를 제거한 것)","KP","같은 식물: 갈화 Puerariae Flos = 칡의 꽃(꽃봉오리)")
a("갈화","Puerariae Flos",[("칡","Pueraria lobata")],"꽃(꽃봉오리)","J","같은 식물: 갈근 Puerariae Radix = 칡의 뿌리. 족보: '칡의 꽃봉오리에 해당하는 생약인 갈화'")
a("감초","Glycyrrhizae Radix et Rhizoma",[("감초","Glycyrrhiza uralensis"),("광과감초","Glycyrrhiza glabra"),("창과감초","Glycyrrhiza inflata")],"뿌리 및 뿌리줄기(그대로 또는 주피를 제거한 것)","KP")
a("고삼","Sophorae Radix",[("고삼(도둑놈의지팡이)","Sophora flavescens")],"뿌리","G")
a("데리스근","Tuba Radix",[("데리스","Derris elliptica")],"뿌리","G","라틴 생약명 Tuba Radix는 족보 2021-2 표기")
a("황기","Astragali Radix",[("황기","Astragalus membranaceus"),("몽골황기","Astragalus membranaceus var. mongholicus")],"뿌리","G")
a("결명자","Cassiae Semen",[("결명차","Cassia tora"),("결명","Cassia obtusifolia")],"잘 익은 씨","KP","주의: 결명차 = C. tora, 결명 = C. obtusifolia")
a("백편두","Dolichos Semen",[("편두","Dolichos lablab")],"잘 익은 씨","G")
a("보골지","Psoraleae Semen",[("보골지","Psoralea corylifolia")],"잘 익은 열매(씨)","G")
a("카라발두","Physostigmatis Semen",[("카라발두(Calabar bean)","Physostigma venenosum")],"씨","J","Ordeal bean = Calabar bean. 족보 정답 학명 Physostigma venenosum")
# 산형과 Umbelliferae
a("강활","Osterici seu Notopterygii Radix et Rhizoma",[("강활","Ostericum koreanum"),("중국강활","Notopterygium incisum"),("관엽강활","Notopterygium forbesii")],"강활은 뿌리, 중국강활·관엽강활은 뿌리줄기 및 뿌리","KP","seu = 또는: Ostericum 또는 Notopterygium")
a("당귀","Angelicae Gigantis Radix",[("참당귀","Angelica gigas")],"뿌리","N","한국 당귀 = 참당귀(decursin). 일당귀 A. acutiloba·중국당귀 A. sinensis는 phthalide")
a("일당귀","Japonicae Angelicae Radix",[("일당귀","Angelica acutiloba")],"뿌리","N","참당귀 A. gigas와 구별")
a("방풍","Saposhnikoviae Radix",[("방풍","Saposhnikovia divaricata")],"뿌리","G")
a("백지","Angelicae Dahuricae Radix",[("구릿대","Angelica dahurica"),("항백지","Angelica dahurica var. formosana")],"뿌리","KP")
a("시호","Bupleuri Radix",[("시호","Bupleurum falcatum")],"뿌리","G","약전은 시호와 그 변종을 함께 기원으로 둠(미확인)")
a("전호","Peucedani Radix",[("바디나물","Angelica decursiva"),("백화전호","Peucedanum praeruptorum")],"뿌리","J","족보: 천호(전호) 학명 = Angelica decursiva, Peucedanum praeruptorum")
a("천궁","Cnidii Rhizoma",[("천궁","Cnidium officinale"),("중국천궁","Ligusticum chuanxiong")],"뿌리줄기(그대로 또는 끓는 물에 데친 것)","KP")
a("해방풍","Glehniae Radix cum Rhizoma",[("갯방풍","Glehnia littoralis")],"뿌리 및 뿌리줄기","G","cum = ~와 함께")
# 박과
a("괄루근","Trichosanthis Radix",[("하눌타리","Trichosanthes kirilowii"),("쌍변괄루","Trichosanthes rosthornii")],"뿌리(피층을 제거한 것)","KP","별명 천화분. 같은 식물: 괄루인 = 씨")
a("괄루인","Trichosanthis Semen",[("하눌타리","Trichosanthes kirilowii"),("쌍변괄루","Trichosanthes rosthornii")],"잘 익은 씨","G","같은 식물: 괄루근 = 뿌리")
# 초롱꽃과
a("길경","Platycodi Radix",[("도라지","Platycodon grandiflorum")],"뿌리","G")
a("당삼","Codonopsis Pilosulae Radix",[("당삼","Codonopsis pilosula")],"뿌리","G")
# 마타리과
a("길초근","Valerianae Radix et Rhizoma",[("쥐오줌풀","Valeriana fauriei")],"뿌리 및 뿌리줄기","N")
# 꿀풀과
a("단삼","Salviae Miltiorrhizae Radix",[("단삼","Salvia miltiorrhiza")],"뿌리","G")
a("한속단","Phlomidis Radix",[("속단","Phlomis umbrosa")],"뿌리","J","족보: 속단(Dipsacus)과 한속단(Phlomis) 구별. 식물 이름이 '속단'인 것은 한속단의 기원")
a("황금","Scutellariae Radix",[("황금","Scutellaria baicalensis")],"뿌리","J")
# 대극과
a("대극","Euphorbiae Pekinensis Radix",[("대극","Euphorbia pekinensis")],"뿌리","J")
a("파두","Crotonis Semen",[("파두","Croton tiglium")],"씨","G")
# 두릅나무과
a("독활","Araliae Continentalis Radix",[("독활(땅두릅)","Aralia continentalis")],"뿌리","P","한국 독활은 두릅나무과 Aralia. 중국 독활은 산형과 Angelica pubescens라 다름")
a("삼칠","Notoginseng Radix et Rhizoma",[("삼칠","Panax notoginseng")],"뿌리 및 뿌리줄기","G","별명 전칠")
a("인삼","Ginseng Radix",[("인삼","Panax ginseng")],"뿌리","G","같은 식물: 홍삼 Ginseng Radix Rubra = 쪄서 말린 것")
# 국화과
a("목향","Aucklandiae Radix",[("목향","Aucklandia lappa")],"뿌리","J")
a("백출","Atractylodis Rhizoma Alba",[("삽주","Atractylodes japonica"),("큰꽃삽주(백출)","Atractylodes macrocephala")],"뿌리줄기(주피를 벗기기도 함)","KP","창출(모창출 A. lancea·북창출 A. chinensis)과 구별")
a("창출","Atractylodis Rhizoma",[("모창출","Atractylodes lancea"),("북창출","Atractylodes chinensis")],"뿌리줄기","J","족보: 창출 기원 = 모창출·북창출 (삽주·당백출은 백출)")
# 미나리아재비과
a("백두옹","Pulsatillae Radix",[("할미꽃","Pulsatilla koreana")],"뿌리","KP","할미꽃 또는 동속식물")
a("부자","Aconiti Lateralis Radix Preparata",[("오두","Aconitum carmichaeli")],"자근(子根, 곁뿌리)을 가공한 것(염부자·부자편·포부자)","KP","같은 식물: 천오 = 오두의 모근. 족보: 부자는 자근, 오두는 모근")
a("천오","Aconiti Tuber",[("오두","Aconitum carmichaeli")],"모근(母根, 덩이뿌리)","J","족보: 천오 기원 = Aconitum carmichaeli (kusnezoffii·ciliare는 초오, koreanum은 백부자)")
a("초오","Aconiti Ciliare Tuber",[("놋젓가락나물","Aconitum ciliare"),("이삭바꽃","Aconitum kusnezoffii")],"덩이뿌리","G","라틴명에 ciliare가 들어 있음. 천오(A. carmichaeli)와 구별")
a("위령선","Clematidis Radix et Rhizoma",[("으아리","Clematis mandshurica")],"뿌리(및 뿌리줄기)","KP","으아리 또는 동속 근연식물")
a("승마","Cimicifugae Rhizoma",[("눈빛승마","Cimicifuga heracleifolia")],"뿌리줄기","J","족보 정답 학명 Cimicifuga heracleifolia(한글명 눈빛승마와 다른 승마속 기원은 약전 원문 미확인)")
a("황련","Coptidis Rhizoma",[("황련","Coptis japonica"),("중국황련","Coptis chinensis"),("삼각엽황련","Coptis deltoidea"),("운련","Coptis teeta")],"뿌리줄기(뿌리를 제거한 것)","KP")
a("히드라스티스근","Hydrastidis Rhizoma",[("히드라스티스","Hydrastis canadensis")],"뿌리줄기 및 뿌리","G","라틴명은 족보 표기(Hydrastidis Rhizoma)")
# 박주가리과
a("백미","Cynanchi Atrati Radix et Rhizoma",[("백미꽃","Cynanchum atratum"),("만생백미","Cynanchum versicolor")],"뿌리 및 뿌리줄기","G")
# 백부과
a("백부근","Stemonae Radix",[("만생백부","Stemona japonica"),("직립백부","Stemona sessilifolia"),("대엽백부","Stemona tuberosa")],"덩이뿌리","KP")
# 원지과
a("세네가","Senegae Radix",[("세네가","Polygala senega")],"뿌리","G","라틴 생약명은 덱 자료에 없어 일반 표기를 씀. 원지(P. tenuifolia)와 같은 속")
a("원지","Polygalae Radix",[("원지","Polygala tenuifolia")],"뿌리","G")
# 쥐방울덩굴과
a("세신","Asari Radix et Rhizoma",[("민족도리풀","Asiasarum heterotropoides var. mandshuricum"),("서울족도리풀","Asiasarum sieboldii var. seoulense")],"뿌리 및 뿌리줄기","P","지상부에 aristolochic acid(신장독성) → 뿌리·뿌리줄기만 씀")
# 산토끼꽃과
a("속단","Dipsaci Radix",[("천속단","Dipsacus asperoides")],"뿌리","J","족보: 속단 기원 = Dipsacus asperoides. Phlomis umbrosa는 한속단")
# 녹나무과
a("오약","Linderae Radix",[("오약","Lindera strychnifolia")],"뿌리","KP")
# 용담과
a("용담","Gentianae Scabrae Radix et Rhizoma",[("용담","Gentiana scabra")],"뿌리 및 뿌리줄기","G","과남풀 등 동속식물도 기원(미확인)")
a("겐티아나근","Gentianae Luteae Radix et Rhizoma",[("겐티아나","Gentiana lutea")],"뿌리 및 뿌리줄기","G")
a("진교","Gentianae Macrophyllae Radix",[("진교","Gentiana macrophylla")],"뿌리","G","다른 동속식물도 기원(미확인)")
# 비름과
a("우슬","Achyranthis Radix",[("쇠무릎","Achyranthes japonica"),("우슬","Achyranthes bidentata")],"뿌리","P")
# 생강과
a("울금","Curcumae Radix",[("강황","Curcuma longa"),("온울금","Curcuma wenyujin"),("광서아출","Curcuma kwangsiensis"),("봉아출","Curcuma phaeocaulis")],"덩이뿌리","G","울금의 대표 기원식물 이름이 '강황'(C. longa). 아출(뿌리줄기)과 식물이 겹침")
a("아출","Curcumae Rhizoma",[("봉아출","Curcuma phaeocaulis"),("광서아출","Curcuma kwangsiensis"),("온울금","Curcuma wenyujin")],"뿌리줄기(그대로 또는 쪄서 말린 것)","KP","울금(덩이뿌리)과 식물이 겹침: Radix vs Rhizoma로 구별")
# 석죽과
a("은시호","Stellariae seu Gypsophilae Radix",[("은시호","Stellaria dichotoma var. lanceolata"),("대나물","Gypsophila oldhamiana")],"뿌리","G","seu = 또는: Stellaria 또는 Gypsophila. 족보 보기에 Gypsophila oldhamiana가 나옴")
# 협죽도과
a("인도사목","Rauwolfiae Radix",[("인도사목","Rauwolfia serpentina")],"뿌리","G")
a("스트로판투스","Strophanthi Semen",[("스트로판투스","Strophanthus kombe")],"씨","G")
# 지치과
a("자근","Lithospermi Radix",[("지치","Lithospermum erythrorhizon")],"뿌리","J")
# 작약과
a("작약","Paeoniae Radix",[("작약","Paeonia lactiflora")],"뿌리","J")
# 장미과
a("지유","Sanguisorbae Radix",[("오이풀","Sanguisorba officinalis")],"뿌리","J")
a("행인","Armeniacae Semen",[("살구나무","Prunus armeniaca var. ansu"),("개살구나무","Prunus mandshurica var. glabra"),("시베리아살구","Prunus sibirica"),("아르메니아살구","Prunus armeniaca")],"잘 익은 씨","KP")
a("고편도","Amygdali Semen Amara",[("고편도","Prunus amygdalus var. amara")],"씨","G","Amara = 쓴(bitter almond)")
a("도인","Persicae Semen",[("복숭아나무","Prunus persica"),("산복사","Prunus davidiana")],"잘 익은 씨","G")
a("욱리인","Pruni Japonicae Semen",[("이스라지","Prunus japonica")],"잘 익은 씨","G","동속 근연식물도 기원(미확인)")
# 현삼과
a("지황","Rehmanniae Radix",[("지황","Rehmannia glutinosa")],"뿌리","G","같은 식물: 건지황·숙지황")
a("현삼","Scrophulariae Radix",[("현삼","Scrophularia buergeriana"),("중국현삼","Scrophularia ningpoensis")],"뿌리","G")
# 꼭두서니과
a("천초근","Rubiae Radix",[("꼭두서니","Rubia akane")],"뿌리","N","동속식물(R. cordifolia)도 기원(미확인)")
a("토근","Ipecacuanhae Radix et Rhizoma",[("토근","Cephaelis ipecacuanha")],"뿌리 및 뿌리줄기","G")
a("파극천","Morindae Radix",[("파극천","Morinda officinalis")],"뿌리","G")
a("커피두","Coffeae Semen",[("커피나무","Coffea arabica")],"씨","G")
# 방기과
a("칼룸바","Calumbae Radix",[("칼룸바","Jateorhiza columba")],"뿌리","G","라틴 생약명은 덱 자료에 없어 일반 표기를 씀")
a("방기","Sinomeni Caulis et Rhizoma",[("방기(청풍등)","Sinomenium acutum")],"줄기 및 뿌리줄기","G")
# 마디풀과
a("하수오","Polygoni Multiflori Radix",[("하수오","Polygonum multiflorum")],"덩이뿌리","KP","약전 과명 표기는 여뀌과")
a("대황","Rhei Radix et Rhizoma",[("장엽대황","Rheum palmatum"),("탕구트대황","Rheum tanguticum"),("약용대황","Rheum officinale")],"뿌리 및 뿌리줄기","P","족보: R. coreanum·R. rhaponticum은 기원이 아님(금문대황 아님)")
# 벼과
a("노근","Phragmitis Rhizoma",[("갈대","Phragmites communis")],"뿌리줄기","J")
a("모근","Imperatae Rhizoma",[("띠","Imperata cylindrica var. koenigii")],"뿌리줄기","G")
a("의이인","Coicis Semen",[("율무","Coix lacryma-jobi var. mayuen")],"씨(종피를 제거한 것)","J")
# 백합과
a("대산","Allii Bulbus",[("마늘","Allium sativum")],"비늘줄기","G")
a("총백","Allii Fistulosi Bulbus",[("파","Allium fistulosum")],"비늘줄기","G")
a("맥문동","Liriopis seu Ophiopogonis Tuber",[("맥문동","Liriope platyphylla"),("소엽맥문동","Ophiopogon japonicus")],"덩이뿌리","KP","seu = 또는: Liriope 또는 Ophiopogon")
a("백합","Lilii Bulbus",[("참나리","Lilium lancifolium"),("당나리","Lilium brownii var. viridulum"),("큰솔나리","Lilium pumilum")],"비늘줄기","KP")
a("여로","Veratri Rhizoma",[("여로","Veratrum maackii var. japonicum")],"뿌리줄기(및 뿌리)","G","한국민족문화대백과 기준 학명. 약전 원문 미확인")
a("절패모","Fritillariae Thunbergii Bulbus",[("절패모","Fritillaria thunbergii")],"비늘줄기","G")
a("지모","Anemarrhenae Rhizoma",[("지모","Anemarrhena asphodeloides")],"뿌리줄기","G")
a("천문동","Asparagi Tuber",[("천문동","Asparagus cochinchinensis")],"덩이뿌리","G")
a("토복령","Smilacis Rhizoma",[("청미래덩굴","Smilax china"),("광엽발계","Smilax glabra")],"뿌리줄기","KP")
a("황정","Polygonati Rhizoma",[("층층갈고리둥굴레","Polygonatum sibiricum"),("진황정","Polygonatum falcatum"),("전황정","Polygonatum kingianum"),("다화황정","Polygonatum cyrtonema")],"뿌리줄기","N","족보: 둥굴레 P. odoratum은 옥죽(위유)의 기원이라 황정 기원이 아님")
a("콜히쿰자","Colchici Semen",[("콜히쿰","Colchicum autumnale")],"씨","G")
# 천남성과
a("반하","Pinelliae Tuber",[("반하","Pinellia ternata")],"덩이줄기(주피를 제거한 것)","G")
a("석창포","Acori Graminei Rhizoma",[("석창포","Acorus gramineus")],"뿌리줄기","G")
a("천남성","Arisaematis Rhizoma",[("천남성","Arisaema amurense var. serratum")],"덩이줄기","G","라틴명은 Rhizoma지만 실제 약용부위는 덩이줄기. 동속식물도 기원(미확인). 족보 보기에 Arisaema amurense가 나옴")
# 마과
a("산약","Dioscoreae Rhizoma",[("마","Dioscorea batatas"),("참마","Dioscorea japonica")],"뿌리줄기(담근체)","J","족보: D. tokoro·D. nipponica는 기원이 아님")
# 흑삼릉과
a("삼릉","Sparganii Rhizoma",[("흑삼릉","Sparganium stoloniferum")],"덩이줄기","G")
# 가지과
a("스코폴리아근","Scopoliae Rhizoma",[("미치광이풀","Scopolia japonica"),("서양미치광이풀","Scopolia carniolica")],"뿌리줄기","KP","라틴 생약명은 덱 자료에 없어 약전 영문·일반 표기를 씀")
a("벨라돈나근","Belladonnae Radix",[("벨라돈나","Atropa belladonna")],"뿌리","G")
a("다투라엽","Daturae Folium",[("독말풀(다투라)","Datura stramonium")],"잎","G","⚠ 기원 종(stramonium/metel)을 약전 원문으로 확인하지 못함")
# 수련과
a("천골","Nupharis Rhizoma",[("개연꽃","Nuphar japonicum")],"뿌리줄기","J","족보: 개연꽃 및 동속식물의 뿌리줄기 = Nupharis Rhizoma")
a("연자육","Nelumbinis Semen",[("연꽃","Nelumbo nucifera")],"잘 익은 씨","G")
# 난초과
a("천마","Gastrodiae Rhizoma",[("천마","Gastrodia elata")],"덩이줄기(쪄서 말린 것)","G")
# 택사과
a("택사","Alismatis Rhizoma",[("질경이택사","Alisma orientale")],"덩이줄기","J","족보 정답 학명 Alisma orientale")
# 사초과
a("향부자","Cyperi Rhizoma",[("향부자","Cyperus rotundus")],"뿌리줄기","G")
# 양귀비과
a("현호색","Corydalis Tuber",[("연호색","Corydalis turtschaninovii f. yanhusuo")],"덩이줄기","G")
# 십자화과
a("개자","Brassicae Semen",[("겨자","Brassica juncea")],"잘 익은 씨","N")
a("내복자","Raphani Semen",[("무","Raphanus sativus")],"잘 익은 씨","N")
a("정력자","Lepidii seu Descurainiae Semen",[("다닥냉이","Lepidium apetalum"),("재쑥","Descurainia sophia")],"잘 익은 씨","N","seu = 또는: Lepidium 또는 Descurainia")
# 메꽃과
a("견우자","Pharbitidis Semen",[("나팔꽃","Pharbitis nil"),("둥근잎나팔꽃","Pharbitis purpurea")],"잘 익은 씨","N")
a("토사자","Cuscutae Semen",[("새삼","Cuscuta japonica"),("갯실새삼","Cuscuta chinensis")],"잘 익은 씨","G")
# 이나무과
a("대풍자","Hydnocarpi Semen",[("대풍자","Hydnocarpus anthelmintica")],"씨","KP","관능검사지침: 동속 근연식물(해남대풍자 등)도 함께 언급. 과명은 산유자나무과로도 씀")
# 측백나무과
a("백자인","Thujae Semen",[("측백나무","Thuja orientalis")],"씨","G")
# 주목과
a("비자","Torreyae Semen",[("비자나무","Torreya nucifera")],"씨","G")
# 야자과
a("빈랑자","Arecae Semen",[("빈랑","Areca catechu")],"씨","G")
# 갈매나무과
a("산조인","Zizyphi Semen",[("묏대추나무","Zizyphus jujuba var. spinosa")],"잘 익은 씨","G")
# 아마과
a("아마인","Lini Semen",[("아마","Linum usitatissimum")],"씨","G")
# 육두구과
a("육두구","Myristicae Semen",[("육두구","Myristica fragrans")],"씨","J")
# 질경이과
a("차전자","Plantaginis Semen",[("질경이","Plantago asiatica"),("털질경이","Plantago depressa")],"잘 익은 씨","J")
# 마전과
a("호미카","Strychni Semen",[("마전","Strychnos nux-vomica")],"씨","J","족보 보기 Strychni Semen")

# 족보에 나온 '기원이 아닌' 같은 속 식물(함정 오답용): (한글/설명, 학명)
DECOY = {
 "창출":[("삽주(백출 기원)","Atractylodes japonica"),("큰꽃삽주(백출 기원)","Atractylodes macrocephala")],
 "백출":[("모창출(창출 기원)","Atractylodes lancea"),("북창출(창출 기원)","Atractylodes chinensis")],
 "천오":[("이삭바꽃(초오 기원)","Aconitum kusnezoffii"),("놋젓가락나물(초오 기원)","Aconitum ciliare"),("백부자 기원","Aconitum koreanum")],
 "초오":[("오두(천오·부자 기원)","Aconitum carmichaeli"),("백부자 기원","Aconitum koreanum")],
 "부자":[("이삭바꽃(초오 기원)","Aconitum kusnezoffii"),("놋젓가락나물(초오 기원)","Aconitum ciliare"),("백부자 기원","Aconitum koreanum")],
 "대황":[("조선대황(기원 아님)","Rheum coreanum"),("라폰티카대황(기원 아님)","Rheum rhaponticum")],
 "산약":[("도꼬로마(기원 아님)","Dioscorea tokoro"),("부채마(기원 아님)","Dioscorea nipponica")],
 "황정":[("둥굴레(옥죽 기원)","Polygonatum odoratum")],
 "당귀":[("일당귀","Angelica acutiloba"),("중국당귀","Angelica sinensis")],
 "일당귀":[("참당귀(당귀 기원)","Angelica gigas"),("중국당귀","Angelica sinensis")],
 "속단":[("속단(한속단 기원)","Phlomis umbrosa")],
 "한속단":[("천속단(속단 기원)","Dipsacus asperoides")],
}
FAMILIES = None  # 과 순서는 빌드 스크립트에서 기존 축 덱 순서로 정함
