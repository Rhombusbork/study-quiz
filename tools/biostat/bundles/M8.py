"""M8 독립된 두 군 (21장, 35장). 근거표 FACTS 는 교재 쪽수, OUTSIDE 는 교재에 없어 밖에서 확인한 것.

key: 그 쪽에 실제로 나오는 낱말(정규식). 쪽수 확인은 ~/study/system/auto/의약통계_묶음/scripts/근거쪽확인.py M8.
warn: 교재의 ⚠️ 자리나 교재 오류. '확정:' 뒤에 바른 내용과 근거.
"""
NAME = "독립된 두 군"

R_TTEST = "https://stat.ethz.ch/R-manual/R-devel/library/stats/html/t.test.html"
R_WILCOX = "https://stat.ethz.ch/R-manual/R-devel/library/stats/html/wilcox.test.html"
R_SHAPIRO = "https://stat.ethz.ch/R-manual/R-devel/library/stats/html/shapiro.test.html"
NIST_LEVENE = "https://www.itl.nist.gov/div898/handbook/eda/section3/eda35a.htm"

FACTS = [
    # ── 어떤 자료인가 ──
    dict(kind="자료", term="서로 독립적인 두 집단", page="111쪽", key="서로 관련이 없는",
         say="서로 관련이 없는 두 집단에서 얻은 표본. 관심변수는 수치형이거나 순서형이고, 두 집단의 모평균이나 분포가 다른지 묻는다."),
    dict(kind="자료", term="검정방법의 선택", page="92쪽", key="검정방법의 선택",
         say="연구의 설계, 변수의 종류, 자료가 따르는 분포의 형태로 정한다."),
    # ── 두 독립표본 t-검정 ──
    dict(kind="검정", term="두 독립표본 t-검정", page="111쪽", key="두 독립표본 \\*t\\*-검정",
         say="서로 독립적인 두 집단의 모평균이 같은지 보는 검정 (two independent sample t-test). 교재는 '독립표본 t-검정'이라고도 쓴다(205쪽, 310쪽)."),
    dict(kind="가정", term="두 독립표본 t-검정의 가정", page="111쪽", key="등분산",
         say="① 관심변수가 모집단에서 집단별로 정규분포를 따른다. ② 두 집단의 분산이 같다(등분산). 표본 수는 이 두 가정을 검토할 수 있을 만큼 커야 한다."),
    dict(kind="가설", term="두 독립표본 t-검정의 가설", page="112쪽", key="모평균은 같다", formula="H₀: μ₁ = μ₂ / H₁: μ₁ ≠ μ₂",
         say="H₀: 두 집단의 모평균은 같다. H₁: 두 집단의 모평균은 같지 않다."),
    dict(kind="공식", term="결합표준편차", page="112쪽", key="pooled standard deviation", formula="s_pooled = √[((n₁ − 1)s₁² + (n₂ − 1)s₂²) / (n₁ + n₂ − 2)]",
         say="두 집단의 분산을 자유도(n − 1)로 가중해 평균한 뒤 제곱근을 씌운 값 (pooled standard deviation).",
         avoid=["합동 SD", "합동SD", "합동분산", "합동 분산", "합동표준편차", "합동 표준편차", "통합분산", "통합표준편차"]),
    dict(kind="공식", term="평균 차이의 표준오차", page="112쪽", key="SE\\(", formula="SE(x̄₁ − x̄₂) = s_pooled × √(1/n₁ + 1/n₂)",
         say="결합표준편차에 √(1/n₁ + 1/n₂)을 곱한 값. 두 집단의 표본 수가 달라도 계산된다."),
    dict(kind="공식", term="두 독립표본 t-검정의 검정통계량", page="112쪽", key="검정통계량 \\*t\\*", formula="t = (x̄₁ − x̄₂) / SE(x̄₁ − x̄₂)",
         say="두 표본평균의 차이에서 귀무가설의 차이 0을 빼고 표준오차로 나눈 값."),
    dict(kind="공식", term="두 독립표본 t-검정의 자유도", page="112쪽", key="n_1 \\+ n_2 - 2", formula="df = n₁ + n₂ − 2",
         say="등분산을 가정할 때 t 값은 자유도 n₁ + n₂ − 2인 t-분포를 따른다."),
    dict(kind="판정", term="큰 표본에서 t의 기각 기준", page="112쪽", key="1\\.96", formula="|t| > 1.96",
         say="두 집단의 표본 수가 모두 크면 t-분포가 정규분포에 가까워져, t의 절대값이 1.96보다 크면 유의수준 5%에서 귀무가설을 기각한다."),
    dict(kind="공식", term="모평균 차이의 95% 신뢰구간", page="112쪽", key="t_\\{0\\.025\\}", formula="(x̄₁ − x̄₂) ± t₀.₀₂₅ × SE(x̄₁ − x̄₂)",
         say="t₀.₀₂₅는 자유도 n₁ + n₂ − 2, 양쪽 꼬리확률 0.05의 백분위 값이다(등분산 가정)."),
    dict(kind="해석", term="신뢰구간과 임상적 의미", page="112쪽", key="clinically important difference",
         say="신뢰구간의 상한과 하한으로 차이가 임상적으로도 의미 있는지 본다. 한쪽 끝이 0에 가까우면 유의하더라도 실제 차이는 아주 작을 수 있다."),
    dict(kind="판정", term="신뢰구간으로 하는 판정", page="92쪽", key="95% 신뢰구간 밖",
         say="귀무가설의 값(평균 차이라면 0)이 95% 신뢰구간 밖에 있으면 귀무가설을 기각할 수 있고, 그때 P-value는 0.05보다 작다."),
    dict(kind="판정", term="P-value 판정 기준", page="90쪽", key="0\\.05와 같거나 크면", formula="P < 0.05",
         say="P-value가 0.05보다 작으면 귀무가설을 기각한다. 0.05와 같거나 크면 기각하지 않으며, 이것이 귀무가설이 사실이라는 뜻은 아니다."),
    # ── 가정이 깨지면 ──
    dict(kind="가정", term="t-검정의 강건성", page="112쪽", key="강건\\(robust",
         say="표본 수가 충분히 크면 정규분포를 따르지 않아도 상당히 강건하지만, 이분산에는 그다지 강건하지 않다."),
    dict(kind="개념", term="강건", page="105쪽 각주 87", key="크게 변하지 않는",
         say="필요한 가정이 어느 정도 만족되지 않아도 P-value나 검정력 같은 분석결과가 크게 변하지 않는 성질 (robust)."),
    dict(kind="검정", term="근사적 t-검정", page="112쪽 각주 94", key="approximate t-test", avoid=["Welch t검정", "Welch t-검정"], formula="t′ = (x̄₁ − x̄₂) / √(s₁²/n₁ + s₂²/n₂)",
         say="등분산이 만족되지 않을 때 결합표준편차 대신 집단별 표준편차를 각각 쓰는 수정된 t-검정 (approximate t-test).",
         warn="확정: 책은 분모의 s₁²과 s₂²을 서로 바꿔 인쇄했다. 바른 분모는 √(s₁²/n₁ + s₂²/n₂). 책 310쪽의 반올림 전 값으로 계산하면 바른 식이 1.9204로 책의 Unequal 행과 같고, 인쇄된 식은 1.9146이 된다."),
    dict(kind="공식", term="새터스웨이트 근사", page="112쪽 각주 94", key="자유도로는", formula="df = (s₁²/n₁ + s₂²/n₂)² / [(s₁²/n₁)²/(n₁ − 1) + (s₂²/n₂)²/(n₂ − 1)]",
         say="근사적 t-검정의 자유도를 구하는 공식 (Satterthwaite approximation). 두 분산과 표본 수로 계산하므로 보통 정수가 아니다.",
         warn="확정: 책의 영문 철자 Satterthewaite는 오식이고 Satterthwaite가 맞다. 식은 책 310쪽 자료로 계산해 94.9, 책의 Unequal 행과 같다."),
    dict(kind="대안", term="가정이 만족되지 않을 때의 대안", page="112~113쪽", key="순위합 검정과 같은 비모수적 검정",
         say="등분산이 아니면 근사적 t-검정을, 정규성이나 등분산성이 우려되면 자료를 변환하거나 윌콕슨의 순위합 검정 같은 비모수적 검정을 쓴다.",
         against=[(r"등분산이므로[^.\n]*이유가 없|분산이므로[^.\n]*이유가 없", "교재는 이분산일 때 자료 변환과 순위합 검정도 대안으로 든다")]),
    dict(kind="대안", term="로그 변환", page="38쪽", key="분산의 크기가 비슷", formula="Z = log Y",
         say="오른쪽으로 치우친 자료를 정규분포에 가깝게 하고, 값이 큰 집단의 분산이 더 클 때 분산을 비슷하게 한다. 0이나 음수에는 쓸 수 없다.",
         warn="확정: 책은 로그 척도의 평균 차이가 원래 척도의 평균의 비라고 하나, 역변환해서 얻는 것은 기하평균의 비다(로그의 평균을 지수로 되돌린 값이 기하평균, 22쪽)."),
    # ── 윌콕슨의 순위합 검정 ──
    dict(kind="검정", term="윌콕슨의 순위합 검정", page="113쪽", key="비모수적 방법",
         say="두 독립표본 t-검정에 대응되는 비모수적 방법 (Wilcoxon's rank sum test). 두 집단을 합쳐 순위를 매기고 집단별 순위의 합을 비교한다."),
    dict(kind="검정", term="맨-휘트니 U 검정", page="113쪽", key="Mann-Whitney", avoid=["Mann-Whitney 검정", "Mann-Whitney U 검정"],
         say="윌콕슨의 순위합 검정과 동등해 결과가 같은 검정 (Mann-Whitney U test)."),
    dict(kind="가설", term="윌콕슨의 순위합 검정의 가설", page="113쪽", key="동일한 분포", formula="H₀: 두 집단의 분포가 같다 / H₁: 같지 않다",
         say="H₀: 모집단에서 두 집단은 같은 분포를 가진다. H₁: 두 집단의 분포는 같지 않다. 교재는 단순하게 하려고 중앙값의 비교로도 적는다.",
         warn="확정: 분포의 비교로 쓴다. '중앙값이 같다'로 바꿔 말할 수 있는 것은 두 분포의 모양이 같을 때뿐이다(R wilcox.test 문서의 귀무가설도 위치 이동, 교재 표시의 Hart 2001 BMJ 323:391). 묻는 문제는 분포로 낸다."),
    dict(kind="공식", term="평균 순위", page="113쪽", key="평균 순위",
         say="크기가 같은 값들에는, 같지 않았다면 받았을 순위들의 평균을 준다."),
    dict(kind="공식", term="순위합 T", page="113쪽", key="표본 수가 작은 집단에 해당하는", formula="T = 표본 수가 작은 집단의 순위합",
         say="두 집단을 섞어 순위를 매긴 뒤, 표본 수가 작은 집단(n_S)의 순위를 더한 값."),
    dict(kind="판정", term="순위합 T를 그대로 쓰는 기준", page="113쪽", key="15 이하",
         rule=(r"표본 수가 (?:모두 |각각 )?(\d+) 이하", "15"), formula="n_S ≤ 15, n_L ≤ 15",
         say="두 집단의 표본 수가 모두 15 이하이면 T가 검정통계량이고, 한 집단이라도 15보다 크면 z를 계산한다.",
         warn="확정: 책의 괄호 속 식 n₁ < 15, n₂ < 15는 오식이다. 같은 쪽 본문이 '15 이하', '15보다 크면'이고 부록 표 A9도 15까지 있다(303쪽)."),
    dict(kind="공식", term="순위합 검정의 z", page="113쪽", key="sigma_T", formula="z = (T − μ_T)/σ_T, μ_T = n_S(n_S + n_L + 1)/2, σ_T = √(n_L μ_T/6)",
         say="한 집단이라도 표본 수가 15보다 크면 쓰는 검정통계량. 근사적으로 정규분포를 따르고, 동일 순위가 너무 많으면 보정이 필요하다."),
    dict(kind="판정", term="유의 범위", page="113쪽", key="critical range",
         say="T가 부록 표 A9의 유의 범위 양 끝 값과 같거나 범위를 벗어나면 귀무가설을 기각한다 (critical range)."),
    dict(kind="판정", term="표 A9의 유의 범위 예", page="303쪽", key="65–115", formula="n_S = 9, n_L = 10: 양측 5% 65–115, 양측 1% 58–122",
         say="양쪽 끝의 합은 n_S(n_S + n_L + 1)이다.",
         warn="확정: 표 A9(b)의 n_S = 4, n_L = 8 칸 11–48은 오식이고 11–41이 맞다(합이 52여야 함). 예로 든 9와 10의 칸은 R의 qwilcox로 아래 끝 65와 58을 확인했다."),
    dict(kind="개념", term="비모수적 검정", page="91쪽", key="자료의 순위",
         say="자료 값 대신 순위를 쓰고, 자료가 따르는 확률분포의 형태를 가정하지 않는 검정 (nonparametric test). 분포-무관 방법, 순위-기반 방법이라고도 한다."),
    dict(kind="개념", term="비모수적 검정의 장단점", page="92쪽", key="검정력\\(power",
         say="표본 수가 작을 때나 범주형 척도로 잰 자료에도 효과적이다. 모수적 검정의 가정이 모두 충족되면 그 검정보다 검정력이 낮고, 관심 있는 효과의 추정값은 주지 않는다."),
    dict(kind="보고", term="중앙값과 사분위범위", page="115쪽", key="중앙값\\(사분위범위\\)",
         say="순위합 검정을 한 예제의 요약값. 치우친 자료에서는 평균보다 중앙값이 적절하고(20쪽), 사분위범위는 제1사분위수와 제3사분위수의 차이다(24쪽)."),
    # ── 가정 검토 ──
    dict(kind="가정", term="정규성을 그림으로 보기", page="201쪽", key="정규그림",
         say="점 그림, 히스토그램, 줄기와 잎 그림, 상자와 수염 그림이 종 모양이고 좌우대칭인지 보거나, 정규그림의 점들이 직선을 이루는지 본다. 주관적인 방법이며 표본 수가 작으면 정규그림이 더 효과적이다(202쪽)."),
    dict(kind="가정", term="정규성 검정", page="202쪽", key="샤피로-윌크 검정", avoid=["Shapiro-Wilk 검정"],
         say="콜모고로프-스미르노프 검정, 샤피로-윌크 검정(Shapiro-Wilk test), 앤더슨-달링 검정. 그림보다 객관적인 방법이다."),
    dict(kind="개념", term="등분산과 이분산", page="202쪽", key="homoscedasticity",
         say="집단들의 분산이 같으면 등분산(등분산성), 같지 않으면 이분산(이분산성)이라 한다."),
    dict(kind="가정", term="르빈 검정", page="118쪽", key="르빈 검정", avoid=["레빈 검정", "레벤 검정", "Levene 검정"],
         say="집단들의 분산이 비슷한지 보는 검정 (Levene test). 정규성 가정에 크게 영향을 받지 않는다(203쪽).",
         warn="확정: 202쪽 끝의 설명이 스캔에서 잘려 이름이 안 보이지만, 118쪽이 35장을 가리키며 르빈 검정을 들고, 203쪽 첫 줄의 장점은 르빈 검정의 성질이다(NIST: 바틀렛 검정보다 비정규성에 덜 민감)."),
    dict(kind="가정", term="바틀렛 검정", page="203쪽", key="바틀렛 검정",
         say="세 집단 이상의 분산을 비교하는 검정 (Bartlett test). 정규성 가정이 위반되면 강건하지 않다."),
    dict(kind="검정", term="F-검정", page="203쪽", key="분산-비 검정", formula="F = s₁²/s₂² (큰 분산이 분자), 자유도 (n₁ − 1, n₂ − 1)",
         say="집단별 자료가 정규분포에 가까울 때 두 집단의 분산을 비교하는 분산-비 검정 (variance-ratio test). 정규성이 깨지면 강건하지 않다."),
    dict(kind="가설", term="F-검정의 가설", page="203쪽", key="모분산은 같다", formula="H₀: σ₁² = σ₂² / H₁: σ₁² ≠ σ₂²",
         say="H₀: 두 집단의 모분산은 같다. 기각되지 않으면 등분산을 가정한 t-검정을 쓴다(205쪽, 310쪽). 큰 분산을 분자에 두어 F ≥ 1이며 양측검정이다."),
    dict(kind="개념", term="민감도 분석", page="204쪽", key="민감도 분석",
         say="분석 방법을 조금 바꿔도 결론이 유지되는지 보는 분석. 예: 독립표본 t-검정을 한 뒤 맨-휘트니 U 검정도 해 본다."),
    dict(kind="보고", term="검정 결과의 제시", page="217쪽", key="검정통계량 값과 해당 분포",
         say="검정 이름과 단측·양측, 가정의 타당성, 검정통계량과 자유도, 정확한 P-value, 효과 추정값(평균 차이)과 신뢰구간을 적는다."),
    # ── 교재 예제 (숫자를 확인할 때만 쓴다) ──
    dict(kind="예제", term="교재 예제 FEV1", page="114쪽", key="1\\.9145",
         say="처리군 50명과 위약군 48명의 1초간 노력성 호기량(FEV1) 비교. t = 1.9145, 자유도 96, P = 0.0585로 기각하지 않는다.",
         warn="확정: 책의 0.2670과 1.9145는 310쪽의 반올림 전 값으로 계산한 것이며 R로 다시 계산해 같다. 114쪽에 적힌 반올림 값으로 손계산하면 0.2712, 1.83이 나온다."),
    dict(kind="예제", term="교재 예제 FEV1의 등분산 검토", page="205쪽", key="1\\.346",
         say="큰 분산을 분자에 둔 F-검정으로 등분산을 기각하지 못해 독립표본 t-검정을 썼다.",
         warn="확정: 205쪽의 F 1.346과 P 0.31은 반올림한 표준편차로, 310쪽의 1.35와 0.3012는 반올림 전 값으로 계산한 것이다. 둘 다 R로 다시 계산해 맞다."),
    dict(kind="예제", term="교재 예제 AHA 점수", page="115쪽", key="= 132",
         say="rTMS군 10명과 샴군 9명의 점수 차이 비교. 작은 집단의 순위합 T = 58, P = 0.007로 기각한다.",
         warn="확정: 순위합 132와 58, P 0.007은 R로 다시 계산해 같다. '주 자극'은 예비자극(priming)의 오역이라 이 말은 쓰지 않는다."),
]

# 기존 덱이 묻지만 교재에 없는 것. 대조에서 '교재에 없음'의 근거로 쓴다. R 동작은 R 4.6.2 에서 직접 확인했다.
OUTSIDE = [
    dict(term="Welch t검정", src=R_TTEST, near="근사적 t-검정",
         say="교재의 근사적 t-검정과 같은 검정의 다른 이름. 교재에는 Welch라는 이름이 없다."),
    dict(term="t.test 의 기본값", src=R_TTEST, near="근사적 t-검정",
         say="var.equal = FALSE가 기본이라 Welch 검정을 한다. var.equal = TRUE이면 결합표준편차를 쓰는 등분산 t-검정이다."),
    dict(term="wilcox.test", src=R_WILCOX, near="윌콕슨의 순위합 검정",
         say="대응이 아니면 윌콕슨의 순위합 검정(맨-휘트니 U 검정)을 한다."),
    dict(term="R의 W", src=R_WILCOX, near="순위합 T", formula="W = 첫째 집단의 순위합 − n₁(n₁ + 1)/2",
         say="R은 순위합에서 가능한 최솟값을 뺀 값을 W로 출력한다. 교재의 T와 숫자가 다르다."),
    dict(term="R의 양측 정확 P-value", src=R_WILCOX, near="윌콕슨의 순위합 검정", formula="min(2 × 한쪽 꼬리확률, 1)",
         say="작은 쪽 꼬리확률을 두 배 한다(R 4.6.2의 stats 내부 함수에서 확인). 같은 값이 있어 분포가 비대칭이면, 양쪽 꼬리를 따로 세어 더한 값과 조금 다를 수 있다."),
    dict(term="순위합 검정의 신뢰구간", src=R_WILCOX, near="윌콕슨의 순위합 검정",
         say="교재 113쪽은 두 중앙값의 차이에 대한 신뢰구간이라 하나, R이 추정하는 것은 두 집단에서 하나씩 뽑은 값의 차이의 중앙값이다."),
    dict(term="샤피로-윌크 검정의 귀무가설", src=R_SHAPIRO, near="정규성 검정",
         say="H₀은 '정규분포를 따른다'이므로 P < 0.05이면 정규성이 깨졌다고 본다. 교재는 검정 이름만 든다."),
    dict(term="르빈 검정의 성질", src=NIST_LEVENE, near="르빈 검정",
         say="H₀은 '집단들의 분산이 같다'이고, 바틀렛 검정보다 비정규성에 덜 민감하다."),
]

# 기존 덱의 이름 → 교재 이름 (정규식, 교재 이름, 쪽). M8 문제에 나오는 것만. 대조표의 '용어:'와 덱 고치기(e)가 쓴다.
# R 출력과 R 함수를 말하는 자리의 영어 이름은 그대로 둔다. 't검정'과 't-검정'은 표기 차이라 여기 넣지 않는다.
# 교재가 함께 쓰는 이름 (111쪽과 205쪽, 310쪽)
ALIAS = {"두 독립표본 t-검정": "독립표본 t-검정"}

TERMS = [
    (r"Welch t ?검정|Welch 검정|Welch t(?![가-힣a-z.])|Welch는", "근사적 t-검정(Welch)", "112쪽 각주 94"),
    (r"Mann-Whitney|Wilcoxon 순위합", "윌콕슨의 순위합 검정(맨-휘트니 U 검정)", "113쪽"),
    (r"합동 ?SD|합동분산", "결합표준편차", "112쪽"),
    (r"Shapiro-Wilk", "샤피로-윌크 검정", "202쪽"),
    (r"Levene", "르빈 검정", "118쪽"),
    (r"대응표본|대응 t", "짝진 t-검정", "106쪽"),
    (r"부호순위", "윌콕슨의 부호-순위 검정", "107쪽"),
    (r"Kruskal-Wallis", "크루스칼-왈리스 검정", "118쪽"),
    (r"log-rank", "로그-순위 검정", "275쪽"),
    (r"Fisher 정확검정", "피셔의 정확검정", "127쪽"),
    (r"Pearson", "피어슨 상관계수", "136쪽"),
    (r"IQR", "사분위범위", "24쪽"),
]

# ── 예제 (한 자료로 끝까지) ── 만든 자료다(예시 자료). 손계산 풀이는 M8_손계산.md, 답 없는 문제는 M8_문제.md, 실제 출력은 M8.Rout.
# 책마다 다르게 정의되는 값: 직접 쓰는 문제의 지문에 어느 정의인지 나와야 한다 (M8-i).
DEFINE = {"T": (r"교재|작은 집단", "T 는 어느 집단의 순위합인지 책마다 다름")}

LABELS = {"drug": "신약군", "placebo": "위약군", "ldlA": "A약", "ldlB": "B약", "gluA": "A약", "gluB": "B약", "recN": "새 마취제", "recO": "기존 마취제",
          "cmaxA": "제형 A", "cmaxB": "제형 B", "losA": "A병동", "losB": "B병동"}
# 기존 덱이 싣는 R 출력의 자료 (예시 자료). 시트의 {{자료}} 에는 나오지 않는다. 앞에서부터 첫째 군.
DECK_DATA = {
    "dm": {"group": ["A"] * 20 + ["B"] * 25, "glu": [124, 132, 112, 116, 147, 121, 155, 142, 132, 116, 125, 128, 113, 129, 114, 135, 134, 144, 125, 124, 114, 146, 115, 108, 127, 113, 105, 135, 112, 134, 117, 131, 120, 136, 109, 140, 115, 117, 126, 129, 120, 101, 129, 129, 112]},
    "htn": {"group": ["drug"] * 25 + ["placebo"] * 25, "sbp_change": [-22, 3, -26, -12, 6, -19, -18, -18, -16, -11, 2, -21, -23, -14, -24, -14, -19, -36, -10, -14, -2, -1, 5, -4, -2, -14, -15, 12, 3, -13, 0, -4, 1, 4, -2, -11, 1, -19, -21, -1, -5, -12, -7, 1, -5, -8, -3, 5, -9, -8]},
    "htn2": {"group": ["A"] * 9 + ["B"] * 9, "renin": [1.7, 11.1, 1.5, 0.4, 0.9, 1.2, 0.3, 0.7, 4.5, 2.3, 3.6, 3.5, 8.1, 2.6, 5.8, 4.8, 15.7, 2.4]},
}
DATA = {"drug": [15, 9, 22, 12, 18, 14], "placebo": [8, 12, 4, 10, 6]}     # 12주 뒤 수축기혈압 강하량 (mmHg)

# 수업 재료에서 직접 풀 자료 (예시 자료). 틀에서 {{자료 연습1}} 로 부른다.
LESSON_DATA = {
    "연습1": {"ldlA": [26, 29, 30, 32, 37, 38], "ldlB": [19, 25, 28, 32]},                                  # LDL 콜레스테롤 감소량 (mg/dL), 기각하지 않음
    "연습2": {"gluA": [11, 13, 14, 16, 16], "gluB": [7, 10, 10, 11, 12]},                                   # 공복혈당 감소량 (mg/dL), 완성 문제
    "연습3": {"recN": [15, 18, 20, 21, 22, 24], "recO": [22, 23, 24, 25, 26, 30]},                          # 마취에서 깨는 시간 (분), t 가 음수
    "연습4": {"cmaxA": [39, 43, 50, 51, 57], "cmaxB": [37, 38, 38, 39, 40, 40, 41, 42, 42, 43]},            # 최고 혈중농도 (ng/mL), 이분산
    "연습5": {"losA": [3, 5, 6, 9], "losB": [5, 8, 12, 14, 15, 60]},                                        # 입원일수, 치우침
}

# hand 가운데 손으로 구할 수 없는 값(P-value, 샤피로-윌크의 W)은 R 과 따로 scipy 1.18.1 로 구해 적었다.
RESULTS = {
    "요약": dict(hand={"m1": "15", "m2": "8", "v1": "20.8", "v2": "10", "s1": "4.56", "s2": "3.16", "diff": "7",
                     "med1": "14.5", "med2": "8", "q1a": "12.5", "q3a": "17.25", "q1b": "6", "q3b": "10"},
               extra={"m1": ("x̄₁", "mean(drug)"), "m2": ("x̄₂", "mean(placebo)"), "v1": ("s₁²", "var(drug)"), "v2": ("s₂²", "var(placebo)"),
                      "s1": ("s₁", "sd(drug)"), "s2": ("s₂", "sd(placebo)"), "diff": ("평균 차이", "mean(drug) - mean(placebo)"),
                      "med1": ("신약군 중앙값", "median(drug)"), "med2": ("위약군 중앙값", "median(placebo)"),
                      "q1a": ("신약군 제1사분위수", "quantile(drug, .25)"), "q3a": ("신약군 제3사분위수", "quantile(drug, .75)"),
                      "q1b": ("위약군 제1사분위수", "quantile(placebo, .25)"), "q3b": ("위약군 제3사분위수", "quantile(placebo, .75)")}),
    "정규성1": dict(r="shapiro.test(drug)", hand={"W": "0.987", "p": "0.980"}),
    "정규성2": dict(r="shapiro.test(placebo)", hand={"W": "0.987", "p": "0.967"}),
    "등분산": dict(r="var.test(drug, placebo)", side="two.sided", hand={"F": "2.08", "p": "0.498", "lo": "0.22", "hi": "15.37", "df1": "5", "df2": "4", "crit": "9.36"},
                extra={"df1": ("df₁", "x$parameter[1]"), "df2": ("df₂", "x$parameter[2]"), "crit": ("F₀.₀₂₅", "qf(.975, 5, 4)")}),
    "t검정": dict(r="t.test(drug, placebo, var.equal = TRUE)", side="two.sided", hand={"t": "2.890", "df": "9", "p": "0.018", "lo": "1.52", "hi": "12.48",
                "sp": "4", "se": "2.422", "crit": "2.262", "half": "5.48"},
               extra={"sp": ("s_pooled", "sqrt((5 * var(drug) + 4 * var(placebo)) / 9)"), "se": ("SE", "x$stderr"),
                      "crit": ("t₀.₀₂₅", "qt(.975, 9)"), "half": ("오차 폭", "qt(.975, 9) * x$stderr")}),
    "근사적t": dict(r="t.test(drug, placebo)", side="two.sided", hand={"t": "2.994", "df": "8.78", "p": "0.016", "lo": "1.69", "hi": "12.31", "se": "2.338"},
                 extra={"se": ("SE", "x$stderr"), "tt": ("t′", "x$statistic")}),
    "순위합": dict(r="wilcox.test(placebo, drug)", side="two.sided", hand={"W": "2.5", "p": "0.022", "T": "17.5", "TL": "48.5", "rlo": "18", "rhi": "42"},
                extra={"T": ("T", "sum(rank(c(placebo, drug))[1:5])"), "TL": ("신약군 순위합", "sum(rank(c(placebo, drug))[6:11])"),
                       "rlo": ("유의 범위 아래 끝", "qwilcox(.025, 5, 6) - 1 + 15"), "rhi": ("유의 범위 위 끝", "60 - (qwilcox(.025, 5, 6) - 1 + 15)")}),
    # 기존 덱의 출력. 손계산 값은 scipy 1.18.1 로 따로 구했다.
    "덱_혈당": dict(r="t.test(glu ~ group, data = dm)", side="two.sided", hand={"t": "1.9149", "df": "40.402", "p": "0.0626", "lo": "-0.3747", "hi": "13.9747"}),
    "덱_혈압": dict(r="t.test(sbp_change ~ group, data = htn)", side="two.sided", hand={"t": "-2.6734", "df": "43.956", "p": "0.0105", "lo": "-12.6279", "hi": "-1.7721"}),
    "덱_레닌": dict(r="wilcox.test(renin ~ group, data = htn2)", side="two.sided", hand={"W": "13", "p": "0.01419"}),
    # 보충 덱(b_M8_1, b_M8_2)에만 나오는 작은 계산 (예시 숫자). 손으로 따로 구한 값을 R 식과 맞춘다.
    "큰표본": dict(hand={"t": "1.875", "crit": "1.97"}, extra={"t": ("t", "3 / 1.6"), "crit": ("t₀.₀₂₅", "qt(.975, 198)")}),
    "임상": dict(hand={"lo": "0.2", "hi": "9.8", "p": "0.039"},
               extra={"lo": ("하한", "5 - qt(.975, 118) * 2.4"), "hi": ("상한", "5 + qt(.975, 118) * 2.4"), "p": ("p", "2 * pt(-5 / 2.4, 118)")}),
    "분산비": dict(hand={"F": "2.5", "df1": "8", "df2": "11", "crit": "3.66"},
                extra={"F": ("F", "45 / 18"), "df1": ("df₁", "9 - 1"), "df2": ("df₂", "12 - 1"), "crit": ("F₀.₀₂₅", "qf(.975, 8, 11)")}),
    "동순위": dict(hand={"r": "3"}, extra={"r": ("평균 순위", "rank(c(2, 5, 5, 5, 9))[2]")}),
    "순위합z": dict(hand={"mu": "155", "sd": "22.73", "z": "-2.20"},
                 extra={"mu": ("μ_T", "10 * (10 + 20 + 1) / 2"), "sd": ("σ_T", "sqrt(20 * 155 / 6)"), "z": ("z", "(105 - 155) / sqrt(20 * 155 / 6)")}),
    "유의범위": dict(hand={"rlo": "65", "rhi": "115"},
                 extra={"rlo": ("유의 범위 아래 끝", "qwilcox(.025, 9, 10) - 1 + 45"), "rhi": ("유의 범위 위 끝", "180 - (qwilcox(.025, 9, 10) - 1 + 45)")}),
    # 수업 재료의 연습 자료. p, 신뢰구간, 기준값은 scipy 로 따로 구했다.
    "연습1_요약": dict(hand={"m1": "32", "m2": "26", "v1": "22", "v2": "30", "diff": "6"},
               extra={"m1": ("x̄₁", "mean(ldlA)"), "m2": ("x̄₂", "mean(ldlB)"), "v1": ("s₁²", "var(ldlA)"), "v2": ("s₂²", "var(ldlB)"), "diff": ("평균 차이", "mean(ldlA) - mean(ldlB)")}),
    "연습1_정규": dict(hand={"a": "0.614", "b": "0.951"}, extra={"a": ("A약", "shapiro.test(ldlA)$p.value"), "b": ("B약", "shapiro.test(ldlB)$p.value")}),
    "연습1_등분산": dict(r="var.test(ldlB, ldlA)", side="two.sided", hand={"F": "1.36", "p": "0.709", "lo": "0.18", "hi": "20.30", "df1": "3", "df2": "5", "crit": "7.76"},
               extra={"df1": ("df₁", "x$parameter[1]"), "df2": ("df₂", "x$parameter[2]"), "crit": ("F₀.₀₂₅", "qf(.975, 3, 5)")}),
    "연습1": dict(r="t.test(ldlA, ldlB, var.equal = TRUE)", side="two.sided", hand={"t": "1.859", "df": "8", "p": "0.100", "lo": "-1.44", "hi": "13.44", "sp": "5", "se": "3.227", "crit": "2.306", "half": "7.44"},
               extra={"sp": ("s_pooled", "sqrt((5 * var(ldlA) + 3 * var(ldlB)) / 8)"), "se": ("SE", "x$stderr"), "crit": ("t₀.₀₂₅", "qt(.975, x$parameter)"), "half": ("오차 폭", "qt(.975, x$parameter) * x$stderr")}),
    "연습2_요약": dict(hand={"m1": "14", "m2": "10", "v1": "4.5", "v2": "3.5", "diff": "4"},
               extra={"m1": ("x̄₁", "mean(gluA)"), "m2": ("x̄₂", "mean(gluB)"), "v1": ("s₁²", "var(gluA)"), "v2": ("s₂²", "var(gluB)"), "diff": ("평균 차이", "mean(gluA) - mean(gluB)")}),
    "연습2_등분산": dict(r="var.test(gluA, gluB)", side="two.sided", hand={"F": "1.29", "p": "0.813", "lo": "0.13", "hi": "12.35", "df1": "4", "df2": "4", "crit": "9.60"},
               extra={"df1": ("df₁", "x$parameter[1]"), "df2": ("df₂", "x$parameter[2]"), "crit": ("F₀.₀₂₅", "qf(.975, 4, 4)")}),
    "연습2": dict(r="t.test(gluA, gluB, var.equal = TRUE)", side="two.sided", hand={"t": "3.162", "df": "8", "p": "0.013", "lo": "1.08", "hi": "6.92", "sp": "2", "se": "1.265", "crit": "2.306", "half": "2.92"},
               extra={"sp": ("s_pooled", "sqrt((4 * var(gluA) + 4 * var(gluB)) / 8)"), "se": ("SE", "x$stderr"), "crit": ("t₀.₀₂₅", "qt(.975, x$parameter)"), "half": ("오차 폭", "qt(.975, x$parameter) * x$stderr")}),
    "연습3_요약": dict(hand={"m1": "20", "m2": "25", "v1": "10", "v2": "8", "diff": "-5"},
               extra={"m1": ("x̄₁", "mean(recN)"), "m2": ("x̄₂", "mean(recO)"), "v1": ("s₁²", "var(recN)"), "v2": ("s₂²", "var(recO)"), "diff": ("평균 차이", "mean(recN) - mean(recO)")}),
    "연습3_정규": dict(hand={"a": "0.949", "b": "0.523"}, extra={"a": ("새 마취제", "shapiro.test(recN)$p.value"), "b": ("기존 마취제", "shapiro.test(recO)$p.value")}),
    "연습3_등분산": dict(r="var.test(recN, recO)", side="two.sided", hand={"F": "1.25", "p": "0.813", "lo": "0.17", "hi": "8.93", "df1": "5", "df2": "5", "crit": "7.15"},
               extra={"df1": ("df₁", "x$parameter[1]"), "df2": ("df₂", "x$parameter[2]"), "crit": ("F₀.₀₂₅", "qf(.975, 5, 5)")}),
    "연습3": dict(r="t.test(recN, recO, var.equal = TRUE)", side="two.sided", hand={"t": "-2.887", "df": "10", "p": "0.016", "lo": "-8.86", "hi": "-1.14", "sp": "3", "se": "1.732", "crit": "2.228", "half": "3.86"},
               extra={"sp": ("s_pooled", "sqrt((5 * var(recN) + 5 * var(recO)) / 10)"), "se": ("SE", "x$stderr"), "crit": ("t₀.₀₂₅", "qt(.975, x$parameter)"), "half": ("오차 폭", "qt(.975, x$parameter) * x$stderr")}),
    "연습4_요약": dict(hand={"m1": "48", "m2": "40", "v1": "50", "v2": "4", "diff": "8"},
               extra={"m1": ("x̄₁", "mean(cmaxA)"), "m2": ("x̄₂", "mean(cmaxB)"), "v1": ("s₁²", "var(cmaxA)"), "v2": ("s₂²", "var(cmaxB)"), "diff": ("평균 차이", "mean(cmaxA) - mean(cmaxB)")}),
    "연습4_정규": dict(hand={"a": "0.844", "b": "0.719"}, extra={"a": ("제형 A", "shapiro.test(cmaxA)$p.value"), "b": ("제형 B", "shapiro.test(cmaxB)$p.value")}),
    "연습4_등분산": dict(r="var.test(cmaxA, cmaxB)", side="two.sided", hand={"F": "12.5", "p": "0.002", "lo": "2.65", "hi": "111.31", "df1": "4", "df2": "9", "crit": "4.72"},
               extra={"df1": ("df₁", "x$parameter[1]"), "df2": ("df₂", "x$parameter[2]"), "crit": ("F₀.₀₂₅", "qf(.975, 4, 9)")}),
    "연습4": dict(r="t.test(cmaxA, cmaxB)", side="two.sided", hand={"t": "2.481", "df": "4.32", "p": "0.064", "lo": "-0.70", "hi": "16.70", "se": "3.225", "crit": "2.696", "half": "8.70"},
               extra={"se": ("SE", "x$stderr"), "crit": ("t₀.₀₂₅", "qt(.975, x$parameter)"), "half": ("오차 폭", "qt(.975, x$parameter) * x$stderr"), "tt": ("t′", "x$statistic")}),
    "연습4_묶음": dict(r="t.test(cmaxA, cmaxB, var.equal = TRUE)", side="two.sided", hand={"t": "3.428", "df": "13", "p": "0.004", "lo": "2.96", "hi": "13.04", "sp": "4.26", "se": "2.334", "crit": "2.160", "half": "5.04"},
               extra={"sp": ("s_pooled", "sqrt((4 * var(cmaxA) + 9 * var(cmaxB)) / 13)"), "se": ("SE", "x$stderr"), "crit": ("t₀.₀₂₅", "qt(.975, x$parameter)"), "half": ("오차 폭", "qt(.975, x$parameter) * x$stderr")}),
    "연습5_정규": dict(hand={"a": "0.911", "b": "0.003"}, extra={"a": ("A병동", "shapiro.test(losA)$p.value"), "b": ("B병동", "shapiro.test(losB)$p.value")}),
    "연습5": dict(r="wilcox.test(losA, losB)", side="two.sided", hand={"W": "3.5", "p": "0.076", "T": "13.5", "TL": "41.5", "rlo": "12", "rhi": "32", "med1": "5.5", "med2": "13"},
               extra={"T": ("T", "sum(rank(c(losA, losB))[1:4])"), "TL": ("B병동 순위합", "sum(rank(c(losA, losB))[5:10])"),
                      "rlo": ("유의 범위 아래 끝", "qwilcox(.025, 4, 6) - 1 + 10"), "rhi": ("유의 범위 위 끝", "44 - (qwilcox(.025, 4, 6) - 1 + 10)"),
                      "med1": ("A병동 중앙값", "median(losA)"), "med2": ("B병동 중앙값", "median(losB)")}),
    "연습z": dict(hand={"mu": "186", "sd": "23.62", "z": "2.07"},
                extra={"mu": ("μ_T", "12 * (12 + 18 + 1) / 2"), "sd": ("σ_T", "sqrt(18 * 186 / 6)"), "z": ("z", "(235 - 186) / sqrt(18 * 186 / 6)")}),
}
