# ④ 성분·효능 묶음 문항에서 데리스근(rotenone · 농업용 살충제) 짝이 겹치는 콩과 문항 두 개의 이웃 생약을 바꾼다.
import json, os, sys
REPO = sys.argv[1]
SW = [("ax4-use-s01.json", "Puerariae Radix", ("physostigmine", "초기 녹내장(동공 수축·안압 저하)", "카라발두(Physostigmatis Semen)")),
      ("ax4-use-s01.json", "Glycyrrhizae Radix et Rhizoma", ("formononetin", "지한(도한·자한)", "황기(Astragali Radix)"))]
OLD = ("rotenone", "농업용 살충제", "데리스근(Tuba Radix)")
n = 0
for fn, lat, new in SW:
    p = os.path.join(REPO, "decks/pharmacognosy-refine", fn); d = json.load(open(p))
    for q in d["questions"]:
        if lat in q["question"] and "묶음" in q["question"] and any(OLD[1] in c for c in q.get("choices", [])):
            def r(s):
                for a, b in zip(OLD, new): s = s.replace(a, b)
                return s
            assert OLD[1] not in q["answer"]
            q["choices"] = [r(c) for c in q["choices"]]
            q["explanation"] = "\n".join(r(l) if l.startswith("✗ ") else l for l in q["explanation"].split("\n"))
            assert len(set(q["choices"])) == len(q["choices"]) and q["answer"] in q["choices"]
            n += 1
    json.dump(d, open(p, "w"), ensure_ascii=False, indent=1)
print("바꾼 문항", n)
