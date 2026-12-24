"""생약학Ⅱ 중간 범위 축 덱 생성기. 데이터: cards.py. 실행: python3 tools/pharmacognosy2/build.py
축마다 양방향 객관식을 만들고, 부(과실→목) 순서로 20문항씩 덱으로 자른다. 오답은 같은 부·같은 과·같은 계열을 먼저 쓴다."""
import json, os, re, random, glob
from cards import C, GROUPS, GNAME

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(ROOT, "decks", "pharmacognosy2")
rng = random.Random(20261224)
N = list(C)
MAXQ = 20


def fam(d):
    k, l = C[d]["fam"]
    return f"{k} {l}"


def plant(d):
    return " · ".join(f"{k}({l})" for k, l in C[d]["plants"][:2])


def gk(d):
    return GROUPS.index(C[d]["grp"])


def brief(d):
    x = C[d]
    return f"{d}({x['latin']}) = {fam(d)}, {x['part']}, 주성분 {x['cls']}"


def mark(d):
    return " ⓘ" if "G" in C[d]["src"] else ""


def near(d, cands, k=4):
    """오답 후보 정렬: 같은 부 > 같은 과 > 같은 계열 > 나머지 (각 단계 안은 무작위)."""
    x = C[d]
    def score(o):
        y = C[o]
        return (0 if y["grp"] == x["grp"] else 1) + (0 if y["fam"] == x["fam"] else 1) * 0.5 + (0 if y["cls"] == x["cls"] else 1) * 0.3 + rng.random() * 0.6
    return sorted([o for o in cands if o != d], key=score)[:k]


Q = {}  # 축 → [(grp순서, question dict)]


def add(ax, d, question, answer, wrongs, expl):
    opts = [answer] + [w for w in wrongs if w != answer]
    opts = list(dict.fromkeys(opts))[:5]
    if len(opts) < 4:
        return
    rng.shuffle(opts)
    Q.setdefault(ax, []).append((gk(d), dict(question=question, choices=opts, answer=answer, explanation=expl)))


def drug_opts(d, pool=None, val=None):
    """정답 생약 d + 오답 생약 4개. val(o)가 정답과 같은 생약은 오답에서 뺀다(복수 정답 방지)."""
    pool = pool or N
    bad = {o for o in pool if val and val(o) == val(d)}
    w = near(d, [o for o in pool if o not in bad])
    return w


def why(opts):
    return "\n".join(f"{'✔' if o == opts[0] else '✗'} {brief(o)}" for o in opts)


# ① 라틴명 ↔ 생약명
for d in N:
    w = drug_opts(d)
    add("① 라틴명", d, f"{C[d]['latin']} 의 생약명은?", d, w, f"{C[d]['latin']} = {d}\n\n보기 풀이\n" + why([d] + w))
    add("① 라틴명", d, f"{d}의 라틴 생약명은?", C[d]["latin"], [C[o]["latin"] for o in w],
        "\n".join(f"{C[o]['latin']} = {o}" for o in [d] + w))

# ② 기원식물 ↔ 생약 / 약용부위
for d in N:
    w = drug_opts(d)
    sci = lambda o: " · ".join(l for _, l in C[o]["plants"][:2])  # 한글 식물명은 생약명과 비슷해 답이 보이므로 학명만
    add("② 기원·약용부위", d, f"{d}의 기원식물(학명)은?", sci(d), [sci(o) for o in w],
        "\n".join(f"{'✔' if o == d else '✗'} {o}: {plant(o)}" for o in [d] + w) + mark(d))
    k, l = C[d]["plants"][0]
    add("② 기원·약용부위", d, f"{l}({k})에서 얻는 생약은?", d, drug_opts(d, val=lambda o: C[o]["plants"][0][1]),
        f"{k} {l} → {d} ({C[d]['part']})")
    pw = [o for o in near(d, [o for o in N if C[o]["part"] != C[d]["part"]], 8)]
    add("② 기원·약용부위", d, f"{d}({C[d]['latin']})의 약용부위는?", C[d]["part"], [C[o]["part"] for o in pw][:4],
        "\n".join(f"{o}: {C[o]['part']}" for o in [d] + pw[:4]))

# ③ 과
fams = sorted({C[d]["fam"] for d in N})
for d in N:
    w = [fam(o) for o in near(d, [o for o in N if C[o]["fam"] != C[d]["fam"]], 8)]
    add("③ 과", d, f"{d}({C[d]['latin']})의 과명은?", fam(d), list(dict.fromkeys(w))[:4],
        f"{d} → {fam(d)}\n같은 과(중간 범위): " + ", ".join(o for o in N if C[o]["fam"] == C[d]["fam"]))
    others = [o for o in near(d, [o for o in N if C[o]["fam"] != C[d]["fam"]], 4)]
    add("③ 과", d, f"다음 중 {fam(d)} 생약은?", d, others, "보기 풀이\n" + "\n".join(f"{'✔' if o == d else '✗'} {o} = {fam(o)}" for o in [d] + others))
for k, l in fams:
    first = next(d for d in N if C[d]["fam"] == (k, l))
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
            f"{s} = {d}의 {cls}\n\n보기 풀이\n" + why([d] + w))
    if uniq[d]:
        w = near(d, [o for o in N if uniq[o]], 4)
        add("④ 성분", d, f"{d}의 성분으로 옳은 것은?", uniq[d][0], [uniq[o][0] for o in w],
            "\n".join(f"{uniq[o][0]} → {o}" for o in [d] + w))

# ⑤ 성분 계열 (괄호 앞 낱말이 같으면 같은 계열로 본다)
def base(x):
    return re.split(r"[(·]", x)[0].strip().lower()
clss = sorted({C[d]["cls"] for d in N})
for d in N:
    w = list(dict.fromkeys(C[o]["cls"] for o in near(d, [o for o in N if base(C[o]["cls"]) != base(C[d]["cls"])], 8)))[:4]
    add("⑤ 성분 계열", d, f"{d}의 주성분 계열은?", C[d]["cls"], w,
        f"{d} → {C[d]['cls']}: " + ", ".join(allc(d)[:4]))
    same = [o for o in N if base(C[o]["cls"]) == base(C[d]["cls"])]
    if len(same) == 1:
        others = near(d, [o for o in N if base(C[o]["cls"]) != base(C[d]["cls"])], 4)
        add("⑤ 성분 계열", d, f"주성분이 {C[d]['cls']}인 생약은?", d, others,
            "보기 풀이\n" + "\n".join(f"{'✔' if o == d else '✗'} {o}: {C[o]['cls']}" for o in [d] + others))

# ⑥ 약리
for d in N:
    for st, comp in C[d]["ph"]:
        if sum(1 for o in N for s, _ in C[o]["ph"] if s == st) > 1 or (not comp and len(st) < 15):
            continue  # 뜻이 넓은 짧은 문장은 다른 생약도 해당될 수 있어 뺀다
        w = drug_opts(d)
        add("⑥ 약리", d, f"다음 작용이 있는 생약은?\n— {st}", d, w,
            f"{d}: {st}" + (f" ({comp})" if comp else "") + "\n\n보기 풀이\n" + why([d] + w))
        if comp:
            wc = [c2 for o in near(d, N, 12) for s2, c2 in C[o]["ph"] if c2 and c2 != comp][:4]
            add("⑥ 약리", d, f"{d}에서 다음 작용을 내는 성분은?\n— {st}", comp, wc, f"{d} — {st}: {comp}")

# ⑦ 응용·확인시험
for d in N:
    if C[d]["use"]:
        w = drug_opts(d)
        add("⑦ 응용·확인", d, f"다음 용도로 쓰는 생약은?\n— {C[d]['use']}", d, w, f"{d}: {C[d]['use']}\n\n보기 풀이\n" + why([d] + w))
    if C[d]["test"] and sum(1 for o in N if C[o]["test"] == C[d]["test"]) == 1:
        w = drug_opts(d)
        add("⑦ 응용·확인", d, f"다음 확인시험을 하는 생약은?\n— {C[d]['test']}", d, w, f"{d}: {C[d]['test']}\n\n보기 풀이\n" + why([d] + w))

# ⑧ 특기 사항(note)
for d in N:
    if C[d]["note"]:
        w = drug_opts(d)
        nt = re.sub(r"\s*\(G\)", "", re.sub(re.escape(d), "이 생약", C[d]["note"]))
        add("⑧ 특기·관련", d, f"다음 설명에 해당하는 생약은?\n— {nt}", d, w, f"{d}: {C[d]['note']}\n\n보기 풀이\n" + why([d] + w))

# ── 검사: 답 단어가 문제에 노출되면 제외
def leak(q):
    a = q["answer"]
    return len(a) >= 2 and a in q["question"]


# 앱: 과목 "생약학" → 📂 묶음(약 200문항) → 덱 20문항 (사용자 2026-12-24)
GROUPS_OF = [("생약학Ⅱ 기본 암기 · 라틴명·기원·약용부위", "①②"), ("생약학Ⅱ 과 분류", "③"),
             ("생약학Ⅱ 성분·성분 계열", "④⑤"), ("생약학Ⅱ 약리·응용·특기", "⑥⑦⑧")]


def build():
    for f in glob.glob(os.path.join(OUT, "*.json")):
        os.remove(f)
    os.makedirs(OUT, exist_ok=True)
    files, total, dropped = [], 0, 0
    n = 0
    for gname, axes in GROUPS_OF:
        items = []
        for ax, its in Q.items():
            if ax[0] in axes:
                keep = [it for it in its if not leak(it[1])]
                dropped += len(its) - len(keep)
                items += [(ax, g, q) for g, q in sorted(keep, key=lambda t: t[0])]
        for i in range(0, len(items), MAXQ):
            part = items[i:i + MAXQ]
            n += 1
            axs = list(dict.fromkeys(a for a, _, _ in part))
            gs = sorted({g for _, g, _ in part})
            rngtxt = GNAME[GROUPS[gs[0]]] + ("" if len(gs) == 1 else "~" + GNAME[GROUPS[gs[-1]]])
            deck = dict(deckId=f"pharmacognosy2-{n:02d}", subject="생약학", group=gname,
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
    per = {ax: len(v) for ax, v in Q.items()}
    print(f"{len(C)} drugs, {len(files)} decks, {total} questions, 답 노출 제외 {dropped}")
    print(per)


build()
