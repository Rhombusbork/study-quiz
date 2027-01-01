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
# 6. 덱에 싣는 출력 (예시 자료)
dm <- data.frame(group = rep(c("A", "B"), c(20, 25)),
  glu = c(124, 132, 112, 116, 147, 121, 155, 142, 132, 116, 125, 128, 113, 129, 114, 135, 134, 144, 125, 124,
          114, 146, 115, 108, 127, 113, 105, 135, 112, 134, 117, 131, 120, 136, 109, 140, 115, 117, 126, 129, 120, 101, 129, 129, 112))
t.test(glu ~ group, data = dm)
htn <- data.frame(group = rep(c("drug", "placebo"), each = 25),
  sbp_change = c(-22, 3, -26, -12, 6, -19, -18, -18, -16, -11, 2, -21, -23, -14, -24, -14, -19, -36, -10, -14, -2, -1, 5, -4, -2,
                 -14, -15, 12, 3, -13, 0, -4, 1, 4, -2, -11, 1, -19, -21, -1, -5, -12, -7, 1, -5, -8, -3, 5, -9, -8))
t.test(sbp_change ~ group, data = htn)
htn2 <- data.frame(group = rep(c("A", "B"), each = 9),
  renin = c(1.7, 11.1, 1.5, 0.4, 0.9, 1.2, 0.3, 0.7, 4.5, 2.3, 3.6, 3.5, 8.1, 2.6, 5.8, 4.8, 15.7, 2.4))
wilcox.test(renin ~ group, data = htn2)
