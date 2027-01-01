#!/usr/bin/env python3
"""메커니즘 그림 3종: ① 문제(출발물+시약) ② 빈칸(구조만) ③ 해설(전부, 단계마다 한 장).

~/study/.tools/venv/bin/python tools/synth/mech.py <테마> [메커니즘 id ...] --out <폴더>
  → <id>_q.png (문제) · <id>_b<k>.png (빈칸) · <id>_s<k>.png (해설)
바탕: ~/study/.tools/rxn_draw.py (글자·손글씨 화살표). 고친 것: 굽은 화살표가 원자·결합을 피해 가는 길을
여러 후보에서 고르고, 이탈기 화살표는 결합 옆으로 크게 돌아 나간다. 원소 색은 쓰지 않고 역할 색만 쓴다.
"""
import argparse, io, math, sys, zlib
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont
from rdkit import Chem
from rdkit.Chem import AllChem, rdDepictor
from rdkit.Chem.Draw import rdMolDraw2D

sys.path.insert(0, str(Path(__file__).resolve().parent))
from schema import ROLES, load  # noqa: E402

FONT = "/usr/share/fonts/truetype/nanum/NanumBarunGothicBold.ttf"
F_BIG, F_MID, F_SM = (ImageFont.truetype(FONT, s) for s in (30, 25, 22))
TINT = {"nu": (165, 200, 255), "e": (255, 178, 178), "lg": (165, 228, 175), "h": (255, 208, 140)}
BAR, GRAY, INK = (50, 90, 200), (90, 90, 90), (25, 25, 40)
ARROW = (190, 0, 110)          # 결합(검정)과 헷갈리지 않는 색
BOND, PAD, TOP, SS = 62, 46, 60, 3   # 결합 길이 px, 분자 둘레 여백, 제목 띠, 화살표 확대 배율
LINES = (("say", "", (30, 30, 30)), ("pka", "pKa: ", (30, 70, 170)), ("name", "이름: ", (30, 120, 60)),
         ("why", "왜: ", (170, 85, 0)), ("stereo", "입체: ", (120, 50, 160)))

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


def draw_mol(d, tint=True):
    """분자 사전 → (그림, {지도번호: (x, y)}). 여백 PAD 를 둔 딱 맞는 크기."""
    m = parse(d["smi"])
    maps = {a.GetAtomMapNum(): a.GetIdx() for a in m.GetAtoms() if a.GetAtomMapNum()}
    for a in m.GetAtoms():
        a.SetAtomMapNum(0)
        if a.GetAtomicNum() == 0:
            a.SetProp("_displayLabel", "R")
    rdDepictor.SetPreferCoordGen(m.GetNumAtoms() > 2)
    AllChem.Compute2DCoords(m)
    conf = m.GetConformer()
    if d["turn"]:
        a, b = (np.array(conf.GetAtomPosition(maps[k])) for k in d["turn"])
        t = -math.atan2(b[1] - a[1], b[0] - a[0])
        for i in range(m.GetNumAtoms()):
            x, y, _ = conf.GetAtomPosition(i)
            conf.SetAtomPosition(i, (x * math.cos(t) - y * math.sin(t), x * math.sin(t) + y * math.cos(t), 0.0))
    side = 400 + BOND * 2 * m.GetNumAtoms()
    dr = rdMolDraw2D.MolDraw2DCairo(min(side, 2400), min(side, 1600))
    o = dr.drawOptions()
    o.bondLineWidth, o.minFontSize, o.maxFontSize, o.fixedBondLength = 3, 26, 26, BOND
    o.useBWAtomPalette()
    dr.DrawMolecule(m)
    xy = {k: np.array([dr.GetDrawCoords(i).x, dr.GetDrawCoords(i).y]) for k, i in maps.items()}
    dr.FinishDrawing()
    im = Image.open(io.BytesIO(dr.GetDrawingText())).convert("RGB")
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


def _ports(ink, xy, ref):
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
                if all(np.linalg.norm(p - q) > 1.3 * (r + 6) for k2, q in xy.items() if k2 != ref):
                    out.append((p, u, 5 * (r - 20)))
                break
    assert out, f"원자 {ref} 둘레에 화살표 자리가 없음"
    return out


def route(ink, xy, src, dst, used):
    """잉크(원자·결합·앞 화살표)를 가장 적게 지나는 곡선."""
    h, w = ink.shape
    best = None
    for p0, d0, far0 in _ports(ink, xy, src):
        for p1, d1, far1 in _ports(ink, xy, dst):
            L = float(np.linalg.norm(p1 - p0))
            for k in (0.35, 0.6, 0.9, 1.3, 1.8):
                reach = max(k * L, 34 * (1 + k))
                P = _bez(p0, p0 + d0 * reach, p1 + d1 * reach, p1)
                x, y = P[:, 0].astype(int), P[:, 1].astype(int)
                if x.min() < 6 or y.min() < 6 or x.max() >= w - 6 or y.max() >= h - 6:
                    continue
                arc = float(np.hypot(*np.diff(P, axis=0).T).sum())
                inner = slice(4, None) if isinstance(src, tuple) else slice(None)
                hit = ink[y[inner], x[inner]].sum() + 2 * used[y, x].sum()
                v = np.diff(P, axis=0)
                ang = np.abs(np.diff(np.unwrap(np.arctan2(v[:, 1], v[:, 0]))))
                sharp = (ang / (np.hypot(*v.T)[1:] + 0.3)).max()      # 가장 급한 굽이 (1/반지름)
                cost = far0 + 2 * far1 + 12 * hit + 0.25 * arc + 9 * ang.sum() + 3 * max(0, 84 - arc) + 400 * max(0, sharp - 0.05)
                if best is None or cost < best[0]:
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
    for s in (0.48, -0.48):
        _stroke(mask, np.array([tip + 15 * _unit(a + s), tip]) * SS, 3.2 * SS)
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
def _rxn_arrow(over, under):
    ov, un = [t for t in over if t], [t for t in under if t]
    w = int(max([170] + [tlen(t, F_MID) + 50 for t in ov] + [tlen(t, F_SM) + 50 for t in un]))
    h = 40 + 2 * max(32 * len(ov), 28 * len(un))
    im, y = Image.new("RGB", (w, h), "white"), h // 2
    dr = ImageDraw.Draw(im)
    dr.line([(14, y), (w - 26, y)], fill="black", width=4)
    dr.polygon([(w - 10, y), (w - 30, y - 11), (w - 30, y + 11)], fill="black")
    for i, t in enumerate(ov):
        text(dr, (w - tlen(t, F_MID)) / 2, y - 38 - 32 * (len(ov) - 1 - i), t, F_MID)
    for i, t in enumerate(un):
        text(dr, (w - tlen(t, F_SM)) / 2, y + 12 + 28 * i, t, F_SM, GRAY)
    return im


def row(title, bar, left, right, over, under=(), arrows=(), caps=(), tint=True, labels=True, legend=False):
    cells = []                                   # (그림, xy, 이름표)
    for side in (left, right):
        for i, d in enumerate(side):
            if i:
                plus = Image.new("RGB", (34, 40), "white")
                text(ImageDraw.Draw(plus), 9, 4, "+", F_BIG)
                cells.append((plus, {}, ""))
            cells.append((*draw_mol(d, tint), d["label"] if labels else ""))
        if side is left:
            cells.append((_rxn_arrow(over, under), {}, ""))
    widths = [int(max(c[0].width, tlen(c[2], F_SM) + 24)) for c in cells]
    H = max(c[0].height for c in cells) + (28 if arrows else 0)   # 화살표가 위아래로 돌아갈 자리
    roles = list(dict.fromkeys(r for d in left + right for r in d["roles"].values())) if legend and tint else []
    W = max(sum(widths), 640, int(tlen(title, F_BIG)) + 40)
    lines = [(t, c) for cap, c in caps for t in wrap(cap, F_MID, W - 40)]
    labH = 36 if any(c[2] for c in cells) else 0
    im = Image.new("RGB", (W, TOP + H + labH + (36 if roles else 0) + (14 + 36 * len(lines) if lines else 0)), "white")
    dr = ImageDraw.Draw(im)
    dr.rectangle([0, 0, W, 50], fill=bar)
    text(dr, 20, 8, title, F_BIG, (255, 255, 255))
    x, xy, labels_at = (W - sum(widths)) // 2, {}, []
    lhs = len(left) * 2 - 1                      # 굽은 화살표는 왼쪽(반응물)에만
    for i, ((p, pts, lab), w) in enumerate(zip(cells, widths)):
        ox, oy = x + (w - p.width) // 2, TOP + (H - p.height) // 2
        im.paste(p, (ox, oy))
        if i < lhs:
            xy.update({k: q + (ox, oy) for k, q in pts.items()})
        text(dr, x + (w - tlen(lab, F_SM)) / 2, TOP + H + 4, lab, F_SM)
        x += w
    if arrows:
        # 잉크 = 검은 글자·선(옅은 역할 색은 빼고) + 제목 띠·이름표 자리
        ink = np.array(im.convert("L")) < 130
        ink[:TOP - 4] = ink[TOP + H:] = True
        near = np.array(Image.fromarray((ink * 255).astype("uint8")).filter(ImageFilter.MaxFilter(7))) > 0
        used = np.zeros_like(ink)
        for src, dst in arrows:
            P, hit = route(near, xy, src, dst, used)
            if hit:
                print(f"  확인: 화살표 {src}→{dst} 가 선/글자와 {hit}점 겹침 — {title}")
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
    im.info["body"] = y                          # 밑줄 설명이 시작되는 높이
    if lines:
        dr.line([(20, y + 4), (W - 20, y + 4)], fill=(210, 210, 210), width=2)
        for i, (t, c) in enumerate(lines):
            text(dr, 20, y + 12 + 36 * i, t, F_MID, c)
    return im


def pictures(m):
    """메커니즘 하나 → {파일 꼬리: 그림}. q 문제, b1.. 빈칸, s1.. 해설, a1.. 밑줄 설명을 뺀 해설(앱용: 폰에서는 그림 속 글이 작다)."""
    n = len(m["steps"])
    plain = lambda ds: [dict(d, label="", roles={}) for d in ds]
    s0 = m["steps"][0]
    start = [d for d in s0["left"] if not d["reagent"]]
    out = {"q": row(m["title"], GRAY, plain(start), [], [m["reagent"]], [m["cond"]],
                    caps=[(f"단계마다 중간체와 굽은 화살표를 그려 보세요. (모두 {n}단계)", (30, 30, 30))])}
    for k, s in enumerate(m["steps"], 1):
        out[f"b{k}"] = row(f"{k}단계 / {n}", GRAY, plain(s["left"]), plain(s["right"]), ["(            )"],
                           caps=[("굽은 화살표와 반응 이름을 채워 보세요.", (30, 30, 30))])
        caps = [(pre + s[f], c) for f, pre, c in LINES if s[f]]
        if m["source"]:
            caps.append((m["source"], GRAY))
        im = out[f"s{k}"] = row(f"{k}단계 / {n}  {s['title']}", BAR, s["left"], s["right"], [s["kind"]], [s["under"]],
                                s["arrows"], caps, legend=True)
        out[f"a{k}"] = im.crop((0, 0, im.width, im.info["body"]))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("theme")
    ap.add_argument("ids", nargs="*")
    ap.add_argument("--out", required=True, type=Path)
    a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    for m in load(a.theme)["mechanisms"]:
        if not a.ids or m["id"] in a.ids:
            for tail, im in pictures(m).items():
                im.save(a.out / f"{m['id']}_{tail}.png")
                print(a.out / f"{m['id']}_{tail}.png", im.size)


if __name__ == "__main__":
    main()
