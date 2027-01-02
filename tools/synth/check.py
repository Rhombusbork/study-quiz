#!/usr/bin/env python3
"""G1 계산 검사: 테마 데이터의 메커니즘이 계산으로 맞는지 본다. 틀리면 종료 코드 1.

~/study/.tools/venv/bin/python tools/synth/check.py <테마> [...]
한 단계마다: SMILES·전자 수 / 양쪽 원자·전하 / 화살표대로 옮긴 결과 = 그린 생성물 / 이탈기·역할 색 / 입체 = `입체:` 줄
단계 사이:   n단계 생성물 = n+1단계 출발물 (새로 넣는 것은 reagent=True)
증명하지 못하는 것 (G0·G2에서 본다): 실제로 그 길로 가는가, 안티 제거인가, 양이온을 거친 뒤 라세미화를 적었는가.
"""
import re, sys
from collections import Counter
from pathlib import Path

from rdkit import Chem, RDLogger
from rdkit.Chem import rdCIPLabeler

sys.path.insert(0, str(Path(__file__).resolve().parent))
from schema import load  # noqa: E402

RDLogger.DisableLog("rdApp.*")
PT = Chem.GetPeriodicTable()
S, D, T, AR = Chem.BondType.SINGLE, Chem.BondType.DOUBLE, Chem.BondType.TRIPLE, Chem.BondType.AROMATIC
ORDER, TYPE = {S: 1, D: 2, T: 3}, {1: S, 2: D, 3: T}
CW, CCW = Chem.ChiralType.CHI_TETRAHEDRAL_CW, Chem.ChiralType.CHI_TETRAHEDRAL_CCW
SPLIT = Chem.MolFromSmarts("[O-]C=[O+]")


class Bad(Exception):
    pass


# ── 읽기 ──
def parse(smi):
    ps = Chem.SmilesParserParams()
    ps.removeHs = False
    m = Chem.MolFromSmiles(smi, ps)
    if m is None:
        raise Bad(f"SMILES 오류: {smi}")
    for a in m.GetAtoms():
        if a.GetNumRadicalElectrons():
            raise Bad(f"전자 수: {a.GetSymbol()}{a.GetAtomMapNum() or ''} 에 홀전자 — 전하나 H가 빠졌다: {smi}")
    tags = sum(a.GetChiralTag() in (CW, CCW) for a in m.GetAtoms())
    if tags != len(re.findall(r"\[[^\]]*@[^\]]*\]", smi)):
        raise Bad(f"입체: 입체중심이 아닌 원자에 @ 표시: {smi}")
    return m


def as_written(m, smi):
    """m 의 이중결합을 SMILES 에 적은 자리로. RDKit 은 벤젠 고리의 이중결합을 제 마음대로 놓아 화살표와 어긋난 그림이 된다.
    c1ccccc1 처럼 적은 고리는 자리를 안 정한 것이므로 RDKit 에 맡긴다."""
    ps = Chem.SmilesParserParams()
    ps.removeHs, ps.sanitize = False, False
    raw, k = Chem.MolFromSmiles(smi, ps), Chem.RWMol(m)
    for b in k.GetBonds():
        r = raw.GetBondBetweenAtoms(b.GetBeginAtomIdx(), b.GetEndAtomIdx())
        if b.GetIsAromatic() and not r.GetIsAromatic():
            b.SetBondType(r.GetBondType())
            b.SetIsAromatic(False)
    for a in k.GetAtoms():
        a.SetIsAromatic(any(b.GetIsAromatic() for b in a.GetBonds()))
    Chem.Kekulize(k, clearAromaticFlags=True)
    return k.GetMol()


def drawn(ds):
    """그림에 나올 결합 차수 {(번호, 번호): 1~3}. 번호가 있는 원자끼리만."""
    out = {}
    for d in ds:
        for b in as_written(parse(d["smi"]), d["smi"]).GetBonds():
            x, y = sorted((b.GetBeginAtom().GetAtomMapNum(), b.GetEndAtom().GetAtomMapNum()))
            if x:
                out[x, y] = ORDER.get(b.GetBondType(), 1)
    return out


def side(ds):
    """한쪽 분자들을 하나로. H 수는 고정해서 화살표가 H를 몰래 만들거나 없애지 못하게 한다."""
    out = Chem.Mol()
    for d in ds:
        out = Chem.CombineMols(out, parse(d["smi"]))
    out = Chem.RWMol(out)
    for a in out.GetAtoms():
        a.SetNumExplicitHs(a.GetTotalNumHs())
        a.SetNoImplicit(True)
    Chem.SanitizeMol(out)
    dup = [k for k, n in Counter(a.GetAtomMapNum() for a in out.GetAtoms()).items() if k and n > 1]
    if dup:
        raise Bad(f"원자 번호 겹침: {dup}")
    return out.GetMol()


def maps(m):
    return {a.GetAtomMapNum(): a.GetIdx() for a in m.GetAtoms() if a.GetAtomMapNum()}


def counts(m):
    c = Counter(a.GetSymbol() for a in m.GetAtoms())
    c["H"] += sum(a.GetTotalNumHs() for a in m.GetAtoms())
    return c


def flat(m):
    m = Chem.Mol(m)
    Chem.RemoveStereochemistry(m)
    return Chem.MolToSmiles(m)


def name(a):
    return f"{a.GetSymbol()}{a.GetAtomMapNum() or ''}"


# ── 화살표 ──
def kekules(m):
    """벤젠 고리의 이중결합 배치는 둘 이상이므로 모두 내놓는다."""
    k = Chem.Mol(m)
    Chem.Kekulize(k, clearAromaticFlags=True)
    yield k
    if any(b.GetIsAromatic() for b in m.GetBonds()):
        q = [a.GetFormalCharge() for a in m.GetAtoms()]
        for r in Chem.ResonanceMolSupplier(m, Chem.KEKULE_ALL, 200):
            r = Chem.Mol(r)
            Chem.Kekulize(r, clearAromaticFlags=True)
            if [a.GetFormalCharge() for a in r.GetAtoms()] == q and all(
                    x.GetBondType() == y.GetBondType() for x, y in zip(k.GetBonds(), r.GetBonds())
                    if not m.GetBondWithIdx(x.GetIdx()).GetIsAromatic()):
                yield r
        for ring in m.GetRingInfo().BondRings():    # 고리 하나의 단일·이중을 맞바꾼 배치 (공명 공급기가 놓치는 것)
            if not all(m.GetBondWithIdx(b).GetIsAromatic() for b in ring):
                continue
            f, ok = Chem.RWMol(k), True
            for b in ring:
                t = f.GetBondWithIdx(b).GetBondType()
                ok &= t in (S, D)
                f.GetBondWithIdx(b).SetBondType(D if t == S else S)
            if not ok:
                continue
            try:
                Chem.SanitizeMol(f, sanitizeOps=Chem.SanitizeFlags.SANITIZE_ALL ^ Chem.SanitizeFlags.SANITIZE_SETAROMATICITY)
            except Exception:
                continue
            yield f.GetMol()


def moves(arrows, has):
    """화살표 → (결합 변화 {(a,b): ±1}, 전하 변화, 고립전자쌍 쓴 횟수, 전자를 받고 떠난 [(남은 쪽, 떠난 쪽)])."""
    bond, q, lone, gone = Counter(), Counter(), Counter(), []
    key = lambda a, b: tuple(sorted((a, b)))
    for src, dst in arrows:
        tag = f"화살표 {src}→{dst}"
        for r in (src, dst):
            for x in r if isinstance(r, tuple) else (r,):
                if x not in has:
                    raise Bad(f"{tag}: 원자 {x} 가 왼쪽에 없다")
        if isinstance(dst, tuple) and not has[dst[0]].GetOwningMol().GetBondBetweenAtoms(*(has[x].GetIdx() for x in dst)):
            raise Bad(f"{tag}: 도착 결합이 왼쪽에 없다 (새 결합은 원자를 가리킨다)")
        if isinstance(src, tuple):
            a, b = src
            if not has[a].GetOwningMol().GetBondBetweenAtoms(has[a].GetIdx(), has[b].GetIdx()):
                raise Bad(f"{tag}: 출발 결합이 왼쪽에 없다")
            bond[key(a, b)] -= 1
            if isinstance(dst, tuple):
                both = set(src) & set(dst)
                if len(both) != 1:
                    raise Bad(f"{tag}: 두 결합은 원자 하나를 함께 가져야 한다")
                mid = both.pop()
                loser, c = (set(src) - {mid}).pop(), (set(dst) - {mid}).pop()
                bond[key(mid, c)] += 1
                q[loser] += 1
                q[c] -= 1
            elif dst in src:
                other = a if dst == b else b
                q[other] += 1
                q[dst] -= 1
                gone.append((other, dst))
            else:
                bond[key(b, dst)] += 1
                q[a] += 1
                q[dst] -= 1
        else:
            lone[src] += 1
            if isinstance(dst, tuple):
                if src not in dst:
                    raise Bad(f"{tag}: 고립전자쌍은 자기 원자의 결합으로만 들어간다")
                c = dst[0] if dst[1] == src else dst[1]
            else:
                c = dst
                if c == src or has[src].GetOwningMol().GetBondBetweenAtoms(has[src].GetIdx(), has[c].GetIdx()):
                    raise Bad(f"{tag}: 이미 이어진 원자 — 결합 차수를 올리려면 ({src}, {c}) 를 가리킨다")
            bond[key(src, c)] += 1
            q[src] += 1
            q[c] -= 1
    return bond, q, lone, gone


def push(k, bond, q, lone):
    """케쿨레 구조 하나에 적용 → 정리된 분자. 안 되면 Bad."""
    at = maps(k)
    for x, n in lone.items():
        a = k.GetAtomWithIdx(at[x])
        nb = PT.GetNOuterElecs(a.GetAtomicNum()) - a.GetFormalCharge() - a.GetTotalNumHs() \
            - sum(ORDER.get(b.GetBondType(), 1) for b in a.GetBonds())
        if nb < 2 * n:
            raise Bad(f"화살표가 {name(a)} 의 고립전자쌍에서 나오는데 전자쌍이 모자란다 (비결합 전자 {nb}개)")
    w = Chem.RWMol(k)
    for (a, b), d in bond.items():
        i, j = at[a], at[b]
        e = w.GetBondBetweenAtoms(i, j)
        n = (ORDER[e.GetBondType()] if e else 0) + d
        if n not in (0, 1, 2, 3):
            raise Bad(f"화살표대로 하면 {a}-{b} 결합 차수가 {n}")
        if e:
            w.RemoveBond(i, j)
        if n:
            w.AddBond(i, j, TYPE[n])
    for x, d in q.items():
        a = w.GetAtomWithIdx(at[x])
        a.SetFormalCharge(a.GetFormalCharge() + d)
    for a in w.GetAtoms():
        a.SetNumRadicalElectrons(0)
    Chem.RemoveStereochemistry(w)
    try:
        Chem.SanitizeMol(w)
    except Exception as e:
        raise Bad(f"화살표대로 하면 있을 수 없는 구조: {e}") from None
    if any(a.GetNumRadicalElectrons() for a in w.GetAtoms()):
        raise Bad("화살표대로 하면 전자 수가 맞지 않는 원자가 생긴다")
    return w.GetMol()


def diff(got, want):
    """무엇이 다른지: 번호 있는 원자의 결합·전하·H."""
    def table(m):
        k = Chem.Mol(m)
        Chem.Kekulize(k, clearAromaticFlags=True)
        t = {f"{name(a)} 전하": a.GetFormalCharge() for a in k.GetAtoms() if a.GetAtomMapNum()}
        t.update({f"{name(a)} H 수": a.GetTotalNumHs() for a in k.GetAtoms() if a.GetAtomMapNum()})
        for b in k.GetBonds():
            x, y = sorted((b.GetBeginAtom(), b.GetEndAtom()), key=lambda a: a.GetAtomMapNum())
            if x.GetAtomMapNum():
                t[f"{name(x)}-{name(y)} 결합"] = ORDER.get(b.GetBondType())
        return t
    g, w = table(got), table(want)
    return ", ".join(f"{k}: 화살표 {g.get(k, 0)} / 그림 {w.get(k, 0)}" for k in sorted(g.keys() | w.keys())
                     if g.get(k, 0) != w.get(k, 0)) or "번호 없는 원자가 다르다"


# ── 이탈기·역할 ──
def leaving(m, arrows, gone):
    """중성/양이온 sp3 탄소에서 OH⁻·OR⁻·NR2⁻·F⁻·H⁻·R⁻ 가 그냥 떠나면 오류 (활성화·양성자화가 빠진 것)."""
    at = maps(m)
    for c, x in gone:
        C, X = m.GetAtomWithIdx(at[c]), m.GetAtomWithIdx(at[x])
        if C.GetSymbol() != "C" or X.GetFormalCharge() > 0 or C.GetHybridization() != Chem.HybridizationType.SP3:
            continue
        pushed = any(isinstance(d, tuple) and c in d for _, d in arrows)       # 옆 원자가 밀어 준다
        ring3 = any(len(r) == 3 and {C.GetIdx(), X.GetIdx()} <= set(r) for r in m.GetRingInfo().AtomRings())
        calm = any(n.GetIdx() != C.GetIdx() and (
            n.GetSymbol() in "SPB" or n.GetFormalCharge() > 0 or
            any(b.GetBondType() in (D, T, AR) for b in n.GetBonds())) for n in X.GetNeighbors())
        if X.GetSymbol() in ("O", "N", "F", "H", "C") and not (pushed or ring3 or calm):
            raise Bad(f"이탈기: {name(C)}–{name(X)} 에서 {X.GetSymbol()} 음이온이 그냥 떠날 수 없다 "
                      "(먼저 양성자화·활성화하거나 다른 결합이 끊겨야 한다)")


def roles(st, bond, q, gone):
    """색칠한 역할이 이 단계 화살표와 맞는가."""
    given = {b for _, b in gone}
    src = {x for s, _ in st["arrows"] for x in (s if isinstance(s, tuple) else (s,))}
    dst = {x for _, d in st["arrows"] for x in (d if isinstance(d, tuple) else (d,))}
    moved = {x for k, d in bond.items() if d for x in k}
    for d in st["left"]:
        have = maps(parse(d["smi"]))
        for x, r in d["roles"].items():
            if x not in have:
                raise Bad(f"역할 색: 원자 {x} 가 {d['smi']} 에 없다")
            if r == "lg" and x not in given:
                raise Bad(f"이탈기: {x} 를 이탈기로 칠했는데 화살표로 전자를 받아 떠나지 않는다")
            if r == "nu" and x not in src or r == "e" and x not in dst | moved or r == "h" and x not in moved:
                raise Bad(f"역할 색: {x}({r}) 가 이 단계 화살표와 맞지 않는다")
    for d in st["right"]:
        if set(d["roles"]) - set(maps(parse(d["smi"]))):
            raise Bad(f"역할 색: {d['smi']} 에 없는 원자를 칠했다")
        for x, r in d["roles"].items():
            if r == "h" and x not in moved:
                raise Bad(f"역할 색: 오른쪽 {x}(h) 는 이 단계에서 옮겨진 H 가 아니다")
    for d in st["left"] + st["right"]:       # 이름표가 (R)- · (S)- 로 시작하면 그린 구조와 같아야 한다
        if m := re.match(r"\(([RS])\)-", d["label"]):
            got = sorted(cip(parse(d["smi"]))[0].values())
            if got != [m[1]]:
                raise Bad(f"이름표: '{d['label']}' 인데 그린 구조는 {got or '입체 표시 없음'}")


# ── 입체 ──
def cip(m):
    m = Chem.Mol(m)
    for a in m.GetAtoms():
        a.SetAtomMapNum(0)
    Chem.AssignStereochemistry(m, cleanIt=True, force=True)
    rdCIPLabeler.AssignCIPLabels(m)
    atom = {a.GetIdx(): a.GetProp("_CIPCode") for a in m.GetAtoms() if a.HasProp("_CIPCode")}
    bond = {b.GetIdx(): b.GetProp("_CIPCode") for b in m.GetBonds() if b.HasProp("_CIPCode")}
    return atom, bond


def centre(mh, i, rename, n):
    """(꼬리표, 이웃 순서). 드러나지 않은 H 는 'H'."""
    a = mh.GetAtomWithIdx(i)
    return a.GetChiralTag(), [rename(b.GetOtherAtomIdx(i)) if b.GetOtherAtomIdx(i) < n else "H" for b in a.GetBonds()]


def odd(p, q):
    """순서 p 를 q 로 바꾸는 데 홀수 번 맞바꾸나."""
    idx = [q.index(x) for x in p]
    return sum(idx[i] > idx[j] for i in range(len(idx)) for j in range(i + 1, len(idx))) % 2 == 1


def ez(m, b, rename):
    """이중결합 배치 → (양끝 기준 원자, cis 인가) 또는 None."""
    if b.GetStereo() not in (Chem.BondStereo.STEREOE, Chem.BondStereo.STEREOZ,
                             Chem.BondStereo.STEREOCIS, Chem.BondStereo.STEREOTRANS):
        return None
    cis = b.GetStereo() in (Chem.BondStereo.STEREOZ, Chem.BondStereo.STEREOCIS)
    return {rename(x) for x in b.GetStereoAtoms()}, cis


def events(L, R, match, sni):
    """대응 하나에서 일어난 입체 변화 [(낱말, '(R)→(S)')] . 있을 수 없으면 Bad."""
    n, (lc, lb), (rc, rb) = L.GetNumAtoms(), cip(L), cip(R)
    LH, RH = Chem.AddHs(L), Chem.AddHs(R)
    out = []
    for i, j in enumerate(match):
        ta, pa = centre(LH, i, lambda x: match[x], n)
        tb, pb = centre(RH, j, lambda x: x, n)
        ca, cb, who = ta in (CW, CCW), tb in (CW, CCW), name(L.GetAtomWithIdx(i))
        if not ca and not cb:
            continue
        la, lb_ = f"({lc.get(i, '?')})", f"({rc.get(j, '?')})"
        if ca and cb:
            lost, new = [x for x in pa if x not in pb], [x for x in pb if x not in pa]
            if len(pa) != len(pb) or len(lost) != len(new) or len(new) > 1:
                raise Bad(f"입체: {who} 의 결합이 한 번에 너무 많이 바뀐다")
            if new:
                pa = [new[0] if x == lost[0] else x for x in pa]
            flip = odd(pa, pb) != (ta != tb)
            if not new:
                if flip:
                    raise Bad(f"입체: {who} 는 결합이 그대로인데 배치가 뒤집혀 그려졌다")
                continue
            if not flip and not sni:
                raise Bad(f"입체: {who} 는 한 단계 치환(뒤쪽 공격)인데 배치가 유지로 그려졌다 — 반전이어야 한다")
            out.append(("반전" if flip else "유지", f"{la}→{lb_}"))
        elif ca:
            if len(pb) == 4:
                raise Bad(f"입체: {who} 의 배치 표시가 생성물에서 빠졌다")
            out.append(("", f"{la}→평면"))
        else:
            if len(pa) == 4:
                raise Bad(f"입체: {who} 의 배치가 출발물에는 없는데 생성물에만 있다")
            out.append(("", f"평면→{lb_}"))
    for b in R.GetBonds():
        back = {j: i for i, j in enumerate(match)}
        x, y = back[b.GetBeginAtomIdx()], back[b.GetEndAtomIdx()]
        a = L.GetBondBetweenAtoms(x, y)
        r = ez(R, b, lambda v: v)
        if a is not None and a.GetBondType() == D and b.GetBondType() == D:
            l = ez(L, a, lambda v: match[v])
            if (l is None) != (r is None):
                raise Bad("입체: 그대로 남는 이중결합의 E/Z 표시가 한쪽에만 있다")
            if l and (len(l[0] & r[0]) % 2 == 1) == (l[1] == r[1]):       # 기준 원자가 하나 다르면 cis/trans 가 바뀐다
                raise Bad("입체: 그대로 남는 이중결합의 E/Z 가 바뀌었다")
        elif r:
            out.append(("", f"→({rb.get(b.GetIdx(), '?')})"))
    return out


def stereo(st, got, L, R):
    for m in (got, R):
        for a in m.GetAtoms():
            a.SetIsotope(a.GetAtomMapNum())
    hits = [h for h in R.GetSubstructMatches(got, uniquify=False, maxMatches=5000)
            if all(got.GetAtomWithIdx(i).GetAtomMapNum() == R.GetAtomWithIdx(j).GetAtomMapNum() and
                   got.GetAtomWithIdx(i).GetFormalCharge() == R.GetAtomWithIdx(j).GetFormalCharge()
                   for i, j in enumerate(h))]
    for m in (got, R):
        for a in m.GetAtoms():
            a.SetIsotope(0)
    assert hits, "원자 대응을 찾지 못함"
    line, err = st["stereo"], None
    for h in hits:                       # 번호 없는 같은 원자(t-Bu 등)는 대응이 여럿: 하나라도 맞으면 된다
        try:
            ev = events(L, R, h, "SNi" in line + st["kind"])
            break
        except Bad as e:
            err = err or e
    else:
        raise err
    want = Counter(t for _, t in ev)
    said = Counter(t.replace(" ", "") for t in
                   re.findall(r"(?:\([RSrs]\)|평면)\s*→\s*(?:\([RSrs]\)|평면)|(?<![)면])→\s*\([EZ]\)", line))
    if want != said:
        raise Bad(f"입체: 계산은 {sorted(want.elements()) or '변화 없음'}, `입체:` 줄은 {sorted(said.elements()) or '표시 없음'}")
    words = {w for w, _ in ev if w}
    for w in ("반전", "유지"):
        if (w in words) != (w in line) and words:
            raise Bad(f"입체: 계산은 {'·'.join(words)} 인데 `입체:` 줄의 낱말이 다르다")


# ── 단계 사이 ──
def bare(m):
    """드러낸 H 를 접는다 (다음 단계에서 새로 드러내는 H 가 있으므로)."""
    ps = Chem.RemoveHsParameters()
    ps.removeMapped = True
    return Chem.RemoveHs(m, ps)


def same(a, b):
    """'' 같음 / 다른 점. 양쪽에 번호가 있으면 번호도 같아야 한다. 구조부터 다르면 None."""
    a, b = bare(a), bare(b)
    ka, kb = Chem.Mol(a), Chem.Mol(b)
    for m in (ka, kb):
        for x in m.GetAtoms():
            x.SetAtomMapNum(0)
    if flat(ka) != flat(kb):
        return None
    if Chem.CanonSmiles(Chem.MolToSmiles(ka)) != Chem.CanonSmiles(Chem.MolToSmiles(kb)):
        return "입체 표시가 다르다"
    for h in kb.GetSubstructMatches(ka, uniquify=False, maxMatches=5000):
        pairs = [(a.GetAtomWithIdx(i).GetAtomMapNum(), b.GetAtomWithIdx(j).GetAtomMapNum()) for i, j in enumerate(h)]
        if all(x == y or not x or not y for x, y in pairs) and \
           all(a.GetAtomWithIdx(i).GetFormalCharge() == b.GetAtomWithIdx(j).GetFormalCharge() for i, j in enumerate(h)):
            return ""
    return "원자 번호가 다르다"


def chain(steps):
    """앞 단계에서 나온 것만 다음 단계에 쓸 수 있다."""
    pool = []                                         # (분자, 나온 단계)
    for k, st in enumerate(steps, 1):
        fresh = k == 1
        for d in st["left"]:
            m = parse(d["smi"])
            if d["reagent"] or k == 1:
                clash = set(maps(m)) & {x for p, _ in pool for x in maps(p)}
                if clash:
                    yield k, f"단계 연결: reagent=True 인 {d['smi']} 의 번호 {sorted(clash)} 는 이미 앞 단계 원자다"
                continue
            res = [(same(p, m), i) for i, (p, _) in enumerate(pool)]
            ok = [i for r, i in res if r == ""]
            if ok:
                i = max(ok, key=lambda i: pool[i][1])
                fresh |= pool.pop(i)[1] == k - 1
            else:
                near = [r for r, _ in res if r]
                yield k, f"단계 연결: {d['smi']} 가 앞 단계 생성물에 없다" + (f" ({near[0]})" if near else
                                                                   " (빠진 단계가 있거나, 새 시약이면 reagent=True)")
                fresh = True
        if not fresh:
            yield k, "단계 연결: 바로 앞 단계의 생성물을 하나도 쓰지 않는다"
        pool += [(parse(d["smi"]), k) for d in st["right"]]


# ── 묶음 ──
def check_step(st):
    L, R = side(st["left"]), side(st["right"])
    cl, cr = counts(L), counts(R)
    if cl != cr:
        raise Bad("원자 수: " + ", ".join(f"{e} 왼쪽 {cl[e]} / 오른쪽 {cr[e]}" for e in sorted(cl | cr) if cl[e] != cr[e]))
    ql, qr = Chem.GetFormalCharge(L), Chem.GetFormalCharge(R)
    if ql != qr:
        raise Bad(f"전하: 왼쪽 {ql:+d} / 오른쪽 {qr:+d}")
    if set(maps(L)) != set(maps(R)):
        raise Bad(f"원자 번호: 한쪽에만 있는 번호 {sorted(set(maps(L)) ^ set(maps(R)))}")
    if not st["arrows"]:
        raise Bad("화살표가 없다")
    has = {x: L.GetAtomWithIdx(i) for x, i in maps(L).items()}
    bond, q, lone, gone = moves(st["arrows"], has)
    want, err, wrong = flat(R), None, None
    for k in kekules(L):
        try:
            got = push(k, bond, q, lone)
        except Bad as e:
            err = err or e
            continue
        if flat(got) == want:
            break
        wrong = wrong or got
    else:
        raise Bad("생성물이 화살표와 다르다 — " + diff(wrong, R)) if wrong else err
    a, b = drawn(st["left"]), drawn(st["right"])
    move = Counter()
    for (x, y), d in bond.items():
        move[min(x, y), max(x, y)] += d
    for p in sorted(a.keys() | b.keys() | move.keys()):
        if a.get(p, 0) + move[p] != b.get(p, 0):
            raise Bad(f"그림의 이중결합 자리: {p[0]}-{p[1]} 결합이 왼쪽 {a.get(p, 0)}, 화살표 {move[p]:+d}, 오른쪽 {b.get(p, 0)} 로 그려진다. "
                      "고리를 C1=CC=CC=C1 꼴로 적어 자리를 정할 것")
    leaving(L, st["arrows"], gone)
    roles(st, bond, q, gone)
    stereo(st, got, L, R)


OLD_PKA = re.compile(r"H₃O⁺[^.·]{0,8}[−-]1\.7|(?:H₂O|물)[^.·]{0,8}15\.7")


def plain(smi):
    """번호·드러낸 H·입체를 뺀 구조."""
    m = bare(parse(smi))
    for a in m.GetAtoms():
        a.SetAtomMapNum(0)
    Chem.RemoveStereochemistry(m)
    return Chem.CanonSmiles(Chem.MolToSmiles(Chem.RemoveHs(m)))


def substrate(m, rx):
    """그린 출발물이나 생성물이 이어 둔 책 반응(R 로 적힌 것은 빼고)과 같은가. 일부러 바꾼 기질이면 source 에 '기질' 이라고 밝힌다."""
    if not m["reactions"] or "기질" in m["source"]:
        return []
    try:
        seen = [{plain(d["smi"]) for st in m["steps"] for d in st[k]} for k in ("left", "right")]
        for i in m["reactions"]:
            if i not in rx or "*" in rx[i]["start"] or plain(rx[i]["start"]) in seen[0] or plain(rx[i]["product"]) in seen[1] \
                    or any(len(x) > 5 and x in rx[i]["note"] for x in seen[1]):     # note 에 적힌 부생성물
                return []
    except Bad:
        return []                                     # SMILES 오류는 다른 검사가 알린다
    return [f"{m['id']}: 그린 출발물·생성물이 반응 {', '.join(m['reactions'])} 과 다르다 (일부러 바꿨으면 source 에 '기질'을 밝힌다)"]


def check_mech(m):
    """→ [오류 글]. 빈 목록이면 통과."""
    out, broken = [], False
    for k, st in enumerate(m["steps"], 1):
        try:
            check_step(st)
        except Bad as e:
            out.append(f"{m['id']} {k}단계: {e}")
            broken |= "SMILES 오류" in str(e) or "전자 수" in str(e)
    for k, st in enumerate(m["steps"], 1):   # 테마마다 기준이 섞이지 않게: H₃O⁺ 0, 물 14
        if OLD_PKA.search(" ".join((st["say"], st["pka"], st["why"]))):
            out.append(f"{m['id']} {k}단계: 예전 pKa 기준이다. H₃O⁺ 0, 물 14로 적는다")
        if "ₐ" in "".join(v for v in st.values() if isinstance(v, str)):
            out.append(f"{m['id']} {k}단계: 그림 글꼴에 ₐ 가 없어 빠진다. pKa 로 적는다")
    for k, st in enumerate(m["steps"], 1):   # ⁻O–C=O⁺ 는 O=C–O 의 공명 구조일 뿐이라, 따로 그리면 없는 단계가 생긴다
        for d in st["left"] + st["right"]:
            g = Chem.MolFromSmiles(d["smi"], sanitize=False)
            if g and g.HasSubstructMatch(SPLIT):
                out.append(f"{m['id']} {k}단계: ⁻O–C=O⁺ 로 그렸다. 전자쌍을 C=O 로 보내 O=C–O 로 적는다")
                break
    cats = {d["label"]: d["smi"] for st in m["steps"] for d in st["left"] if "(촉매)" in d["label"]}
    if cats:                                          # 촉매라고 적었으면 돌아오는 단계가 그려져 있어야 회전이 닫힌다
        try:
            back = {plain(d["smi"]) for st in m["steps"] for d in st["right"]}
            for lab, smi in cats.items():
                if plain(smi) not in back:
                    out.append(f"{m['id']}: 촉매 '{lab}' 가 돌아오는 단계가 없다. 회전을 닫든지 '촉매' 라는 말을 빼라")
        except Bad:
            pass                                      # SMILES 오류는 다른 검사가 알린다
    if not m["steps"]:
        out.append(f"{m['id']}: 단계가 없다")
    if not broken:
        try:
            out += [f"{m['id']} {k}단계: {t}" for k, t in chain(m["steps"])]
        except Bad as e:
            out.append(f"{m['id']}: {e}")
    return out


def check_theme(t):
    out = []
    for kind in ("reactions", "mechanisms", "concepts", "facts"):
        out += [f"id 겹침: {i}" for i, n in Counter(x["id"] for x in t[kind]).items() if n > 1]
    warn = {r["id"]: r["warn"] for r in t["reactions"]}
    for r in t["reactions"]:
        if not r["page"]:
            out.append(f"{r['id']}: 쪽 번호가 없다")
        for f in ("start", "product"):
            try:
                parse(r[f])
            except Bad as e:
                out.append(f"{r['id']} {f}: {e}")
    for x, refs in [(m, m["reactions"]) for m in t["mechanisms"]] + [(f, [f["reaction"]]) for f in t["facts"] if f["reaction"]]:
        for i in refs:
            if i not in warn:
                out.append(f"{x['id']}: 반응 {i} 가 목록에 없다")
            elif warn[i]:
                out.append(f"{x['id']}: 확인 안 된 반응 {i} 를 쓴다 ({warn[i]})")
    for m in t["mechanisms"]:
        out += check_mech(m) + substrate(m, {r["id"]: r for r in t["reactions"]})
    return out


if __name__ == "__main__":
    bad = 0
    for th in sys.argv[1:] or sys.exit(__doc__):
        t = load(th)
        errs = check_theme(t)
        bad += len(errs)
        print(f"{'❌' if errs else '✅'} {t['id']} {t['name']}: 메커니즘 {len(t['mechanisms'])}개, 오류 {len(errs)}개")
        for e in errs:
            print("  -", e)
    sys.exit(bool(bad))
