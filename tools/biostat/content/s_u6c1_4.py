# 단원 학습 · 독립 t ④ 처음 보는 R 출력. 출력 → 어느 숫자 → 결론 문장.
TITLE = "단원 학습 · 독립 t ④ 처음 보는 출력"
GROUP = "단원 학습"
OUT = """[[code:
	Welch Two Sample t-test

data:  sleep by group
t = 2.31, df = 17.4, p-value = 0.0335
alternative hypothesis: true difference in means between group A and group B is not equal to 0
95 percent confidence interval:
 0.42 9.18
sample estimates:
mean in group A mean in group B 
           52.3            47.5 
]]"""
QS = [
    dict(c="U6C1", q=OUT + "\n위 출력에서 df가 정수가 아닌 이유는?",
         ch=["등분산을 가정하지 않고 자유도를 보정해서", "두 군의 인원 수가 서로 다르기 때문에",
             "정규성이 깨져 값을 순위로 바꿔서", "결측값을 빼고 남은 값으로 계산해서"],
         a="등분산을 가정하지 않고 자유도를 보정해서", sheet="§4 카드 ⑤",
         ex="첫 줄이 Welch Two Sample t-test다. Welch는 분산이 다르다고 보고 자유도를 보정해 소수가 나온다. 인원이 달라도 등분산 t의 df는 정수(n₁ + n₂ − 2)다."),
    dict(c="U6C1", q=OUT + "\n옳은 결론은?",
         ch=["A군 평균이 B군보다 4.8 높고 유의하다", "A군 평균이 B군보다 4.8 높지만 유의하지 않다",
             "두 군 평균이 같다는 것이 증명됐다", "A군이 B군보다 2.31배 높다"],
         a="A군 평균이 B군보다 4.8 높고 유의하다", sheet="§2 예제 출력",
         ex="⑤ p/CI 읽기: p = 0.034 < 0.05, 차이의 CI 0.42–9.18이 0을 포함하지 않음\n⑥ 결론: 52.3 − 47.5 = 4.8 높고 유의하다. t = 2.31은 배수가 아니라 '차이가 SE의 2.31배'라는 뜻이다."),
    dict(c="U6C1", q=OUT + "\nα = 0.01로 정했다면 결론은?",
         ch=["유의하지 않다", "유의하다", "CI가 0을 포함하지 않으니 여전히 유의하다", "판단할 수 없다"],
         a="유의하지 않다", sheet="§2 예제 ⑤",
         ex="p = 0.0335 > 0.01 → 유의하지 않다. 출력의 95% CI는 α = 0.05용이라 α = 0.01에는 99% CI를 봐야 한다."),
    dict(c="U6C1", q=OUT + "\n같은 자료를 등분산 독립 t로 다시 돌리려면 R 코드에 무엇을 넣는가?",
         ch=["var.equal = TRUE", "paired = TRUE", "alternative = \"less\"", "conf.level = 0.99"],
         a="var.equal = TRUE", sheet="§2 예제 R",
         ex="t.test(sleep ~ group, data = d, var.equal = TRUE). paired = TRUE는 대응 t다."),
]
