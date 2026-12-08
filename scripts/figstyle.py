"""Shared figure style for posts 5 and 6 (Holography).

Import with:  from figstyle import setup, new_figure, legend_strip, BG, FG, MUTED
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

BG = "#181A1F"          # dark background
FG = "#FFFFFF"          # primary strokes and labels
MUTED = "#A9ACB2"       # secondary text
ENERGY = "#6E747F"      # energy density fill
PRESSURE = "#4A4F59"    # normal-stress fill
SHEAR_EDGE = "#FFFFFF"  # hatch colour for shear

SQUARE_IN = (8, 8)      # 1600 x 1600 px at DPI
WIDE_IN = (12, 6.75)    # 2400 x 1350 px at DPI
DPI = 200               # export at 2x display size


def setup():
    matplotlib.rcParams.update({
        "font.family": "DejaVu Sans",
        "mathtext.fontset": "dejavusans",
        "text.color": FG,
        "savefig.facecolor": BG,
        "savefig.dpi": DPI,
    })


def new_figure(size=SQUARE_IN):
    setup()
    fig = plt.figure(figsize=size, facecolor=BG)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_facecolor(BG)
    ax.set_axis_off()
    return fig, ax


def legend_strip(ax, items, x0, y0, width, row_h=0.55, size=18):
    """items: list of (kind, label). kind in {'energy','pressure','flux','shear'}.
    Two columns, rows stacked upward from y0."""
    swatch = {
        "energy": dict(facecolor=ENERGY, edgecolor=FG, hatch=None),
        "pressure": dict(facecolor=PRESSURE, edgecolor=FG, hatch=None),
        "flux": dict(facecolor=BG, edgecolor=FG, hatch="...."),
        "shear": dict(facecolor=BG, edgecolor=FG, hatch="////"),
    }
    col_w = width / 2
    for k, (kind, label) in enumerate(items):
        col, row = k % 2, k // 2
        x = x0 + col * col_w
        y = y0 - row * row_h
        ax.add_patch(Rectangle((x, y - 0.14), 0.32, 0.28, linewidth=1.2, **swatch[kind]))
        ax.text(x + 0.45, y, label, va="center", ha="left", fontsize=size, color=MUTED)
