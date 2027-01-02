#!/usr/bin/env python3
"""메커니즘 그림 3종: ① 문제(출발물+시약) ② 빈칸(구조만) ③ 해설(전부, 단계마다 한 장).

~/study/.tools/venv/bin/python tools/synth/mech.py <테마> [메커니즘 id ...] --out <폴더>
  → <id>_q.png (문제) · <id>_b<k>.png (빈칸) · <id>_s<k>.png (해설)
바탕: ~/study/.tools/rxn_draw.py (글자·손글씨 화살표). 고친 것: 굽은 화살표가 원자·결합을 피해 가는 길을
여러 후보에서 고르고, 이탈기 화살표는 결합 옆으로 크게 돌아 나간다. 원소 색은 쓰지 않고 역할 색만 쓴다.
"""
import argparse, io, math, re, sys, zlib
from concurrent.futures import ProcessPoolExecutor
from itertools import combinations
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont
from rdkit import Chem
from rdkit.Chem import AllChem, rdDepictor
from rdkit.Chem.Draw import rdMolDraw2D

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check import as_written  # noqa: E402
from schema import ROLES, load  # noqa: E402

FONT = "/usr/share/fonts/truetype/nanum/NanumBarunGothicBold.ttf"
F_BIG, F_MID, F_SM = (ImageFont.truetype(FONT, s) for s in (30, 25, 22))
TINT = {"nu": (165, 200, 255), "e": (255, 178, 178), "lg": (165, 228, 175), "h": (255, 208, 140)}
BAR, GRAY, INK = (50, 90, 200), (90, 90, 90), (25, 25, 40)
ARROW = (190, 0, 110)          # 결합(검정)과 헷갈리지 않는 색
BOND, PAD, TOP, SS = 62, 46, 60, 3   # 결합 길이 px, 분자 둘레 여백, 제목 띠, 화살표 확대 배율
WIDE = 1900                    # 이보다 넓으면 두 줄 (A4 정답지에서 글자가 7pt 아래로 준다)
LINES = (("say", "", (30, 30, 30)), ("pka", "pKa: ", (30, 70, 170)), ("name", "이름: ", (30, 120, 60)),
         ("why", "왜: ", (170, 85, 0)), ("stereo", "입체: ", (120, 50, 160)))
ALSO = "이렇게 그려도 맞음: "

# ── 글자 (위·아래 첨자를 읽을 크기로) ──
_SUB = {chr(0x2080 + i): str(i) for i in range(10)}
_SUP = dict(zip("⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻", "0123456789+-"))
_TL = ImageDraw.Draw(Image.new("RGB", (1, 1)))


def _runs(t, font):
    small = ImageFont.truetype(FONT, int(font.size * 0.72))
    for ch in t.replace("−", "-").replace("–", "-").replace("->", "→"):
        if ch in _SUB:
            yield _SUB[ch], small, font.size * 0.38
        elif ch in _SUP:
            yield _SUP[ch], small, -font.size * 0.05
        else:
            yield ch, font, 0


def tlen(t, font):
    return sum(_TL.textlength(c, font=f) for c, f, _ in _runs(t, font))


def text(dr, x, y, t, font, fill=(0, 0, 0)):
    for c, f, dy in _runs(t, font):
        dr.text((x, y + dy), c, font=f, fill=fill)
        x += _TL.textlength(c, font=f)


def wrap(t, font, width):
    out, cur = [], ""
    for w in t.split(" "):
        if cur and tlen(cur + " " + w, font) > width:
            out.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    return out + [cur]


# ── 분자 ──
def parse(smi):
    ps = Chem.SmilesParserParams()
    ps.removeHs = False            # [H:5] 를 남겨 화살표가 가리킬 수 있게
    m = Chem.MolFromSmiles(smi, ps)
    assert m is not None, f"SMILES 오류: {smi}"
    return m


def senses(m, pos):
    """{(입체중심, 이웃 셋): 그림에서 도는 방향 ±1} (지도번호). 단계 사이에 이 방향이 바뀌면 같은 배열인데 쐐기가 뒤집혀 보인다."""
    out = {}
    for a in m.GetAtoms():
        if a.GetChiralTag() == Chem.ChiralType.CHI_UNSPECIFIED or a.GetAtomMapNum() not in pos:
            continue
        nb = sorted(b.GetAtomMapNum() for b in a.GetNeighbors() if b.GetAtomMapNum() in pos)
        for t in combinations(nb, 3):
            v = [pos[k] - pos[a.GetAtomMapNum()] for k in t]
            an = [math.atan2(y, x) for x, y in v]
            out[a.GetAtomMapNum(), t] = 1 if (an[1] - an[0]) % math.tau < (an[2] - an[0]) % math.tau else -1
    return out


def layout(d, refs=()):
    """원자 좌표. 앞 그림(refs: [{지도번호: 좌표}])과 겹치는 원자가 있으면 그 방향에 맞춰 돌리고 뒤집는다.
    같은 분자가 단계마다 뒤집히면 입체가 바뀐 것으로 잘못 읽힌다. 쐐기는 그릴 때 RDKit 이 다시 매긴다."""
    m = parse(d["smi"])
    maps = {a.GetAtomMapNum(): a.GetIdx() for a in m.GetAtoms() if a.GetAtomMapNum()}
    rdDepictor.SetPreferCoordGen(m.GetNumAtoms() > 2)
    AllChem.Compute2DCoords(m)
    X = m.GetConformer().GetPositions()[:, :2]
    turn = d["turn"]
    if isinstance(turn, dict):
        if len(turn) == m.GetNumAtoms():              # 자리를 다 정해 준 작은 분자
            return np.array([turn[a.GetAtomMapNum()] for a in m.GetAtoms()], float)
        refs, turn = [{k: np.array(p, float) for k, p in turn.items()}], None
    ref = max(reversed(list(refs)), key=lambda r: len(r.keys() & maps.keys()), default={})
    both = sorted(ref.keys() & maps.keys())
    idx = [maps[k] for k in both]
    R = np.array([ref[k] for k in both]) if both else None
    if turn:
        v = X[maps[turn[1]]] - X[maps[turn[0]]]
        t = math.atan2(v[1], v[0])
        X = X @ np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]])
    if len(both) < 2:
        return X
    near = np.ones(len(both))
    if turn and all(k in ref for k in turn):          # 돌려 놓는 분자: 앞 그림도 같이 돌려, 입체중심 둘레가 안 뒤집히는 쪽을 고른다
        v = ref[turn[1]] - ref[turn[0]]
        t = math.atan2(v[1], v[0])
        R = R @ np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]])
    if turn:
        c = next((m.GetAtomWithIdx(maps[k]) for k in turn if m.GetAtomWithIdx(maps[k]).GetChiralTag() != Chem.ChiralType.CHI_UNSPECIFIED), None)
        ring = {c.GetIdx()} | {a.GetIdx() for a in c.GetNeighbors()} if c else set(idx)
        near = np.array([1.0 if i in ring else 0.01 for i in idx])
    best = None
    for flip in (1, -1):
        Y = X * (1, flip)
        A, B = Y[idx] - Y[idx].mean(0), R - R.mean(0)
        if not turn:                                  # 겹치는 원자에 가장 잘 맞는 회전
            t = math.atan2((A[:, 0] * B[:, 1] - A[:, 1] * B[:, 0]).sum(), (A * B).sum())
            rot = np.array([[math.cos(t), math.sin(t)], [-math.sin(t), math.cos(t)]])
            Y, A = Y @ rot, A @ rot
        now, was = senses(m, {k: Y[maps[k]] for k in both}), senses(m, ref)
        turned = sum(now[k] != was[k] for k in now)   # 쐐기가 뒤집혀 보이는 입체중심부터 막는다
        err = 1000 * turned + (near[:, None] * (A - B) ** 2).sum() + (flip < 0) * 1e-3
        if best is None or err < best[0]:
            best = (err, Y)
    return best[1]


def reshape(d, fix):
    """붐비는 중심을 펴는 손질 (mech 의 fix). ("spread", c): c 의 가지들을 차례는 그대로 두고 고른 각도로 벌린다.
    ("swap", c, a, b): 가지 a 와 b 의 방향을 맞바꾼다. 가지째 돌리므로 결합 길이는 그대로다. 그 원자들이 없거나 이어져 있지 않은 분자는 둔다."""
    m, X = parse(d["smi"]), np.array(d["xy"], float)
    maps = {a.GetAtomMapNum(): a.GetIdx() for a in m.GetAtoms() if a.GetAtomMapNum()}

    def branch(c, n):
        seen, todo = {c, n}, [n]
        while todo:
            for b in m.GetAtomWithIdx(todo.pop()).GetNeighbors():
                if b.GetIdx() not in seen:
                    seen.add(b.GetIdx())
                    todo.append(b.GetIdx())
        return sorted(seen - {c})

    def spin(c, n, t):
        ix, r = branch(c, n), np.array([[math.cos(t), math.sin(t)], [-math.sin(t), math.cos(t)]])
        X[ix] = (X[ix] - X[c]) @ r + X[c]

    for kind, *ks in fix:
        if any(k not in maps for k in ks):
            continue
        c = maps[ks[0]]
        nb = [b.GetIdx() for b in m.GetAtomWithIdx(c).GetNeighbors()]
        ang = {n: math.atan2(*(X[n] - X[c])[::-1]) for n in nb}
        if kind == "swap":
            a, b = maps[ks[1]], maps[ks[2]]
            if a in nb and b in nb:
                spin(c, a, ang[b] - ang[a])
                spin(c, b, ang[a] - ang[b])
        elif len(nb) == 4:
            first = max(nb, key=lambda n: len(branch(c, n)))          # 가장 큰 가지는 제자리
            for i, n in enumerate(sorted(nb, key=lambda n: (ang[n] - ang[first]) % math.tau)):
                spin(c, n, ang[first] + i * math.tau / 4 - ang[n])
    return X


def lay_out(steps, fix=()):
    """메커니즘 전체의 좌표를 앞에서부터 차례로 맞춘 단계들."""
    refs, out = [], []
    for s in steps:
        s = dict(s)
        for side in ("left", "right"):
            s[side] = [dict(d, xy=layout(d, refs)) for d in s[side]]
            for d in s[side]:
                if fix:
                    d["xy"] = reshape(d, fix)
                refs.append({a.GetAtomMapNum(): d["xy"][a.GetIdx()] for a in parse(d["smi"]).GetAtoms() if a.GetAtomMapNum()})
        out.append(s)
    return out


def drawn_stereo(ms):
    """그릴 좌표에서 쐐기를 다시 읽어도 데이터의 입체와 같은가 (탄소와 이중결합)."""
    out = []
    for m in ms:
        for s in lay_out(m["steps"], m["fix"]):
            for d in s["left"] + s["right"]:
                q = parse(d["smi"])
                for a in q.GetAtoms():
                    a.SetAtomMapNum(0)
                conf = Chem.Conformer(q.GetNumAtoms())
                conf.Set3D(False)
                for i, (x, y) in enumerate(d["xy"]):
                    conf.SetAtomPosition(i, (float(x), float(y), 0.0))
                q.RemoveAllConformers()
                q.AddConformer(conf)
                if Chem.MolToSmiles(Chem.MolFromMolBlock(Chem.MolToMolBlock(q))) != Chem.MolToSmiles(Chem.RemoveHs(q)):
                    out.append(f"{m['id']} {s['title']}: 그림의 쐐기가 데이터와 다르다 ({d['label']})")
    return out


def steady_stereo(ms):
    """이웃이 그대로인 입체중심이 단계 사이에 거울상으로 뒤집혀 그려지지 않는가 (배열은 같은데 쐐기만 바뀐다)."""
    out = []
    for m in ms:
        seen = {}
        for s in lay_out(m["steps"], m["fix"]):
            for d in s["left"] + s["right"]:
                q = parse(d["smi"])
                pos = {a.GetAtomMapNum(): d["xy"][a.GetIdx()] for a in q.GetAtoms() if a.GetAtomMapNum()}
                for k, v in senses(q, pos).items():
                    if seen.setdefault(k, v) != v:
                        out.append(f"{m['id']} {s['title']}: 입체중심 {k[0]} 이 앞 단계와 뒤집혀 그려진다 ({d['label']})")
                        seen[k] = v
    return out


def charge_angle(bonds, want=30, room=45):
    """전하를 적을 방향(도, 위쪽이 +). 늘 쓰는 오른쪽 위(want)가 결합과 room 도 안쪽으로 붙으면 가장 가까운 빈 쪽. 안 붙으면 None."""
    gap = lambda a: min(abs((a - b + 180) % 360 - 180) for b in bonds)
    if gap(want) >= room:
        return None
    most = min(room, max(map(gap, range(360))))       # 결합이 넷이면 45도를 못 비울 수 있다
    return min((a for a in range(360) if gap(a) >= most - 1), key=lambda a: abs((a - want + 180) % 360 - 180))


def sign_room(a):
    """전하를 결합에서 몇 도 띄울지. None = RDKit 이 적는 자리 그대로. 겹선은 두꺼워 45도로는 닿는다 (N≡C, 끝에 있는 acylium 의 O⁺)."""
    if abs(a.GetFormalCharge()) != 1 or a.GetAtomicNum() == 6 or a.GetTotalNumHs():
        return None
    wide = any(b.GetBondTypeAsDouble() > 1 for b in a.GetBonds())
    if a.GetDegree() < 2:
        return 80 if wide and a.GetFormalCharge() > 0 else None
    return 80 if wide and a.GetDegree() == 2 else 45


def draw_mol(d, tint=True):
    """분자 사전 → (그림, {지도번호: (x, y)}). 여백 PAD 를 둔 딱 맞는 크기."""
    m = as_written(parse(d["smi"]), d["smi"])
    maps = {a.GetAtomMapNum(): a.GetIdx() for a in m.GetAtoms() if a.GetAtomMapNum()}
    for a in m.GetAtoms():
        a.SetAtomMapNum(0)
        if a.GetAtomicNum() == 0:
            a.SetProp("_displayLabel", f"R<sup>{a.GetIsotope()}</sup>" if a.GetIsotope() else "R")     # [1*] = R¹
            a.SetIsotope(0)
    X = d["xy"] if d.get("xy") is not None else layout(d)
    conf = Chem.Conformer(m.GetNumAtoms())
    conf.Set3D(False)
    for i, (x, y) in enumerate(X):
        conf.SetAtomPosition(i, (float(x), float(y), 0.0))
    m.RemoveAllConformers()
    m.AddConformer(conf)
    for a in m.GetAtoms():                        # 결합이 오른쪽으로 나가는 음이온: 전하가 결합과 겹치므로 왼쪽에 적는다
        if a.GetFormalCharge() == -1 and a.GetDegree() == 1 and X[a.GetNeighbors()[0].GetIdx()][0] > X[a.GetIdx()][0] + 0.3:
            a.SetProp("_displayLabel", f"<sup>-</sup>{a.GetSymbol()}")
    signs = []                                    # 가운데 원자(N⁻, P⁺): 전하가 결합선에 붙으면 −가 안 보이고 +가 ±로 보인다
    for a in m.GetAtoms():
        room = sign_room(a)
        if room:
            v = [X[b.GetIdx()] - X[a.GetIdx()] for b in a.GetNeighbors()]
            ang = charge_angle([math.degrees(math.atan2(y, x)) for x, y in v], want=210 if d.get("far") else 30, room=room)
            if ang is None and d.get("far"):
                ang = 210
            if ang is not None:
                a.SetProp("_displayLabel", a.GetSymbol())
                signs.append((a.GetIdx(), math.radians(ang), a.GetFormalCharge()))
    side = 400 + BOND * 2 * m.GetNumAtoms()
    dr = rdMolDraw2D.MolDraw2DCairo(min(side, 2400), min(side, 1600))
    o = dr.drawOptions()
    o.bondLineWidth, o.minFontSize, o.maxFontSize, o.fixedBondLength = 3, 26, 26, BOND
    o.useBWAtomPalette()
    o.explicitMethyl = m.GetNumHeavyAtoms() <= 2   # CH₃I, MeLi, CH₄ 는 선만 남아 탄소가 안 보인다
    dr.DrawMolecule(m)
    xy = {k: np.array([dr.GetDrawCoords(i).x, dr.GetDrawCoords(i).y]) for k, i in maps.items()}
    at = [(dr.GetDrawCoords(i), t, q) for i, t, q in signs]
    dr.FinishDrawing()
    im = Image.open(io.BytesIO(dr.GetDrawingText())).convert("RGB")
    pen_ = ImageDraw.Draw(im)
    for p, t, q in at:
        x, y = round(p.x + 21 * math.cos(t)), round(p.y - 21 * math.sin(t))
        pen_.line([x - 5, y, x + 5, y], fill="black", width=2)
        if q > 0:
            pen_.line([x, y - 5, x, y + 5], fill="black", width=2)
    box = ImageChops.invert(im.convert("L")).getbbox()
    box = (box[0] - PAD, box[1] - PAD, box[2] + PAD, box[3] + PAD)
    im, off = im.crop(box), np.array(box[:2])
    im.paste("white", (0, 0, 0, 0))
    bg = Image.new("RGB", im.size, "white")          # crop 이 밖으로 나간 자리는 검정 → 흰색으로
    w0, h0 = dr.Width(), dr.Height()
    keep = (max(0, -box[0]), max(0, -box[1]), min(im.width, w0 - box[0]), min(im.height, h0 - box[1]))
    bg.paste(im.crop(keep), keep[:2])
    xy = {k: p - off for k, p in xy.items()}
    if tint:
        halo = Image.new("RGB", bg.size, "white")
        hd = ImageDraw.Draw(halo)
        for k, role in d["roles"].items():
            x, y = xy[k]
            hd.ellipse([x - 23, y - 23, x + 23, y + 23], fill=TINT[role])
        bg = ImageChops.multiply(halo, bg)
    return bg, xy


# ── 굽은 화살표 ──
def _bez(p0, c0, c1, p1, n=70):
    t = np.linspace(0, 1, n)[:, None]
    return (1 - t) ** 3 * p0 + 3 * (1 - t) ** 2 * t * c0 + 3 * (1 - t) * t ** 2 * c1 + t ** 3 * p1


def _unit(a):
    return np.array([math.cos(a), math.sin(a)])


def _free(ink, p, r=5):
    x, y = int(p[0]), int(p[1])
    h, w = ink.shape
    return r <= x < w - r and r <= y < h - r and not ink[y - r:y + r + 1, x - r:x + r + 1].any()


def _ports(ink, xy, ref, clear=1.3):
    """화살표가 닿을 수 있는 자리 [(점, 바깥 방향, 벌점)]: 원자 둘레 빈 곳, 결합은 가운데 양옆.
    벌점 = 원자에서 먼 만큼. 다른 원자에 더 가까운 자리는 어느 원자를 가리키는지 헷갈리므로 뺀다."""
    if isinstance(ref, tuple):
        a, b = xy[ref[0]], xy[ref[1]]
        u = (b - a) / (np.linalg.norm(b - a) or 1)
        nrm = np.array([-u[1], u[0]])
        return [((a + b) / 2 + s * 8 * nrm, s * nrm, 0) for s in (1, -1)]
    out = []
    for k in range(24):
        u = _unit(k * math.pi / 12)
        for r in range(20, 52, 3):               # 글자 밖으로 나갈 때까지 바깥으로
            p = xy[ref] + u * (r + 6)
            if _free(ink, xy[ref] + u * r):
                if all(np.linalg.norm(p - q) > clear * (r + 6) for k2, q in xy.items() if k2 != ref):
                    out.append((p, u, 5 * (r - 20)))
                break
    assert out, f"원자 {ref} 둘레에 화살표 자리가 없음"
    return out


def _knot(P):
    """제 몸을 가로지르는 길인가."""
    Q = P[::3]
    d = np.diff(Q, axis=0)
    cross = lambda a, b: a[..., 0] * b[..., 1] - a[..., 1] * b[..., 0]
    w = Q[:-1][None] - Q[:-1][:, None]
    den = cross(d[:, None], d[None]) + 1e-9
    t, u = cross(w, d[None]) / den, cross(w, d[:, None]) / den
    i, j = np.indices(den.shape)
    return bool(((j > i + 1) & (t > 0) & (t < 1) & (u > 0) & (u < 1)).any())


def route(ink, xy, src, dst, used):
    """잉크를 가장 적게 지나는 곡선. 결합→제 원자 화살표가 옆 결합을 가로지르면 더 작게 도는 길도 찾아본다."""
    P, hit = _route(ink, xy, src, dst, used)
    if not hit and _crossed(ink, P, src):             # 성긴 점 사이로 글자나 선을 지나쳤다: 촘촘히 재어 다시 고른다
        P, hit = _route(ink, xy, src, dst, used, n=280)
    if hit and isinstance(src, tuple) and dst in src:
        try:
            small = _route(ink, xy, src, dst, used, small=True)
        except AssertionError:
            return P, hit
        if small[1] < hit:
            return small
    return P, hit


def _crossed(ink, P, src):
    """곡선을 1px 안팎으로 촘촘히 따라가며 지나는 잉크 점 수. 70점 곡선은 긴 화살표에서 글자 획을 건너뛴다."""
    Q = P[4:] if isinstance(src, tuple) else P
    s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(Q, axis=0).T))])
    t = np.arange(0, s[-1])
    return int(ink[np.interp(t, s, Q[:, 1]).astype(int), np.interp(t, s, Q[:, 0]).astype(int)].sum())


def _route(ink, xy, src, dst, used, small=False, n=70):
    """잉크(원자·결합·앞 화살표)를 가장 적게 지나는 곡선."""
    h, w = ink.shape
    best = None
    for p0, d0, far0 in _ports(ink, xy, src):
        for p1, d1, far1 in _ports(ink, xy, dst, 1.05 if small else 1.3):
            L = float(np.linalg.norm(p1 - p0))
            for k in (0.35, 0.6, 0.9, 1.3, 1.8):
                reach = 24 * (0.5 + k) if small else max(k * L, 34 * (1 + k))
                P = _bez(p0, p0 + d0 * reach, p1 + d1 * reach, p1, n)
                x, y = P[:, 0].astype(int), P[:, 1].astype(int)
                if x.min() < 6 or y.min() < 6 or x.max() >= w - 6 or y.max() >= h - 6:
                    continue
                arc = float(np.hypot(*np.diff(P, axis=0).T).sum())
                inner = slice(4 * n // 70, None) if isinstance(src, tuple) else slice(None)
                hit = ink[y[inner], x[inner]].sum() + 2 * used[y, x].sum()
                hit = -(-int(hit) * 70 // n)                          # 촘촘히 재도 벌점의 크기는 같게
                P = P[::n // 70]
                v = np.diff(P, axis=0)
                ang = np.abs(np.diff(np.unwrap(np.arctan2(v[:, 1], v[:, 0]))))
                sharp = (ang / (np.hypot(*v.T)[1:] + 0.3)).max()      # 가장 급한 굽이 (1/반지름)
                loop = 60 * max(0, ang.sum() - 3.6)                   # 고리처럼 말린 길
                cost = loop + far0 + 2 * far1 + 12 * hit + 0.25 * arc + 9 * ang.sum() + 3 * max(0, (48 if small else 84) - arc) + 400 * max(0, sharp - 0.05)
                if (best is None or cost < best[0]) and not (ang.sum() > math.pi and _knot(P)):
                    best = (cost, P, int(hit))
    assert best, f"화살표 {src}→{dst} 길 없음"
    return best[1], best[2]


def _stroke(mask, pts, w):
    """끝이 가늘어지는 펜 선."""
    s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(pts, axis=0).T))])
    L = s[-1] or 1
    t = np.linspace(0, L, max(int(L / 1.2), 2))
    x, y = np.interp(t, s, pts[:, 0]), np.interp(t, s, pts[:, 1])
    dm = ImageDraw.Draw(mask)
    for xi, yi, ti in zip(x, y, t):
        r = w / 2 * (0.55 + 0.45 * min(1, ti / (6 * SS)))
        dm.ellipse([xi - r, yi - r, xi + r, yi + r], fill=255)


def pen(im, P):
    mask = Image.new("L", (im.width * SS, im.height * SS), 0)
    _stroke(mask, P * SS, 3.2 * SS)
    tip, d = P[-1], P[-1] - P[-7]
    a = math.atan2(d[1], d[0]) + math.pi
    head = min(15, max(8, 0.3 * float(np.hypot(*np.diff(P, axis=0).T).sum())))     # 짧은 화살표에 큰 촉을 달면 꺾인 선처럼 보인다
    for s in (0.48, -0.48):
        _stroke(mask, np.array([tip + head * _unit(a + s), tip]) * SS, 3.2 * SS)
    mask = mask.resize(im.size, Image.LANCZOS)
    im.paste(Image.new("RGB", im.size, ARROW), (0, 0), mask)
    return np.array(mask) > 60


def lone_pair(im, p, d):
    """화살표가 나오는 고립전자쌍 점 두 개 (화살표 꼬리 바로 안쪽)."""
    dr, n = ImageDraw.Draw(im), np.array([-d[1], d[0]])
    for s in (1, -1):
        x, y = p - d * 4 + s * 5 * n
        dr.ellipse([x - 3, y - 3, x + 3, y + 3], fill=ARROW)


# ── 한 줄 (제목 띠 + 분자들 + 반응 화살표 + 밑줄 설명) ──
def _rxn_arrow(over, under, both=False):
    """both: 공명은 반응이 아니므로 ↔ 로 그린다."""
    ov, un = [t for t in over if t], [t for t in under if t]
    w = int(max([170] + [tlen(t, F_MID) + 50 for t in ov] + [tlen(t, F_SM) + 50 for t in un]))
    h = 40 + 2 * max(32 * len(ov), 28 * len(un))
    im, y = Image.new("RGB", (w, h), "white"), h // 2
    dr = ImageDraw.Draw(im)
    dr.line([(30 if both else 14, y), (w - 26, y)], fill="black", width=4)
    if both:
        dr.polygon([(10, y), (30, y - 11), (30, y + 11)], fill="black")
    dr.polygon([(w - 10, y), (w - 30, y - 11), (w - 30, y + 11)], fill="black")
    for i, t in enumerate(ov):
        text(dr, (w - tlen(t, F_MID)) / 2, y - 38 - 32 * (len(ov) - 1 - i), t, F_MID)
    for i, t in enumerate(un):
        text(dr, (w - tlen(t, F_SM)) / 2, y + 12 + 28 * i, t, F_SM, GRAY)
    return im


def row(title, bar, left, right, over, under=(), arrows=(), caps=(), tint=True, labels=True, legend=False, both=False):
    cells = []                                   # (그림, xy, 이름표)
    for side in (left, right):
        for i, d in enumerate(side):
            if i:
                plus = Image.new("RGB", (34, 40), "white")
                text(ImageDraw.Draw(plus), 9, 4, "+", F_BIG)
                cells.append((plus, {}, ""))
            cells.append((*draw_mol(d, tint), d["label"] if labels else ""))
        if side is left:
            cells.append((_rxn_arrow(over, under, both), {}, ""))
    widths = [int(max(c[0].width, tlen(c[2], F_SM) + 24)) for c in cells]
    lhs = len(left) * 2 - 1                      # 굽은 화살표는 왼쪽(반응물)에만
    labH = 36 if any(c[2] for c in cells) else 0
    spans = [(0, len(cells))] if sum(widths) <= WIDE else [(0, lhs), (lhs, len(cells))]   # 너무 넓으면 생성물을 둘째 줄로
    hs = [max(c[0].height for c in cells[a:b]) + (28 if arrows and a == 0 else 0) for a, b in spans]   # 화살표가 위아래로 돌아갈 자리
    H = sum(hs) + labH * (len(hs) - 1)
    roles = list(dict.fromkeys(r for d in left + right for r in d["roles"].values())) if legend and tint else []
    W = max(*(sum(widths[a:b]) for a, b in spans), 640, int(tlen(title, F_BIG)) + 40)
    lines = [(t, c) for cap, c in caps for t in wrap(cap, F_MID, W - 40)]
    im = Image.new("RGB", (W, TOP + H + labH + (36 if roles else 0) + (14 + 36 * len(lines) if lines else 0)), "white")
    dr = ImageDraw.Draw(im)
    dr.rectangle([0, 0, W, 50], fill=bar)
    text(dr, 20, 8, title, F_BIG, (255, 255, 255))
    xy, top = {}, TOP
    for (a, b), h in zip(spans, hs):
        x = (W - sum(widths[a:b])) // 2
        for i in range(a, b):
            (p, pts, lab), w = cells[i], widths[i]
            ox, oy = x + (w - p.width) // 2, top + (h - p.height) // 2
            im.paste(p, (ox, oy))
            if i < lhs:
                xy.update({k: q + (ox, oy) for k, q in pts.items()})
            text(dr, x + (w - tlen(lab, F_SM)) / 2, top + h + 4, lab, F_SM)
            x += w
        top += h + labH
    hits = []
    if arrows:
        # 잉크 = 검은 글자·선(옅은 역할 색은 빼고) + 제목 띠·이름표 자리
        ink = np.array(im.convert("L")) < 130
        ink[:TOP - 4] = ink[TOP + hs[0]:] = True
        near = np.array(Image.fromarray((ink * 255).astype("uint8")).filter(ImageFilter.MaxFilter(7))) > 0
        used = np.zeros_like(ink)
        for src, dst in arrows:
            P, hit = route(near, xy, src, dst, used)
            if hit:
                hits.append((hit, f"  확인: 화살표 {src}→{dst} 가 선/글자와 {hit}점 겹침 — {title}"))
            if not isinstance(src, tuple):
                lone_pair(im, P[0], (P[1] - P[0]) / (np.linalg.norm(P[1] - P[0]) or 1))
            m = pen(im, P)
            used |= np.array(Image.fromarray((m * 255).astype("uint8")).filter(ImageFilter.MaxFilter(13))) > 0
    dr, y = ImageDraw.Draw(im), TOP + H + labH
    if roles:
        x = 20
        for r in roles:
            dr.ellipse([x, y + 4, x + 22, y + 26], fill=TINT[r])
            text(dr, x + 28, y + 3, ROLES[r], F_SM, GRAY)
            x += 50 + tlen(ROLES[r], F_SM)
        y += 36
    im.info["hits"] = hits
    im.info["body"] = y                          # 밑줄 설명이 시작되는 높이
    if lines:
        dr.line([(20, y + 4), (W - 20, y + 4)], fill=(210, 210, 210), width=2)
        for i, (t, c) in enumerate(lines):
            text(dr, 20, y + 12 + 36 * i, t, F_MID, c)
    return im


def bare(d):
    """문제판용: 탄소에 따로 그린 H 를 도로 접는다. 그대로 두면 어느 H 가 떨어지는지 미리 알려 준다."""
    hs = re.findall(r"\[C(?:H\d*)?:\d+\](?:\(\[H:(\d+)\]\)|\[H:(\d+)\]$)", d["smi"])
    gone = {int(a or b) for a, b in hs}
    if not gone:
        return d
    keep = [a.GetAtomMapNum() not in gone for a in parse(d["smi"]).GetAtoms()]
    smi = re.sub(r"\[C(?:H(\d*))?:(\d+)\](?:\(\[H:\d+\]\)|\[H:\d+\]$)",
                 lambda x: f"[CH{1 if x[1] is None else int(x[1] or 1) + 1}:{x[2]}]", d["smi"])
    return dict(d, smi=smi, xy=None if d.get("xy") is None else np.array(d["xy"])[keep])


def pictures(m):
    """메커니즘 하나 → {파일 꼬리: 그림}. q 문제, b1.. 빈칸, s1.. 해설, a1.. 밑줄 설명을 뺀 해설(앱용: 폰에서는 그림 속 글이 작다)."""
    steps = lay_out(m["steps"], m["fix"])
    n = len(steps)
    plain = lambda ds: [dict(d, label="", roles={}) for d in ds]
    s0 = steps[0]
    start = [d for d in s0["left"] if not d["reagent"]]
    if m["start"]:
        start = [next(d for s in steps for d in s["left"] if d["label"] == m["start"])]
    out = {"q": row(m["title"], GRAY, plain(map(bare, start)), [], [m["reagent"]], [m["cond"]],
                    caps=[(f"단계마다 중간체와 굽은 화살표를 그려 보세요. (모두 {n}단계)", (30, 30, 30))])}
    for k, s in enumerate(steps, 1):
        caps = [(pre + s[f], c) for f, pre, c in LINES if s[f]]
        if k == 1:                               # 메커니즘 전체에 대한 말이라 한 번만
            caps += [(pre + m[f], c) for f, pre, c in (("also", ALSO, (30, 120, 60)), ("source", "", GRAY)) if m[f]]
        full = lambda left: row(f"{k}단계 / {n}  {s['title']}", BAR, left, s["right"], [s["kind"]], [s["under"]],
                                s["arrows"], caps, legend=True, both="공명" in s["kind"])
        bad = lambda im: sum(h for h, _ in im.info["hits"])
        left, im = s["left"], full(s["left"])
        if bad(im) and len(left) > 1:            # 화살표가 결합을 가로지르면 반응물의 좌우를 바꿔 본다
            other = full(left[::-1])
            if bad(other) < bad(im):
                left, im = left[::-1], other
        if bad(im):                              # 전하 글자가 화살표의 길을 막았으면 전하를 반대쪽에 적어 본다
            far = [dict(d, far=True) for d in left]
            other = full(far)
            if bad(other) < bad(im):
                left, im = far, other
        for _, note in im.info.pop("hits"):
            print(note)
        out[f"s{k}"] = im
        out[f"b{k}"] = row(f"{k}단계 / {n}", GRAY, plain(left), plain(s["right"]), ["(            )"],
                           caps=[("굽은 화살표와 반응 이름을 채워 보세요.", (30, 30, 30))], both="공명" in s["kind"])
        out[f"a{k}"] = im.crop((0, 0, im.width, im.info["body"]))
    return out


def card(title, mols, cols=4):
    """구조 모음 그림(원리 글용): 분자마다 이름과 색 칠한 자리."""
    cells = [(draw_mol(d)[0], d["label"]) for d in mols]
    w = int(max(max(p.width, tlen(t, F_SM) + 30) for p, t in cells))
    rows = [cells[i:i + cols] for i in range(0, len(cells), cols)]
    roles = list(dict.fromkeys(r for d in mols for r in d["roles"].values()))
    hs = [max(p.height for p, _ in r) + 34 for r in rows]
    im = Image.new("RGB", (w * cols, TOP + sum(hs) + 44), "white")
    dr = ImageDraw.Draw(im)
    dr.rectangle([0, 0, im.width, 50], fill=BAR)
    text(dr, 20, 8, title, F_BIG, (255, 255, 255))
    y = TOP
    for r, h in zip(rows, hs):
        for i, (p, t) in enumerate(r):
            im.paste(p, (i * w + (w - p.width) // 2, y + (h - 34 - p.height) // 2))
            text(dr, i * w + (w - tlen(t, F_SM)) / 2, y + h - 34, t, F_SM)
        y += h
    x = 20
    for r in roles:
        dr.ellipse([x, y + 10, x + 22, y + 32], fill=TINT[r])
        text(dr, x + 28, y + 9, ROLES[r], F_SM, GRAY)
        x += 50 + tlen(ROLES[r], F_SM)
    return im


def draw_all(ms):
    """메커니즘마다 따로 도는 그림이라 나란히 그린다 → {id: pictures() 결과}."""
    with ProcessPoolExecutor(6) as ex:
        return dict(zip([m["id"] for m in ms], ex.map(pictures, ms)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("theme")
    ap.add_argument("ids", nargs="*")
    ap.add_argument("--out", required=True, type=Path)
    a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    ms = [m for m in load(a.theme)["mechanisms"] if not a.ids or m["id"] in a.ids]
    for i, pics in draw_all(ms).items():
        for tail, im in pics.items():
            im.save(a.out / f"{i}_{tail}.png")
    print(f"메커니즘 {len(ms)}개 → {a.out}")


if __name__ == "__main__":
    main()
