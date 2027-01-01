#!/usr/bin/env python3
"""묶음 검사기 (docs/BIOSTAT_STUDY_PLAN.md §5 의 G0 쪽수, G1 계산, G3 전수, G6 일치).

사용: python3 tools/biostat/check_bundle.py M8 [G1 G3 ...]   (관문을 안 쓰면 전부). 문제가 있으면 종료코드 1.
환경변수: BIOSTAT_SYS(학습 저장소, 기본 ~/study/system) · BIOSTAT_R(R 실행 스크립트) · BIOSTAT_BASE(이미 낸 덱, 기본 origin/2027-1-midterm)

bundles/<묶음>.py 형식
  FACTS = [dict(term="합동분산", page="p.210", say="...", warn="확정: ...", avoid=["통합분산"], rule=(r"정규식 (값)", "0.05"))]
     page 필수. warn: 교재의 ⚠️ 자리면 "확정:" 으로 시작해야 쓸 수 있다.
     avoid: 세 결과물 어디에도 나오면 안 되는 말. rule: 정규식의 첫 묶음이 나올 때마다 이 값이어야 한다.
     TERMS = [(정규식, 교재 이름, 쪽)]: 덱에서 괄호와 R 출력 밖에 옛 이름이 나오면 걸린다.
     against: [(정규식, 까닭)] 근거표와 어긋나는 설명 문구. 세 결과물 어디에 나와도 걸린다.
     ALIAS = {"두 독립표본 t-검정": "독립표본 t-검정"}: 교재가 함께 쓰는 짧은 이름. 덱이 짧은 이름을 쓰면 시트와 수업 재료에도 그 이름이 나와야 한다.
     NEED = [(상황, 정답, 조건, 까닭)]: 지문에 상황, 정답에 그 말이 나오는 문제는 해설에 조건이 있어야 한다. 수업 재료는 메시지마다 본다.
     PROMPT = [(상황, 조건, 까닭)]: 지문(수업 재료는 '보낼 것')에 상황이 나오면 그 지문 안에 조건도 있어야 한다. 답이 둘로 갈리는 물음을 막는다.
     RIVAL = [(지문, 보기, 까닭)]: 지문에 맞는 문제의 틀린 보기에 이 말이 있으면 걸린다. 다르게 읽으면 맞는 보기다.
     DEFINE = {"T": (정규식, 까닭)}: 책마다 정의가 다른 값. ask 가 이 이름인 직접 쓰는 문제는 지문이 정규식에 맞아야 한다.
  DATA = {"drug": [..], "placebo": [..]}                      R 변수로 그대로 들어간다.
  DECK_DATA = {"dm": {"group": [..], "glu": [..]}}            기존 덱이 싣는 R 출력의 자료. DATA 와 함께 R 에 들어가고 시트에는 나오지 않는다.
  LESSON_DATA = {"연습1": {"a1": [..], "b1": [..]}}            수업 재료에서 직접 풀 자료. R 에 들어가고 틀에서 {{자료 연습1}} 로 부른다.
  RESULTS = {"welch": dict(r="t.test(drug, placebo)", side="two.sided", hand={"t": "2.68", "df": "43.8", "p": "0.010", "lo": "..", "hi": ".."},
                           extra={"se": ("SE", "sd(drug)/sqrt(length(drug))")})}
     r 이 htest 면 통계량(R 이름 t·W·V·F·X-squared…), df, p, lo, hi 를 R 에서 꺼낸다. side 는 R 에 단측·양측이 있는 검정이면 필수 (shapiro.test 에는 없다).
     extra: 이름 → (글에서 쓰는 이름표, R 식). 식 안에서 x 는 r 의 결과. hand 는 손계산 값이고 적은 자릿수까지 맞아야 한다.
bundles/<묶음>.R 을 다시 돌린 출력은 <묶음>.Rout 과 같아야 하고, 그 안에 RESULTS 의 검정 줄이 있어야 한다.

bundles/<묶음>_손계산.md 는 예제 풀이 글이다. 아래 값 표시를 달고, G1 이 R 값과 비교한다. <묶음>_문제.md 는 답 없는 문제(다시 풀기용).

글에서 숫자를 묶는 법
  시트·수업 재료: <!-- 값: welch --> … <!-- /값 --> 안의 "t = ", "df = ", "자유도", "p = ", "신뢰구간 a ~ b", extra 이름표를 R 값과 비교한다.
     밖에 이런 숫자가 있으면 문제로 본다. 검정 결과가 아니면 <!-- 값: 없음 이유 --> 로 감싼다.
  덱: 문제 dict 에 res="welch", 숫자를 쓰는 문제면 ask="df" 도. res 없는 숫자는 보충 덱(b_)에서는 문제, 기존 덱에서는 개수만 알린다.
  시트·수업 재료는 bundles/<묶음>_시트.md, _수업.md 틀에서 sheet.py 가 만든다. 결과물이 틀과 다르면(손으로 고침, 낡음) 문제로 본다.
  틀린 계산을 보이는 문장("틀린", "잘못")은 비교하지 않고 개수를 알린다.
"""
import json, os, re, subprocess, sys, tempfile
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build as B  # noqa: E402
import inventory as I  # noqa: E402
import sheet as S  # noqa: E402

N = r"[−–-]?\d+(?:\.\d+)?(?:[eE][−-]?\d+)?"
STAT = {"X-squared": "(?:χ²|X-squared)"}          # R 이름 → 글의 이름표 (나머지는 그대로)
RESULT_WORDS = r"(?<![A-Za-z가-힣])(?:t|W|V|F|z|χ²|X-squared|df|자유도|p(?:-value|-?값)?)"
OUTPUT = re.compile(r"p-value|Pr\(>|percent confidence|^\s*\[1\]|Sum Sq|Coefficients:|sample estimates", re.M)
WRONG = re.compile(r"틀린|틀리|잘못")
# 인정 답이 서로 다른 검정을 함께 받으면 안 된다. 위에서부터 먼저 맞는 것으로 본다.
TESTS = [("근사적 t-검정", r"welch|웰치|근사적|이분산"), ("짝진 t-검정", r"짝진|대응|paired"), ("부호-순위 검정", r"부호|signed"),
         ("순위합 검정", r"순위합|rank sum|whitney|휘트니"), ("독립표본 t-검정", r"독립|이표본|student|independent|two sample")]
GATES = ["G0", "G1", "G3", "G6"]


def num(s):
    return float(re.sub("[−–]", "-", s))


def close(said, true):
    """said(글자) 가 적은 자릿수까지 true 와 맞는가."""
    s = re.sub("[−–]", "-", said).lower()
    mant, _, e = s.partition("e")
    step = 10 ** (int(e or 0) - len(mant.partition(".")[2]))
    return abs(float(s) - true) <= step * 0.5 * (1 + 1e-6) + 1e-12


class Bundle:
    def __init__(self, name, here=HERE, system=None, base=None):
        self.name, self.here = name, Path(here)
        self.system = Path(system or os.environ.get("BIOSTAT_SYS", Path.home() / "study/system"))
        self.base = base or os.environ.get("BIOSTAT_BASE", "origin/2027-1-midterm")
        self.runner = os.environ.get("BIOSTAT_R", str(Path.home() / "study/system/auto/의약통계_묶음/scripts/r실행.sh"))
        self.dir = self.here / "bundles"
        self.m = B.load(self.dir / f"{name}.py")
        self.results = getattr(self.m, "RESULTS", {})
        self.bad, self.notes, self._truth = [], [], None

    def err(self, gate, msg):
        self.bad.append(f"{gate} {msg}")

    # ── R ────────────────────────────────────────────────
    def r(self, code):
        with tempfile.NamedTemporaryFile("w", suffix=".R", delete=False, encoding="utf-8") as f:
            f.write(code)
        try:
            p = subprocess.run([self.runner, f.name], capture_output=True, text=True, timeout=100)
        finally:
            os.unlink(f.name)
        if p.returncode:
            raise RuntimeError("R 실행 실패: " + p.stderr.strip()[-400:])
        return p.stdout

    @property
    def truth(self):
        """RESULTS 를 원자료에서 R 로 다시 계산한다: {이름: {vals, stat, side, lines}}"""
        if self._truth is None:
            code = ["library(jsonlite)", "D <- fromJSON(%s)" % json.dumps(json.dumps(S.all_data(self.m), ensure_ascii=False), ensure_ascii=False),
                    "list2env(D, globalenv())", "out <- list()"]
            for k, r in self.results.items():
                ex = ", ".join(f"{json.dumps(n)} = as.numeric({e})" for n, (_, e) in r.get("extra", {}).items())
                code.append(f"""out[[{json.dumps(k)}]] <- local({{ x <- {r.get('r', 'NULL')}
  v <- list({ex}); h <- inherits(x, "htest"); stat <- side <- lines <- NULL
  if (h) {{ stat <- names(x$statistic); v$p <- x$p.value; side <- x$alternative
    if (!is.null(stat)) v[[stat]] <- unname(x$statistic)
    if (length(x$parameter) == 1) v$df <- unname(x$parameter)
    if (!is.null(x$conf.int)) {{ v$lo <- x$conf.int[1]; v$hi <- x$conf.int[2] }}
    o <- capture.output(print(x)); i <- grep("percent confidence", o)
    lines <- o[sort(c(grep("p-value", o), i, i + 1))] }}
  list(vals = v, stat = stat, side = side, lines = as.list(lines)) }})""")
            code.append('cat("\\n@@", toJSON(out, auto_unbox = TRUE, digits = NA, null = "null"), sep = "")')
            self._truth = json.loads(self.r("\n".join(code)).rpartition("@@")[2]) if self.results else {}
            for t in self._truth.values():            # 단측 신뢰구간의 끝(Inf)은 비교할 값이 아니다
                t["vals"] = {n: float(v) for n, v in t["vals"].items() if v not in ("Inf", "-Inf", "NaN", "NA", None)}
        return self._truth

    # ── 관문 ──────────────────────────────────────────────
    def G0(self):
        facts = getattr(self.m, "FACTS", [])
        if not facts:
            self.err("G0", "FACTS 가 비어 있음")
        for i, f in enumerate(facts, 1):
            if not re.search(r"\d", str(f.get("page") or "")):
                self.err("G0", f"FACTS {i} {f.get('term')}: 쪽수 없음")
            if f.get("warn") and not f["warn"].startswith("확정:"):
                self.err("G0", f"FACTS {i} {f.get('term')}: ⚠️ 미확정 사실을 씀")

    def G1(self):
        if not self.results:
            return self.err("G1", "RESULTS 가 비어 있음")
        for k, r in self.results.items():
            t = self.truth[k]
            if t["side"] and not r.get("side"):
                self.err("G1", f"{k}: side(단측·양측)를 적지 않음")
            elif t["side"] and t["side"] != r.get("side"):
                self.err("G1", f"{k}: side 는 {r.get('side')} 인데 R 은 {t['side']}")
            if not r.get("hand"):
                self.err("G1", f"{k}: 손계산 값(hand)이 없음")
            need = {n for n in (t["stat"], "df", "p", "lo", "hi") if n and n in t["vals"]} if t["stat"] else set()
            for n in sorted(need - set(r.get("hand", {}))):
                self.err("G1", f"{k}: 손계산에 {n} 없음")
            for n, said in r.get("hand", {}).items():
                self.compare("G1", f"손계산 {k}", k, n, str(said))
        work = self.dir / f"{self.name}_손계산.md"
        if not work.exists():
            self.err("G1", f"{work.name} 없음")
        else:                                            # 풀이 글의 숫자도 R 값과 맞춘다
            self.skipped, n = 0, len(self.bad)
            self.marked(work.name, work.read_text(encoding="utf-8"))
            self.bad[n:] = [x.replace("G6", "G1", 1) for x in self.bad[n:]]
        script, rout = self.dir / f"{self.name}.R", self.dir / f"{self.name}.Rout"
        if not script.exists() or not rout.exists():
            return self.err("G1", f"{script.name} 또는 {rout.name} 없음")
        text = rout.read_text(encoding="utf-8")
        if self.r(script.read_text(encoding="utf-8")).strip() != text.strip():
            self.err("G1", f"{rout.name} 이 {script.name} 을 다시 돌린 출력과 다름")
        have = {x.strip() for x in text.splitlines()}
        for k, t in self.truth.items():
            for line in t["lines"]:
                if line.strip() not in have:
                    self.err("G1", f"{k}: R 출력에 없는 줄 '{line.strip()}'")

    def G3(self):
        path = self.dir / f"{self.name}_대조.tsv"
        if not path.exists():
            self.err("G3", f"{path.name} 없음")
        else:
            rows = I.read_tsv(path)
            have, want = Counter(r["문제"] for r in rows), {r["문제"] for r in I.rows_for(self.name, self.here / "content")}
            for label, ks in (("대조표에 빠진 문제", want - set(have)), ("묶음에 없는 문제", set(have) - want),
                              ("두 번 나온 문제", {k for k, c in have.items() if c > 1})):
                if ks:
                    self.err("G3", f"{label}: {', '.join(sorted(ks))}")
            for r in rows:
                v = (r["판정"] or "").strip()
                if v not in I.VERDICTS:
                    self.err("G3", f"{r['문제']}: 판정 " + (f"'{v}' 은 없는 종류" if v else "빈칸"))
                elif v in ("맞음", "고침", "교재 오류") and not re.search(r"\d", r["쪽"] or ""):
                    self.err("G3", f"{r['문제']}: 판정 {v} 인데 쪽 없음")
                elif v in ("고침", "교재 오류", "보류") and not (r["고칠 내용"] or "").strip():
                    self.err("G3", f"{r['문제']}: 판정 {v} 인데 고칠 내용 없음")
        self.ids()

    def published(self, key):
        if Path(self.base).is_dir():
            p = Path(self.base) / f"{key}.json"
            return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None
        p = subprocess.run(["git", "show", f"{self.base}:decks/biostat/{key}.json"], cwd=self.here, capture_output=True, text=True)
        if p.returncode and not re.search("does not exist|exists on disk", p.stderr):
            raise RuntimeError(p.stderr.strip())
        return None if p.returncode else json.loads(p.stdout)

    def ids(self):
        """이미 낸 문제의 번호와 순서가 그대로인가 (저장된 덱 기준). content 와 저장된 덱이 같은지도 본다."""
        decks = self.here.parents[1] / "decks" / "biostat"
        norm = lambda s: re.sub(r"\s+", "", s)
        keep = B.OUT
        with tempfile.TemporaryDirectory() as tmp:
            B.OUT = Path(tmp)
            try:
                for f in sorted((self.here / "content").glob("*.py")):
                    B.build(f)
                    p = decks / f.name.replace(".py", ".json")
                    if not p.exists() or p.read_bytes() != (Path(tmp) / p.name).read_bytes():
                        self.err("G3", f"{f.stem}: content 와 저장된 덱이 다름 (build.py 다시 돌리기)")
                    old = self.published(f.stem)
                    if not old or not p.exists():
                        continue
                    a, b = old["questions"], json.loads(p.read_text(encoding="utf-8"))["questions"]
                    if [q["id"] for q in b[:len(a)]] != [q["id"] for q in a]:
                        self.err("G3", f"{f.stem}: 이미 낸 문제의 id 가 바뀜")
                    where = {norm(q["question"]): i for i, q in enumerate(b)}
                    for i, q in enumerate(a):
                        j = where.get(norm(q["question"]), i)
                        if j != i and norm(b[i]["question"] if i < len(b) else "") != norm(q["question"]):
                            self.err("G3", f"{f.stem}#{q['id']}: 이미 낸 문제가 {j + 1}번 자리로 옮겨짐")
            finally:
                B.OUT = keep

    def G6(self):
        sheets = sorted((self.system / "읽기/pharm_statistics").glob(f"{self.name}_*/*.md"))
        lesson = self.system / f"수업재료/의약통계/{self.name}.md"
        if not sheets:
            self.err("G6", "학습 시트 없음")
        if not lesson.exists():
            self.err("G6", "수업 재료 없음")
        self.skipped = self.loose = 0
        for msg in S.check(self):
            self.err("G6", msg)
        rout = self.dir / f"{self.name}.Rout"
        have = {x.strip() for x in rout.read_text(encoding="utf-8").splitlines()} if rout.exists() else set()
        texts = []
        for p in sheets + [lesson] * lesson.exists():
            text = p.read_text(encoding="utf-8")
            texts.append((p.name, text))
            self.marked(p.name, text)
            self.blocks(p.name, re.findall(r"^```[^\n]*\n(.*?)^```", text, re.M | re.S), have)
        for f in sorted((self.here / "content").glob("*.py")):
            extra = f.stem.startswith(f"b_{self.name}_")
            if f.stem.startswith("b_") and not extra:
                continue
            for i, d in enumerate(B.load(f).QS, 1):
                if not extra and I.bundle_of(d) != self.name:
                    continue
                at, core = f"{f.stem}#{i}", B.C[d["c"]][1] if d.get("c") in B.C else ""
                ans = d["a"] if isinstance(d["a"], list) else [d["a"]]
                texts.append((at, "\n".join([d["q"], *d.get("ch", []), ans[0], d.get("ex", ""), core])))      # 나머지 인정 답은 옛 이름이어도 된다
                self.terms(at, texts[-1][1])
                self.need(at, d["q"], ans[0], d["q"] + d.get("ex", ""))
                self.prompt(at, d["q"], [c for c in d.get("ch", []) if c != d["a"]])
                if m := re.search(rf"검정\s*[=≈]\s*{N}", texts[-1][1]):
                    self.err("G6", f"{at}: 검정 이름에 숫자를 붙임 '{m[0]}' (통계량 이름을 쓸 것)")
                label = re.sub(r"\s", "", d.get("label") or (B.C[d["c"]][0] if d.get("c") in B.C else ""))
                if "ch" not in d and "중 무엇" not in d["q"] and (seen := [a for a in map(str, ans) if len(a) > 1 and re.sub(r"\s", "", a) in label]):
                    self.err("G6", f"{at}: 지문 앞 이름표 '{label}' 에 정답 {seen} 이 보임 (label= 로 바꿀 것)")
                if "ch" not in d and "검정" in ans[0] and not d.get("strict"):
                    self.err("G6", f"{at}: 검정 이름을 쓰는 문제인데 strict 가 없음")
                if "ch" not in d:
                    kinds = {next((n for n, pat in TESTS if re.search(pat, a, re.I)), None) for a in ans} - {None}
                    if len(kinds) > 1:
                        self.err("G6", f"{at}: 서로 다른 검정을 함께 정답으로 받음 {sorted(kinds)}")
                    pat, why = getattr(self.m, "DEFINE", {}).get(d.get("ask"), ("", ""))
                    if not re.search(pat, d["q"]):
                        self.err("G6", f"{at}: 지문에 정의가 없음 ({why})")
                if "ch" not in d and re.fullmatch(N, ans[0]) and not d.get("strict"):
                    self.err("G6", f"{at}: 숫자를 쓰는 문제인데 strict 가 없음 (정답 4에 14를 써도 통과)")
                if "ch" not in d and "중 무엇" in d["q"] and not d.get("strict"):
                    self.err("G6", f"{at}: 둘 가운데 고르는 문제인데 strict 가 없음 (두 이름을 다 써도 통과)")
                if "ch" not in d and not d.get("strict") and (void := [a for a in map(str, ans) if re.fullmatch(r"\s*(\([^()]*\)\s*)*|[가-힣](\s+[가-힣])+", a)]):
                    self.err("G6", f"{at}: 괄호뿐이거나 한 글자씩 띄어 쓴 정답 {void} (앱이 빈 글자로 읽어 아무 답이나 맞음)")
                if "ch" not in d and d.get("strict") and re.search(r"\w\([^()]*\)$", str(ans[0])) and re.search(r"[A-Za-z.]\(", str(ans[0])):
                    self.err("G6", f"{at}: strict 인데 대표 정답이 함수 꼴 '{ans[0]}' (앱은 똑같이 써도 오답으로 봄: 괄호 안만 빈칸으로 물을 것)")
                if "ch" not in d and (same := {"σ": "s", "π": "p", "ρ": "r"}.keys() & set(ans)):
                    self.err("G6", f"{at}: 정답이 그리스 문자 {sorted(same)} (앱은 σ에 s, π에 p, ρ에 r을 써도 맞다고 함: 한글 이름을 쓰게 물을 것)")
                body = "\n".join([d["q"], d["a"] if "ch" in d else "", d.get("ex", "")])
                self.blocks(at, re.findall(r"\[\[code:(.*?)\]\]", body, re.S), have)
                if d.get("res"):
                    self.numbers(at, d["res"], body)
                    if d.get("ask"):
                        self.compare("G6", at, d["res"], d["ask"], re.sub(r"^.*=\s*", "", ans[0]))
                elif "ch" not in d and re.fullmatch(rf"(?:.*=\s*)?{N}", ans[0]) or self.has_numbers(body):
                    self.loose += 1
                    if extra:
                        self.err("G6", f"{at}: 숫자가 있는데 res 가 없음")
        for name, text in texts:
            if name == lesson.name:
                for sec in re.split(r"^### ", text, flags=re.M)[1:]:
                    self.need(f"{name} {sec.split()[0]}", sec, sec, sec)
                    self.prompt(f"{name} {sec.split()[0]}", sec.split("#### 정답")[0])
        for full, short in getattr(self.m, "ALIAS", {}).items():
            alone = lambda text: short in text.replace(full, "")
            docs = {p.name for p in sheets + [lesson]}
            if any(alone(text) for at, text in texts if at not in docs):
                for at, text in texts:
                    if at in docs and full in text and not alone(text):
                        self.err("G6", f"{at}: 덱이 쓰는 이름 '{short}' 이 '{full}' 과 같다는 말이 없음")
        for f in getattr(self.m, "FACTS", []):
            for at, text in texts:
                for w in f.get("avoid", []):
                    if w in text:
                        self.err("G6", f"{at}: '{w}' 대신 교재 용어 '{f['term']}'")
                for pat, why in f.get("against", []):  # 근거표와 어긋나는 설명
                    if m := re.search(pat, text):
                        self.err("G6", f"{at}: '{m[0]}' 은 근거표와 어긋남: {why}")
                if f.get("rule"):
                    for got in re.findall(f["rule"][0], text):
                        if got != f["rule"][1]:
                            self.err("G6", f"{at}: {f['term']} 기준이 {got}, 근거표는 {f['rule'][1]}")
        self.notes.append(f"G6 기존 덱에서 R 값과 묶지 않은 숫자 문제 {self.loose}개 · 틀린 계산을 보이는 문장이라 건너뜀 {self.skipped}곳")

    def need(self, at, q, a, text):
        for when, ans, must, why in getattr(self.m, "NEED", []):
            if re.search(when, q) and re.search(ans, a) and not re.search(must, text):
                self.err("G6", f"{at}: '{must}' 조건이 없음 ({why})")

    def prompt(self, at, q, wrong=()):
        for when, must, why in getattr(self.m, "PROMPT", []):
            if re.search(when, q) and not re.search(must, q):
                self.err("G6", f"{at}: 지문만으로 답이 갈림 ({why})")
        for when, pat, why in getattr(self.m, "RIVAL", []):
            for c in wrong:
                if re.search(when, q) and re.search(pat, c):
                    self.err("G6", f"{at}: 틀린 보기 '{c}' 도 맞는 말이 됨 ({why})")

    def terms(self, at, text):
        """교재 이름 대신 옛 이름을 쓴 자리. 괄호 속에 함께 적은 이름과 R 출력은 괜찮다."""
        text = re.sub(r"\[\[code:.*?\]\]", "", text, flags=re.S)
        text = re.sub(r"\([^()]*\)", "", text)
        for pat, name, page in getattr(self.m, "TERMS", []):
            if m := re.search(pat, text):
                self.err("G6", f"{at}: 옛 이름 '{m[0]}' 대신 '{name}' ({page})")

    # ── 글 속 숫자 ──────────────────────────────────────────
    def marked(self, at, text):
        """값 표시가 있는 부분은 비교하고, 없는 부분에 검정 숫자가 있으면 알린다."""
        pos = 0
        for m in re.finditer(r"<!-- 값: (\S+)([^>]*)-->(.*?)(<!-- /값 -->|(?=<!-- 값: )|\Z)", text, re.S):
            self.outside(at, text[pos:m.start()])
            pos = m.end()
            if not m[4]:
                self.err("G6", f"{at}: 값 표시 {m[1]} 가 닫히지 않음")
            if m[1] == "없음":
                if not m[2].strip():
                    self.err("G6", f"{at}: '값: 없음' 에 이유가 없음")
            else:
                self.numbers(at, m[1], m[3])
        self.outside(at, text[pos:])

    def outside(self, at, text):
        for line in text.splitlines():
            if self.has_numbers(line):
                self.err("G6", f"{at}: 값 표시 밖의 숫자 '{line.strip()[:60]}'")

    @staticmethod
    def has_numbers(text):
        for m in re.finditer(rf"{RESULT_WORDS}(?:은|는|이|가)?\s*(?:[=≈]|(?<=[은는이가])\s)\s*[^\n]*?{N}", text):
            if not m[0].startswith("p") or not re.match(r"\s*(이면|면|일 때|이라면|보다)", text[m.end():]):
                return True
        return bool(re.search(rf"(?:신뢰구간|CI)[^\n\d−-]{{0,12}}{N}\s*(?:,|~|–|에서|부터)\s*{N}", text))

    def numbers(self, at, res, text):
        if res not in self.results:
            return self.err("G6", f"{at}: RESULTS 에 없는 이름 {res}")
        t, r = self.truth[res], self.results[res]
        labels = {n: re.escape(lab) for n, (lab, _) in r.get("extra", {}).items()}
        said = [lab for lab, _ in r.get("extra", {}).values()]
        if t["stat"]:
            labels[t["stat"]] = STAT.get(t["stat"], re.escape(t["stat"]))
        labels |= {"df": "(?:(?<!num )(?<!denom )df|자유도)", "p": r"p(?:-value|-?값)?", "lo": "하한", "hi": "상한"}
        for sent in re.split(r"(?<=[가-힣)\d])\.\s+|\n", text):
            if WRONG.search(sent):
                self.skipped += self.has_numbers(sent)
                continue
            for n, lab in labels.items():
                for m in re.finditer(rf"(?<![A-Za-z가-힣])(?P<lab>{lab})(?:은|는|이|가)?\s*(?:([=≈<>])|(?<=[은는이가])\s)\s*([^,;|\n]*)", sent):
                    if any(len(x) > len(m["lab"]) and sent[:m.end("lab")].endswith(x) for x in said):
                        continue                          # '연령의 평균' 이 '999를 넣은 연령의 평균' 의 끝부분이면 긴 이름표의 값이다
                    self.one(at, res, n, m[2] or "=", m[3])
            for m in re.finditer(rf"(?:신뢰구간|CI)[^\n\d−-]{{0,12}}({N})\s*(?:,|~|–|에서|부터)\s*({N})", sent):
                self.compare("G6", at, res, "lo", m[1])
                self.compare("G6", at, res, "hi", m[2])
            for m in re.finditer(r"(단측|양측)[^.\n]{0,12}?(?<![A-Za-z])p(?:-value|-?값)?(?:은|는)?\s*[=≈<>]", sent):
                if t["side"] and (m[1] == "양측") != (t["side"] == "two.sided"):
                    self.err("G6", f"{at}: {res} 는 {'양측' if t['side'] == 'two.sided' else '단측'}인데 글은 {m[1]} p")

    def one(self, at, res, n, op, tail):
        """'= (22 − 14) ÷ 2.83 = 2.83' 처럼 이어지면 마지막 값을 읽는다."""
        pure = [m[1] for part in re.split("[=≈]", tail)
                if (m := re.match(rf"\s*\**({N})\**(?!\s*[+−×÷/*^√(]|\s+-\s|[\d.]*\d)", part))]
        if not pure:
            if re.search(r"\d", tail):
                self.notes.append(f"{at}: {res} {n} 값을 읽지 못함 '{tail.strip()[:40]}'")
        elif op in "<>":
            if re.match(rf"\s*{N}\s*(이면|면|일 때|이라면|보다)", tail):
                return                                    # 판정 기준이지 결과가 아님
            v = self.truth[res]["vals"].get(n)
            if v is not None and not (v < num(pure[0]) if op == "<" else v > num(pure[0])):
                self.err("G6", f"{at}: {res} {n} {op} {pure[0]} 이라는데 R 은 {v:.5g}")
        else:
            self.compare("G6", at, res, n, pure[-1])

    def compare(self, gate, at, res, n, said):
        if res not in self.results:
            return self.err(gate, f"{at}: RESULTS 에 없는 이름 {res}")
        v = self.truth[res]["vals"].get(n)
        if v is None:
            return self.err(gate, f"{at}: {res} 에 {n} 값이 없음")
        if not re.fullmatch(N, said.strip()):
            return self.err(gate, f"{at}: {res} {n} 을 숫자로 읽지 못함 '{said}'")
        if not close(said.strip(), v):
            why = ""
            if n == "p" and self.truth[res]["side"] and (close(said.strip(), v / 2) or close(said.strip(), min(1, v * 2))):
                why = " (단측·양측이 뒤바뀜)"
            self.err(gate, f"{at}: {res} {n} = {said}, R 은 {v:.5g}{why}")

    def blocks(self, at, codes, have):
        for code in codes:
            if OUTPUT.search(code):
                for line in code.splitlines():
                    s = line.strip()
                    if s and not s.startswith((">", "+", "...", "…")) and s not in have:
                        self.err("G6", f"{at}: 실제 R 출력에 없는 줄 '{s[:60]}'")
                        break

    def run(self, gates=GATES):
        for g in gates:
            getattr(self, g)()
        return self.bad


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in I.MAP or set(sys.argv[2:]) - set(GATES):
        sys.exit(__doc__)
    gates = sys.argv[2:] or GATES
    b = Bundle(sys.argv[1])
    b.run(gates)
    for x in b.notes:
        print("  ·", x)
    for x in b.bad:
        print("  ✗", x)
    for g in gates:
        n = sum(x.startswith(g) for x in b.bad)
        print(f"{b.name} {g}: " + (f"✗ {n}" if n else "✅"))
    sys.exit(1 if b.bad else 0)


if __name__ == "__main__":
    main()
