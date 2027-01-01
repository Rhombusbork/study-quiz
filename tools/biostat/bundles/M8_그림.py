#!/usr/bin/env python3
"""M8 시트의 그림. 값은 모두 M8.py 의 자료와 R 로 계산한 값에서 온다.

사용: ~/study/.tools/venv/bin/python3 tools/biostat/bundles/M8_그림.py   → 시트 폴더의 그림/*.png
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check_bundle
from figs import BLUE, INK, LINE, ORANGE, plt, saver, tdist, tree

b = check_bundle.Bundle("M8")
save = saver(b)
drug, placebo = b.m.DATA["drug"], b.m.DATA["placebo"]


def strip():
    fig, ax = plt.subplots(figsize=(8.6, 3.1))
    for y, v, c, name in ((1, drug, BLUE, "신약군"), (0, placebo, ORANGE, "위약군")):
        m = sum(v) / len(v)
        ax.plot([min(v), max(v)], [y, y], color=LINE, lw=1.2, zorder=1)
        ax.scatter(v, [y] * len(v), s=95, color=c, edgecolor="white", lw=1.5, zorder=3)
        ax.plot([m, m], [y - .24, y + .24], color=INK, lw=2, zorder=2)
        ax.text(m, y + (.29 if y else -.29), f"평균 {m:g}", ha="center", va="bottom" if y else "top")
    m1, m2 = sum(drug) / len(drug), sum(placebo) / len(placebo)
    ax.annotate("", (m1, .5), (m2, .5), arrowprops=dict(arrowstyle="<->", color=INK, lw=1.4, shrinkA=0, shrinkB=0))
    ax.text(m1 + .3, .5, f"평균 차이 {m1 - m2:g}", va="center")
    ax.set(ylim=(-.65, 1.6), xlim=(2, 24), xticks=range(4, 25, 2), yticks=[0, 1], yticklabels=[f"위약군 (n = {len(placebo)})", f"신약군 (n = {len(drug)})"], xlabel="수축기혈압 강하량 (mmHg)")
    ax.tick_params(length=0); ax.spines["left"].set_visible(False)
    save(fig, "자료.png")


tree(save, {2}); strip(); tdist(save, b.truth["t검정"]["vals"])
