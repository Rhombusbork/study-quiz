#!/usr/bin/env python3
"""M2 시트의 그림. 값은 모두 M2.py 의 자료에서 온다.

사용: ~/study/.tools/venv/bin/python3 tools/biostat/bundles/M2_그림.py   → 시트 폴더의 그림/*.png
"""
import sys
from collections import Counter
from pathlib import Path
from statistics import mean, median

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check_bundle
from figs import BLUE, INK, LINE, ORANGE, PALE, SUB, FancyBboxPatch, plt, saver

b = check_bundle.Bundle("M2")
save = saver(b)
D = b.m.DATA


def flow():
    fig, ax = plt.subplots(figsize=(10.4, 3.9))
    ax.set(xlim=(0, 104), ylim=(0, 39)); ax.axis("off")
    steps = [("입력", "한 줄에 한 사람,\n한 열에 한 변수", "숫자 코드\n결측값의 코드\n환자 id"),
             ("오류 검토", "입력이 틀린 값을\n찾아 확인", "이중 입력\n범위 검토\n날짜 검토"),
             ("결측값", "왜 비었는지\n살피기", "결측의 세 종류\n단순대체\n다중대체"),
             ("이상값", "동떨어진 값의\n영향을 보기", "그림으로 찾기\n민감도 분석")]
    w, gap = 23, 4
    for i, (name, job, words) in enumerate(steps):
        x = i * (w + gap)
        ax.add_patch(FancyBboxPatch((x, 30), w, 7, boxstyle="round,pad=0,rounding_size=1", fc=PALE, ec=BLUE, lw=1.4))
        ax.text(x + w / 2, 33.5, name, ha="center", va="center", weight="bold", fontsize=13)
        ax.text(x + w / 2, 23.5, job, ha="center", va="center", linespacing=1.5)
        ax.plot([x + 2, x + w - 2], [18, 18], color=LINE, lw=1)
        ax.text(x + w / 2, 15.5, words, ha="center", va="top", color=SUB, linespacing=1.7)
        if i < 3:
            ax.annotate("", (x + w + gap - .4, 33.5), (x + w + .4, 33.5), arrowprops=dict(arrowstyle="-|>", color=SUB, lw=1.4))
    save(fig, "전체구조.png")


def scatter():
    wt = dict(zip(D["id"], D["weight"]))
    wt[9] = round(160 * .4536, 1)      # 기록지의 160 lb
    del wt[7]                          # 결측값으로 처리
    ht = dict(zip(D["id"], D["height"]))
    fig, ax = plt.subplots(figsize=(7.4, 4.4))
    for i, y in wt.items():
        ax.scatter(ht[i], y, s=75, color=ORANGE if i == 8 else BLUE, edgecolor="white", lw=1.2, zorder=3)
    ax.text(ht[8] - 1.2, wt[8], f"8번: {ht[8]} cm, {wt[8]:g} kg", ha="right", va="center", weight="bold")
    ax.set(xlim=(150, 195), ylim=(45, 85), xlabel="키 (cm)", ylabel="체중 (kg)")
    save(fig, "산점도.png")


def outlier():
    v = D["sbp1"]
    fig, ax = plt.subplots(figsize=(9.4, 3.7))
    for y, vals in ((1, v), (0, [x for i, x in zip(D["id"], v) if i != 10])):
        seen = Counter()
        for x in sorted(vals):
            ax.scatter(x, y + .1 * seen[x], s=60, color=ORANGE if x == max(v) else BLUE, edgecolor="white", lw=1, zorder=3)
            seen[x] += 1
        m, md = mean(vals), median(vals)
        ax.plot([m, m], [y - .1, y + .38], color=INK, lw=2.2, zorder=4)
        ax.plot([md, md], [y - .1, y + .38], color=SUB, lw=1.8, ls=(0, (3, 2)), zorder=5)
        ax.text(160, y + .3, f"평균 {m:g} (실선), 중앙값 {md:g} (점선)", va="center")
    ax.text(max(v), 1.13, "10번", ha="center", weight="bold")
    ax.set(ylim=(-.25, 1.55), xlim=(138, 225), yticks=[1, 0], yticklabels=["", ""], xlabel="시작 전 수축기혈압 (mmHg)")
    for y, t in ((1, f"10번을 넣음\n(n = {len(v)})"), (0, f"10번을 뺌\n(n = {len(v) - 1})")):
        ax.text(136.5, y + .08, t, ha="right", va="center", linespacing=1.5)
    ax.tick_params(axis="y", length=0); ax.spines["left"].set_visible(False)
    save(fig, "이상값.png")


flow(); scatter(); outlier()
