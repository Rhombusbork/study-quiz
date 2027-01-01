#!/usr/bin/env python3
"""검사기 시험: 맞는 장난감 묶음은 통과하고, 심은 오류는 하나씩 모두 걸려야 한다. 사용: python3 tools/biostat/test_check.py"""
import hashlib, json, os, shutil, sys, tempfile
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build as B  # noqa: E402
import inventory as I  # noqa: E402
import sheet as S  # noqa: E402
from check_bundle import Bundle  # noqa: E402

# 손계산: 평균 10·7, 분산 2.5·2.5, 합동분산 2.5, SE = √(2.5 × 2/5) = 1, t = 3, df = 8, t₀.₀₂₅(8) = 2.306
PY = '''
FACTS = [dict(term="합동분산", page="p.1", avoid=["통합분산"], against=[("순위합은 쓸 수 없", "교재는 대안으로 든다")]), dict(term="유의수준", page="p.2", rule=(r"유의수준 ?(0\\.\\d+)", "0.05"))]
TERMS = [(r"Levene", "르빈 검정", "1쪽")]
DATA = {"a": [8, 9, 10, 11, 12], "b": [5, 6, 7, 8, 9]}
LESSON_DATA = {"연습1": {"a1": [1, 2], "b1": [3, 4, 5]}}
DEFINE = {"t": ("등분산", "t 는 두 가지")}
ALIAS = {"두 모평균 검정": "모평균 검정"}
NEED = [("등분산이 깨지면", "근사적", "따로", "조건")]
PROMPT = [("정규성 검정", "이름", "무엇을 쓰는지")]
RIVAL = [("정규성 검정", "콜모고로프", "정규성 검정이다")]
RESULTS = {"pooled": dict(r="t.test(a, b, var.equal = TRUE)", side="two.sided",
    hand={"t": "3.00", "df": "8", "p": "0.017", "lo": "0.69", "hi": "5.31"}, extra={"se": ("SE", "x$stderr"), "se2": ("큰 SE", "2 * x$stderr")})}
'''
R = "options(echo = TRUE)\na <- c(8, 9, 10, 11, 12)\nb <- c(5, 6, 7, 8, 9)\nt.test(a, b, var.equal = TRUE)\n"
DECK = '''
TITLE = "시험"
GROUP = "시험"
QS = [
    dict(c="U6C1", q="등분산 독립 t검정의 t 는?", a=["3", "3.00"], ex="SE = √(2.5 × 2/5) = 1\\nt = (10 − 7) ÷ 1 = 3.00, 자유도 = 5 + 5 − 2 = 8. SE 를 2로 쓰면 t = 1.5가 되어 틀린다.", res="pooled", ask="t", strict=True),
    dict(c="U6C1", q="결론은?", ch=["유의하다", "아니다"], a="유의하다", ex="양측 p = 0.017, 95% 신뢰구간은 (0.69, 5.31)이다. 유의수준 0.05보다 작다. 모평균 검정의 결론이다.", res="pooled"),
    dict(c="U6C1", q="등분산이 깨지면 쓰는 검정은?", a=["근사적 t-검정"], ex="분산을 따로 쓴다.", strict=True),
    dict(c="U6C3", q="정규성 검정의 이름은?", ch=["Shapiro-Wilk 검정", "르빈 검정(Levene)"], a="Shapiro-Wilk 검정", ex="p < 0.05이면 정규성이 깨졌다고 본다."),
]
'''
SHEET = '''# 시험 시트
## 1. 전체 구조
p < 0.05이면 기각합니다. 합동분산을 씁니다({{쪽 합동분산}}).
## 2. 원리
차이를 표준오차로 나눕니다.
## 3. 손계산 예제
{{자료}}

① ② ③ ④ ⑤ ⑥
## 4. 검정 카드
| 칸 | 내용 |
|---|---|
''' + "".join(f"| {c} | 내용 |\n" for c in "①②③④⑤⑥⑦⑧⑨") + '''## 5. R 출력 읽기
<!-- 값: pooled -->
t = {{pooled.t:2}}, df = {{pooled.df:0}}, 양측 p = {{pooled.p:3}}, 95% 신뢰구간 {{pooled.lo:2}} ~ {{pooled.hi:2}}
```
{{R t.test(a, b, var.equal = TRUE)}}
```
<!-- /값 -->
## 6. 헷갈리는 짝
대응표본 t검정
두 모평균 검정(모평균 검정)
'''
LESSON = "# 시험 수업\n<!-- 값: pooled -->\nSE = {{pooled.se:2}}, 큰 SE = {{pooled.se2:2}}, p값은 {{pooled.p:3}}입니다.\n<!-- /값 -->\n" + "".join(
    f"## {i}. {h}\n### 메시지 {i}\n#### 보낼 것\n{{{{자료 연습1}}}}\n#### 정답\n답 {i}\n#### 채점 기준\n기준 {i}\n" for i, h in enumerate(S.LESSON))


def make(root):
    here, system = root / "repo/tools/biostat", root / "system"
    for d in (here / "content", here / "bundles", root / "repo/decks/biostat", system / "읽기/pharm_statistics/M8_시험", system / "수업재료/의약통계"):
        d.mkdir(parents=True)
    (here / "bundles/M8.py").write_text(PY)
    (here / "bundles/M8.R").write_text(R)
    (here / "bundles/M8_손계산.md").write_text("<!-- 값: pooled -->\nSE = 1, t = 3 / 1 = 3.00, 자유도 = 8\n<!-- /값 -->\n")
    (here / "content/r1_b3.py").write_text(DECK)
    b = Bundle("M8", here, system, str(root / "base"))
    rout = b.r(R)
    (here / "bundles/M8.Rout").write_text(rout)
    (here / "bundles/M8_시트.md").write_text(SHEET)
    (here / "bundles/M8_수업.md").write_text(LESSON)
    for kind in S.KINDS:
        text, bad = S.render(b, kind)
        assert not bad, bad
        S.target(b, kind).write_text(text)
    I.write_tsv(here / "bundles/M8_대조.tsv", [r | {"판정": "맞음", "쪽": "1"} for r in I.rows_for("M8", here / "content")])
    rebuild(root)
    shutil.copytree(root / "repo/decks/biostat", root / "base")


def rebuild(root):
    B.OUT, keep = root / "repo/decks/biostat", B.OUT
    B.build(root / "repo/tools/biostat/content/r1_b3.py")
    B.OUT = keep


PYF, DECKF, TSV = "repo/tools/biostat/bundles/M8.py", "repo/tools/biostat/content/r1_b3.py", "repo/tools/biostat/bundles/M8_대조.tsv"
SHT = "repo/tools/biostat/bundles/M8_시트.md"
LET = "repo/tools/biostat/bundles/M8_수업.md"
SH, LE, JS = "system/읽기/pharm_statistics/M8_시험/시트.md", "system/수업재료/의약통계/M8.md", "repo/decks/biostat/r1_b3.json"
sub = lambda f, a, b: (f, lambda s: s.replace(a, b, 1))


def swap(s):
    d = json.loads(s)
    d["questions"][0]["id"], d["questions"][1]["id"] = 2, 1
    return json.dumps(d, ensure_ascii=False, indent=2) + "\n"


def reorder(s):
    head, body = s.split("QS = [\n")
    x = body.splitlines(True)
    return head + "QS = [\n" + x[1] + x[0] + "".join(x[2:])


# (이름, (파일, 바꾸기), 나와야 하는 말)
ERRORS = [
    ("자유도 틀림", sub(PYF, '"df": "8"', '"df": "9"'), "G1 손계산 pooled: pooled df"),
    ("p 틀림", sub(PYF, '"p": "0.017"', '"p": "0.027"'), "G1 손계산 pooled: pooled p"),
    ("단측·양측 뒤바뀜", sub(PYF, '"p": "0.017"', '"p": "0.0085"'), "단측·양측이 뒤바뀜"),
    ("신뢰구간 한쪽 틀림", sub(PYF, '"hi": "5.31"', '"hi": "5.13"'), "G1 손계산 pooled: pooled hi"),
    ("손계산 글의 t 틀림", sub("repo/tools/biostat/bundles/M8_손계산.md", "3.00", "3.10"), "G1 M8_손계산.md: pooled t"),
    ("대조표 줄 빠짐", (TSV, lambda s: "".join(s.splitlines(True)[:-1])), "대조표에 빠진 문제: r1_b3#4"),
    ("판정 빈칸", sub(TSV, "맞음", ""), "판정 빈칸"),
    ("문제 id 바뀜", (JS, swap), "id 가 바뀜"),
    ("근거표와 어긋나는 설명", sub(DECKF, "정규성이 깨졌다고 본다.", "정규성이 깨졌다고 본다. 순위합은 쓸 수 없다."), "근거표와 어긋남: 교재는 대안으로 든다"),
    ("지문만으로 답이 갈림", sub(DECKF, "정규성 검정의 이름은?", "정규성 검정은?"), "지문만으로 답이 갈림"),
    ("틀린 보기도 맞는 말", sub(DECKF, "르빈 검정(Levene)", "콜모고로프 검정"), "도 맞는 말이 됨"),
    ("정답의 조건 빠짐", sub(DECKF, 'ex="분산을 따로 쓴다."', 'ex="분산을 쓴다."'), "'따로' 조건이 없음"),
    ("이름표에 정답이 보임", sub(DECKF, 'q="등분산이 깨지면 쓰는 검정은?"', 'label="두 군 · 근사적 t-검정", q="등분산이 깨지면 쓰는 검정은?"'), "이 보임"),
    ("이름 문제에 strict 없음", sub(DECKF, 'ex="분산을 따로 쓴다.", strict=True', 'ex="분산을 따로 쓴다."'), "검정 이름을 쓰는 문제인데 strict"),
    ("표본 기호로도 맞는 그리스 문자 정답", sub(DECKF, 'a=["근사적 t-검정"]', 'a=["근사적 t-검정", "σ"]'), "정답이 그리스 문자"),
    ("괄호뿐인 정답", sub(DECKF, 'q="등분산이 깨지면 쓰는 검정은?", a=["근사적 t-검정"], ex="분산을 따로 쓴다.", strict=True', 'q="옳은 것의 번호는?", a=["셋", "(3)"], ex="셋째다."'), "괄호뿐이거나"),
    ("한 글자씩 띄어 쓴 정답", sub(DECKF, 'q="등분산이 깨지면 쓰는 검정은?", a=["근사적 t-검정"], ex="분산을 따로 쓴다.", strict=True', 'q="몇 개인가?", a=["둘", "두 개"], ex="둘이다."'), "한 글자씩 띄어 쓴 정답"),
    ("strict 인데 함수 꼴 정답", sub(DECKF, 'a=["근사적 t-검정"]', 'a=["mean(df$bmi)"]'), "대표 정답이 함수 꼴"),
    ("고르는 문제에 strict 없음", sub(DECKF, 'q="등분산이 깨지면 쓰는 검정은?", a=["근사적 t-검정"], ex="분산을 따로 쓴다.", strict=True', 'q="모수와 통계량 중 무엇인가?", a=["통계량"], ex="표본의 값이다."'), "둘 가운데 고르는 문제인데 strict"),
    ("숫자 문제에 strict 없음", sub(DECKF, 'ask="t", strict=True', 'ask="t"'), "숫자를 쓰는 문제인데 strict"),
    ("다른 검정도 정답", sub(DECKF, 'a=["근사적 t-검정"]', 'a=["근사적 t-검정", "Student t-검정"]'), "서로 다른 검정을 함께 정답으로"),
    ("지문에 정의 없음", sub(DECKF, 'q="등분산 독립', 'q="독립'), "지문에 정의가 없음"),
    ("검정 이름에 숫자를 붙임", sub(DECKF, "분산을 따로 쓴다.", "근사적 t-검정 = 3.0이다."), "검정 이름에 숫자를 붙임"),
    ("짧은 이름을 알리지 않음", sub(SH, "두 모평균 검정(모평균 검정)", "두 모평균 검정"), "과 같다는 말이 없음"),
    ("옛 이름", sub(DECKF, "르빈 검정(Levene)", "Levene 검정"), "옛 이름 'Levene'"),
    ("시트와 덱 숫자 다름", sub(SH, "p = 0.017", "p = 0.071"), "G6 시트.md: pooled p"),
    # 여덟 가지 밖
    ("R 설정이 단측", sub(PYF, "var.equal = TRUE)", "var.equal = TRUE, alternative = 'greater')"), "인데 R 은 greater"),
    ("단측·양측 안 적음", sub(PYF, 'side="two.sided",', ""), "side(단측·양측)를 적지 않음"),
    ("글만 단측이라 씀", sub(SH, "양측 p", "단측 p"), "글은 단측 p"),
    ("문제 순서 바뀜", (DECKF, reorder), "옮겨짐"),
    ("덱 해설 자유도 틀림", sub(DECKF, "− 2 = 8", "− 2 = 9"), "r1_b3#1: pooled df"),
    ("덱 정답 틀림", sub(DECKF, 'a=["3", "3.00"]', 'a=["4"]'), "r1_b3#1: pooled t = 4"),
    ("덱 신뢰구간 틀림", sub(DECKF, "(0.69,", "(0.96,"), "r1_b3#2: pooled lo"),
    ("수업 재료 SE 틀림", sub(LE, "SE = 1.00", "SE = 1.10"), "M8.md: pooled se"),
    ("다른 이름표로 끝나는 긴 이름표의 값 틀림", sub(LE, "큰 SE = 2.00", "큰 SE = 1.00"), "M8.md: pooled se2"),
    ("표시 밖의 숫자", sub(LE, "# 시험 수업\n", "# 시험 수업\nt = 2.5입니다.\n"), "값 표시 밖"),
    ("손으로 쓴 R 출력", sub(SH, "t = 3, df = 8, p-value = 0.01707", "t = 3, df = 8, p-value = 0.01706"), "실제 R 출력에 없는 줄"),
    ("저장된 출력이 낡음", sub("repo/tools/biostat/bundles/M8.R", "12)", "13)"), "다시 돌린 출력과 다름"),
    ("교재 용어 아님", sub(SH, "합동분산", "통합분산"), "교재 용어 '합동분산'"),
    ("기준 다름", sub(DECKF, "유의수준 0.05", "유의수준 0.01"), "유의수준 기준이 0.01"),
    ("시트 손으로 고침", sub(SH, "표준오차로 나눕니다", "표준편차로 나눕니다"), "틀에서 만든 것과 다름"),
    ("시트 절 빠짐", sub(SHT, "## 2. 원리\n", ""), "'원리' 절이 없음"),
    ("카드 칸 빠짐", sub(SHT, "| ⑧ | 내용 |\n", ""), "검정 카드에 ⑧"),
    ("카드 칸 빔", sub(SHT, "| ⑨ | 내용 |", "| ⑨ |  |"), "검정 카드에 ⑨"),
    ("수업 절 빠짐", sub(LET, "## 6. 틀리기 쉬운 해석\n", ""), "'틀리기 쉬운 해석' 절이 없음"),
    ("수업 정답 빔", sub(LET, "답 3\n", ""), "'메시지 3' 에 정답"),
    ("수업 채점 기준 빠짐", sub(LET, "#### 채점 기준\n기준 4\n", ""), "'메시지 4' 에 채점 기준"),
    ("왜? 번호에 기준 없음", sub(LET, "### 메시지 3\n#### 보낼 것\n", "### 메시지 3\n#### 보낼 것\n1. 왜 그런가요?\n"), "'메시지 3' 의 1번에 채점 기준"),
    ("자료 이름 겹침", sub(PYF, '"a1": [1, 2]', '"a": [1, 2]'), "자료 이름이 겹침"),
    ("없는 값 이름", sub(SHT, "{{pooled.df:0}}", "{{pooled.dff:0}}"), "{{pooled.dff:0}}"),
    ("그림 없음", sub(SHT, "대응표본 t검정", "![짝](그림/없음.png)"), "그림 파일 없음"),
    ("쪽수 없음", sub(PYF, 'page="p.1"', 'page=""'), "쪽수 없음"),
]


real_r = Bundle.r


def cached_r(self, code):
    """같은 R 코드는 한 번만 돌린다. 코드가 한 글자라도 다르면 새로 돌린다."""
    f = self.here.parents[3] / "r" / hashlib.sha256(code.encode()).hexdigest()
    if not f.exists():
        out = real_r(self, code)
        f.parent.mkdir(exist_ok=True)
        part = f.with_name(f"{f.name}.{os.getpid()}")     # 다른 프로세스가 쓰다 만 파일을 읽지 않게
        part.write_text(out)
        part.rename(f)
    return f.read_text()


Bundle.r = cached_r


def run(root):
    try:
        return Bundle("M8", root / "repo/tools/biostat", root / "system", str(root / "base")).run()
    except ValueError as e:                              # 자료 이름 겹침은 검사를 바로 멈춘다
        return [str(e)]


def plant(tmp, i):
    """오류 i 하나를 심은 사본을 검사한다."""
    name, (file, change), _ = ERRORS[i]
    root = tmp / f"e{i}"
    shutil.copytree(tmp / "ok", root)
    p = root / file
    old = p.read_text()
    p.write_text(change(old))
    assert p.read_text() != old, f"{name}: 오류가 심기지 않음"
    if file == DECKF:
        rebuild(root)
    return run(root)


def main():
    with tempfile.TemporaryDirectory() as t, ProcessPoolExecutor(min(4, os.cpu_count() or 1)) as pool:
        tmp = Path(t)
        make(tmp / "ok")
        bad = run(tmp / "ok")
        jobs = [pool.submit(plant, tmp, i) for i in range(len(ERRORS))]
        fails = int(bool(bad))
        print("맞는 묶음:", "통과" if not bad else f"✗ {bad}")
        plain = type("B", (), {"results": {"빈도": {}}})                # 검정이 없는 묶음은 마지막 절 이름이 다르다
        ends = [S.lesson(plain, LESSON.replace(S.LESSON[-1], S.LESSON_LAST)) == [], S.lesson(plain, LESSON) == [f"'{S.LESSON_LAST}' 절이 없음"]]
        fails += ends.count(False)
        print("검정 없는 묶음의 마지막 절:", "통과" if all(ends) else f"✗ {ends}")
        for (name, _, want), job in zip(ERRORS, jobs):
            bad = job.result()
            hit = any(want in x for x in bad)
            fails += not hit
            print(f"{'✅' if hit else '✗ 놓침'} {name}: {bad[:3]}")
    print(f"심은 오류 {len(ERRORS)}개, 실패 {fails}")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
