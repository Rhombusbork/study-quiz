options(echo = TRUE)
# 예시 자료: 교차설계, 환자 9명의 HDL 콜레스테롤 (mg/dL)
placebo <- c(39, 51, 44, 59, 34, 30, 46, 47, 37)
drug <- c(43, 58, 42, 62, 48, 27, 57, 55, 49)
d <- drug - placebo
d
# 1. 요약
c(mean(placebo), var(placebo), sd(placebo))
c(mean(drug), var(drug), sd(drug))
c(mean(d), var(d), sd(d))
quantile(d)
c(median(placebo), median(drug))
# 2. 정규성
shapiro.test(placebo)
shapiro.test(d)
# 3. 단일표본 t-검정: 위약 기간의 평균이 40인가
t.test(placebo, mu = 40)
# 4. 짝진 t-검정
t.test(drug, placebo, paired = TRUE)
t.test(d, mu = 0)
# 5. 짝을 무시하고 두 독립표본 t-검정을 하면 (잘못된 분석)
t.test(drug, placebo, var.equal = TRUE)
# 6. 부호 검정
table(sign(d))
binom.test(2, 9)
sort(d)
# 7. 윌콕슨의 부호-순위 검정
rank(abs(d))
c(sum(rank(abs(d))[d > 0]), sum(rank(abs(d))[d < 0]))
wilcox.test(drug, placebo, paired = TRUE)
