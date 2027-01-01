#!/usr/bin/env python3
"""시트 만들기: 틀의 빈자리를 R 값·R 출력·자료·근거표로 채운다. 숫자와 R 출력을 손으로 쓰지 않기 위한 것이다.

사용: python3 tools/biostat/sheet.py M8 [시트|수업]     (안 쓰면 틀이 있는 것 모두). 문제가 있으면 저장하지 않고 종료코드 1.
  bundles/<묶음>_시트.md → ~/study/system/읽기/pharm_statistics/<묶음>_<이름>/시트.md   이름은 bundles/<묶음>.py 의 NAME
  bundles/<묶음>_수업.md → ~/study/system/수업재료/의약통계/<묶음>.md

틀에 쓰는 빈자리
  {{welch.t:2}}        RESULTS 의 welch 를 R 로 계산한 t, 소수 2자리 (extra 의 이름도 됨). 반올림해 0이 되는 p 는 "p < 0.001" 로 직접 쓴다.
  {{R t.test(a, b)}}   <묶음>.Rout 에서 그 명령 줄과 바로 뒤의 출력 (``` 안에 둔다)
  {{자료}}             DATA 를 군마다 한 줄로. {{자료 짝}} 은 대상마다 한 칸인 표. 군 이름은 LABELS = {"drug": "신약군"}
  {{자료 연습1}}       LESSON_DATA 의 연습1 을 군마다 한 줄로. {{자료 연습1 짝}} 도 됨
  {{표 표본 1}}         <묶음>.py 의 TABLES["표본 1"] (첫 줄이 머리인 줄 목록, DATA 에서 계산해 둔 것)
  {{파일 bp.csv}}      FILES 의 표를 그 이름의 파일로 만드는 R 명령 (```r 안에 둔다)
  {{쪽 합동분산}}      FACTS 의 쪽수.   {{뜻 합동분산}}  FACTS 의 say
값을 쓰는 곳은 check_bundle.py 의 <!-- 값: 이름 --> … <!-- /값 --> 로 감싼다.
수업 재료의 절: LESSON 순서대로 (검정이 없는 묶음은 마지막 절이 '어떤 자료, 왜?'). '### ' 로 시작하는 메시지마다 '#### 보낼 것', '#### 정답', '#### 채점 기준' 이 차 있어야 한다. '왜?' 절은 보낼 것의 번호마다 채점 기준에 'n번' 줄이 있어야 한다.
시트의 절: SECTIONS 순서대로. 손계산 예제에 ①–⑥ 이 모두 있어야 한다. 검정이 있는 묶음은 검정 카드에 ①–⑨ 줄이 있고, 검정이 없는 묶음(side 없음)은 그 절이 공식 카드나 함수 카드다.
"""
import re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

KINDS = ["시트", "수업"]
SECTIONS = ["전체 구조", "원리", "손계산 예제", "검정 카드", "R 출력 읽기", "헷갈리는 짝"]
CARDS = ["공식 카드", "함수 카드"]      # 검정이 없는 묶음의 카드
LESSON = ["전체 구조", "상황 비교", "예제와 문제", "왜?", "완성 문제와 혼자 풀기", "빈칸, 질문, 서술", "틀리기 쉬운 해석", "어떤 검정, 왜?"]
LESSON_LAST = "어떤 자료, 왜?"          # 검정이 없는 묶음의 마지막 절


def template(b, kind):
    return b.dir / f"{b.name}_{kind}.md"


def target(b, kind):
    if kind == "수업":
        return b.system / f"수업재료/의약통계/{b.name}.md"
    root = b.system / "읽기/pharm_statistics"
    return next(iter(sorted(root.glob(f"{b.name}_*"))), root / f"{b.name}_{getattr(b.m, 'NAME', '').replace(',', '').replace(' ', '_')}") / "시트.md"


def r_block(b, cmd):
    """Rout 에서 '> cmd' 로 시작하는 덩어리 (다음 '> ' 앞까지)."""
    lines = (b.dir / f"{b.name}.Rout").read_text(encoding="utf-8").splitlines()
    at = [i for i, x in enumerate(lines) if x.strip() == f"> {cmd}"]
    if len(at) != 1:
        raise ValueError(f"R 출력에 이 명령이 {len(at)}번 나옴")
    end = next((i for i in range(at[0] + 1, len(lines)) if re.match(r">( |$)", lines[i])), len(lines))
    return "\n".join(lines[at[0]:end]).rstrip()


def all_data(m):
    """R 에 넣을 자료 전부. 같은 변수 이름을 두 번 쓰면 앞의 것이 덮이므로 막는다."""
    out = {}
    for d in (getattr(m, "DATA", {}), getattr(m, "DECK_DATA", {}), *getattr(m, "LESSON_DATA", {}).values()):
        if set(d) & set(out):
            raise ValueError(f"자료 이름이 겹침: {set(d) & set(out)}")
        out |= d
    return out


def data_table(b, data, paired):
    names = getattr(b.m, "LABELS", {})
    width = max(map(len, data.values()))
    if paired and len({len(v) for v in data.values()}) > 1:
        raise ValueError("군마다 개수가 달라 짝지을 수 없음")
    head = ["대상", *map(str, range(1, width + 1))] if paired else ["군", "n", "값"]
    rows = [[names.get(k, k), *map(str, v)] if paired else [names.get(k, k), str(len(v)), ", ".join(map(str, v))]
            for k, v in data.items()]
    return "\n".join("| " + " | ".join(r) + " |" for r in [head, ["---"] * len(head), *rows])


def fill(b, token):
    word, _, rest = token.partition(" ")
    if word == "자료":
        which = rest.removesuffix("짝").strip()
        return data_table(b, b.m.LESSON_DATA[which] if which else b.m.DATA, rest.endswith("짝"))
    if word == "표" and rest:
        head, *rows = b.m.TABLES[rest]
        if any(len(x) != len(head) for x in rows):
            raise ValueError("줄마다 칸 수가 다름")
        return "\n".join("| " + " | ".join(map(str, x)) + " |" for x in [head, ["---"] * len(head), *rows])
    if word == "파일" and rest:
        rows = "\n".join(",".join(map(str, x)) for x in b.m.FILES[rest])
        return f'writeLines("{rows}", "{rest}")'
    if word == "R" and rest:
        return r_block(b, rest)
    if word in ("쪽", "뜻") and rest:
        hit = [f for f in b.m.FACTS if f["term"] == rest]
        if len(hit) != 1:
            raise ValueError(f"FACTS 에 '{rest}' 가 {len(hit)}개")
        return hit[0]["page" if word == "쪽" else "say"]
    m = re.fullmatch(r"(\w+)\.([\w-]+):(\d)", token)
    if not m:
        raise ValueError("모르는 빈자리")
    v = b.truth[m[1]]["vals"][m[2]]
    s = f"{v:.{m[3]}f}"
    if float(s) == 0 and v:
        raise ValueError(f"반올림하면 0 (R 은 {v:.3g})")
    return s.replace("-", "−")


def has_tests(b):
    return any(r.get("side") for r in b.results.values())


def structure(b, text):
    """시트의 절 순서와 ①–⑥, 카드 ①–⑨."""
    parts = re.split(r"^## +(?:\d+\. *)?(.+?) *$", text, flags=re.M)
    heads, body = parts[1::2], dict(zip(parts[1::2], parts[2::2]))
    tests = has_tests(b)
    card = "검정 카드" if tests else next((h for h in heads if h in CARDS), CARDS[0])
    want = [card if s == "검정 카드" else s for s in SECTIONS]
    bad = [f"'{s}' 절이 없음" for s in want if s not in heads]
    if not bad and [h for h in heads if h in want] != want:
        bad.append("절 순서가 다름: " + " → ".join(heads))
    bad += [f"손계산 예제에 {c} 가 없음" for c in "①②③④⑤⑥" if c not in body.get("손계산 예제", c)]
    if tests:
        bad += [f"검정 카드에 {c} 줄이 없거나 비어 있음" for c in "①②③④⑤⑥⑦⑧⑨"
                if "검정 카드" in body and not re.search(rf"^\| *{c}[^|\n]*\| *[^|\s][^\n]*$", body["검정 카드"], re.M)]
    return bad


def lesson(b, text):
    """수업 재료의 절 순서와, 메시지마다 보낼 것·정답·채점 기준."""
    parts = re.split(r"^## +(?:\d+\. *)?(.+?) *$", text, flags=re.M)
    heads = parts[1::2]
    want = LESSON if has_tests(b) else [*LESSON[:-1], LESSON_LAST]
    bad = [f"'{s}' 절이 없음" for s in want if s not in heads]
    if not bad and [h for h in heads if h in want] != want:
        bad.append("절 순서가 다름: " + " → ".join(heads))
    for h, body in zip(heads, parts[2::2]):
        if h not in want:
            continue
        msgs = re.split(r"^### +(.+?) *$", body, flags=re.M)
        if len(msgs) < 3:
            bad.append(f"'{h}' 절에 메시지가 없음")
        for name, m in zip(msgs[1::2], msgs[2::2]):
            for part in ("보낼 것", "정답", "채점 기준"):
                if not re.search(rf"^#### {part} *\n+(?!#)\S", m, re.M):
                    bad.append(f"'{name}' 에 {part} 이 없거나 비어 있음")
            if h == "왜?":
                part = dict(re.findall(r"^#### (.+?) *\n(.*?)(?=^#### |\Z)", m, re.M | re.S))
                for n in re.findall(r"^(\d+)\. ", part.get("보낼 것", ""), re.M):
                    if not re.search(rf"(?<!\d){n}번", part.get("채점 기준", "")):
                        bad.append(f"'{name}' 의 {n}번에 채점 기준이 없음 (까닭이 여럿일 수 있어 어디까지 맞는지 적을 것)")
    return bad


def render(b, kind):
    """(채운 글, 문제 목록)"""
    bad = []

    def one(m):
        try:
            return fill(b, m[1].strip())
        except (ValueError, KeyError, AttributeError, FileNotFoundError) as e:
            bad.append(f"{m[0]}: " + (f"없는 이름 {e}" if isinstance(e, KeyError) else str(e)))
            return m[0]
    text = re.sub(r"\{\{(.+?)\}\}", one, template(b, kind).read_text(encoding="utf-8"))
    if kind == "시트":
        bad += structure(b, text)
    else:
        bad += lesson(b, text)
    for src in re.findall(r"!\[[^\]]*\]\(([^)\s]+)\)", text):
        if "://" not in src and not (target(b, kind).parent / src).exists():
            bad.append(f"그림 파일 없음 {src}")
    return text, [f"{template(b, kind).name}: {x}" for x in bad]


def check(b):
    """결과물이 틀에서 만든 그대로인가 (check_bundle G6)."""
    out = []
    for kind in KINDS:
        if not template(b, kind).exists():
            out.append(f"{template(b, kind).name} 없음")
            continue
        text, bad = render(b, kind)
        out += bad
        p = target(b, kind)
        if p.exists() and p.read_text(encoding="utf-8") != text:
            out.append(f"{p.name}: 틀에서 만든 것과 다름 (sheet.py 다시 돌리기)")
    return out


def main():
    from check_bundle import Bundle
    import inventory as I
    if len(sys.argv) not in (2, 3) or sys.argv[1] not in I.MAP or set(sys.argv[2:]) - set(KINDS):
        sys.exit(__doc__)
    if not (Path(__file__).parent / f"bundles/{sys.argv[1]}.py").exists():
        sys.exit(f"bundles/{sys.argv[1]}.py 가 아직 없음 (근거표 단계에서 만든다)")
    b = Bundle(sys.argv[1])
    kinds = sys.argv[2:] or [k for k in KINDS if template(b, k).exists()]
    if not kinds:
        sys.exit(f"틀이 없음: {template(b, '시트')}")
    if "시트" in kinds and not getattr(b.m, "NAME", ""):
        sys.exit(f"bundles/{b.name}.py 에 NAME 이 없음")
    fails = 0
    for kind in kinds:
        text, bad = render(b, kind) if template(b, kind).exists() else ("", [f"{template(b, kind).name} 없음"])
        for x in bad:
            print("  ✗", x)
        fails += bool(bad)
        if not bad:
            p = target(b, kind)
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text, encoding="utf-8")
            print(f"{b.name} {kind} → {p}")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
