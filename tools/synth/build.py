#!/usr/bin/env python3
"""테마 데이터 하나 → 퀴즈 덱(회전별 20문항) · 그리기 덱 · 지도 · 공부 기록 · 문제지/정답지 PDF.

~/study/.tools/venv/bin/python tools/synth/build.py T02 [--sheet 폴더]
검사(check.py G1, map.check, 아래 check_items)에서 하나라도 걸리면 아무것도 쓰지 않는다.
회전: 1 각인 ①② → 2 구별 ③⑥⑦ → 3 적용 ④⑤. 문항 id 는 tools/synth/ids/<테마>.json 에 남겨,
데이터를 고쳐 다시 만들어도 사용자의 풀이 기록이 다른 문항에 붙지 않는다. 지운 문항의 번호는 다시 쓰지 않는다.
"""
import argparse, json, random, re, shutil, subprocess, sys, tempfile, zlib
from pathlib import Path

from rdkit import Chem, RDLogger

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import map as tmap, mech, pdf  # noqa: E402
from check import check_theme  # noqa: E402
from schema import AXES, load  # noqa: E402

RDLogger.DisableLog("rdApp.*")
AXIS = dict(zip(AXES, ("변환", "시약", "조건", "입체", "한계", "헷갈리는 짝", "개념")))
ROUND = {"①": 1, "②": 1, "③": 2, "⑥": 2, "⑦": 2, "④": 3, "⑤": 3}
RNAME = {1: "각인", 2: "구별", 3: "적용"}
SUBJECT, GROUP, SIZE = "의약품합성학", "4장 친핵성 치환", 20
TAG = re.compile(r"\[\[(smi|rxn):(.+?)\]\](?!\])")
SHEETS = Path.home() / "study/system/읽기/drug_synthesis"


def seed(s):
    return random.Random(zlib.crc32(s.encode()))


def page(p):
    return p if not p or "교재" in p else f"교재 {p}쪽"


# ── 문항 ──
def concept_items(t):
    """개념마다 '옳은 것'·'옳지 않은 것' 한 문항씩. 나머지 보기는 다른 개념에서, 되도록 안 겹치게 고른다."""
    cs, out, seen = t["concepts"], [], []
    if len(cs) < 5:
        return out
    for kind, good, bad, ask in (("T", "true", "false", "옳은 설명은?"), ("F", "false", "true", "옳지 않은 설명은?")):
        for c in cs:
            r = seed(f"{t['id']}-{c['id']}{kind}")
            rest = [x["id"] for x in cs if x is not c]
            tries = [frozenset(r.sample(rest, 4)) for _ in range(60)]
            pick = min(tries, key=lambda s: max([len(s & o) for k, o in seen if k == kind] or [0]))
            seen.append((kind, pick))
            others = [x for x in cs if x["id"] in pick]
            # 옳은 것 문제의 오답은 틀린 문장이므로 왜 틀렸는지, 반대 문제의 오답은 옳은 문장이므로 그대로 옳다고 적는다
            out.append(dict(src=f"{c['id']}{kind}", axis="⑦", ask=ask, answer=c[good],
                            wrong=[(x[bad], x["why"] if kind == "T" else "옳은 설명") for x in others],
                            why=c["why"], page=c["page"], key="" if kind == "T" else c["true"], concept=c["id"], auto=True))
    return out


def items(t):
    keys = {c["id"]: c["true"] for c in t["concepts"]}
    out = [dict(src=f["id"], axis=f["axis"], ask=f["ask"], answer=f["answer"], wrong=f["wrong"], why=f["why"],
                page=f["page"], key=keys.get(f["concept"], ""), concept=f["concept"], reaction=f["reaction"], auto=False) for f in t["facts"]]
    return sorted(out + concept_items(t), key=lambda q: AXES.index(q["axis"]))


def smiles(s):
    """글 안의 분자들 → 표준 SMILES 목록."""
    out = []
    for kind, v in TAG.findall(s):
        for p in [v] if kind == "smi" else re.split(r">>?|\.", v.split("|")[0]):
            if p.strip() and p.strip() != "?":
                m = Chem.MolFromSmiles(p.strip())
                out.append(Chem.MolToSmiles(m) if m else None)
    return out


def same_key(s):
    """보기 비교용: 구조는 표준 SMILES, 글은 공백을 뺀 글자."""
    return (re.sub(r"\s", "", TAG.sub("", s)), tuple(map(str, smiles(s))))


def flat_key(s):
    return (same_key(s)[0], tuple(x and Chem.MolToSmiles(Chem.MolFromSmiles(x), isomericSmiles=False) for x in smiles(s)))


def centres(s):
    return sum(x.count("@") + x.count("/") + x.count("\\") > 0 for x in smiles(s) if x)


def big_rings(s):
    """9원 이상 고리에 이중결합·방향족 결합이 든 분자. SMILES 조각을 이을 때 고리 번호가 겹치면 이렇게 된다 (크라운 에터는 걸리지 않는다)."""
    out = []
    for x in filter(None, smiles(s)):
        m = Chem.MolFromSmiles(x)
        if any(len(r) >= 9 and any(m.GetBondWithIdx(b).GetBondTypeAsDouble() > 1 for b in r) for r in m.GetRingInfo().BondRings()):
            out.append(x)
    return out


def hidden_reagent(r, q):
    """생성물을 묻는 반응식에서 빠졌는데 해설 첫 줄이 쓰는 시약 (책 반응 r 의 시약·조건 가운데)."""
    if not r or ">>?" not in q["ask"]:
        return []
    names = {x for x in re.split(r"[,\s()]+|ii?\)", f"{r['reagent']} {r['cond']}") if re.match(r"[A-Zp(]", x) and len(x) > 2 and x[-1] not in "⁺⁻"}      # NaOCH₃ 와 CH₃O⁻ 는 같은 것
    return sorted(x for x in names if x in TAG.sub("", q["why"]) and x not in q["ask"] + q["answer"])


def bad_scheme(s):
    """반응식에서 화살표 글자가 SMILES 그대로인 것(C1CO1), 위아래에 두 번 적힌 것, 홀로 크게 그려지는 이온(K⁺)."""
    for v in [v for k, v in TAG.findall(s) if k == "rxn"]:
        eqn, *labels = v.split("|")
        part = [{re.sub(r"^i+\)\s*", "", x).strip() for x in re.split(r",\s*|\s+(?=i+\))", l)} - {""} for l in labels]
        for x in sorted(part[0] & part[1]) if len(part) > 1 else ():
            yield f"화살표 위아래에 같은 것이 두 번: {x}"
        for x in re.split(r",\s*|\s+", " ".join(labels)):
            if re.search(r"[(=\[]|[A-Za-z]\d|^[CNO]{3,}$", x) and Chem.MolFromSmiles(x):
                yield f"화살표 글자가 SMILES 다, 이름으로 쓴다: {x}"
        for x in re.split(r">>|\.", eqn):
            m = Chem.MolFromSmiles(x) if x not in ("", "?") else None
            if m and m.GetNumAtoms() == 1 and m.GetAtomWithIdx(0).GetFormalCharge():
                yield f"홀로 그려지는 이온, 염은 시약 이름으로 쓴다: {x}"


def check_items(t, qs):
    out, sets, rx = [], {}, {r["id"]: r for r in t["reactions"]}
    book = {Chem.MolToSmiles(m) for r in t["reactions"] for k in ("start", "product") for p in r[k].split(".") if (m := Chem.MolFromSmiles(p))}
    ids = {c["id"] for c in t["concepts"]}
    for q in qs:
        say = lambda e: out.append(f"{q['src']}: {e}")
        opts = [q["answer"]] + [w for w, _ in q["wrong"]]
        texts = [q["ask"], q["why"], *opts, *(m for _, m in q["wrong"])]
        if None in sum(map(smiles, texts), []):
            say("SMILES 오류")
            continue
        for x in sorted({x for s in texts for x in big_rings(s)} - book):
            say(f"고리 번호가 겹쳐 생긴 큰 고리로 보인다: {x}")
        for e in sorted({e for x in texts for e in bad_scheme(x)}):
            say(e)
        for x in hidden_reagent(rx.get(q.get("reaction")), q):
            say(f"해설이 쓰는 시약 {x} 가 질문의 반응식에 없다")
        if not 3 <= len(q["wrong"]) <= 4:
            say(f"오답이 {len(q['wrong'])}개 (3~4개)")
        if len({same_key(o) for o in opts}) < len(opts):
            say("같은 보기가 둘 있다")
        for w in opts[1:]:
            if smiles(w) and flat_key(w) == flat_key(q["answer"]) and centres(w) != centres(q["answer"]):
                say(f"입체 표시만 빠진 보기라 정답이 둘일 수 있다: {w}")
        if not all(m.strip() for _, m in q["wrong"]):
            say("노리는 오해가 빈 오답")
        if not q["why"].strip() or not q["page"]:
            say("까닭이나 쪽(책에 없으면 '교재에 없음')이 비었다")
        if not q["auto"] and q["concept"] and q["concept"] not in ids:
            say(f"개념 {q['concept']} 가 없다")
        ans_smi, ask_smi = smiles(q["answer"]), smiles(q["ask"])
        plain = TAG.sub("", q["answer"]).strip()
        if (ans_smi and set(ans_smi) <= set(ask_smi)) or (not ans_smi and len(plain) > 1 and plain in q["ask"]):
            say("질문에 정답이 드러난다")
        if not ans_smi:
            a, w = len(plain), max((len(o) for o in opts[1:]), default=0)
            if a >= 1.4 * w and a - w >= 8:
                say(f"정답만 길다 ({a}자, 오답 최대 {w}자)")
        if any("**" in x or "정련" in x or re.search(r"(^|\s)(너는|네가|너의)\s", x) for x in texts):
            say("쓰지 않는 글자(**, 정련, 너)")
        ws = frozenset(same_key(w) for w, _ in q["wrong"])
        for o, (oc, os_) in sets.items():
            if ws == os_:
                say(f"오답 묶음이 {o} 와 똑같다")
            elif not q["auto"] and q["concept"] and q["concept"] == oc and len(ws & os_) > len(ws) / 2:
                say(f"같은 개념의 {o} 와 오답이 절반 넘게 겹친다")
        sets[q["src"]] = (q["concept"], ws)
    return out


def question(t, q, qid):
    opts = [w for w, _ in q["wrong"]]
    r = seed(f"{t['id']}-{q['src']}")
    r.shuffle(opts)
    opts.insert(r.randrange(len(opts) + 1), q["answer"])
    exp = [q["why"]] + [f"· {w} → {m}" for w, m in q["wrong"]]
    if q["key"]:
        exp.append(f"핵심: {q['key']}")
    exp.append(f"({page(q['page'])})")
    return dict(id=qid, question=f"[{t['name']} · {AXIS[q['axis']]}] {q['ask']}", choices=opts, answer=q["answer"],
                explanation="\n".join(exp))


def place(ids, rnd, srcs):
    """{덱 번호: [(src, id)]}. 이미 있던 문항은 제자리, 새 문항은 자리가 남은 덱부터.

    남는 문항이 5개 미만이면 토막 덱을 만들지 않고 앞 덱들에 나누어 넣는다 (덱 하나는 최대 SIZE+4)."""
    old = ids.setdefault(str(rnd), {})
    cap = SIZE
    if len(srcs) > SIZE and 0 < len(srcs) % SIZE < 5:
        cap = -(-len(srcs) // (len(srcs) // SIZE))
    decks = {}
    for s in srcs:
        if s in old:
            decks.setdefault(old[s][0], []).append(s)
    for s in srcs:
        if s not in old:
            d = next(n for n in range(1, 999) if len(decks.get(n, [])) < cap)
            old[s] = [d, max([i for n, i in old.values() if n == d] or [0]) + 1]
            decks.setdefault(d, []).append(s)
    return {d: sorted(decks[d], key=srcs.index) for d in sorted(decks)}


def draw_deck(t, img):
    """그리기 덱: 문제 그림 → 종이에 그림 → 해설. 힌트 = 빈칸 그림."""
    pic = lambda m, tail, alt: f"[[img:{img}/{m['id']}_{tail}.webp|{alt}]]"
    qs = []
    for m in t["mechanisms"]:
        n = range(1, len(m["steps"]) + 1)
        qs.append(dict(type="selfcheck",
                       question=f"[{t['name']} · 그리기] 종이에 단계마다 중간체와 굽은 화살표를 그린 뒤 정답을 보세요.\n{pic(m, 'q', m['title'])}",
                       hint="화살표만 빠진 그림입니다. 굽은 화살표를 채워 보세요.\n" + "\n".join(pic(m, f"b{k}", f"{k}단계 빈칸") for k in n),
                       hintLabel="💡 막히면 빈칸 그림 보기 (H)",
                       answer="\n".join(pic(m, f"a{k}", f"{k}단계 해설") for k in n),
                       # 앱은 정답 칸의 줄바꿈을 합치므로 글은 설명 칸에 (그림 속 글은 폰에서 작다)
                       explanation="\n".join([*(line for k, s in zip(n, m["steps"]) for line in
                                                [f"{k}단계. {s['title']}", *(f"· {pre}{s[f]}" for f, pre, _ in mech.LINES if s[f])]),
                                              *([mech.ALSO + m["also"]] if m["also"] else []),
                                              *([m["source"]] if m["source"] else [])])))
    return qs


def sheet(t, folder, pics, principle):
    """공부 기록 md: 원리 → 지도 → 비교표 → 메커니즘 해설."""
    out = [f"# {t['id']} {t['name']}", "", f"교재 {t['section']}절 · {t['pages']}쪽", ""]
    if principle:
        out += [principle.strip(), ""]
    if t.get("cells"):
        out += ["## 지도", "", "![지도](그림/지도.png)", ""]
    for c in t.get("compare", []):
        out += [f"## {c['title']}", "", "| " + " | ".join(c["cols"]) + " |", "|" + "---|" * len(c["cols"])]
        out += ["| " + " | ".join(r) + " |" for r in c["rows"]] + [""]
    if pics:
        out += ["## 메커니즘", ""]
    for m in t["mechanisms"]:
        out += [f"### {m['title']}", ""]
        out += [f"![{k}단계](그림/{m['id']}_s{k}.png)\n" for k in range(1, len(m["steps"]) + 1)]
    (folder / f"{folder.name}.md").write_text("\n".join(out).rstrip() + "\n", encoding="utf-8")


def dump(path, d, indent):
    path.write_text(json.dumps(d, ensure_ascii=False, indent=indent) + "\n", encoding="utf-8")


LETTER = re.compile(r"\([A-Z]\)(?![-A-Za-z0-9₀-₉])|중간체 [A-Z](?![A-Za-z])|(?<![A-Za-z0-9⁺·-])(?<!omycin )A(?=[가는를와의로)]|$| )")


WORDS = {"물층": "수층", "브로마이드": "브로민화물", "클로라이드": "염화물", "아이오다이드": "아이오딘화물", "플루오라이드": "플루오린화물", "할라이드": "할로젠화물",
         "알콕사이드": "alkoxide", "벤조산": "benzoic acid", "에테르": "ether", "부톡사이드": "butoxide", "클로로에탄올": "chloroethanol", "벤즈하이드릴": "benzhydryl", "옥소늄": "oxonium"}


def shown(t, principle=""):
    """사람이 읽는 글 전부. note·warn 은 안 보이는 글이라 뺀다."""
    def texts(x):
        if isinstance(x, str):
            yield x
        elif isinstance(x, (list, tuple, dict)):
            for y in ([v for k, v in x.items() if k != "smi"] if isinstance(x, dict) else x):
                yield from texts(y)
    return [principle, *texts([t.get(k, ()) for k in ("mechanisms", "compare", "facts", "concepts", "cells", "cards")])]


def book_letters(t, principle=""):
    """책 그림에만 있는 기호(중간체 A, (A))는 그 그림을 못 보는 사람에게 뜻이 없고 서로 겹친다. 이름으로 쓴다."""
    bad = [(m, s) for s in shown(t, principle) for m in LETTER.finditer(TAG.sub("", s)) if m.group() not in ("(R)", "(S)", "(E)", "(Z)")]
    return [f"책 그림 기호 '{m.group()}' 를 이름으로 바꿀 것: {TAG.sub('', s)[max(0, m.start() - 20):m.end() + 10]}" for m, s in bad]


INNER = re.compile(r"(?<![0-9A-Za-z])(?:T\d\d-)?[mr]\d\d(?![0-9A-Za-z])|확인할_것|안한것|p\d{3}[ab]?_fig\d*|본문을 읽음")


def inner_names(t, principle=""):
    """우리 파일 안의 번호(m02, r19)와 파일 이름은 보는 사람에게 뜻이 없다. 그림에 들어가는 글의 백틱은 글자 그대로 찍힌다."""
    texts = [TAG.sub("", s) for s in shown(t, principle) if not re.fullmatch(r"(T\d\d-)?[a-z]+\d+", s)]
    bad = [f"내부 이름 '{m.group()}': {s[max(0, m.start() - 20):m.end() + 10]}" for s in texts for m in INNER.finditer(s)]
    return bad + [f"그림 글의 백틱: {s[:40]}" for s in shown({"mechanisms": t["mechanisms"]}) if "`" in s]


def words(t, principle=""):
    """시트와 덱이 같은 것을 다른 말로 부르지 않게 책의 표기 하나로 쓴다."""
    return [f"용어 '{w}' → 책 표기 '{good}': {s[max(0, s.index(w) - 20):s.index(w) + 15]}" for s in shown(t, principle) for w, good in WORDS.items() if w in s]


def not_taught(t, principle):
    """② 시약 문항의 정답에 든 이름이 공부 기록(원리·지도·비교표·메커니즘)에 한 번도 안 나오면 배울 곳이 없다. 괄호 속 약자가 나오면 된 것으로 본다."""
    if not principle:
        return []
    norm = lambda s: re.sub(r"[\s\-–−⁺⁻]", "", s).lower()
    have = norm("\n".join(shown({k: t.get(k, ()) for k in ("mechanisms", "compare", "cells")}, principle)))
    out = []
    for f in t["facts"]:
        a = TAG.sub("", f["answer"])
        if f["axis"] != "②" or any(norm(x) in have for x in re.findall(r"\(([A-Z]{3,})\)", a)):
            continue
        miss = [w for w in re.findall(r"[A-Za-z(][A-Za-z0-9₀-₉()⁺⁻\-–]*", a) if len(norm(w)) > 1 and norm(w) not in have]
        out += [f"{f['id']}: 정답 '{w}' 가 공부 기록에 없다 — 원리 글에 적는다" for w in miss]
    return out


def errors(t, principle=""):
    bad_len = [f"비교표 {c['title']}: 칸 수가 다른 줄" for c in t.get("compare", []) if any(len(r) != len(c["cols"]) for r in c["rows"])]
    bad_axis = [f"{f['id']}: 없는 축 {f['axis']}" for f in t["facts"] if f["axis"] not in ROUND]
    bad_card = [f"구조 모음 {n}: 원리 글에 없는 그림" for n in t.get("cards", {}) if f"(그림/{n}.png)" not in principle]
    bad_card += [f"원리 글: 없는 그림 {n}" for n in re.findall(r"\(그림/(.+?)\.png\)", principle) if n not in t.get("cards", {})]
    bad_card += [f"{m['id']}: 문제판에 출발물이 없다 (mech 의 start 에 이름표를 적는다)" for m in t["mechanisms"]
                 if not m["start"] and all(d["reagent"] for d in m["steps"][0]["left"])]
    bad_card += [f"{m['id']}: start '{m['start']}' 와 같은 이름표의 반응물이 없다" for m in t["mechanisms"]
                 if m["start"] and m["start"] not in {d["label"] for s in m["steps"] for d in s["left"]}]
    bad_card += [f"{m['id']}: 제목이 문장이다 '{m['title']}' — 문제판에 답이 드러난다. 무엇을 하는 반응인지만 적는다"
                 for m in t["mechanisms"] if re.search(r"다(?=$|[:,()])", m["title"].replace(" ", ""))]
    if principle and not principle.startswith("## 원리"):
        bad_card.append("원리 글: '## 원리' 로 시작해야 한다 (제목과 쪽은 build 가 넣는다)")
    return bad_axis or bad_card + (check_theme(t) or mech.drawn_stereo(t["mechanisms"]) + mech.steady_stereo(t["mechanisms"])) + tmap.check(t) + bad_len + book_letters(t, principle) + words(t, principle) + inner_names(t, principle) + not_taught(t, principle) + check_items(t, items(t))


def build(t, root, folder, ids_path, principle=""):
    """검사를 통과한 테마를 쓴다 → 만든 덱 경로들."""
    root, folder = Path(root), Path(folder)
    decks = root / "decks"
    img = f"drugsynth/images/{t['id']}"
    (decks / img).mkdir(parents=True, exist_ok=True)
    (folder / "그림").mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:     # 모두 그린 뒤에 바꿔 넣는다: 중간에 끊겨도 앞 그림이 남는다
        todo = []

        def keep(path, im, **kw):
            todo.append((Path(tmp) / f"{len(todo)}{path.suffix}", path))
            im.save(todo[-1][0], **kw)

        pics = mech.draw_all(t["mechanisms"])
        for m in t["mechanisms"]:
            for tail, im in pics[m["id"]].items():
                if tail[0] == "s":
                    keep(folder / "그림" / f"{m['id']}_{tail}.png", im)
                else:
                    keep(decks / img / f"{m['id']}_{tail}.webp", im, quality=88, method=6)
        for name, (title, mols) in t.get("cards", {}).items():
            keep(folder / "그림" / f"{name}.png", mech.card(title, mols))
        if t.get("cells"):
            keep(folder / "그림" / "지도.png", tmap.draw(t))
        for src, path in todo:
            shutil.copyfile(src, path)
        new = {path for _, path in todo}
        for old in [*(decks / img).glob("*.webp"), *(folder / "그림").glob("*.png")]:
            if old not in new:
                old.unlink()
    if pics:
        pdf.make([(t, pics)], folder / f"{t['id']}_문제지.pdf", folder / f"{t['id']}_정답지.pdf", f"{t['id']} {t['name']}")
    sheet(t, folder, pics, principle)

    ids = json.loads(ids_path.read_text(encoding="utf-8")) if ids_path.exists() else {}
    qs = {q["src"]: q for q in items(t)}
    made, pre = [], f"drugsynth-{t['id']}"

    def put(tail, title, questions):
        d = dict(deckId=f"{pre}-{tail}", subject=SUBJECT, group=GROUP, title=title, questions=questions)
        made.append(f"drugsynth/{t['id']}-{tail}.json")
        dump(decks / made[-1], d, 1)

    if t["mechanisms"]:
        place_ = place(ids, "draw", [m["id"] for m in t["mechanisms"]])
        draws = dict(zip([m["id"] for m in t["mechanisms"]], draw_deck(t, img)))
        for d, srcs in place_.items():
            put(f"draw-{d}", f"{t['id']} {t['name']} · 메커니즘 그리기" + (f" {d}" if len(place_) > 1 else ""),
                [dict(id=ids["draw"][s][1], **draws[s]) for s in srcs])
    for rnd in RNAME:
        srcs = [s for s, q in qs.items() if ROUND[q["axis"]] == rnd]
        for d, part in place(ids, rnd, srcs).items():
            put(f"r{rnd}-{d}", f"{t['id']} {t['name']} · {rnd}회전 {RNAME[rnd]} {d}",
                [question(t, qs[s], ids[str(rnd)][s][1]) for s in part])
            if len(part) < SIZE:
                print(f"  알림: {rnd}회전 {d}번 덱이 {len(part)}문항 (목표 {SIZE})")
    ids_path.parent.mkdir(exist_ok=True)
    dump(ids_path, ids, 1)

    for f in (decks / "drugsynth").glob(f"{t['id']}-*.json"):     # 더는 안 나오는 덱
        if f"drugsynth/{f.name}" not in made:
            f.unlink()
    index = json.loads((decks / "index.json").read_text(encoding="utf-8"))
    mine = f"drugsynth/{t['id']}-"
    rest = [p for p in index["decks"] if not p.startswith(mine)]
    synth = [i for i, p in enumerate(rest) if p.startswith("drugsynth/")]     # 앱 목록은 만든 순서가 아니라 테마 번호 순서
    at = next((i for i in synth if rest[i] > mine), synth[-1] + 1 if synth else len(rest))
    index["decks"] = rest[:at] + made + rest[at:]
    dump(decks / "index.json", index, 2)
    return made


def verify(root, made):
    """덱을 쓴 뒤 앱 쪽 검사기 두 개를 돌린다."""
    a = subprocess.run([sys.executable, str(HERE.parents[1] / ".github/scripts/check_decks.py")], cwd=root, capture_output=True, text=True)
    b = subprocess.run([sys.executable, str(Path.home() / "study/.tools/smicheck.py"), *(str(Path(root) / "decks" / p) for p in made)],
                       capture_output=True, text=True)
    print((a.stdout + a.stderr).strip(), "\nsmicheck", (b.stdout + b.stderr).strip())
    return a.returncode == 0 and b.stdout.strip() == "bad 0"


def report(made, root):
    """정답이 가장 긴 비율·정답 자리 쏠림: 사람이 볼 숫자."""
    longest = total = 0
    pos = {}
    for p in made:
        for q in json.loads((Path(root) / "decks" / p).read_text(encoding="utf-8"))["questions"]:
            if "choices" in q and not TAG.search(q["answer"]):
                total += 1
                longest += len(q["answer"]) > max(len(c) for c in q["choices"] if c != q["answer"])
            if "choices" in q:
                k = q["choices"].index(q["answer"]) + 1
                pos[k] = pos.get(k, 0) + 1
    print(f"정답이 가장 긴 문항 {longest}/{total} · 정답 자리 {dict(sorted(pos.items()))}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("theme")
    ap.add_argument("--sheet", type=Path, help="공부 기록 폴더 (기본 읽기/drug_synthesis/<테마 파일 이름>)")
    a = ap.parse_args()
    t = load(a.theme)
    src = next((HERE / "themes").glob(f"{a.theme}*.py"))
    md = src.with_suffix(".md")
    principle = md.read_text(encoding="utf-8") if md.exists() else ""
    errs = errors(t, principle)
    if errs:
        sys.exit("❌ 만들지 않음\n  - " + "\n  - ".join(errs))
    root = HERE.parents[1]
    made = build(t, root, a.sheet or SHEETS / src.stem, HERE / "ids" / f"{t['id']}.json", principle)
    report(made, root)
    sys.exit(not verify(root, made))


if __name__ == "__main__":
    main()
