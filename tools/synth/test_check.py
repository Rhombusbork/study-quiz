#!/usr/bin/env python3
"""check.py 시험: 옳은 메커니즘은 모두 통과하고, 일부러 틀린 것은 모두 '맞는 까닭으로' 잡히는가.

~/study/.tools/venv/bin/python tools/synth/test_check.py
"""
import copy, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check import check_mech, substrate  # noqa: E402
from schema import load, mech, mol, step  # noqa: E402

st = lambda l, r, arrows, **k: step("", "", [x if isinstance(x, dict) else mol(x) for x in l],
                                    [x if isinstance(x, dict) else mol(x) for x in r], arrows, "", **k)
new = lambda s, **k: mol(s, reagent=True, **k)

GOOD = {
    "SN2": load("_sample")["mechanisms"][0],
    "SN1 t-BuOH + HBr": mech("sn1", "", "HBr", [
        st(["[CH3:1][C:2]([CH3:3])([CH3:4])[OH:5]", new("[H:6][Br:7]")],
           ["[CH3:1][C:2]([CH3:3])([CH3:4])[OH+:5][H:6]", "[Br-:7]"], [(5, 6), ((6, 7), 7)]),
        st([mol("[CH3:1][C:2]([CH3:3])([CH3:4])[OH+:5][H:6]", roles={5: "lg"})],
           ["[CH3:1][C+:2]([CH3:3])[CH3:4]", "[OH:5][H:6]"], [((2, 5), 5)]),
        st(["[CH3:1][C+:2]([CH3:3])[CH3:4]", "[Br-:7]"], ["[CH3:1][C:2]([CH3:3])([CH3:4])[Br:7]"], [(7, 2)])]),
    "산 염화물 + 아민": mech("acyl", "", "MeNH2", [
        st(["[CH3:1][C:2](=[O:3])[Cl:4]", new("[CH3:5][NH:6][H:7]")],
           ["[CH3:1][C:2]([O-:3])([Cl:4])[NH+:6]([CH3:5])[H:7]"], [(6, 2), ((2, 3), 3)]),
        st(["[CH3:1][C:2]([O-:3])([Cl:4])[NH+:6]([CH3:5])[H:7]"],
           ["[CH3:1][C:2](=[O:3])[NH+:6]([CH3:5])[H:7]", "[Cl-:4]"], [(3, (3, 2)), ((2, 4), 4)]),
        st(["[CH3:1][C:2](=[O:3])[NH+:6]([CH3:5])[H:7]", new("[CH3:8][NH2:9]")],
           ["[CH3:1][C:2](=[O:3])[NH:6][CH3:5]", "[CH3:8][NH2+:9][H:7]"], [(9, 7), ((7, 6), 6)])]),
    "E2 (새 이중결합 E)": mech("e2", "", "EtO-", [
        st(["[CH3:1][C@@H:2]([H:3])[C@H:4]([CH3:5])[Br:6]".replace("[C@@H:2]", "[CH:2]"), new("[CH3:7][CH2:8][O-:9]")],
           ["[CH3:1]/[CH:2]=[CH:4]/[CH3:5]", "[CH3:7][CH2:8][O:9][H:3]", "[Br-:6]"],
           [(9, 3), ((3, 2), (2, 4)), ((4, 6), 6)], stereo="(S)→평면, 새 이중결합 →(E)")]),
    "수소 음이온 이동": mech("shift", "", "", [
        st(["[CH3:1][C:2]([CH3:3])([H:4])[CH+:5][CH3:6]"], ["[CH3:1][C+:2]([CH3:3])[CH:5]([H:4])[CH3:6]"], [((2, 4), 5)])]),
    "NaBH4 환원": mech("red", "", "NaBH4", [
        st(["[CH3:1][C:2](=[O:3])[CH3:4]", new("[H:5][BH3-:6]")],
           ["[CH3:1][C:2]([O-:3])([H:5])[CH3:4]", "[BH3:6]"], [((6, 5), 2), ((2, 3), 3)])]),
    "에폭사이드 열기 (반전)": mech("epox", "", "N3-", [
        st(["[CH3:1][CH:2]1[CH2:3][O:4]1".replace("[CH:2]", "[C@H:2]"), new("[N-:5]=[N+]=[N-]")],
           ["[CH3:1][C@H:2]([O-:4])[CH2:3][N:5]=[N+]=[N-]"], [(5, 3), ((3, 4), 4)])]),
    "벤젠 고리 (케쿨레 배치)": mech("ear", "", "Br+", [
        st(["[cH:1]1[cH:2][cH:3][cH:4][cH:5][cH:6]1", new("[Br:7][Br+:8][Fe-](Br)(Br)Br")],
           ["[CH:1]1([Br:7])[CH+:2][CH:3]=[CH:4][CH:5]=[CH:6]1", "[Br:8][Fe-](Br)(Br)Br"],
           [((2, 1), 7), ((7, 8), 8)])]),
    "벤자인 생성 (고리 결합 차수 +1)": mech("aryne", "", "t-BuO-", [
        st([mol("[Br:8][C:1]1=[C:2]([H:4])C=CC=C1", roles={4: "h", 8: "lg"}),
            new("[CH3:5][C:6]([CH3:7])([CH3:9])[O-:3]", roles={3: "nu"})],
           ["[C:1]1#[C:2]C=CC=C1", mol("[CH3:5][C:6]([CH3:7])([CH3:9])[O:3][H:4]", roles={4: "h"}),
            mol("[Br-:8]", roles={8: "lg"})],
           [(3, 4), ((2, 4), (2, 1)), ((1, 8), 8)])]),
    "페놀 음이온 벤질화": mech("pho", "", "BnCl", [
        st(["[O-:1]c1ccccc1", new("[CH2:2]([Cl:3])c1ccccc1")], ["[O:1]([CH2:2]c1ccccc1)c1ccccc1", "[Cl-:3]"],
           [(1, 2), ((2, 3), 3)])]),
    "고리에서 cis→trans 반전": mech("ring", "", "NaN3", [
        st(["[CH3:1][C@H:2]1CC[C@@H:3]([O:4][S:5](C)(=O)=O)CC1", new("[N-:6]=[N+]=[N-]")],
           ["[CH3:1][C@H:2]1CC[C@H:3]([N:6]=[N+]=[N-])CC1", "[O-:4][S:5](C)(=O)=O"], [(6, 3), ((3, 4), 4)],
           stereo="(s)→(r) 반전")]),
    "DMAP 아실화 (방향족 N)": mech("dmap", "", "DMAP", [
        st(["[CH3:1][C:2](=[O:3])[Cl:4]", new("CN(C)c1cc[n:5]cc1")],
           ["[CH3:1][C:2]([O-:3])([Cl:4])[n+:5]1ccc(N(C)C)cc1"], [(5, 2), ((2, 3), 3)]),
        st(["[CH3:1][C:2]([O-:3])([Cl:4])[n+:5]1ccc(N(C)C)cc1"],
           ["[CH3:1][C:2](=[O:3])[n+:5]1ccc(N(C)C)cc1", "[Cl-:4]"], [(3, (3, 2)), ((2, 4), 4)])]),
    "SOCl2 (S=O에 첨가)": mech("socl2", "", "SOCl2", [
        st(["[CH3:1][CH2:2][O:3][H:4]", new("[O:5]=[S:6]([Cl:7])[Cl:8]")],
           ["[CH3:1][CH2:2][O+:3]([H:4])[S:6]([O-:5])([Cl:7])[Cl:8]"], [(3, 6), ((6, 5), 5)]),
        st(["[CH3:1][CH2:2][O+:3]([H:4])[S:6]([O-:5])([Cl:7])[Cl:8]"],
           ["[CH3:1][CH2:2][O+:3]([H:4])[S:6](=[O:5])[Cl:7]", "[Cl-:8]"], [(5, (5, 6)), ((6, 8), 8)])]),
    "TBAF 탈보호 (5배위 Si)": mech("tbaf", "", "TBAF", [
        st(["[CH3:1][O:2][Si:3](C)(C)C(C)(C)C", new("[F-:4]")],
           ["[CH3:1][O:2][Si-:3]([F:4])(C)(C)C(C)(C)C"], [(4, 3)]),
        st(["[CH3:1][O:2][Si-:3]([F:4])(C)(C)C(C)(C)C"],
           ["[CH3:1][O-:2]", "[Si:3]([F:4])(C)(C)C(C)(C)C"], [((3, 2), 2)])]),
}


def edit(base, k=0, **fix):
    """옳은 메커니즘을 베껴 한 군데만 틀리게. fix: 글자 바꾸기 (옛, 새) 또는 새 값."""
    m = copy.deepcopy(GOOD[base])
    s = m["steps"][k]
    for f, v in fix.items():
        if f in ("left", "right"):
            hit = 0
            for d in s[f]:
                hit += v[0] in d["smi"]
                d["smi"] = d["smi"].replace(*v)
            assert hit, v
        else:
            s[f] = v
    return m


def skip(base, k):
    m = copy.deepcopy(GOOD[base])
    del m["steps"][k]
    return m


SN2, SN1, AC = "SN2", "SN1 t-BuOH + HBr", "산 염화물 + 아민"
BAD = [   # (틀린 것, 메커니즘, 오류 글에 꼭 있어야 하는 말)
    ("1 생성물 틀림 (Br이 옆 탄소에)", edit(SN2, right=("[CH3:6][CH2:5][C@@H:2]([CH3:7])[Br:1]", "[CH3:6][CH:5]([Br:1])[CH2:2][CH3:7]")), "생성물이 화살표와"),
    ("2 전하 빠짐", edit(AC, 0, right=("[NH+:6]", "[NH:6]")), ""),
    ("2b 전하 빠짐 (한쪽 이온)", edit(SN2, right=("[O-:3]", "[OH:3]")), "원자 수"),
    ("2c 전하 빠짐 (홀전자)", edit(SN2, right=("[O-:3]", "[O:3]")), "전자 수"),
    ("3 원자 없어짐", edit(SN2, right=("[CH3:6][CH2:5]", "[CH3:5]")), "원자 수"),
    ("4 화살표 도착 틀림", edit(SN2, arrows=[(1, 5), ((2, 3), 3)]), "화살표"),
    ("4b 화살표 방향 거꾸로", edit(SN1, 2, arrows=[(2, 7)]), "전자쌍이 모자란다"),
    ("4c 화살표 하나 빠짐", edit(AC, 0, arrows=[(6, 2)]), "화살표"),
    ("5 입체 틀림 (유지로 그림)", edit(SN2, right=("[C@@H:2]", "[C@H:2]")), "반전이어야"),
    ("5b 입체 줄이 계산과 다름", edit(SN2, stereo="(R)→(S) 반전"), "입체: 계산은"),
    ("5c 입체 표시 빠짐", edit(SN2, right=("[C@@H:2]", "[CH:2]")), "빠졌다"),
    ("5d 낱말이 틀림", edit(SN2, stereo="(S)→(R) 유지"), "낱말"),
    ("5e E/Z 틀림", edit("E2 (새 이중결합 E)", right=("[CH:4]/[CH3:5]", "[CH:4]\\[CH3:5]")), "입체: 계산은"),
    ("6 단계 건너뜀", skip(SN1, 1), "단계 연결"),
    ("6b 건너뛴 중간체를 시약이라 함", None, "이미 앞 단계 원자"),
    ("7 SMILES 깨짐", edit(SN2, left=("[CH3:10]", "[CH3:10")), "SMILES 오류"),
    ("8 이탈기 틀림 (OH⁻가 그냥 떠남)", mech("x", "", "NaBr", [
        st([new("[Br-:1]"), "[CH3:4][CH2:2][OH:3]"], ["[CH3:4][CH2:2][Br:1]", "[OH-:3]"], [(1, 2), ((2, 3), 3)])]), "이탈기:"),
    ("8b 이탈기 틀림 (S–O가 끊김)", edit(SN2, arrows=[(1, 2), ((3, 4), 4)]), "화살표"),
    ("8c 이탈기 색이 틀림", None, "이탈기:"),
    ("9b 글꼴에 없는 글자", edit(SN2, why="산의 pKₐ"), "글꼴에"),
    ("9 pKa 기준이 섞임", edit(SN2, pka="ROH₂⁺ 약 −2 · H₃O⁺ −1.7"), "예전 pKa"),
]
b = mech("x", "", "NaBr", [st([new("[Br-:1]"), mol("[CH3:4][CH2:2][Cl:3]")], [mol("[CH3:4][CH2:2][Br:1]"), "[Cl-:3]"], [(1, 2), ((2, 3), 3)])])
b["steps"][0]["right"][0]["roles"] = {4: "h"}
BAD.append(("10 옮겨지지 않은 원자를 H 색으로", b, "옮겨진 H 가 아니다"))
b = copy.deepcopy(GOOD[SN2])
b["steps"][0]["right"][0]["label"] = "(S)-2-bromobutane" if "[C@@H:2]" in b["steps"][0]["right"][0]["smi"] else "(R)-"
BAD.append(("11 이름표의 R/S 가 구조와 다름", b, "이름표"))
RX = {"r": dict(start="N#Cc1ccc(CCl)cc1", product="N#Cc1ccc(CO)cc1", note="")}
PARA, META = (dict(mech("x", "", "", [st([f"[Cl:8][CH2:2]{g}", new("[OH-:3]")], [f"[OH:3][CH2:2]{g}", "[Cl-:8]"], [(3, 2), ((2, 8), 8)])]),
                   reactions=["r"]) for g in ("c1ccc(C#N)cc1", "c1cccc(C#N)c1"))
ANION = "[Br:8][C:1]1=[C-:2]C=CC=C1"
BAD.append(("12 그림의 이중결합 자리가 화살표와 어긋남", mech("x", "", "KOt-Bu", [
    st(["[Br:8][C:1]1=[C:2]([H:4])C=CC=C1", new("[OH-:6]")], ["[Br:8][C:1]=1[C-:2]=CC=CC=1", "[OH:6][H:4]"], [(6, 4), ((2, 4), 2)])]), "이중결합 자리"))
GOOD["벤자인 (이중결합 자리를 적은 대로)"] = mech("x", "", "KOt-Bu", [
    st(["[Br:8][C:1]1=[C:2]([H:4])C=CC=C1", new("[OH-:6]")], [ANION, "[OH:6][H:4]"], [(6, 4), ((2, 4), 2)]),
    st([ANION], ["[C:1]1#[C:2]C=CC=C1", "[Br-:8]"], [(2, (2, 1)), ((1, 8), 8)])])
b6 = skip(SN1, 1)
b6["steps"][1]["left"][0]["reagent"] = True
b8 = copy.deepcopy(GOOD[SN2])
b8["steps"][0]["left"][1]["roles"] = {2: "e", 7: "lg"}
BAD.append(("13 공명 구조를 중간체로 그림", mech("x", "", "TMSI", [
    st(["[CH3:1][C:2](=[O+:3][Si](C)(C)C)[O:4][CH3:5]", new("[I-:6]")], ["[CH3:5][I:6]", "[CH3:1][C:2](=[O+:3][Si](C)(C)C)[O-:4]"],
       [(6, 5), ((5, 4), 4)])]), "⁻O–C=O⁺"))
BAD.append(("14 촉매라고 적고 돌아오는 단계를 안 그림", mech("x", "", "DMAP", [
    st(["[CH3:1][C:2](=[O:3])[Cl:4]", new("[n:5]1ccc(N(C)C)cc1", label="DMAP (촉매)")],
       ["[CH3:1][C:2](=[O:3])[n+:5]1ccc(N(C)C)cc1", "[Cl-:4]"], [(5, 2), ((2, 4), 4)])]), "돌아오는 단계가 없다"))
fill = iter((b6, b8))
BAD = [(n, m or next(fill), w) for n, m, w in BAD]

if __name__ == "__main__":
    fail = 0
    for n, m in GOOD.items():
        e = check_mech(m)
        fail += bool(e)
        print("✅" if not e else "❌", "옳은 것:", n, *e)
    for n, m, want in BAD:
        e = check_mech(m)
        ok = any(want in x for x in e)
        fail += not ok
        print("✅" if ok else "❌", "틀린 것:", n, "→", e[0] if e else "못 잡음")
    ok = not substrate(PARA, RX) and bool(substrate(META, RX)) and not substrate(dict(META, source="기질은 바꿨다"), RX)
    fail += not ok
    print("✅" if ok else "❌", "책 반응과 다른 기질(para 를 meta 로)을 잡고, 밝혀 둔 것은 통과")
    print(f"\n{'통과' if not fail else '실패'}: 옳은 {len(GOOD)}개 · 틀린 {len(BAD)}개 중 어긋난 것 {fail}개")
    sys.exit(bool(fail))
