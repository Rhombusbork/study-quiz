# ⑧ 빈 유형: (가) 라틴 생약명 ↔ 한국어 생약명, (나) 효능 → 생약. 사용: python3 build_ax8.py <study-quiz 경로>
import json, os, random, re, sys, importlib.util
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from origin_data import D
REPO = sys.argv[1]; OUT = os.path.join(REPO, "decks", "pharmacognosy-refine")
FAM = json.load(open(os.path.join(H, "fam_order.json"))); fam = dict(FAM)
FQ = json.load(open(os.path.join(H, "freq.json")))
LAT = {d: D[d]["latin"] for d in D}
LAT.update({"건강": "Zingiberis Rhizoma", "생강": "Zingiberis Rhizoma Recens", "숙지황": "Rehmanniae Radix Preparata", "홍삼": "Ginseng Radix Rubra"})
fo = []
for d, f in FAM:
    if f not in fo: fo.append(f)
ORDER = sorted([d for d, _ in FAM], key=lambda d: fo.index(fam[d]))
# ④ 데이터(E) 불러오기: build_ax45.py의 데이터 부분만 실행
src = open(os.path.join(H, "build_ax45.py")).read()
data_part = src.split("FALSE_POOL = [")[0]
ns = {"__file__": os.path.join(H, "build_ax45.py")}; exec(data_part, ns); E = ns["E"]
rng = random.Random(8)
def grade(d): return "족보 등급 " + (f"{FQ[d][0]} ({FQ[d][1]}개 연도 출제)" if d in FQ else "C (출제 없음)")
def head(d): return f"{LAT[d]} = {d} ({fam[d]})"
qs = []
# (가-1) 라틴 → 한국어 (주관식)
for d in ORDER:
    qs.append({"question": f"[라틴명 · {fam[d].split()[1]}] {LAT[d]} 의 한국어 생약명을 쓰시오.", "answer": d, "strict": True,
               "explanation": f"{head(d)}\n기원: " + (", ".join(f"{k} {s}" for k, s in D[d]['plants']) if d in D else "(같은 식물 가공품 — ⑦ 참고)") + f"\n{grade(d)}\n근거: 기존 이름 축·족보(라틴명), origin_data"})
# (가-2) 한국어 → 라틴 (객관식)
def first(l): return l.split()[0]
for d in ORDER:
    ans = LAT[d]
    look = [LAT[o] for o in ORDER if o != d and first(LAT[o]) == first(ans) and LAT[o] != ans]
    same = [LAT[o] for o in ORDER if o != d and fam[o] == fam[d] and LAT[o] != ans]
    rest = [LAT[o] for o in ORDER if o != d and LAT[o] != ans]
    rng.shuffle(same); rng.shuffle(rest)
    pick = []
    for pool in (look, same, rest):
        for l in pool:
            if l not in pick and len(pick) < 4: pick.append(l)
    ch = pick + [ans]; rng.shuffle(ch)
    inv = {v: k for k, v in LAT.items()}
    qs.append({"question": f"[라틴명 고르기 · {fam[d].split()[1]}] {d}의 라틴 생약명은?", "choices": ch, "answer": ans,
               "explanation": f"{head(d)}\n{grade(d)}\n\n보기 풀이\n" + "\n".join(("✔ " if c == ans else "✗ ") + f"{c} → {inv[c]}" for c in ch)})
# (가-3) 한국어 → 라틴 쓰기 (족보 S 등급만, 주관식)
for d in ORDER:
    if FQ.get(d, ["C"])[0] == "S":
        qs.append({"question": f"[라틴명 쓰기 · {fam[d].split()[1]}] {d}의 라틴 생약명을 쓰시오.", "answer": LAT[d], "strict": True,
                   "explanation": f"{head(d)}\n{grade(d)} — 족보에서 라틴명을 직접 쓰게 한 예: 갈화 Puerariae Flos(2020-2·2021-2·2023-1·2024-1), 개자·대산·대황(2024-1·2025-2)"})
# (나) 효능 → 생약 (객관식): 대표 효능을 주고 생약 고르기
def toks(s): return {t for t in re.split(r"[\s·,()/]+", s) if len(t) >= 2}
STOPW = {"작용", "치료", "효과", "질환", "증상", "사용", "억제", "촉진", "개선"}
alltext = {o: " ".join([E[o]["eff"]] + [x.split("|")[0] for x in E[o]["extras"]]) for o in E}
for d in ORDER:
    if d not in E or not E[d]["eff"]: continue
    eff = E[d]["eff"]
    names = sorted(LAT, key=len, reverse=True)
    eff = re.sub(r"\s*\([^)]*\)", lambda m: "" if any(k in m.group(0) for k in names) else m.group(0), eff)
    if any(k in eff for k in names): continue   # 효능 글에 생약 이름이 들어 있으면 답이 보이므로 뺌
    key = toks(eff) - STOPW
    ok = [o for o in ORDER if o != d and o in E and not (key & toks(alltext[o]))]
    if len(ok) < 4: continue
    same = [o for o in ok if fam[o] == fam[d]]; other = [o for o in ok if fam[o] != fam[d]]
    rng.shuffle(same); rng.shuffle(other)
    pick = (same + other)[:4]
    ch = pick + [d]; rng.shuffle(ch)
    expl = (f"{head(d)}\n대표 효능: {eff}" + (f" — {E[d]['rep']}" if E[d]['rep'] else "") +
            (f"\n참고: {E[d]['link']}" if E[d]['link'] else "") + f"\n{grade(d)}\n\n보기 풀이\n" +
            "\n".join(("✔ " if c == d else "✗ ") + f"{c} ({LAT[c]}) → {E[c]['eff']}" for c in ch) + "\n근거: ④ 효능 데이터(창작 해설·족보)")
    qs.append({"question": f"[효능→생약 · {fam[d].split()[1]}] '{eff}'에 쓰는 생약은?", "choices": ch, "answer": d, "explanation": expl})
blocks = {"name": [q for q in qs if q["question"].startswith("[라틴명 · ")],
          "pick": [q for q in qs if q["question"].startswith("[라틴명 고르기")],
          "write": [q for q in qs if q["question"].startswith("[라틴명 쓰기")],
          "use2drug": [q for q in qs if q["question"].startswith("[효능→생약")]}
label = {"name": "⑧ 라틴명→생약명", "pick": "⑧ 생약명→라틴명 고르기", "write": "⑧ 라틴명 쓰기", "use2drug": "⑧ 효능→생약"}
files = []
for k, L in blocks.items():
    for i in range(0, len(L), 10):
        c = L[i:i + 10]; nn = i // 10 + 1; name = f"ax8-{k}-{nn:02d}"
        json.dump({"deckId": f"pharmacognosy-refine-{name}", "subject": "생약학 족보", "title": f"{label[k]} {nn:02d} ({i+1}~{i+len(c)})",
                   "questions": [{"id": j, **q} for j, q in enumerate(c, 1)]}, open(os.path.join(OUT, name + ".json"), "w"), ensure_ascii=False, indent=1)
        files.append(f"pharmacognosy-refine/{name}.json")
json.dump(files, open(os.path.join(H, "ax8_files.json"), "w"))
print({k: len(v) for k, v in blocks.items()})
