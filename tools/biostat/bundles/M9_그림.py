#!/usr/bin/env python3
"""M9 시트의 그림. 값은 모두 M9.py 의 자료와 R 로 계산한 값에서 온다.

사용: ~/study/.tools/venv/bin/python3 tools/biostat/bundles/M9_그림.py   → 시트 폴더의 그림/*.png
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check_bundle
from figs import BLUE, INK, LINE, ORANGE, SUB, plt, saver, tdist, tree

b = check_bundle.Bundle("M9")
save = saver(b)
placebo, drug = b.m.DATA["placebo"], b.m.DATA["drug"]
minus = lambda x: f"{x:g}".replace("-", "−")


def paired():
    """왼쪽은 사람마다 이은 두 값, 오른쪽은 차이. 세로 눈금 한 칸의 길이를 같게 해서 흩어진 정도를 바로 비교한다."""
    d = [y - x for x, y in zip(placebo, drug)]
    fig, (l, r) = plt.subplots(1, 2, figsize=(9.2, 4.6), gridspec_kw=dict(width_ratios=[1.25, 1], wspace=.3))
    for x, y in zip(placebo, drug):
        c = BLUE if y > x else ORANGE
        l.plot([0, 1], [x, y], color=c, lw=1.6, marker="o", ms=7, mec="white", mew=1.2)
    l.set(xlim=(-.3, 1.3), ylim=(24, 66), xticks=[0, 1], xticklabels=[b.m.LABELS["placebo"], b.m.LABELS["drug"]], ylabel="HDL 콜레스테롤 (mg/dL)", title="사람마다 이은 두 값")
    r.axhline(0, color=SUB, lw=1, ls=(0, (4, 3)))
    r.scatter([i + 1 for i in range(len(d))], d, s=85, color=[BLUE if v > 0 else ORANGE for v in d], edgecolor="white", lw=1.2, zorder=3)
    m = sum(d) / len(d)
    r.axhline(m, color=INK, lw=1.8)
    r.text(len(d) + .7, m, f"평균 {minus(m)}", va="center")
    r.set(xlim=(.4, len(d) + .6), ylim=(-15, 27), xticks=range(1, len(d) + 1), yticks=range(-10, 21, 10), xlabel="환자", ylabel="차이 (신약 − 위약)", title="사람마다 구한 차이")
    r.set_yticks(range(-10, 21, 10), [minus(v) for v in range(-10, 21, 10)])
    for ax in (l, r):
        ax.tick_params(length=0)
        ax.grid(axis="y", color="#eeeeee"); ax.set_axisbelow(True)
    save(fig, "자료.png")


tree(save, {0, 1}); paired(); tdist(save, b.truth["짝진"]["vals"])
