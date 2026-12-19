# ② 라틴 생약명 → 성분 덱 생성. 사용: python3 build_ax2.py  → out/ax2/ax2-comp-NN.json
# 성분 목록은 ax2_data.py(자료에서 옮겨 적은 것), 기원·과는 origin_data.py, 과 순서는 fam_order.json.
import json, os, re, sys, glob, random, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from origin_data import D
from ax2_data import DATA, GENERIC, RISK_GROUPS, SIBLINGS, ALLOW, FAMILY_GENERIC

OUT = os.path.join(HERE, "out", "ax2")
QUIZ = "/home/claude/study-quiz/decks"
NOTES = "/home/claude/study-system/notes/생약학"
rng = random.Random(20261219)

# ── 과 순서 ──
FAM = json.load(open(os.path.join(HERE, "fam_order.json")))
fam_of = {d: f for d, f in FAM}
fam_order = []
for _d, _f in FAM:
    if _f not in fam_order: fam_order.append(_f)
order = sorted([d for d, _ in FAM if d in D], key=lambda d: fam_order.index(fam_of[d]))

# ── 정규화(앱 채점과 비슷하게: 공백·하이픈 무시, 첨자 → 숫자, 그리스 → 알파벳) ──
GREEK = {"α": "a", "β": "b", "γ": "g", "δ": "d", "κ": "k", "ε": "e"}
def norm(s):
    s = unicodedata.normalize("NFKC", s).lower()
    s = "".join(GREEK.get(c, c) for c in s)
    return re.sub(r"[^0-9a-z가-힣·~']", "", s.replace("′", "'"))

def split_top(s, sep=";"):
    out, depth, cur = [], 0, ""
    for ch in s:
        if ch in "([": depth += 1
        elif ch in ")]": depth -= 1
        if ch == sep and depth == 0:
            out.append(cur); cur = ""
        else:
            cur += ch
    out.append(cur)
    return [x.strip() for x in out if x.strip()]

def parse_item(raw):
    note = ""
    m = re.search(r"\s*\[([^\]]*)\]\s*$", raw)
    if m: note, raw = m.group(1), raw[:m.start()]
    aliases = []
    m = re.search(r"\(=(.*)\)$", raw)
    if m:
        aliases = [a.strip() for a in m.group(1).split(";")]
        raw = raw[:m.start()]
    return {"name": raw.strip(), "aliases": aliases, "note": note}

# ── 자료 읽기 ──
C = {}
for blk in DATA.split("\n## ")[1:]:
    lines = [l for l in blk.strip().split("\n") if l.strip()]
    head = [h.strip() for h in lines[0].split("|")]
    drug = head[0]
    opt = {}
    for h in head[1:]:
        k, _, v = h.partition("=")
        opt[k.strip()] = v.strip()
    classes = []
    for l in lines[1:]:
        star = l.startswith("*")
        l = l.lstrip("*")
        # 계열 이름과 성분 목록 사이의 첫 ": " (괄호 밖)
        depth, pos = 0, -1
        for i, ch in enumerate(l):
            if ch in "([": depth += 1
            elif ch in ")]": depth -= 1
            elif ch == ":" and depth == 0 and l[i + 1:i + 2] == " ":
                pos = i; break
        cls, items = l[:pos].strip(), l[pos + 1:]
        its = [parse_item(x) for x in split_top(items)]
        for it in its: it["cls"] = cls; it["star"] = star
        classes.append({"cls": cls, "star": star, "items": its})
    rep = opt.get("rep", "")
    rep_alias = []
    m = re.search(r"\(=(.*)\)$", rep)
    if m: rep_alias = m.group(1).split(";"); rep = rep[:m.start()]
    C[drug] = {"classes": classes, "rep": rep.strip(), "avoid": [a for a in opt.get("avoid", "").split(";") if a],
               "note": opt.get("note", ""), "items": [it for c in classes for it in c["items"]]}
missing = [d for d in order if d not in C]
for d in C: assert d in D, d

def keys(it):
    return {norm(it["name"])} | {norm(a) for a in it["aliases"]}

GEN = {norm(x) for x in split_top(GENERIC.replace("\n", " "))}
RISK = [{norm(x) for x in split_top(g)} for g in RISK_GROUPS]
SIB = {}
for g in SIBLINGS:
    for d in g: SIB.setdefault(d, set()).update(x for x in g if x != d)

def related(k1, k2):
    """같은 성분이거나 이름이 서로 들어 있음(curcumin ⊂ demethoxycurcumin 등)."""
    if k1 == k2: return True
    a, b = sorted((k1, k2), key=len)
    return len(a) >= 5 and a in b

def stem(it):
    w = norm(it["name"].split(" ")[0])
    return w if len(w) >= 5 else None

# 성분 → 그 성분을 가진 생약들
_OWN = {}
def owners(it):
    ck = (it["name"], tuple(it["aliases"]))
    if ck in _OWN: return _OWN[ck]
    ks = keys(it); out = []
    _OWN[ck] = out
    for d in order:
        if d not in C: continue
        for o in C[d]["items"]:
            if keys(o) & ks:
                out.append((d, o)); break
    return out

# ── 자료 인용(족보 연도, 노트 주차) ──
EX = []
for f in sorted(glob.glob(os.path.join(QUIZ, "pharmacognosy-refine", "final-ex-*.json"))):
    m = re.search(r"final-ex-(\d{4})-(\d)", f)
    for q in json.load(open(f))["questions"]:
        t = json.dumps(q, ensure_ascii=False)
        EX.append((f"{m.group(1)}-{m.group(2)}", t, norm(t)))
NOTE_TXT = [(os.path.basename(f)[:-3], open(f).read()) for f in sorted(glob.glob(os.path.join(NOTES, "*.md")))]
def cite(drug, its):
    lat = D[drug]["latin"]
    yrs = set()
    for y, t, nt in EX:
        if (drug in t or lat in t) and any(any(k in nt for k in keys(it) if len(k) >= 4) for it in its):
            yrs.add(y)
    wk = {w for w, t in NOTE_TXT if drug in t and any(it["name"] in t for it in its)}
    s = "창작 해설(카드 성분·성분 계열·대표 성분 축)"
    if yrs: s = "족보 " + ", ".join(sorted(yrs)) + " / " + s
    if wk: s += " / 노트 " + ", ".join(sorted(wk))
    return "근거: " + s

# 카드의 약전 지표 줄
MARK = {}
for f in glob.glob(os.path.join(QUIZ, "pharmacognosy", "final-w*-card-blank-*.json")):
    for q in json.load(open(f))["questions"]:
        e = q["explanation"]
        if "[카드 요약]" in e:
            s = e.split("[카드 요약]", 1)[1]
            m = re.search(r"📇 (\S+)", s); m2 = re.search(r"\n지표\(약전\): ([^\n]+)", s)
            if m and m2: MARK[m.group(1)] = m2.group(1)

# ── 해설 조각 ──
def famname(d):
    k, l = fam_of[d].split(" ", 1)
    return k, l

def head(d):
    x = D[d]; k, l = famname(d)
    return (f"{x['latin']} = {d} ({k} {l})\n기원: " + ", ".join(f"{a} {b}" for a, b in x["plants"]) + f" — {x['part']}")

def comp_block(d):
    c = C[d]; out = ["성분(자료 전체):"]
    for cl in c["classes"]:
        nm = cl["cls"]
        out.append(f"· {nm} — " + ", ".join(it["name"] + (f"(= {', '.join(a for a in it['aliases'] if a != it['name'])})" if it["aliases"] and not all(norm(a) in norm(it['name']) or norm(it['name']) in norm(a) for a in it['aliases']) else "") for it in cl["items"]))
    if c["rep"]: out.append(f"대표 성분(대표 성분 축): {c['rep']}")
    if d in MARK: out.append(f"약전 지표: {MARK[d]}")
    if c["note"]: out.append("참고: " + c["note"])
    return "\n".join(out)

def who(it, me=None):
    """✔/✗ 풀이: 성분을 가진 생약 목록."""
    ow = [(d, o) for d, o in owners(it) if d != me]
    if not ow: return ""
    return "·".join(f"{d}({D[d]['latin']})" for d, _ in ow[:4]) + (" 등" if len(ow) > 4 else "")

def ok_line(mark, label, it, d):
    s = f"{mark} {label} → {d}의 {it['cls']}" if not it["star"] else f"{mark} {label} → {d}에 있음({it['cls']})"
    if it["note"]: s += f" — {it['note']}"
    o = who(it, d)
    if o: s += f" (같은 성분: {o})"
    return s

def bad_line(mark, label, it):
    ow = owners(it)
    return f"{mark} {label} → " + "·".join(f"{d}({D[d]['latin']}) {o['cls'].lstrip('*')}" for d, o in ow[:3]) + (" 등" if len(ow) > 3 else "") + " — 이 생약 성분 아님"

# ── 오답 보기 고르기 ──
ALL_ITEMS = []
seen = set()
for d in order:
    if d not in C: continue
    for it in C[d]["items"]:
        k = norm(it["name"])
        if k in seen: continue
        seen.add(k); ALL_ITEMS.append((d, it))
REPS = {norm(C[d]["rep"]) for d in C if C[d]["rep"]}

_POOL = {}
def decoy_pool(d):
    if d in _POOL: return _POOL[d]
    my = C[d]["items"]
    mykeys = set().union(*[keys(i) for i in my])
    mystems = {stem(i) for i in my} - {None}
    allow = {norm(a) for a in ALLOW.get(d, [])}
    avoid = {norm(a) for a in C[d]["avoid"]}
    famgen = {norm(x) for x in split_top(FAMILY_GENERIC.get(fam_of[d], ""))}
    myrisk = [g for g in RISK if g & mykeys or any(related(k, g2) for k in mykeys for g2 in g)]
    pool = []
    for od, it in ALL_ITEMS:
        if od == d: continue
        ks = keys(it)
        ow = [x for x, _ in owners(it)]
        if d in ow: continue
        if ks & allow:
            pool.append((od, it)); continue
        if any(o in SIB.get(d, set()) for o in ow): continue
        if ks & GEN or ks & avoid: continue
        if fam_of[od] == fam_of[d] and ks & famgen: continue
        if any(related(a, b) for a in ks for b in mykeys | avoid): continue
        if stem(it) and stem(it) in mystems: continue
        if any(ks & g or any(related(k, x) for k in ks for x in g) for g in myrisk): continue
        if len(it["name"]) > 40: continue
        pool.append((od, it))
    _POOL[d] = pool
    return pool

USED = {}
LOG = []
def pick_decoys(d, n, prefer_rep=True):
    pool = decoy_pool(d)
    used = USED.setdefault(d, set())
    fam = fam_of[d]
    def score(x):
        od, it = x
        s = 0
        if fam_of[od] == fam: s -= 10
        if norm(it["name"]) in REPS: s -= 4 if prefer_rep else 0
        if norm(it["name"]) in used: s += 20
        return s + rng.random() * 3
    ranked = sorted(pool, key=score)
    out, ks, ods = [], set(), set()
    # 같은 과에서 최대 3개, 나머지는 다른 과(대표 성분 위주). 한 생약에서 오답 하나씩(모자라면 허용)
    for strict_owner in (True, False):
        nsame = sum(1 for o in out if fam_of[o[0]] == fam)
        for od, it in ranked:
            if len(out) >= n: break
            if fam_of[od] == fam and nsame >= 3: continue
            k = norm(it["name"])
            if k in ks or any(related(k, kk) for kk in ks): continue
            if strict_owner and od in ods: continue
            out.append((od, it)); ks.add(k); ods.add(od)
            if fam_of[od] == fam: nsame += 1
    out = [it for _, it in out]
    for it in out: used.add(norm(it["name"])); LOG.append((d, it["name"], "·".join(x for x, _ in owners(it))))
    assert len(out) == n, (d, n, len(pool))
    return out

# ── 문제 만들기 ──
def tag(d): return f"[성분 · {famname(d)[1]}]"
JAMO = "ㄱㄴㄷㄹ"

def q_mcq(d, it, rep):
    lat = D[d]["latin"]
    if rep:
        stem_ = f"{tag(d)} {lat} 의 대표 성분은?"
    elif d == "비자" and it["star"]:
        stem_ = f"{tag(d)} 다음 중 {lat} 의 기원식물(비자나무)에서 카드에 실린 성분은? (씨 이외의 부위 포함)"
    elif d == "비자":
        stem_ = f"{tag(d)} 다음 중 {lat} (씨)에 들어 있는 성분은?"
    else:
        stem_ = f"{tag(d)} 다음 중 {lat} 에 들어 있는 성분은?"
    dec = pick_decoys(d, 4, prefer_rep=True)
    ch = [it["name"]] + [x["name"] for x in dec]; rng.shuffle(ch)
    lines = []
    for c in ch:
        if c == it["name"]: lines.append(ok_line("✔", c, it, d))
        else: lines.append(bad_line("✗", c, next(x for x in dec if x["name"] == c)))
    expl = head(d) + "\n\n" + comp_block(d) + "\n\n보기 풀이\n" + "\n".join(lines) + "\n\n" + cite(d, [it])
    return {"question": stem_, "choices": ch, "answer": it["name"], "explanation": expl, "_d": d, "_cov": [it]}

def q_pick(d, its):
    lat = D[d]["latin"]
    dec = pick_decoys(d, 4 - len(its), prefer_rep=False) if len(its) < 4 else []
    opts = [(it, True) for it in its] + [(x, False) for x in dec]
    rng.shuffle(opts)
    if d == "비자":
        stem_ = f"{tag(d)} {lat} 의 기원식물(비자나무)에서 카드에 실린 성분을 모두 고르시오. (씨 이외의 부위 포함)"
    else:
        stem_ = f"{tag(d)} {lat} 에 들어 있는 성분을 모두 고르시오."
    stem_ += " (기호를 차례로 쓰시오. 예: ㄱㄷ)\n" + "\n".join(f"{JAMO[i]}. {o['name']}" for i, (o, _) in enumerate(opts))
    right = [JAMO[i] for i, (_, ok) in enumerate(opts) if ok]
    ans = ["".join(right)] if len(right) == 1 else ["".join(right), ",".join(right), ", ".join(right), "·".join(right)]
    lines = []
    for i, (o, ok) in enumerate(opts):
        lab = f"{JAMO[i]}. {o['name']}"
        lines.append(ok_line("○", lab, o, d) if ok else bad_line("✗", lab, o))
    expl = (head(d) + f"\n정답: {', '.join(right)}\n\n" + comp_block(d) + "\n\n보기 풀이\n" + "\n".join(lines) + "\n\n" + cite(d, its))
    return {"question": stem_, "answer": ans, "strict": True, "explanation": expl, "_d": d, "_cov": its}

def kw(name):
    k = name
    if re.search(r"[·~]", k.split(" ")[-1]) and " " in k: k = k.rsplit(" ", 1)[0]
    return k

def app_norm(s):  # 앱 normalize와 같게: 공백·하이픈 제거, NFKC, 소문자
    return re.sub(r"[\s\-−–—‐]", "", unicodedata.normalize("NFKC", s)).lower()

def writable(cl):
    its = cl["items"]
    if cl["star"] or cl["cls"].startswith("기타") or not (2 <= len(its) <= 4): return False
    ks = [kw(i["name"]) for i in its]
    if any(len(k) > 28 or "(" in k for k in ks): return False
    nk = [app_norm(k) for k in ks]
    for a in nk:
        for b in nk:
            if a != b and a in b: return False
    return len(set(nk)) == len(nk)

def q_write(d, cl):
    lat = D[d]["latin"]; its = cl["items"]
    ks = [kw(i["name"]) for i in its]
    stem_ = f"{tag(d)} {lat} 의 {cl['cls']} 성분을 모두 쓰시오 ({len(its)}개)"
    if re.search(r"[αβ]", " ".join(ks)): stem_ += " (α는 a, β는 b로 써도 됨)"
    lines = [ok_line("✔", i["name"], i, d) for i in its]
    expl = (head(d) + "\n\n" + comp_block(d) + f"\n\n정답 풀이 ({cl['cls']} {len(its)}개, 순서 무관 — 하나라도 빠지거나 다른 성분을 더 쓰면 오답)\n"
            + "\n".join(lines) + "\n\n" + cite(d, its))
    return {"question": stem_, "answer": " · ".join(ks), "keywords": ks, "strict": True, "explanation": expl, "_d": d, "_cov": its}

QS = []
cover = {}
for d in order:
    if d not in C or not C[d]["items"]: continue
    c = C[d]
    items = c["items"]
    rep_it = None
    if c["rep"]:
        rep_it = next((i for i in items if norm(i["name"]) == norm(c["rep"]) or norm(c["rep"]) in keys(i)), None)
        assert rep_it, (d, c["rep"])
    first = rep_it or items[0]
    qs = [q_mcq(d, first, bool(rep_it))]
    covered = {id(first)}
    # 모두 쓰시오: 2~4개짜리 계열(카드 계열 줄 전체), 대표 성분이 없는 계열 먼저
    cands = [cl for cl in c["classes"] if writable(cl)]
    cands.sort(key=lambda cl: (any(id(i) in covered for i in cl["items"]), c["classes"].index(cl)))
    nwrite = 2 if len(items) >= 12 else 1
    for cl in cands[:nwrite]:
        qs.append(q_write(d, cl)); covered |= {id(i) for i in cl["items"]}
    rest = [i for i in items if id(i) not in covered]
    # 나머지: 한 개는 객관식, 나머지는 ㄱㄴㄷㄹ 묶음
    if len(rest) == 1:
        qs.append(q_mcq(d, rest[0], False))
    elif 2 <= len(rest) <= 3:
        qs.append(q_pick(d, rest))
    elif rest:
        qs.append(q_mcq(d, rest[0], False))
        r = rest[1:]
        while r:
            if len(r) <= 4 and len(r) != 1 and (len(r) <= 3 or rng.random() < 0.5):
                n = len(r)
            else:
                n = rng.choice([2, 3, 3, 4] if len(r) >= 6 else [2, 3])
                if len(r) - n == 1: n += 1 if n < 4 else -1
            grp, r = r[:n], r[n:]
            qs.append(q_mcq(d, grp[0], False) if len(grp) == 1 else q_pick(d, grp))
    for q in qs:
        for it in q["_cov"]: cover.setdefault(d, set()).add(id(it))
    QS += qs

# 빠진 성분 검사
for d in C:
    if not C[d]["items"]: continue
    for it in C[d]["items"]:
        assert id(it) in cover[d], (d, it["name"])

# ── 덱으로 나누기 ──
os.makedirs(OUT, exist_ok=True)
for f in glob.glob(os.path.join(OUT, "*.json")): os.remove(f)
SUBJ = "생약학 족보"
decks = []
for n, i in enumerate(range(0, len(QS), 10), 1):
    chunk = QS[i:i + 10]
    fams = []
    for q in chunk:
        k = famname(q["_d"])[0]
        if k not in fams: fams.append(k)
    title = f"② 성분 {n:02d} · {'·'.join(fams)} ({i + 1}~{i + len(chunk)})"
    qs = []
    for j, q in enumerate(chunk, 1):
        qq = {"id": j}
        qq.update({k: v for k, v in q.items() if not k.startswith("_")})
        qs.append(qq)
    deck = {"deckId": f"pharmacognosy-refine-ax2-comp-{n:02d}", "subject": SUBJ, "title": title, "questions": qs}
    fn = os.path.join(OUT, f"ax2-comp-{n:02d}.json")
    json.dump(deck, open(fn, "w"), ensure_ascii=False, indent=1)
    decks.append(fn)

# (오답 보기 목록은 LOG에 있음)
# ── 요약 ──
kinds = {"mcq": 0, "write": 0, "pick": 0}
for q in QS:
    kinds["write" if "keywords" in q else "pick" if q.get("strict") else "mcq"] += 1
print("decks", len(decks), "questions", len(QS), kinds)
print("no data:", [d for d in order if d not in C or not C[d]["items"]], "missing block:", missing)
cnt = {d: len(C[d]["items"]) for d in order if d in C}
print("constituents total", sum(cnt.values()))
print(" ".join(f"{d}:{n}" for d, n in cnt.items()))
