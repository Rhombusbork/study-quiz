# 한 덱 안에서 변형 문항들의 오답 보기 묶음이 똑같으면(예: berberine·coptisine·canadine 계열 문제가
# 모두 같은 오답 4개) 오답만 보고 정답을 고를 수 있다. 그런 문항의 오답을 build_ax6가 거른 후보 풀
# (정답과 관련 없는 계열, 가까운 과 순)에서 "이 정답과 아직 덜 쓴 것" 우선으로 다시 고른다.
# 덱 안에서 처음 나온 문항은 그대로 두고, 같은 묶음이 다시 나온 문항만 바꾼다. 정답 위치는 유지.
# 바꾼 뒤 mark_otherfam.py를 다시 돌려 (다른 과: …) 표시를 붙인다.
# 사용: python3 vary_wrongs.py <study-quiz 경로>     (2026-12-20)
import json, os, re, sys, glob, random, collections
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
REPO = sys.argv[1]
rng = random.Random(20261220)

# build_ax6을 파일 쓰기 전까지 실행해서, 문항마다 거른 오답 후보 풀을 받아 온다.
src = open(os.path.join(H, "build_ax6.py")).read().split("\ndef write(")[0]
hook = "    ch = wrongs[:4] + [answer]\n"
assert hook in src
src = src.replace('SQ = "/home/claude/study-quiz/decks"', f'SQ = {os.path.join(REPO, "decks")!r}')  # 클라우드에서 만든 경로
src = src.replace(hook, "    POOLS[question] = list(dict.fromkeys(w for w in wrongs if w != answer)); WHYS[question] = why\n" + hook)
G = {"__name__": "vary", "__file__": os.path.join(H, "build_ax6.py"), "POOLS": {}, "WHYS": {}}
exec(compile(src, "build_ax6", "exec"), G)
POOLS = G["POOLS"]

def pick(answer, pool, used, prev, seen, k):
    """가까운 후보 10개 중 k개 조합: 앞서 나온 같은 정답 묶음과는 최대 k//2개만 겹치고(센 함정 일부는 남김),
    덱 안 다른 묶음과는 똑같지 않게. 점수 = 덜 쓴 것·가까운 것 우선."""
    from itertools import combinations
    cand = pool[:10]
    best = None
    for combo in combinations(range(len(cand)), k):
        ws = [cand[i] for i in combo]; fs = frozenset(ws)
        if fs in seen or any(len(fs & p) > k // 2 for p in prev): continue
        sc = sum(used[w] * 4 + i for w, i in zip(ws, combo)) + rng.random()
        if best is None or sc < best[0]: best = (sc, ws)
    if best: return best[1]
    return sorted(cand, key=lambda w: (used[w], cand.index(w)))[:k]

changed = 0
for p in sorted(glob.glob(os.path.join(REPO, "decks/pharmacognosy-refine/ax6-*.json"))):
    d = json.load(open(p)); dirty = False
    used = collections.defaultdict(collections.Counter)   # 정답 → 오답 사용 횟수(이 덱)
    taken = collections.defaultdict(set)                    # 정답 → 이미 나온 오답 묶음
    seen = set()                                            # 이 덱에 이미 나온 오답 묶음
    for q in d["questions"]:
        a, ch = q["answer"], q.get("choices") or []
        if not ch: continue
        wr = [c for c in ch if c != a]
        key = frozenset(wr)
        pool = POOLS.get(q["question"])
        if key in seen and pool and len(pool) > len(wr):
            new = pick(a, pool, used[a], taken[a], seen, len(wr))
            it = iter(new)
            q["choices"] = [a if c == a else next(it) for c in ch]
            # 보기 풀이 줄을 새 보기로 다시 쓴다.
            head, sep, rest = q["explanation"].partition("\n\n보기 풀이\n")
            lines, _, tail = rest.partition("\n\n")
            old = {re.sub(r"^[✔✗]\s*", "", l).split(" → ")[0].split(" (다른 과:")[0]: l for l in lines.split("\n")}
            new_lines = [old.get(c) or ("✗ " + c + " → " + G["WHYS"][q["question"]](c)) for c in q["choices"]]
            q["explanation"] = head + sep + "\n".join(new_lines) + "\n\n" + tail
            wr, key = new, frozenset(new); dirty = True; changed += 1
        seen.add(key); taken[a].add(key)
        for w in wr: used[a][w] += 1
    if dirty: json.dump(d, open(p, "w"), ensure_ascii=False, indent=1)
print("오답 묶음을 바꾼 문항", changed)

# ② 틀 · 이름 유래(ax2-0-name2comp): "Scopolia 에서 이름을 딴 성분은?" 변형들이 같은 오답 4개를 쓰던 것.
# 이름 뿌리(학명 앞 4글자)가 안 들어간 성분은 어느 생약 것이든 오답이므로, 같은 덱에서 묶음이 다시 나오면
# 앞 묶음 2개는 남기고 2개를 다른 문항들의 성분 보기에서 바꾼다. 해설에는 보기 목록이 없어 그대로 둔다.
paths = sorted(glob.glob(os.path.join(REPO, "decks/pharmacognosy-refine/ax2-0-name2comp-*.json")))
allc = list(dict.fromkeys(c for p in paths for q in json.load(open(p))["questions"] for c in q["choices"]))
n2 = 0
for p in paths:
    d = json.load(open(p)); dirty = False; seen = set(); use = collections.Counter()
    for q in d["questions"]:
        a, ch = q["answer"], q["choices"]
        wr = [c for c in ch if c != a]; key = frozenset(wr)
        if key in seen:
            root = re.search(r"\] (\S+)", q["question"]).group(1).lower()[:4]
            ok = [c for c in allc if root not in c.lower() and c not in wr and c != a]
            rng.shuffle(ok); ok.sort(key=lambda c: use[c])
            keep = rng.sample(wr, 2)
            new = keep + [c for c in ok if frozenset(keep + [c]) not in seen][:2]
            it = iter(new); q["choices"] = [a if c == a else next(it) for c in ch]
            wr, key = new, frozenset(new); dirty = True; n2 += 1
        seen.add(key); use.update(wr)
    if dirty: json.dump(d, open(p, "w"), ensure_ascii=False, indent=1)
print("이름 유래 문항", n2)
