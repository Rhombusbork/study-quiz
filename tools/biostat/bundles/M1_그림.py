#!/usr/bin/env python3
"""M1 시트의 그림. 값은 모두 M1.py 의 자료에서 온다.

사용: ~/study/.tools/venv/bin/python3 tools/biostat/bundles/M1_그림.py   → 시트 폴더의 그림/*.png
"""
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check_bundle
from figs import BLUE, INK, LINE, ORANGE, PALE, SUB, FancyBboxPatch, plt, saver

b = check_bundle.Bundle("M1")
save = saver(b)
D = b.m.DATA


def kinds():
    fig, ax = plt.subplots(figsize=(10.4, 4.6))
    ax.set(xlim=(0, 104), ylim=(0, 46)); ax.axis("off")

    def box(cx, y, w, h, text, fc="white", ec=LINE, bold=False):
        ax.add_patch(FancyBboxPatch((cx - w / 2, y), w, h, boxstyle="round,pad=0,rounding_size=1", fc=fc, ec=ec, lw=1.4))
        ax.text(cx, y + h / 2, text, ha="center", va="center", weight="bold" if bold else "normal", linespacing=1.5)

    def link(x0, y0, x1, y1):
        mid = (y0 + y1) / 2
        ax.plot([x0, x0, x1, x1], [y0, mid, mid, y1], color=LINE, lw=1.2, zorder=0)

    box(52, 39, 20, 6, "변수의 자료", bold=True)
    for cx, name, kids in (
            (26, "범주형 자료\n(질적 자료)", ((13, "명목형 자료", "순서가 없음", "혈액형, 결혼상태"), (39, "순서형 자료", "순서가 있음", "병기, 통증 강도"))),
            (78, "수치형 자료\n(양적 자료)", ((65, "이산형 자료", "센 값(정수)", "병원에 간 횟수"), (91, "연속형 자료", "잰 값", "키, 몸무게")))):
        link(52, 39, cx, 34)
        box(cx, 25, 24, 9, name, PALE, BLUE, True)
        for x, kid, rule, ex in kids:
            link(cx, 25, x, 19)
            box(x, 12, 23, 7, kid, bold=True)
            ax.text(x, 8.5, rule, ha="center", va="center")
            ax.text(x, 4, "예: " + ex, ha="center", va="center", color=SUB, fontsize=11)
    save(fig, "전체구조.png")


def samples():
    pef = D["pefAll"]
    er = [i for i, n in enumerate(D["erAll"], 1) if n >= 3]
    mu = sum(pef) / len(pef)
    rows = [(f"모집단 (N = {len(pef)})", range(1, len(pef) + 1), LINE), (f"표본 1 (n = {len(D['idA'])})\n무작위추출", D["idA"], BLUE),
            (f"표본 2 (n = {len(D['idB'])})\n무작위추출", D["idB"], BLUE), (f"응급실에 자주 온\n환자 (n = {len(er)})", er, ORANGE)]
    fig, ax = plt.subplots(figsize=(9.4, 5))
    ax.plot([mu, mu], [-.45, 3.62], color=SUB, lw=1.2, ls=(0, (4, 3)), zorder=0)
    for k, (name, ids, c) in enumerate(rows):
        y, v = 3 - k, [pef[i - 1] for i in ids]
        seen = Counter()
        for x in sorted(v):
            ax.scatter(x, y + .17 * seen[x], s=75, color=c, edgecolor="white", lw=1.2, zorder=3)
            seen[x] += 1
        m = sum(v) / len(v)
        ax.plot([m, m], [y - .2, y + .2], color=INK, lw=2.4, zorder=4)
        ax.text(m, y - .24, f"{'모평균 μ =' if not k else '평균'} {m:g}", ha="center", va="top", zorder=5, bbox=dict(fc="white", ec="none", pad=1))
    ax.set(ylim=(-.6, 3.7), xlim=(205, 455), yticks=[3, 2, 1, 0], yticklabels=[r[0] for r in rows], xlabel="최대호기유속 (L/min)")
    ax.tick_params(length=0); ax.spines["left"].set_visible(False)
    save(fig, "표본추출.png")


kinds(); samples()
