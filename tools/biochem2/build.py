"""약품생화학Ⅱ 예상 서술형 덱 생성기. 데이터: mid.py, final.py. 실행: python3 tools/biochem2/build.py
주제 순서대로 20문항씩 덱을 만든다. 서술형: answer = 채점 키워드, explanation = 모범답안 + 키워드."""
import json, os, glob, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(ROOT, "decks", "biochem2-pred")  # biochem2/ 는 sheet2deck가 통째로 다시 만들므로 따로
import mid, final
MAXQ = 20
NOTE = " (서술형 — 답을 쓴 뒤 모범답안·채점 키워드와 비교하고, 맞았으면 '맞은 걸로 처리')"


def decks(tag, label, Q):
    out, i = [], 0
    for k in range(0, len(Q), MAXQ):
        part = Q[k:k + MAXQ]
        ths = list(dict.fromkeys(t for t, *_ in part))
        n = k // MAXQ + 1
        qs = []
        for j, (th, p, stem, kw, ans) in enumerate(part):
            qs.append(dict(id=j + 1, question=f"[{label} 예상 {p} · {th}] {stem}{NOTE}", answer=[kw],
                           explanation="모범답안:\n" + "\n".join("• " + a for a in ans) + f"\n\n✅ 채점 키워드: {kw}"
                           + ("\n(ⓘ = 레닌저 밖 일반 지식 포함)" if any("ⓘ" in a for a in ans) else "")))
        d = dict(deckId=f"biochem2-pred-{tag}-{n:02d}", subject="생화학", group="생화학Ⅱ 예상 서술 모음",
                 title=f"{label} 예상 {n:02d} · " + " / ".join(ths), questions=qs)
        fn = f"pred-{tag}-{n:02d}.json"
        json.dump(d, open(os.path.join(OUT, fn), "w"), ensure_ascii=False, indent=1)
        out.append("biochem2-pred/" + fn)
    return out


for f in glob.glob(os.path.join(OUT, "pred-*.json")):
    os.remove(f)
os.makedirs(OUT, exist_ok=True)
files = decks("mid", "중간", mid.Q) + decks("final", "기말", final.Q)
p = os.path.join(ROOT, "decks", "index.json")
idx = json.load(open(p))
idx["decks"] = [x for x in idx["decks"] if not x.startswith("biochem2-pred/")] + files  # 예상 모음은 생화학 묶음들 뒤에
if "biochem2-pred" not in idx.setdefault("pinned", []):
    idx["pinned"].insert(0, "biochem2-pred")
json.dump(idx, open(p, "w"), ensure_ascii=False, indent=2)
print(f"중간 {len(mid.Q)} · 기말 {len(final.Q)} 문항 → 덱 {len(files)}개")
