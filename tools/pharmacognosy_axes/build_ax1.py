# 1번 축(기원식물·약용부위) 덱 생성. 사용: python3 build_ax1.py <study-quiz 경로>
import json, random, sys, os, re
sys.path.insert(0, os.path.dirname(__file__))
from origin_data import D, DECOY
REPO = sys.argv[1]
OUT = os.path.join(REPO, "decks", "pharmacognosy-refine")
FAM = json.load(open(os.path.join(os.path.dirname(__file__), "fam_order.json")))  # [[drug, "콩과 Leguminosae"], ...] 주차 순
fam_of = {d: f for d, f in FAM}
_fo = []
for _d, _f in FAM:
    if _f not in _fo: _fo.append(_f)
order = sorted([d for d, _ in FAM if d in D], key=lambda d: _fo.index(fam_of[d]))
assert len(order) == len(D), set(D) - set(order)
SRC = {"KP": "약전·생약규격집 원문 확인", "J": "족보 보기·정답으로 확인", "N": "공부 노트로 확인", "P": "약전 기원 비교 논문 표로 확인", "G": "⚠ 약전 원문 미확인(일반 지식)"}
rng = random.Random(20261219)
SUBJ = "생약학 족보"
files = []

def deck(name, title, qs):
    d = {"deckId": f"pharmacognosy-refine-{name}", "subject": SUBJ, "title": title, "questions": []}
    for i, q in enumerate(qs, 1):
        q = dict(q); q["id"] = i; d["questions"].append({"id": i, **{k: v for k, v in q.items() if k != "id"}})
    fn = f"{name}.json"
    json.dump(d, open(os.path.join(OUT, fn), "w"), ensure_ascii=False, indent=1)
    files.append("pharmacognosy-refine/" + fn)

def ko_line(drug):
    x = D[drug]
    return f"{x['latin']} = {drug}"

# ── 1-0 약용부위 라틴 용어 ──
TERMS = [  # (라틴, 한국어, 예)
 ("Radix", "뿌리", "Puerariae Radix 갈근, Ginseng Radix 인삼"),
 ("Rhizoma", "뿌리줄기", "Cnidii Rhizoma 천궁, Coptidis Rhizoma 황련"),
 ("Radix et Rhizoma", "뿌리 및 뿌리줄기", "Glycyrrhizae Radix et Rhizoma 감초, Rhei Radix et Rhizoma 대황"),
 ("Tuber", "덩이뿌리 또는 덩이줄기", "Liriopis seu Ophiopogonis Tuber 맥문동(덩이뿌리), Pinelliae Tuber 반하(덩이줄기)"),
 ("Bulbus", "비늘줄기", "Allii Bulbus 대산, Lilii Bulbus 백합, Fritillariae Thunbergii Bulbus 절패모"),
 ("Semen", "씨", "Armeniacae Semen 행인, Cassiae Semen 결명자"),
 ("Fructus", "열매", "Amomi Fructus 사인, Xanthii Fructus 창이자(족보 보기)"),
 ("Flos", "꽃", "Puerariae Flos 갈화"),
 ("Folium", "잎", "Daturae Folium 다투라엽, Belladonnae Folium 벨라돈나엽"),
 ("Herba", "전초(지상부)", "Ephedrae Herba 마황"),
 ("Cortex", "껍질(수피)", "Cinchonae Cortex 기나피, Cinnamomi Cortex 육계"),
 ("Caulis", "줄기", "Sinomeni Caulis et Rhizoma 방기"),
 ("Caulis et Rhizoma", "줄기 및 뿌리줄기", "Sinomeni Caulis et Rhizoma 방기"),
 ("Ramulus", "어린가지", "Cinnamomi Ramulus 계지"),
 ("Pericarpium", "열매껍질", "Citri Unshius Pericarpium 진피"),
 ("Radix cum Rhizoma", "뿌리줄기가 붙은 뿌리", "Glehniae Radix cum Rhizoma 해방풍"),
]
WORDS = [
 ("et", "및(그리고)", "Radix et Rhizoma = 뿌리 및 뿌리줄기"),
 ("seu", "또는", "Liriopis seu Ophiopogonis Tuber = Liriope 또는 Ophiopogon의 덩이뿌리(맥문동)"),
 ("cum", "~와 함께(붙은)", "Glehniae Radix cum Rhizoma = 뿌리줄기가 붙은 뿌리(해방풍)"),
 ("Preparata", "가공한 것(포제·법제)", "Aconiti Lateralis Radix Preparata 부자, Rehmanniae Radix Preparata 숙지황"),
 ("Rubra", "붉은 것", "Ginseng Radix Rubra 홍삼"),
 ("Recens", "신선한 것(날것)", "Zingiberis Rhizoma Recens 생강 (건강은 Zingiberis Rhizoma)"),
 ("Alba", "흰 것", "Atractylodis Rhizoma Alba 백출 (창출은 Atractylodis Rhizoma)"),
 ("Amara", "쓴 것", "Amygdali Semen Amara 고편도(bitter almond)"),
 ("Lateralis", "곁(옆)의", "Aconiti Lateralis Radix Preparata 부자 = 곁뿌리(자근)를 가공한 것"),
]
def term_q(lat, ko, ex, pool, kind):
    wrong = rng.sample([k for _, k, _ in pool if k != ko], 4)
    ch = wrong + [ko]; rng.shuffle(ch)
    expl = f"{lat} = {ko}\n예: {ex}\n\n보기 풀이\n" + "\n".join(
        ("✔ " if c == ko else "✗ ") + c + " → " + next(l for l, k, _ in pool if k == c) for c in ch)
    return {"question": f"[약용부위 {kind}] {lat} 의 뜻은?", "choices": ch, "answer": ko, "explanation": expl}
part_qs = [term_q(l, k, e, TERMS, "용어") for l, k, e in TERMS] + [term_q(l, k, e, WORDS, "수식어") for l, k, e in WORDS]
# 한국어 → 라틴 (주관식, 엄격 채점)
rev = []
for l, k, e in TERMS[:12] + [TERMS[14]]:
    if l in ("Radix et Rhizoma", "Caulis et Rhizoma"): continue
    rev.append({"question": f"[약용부위 쓰기] '{k}'를 뜻하는 라틴 약용부위 용어를 쓰시오.", "answer": l, "strict": True,
                "explanation": f"{k} = {l}\n예: {e}"})
# 부위 함정: 라틴 이름만으로는 헷갈리는 생약
TRICK = ["맥문동", "천문동", "반하", "현호색", "천오", "초오", "부자", "천남성", "삼릉", "천마", "택사", "울금", "아출", "하수오", "백부근", "산약", "방기", "해방풍", "갈화"]
PART_CH = ["뿌리", "뿌리줄기", "덩이뿌리", "덩이줄기", "비늘줄기", "줄기 및 뿌리줄기", "뿌리 및 뿌리줄기", "자근(곁뿌리)을 가공한 것", "모근(덩이뿌리)", "꽃(꽃봉오리)", "씨"]
SHORT = {"맥문동": "덩이뿌리", "천문동": "덩이뿌리", "반하": "덩이줄기", "현호색": "덩이줄기", "천오": "모근(덩이뿌리)", "초오": "덩이뿌리",
         "부자": "자근(곁뿌리)을 가공한 것", "천남성": "덩이줄기", "삼릉": "덩이줄기", "천마": "덩이줄기", "택사": "덩이줄기", "울금": "덩이뿌리",
         "아출": "뿌리줄기", "하수오": "덩이뿌리", "백부근": "덩이뿌리", "산약": "뿌리줄기", "방기": "줄기 및 뿌리줄기", "해방풍": "뿌리 및 뿌리줄기",
         "갈화": "꽃(꽃봉오리)", "강활": "뿌리 및 뿌리줄기"}
trick_qs = []
for d in TRICK:
    ans = SHORT[d]; x = D[d]
    others = [c for c in PART_CH if c != ans and c not in ans and ans not in c and not (("덩이뿌리" in c) and ("덩이뿌리" in ans))]
    # 비슷한 것 먼저
    near = [c for c in others if any(w in c for w in ("덩이", "뿌리", "줄기"))]
    wrong = rng.sample(near, min(4, len(near)))
    ch = wrong + [ans]; rng.shuffle(ch)
    expl = (f"{x['latin']} = {d}\n약전 약용부위: {x['part']}\n기원: " + ", ".join(f"{k} {s}" for k, s in x['plants'])
            + (f"\n참고: {x['note']}" if x['note'] else "") + f"\n근거: {SRC[x['src']]}")
    trick_qs.append({"question": f"[약용부위 · {fam_of[d].split()[1]}] {x['latin']} 의 실제 약용부위는?", "choices": ch, "answer": ans, "explanation": expl})

# ── 1-1 기원식물 ──
main = {d: D[d]["plants"][0][1] for d in D}
sci2info = {}
for d in D:
    for k, s in D[d]["plants"]:
        sci2info.setdefault(s, []).append((k, d))
def genus(s): return s.split()[0]
def desc_plant(s):
    if s in sci2info:
        ks = sci2info[s]
        names = sorted({k for k, _ in ks}); drugs = []
        for _, d in ks:
            if d not in drugs: drugs.append(d)
        return f"{'·'.join(names)} → " + ", ".join(f"{D[d]['latin']} {d}" for d in drugs)
    return None
origin_qs = []
for d in order:
    x = D[d]; own = {s for _, s in x["plants"]}; ans = x["plants"][0][1]
    cands = []
    for k, s in DECOY.get(d, []):
        if s not in own: cands.append((s, f"{k}"))
    fam = fam_of[d]
    same_fam = [main[o] for o in order if o != d and fam_of[o] == fam]
    same_gen = [main[o] for o in order if o != d and genus(main[o]) == genus(ans)]
    rest = [main[o] for o in order if o != d]
    rng.shuffle(same_fam); rng.shuffle(rest)
    picked = []
    for s, _ in cands:
        if s not in picked: picked.append(s)
    for pool in (same_gen, same_fam, rest):
        for s in pool:
            if len(picked) >= 4: break
            if s in own or s in picked: continue
            picked.append(s)
    picked = picked[:4]
    ch = picked + [ans]; rng.shuffle(ch)
    dec = dict(cands)
    lines = []
    for c in ch:
        if c == ans:
            lines.append(f"✔ {c} → " + desc_plant(c))
        else:
            lines.append(f"✗ {c} → " + (dec.get(c) if c in dec else desc_plant(c)))
    origin = ", ".join(f"{k} {s}" for k, s in x["plants"])
    more = "" if len(x["plants"]) == 1 else f"\n(약전 기원 {len(x['plants'])}종 — 대표 종을 정답으로 냄)"
    summ = f"{x['latin']} = {d} = {x['plants'][0][0]}의 {x['part'].split('(')[0]}"
    expl = (f"{summ}\n과: {fam}\n기원: {origin}{more}\n약용부위: {x['part']}"
            + (f"\n참고: {x['note']}" if x['note'] else "") + f"\n근거: {SRC[x['src']]}\n\n보기 풀이\n" + "\n".join(lines))
    origin_qs.append({"question": f"[기원 · {fam.split()[1]}] {x['latin']} 의 기원식물은?", "choices": ch, "answer": ans, "explanation": expl, "_fam": fam})

def chunks(qs, n=10):
    return [qs[i:i + n] for i in range(0, len(qs), n)]
k = 0
for i, c in enumerate(chunks(part_qs), 1):
    deck(f"ax1-0-terms-{i}", f"① 약용부위 용어 {i} · Radix·Rhizoma… 뜻 ({(i-1)*10+1}~{(i-1)*10+len(c)})", c)
deck("ax1-0-write", f"① 약용부위 용어 쓰기 · 한국어 → 라틴 ({len(rev)}문항)", rev)
for i, c in enumerate(chunks(trick_qs), 1):
    deck(f"ax1-0-trick-{i}", f"① 약용부위 함정 {i} · Tuber·덩이뿌리·덩이줄기 ({(i-1)*10+1}~{(i-1)*10+len(c)})", c)
for i, c in enumerate(chunks(origin_qs), 1):
    fams = []
    for q in c:
        f = q["_fam"].split()[0]
        if f not in fams: fams.append(f)
    for q in c: q.pop("_fam")
    deck(f"ax1-origin-{i:02d}", f"① 기원식물 {i:02d} · {'·'.join(fams)} ({(i-1)*10+1}~{(i-1)*10+len(c)})", c)
json.dump(files, open(os.path.join(os.path.dirname(__file__), "ax1_files.json"), "w"), ensure_ascii=False)
print(len(part_qs), len(rev), len(trick_qs), len(origin_qs), len(files))
