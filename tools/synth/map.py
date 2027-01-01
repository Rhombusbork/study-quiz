#!/usr/bin/env python3
"""훑기 지도: 무엇 → (방법 계열·시약) → 무엇. 같은 출발물·생성물이 이어지면 한 상자로 묶는다.

~/study/.tools/venv/bin/python tools/synth/map.py <테마> --out 지도.png
"""
import argparse, sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
from mech import BAR, F_BIG, F_MID, F_SM, GRAY, draw_mol, text, tlen, wrap  # noqa: E402
from schema import load, mol  # noqa: E402

SIDE, MID, GAP, ARR = 250, 620, 14, 70       # 상자 너비, 방법 칸 너비, 칸 사이, 화살표 길이


def check(t):
    """반응 전부가 지도의 한 칸에 들어가는가."""
    if not t.get("cells"):
        return []
    out, count = [], {}
    for c in t["cells"]:
        for i in c["reactions"]:
            count[i] = count.get(i, 0) + 1
        if not c["reactions"]:
            out.append(f"지도 {c['start']}→{c['product']} {c['family']}: 반응이 없는 칸")
    use = {r["id"]: not r["warn"] for r in t["reactions"]}
    out += [f"지도: 반응 {i} 가 목록에 없다" for i in count if i not in use]
    for i, ok in use.items():
        n = count.get(i, 0)
        if n != ok:
            out.append(f"지도: 반응 {i} 가 {n}칸에 있다" + ("" if ok else " (확인 안 된 반응)"))
    return out


def _runs_of(cells, key):
    """이어지는 같은 이름끼리 (이름, 처음, 끝)."""
    out = []
    for i, c in enumerate(cells):
        if out and out[-1][0] == c[key]:
            out[-1][2] = i
        else:
            out.append([c[key], i, i])
    return out


def _node(im, t, name, x, y0, y1, fill):
    dr = ImageDraw.Draw(im)
    dr.rounded_rectangle([x, y0, x + SIDE, y1], 14, fill=fill, outline=(120, 130, 150), width=2)
    lines = wrap(name, F_MID, SIDE - 20)
    pic = None
    if t.get("nodes", {}).get(name):
        pic = draw_mol(n if isinstance(n := t["nodes"][name], dict) else mol(n), tint=False)[0]
        pic = pic.crop((24, 24, pic.width - 24, pic.height - 24))
        k = min(1, (SIDE - 20) / pic.width, (y1 - y0 - 16 - 34 * len(lines)) / pic.height)
        pic = pic.resize((int(pic.width * k), int(pic.height * k)), Image.LANCZOS) if k > 0.3 else None
    y = (y0 + y1 - 34 * len(lines) - (pic.height if pic else 0)) / 2
    for s in lines:
        text(dr, x + (SIDE - tlen(s, F_MID)) / 2, y, s, F_MID)
        y += 34
    if pic:
        white = Image.new("RGB", pic.size, fill)
        im.paste(Image.composite(pic, white, pic.convert("L").point(lambda v: 255 if v < 200 else 0)),
                 (int(x + (SIDE - pic.width) / 2), int(y)))


def draw(t):
    cells = t["cells"]
    body = [[(s, f, c) for src, f, c in ((c["family"], F_MID, BAR), (c["reagents"], F_MID, (25, 25, 40)), (c["key"], F_SM, GRAY))
             if src for s in wrap(src, f, MID - 30)] for c in cells]
    hs = [34 * len(b) + 22 for b in body]
    if t.get("nodes"):                       # 구조를 그릴 자리
        for key in ("start", "product"):
            for name, a, b in _runs_of(cells, key):
                lack = 190 - sum(hs[a:b + 1]) - GAP * (b - a)
                if t["nodes"].get(name) and lack > 0:
                    for i in range(a, b + 1):
                        hs[i] += lack // (b - a + 1) + 1
    W, top = 40 + 2 * SIDE + 2 * ARR + MID, 70
    ys = [top + sum(hs[:i]) + GAP * i for i in range(len(hs))]
    im = Image.new("RGB", (W, ys[-1] + hs[-1] + 20), "white")
    dr = ImageDraw.Draw(im)
    dr.rectangle([0, 0, W, 50], fill=BAR)
    text(dr, 20, 8, f"{t['name']}: 무엇을 무엇으로 바꾸나", F_BIG, (255, 255, 255))
    x1, x2, x3 = 20 + SIDE + ARR, 20 + SIDE + ARR + MID, 20 + SIDE + 2 * ARR + MID
    for c, b, y, h in zip(cells, body, ys, hs):
        dr.rounded_rectangle([x1, y, x2, y + h], 10, outline=(190, 200, 220), width=2)
        ty = y + (h - 34 * len(b)) / 2
        for s, f, col in b:
            text(dr, x1 + 15, ty, s, f, col)
            ty += 34
        m = y + h // 2
        dr.line([(x1 - ARR, m), (x1, m)], fill=(120, 130, 150), width=3)
        dr.line([(x2, m), (x3 - 12, m)], fill=(120, 130, 150), width=3)
        dr.polygon([(x3, m), (x3 - 16, m - 9), (x3 - 16, m + 9)], fill=(120, 130, 150))
    for key, x, fill in (("start", 20, (238, 243, 255)), ("product", x3, (236, 248, 238))):
        for name, a, b in _runs_of(cells, key):
            _node(im, t, name, x, ys[a], ys[b] + hs[b], fill)
    return im


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("theme")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    th = load(a.theme)
    errs = check(th)
    print("\n".join(errs) or "지도 검사 통과")
    draw(th).save(a.out)
