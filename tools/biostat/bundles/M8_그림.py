#!/usr/bin/env python3
"""M8 시트의 그림. 값은 모두 M8.py 의 자료와 R 로 계산한 값에서 온다.

사용: ~/study/.tools/venv/bin/python3 tools/biostat/bundles/M8_그림.py   → 시트 폴더의 그림/*.png
"""
import math, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import FancyBboxPatch
import check_bundle, sheet

for w in ("", "Bold"):
    fm.fontManager.addfont(f"/usr/share/fonts/truetype/nanum/NanumBarunGothic{w}.ttf")
plt.rcParams.update({"font.family": ["NanumBarunGothic", "DejaVu Sans"], "font.size": 12, "axes.unicode_minus": False, "savefig.dpi": 170,
                     "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#b5b5b5", "text.color": "#191919"})
INK, SUB, LINE, BLUE, ORANGE, PALE = "#191919", "#666666", "#b5b5b5", "#257de0", "#f47230", "#cce3fd"
b = check_bundle.Bundle("M8")
OUT = sheet.target(b, "시트").parent / "그림"
OUT.mkdir(parents=True, exist_ok=True)
drug, placebo = b.m.DATA["drug"], b.m.DATA["placebo"]
T = b.truth["t검정"]["vals"]


def save(fig, name):
    fig.savefig(OUT / name, bbox_inches="tight", facecolor="white", pad_inches=.15)
    plt.close(fig)


def tree():
    fig, ax = plt.subplots(figsize=(10.4, 5.2))
    ax.set(xlim=(0, 105), ylim=(0, 52)); ax.axis("off")

    def box(x, y, w, h, text, on=False, size=11.5):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=1", fc=PALE if on else "white", ec=BLUE if on else LINE, lw=2 if on else 1.1))
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=size, weight="bold" if on else "normal", linespacing=1.4)

    def link(x, y1, y2, x0=None, on=False):
        x0 = x if x0 is None else x0
        mid = (y1 + y2) / 2
        ax.plot([x0, x0, x, x], [y1, mid, mid, y2], color=BLUE if on else LINE, lw=2 if on else 1.1, zorder=3 if on else 1, solid_capstyle="butt")

    xs, w = [14, 37, 60, 83], 21
    cx = [x + w / 2 for x in xs]
    top = sum(cx) / 4
    box(top - 19, 46, 38, 6, "관심변수: 수치형 (두 집단 비교는 순서형도)")
    for i, t in enumerate(["단일 집단", "서로 관련이 있는\n두 집단", "서로 독립적인\n두 집단", "서로 독립적인\n세 집단 이상"]):
        link(cx[i], 46, 39, top, i == 2)
        box(xs[i], 31, w, 8, t, i == 2)
        link(cx[i], 31, 25, on=i == 2)
    for i, t in enumerate(["단일표본 t-검정", "짝진 t-검정", "두 독립표본\nt-검정", "일원분산분석"]):
        box(xs[i], 16, w, 9, t, i == 2)
    box(xs[2], 9, w, 5, "근사적 t-검정", True)
    for i, t in enumerate(["부호 검정", "윌콕슨의\n부호-순위 검정", "윌콕슨의\n순위합 검정", "크루스칼-왈리스\n검정"]):
        box(xs[i], -1, w, 8, t, i == 2)
    for y, t in ((42.5, "집단의 수,\n관련 여부"), (20.5, "정규분포 가정"), (11.5, "등분산이\n아닐 때"), (3, "비모수적\n검정")):
        ax.text(0, y, t, va="center", fontsize=10.5, color=SUB, linespacing=1.4)
    ax.set_ylim(-2, 53)
    save(fig, "전체구조.png")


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


def tdist():
    df, crit, t = round(T["df"]), T["crit"], T["t"]
    k = math.gamma((df + 1) / 2) / math.sqrt(df * math.pi) / math.gamma(df / 2)
    f = lambda x: k * (1 + x * x / df) ** (-(df + 1) / 2)
    xs = [-4.5 + i * .01 for i in range(901)]
    fig, ax = plt.subplots(figsize=(8.6, 3.5))
    for side in (-1, 1):
        part = [x for x in xs if side * x >= crit]
        ax.fill_between(part, [f(x) for x in part], color=PALE)
        ax.plot([side * crit] * 2, [0, .13], color=SUB, lw=1)
        ax.text(side * crit, .137, f"{'−' if side < 0 else ''}{crit:.3f}", ha="center", va="bottom", color=SUB)
    ax.plot(xs, [f(x) for x in xs], color=BLUE, lw=2)
    ax.plot([t, t], [0, .075], color=INK, lw=2)
    ax.text(t + .1, .078, f"계산한 t = {t:.3f}", ha="left", va="bottom", weight="bold")
    for side in (-1, 1):
        ax.text(side * 3.75, .032, "2.5%", ha="center", color=SUB)
    ax.text(0, .17, "귀무가설이 맞을 때\nt 값이 나오는 분포", ha="center", va="center", color=SUB, linespacing=1.5)
    ax.set(ylim=(0, .41), xlim=(-4.5, 4.9), yticks=[], xlabel=f"t (자유도 {df}인 t-분포)", xticks=range(-4, 5), xticklabels=[str(x).replace("-", "−") for x in range(-4, 5)])
    ax.spines["left"].set_visible(False)
    save(fig, "t분포.png")


tree(); strip(); tdist()
print(OUT, *sorted(p.name for p in OUT.glob("*.png")))
