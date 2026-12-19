# ③ 과 문제를 과 순서 없이 섞는다. ★/드묾/기초 구분과 10문항 세트 유지, 같은 과 정답이 한 세트에 몰리지 않게 과별로 돌려 가며 배치.
import json, os, re, sys, random
from collections import defaultdict
REPO = sys.argv[1]; rng = random.Random(3)
idx = json.load(open(os.path.join(REPO, "decks/index.json")))
for grp in ("fam-s", "fam-r", "famname-b"):
    paths = [p for p in idx["decks"] if re.search(rf"/ax3-{grp}\d+\.json$", p)]
    if not paths: continue
    decks = [json.load(open(os.path.join(REPO, "decks", p))) for p in paths]
    qs = [q for d in decks for q in d["questions"]]
    by = defaultdict(list)
    for q in qs: by[q["answer"]].append(q)
    for v in by.values(): rng.shuffle(v)
    N = len(qs); keyed = []
    for k, v in by.items():
        off = rng.random()
        for i, q in enumerate(v): keyed.append(((i + off) * N / len(v) + rng.random() * 0.5, q))
    out = [q for _, q in sorted(keyed, key=lambda t: t[0])]
    # 같은 과가 바로 이어지지 않게 한 번 더 확인·교환
    for i in range(1, len(out)):
        if out[i]["answer"] == out[i-1]["answer"]:
            for j in range(i + 1, len(out)):
                if out[j]["answer"] != out[i-1]["answer"] and (i + 1 >= len(out) or out[j]["answer"] != out[i+1]["answer"]):
                    out[i], out[j] = out[j], out[i]; break
    star = grp == "fam-s"
    for n, p in enumerate(paths):
        c = out[n*10:(n+1)*10]; d = decks[n]
        head = "★ ③ 과" if star else ("③ 과 (드묾)" if grp == "fam-r" else "③ 과 이름")
        d["title"] = f"{head} {n+1:02d} · 섞음 ({n*10+1}~{n*10+len(c)})"
        d["questions"] = [{**q, "id": i} for i, q in enumerate(c, 1)]
        json.dump(d, open(os.path.join(REPO, "decks", p), "w"), ensure_ascii=False, indent=1)
    worst = max(max(__import__("collections").Counter(q["answer"] for q in out[i:i+10]).values()) for i in range(0, len(out), 10))
    print(grp, len(out), "한 세트 안 같은 과 최대", worst)
