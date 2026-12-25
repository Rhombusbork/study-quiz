"""생약학Ⅱ 중간·기말 범위 축 덱 생성기(범위마다 따로 묶음). 데이터: cards.py. 실행: python3 tools/pharmacognosy2/build.py
축마다 양방향 객관식을 만들고, 부(과실→목) 순서로 20문항씩 덱으로 자른다. 오답은 같은 부·같은 과·같은 계열을 먼저 쓴다."""
import json, os, re, random, glob
from cards import C, GROUPS, GNAME, TERM, OVERLAP

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(ROOT, "decks", "pharmacognosy2")
rng = random.Random(20261224)
N = list(C)
MAXQ = 20


def fam(d):
    if not C[d]["fam"]:
        return "광물"
    k, l = C[d]["fam"]
    return f"{k} {l}"


def plant(d):
    return " · ".join(f"{k}({l})" for k, l in C[d]["plants"][:2])


def gk(d):
    return GROUPS.index(C[d]["grp"])


def brief(d):
    x = C[d]
    if x["kind"] == "광물":
        return f"{d}({x['latin']}) = 광물, 주성분 {x['cls']}"
    return f"{d}({x['latin']}) = {fam(d)}, {x['part']}, 주성분 {x['cls']}"


def ismin(d):
    return C[d]["kind"] == "광물"


def mark(d):
    return " ⓘ" if "G" in C[d]["src"] else ""


def near(d, cands, k=4):
    """오답 후보 정렬: 같은 부 > 같은 과 > 같은 계열 > 나머지 (각 단계 안은 무작위)."""
    x = C[d]
    def score(o):
        y = C[o]
        return (0 if y["grp"] == x["grp"] else 1) + (0 if y["fam"] == x["fam"] else 1) * 0.5 + (0 if y["cls"] == x["cls"] else 1) * 0.3 + rng.random() * 0.6 + (0 if (y["kind"] == "광물") == (x["kind"] == "광물") else 2)
    return sorted([o for o in cands if o != d], key=score)[:k]


Q = {}  # 축 → [(grp순서, question dict)]


def add(ax, d, question, answer, wrongs, expl):
    opts = [answer] + [w for w in wrongs if w != answer]
    opts = list(dict.fromkeys(opts))[:5]
    if len(opts) < 4:
        return
    rng.shuffle(opts)
    Q.setdefault(ax, []).append((gk(d), dict(question=question, choices=opts, answer=answer, explanation=expl), d))


def drug_opts(d, pool=None, val=None, skip=None):
    """정답 생약 d + 오답 생약 4개. val(o)가 정답과 같은 생약, skip(o)가 참인 생약은 오답에서 뺀다(복수 정답 방지)."""
    pool = pool or N
    bad = {o for o in pool if (val and val(o) == val(d)) or (skip and skip(o))}
    w = near(d, [o for o in pool if o not in bad])
    return w


STOP = {"작용", "약", "등", "및", "외용", "내복"}


def toks(t):
    out = set()
    for w in re.split(r"[\s,·—()/~:→]+", t):
        w = re.sub(r"(을|를|의|으로|에)$", "", w)
        w = re.sub(r"(작용|약|제)$", "", w)
        if len(w) >= 2 and w not in STOP:
            out.add(w)
    return out


def also_true(st, o):
    """기말: 문장 낱말이 하나라도 오답 생약의 약리·용도에 있거나 OVERLAP 묶음이 같으면 그 오답도 맞을 수 있다고 본다."""
    if any(o in g and any(x in g for x in C_OF.get(st, ())) for g in OVERLAP):
        return True
    T = toks(st)
    O = toks(" ".join(s for s, _ in C[o]["ph"]) + " " + C[o]["use"])
    return bool(T & O)


C_OF = {}  # 문장 → 그 문장을 가진 생약
for _d in C:
    for _s, _ in C[_d]["ph"]:
        C_OF.setdefault(_s, set()).add(_d)
    if C[_d]["use"]:
        C_OF.setdefault(C[_d]["use"], set()).add(_d)


def rg(t):  # 확인시험의 시약·색 낱말: 같으면 오답 생약도 같은 시험이라 헷갈린다
    return set(re.findall(r"Mg|FeCl|Dragendorff|Fehling|H₂SO₄|NaOH|Liebermann|형광|적자색|선홍색|보라색|청자색|회록색|침전", t))


def why(opts):
    return "\n".join(f"{'✔' if o == opts[0] else '✗'} {brief(o)}" for o in opts)


def gen(NN, term):
    """한 범위(중간/기말/교재)의 축별 문항. 오답은 같은 범위 안에서만 고른다. 교재 = 중간 범위 전체(요약집+교재 추가), 기말처럼 엄격히."""
    QQ = {}
    global Q, N
    N = NN
    Q = QQ
    # ① 라틴명 ↔ 생약명
    for d in N:
        w = drug_opts(d)
        add("① 라틴명", d, f"{C[d]['latin']} 의 생약명은?", d, w, f"{C[d]['latin']} = {d}\n\n보기 풀이\n" + why([d] + w))
        add("① 라틴명", d, f"{d}의 라틴 생약명은?", C[d]["latin"], [C[o]["latin"] for o in w],
            "\n".join(f"{C[o]['latin']} = {o}" for o in [d] + w))

    # ② 기원식물(동물·균) ↔ 생약 / 약용부위 — 광물은 없음
    KW = {"식물": "기원식물", "균": "기원 균", "동물": "기원동물"}
    P2 = [o for o in N if not ismin(o)]
    for d in P2:
        sp = lambda o: {" ".join(l.split()[:2]) for _, l in C[o]["plants"]}
        same_sp = (lambda o: bool(sp(o) & sp(d))) if term == "교재" else None  # 교재: 같은 기원종(천련·뽕나무 등)을 가진 생약은 오답에서 뺌
        w = drug_opts(d, pool=P2, skip=same_sp)
        sci = lambda o: " · ".join(l for _, l in C[o]["plants"][:2])  # 한글 식물명은 생약명과 비슷해 답이 보이므로 학명만
        add("② 기원·약용부위", d, f"{d}의 {KW[C[d]['kind']]}(학명)은?", sci(d), [sci(o) for o in w],
            "\n".join(f"{'✔' if o == d else '✗'} {o}: {plant(o)}" for o in [d] + w) + mark(d))
        k, l = C[d]["plants"][0]
        kq = f"{l}({k})" if term == "중간" or d not in k else l  # 기말: 한글명에 답이 보이면 학명만
        add("② 기원·약용부위", d, f"{kq}에서 얻는 생약은?", d, drug_opts(d, pool=P2, val=lambda o: C[o]["plants"][0][1], skip=same_sp),
            f"{k} {l} → {d} ({C[d]['part']})")
        last = lambda o: re.sub(r"\(.*", "", C[o]["part"]).split()[-1]
        if term != "중간" and C[d]["grp"] == "정유":
            continue  # 정유는 모두 '…을 수증기 증류한 정유'라 약용부위 보기가 서로 겹친다
        pt = lambda o: {{"수피": "줄기", "근피": "뿌리"}.get(x, x) for x in re.findall(r"줄기|수피|뿌리|근피|가지|잎|열매|씨|꽃", C[o]["part"])}
        sub = lambda o: C[d]["grp"] in ("피", "화", "목") and term == "교재" and pt(o) <= pt(d)  # 교재 피·화·목: 정답 부위의 일부만 말한 보기(줄기껍질 ⊂ 줄기·뿌리껍질)는 반쯤 맞아 뺌
        pw = [o for o in near(d, [o for o in P2 if C[o]["part"] != C[d]["part"] and not sub(o)
                                  and not (term != "중간" and last(o) == last(d) and last(d) != "것")], 8)]
        add("② 기원·약용부위", d, f"{d}({C[d]['latin']})의 약용부위는?", C[d]["part"], (list(dict.fromkeys(C[o]["part"] for o in pw)) if term == "교재" else [C[o]["part"] for o in pw])[:4],  # 교재: 같은 부위 보기 중복으로 문항이 빠지지 않게
            "\n".join(f"{o}: {C[o]['part']}" for o in [d] + pw[:4]))

    # ③ 과
    N3 = [d for d in N if not ismin(d)]
    fams = sorted({C[d]["fam"] for d in N3})
    for d in N3:
        w = [fam(o) for o in near(d, [o for o in N3 if C[o]["fam"] != C[d]["fam"]], 8)]
        add("③ 과", d, f"{d}({C[d]['latin']})의 과명은?", fam(d), list(dict.fromkeys(w))[:4],
            f"{d} → {fam(d)}\n같은 과({'중간' if term == '교재' else term} 범위): " + ", ".join(o for o in N3 if C[o]["fam"] == C[d]["fam"]))
        others = [o for o in near(d, [o for o in N3 if C[o]["fam"] != C[d]["fam"]], 4)]
        add("③ 과", d, f"다음 중 {fam(d)} 생약은?", d, others, "보기 풀이\n" + "\n".join(f"{'✔' if o == d else '✗'} {o} = {fam(o)}" for o in [d] + others))
    for k, l in fams:
        first = next(d for d in N3 if C[d]["fam"] == (k, l))
        wl = [x[1] for x in fams if x[1] != l]
        rng.shuffle(wl)
        add("③ 과", first, f"{k}의 라틴 과명은?", l, wl[:4], f"{k} = {l}")

    # ④ 성분 — 그 생약에만 있는 성분(중간 범위 안에서 고유)
    def allc(d):
        return [s for v in C[d]["comps"].values() for s in v]
    owner = {}
    for d in N:
        for s in allc(d):
            owner.setdefault(s.split("(")[0].strip().lower(), set()).add(d)
    uniq = {d: [s for s in allc(d) if len(owner[s.split("(")[0].strip().lower()]) == 1] for d in N}
    for d in N:
        for s in uniq[d][:3]:
            w = drug_opts(d)
            cls = next(k for k, v in C[d]["comps"].items() if s in v)
            add("④ 성분", d, f"{s}을(를) 함유하는 생약은?", d, w,
                f"{s} = {d}의 {cls}" + (mark(d) if term != "중간" else "") + "\n\n보기 풀이\n" + why([d] + w))
        if uniq[d]:
            w = near(d, [o for o in N if uniq[o]], 4)
            add("④ 성분", d, f"{d}의 성분으로 옳은 것은?", uniq[d][0], [uniq[o][0] for o in w],
                "\n".join(f"{uniq[o][0]} → {o}" for o in [d] + w))

    # ⑤ 성분 계열 (괄호 앞 낱말이 같으면 같은 계열로 본다)
    def base(x):
        return re.split(r"[(·]", x)[0].strip().lower()
    clss = sorted({C[d]["cls"] for d in N})
    def kw(x):  # 계열 낱말 정규화: flavanone·flavone → flavon, triterpene·triterpenoid → triterpen
        w = re.split(r"[(·\s]", x.strip().lower())[0].replace("oid", "").rstrip("e")
        return "flavon" if w.startswith("flav") and "lignan" not in x else w
    def kws(d):
        s = allw(C[d]["cls"]).union(*[allw(k) for k in C[d]["comps"]]) - {"기타"}
        return s | ({"정유"} if any("정유" in p for p, _ in C[d]["ph"]) else set())
    def allw(x):  # 계열 문자열의 모든 계열 낱말
        return {kw(w) for w in re.findall(r"[a-z가-힣]{2,}", x.lower()) if kw(w) not in ("배당체", "지표", "이상")}
    def clash(d, o):  # 교재: 오답 계열 낱말이 정답 생약의 성분 계열과 겹치면(부분 일치 포함) 오답도 맞을 수 있다
        return term == "교재" and any(a in c or c in a for a in kws(d) for c in allw(C[o]["cls"]))
    for d in N:
        N5 = [o for o in N if ismin(o) == ismin(d)]  # 광물은 광물끼리
        w, seen = [], set()  # 괄호 앞이 같은 계열은 보기 하나만
        for c in (C[o]["cls"] for o in near(d, [o for o in N5 if base(C[o]["cls"]) != base(C[d]["cls"]) and not clash(d, o)], 8)):
            if base(c) not in seen:
                seen.add(base(c)); w.append(c)
        w = w[:4]
        add("⑤ 성분 계열", d, f"{d}의 주성분" + ("(화학식)은?" if ismin(d) else " 계열은?"), C[d]["cls"], w,
            f"{d} → {C[d]['cls']}: " + ", ".join(allc(d)[:4]))
        same = [o for o in N if base(C[o]["cls"]) == base(C[d]["cls"])]
        if len(same) == 1:
            others = near(d, [o for o in N5 if base(C[o]["cls"]) != base(C[d]["cls"]) and not clash(o, d)], 4)
            add("⑤ 성분 계열", d, f"주성분이 {C[d]['cls']}인 생약은?", d, others,
                "보기 풀이\n" + "\n".join(f"{'✔' if o == d else '✗'} {o}: {C[o]['cls']}" for o in [d] + others))

    # ⑥ 약리
    for d in N:
        for st, comp in C[d]["ph"]:
            if sum(1 for o in N for s, _ in C[o]["ph"] if s == st) > 1 or (not comp and len(st) < 15):
                continue  # 뜻이 넓은 짧은 문장은 다른 생약도 해당될 수 있어 뺀다
            w = drug_opts(d, skip=(lambda o: also_true(st, o)) if term != "중간" else None)
            add("⑥ 약리", d, f"다음 작용이 있는 생약은?\n— {st}", d, w,
                f"{d}: {st}" + (f" ({comp})" if comp else "") + "\n\n보기 풀이\n" + why([d] + w))
            if comp:
                own = {x.split("(")[0].strip().lower() for x in allc(d)}
                own |= {k.split("(")[0].strip().lower() for k in C[d]["comps"]} | {base(C[d]["cls"])}  # ⑩ 교재: 정답 생약의 성분 계열 이름(예: 강심배당체)도 오답으로 안 씀
                mine = lambda c2: term == "교재" and any(x.split("(")[0].strip().lower() in own for x in c2.split("·"))  # ⑨ 교재: 정답 생약에도 있는 성분은 오답으로 안 씀
                wc = [c2 for o in near(d, N, 12) for s2, c2 in C[o]["ph"] if c2 and c2 != comp and not mine(c2)]
                wc = (list(dict.fromkeys(wc)) if term == "교재" else wc)[:4]
                add("⑥ 약리", d, f"{d}에서 다음 작용을 내는 성분은?\n— {st}", comp, wc, f"{d} — {st}: {comp}")

    # ⑦ 응용·확인시험
    for d in N:
        if C[d]["use"]:
            w = drug_opts(d, skip=(lambda o: also_true(C[d]["use"], o)) if term != "중간" else None)
            add("⑦ 응용·확인", d, f"다음 용도로 쓰는 생약은?\n— {C[d]['use']}", d, w, f"{d}: {C[d]['use']}\n\n보기 풀이\n" + why([d] + w))
        if C[d]["test"] and sum(1 for o in N if C[o]["test"] == C[d]["test"]) == 1:
            w = drug_opts(d, skip=(lambda o: bool(rg(C[d]["test"]) & rg(C[o]["test"])) or any(d in g and o in g for g in OVERLAP)) if term == "교재" else None)  # OVERLAP 짝은 교재에 같은 시험이 있을 수 있다
            add("⑦ 응용·확인", d, f"다음 확인시험을 하는 생약은?\n— {C[d]['test']}", d, w, f"{d}: {C[d]['test']}\n\n보기 풀이\n" + why([d] + w))

    # ⑧ 특기 사항(note)
    for d in N:
        if C[d]["note"]:
            w = drug_opts(d, skip=(lambda o: o in C[d]["note"] or any(d in g and o in g for g in OVERLAP)) if term == "교재" else None)  # 설명에 이름이 나온 생약은 오답에서 뺌
            nt = re.sub(r"\s*\(G\)", "", re.sub(re.escape(d), "이 생약", C[d]["note"]))
            add("⑧ 특기·관련", d, f"다음 설명에 해당하는 생약은?\n— {nt}", d, w, f"{d}: {C[d]['note']}\n\n보기 풀이\n" + why([d] + w))

    return QQ


# ── 검사: 답 단어가 문제에 노출되면 제외
def leak(q):
    a = q["answer"]
    return len(a) >= 2 and a in q["question"]


# 앱: 과목 "생약학" → 📂 묶음(약 200문항) → 덱 20문항 (사용자 2026-12-24)
# 중간 묶음 먼저(덱 번호 유지), 그 뒤 기말 묶음.
GROUPS_OF = [("중간", "생약학Ⅱ 기본 암기 · 라틴명·기원·약용부위", "①②"), ("중간", "생약학Ⅱ 과 분류", "③"),
             ("중간", "생약학Ⅱ 성분·성분 계열", "④⑤"), ("중간", "생약학Ⅱ 약리·응용·특기", "⑥⑦⑧"),
             ("기말", "생약학Ⅱ 기말 · 라틴명·기원·약용부위", "①②"), ("기말", "생약학Ⅱ 기말 · 과·성분", "③④"),
             ("기말", "생약학Ⅱ 기말 · 성분 계열·약리·응용·특기", "⑤⑥⑦⑧"),
             # 교재에만 있는 중간 범위 생약: 기존 덱 번호를 지키려고 맨 뒤에 둔다(요약집 생약보다 아래)
             ("교재", "생약학Ⅱ 중간 교재 추가 · 과실류 1", "①②③④⑤⑥⑦⑧", {"과실 1"}),  # 4번째 칸 = cards.py SL 조각
             ("교재", "생약학Ⅱ 중간 교재 추가 · 과실류 2", "①②③④⑤⑥⑦⑧", {"과실 2"}),
             ("교재", "생약학Ⅱ 중간 교재 추가 · 과실류 3", "①②③④⑤⑥⑦⑧", {"과실 3"}),
             ("교재", "생약학Ⅱ 중간 교재 추가 · 전초류 1", "①②③④⑤⑥⑦⑧", {"전초 1"}),
             ("교재", "생약학Ⅱ 중간 교재 추가 · 전초류 2", "①②③④⑤⑥⑦⑧", {"전초 2"}),
             ("교재", "생약학Ⅱ 중간 교재 추가 · 엽류", "①②③④⑤⑥⑦⑧", {"엽"}),
             ("교재", "생약학Ⅱ 중간 교재 추가 · 피류", "①②③④⑤⑥⑦⑧", {"피"}),
             ("교재", "생약학Ⅱ 중간 교재 추가 · 화·목류", "①②③④⑤⑥⑦⑧", {"화·목"})]  # 150~220문항이 되게 축을 묶음
MAXG = 220  # 묶음이 이보다 크면 덱 경계에서 (1)(2)…로 나눈다
EX = lambda d: C[d].get("extra")
QT = {t: gen([d for d in C if TERM[C[d]["grp"]] == t and not EX(d)], t) for t in ("중간", "기말")}
QT["교재"] = {ax: [it for it in v if EX(it[2])] for ax, v in gen([d for d in C if TERM[C[d]["grp"]] == "중간"], "교재").items()}


def build():
    for f in glob.glob(os.path.join(OUT, "*.json")):
        os.remove(f)
    os.makedirs(OUT, exist_ok=True)
    files, total, dropped = [], 0, 0
    n = 0
    for term, gname, axes, *gr in GROUPS_OF:
        items = []
        for ax, its in QT[term].items():
            if ax[0] in axes:
                keep = [it for it in its if not leak(it[1]) and (not gr or C[it[2]]["sl"] in gr[0])]
                dropped += len(its) - len(keep)
                items += [(ax, g, q) for g, q, _ in sorted(keep, key=lambda t: t[0])]
        nd = -(-len(items) // MAXQ)
        k = -(-len(items) // MAXG)
        per = -(-nd // k) if k else 1
        for i in range(0, len(items), MAXQ):
            part = items[i:i + MAXQ]
            gn = gname if k <= 1 else f"{gname} ({i // MAXQ // per + 1}/{k})"
            n += 1
            axs = list(dict.fromkeys(a for a, _, _ in part))
            gs = sorted({g for _, g, _ in part})
            rngtxt = GNAME[GROUPS[gs[0]]] + ("" if len(gs) == 1 else "~" + GNAME[GROUPS[gs[-1]]])
            deck = dict(deckId=f"pharmacognosy2-{n:02d}", subject="생약학", group=gn,
                        title=f"{n:02d}. {' / '.join(axs)} · {rngtxt}",
                        questions=[dict(id=j + 1, **q) for j, (_, _, q) in enumerate(part)])
            fn = f"set-{n:02d}.json"
            json.dump(deck, open(os.path.join(OUT, fn), "w"), ensure_ascii=False, indent=1)
            files.append("pharmacognosy2/" + fn); total += len(part)
    idx_p = os.path.join(ROOT, "decks", "index.json")
    idx = json.load(open(idx_p))
    idx["decks"] = files + [x for x in idx["decks"] if not x.startswith("pharmacognosy2/")]
    idx.setdefault("pinned", [])
    if "pharmacognosy2" not in idx["pinned"]:
        idx["pinned"].insert(0, "pharmacognosy2")
    json.dump(idx, open(idx_p, "w"), ensure_ascii=False, indent=2)
    print(f"{len(C)} drugs, {len(files)} decks, {total} questions, 답 노출 제외 {dropped}")
    for t, q in QT.items():
        print(t, {ax: len(v) for ax, v in q.items()})
    import collections
    for g, m in collections.Counter(json.load(open(os.path.join(ROOT, "decks", f)))["group"] for f in files).items():
        print(" 묶음", g, sum(len(json.load(open(os.path.join(ROOT, "decks", f)))["questions"]) for f in files if json.load(open(os.path.join(ROOT, "decks", f)))["group"] == g))


build()
