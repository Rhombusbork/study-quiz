"""병태생리학 분류 객관식 생성기. 데이터: cards.py. 실행: python3 tools/pathophys/build.py
분류마다 속성마다 두 방향(항목 → 값, 값 → 항목). 오답은 같은 분류의 다른 항목. 값이 겹치면 그 문항은 뺀다.
앱: 과목 '병태생리학' → 📂 묶음 → 덱 20문항."""
import json, os, glob, random, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(ROOT, "decks", "pathophys-mc")
from cards import CATS, GROUPS
rng = random.Random(20261225)
MAXQ = 20
Q = {g: [] for g in GROUPS}


def opts(answer, pool, k=4):
    w = [x for x in pool if x != answer]
    rng.shuffle(w)
    o = [answer] + w[:k]
    rng.shuffle(o)
    return o


for cname, c in CATS.items():
    rows = c["rows"]
    names = [n for n, _ in rows]
    for f in c["fields"]:
        vals = [a.get(f) for _, a in rows]
        for n, a in rows:
            v = a.get(f)
            if not v or vals.count(v) > 1:
                continue
            others = list(dict.fromkeys(x for x in vals if x and x != v))  # 같은 값 여러 번 → 보기 중복 방지
            if len(others) < 2:
                continue
            why = "\n".join(f"{'✔' if m == n else '✗'} {m}: {b.get(f, '-')}" for m, b in rows)
            tag = f"[{c['ch']}장 · {cname}]"
            # 항목 → 값
            ch1 = opts(v, others, min(4, len(others)))
            add_note = " ⓘ" if "ⓘ" in v else ""
            Q[c["grp"]].append(dict(question=f"{tag} {n}의 {f}은(는)?", choices=[x.replace(" ⓘ", "") for x in ch1],
                                    answer=v.replace(" ⓘ", ""), explanation=f"{n} → {f}: {v}{add_note}\n\n같은 분류 정리\n{why}"))
            # 값 → 항목
            # 값 → 항목: 보기 항목의 값이 정답 값과 낱말(·, 구분)을 공유하면 둘 다 맞을 수 있어 뺀다
            def toks(x):
                return {t.strip() for t in str(x).replace(" ⓘ", "").replace(",", "·").split("·") if t.strip()}
            safe = [m for m, b in rows if m == n or not (toks(b.get(f, "")) & toks(v))]
            if len(safe) < 3:
                continue
            ch2 = opts(n, safe, min(4, len(safe) - 1))
            Q[c["grp"]].append(dict(question=f"{tag} {f}이(가) '{v.replace(' ⓘ', '')}'인 {c['label']}은(는)?", choices=ch2,
                                    answer=n, explanation=f"{v} → {n}\n\n같은 분류 정리\n{why}"))

for f in glob.glob(os.path.join(OUT, "*.json")):
    os.remove(f)
os.makedirs(OUT, exist_ok=True)
files, n, total = [], 0, 0
for g, qs in Q.items():
    for i in range(0, len(qs), MAXQ):
        part = qs[i:i + MAXQ]
        n += 1
        cats = list(dict.fromkeys(q["question"].split("]")[0].split("· ")[1] for q in part))
        deck = dict(deckId=f"pathophys-mc-{n:02d}", subject="병태생리학", group=GROUPS[g],
                    title=f"{n:02d}. " + " · ".join(cats), questions=[dict(id=j + 1, **q) for j, q in enumerate(part)])
        fn = f"set-{n:02d}.json"
        json.dump(deck, open(os.path.join(OUT, fn), "w"), ensure_ascii=False, indent=1)
        files.append("pathophys-mc/" + fn); total += len(part)
p = os.path.join(ROOT, "decks", "index.json")
idx = json.load(open(p))
idx["decks"] = [x for x in idx["decks"] if not x.startswith("pathophys-mc/")] + files
json.dump(idx, open(p, "w"), ensure_ascii=False, indent=2)
print(f"분류 {len(CATS)}개 → {total}문항, 덱 {len(files)}개 · " + ", ".join(f"{GROUPS[g]} {len(q)}" for g, q in Q.items()))
