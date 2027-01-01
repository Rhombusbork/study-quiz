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
# 기존 덱이 싣는 출력 (예시 자료)
glu36 <- list(before = c(130.8, 131.3, 164.1, 149.4, 171.8, 155.7, 176.4, 142.9, 159.2, 146.9, 138.7, 154.6, 129.4, 145.6, 164.5, 153.0, 144.6, 191.4, 153.0, 141.4, 154.9, 142.6, 145.1, 145.7, 188.5, 152.4, 155.2, 164.1, 188.3, 148.0, 140.8, 145.4, 164.0, 193.1, 134.9, 163.9),
  after = c(136.8, 140.0, 155.2, 134.4, 152.2, 148.0, 158.1, 119.9, 152.6, 141.5, 136.6, 137.7, 121.2, 136.1, 140.6, 152.7, 140.9, 207.8, 148.2, 130.7, 162.2, 138.2, 148.3, 134.1, 183.1, 154.4, 154.8, 156.6, 169.0, 145.1, 133.6, 144.9, 158.0, 197.1, 125.9, 159.1))
wt18 <- list(before = c(77.1, 75.0, 79.9, 77.7, 78.0, 93.7, 79.8, 70.1, 86.8, 80.8, 78.2, 87.4, 83.0, 92.3, 97.4, 68.8, 73.3, 85.0),
  after = c(76.7, 74.1, 80.2, 76.5, 77.4, 92.2, 80.3, 69.3, 85.7, 71.2, 78.0, 85.6, 75.6, 91.6, 98.0, 67.5, 68.2, 84.0))
sbp15 <- list(before = c(149, 151, 158, 156, 157, 150, 166, 168, 154, 150, 161, 158, 145, 150, 163),
  after = c(134, 143, 152, 149, 152, 146, 146, 157, 141, 146, 172, 154, 144, 127, 171))
sbp15b <- list(before = c(156, 168, 166, 163, 162, 164, 162, 147, 148, 173, 151, 156, 156, 163, 162),
  after = c(153, 163, 168, 159, 124, 158, 161, 140, 117, 177, 143, 154, 147, 139, 152))
with(glu36, t.test(after, before, paired = TRUE))
with(glu36, t.test(after - before, mu = 0))
with(wt18, shapiro.test(after - before))
with(wt18, wilcox.test(after, before, paired = TRUE))
with(sbp15, shapiro.test(after - before))
with(sbp15, t.test(after, before, paired = TRUE))
with(sbp15b, shapiro.test(after - before))
with(sbp15b, wilcox.test(after, before, paired = TRUE))
# paired = TRUE 를 빼면
t.test(drug, placebo)
# 수업 재료의 연습 자료 (예시 자료)
dbpA <- c(82, 99, 91, 85, 78, 79, 90, 84)
dbpB <- c(84, 98, 87, 75, 73, 80, 89, 78)
feE <- c(86, 123, 95, 124, 122)
feF <- c(76, 110, 92, 105, 107)
iopA <- c(33, 12, 26, 23, 20, 19, 8, 21, 29, 29)
iopB <- c(30, 19, 24, 26, 25, 23, 14, 30, 28, 31)
tab <- c(49, 50, 48, 48, 46, 47, 51, 45)
tgPost <- c(297, 108, 293, 170, 257, 213, 191, 147, 214, 207, 221)
tgPre <- c(316, 176, 284, 185, 261, 199, 204, 157, 214, 204, 224)
shapiro.test(dbpA - dbpB)
t.test(dbpA, dbpB, paired = TRUE)
t.test(feE, feF, paired = TRUE)
shapiro.test(iopA - iopB)
t.test(iopA, iopB, paired = TRUE)
t.test(iopA, iopB, var.equal = TRUE)
shapiro.test(tab)
t.test(tab, mu = 50)
d5 <- tgPost - tgPre
shapiro.test(tgPost - tgPre)
binom.test(3, 10)
wilcox.test(d5[d5 != 0])
