"""用合成数据演示两种 Origin 风格的排版。无需原图、实验文件或网络。

python origin_style.py --out ./preview
依赖 numpy、matplotlib、Pillow。只在指定目录创建新图，已有文件不覆盖。
"""
from argparse import ArgumentParser
from pathlib import Path

import matplotlib as mpl
mpl.use("Agg")
from matplotlib import font_manager, patheffects, pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle
from matplotlib.ticker import AutoMinorLocator, MultipleLocator
import numpy as np


DPI = 600
COLORS = ("#554948", "#ffa000", "#d6c600", "#124d41", "#008ad0", "#2e40c9", "#f794a2")
MARKERS = ("s", "o", "^", "v", "D", "<", ">")
LABELS = tuple(f"Set {letter}" for letter in "ABCDEFG")
RED = "#ed3737"


def font_settings():
    # 原参考图为英文。中文任务可直接传中文标签，优先用黑体。
    installed = {f.name for f in font_manager.fontManager.ttflist}
    latin = next(f for f in ("Times New Roman", "Liberation Serif", "DejaVu Serif")
                 if f in installed)
    chinese = next((f for f in ("SimHei", "Noto Sans CJK SC", "Microsoft YaHei")
                    if f in installed), None)
    print("Fonts:", latin, "/", chinese or "no CJK font (English demo)")
    return {"font.family": [latin] + ([chinese] if chinese else []),
            "font.size": 17, "axes.axisbelow": True, "axes.linewidth": 3.0,
            "lines.solid_capstyle": "round", "legend.fancybox": False,
            "legend.framealpha": 1, "legend.edgecolor": "black",
            "savefig.bbox": None}


def make_axes(size_px, box, xlim, ylim):
    # 字号、线宽以 pt 定义。画布尺寸和四周留白按参考图片的比例设置。
    fig = plt.figure(figsize=tuple((n + 0.01) / DPI for n in size_px), dpi=DPI)
    ax = fig.add_axes(box, xlim=xlim, ylim=ylim)
    for side in ax.spines.values():
        side.set_visible(True)
        side.set_zorder(10)
    for axis, step, divisions in [(ax.xaxis, 0.5, 5), (ax.yaxis, 0.1, 2)]:
        axis.set_major_locator(MultipleLocator(step))
        axis.set_minor_locator(AutoMinorLocator(divisions))
    ax.tick_params(which="both", direction="in", width=3, top=False, right=False)
    ax.tick_params(which="major", length=8.4, pad=7)
    ax.tick_params(which="minor", length=4.1)
    ax.grid(which="major", color="#a9a9a9", alpha=0.76, lw=0.62, ls=(0, (4, 4)))
    ax.set_xlabel("Distance (m)", fontsize=22, labelpad=10)
    ax.set_ylabel("Response (a.u.)", fontsize=22, labelpad=5)
    return fig, ax


def legend(ax, handles, anchor, title=None):
    obj = ax.legend(handles=handles, title=title, loc="upper right",
                    bbox_to_anchor=anchor, borderaxespad=0, fontsize=15.5,
                    title_fontsize=15.5, handletextpad=0.40, handlelength=2.2,
                    borderpad=0.28, labelspacing=0.25)
    obj.get_frame().set_path_effects([
        patheffects.SimplePatchShadow(offset=(1.8, -1.8), alpha=0.62),
        patheffects.Normal()])
    return obj


def axes_example():
    # 演示数据彼此独立，不代表任何试验。迁移时重设数据、轴限及标注位置。
    x = np.array([1.50, 1.73, 1.97, 2.53, 3.52, 3.92, 4.32])
    y = np.array([
        [.584, .542, .255, .047, .043, .027, .017],
        [.589, .556, .243, .049, .063, .052, .024],
        [.598, .568, .480, .200, .072, .054, .028],
        [.603, .571, .562, .235, .084, .078, .045],
        [.610, .579, .581, .296, .103, .084, .054],
        [.618, .588, .594, .322, .147, .128, .092],
        [.613, .584, .590, .301, .115, .095, .048],
    ])
    fig, ax = make_axes((5017, 4171), [.105, .128, .869, .842],
                        (1.2, 4.5), (-.02, .70))
    # 分区、百分数和箭头是可选图层，只在数据含义允许时使用。
    for left, right, color, label, center in [
        (1.2, 1.72, "#e7def2", "Region I", 1.47),
        (1.72, 3.52, "#fffde4", "Region II", 2.55),
        (3.52, 4.50, "#e9f3f7", "Region III", 3.73),
    ]:
        ax.axvspan(left, right, color=color, lw=0, zorder=0)
        ax.text(center, .005, label, ha="center", fontsize=12)
    handles = []
    for values, color, marker, name in zip(y, COLORS, MARKERS, LABELS):
        artist, = ax.plot(x, values, color=color, marker=marker, lw=2,
                          ms=6.6, mfc="none", mew=1.05, label=name)
        handles.append(artist)
    for i, (position, values) in enumerate(zip(x, y.T)):
        lo, hi = values.min(), values.max()
        ax.add_patch(Rectangle((position - .056, lo), .112, hi - lo,
                               fc="#574c3a18", ec=RED, ls=(0, (5, 5)), lw=.9))
        # 用数据坐标定位测点，用 pt 保持文字与数据的固定间距。
        shift = {3: 14, 4: 10}.get(i, 0)
        ax.annotate(f"{100 * (hi - lo) / hi:.1f}%", (position, hi),
                    xytext=(shift, 5), textcoords="offset points", ha="center",
                    color=RED, weight="bold", fontsize=10.5,
                    family=mpl.rcParams["font.family"][0])
        ax.annotate("", (position, hi), xytext=(shift, 27),
                    textcoords="offset points",
                    arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.5,
                                    shrinkB=15, shrinkA=0, mutation_scale=9))
    ax.annotate("Relative range (%)", xy=(2.10, .615), xytext=(2.40, .645),
                fontsize=13, bbox=dict(fc="white", ec="none", pad=.5),
                arrowprops=dict(arrowstyle="-|>", color="black", lw=1.4))
    legend(ax, handles, (.983, .976))
    return fig


def curves_example():
    # 已知的演示曲线和人为扰动的样点。实际任务中须由用户数据和真实模型替换。
    fig, ax = make_axes((4927, 4084), [.106, .134, .874, .852],
                        (1.75, 4.60), (-.05, .65))
    x = np.array([1.92, 2.52, 3.54, 3.94, 4.34])
    grid = np.linspace(x[0], x[-1], 400)
    rng = np.random.default_rng(42)
    points, lines = [], []
    for i, (name, color, marker) in enumerate(zip(LABELS, COLORS, MARKERS)):
        scale = [.24, .32, .395, .49, .56, .595, .61][i]
        rate = [2.7, 2.3, 2.0, 1.73, 1.60, 1.48, 1.38][i]

        def model(t):
            return .012 + .008 * i + (scale - .012 - .008 * i) * np.exp(-rate * (t-x[0]))

        values = model(x) + rng.normal(0, .007, len(x))
        ax.errorbar(x, values, yerr=.009, fmt=marker, color=color, mfc="none",
                    ms=7, mew=1.1, capsize=3, elinewidth=.9, zorder=4)
        line, = ax.plot(grid, model(grid), color=color, lw=1.85, label=name)
        lines.append(line)
        points.append(Line2D([], [], color=color, marker=marker, linestyle="none",
                             ms=7, mfc="none", mew=1.1, label=name))
    # add_artist 保留第一组图例，便于独立调整点、线图例的顺序和位置。
    ax.add_artist(legend(ax, points, (.771, .978), "Synthetic points"))
    legend(ax, lines, (.982, .978), "Model curves")
    return fig


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True, help="新图输出目录")
    folder = parser.parse_args().out
    folder.mkdir(parents=True, exist_ok=True)
    jobs = [(folder / "axes-style-python.jpg", axes_example),
            (folder / "fig9-SIM-python.jpg", curves_example)]
    for path, _ in jobs:
        if path.exists():
            parser.error(f"拒绝覆盖 {path}，请指定新的输出目录")
    with mpl.rc_context(font_settings()):
        for path, draw in jobs:
            fig = draw()
            try:
                with path.open("xb") as f:
                    fig.savefig(f, format="jpeg", dpi=DPI, facecolor="white",
                                transparent=False, pil_kwargs={"quality": 90})
            finally:
                plt.close(fig)


if __name__ == "__main__":
    main()

