options(echo = TRUE)
# 예시 자료: 어느 병원에 등록된 천식 환자 20명. 연습에서는 이 20명을 모집단 전체로 본다.
# 등록 번호 1~20 순서: 최대호기유속(L/min), 지난 1년 응급실 방문 횟수, 흡입기를 올바르게 쓰는지
pefAll <- c(320, 430, 250, 390, 230, 360, 260, 240, 400, 370, 410, 440, 350, 300, 220, 420, 300, 380, 380, 350)
erAll <- c(3, 0, 4, 1, 5, 1, 4, 4, 1, 0, 0, 0, 2, 3, 6, 0, 3, 1, 1, 2)
inhAll <- c("예", "예", "아니오", "예", "아니오", "예", "아니오", "예", "예", "예", "예", "예", "아니오", "아니오", "아니오", "예", "아니오", "아니오", "예", "예")
# 1. 무작위추출: 번호 20개에서 8개씩 두 번
set.seed(1)
idA <- sort(sample(1:20, 8))
idB <- sort(sample(1:20, 8))
idA
idB
# 2. 표본 1의 자료 (번호 순서)
blood <- c("A", "O", "B", "A", "AB", "A", "O", "A")
sev <- factor(c("중등증", "경증", "경증", "중증", "경증", "중등증", "중등증", "중등증"),
  levels = c("경증", "중등증", "중증"), ordered = TRUE)
age <- c(49, 42, 48, 69, 33, 58, 62, 47)
theo <- c(8.4, 6.1, 2.0, 12.5, 7.2, 9.3, 10.5, 2.0)
theoLow <- c(FALSE, FALSE, TRUE, FALSE, FALSE, FALSE, FALSE, TRUE)
month <- c(6, 12, 12, 3, 12, 6, 9, 12)
event <- c(1, 0, 0, 1, 0, 0, 1, 0)
# 3. 범주형 자료의 요약
table(blood)
100 * prop.table(table(blood))
table(sev)
100 * prop.table(table(sev))
# 4. 수치형 자료의 평균
mean(erAll[idA])
mean(pefAll[idA])
# 5. 비율, 백분율, 비, 율
sum(inhAll[idA] == "예")
mean(inhAll[idA] == "예")
sum(inhAll[idA] == "예") / sum(inhAll[idA] == "아니오")
c(sum(event), sum(month))
sum(event) / sum(month)
12 * sum(event) / sum(month)
# 6. 정량 하한보다 낮은 값: 평균이 놓이는 범위
mean(ifelse(theoLow, 0, theo))
mean(theo)
# 7. 연령을 연령대로 바꾸면
band <- 10 * floor(age / 10)
table(band)
mean(age)
mean(band + 5)
# 8. 모수와 통계량
c(mean(pefAll), mean(pefAll[idA]), mean(pefAll[idB]))
c(mean(inhAll == "예"), mean(inhAll[idA] == "예"), mean(inhAll[idB] == "예"))
# 9. 응급실에 3회 이상 온 환자만 조사하면
idC <- which(erAll >= 3)
idC
pefAll[idC]
c(mean(pefAll[idC[1:4]]), mean(pefAll[idC]))
