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
# 10. 수업 재료: 명령을 바꾸어 보기
set.seed(1)
sort(sample(1:20, 4))
set.seed(2)
idA2 <- sort(sample(1:20, 8))
idA2
mean(pefAll[idA2])
mean(inhAll[idA] == "아니오")
mean(theo[!theoLow])
# 11. 수업 재료의 연습 자료: 당뇨병 환자 15명을 모집단 전체로 본다
gluAll <- c(120, 170, 130, 140, 180, 125, 135, 160, 145, 190, 130, 150, 175, 125, 175)
takeAll <- c("예", "아니오", "예", "예", "아니오", "예", "예", "아니오", "예", "아니오", "예", "예", "아니오", "예", "아니오")
set.seed(4)
idP <- sort(sample(1:15, 6))
idQ <- sort(sample(1:15, 6))
idP
idQ
sense <- factor(c("약함", "없음", "심함", "약함", "약함", "심함"), levels = c("없음", "약함", "심함"), ordered = TRUE)
table(sense)
100 * prop.table(table(sense))
mean(gluAll[idP])
mean(takeAll[idP] == "예")
c(mean(gluAll), mean(gluAll[idP]), mean(gluAll[idQ]))
# 기존 덱이 싣는 출력 (예시 자료): 당뇨 환자 200명의 당화혈색소
dm200 <- data.frame(hba1c = rep(
  c(5.6, 5.8, 5.9, 6.0, 6.1, 6.2, 6.3, 6.4, 6.5, 6.6, 6.7, 6.8, 6.9, 7.0, 7.1, 7.2, 7.3, 7.4, 7.5, 7.6, 7.7, 7.8, 7.9, 8.0, 8.2, 8.3, 8.5, 8.7, 8.9, 9.1, 9.4, 9.8, 10.2, 10.7, 11.4, 12.3),
  c(1, 1, 2, 3, 3, 5, 6, 7, 9, 10, 11, 10, 11, 10, 10, 11, 9, 9, 7, 5, 4, 4, 5, 6, 5, 5, 5, 5, 4, 4, 4, 3, 2, 2, 1, 1)))
nrow(dm200)
summary(dm200$hba1c)
