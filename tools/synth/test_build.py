#!/usr/bin/env python3
"""build.py·map.py·pdf.py 시험: 장난감 테마를 임시 폴더에 만들어 앱 검사기를 돌리고, 일부러 틀린 문항은 모두 잡히는가.

~/study/.tools/venv/bin/python tools/synth/test_build.py [남길 폴더]   (폴더를 주면 결과를 그 안에 남긴다)
"""
import copy, json, shutil, sys, tempfile
import numpy as np
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build as B  # noqa: E402
from schema import cell, concept, fact, load, rxn, table  # noqa: E402
from test_check import GOOD  # noqa: E402

R = ["C", "CC", "CCC", "CCCC", "CC(C)C", "c1ccccc1C", "C1CCCCC1C", "C=CC", "CC(C)CC", "CCCCC", "COCC"]   # 끝 탄소에 치환기


def toy():
    fs = []
    for i, r in enumerate(R):
        s = lambda x: f"[[smi:{r}{x}]]"
        fs.append(fact(f"a{i}", "①", f"생성물은?\n[[rxn:{r}O>>?|PBr₃]]", s("Br"),
                       [(s("Cl"), "할로젠을 잘못 봄"), (s("OC"), "에터로 착각"), (s("I"), "아이오딘화와 혼동")], "OH가 Br로 바뀐다",
                       page="999", concept="c0" if i == 0 else ""))
        fs.append(fact(f"b{i}", "①", f"이 변환의 시약은? (보기 {i})\n[[rxn:{r}O>>{r}Cl|?]]", "SOCl₂",
                       [("PBr₃", "Br가 들어간다"), ("NaCl", "OH는 못 떠난다"), (f"시약 {i}", "장난감 오답")], "OH를 떠나기 쉽게 바꾼다", page="999"))
    cs = [concept(f"c{i}", f"옳은 문장 {i}번이다", f"틀린 문장 {i}번이다", f"까닭 {i}", "999") for i in range(8)]
    rx = [rxn("x1", "999", "CCO", "HBr", "CCBr"), rxn("x2", "999", "CCO", "PBr₃", "CCBr"),
          rxn("x3", "999", "CCO", "TsCl", "CCOS(C)(=O)=O"), rxn("x4", "999", "CCO", "?", "CCI", warn="흐림")]
    return dict(id="T99", name="장난감", section="0.0", pages="999", reactions=rx, left_out=[], concepts=cs, facts=fs,
                mechanisms=[load("_sample")["mechanisms"][0], dict(GOOD["SN1 t-BuOH + HBr"], title="3차 알코올 + HBr")],
                nodes={"알코올": "*O", "브로민화 알킬": "*Br", "설폰산 에스터": "*OS(*)(=O)=O"},
                cells=[cell("알코올", "브로민화 알킬", "할로젠화 수소", "HBr", ["x1"], "3차는 SN1, 1차는 SN2"),
                       cell("알코올", "브로민화 알킬", "인 시약", "PBr₃", ["x2"], "SN2라 입체가 반전된다"),
                       cell("알코올", "설폰산 에스터", "설폰일 염화물", "TsCl, 피리딘", ["x3"], "C–O 결합은 그대로라 입체 유지")],
                compare=[table("비교", ["시약", "입체"], [["HBr", "섞임"], ["PBr₃", "반전"],
                                      ["(PhCH₂O)₂P(O)OH", "유지"], ["Nanaomycin A를 얻는 길", "유지"]])])   # 화학식 속 (O) 와 물질 이름의 A 는 책 그림 기호가 아니다


def f0(**kw):
    def go(t):
        t["facts"][0].update(kw)
    return go


W = lambda *s: [(x, "오해") for x in s]
BAD = {  # 이름: (고치는 법, 오류 글에 있어야 하는 말)
    "깨진 SMILES": (f0(answer="[[smi:C(C]]"), "SMILES 오류"),
    "같은 구조 보기 둘": (f0(wrong=W("[[smi:BrC]]", "[[smi:CCl]]", "[[smi:CI]]")), "같은 보기"),
    "입체 표시 빠진 오답": (f0(answer="[[smi:C[C@H](Br)CC]]", wrong=W("[[smi:CC(Br)CC]]", "[[smi:CCl]]", "[[smi:CI]]")), "정답이 둘"),
    "질문에 정답(글)": (f0(ask="PBr₃ 은 어떤 시약인가?", answer="PBr₃", wrong=W("HBr", "HCl", "HI")), "정답이 드러난다"),
    "질문에 정답(구조)": (f0(ask="[[rxn:CO>>CBr]] 생성물은?"), "정답이 드러난다"),
    "정답만 길다": (f0(ask="왜?", answer="아주 길고 자세하게 쓴 정답이라 눈에 띈다", wrong=W("가", "나", "다")), "정답만 길다"),
    "오해 안 적음": (f0(wrong=[("[[smi:CCl]]", ""), ("[[smi:CF]]", "ㄱ"), ("[[smi:CI]]", "ㄴ")]), "노리는 오해"),
    "오답 두 개": (f0(wrong=W("[[smi:CCl]]", "[[smi:CI]]")), "오답이 2개"),
    "쪽 없음": (f0(page=""), "쪽"),
    "오답 묶음 재사용": (lambda t: t["facts"][1].update(wrong=t["facts"][3]["wrong"]), "똑같다"),
    "같은 개념 오답 겹침": (lambda t: t["facts"][2].update(concept="c0", wrong=t["facts"][0]["wrong"][:2] + W("[[smi:CCF]]")), "절반"),
    "없는 개념": (f0(concept="zz"), "개념 zz"),
    "없는 축": (f0(axis="⑨"), "축"),
    "금지 글자": (f0(why="**굵게**"), "쓰지 않는 글자"),
    "책 그림 기호": (lambda t: t["compare"][0]["rows"].append(["옥소늄 중간체 A", "유지"]), "책 그림 기호"),
    "책 그림 기호(괄호)": (f0(why="sulfite(A)가 된다"), "책 그림 기호"),
    "책 그림 기호(교재의 A)": (f0(why="중간체(교재의 A)를 거친다"), "책 그림 기호"),
    "내부 번호": (lambda t: t["mechanisms"][0].update(source="m02 를 보세요"), "내부 이름"),
    "내부 파일 이름": (f0(why="확인할_것 34 를 본다"), "내부 이름"),
    "그림 글의 백틱": (lambda t: t["mechanisms"][0].update(source="`교재에 없음`"), "백틱"),
    "시트와 덱의 용어": (f0(why="이온이 물층으로 간다"), "책 표기"),
    "질문에 빠진 시약": (f0(ask="생성물은?\n[[rxn:CCO>>?|염기]]", why="PBr₃의 인에 산소가 붙는다", reaction="x2"), "반응식에 없다"),
    "화살표 위 SMILES": (f0(ask="생성물은?\n[[rxn:NCCO>>?|C1CO1]]"), "화살표 글자가 SMILES"),
    "화살표 위아래 겹침": (f0(ask="생성물은?\n[[rxn:CCO>>?|i) c-HCl, CH₃CO₂H|CH₃CO₂H, 환류]]"), "두 번"),
    "홀로 있는 이온": (f0(ask="생성물은?\n[[rxn:CC[O-].[K+]>>?|CH₃I]]"), "홀로 그려지는 이온"),
    "고리 번호 겹침": (f0(ask="무엇인가?\n[[smi:C1CCC(OCc1ccccc1)CC1]]"), "큰 고리"),
    "지도에 빠진 반응": (lambda t: t["cells"].pop(), "0칸"),
    "지도에 두 번": (lambda t: t["cells"][0]["reactions"].append("x2"), "2칸"),
    "지도에 확인 안 된 반응": (lambda t: t["cells"][0]["reactions"].append("x4"), "확인 안 된"),
    "확인 안 된 반응으로 문항": (f0(reaction="x4"), "확인 안 된"),
    "비교표 칸 수": (lambda t: t["compare"][0]["rows"].append(["하나"]), "칸 수"),
    "답이 드러나는 제목": (lambda t: t["mechanisms"][0].update(title="HBr: 삼차 쪽이 끊긴다"), "제목이 문장"),
    "메커니즘 화살표 빠짐": (lambda t: t["mechanisms"][0]["steps"][0]["arrows"].pop(), "1단계"),
}


def main():
    fail = 0
    for name, (change, word) in BAD.items():
        t = copy.deepcopy(toy())
        change(t)
        errs = B.errors(t)
        ok = any(word in e for e in errs)
        fail += not ok
        print("✅" if ok else "❌", "잡음:", name, "" if ok else errs)

    asks = toy()
    asks["facts"][1]["axis"] = "②"
    learn = lambda text: [e for e in B.errors(asks, "## 원리\n\n" + text) if "공부 기록에 없다" in e]     # 묻는 시약은 공부 기록에 나와야 한다
    ok = learn("장난감 글.") and not learn("SOCl₂를 쓴다.")
    fail += not ok
    print("✅" if ok else "❌", "잡음: 공부 기록에 없는 시약을 물음")

    root = Path(sys.argv[1] if len(sys.argv) > 1 else tempfile.mkdtemp())
    repo = B.HERE.parents[1]
    (root / "decks").mkdir(parents=True, exist_ok=True)
    (root / "decks/index.json").write_text('{"decks": [], "pinned": []}')
    bez = lambda *q: B.mech._bez(*(B.mech.np.array(x, float) for x in q))     # 제 몸을 가로지르는 화살표를 알아보는가
    assert B.mech._knot(bez((0, 0), (100, 60), (-60, 60), (40, 0))) and not B.mech._knot(bez((0, 0), (0, 60), (40, 60), (40, 0)))
    thin = np.zeros((100, 400), bool)                  # 70점 곡선이 건너뛰는 가는 획도 겹침으로 센다
    thin[:, 200:202] = True
    assert B.mech._crossed(thin, np.array([[10.0, 50], [390, 50]]), 1) and not B.mech._crossed(thin, np.array([[10.0, 50], [190, 50]]), 1)
    tet = dict(smi="[CH3:1][C:2]([O-:3])([Cl:4])[O:5]C", xy=np.array([[-1, 0], [0, 0], [.9, .4], [.9, -.4], [0, 1], [1, 2]], float))
    got = B.mech.reshape(tet, [("spread", 2)])         # 붐비는 중심을 90도씩 벌리고 결합 길이는 그대로
    arm = got[[0, 2, 3, 4]]
    assert sorted(round(float(a @ b), 6) for k, a in enumerate(arm / np.linalg.norm(arm, axis=1)[:, None]) for b in (arm / np.linalg.norm(arm, axis=1)[:, None])[k + 1:]) == [-1, -1, 0, 0, 0, 0]
    assert np.allclose(np.linalg.norm(got[5] - got[4]), np.linalg.norm(tet["xy"][5] - tet["xy"][4]))
    ang = B.mech.charge_angle                    # 전하 자리: 빈 쪽이면 그대로(None), 결합에 붙으면 옮기고, 곧은 N≡C 는 선에서 80도 떨어진다
    assert ang([180, 270]) is None and 70 <= ang([30, 150, 270]) <= 110 and 75 <= ang([0, 180], room=80) <= 105
    room = lambda smi, k: B.mech.sign_room(B.Chem.MolFromSmiles(smi).GetAtomWithIdx(k))
    assert room("[I-]", 0) is None and room("CC#[O+]", 2) == 80 and ang([-30], room=80) is not None and room("C[N+]#[C-]", 1) == 80 and room("CC(=O)[O-]", 3) is None and room("C[O+](C)C", 1) == 45
    for smi in ("[C:2]([CH3:1])([CH3:3])([O:5][H:6])[CH2:4][H:9]", "[CH3:1][CH:2]([H:3])[CH3:4]", "[Br:8][C:1]1=[C:2]([H:4])C=CC=C1"):
        out = B.mech.parse(B.mech.bare(dict(smi=smi))["smi"])
        assert not [a for a in out.GetAtoms() if a.GetAtomicNum() == 1 and a.GetNeighbors()[0].GetAtomicNum() == 6], smi
        assert B.Chem.AddHs(out).GetNumAtoms() == B.Chem.AddHs(B.mech.parse(smi)).GetNumAtoms(), smi
    wide = lambda both: B.mech.np.array(B.mech._rxn_arrow(["공명"], [], both))[:, 10:30].min() == 0 and B.mech.np.array(B.mech._rxn_arrow(["공명"], [], both).convert("L"))[:, 29].tolist().count(0) > 10
    assert wide(True) and not wide(False)        # 공명은 ↔, 반응은 →
    t, ids = toy(), root / "ids.json"
    done, real = {}, B.mech.pictures             # 두 번째 만들기는 번호만 보므로 같은 그림을 다시 그리지 않는다
    def once(m):
        if m["id"] not in done:
            done[m["id"]] = real(m)
        return done[m["id"]]
    B.mech.draw_all = lambda ms: {m["id"]: once(m) for m in ms}
    errs = B.errors(t)
    assert not errs, errs
    made = B.build(t, root, root / "T99_장난감", ids, "## 원리\n\n장난감 글.")
    B.report(made, root)
    read = lambda: {(p, q["id"]): q["question"] + str(q["answer"]) for p in made for q in json.loads((root / "decks" / p).read_text())["questions"]}
    before = read()
    ok = B.verify(root, made)

    # 문항 하나를 지우고 하나를 맨 앞에 넣어 다시 만들어도 남은 문항의 번호가 그대로인가
    gone = t["facts"].pop(3)
    t["facts"].insert(0, dict(gone, id="new", ask="새 문항?\n[[rxn:CCCCCCO>>CCCCCCCl|?]]"))
    made = B.build(t, root, root / "T99_장난감", ids)
    after = read()
    keep = {v: k for k, v in after.items()}
    moved = [v for k, v in before.items() if v in keep and keep[v] != k]
    dead = [k for k, v in before.items() if v not in keep and k in after]
    print("✅" if not moved and not dead else "❌", f"다시 만들기: 번호가 바뀐 문항 {len(moved)}, 지운 번호를 다시 쓴 것 {len(dead)}")
    ok &= not moved and not dead and B.verify(root, made)

    # 그리다가 끊겨도 앞서 만든 그림이 남는가
    files = lambda: {p: p.read_bytes() for p in root.rglob("*") if p.suffix in (".webp", ".png")}
    had, card = files(), B.tmap.draw
    def stop(*_):
        raise KeyboardInterrupt
    B.tmap.draw = stop
    try:
        B.build(dict(t, cells=t.get("cells") or [1]), root, root / "T99_장난감", ids)
        kept = False
    except KeyboardInterrupt:
        kept = bool(had) and files() == had
    B.tmap.draw = card
    print("✅" if kept else "❌", f"그리다가 끊김: 앞 그림 {len(had)}장이 그대로")
    ok &= kept
    print("덱:", *made)
    if len(sys.argv) < 2:
        shutil.rmtree(root)
    else:
        for d in ("js", "css", "index.html"):
            if not (root / d).exists():
                (root / d).symlink_to(repo / d)
    print("❌ 실패" if fail or not ok else "✅ 전부 통과")
    sys.exit(bool(fail or not ok))


if __name__ == "__main__":
    main()
