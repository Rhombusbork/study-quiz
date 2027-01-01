options(echo = TRUE)
# 예시 자료: 12주 뒤 수축기혈압 강하량 (mmHg)
drug <- c(15, 9, 22, 12, 18, 14)
placebo <- c(8, 12, 4, 10, 6)
# 1. 요약
c(mean(drug), var(drug), sd(drug))
c(mean(placebo), var(placebo), sd(placebo))
quantile(drug)
quantile(placebo)
# 2. 가정 검토
shapiro.test(drug)
shapiro.test(placebo)
var.test(drug, placebo)
# 3. 등분산을 가정한 두 독립표본 t-검정
t.test(drug, placebo, var.equal = TRUE)
# 4. 등분산을 가정하지 않는 근사적 t-검정 (R의 기본값)
t.test(drug, placebo)
# 5. 윌콕슨의 순위합 검정
rank(c(placebo, drug))
sum(rank(c(placebo, drug))[1:5])
wilcox.test(placebo, drug)
