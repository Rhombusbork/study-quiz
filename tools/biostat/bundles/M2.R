options(echo = TRUE)
# 예시 자료: 고혈압 환자 12명에게 8주 동안 위약이나 신약을 주고 혈압을 세 번 쟀다. 결측은 999로 입력했다.
# sex 1 = 남성, 2 = 여성 · drug 1 = 위약, 2 = 신약 · dizzy, cough, edema 1 = 예, 0 = 아니오
setwd(tempdir())
writeLines("id,sex,drug,age,height,weight,date,dizzy,cough,edema,sbp1,sbp2,sbp3
1,2,1,58,158,62.4,2026-02-02,1,0,0,148,140,138
2,1,2,47,172,75,2026-02-02,0,1,0,152,136,130
3,1,1,58,168,70,2026-02-03,0,0,1,144,138,999
4,2,2,52,155,54,2026-02-30,1,0,0,150,134,128
5,2,2,999,160,58,2026-02-09,0,0,0,146,130,126
6,3,1,66,175,80,2026-02-10,1,0,0,150,146,144
7,2,2,49,162,11.5,2026-02-12,0,0,0,142,118,999
8,1,1,66,190,52,2026-02-13,0,1,0,152,144,142
9,1,2,55,170,160,2026-02-19,1,0,0,150,132,126
10,2,1,60,157,60,2026-02-20,1,0,1,220,212,999
11,1,1,44,178,78,2026-02-23,0,0,0,148,1380,136
12,2,2,50,164,64,2026-02-24,0,1,0,146,128,118", "bp.csv")
# 1. 그대로 읽기
bp0 <- read.csv("bp.csv")
str(bp0)
mean(bp0$age)
mean(bp0$sbp3)
# 2. 999를 결측으로 읽기
bp <- read.csv("bp.csv", na.strings = "999")
sum(is.na(bp$age))
sum(is.na(bp$sbp3))
mean(bp$sbp3)
mean(bp$sbp3, na.rm = TRUE)
# 3. 오류 찾기: 나올 수 없는 값, 미리 정한 범위를 벗어난 값
table(bp$sex)
bp$id[bp$weight < 30 | bp$weight > 150]
bp$id[bp$sbp2 < 70 | bp$sbp2 > 250]
# 4. 기록지로 확인한 대로 고치기
bp$sex[bp$id == 6] <- 1
bp$sbp2[bp$id == 11] <- 138
bp$date[bp$id == 4] <- "2026-02-03"
bp$weight[bp$id == 9] <- round(160 * 0.4536, 1)
bp$weight[bp$id == 7] <- NA
bp$weight[9]
c(mean(bp0$weight), mean(bp$weight, na.rm = TRUE))
mean(bp$age, na.rm = TRUE)
mean(bp$dizzy)
colSums(is.na(bp))
# 5. 숫자 코드를 범주로
mean(bp$drug)
bp$sex <- factor(bp$sex, labels = c("남성", "여성"))
bp$drug <- factor(bp$drug, labels = c("위약", "신약"))
table(bp$drug)
levels(bp$drug)
str(bp)
dose <- factor(c(10, 5, 10, 20))
as.numeric(dose)
as.numeric(as.character(dose))
# 6. 행과 열 고르기
bp[10, ]
bp[bp$drug == "신약", "sbp1"]
mean(bp[bp$drug == "신약", "sbp1"])
nrow(subset(bp, sbp3 >= 140))
nrow(bp[bp$sbp3 >= 140, ])
sum(bp$sbp3 == NA)
# 7. 결측 대체
locf <- ifelse(is.na(bp$sbp3), bp$sbp2, bp$sbp3)
locf
mean(locf)
mfill <- ifelse(is.na(bp$sbp3), mean(bp$sbp3, na.rm = TRUE), bp$sbp3)
mean(mfill)
# 8. 이상값과 민감도 분석
summary(bp$sbp1)
c(mean(bp$sbp1), median(bp$sbp1))
c(mean(bp$sbp1[-10]), median(bp$sbp1[-10]))
tapply(bp$sbp1, bp$drug, mean)
tapply(bp$sbp1[-10], bp$drug[-10], mean)
# 9. 기존 덱이 싣는 출력 (예시 자료): 당뇨 환자 200명. drug 1 = 메트포민, 2 = SGLT2, 3 = DPP-4. ctrl 은 당화혈색소 7% 미만
df <- data.frame(
  sex = strsplit(paste0("MFFMFMFFFFMMMMFMFMMMFFMMMFFFMFFFMFFFFFFMMMMMFFFFMM", "FFFFMMFMMFMFMMMFFMMFMMMFMFFMMMMFMFMFMFFMMFMMMFFMFM", "FMFMFFFFFMMFMMFFMFMMMMFFFMFMMFMMMFFFMMFFMFFFFMFMMF", "FMMFMFFFFFFFFMMMFMMFMMFMMFMFFFMMMFFFFMFMMMFFMMFFFM"), "")[[1]],
  drug = as.integer(strsplit(paste0("13212122122233122213223121112122313323111231122213", "22111212221212331233312113131131133312221323113232", "31332131323331313223112332321213332333113322232211", "23331132233232211113312332122332113321133331111123"), "")[[1]]),
  hba1c = c(7.1, 8.0, 6.9, 7.4, 6.6, 6.4, 6.5, 6.6, 6.8, 8.5, 9.1, 7.6, 8.7, 6.5, 6.3, 6.7, 7.3, 9.1, 6.7, 7.4, 6.1, NA, 7.0, 6.3, 7.2,
  8.9, 11.4, 6.8, 7.6, 6.3, 7.5, 8.3, 6.6, 7.5, 8.9, 6.5, 6.1, 10.7, 7.3, 9.1, 8.9, 8.2, 8.5, 7.4, 7.3, 6.5, 7.4, 6.9, 6.9, 7.0,
  7.3, 6.8, 7.1, 8.7, 6.2, 6.7, 7.9, 7.2, 8.5, 7.0, 7.4, 8.0, 7.1, 8.7, 6.1, 6.8, 6.9, 8.5, 6.2, 7.6, 6.7, 7.3, NA, 12.3, 7.2,
  7.0, 7.3, 5.9, 8.0, 7.1, 5.9, 6.5, 8.3, 7.5, 6.4, 5.8, NA, 8.2, 7.1, 7.0, 7.5, 6.6, 7.1, 7.2, 9.8, 8.0, 6.8, 6.7, 6.5, 6.7,
  7.4, 6.6, 7.2, 7.0, 6.7, 5.6, 6.4, 6.0, 6.0, 6.9, 7.8, 6.8, 7.1, 7.3, 6.4, 7.9, 9.4, 6.7, 6.6, 7.5, 7.7, 6.8, 9.4, 6.9, 7.7,
  6.4, 8.7, 6.4, 9.4, 8.5, 7.7, 6.6, 7.1, 7.8, 7.0, 8.3, 6.6, 8.0, 8.3, 6.8, 7.2, 6.9, 7.2, 7.0, 7.7, 6.3, 6.8, 6.2, 6.9, 7.5,
  7.6, 7.1, 7.2, 8.2, 6.0, 6.3, 6.5, 9.4, 7.0, 8.3, 9.8, 7.8, 6.7, 7.5, 7.2, 7.9, 7.2, 8.2, 8.9, 7.8, 7.9, 6.9, 7.2, 7.9, 6.7,
  7.3, 6.6, 6.5, 6.7, 10.7, 10.2, 9.1, 6.3, 7.4, 6.9, 7.4, 7.3, 8.7, 6.2, 7.0, 6.9, 7.4, 8.0, 7.6, 7.1, 8.2, 6.4, 6.6, 6.2, 6.8))
df$ctrl <- factor(ifelse(df$hba1c < 7, "yes", "no"))
str(df)
mean(df$drug)
mean(df$hba1c)
sum(is.na(df$hba1c))
mean(df$hba1c, na.rm = TRUE)
df$drug <- factor(df$drug, labels = c("메트포민", "SGLT2", "DPP-4"))
str(df)
# 10. 기존 덱의 짧은 출력
x <- c(120, 135, 128, 142)
x[c(1, 4)]
g <- factor(c("위약", "신약", "위약", "신약"))
levels(g)
df3 <- data.frame(id = 1:3, drug = c("A", "B", "A"),
                  hba1c = c(7.1, 8.0, 6.9))
df3
df3$hba1c[2]
str(data.frame(sex = c("F", "M", "F", "F", "M")))
str(data.frame(sex = factor(c("F", "M", "F", "F", "M"))))
# 11. 수업 재료: 벡터와 데이터프레임
c(120, "높음", 128)
vit <- data.frame(id = 1:4, sex = c("여성", "남성", "여성", "남성"), temp = c(36.5, 38.2, 37.1, 39))
vit
vit[2, ]
vit[, "temp"]
vit$temp[3]
vit[vit$sex == "여성", "temp"]
class(vit$sex)
levels(vit$sex)
vit$sex <- factor(vit$sex)
class(vit$sex)
levels(vit$sex)
# 12. 수업 재료: 바꿔 보기
mean(bp0$sbp3, na.rm = TRUE)
bp0$id[bp0$weight < 30 | bp0$weight > 200]
swap <- factor(bp0$drug, labels = c("신약", "위약"))
table(swap)
head(swap, 4)
mean(bp[bp$drug == "위약", "sbp1"])
bp[bp$id == 3, "sbp3"]
# 13. 수업 재료의 연습 자료: 당뇨병 환자 10명. 결측은 -99로 입력했다
writeLines("id,sex,drug,age,height,weight,date,nausea,headache,diarrhea,glu1,glu2,glu3
1,1,1,63,171,72,2026-04-01,1,0,0,158,155,153
2,2,2,54,158,56.2,2026-04-02,0,1,0,156,138,130
3,2,1,-99,160,61,2026-04-06,0,0,1,150,196,-99
4,1,2,47,175,165,2026-04-08,1,0,0,148,132,124
5,2,1,66,156,58,2026-04-31,0,0,0,164,160,158
6,1,2,58,169,7.3,2026-04-14,0,0,0,160,118,-99
7,2,1,70,155,102,2026-04-16,1,1,0,152,155,-99
8,1,2,52,178,81,2026-04-20,0,0,0,262,228,209
9,5,1,63,162,64,2026-04-22,1,0,0,164,158,155
10,2,2,49,165,61,2026-04-24,0,0,1,152,1290,121", "dm.csv")
dm <- read.csv("dm.csv", na.strings = "-99")
str(dm)
sum(is.na(dm$glu3))
mean(dm$glu3, na.rm = TRUE)
table(dm$sex)
dm$id[dm$weight < 30 | dm$weight > 150]
dm$id[dm$glu2 < 50 | dm$glu2 > 400]
dm$sex[dm$id == 9] <- 2
dm$date[dm$id == 5] <- "2026-04-13"
dm$glu2[dm$id == 10] <- 129
dm$weight[dm$id == 4] <- round(165 * 0.4536, 1)
dm$weight[dm$id == 6] <- NA
mean(dm$weight, na.rm = TRUE)
dm$drug <- factor(dm$drug, labels = c("위약", "신약"))
table(dm$drug)
mean(dm[dm$drug == "위약", "glu1"])
nrow(subset(dm, glu3 >= 150))
nrow(dm[dm$glu3 >= 150, ])
tapply(dm$glu1, dm$drug, mean)
tapply(dm$glu1[-8], dm$drug[-8], mean)
