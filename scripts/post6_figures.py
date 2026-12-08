"""Post 6 figures 01, 03, 04, 05 in the shared style (figstyle + Okabe-Ito palette).
Outputs go to post6/ with the names the draft refers to. No figure numbers in images.
Captions, alt text and sources live in draft.md, not in the image files.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch, FancyArrowPatch
from figstyle import setup, BG
INK, SOFT = "#F4F4F6", "#B9BDC6"
ENERGY, FLUX, PRESS = "#56B4E9", "#E69F00", "#009E73"
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "post6")

def canvas(w_in, h_in, xmax, ymax):
    setup()
    fig = plt.figure(figsize=(w_in, h_in), facecolor=BG)
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_axis_off()
    ax.set_xlim(0, xmax); ax.set_ylim(0, ymax); ax.set_facecolor(BG)
    return fig, ax

def arrow(ax, x1, y1, x2, y2, color=INK, ls="-", lw=4):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>", mutation_scale=28,
                                 color=color, linewidth=lw, linestyle=ls))

def save(fig, name):
    fig.savefig(os.path.join(OUT, name), dpi=200, facecolor=BG)
    fig.savefig(os.path.join(OUT, name.replace(".png", ".svg")), facecolor=BG)
    plt.close(fig); print("wrote", name)

# 01 three roles of mass
fig, ax = canvas(12, 6.75, 12, 7.0)
panels = [(2.2, "Inertial", "Resists acceleration", ENERGY),
          (6.0, "Passive", "Responds to gravity", FLUX),
          (9.8, "Active", "Sources gravity", PRESS)]
for x, title, sub, col in panels:
    ax.add_patch(FancyBboxPatch((x - 1.35, 2.6), 2.7, 2.7, boxstyle="round,pad=0,rounding_size=0.2",
                                facecolor=col, edgecolor="none", alpha=0.9))
    ax.text(x, 6.75, title, ha="center", va="center", fontsize=26, color=INK, weight="bold")
    ax.text(x, 1.6, sub, ha="center", va="center", fontsize=20, color=SOFT)
arrow(ax, 0.2, 3.95, 0.6 + 0.0, 3.95)           # placeholder keeps style; replaced below
ax.lines.clear() if False else None
# force arrow into inertial panel
arrow(ax, 0.3, 3.95, 0.65, 3.95)
ax.text(0.2, 4.6, "F", fontsize=22, color=INK)
# external field into passive panel
arrow(ax, 6.0, 5.3, 6.0, 4.4, color=INK)
ax.text(6.45, 5.3, "external field", ha="left", va="center", fontsize=16, color=INK)
# emitted field from active panel
for ang in range(0, 360, 45):
    import math
    x0 = 9.8 + 1.5 * math.cos(math.radians(ang)); y0 = 3.95 + 1.5 * math.sin(math.radians(ang))
    x1 = 9.8 + 1.9 * math.cos(math.radians(ang)); y1 = 3.95 + 1.9 * math.sin(math.radians(ang))
    arrow(ax, x0, y0, x1, y1, color=INK, lw=3)
ax.text(6.0, 0.6, "The same box of light plays each role", ha="center", fontsize=18, color=SOFT)
save(fig, "01_three_masses.png")

# 03 Tolman: matter to radiation at fixed total energy
fig, ax = canvas(12, 6.75, 12, 6.75)
ax.add_patch(Circle((3.0, 3.3), 2.3, fill=False, edgecolor=INK, linewidth=4))
ax.add_patch(Circle((9.0, 3.3), 2.3, fill=False, edgecolor=INK, linewidth=4))
for x, y in [(2.2, 4.0), (3.6, 4.6), (2.6, 2.6), (3.9, 2.2), (3.0, 3.4)]:
    ax.add_patch(Circle((x, y), 0.22, color=ENERGY))
import numpy as np
for cx, cy in [(8.2, 4.1), (9.6, 4.6), (8.6, 2.4), (9.6, 2.0)]:
    t = np.linspace(0, 4 * np.pi, 120)
    ax.plot(cx + 0.35 * t / (4 * np.pi) * 2 - 0.35, cy + 0.12 * np.sin(3 * t), color=FLUX, linewidth=3)
arrow(ax, 5.6, 3.3, 6.4, 3.3, lw=5)
ax.text(6.0, 3.85, "Conversion", ha="center", fontsize=16, color=INK)
ax.text(3.0, 0.4, "Matter: E/c²", ha="center", fontsize=22, color=INK)
ax.text(9.0, 0.4, "Radiation: 2E/c²", ha="center", fontsize=22, color=INK)
ax.text(6.0, 6.3, "Same total energy", ha="center", fontsize=18, color=SOFT)
save(fig, "03_tolman.png")

# 04 thin shell: pressure outward, tangential tension along the rim
fig, ax = canvas(8, 8, 8, 8)
cx, cy, R = 4, 4.2, 2.0
ax.add_patch(Circle((cx, cy), R, fill=False, edgecolor=INK, linewidth=6))
for k in range(12):
    a = 2 * np.pi * k / 12
    arrow(ax, cx + 0.5 * R * np.cos(a), cy + 0.5 * R * np.sin(a),
          cx + 0.95 * R * np.cos(a), cy + 0.95 * R * np.sin(a), color=PRESS, lw=4)
for k in range(12):
    a = 2 * np.pi * k / 12 + np.pi / 12
    x, y = cx + (R + 0.35) * np.cos(a), cy + (R + 0.35) * np.sin(a)
    tx, ty = -np.sin(a), np.cos(a)
    arrow(ax, x - 0.45 * tx, y - 0.45 * ty, x + 0.45 * tx, y + 0.45 * ty, color=FLUX, ls="--", lw=3)
ax.text(cx, cy, "p", ha="center", va="center", fontsize=30, color=INK)
ax.text(4, 0.55, r"$\tau = \frac{pR}{2}$", ha="center", fontsize=28, color=INK)
ax.text(4, 7.3, "Solid: pressure    Dashed: wall tension", ha="center", fontsize=18, color=SOFT)
save(fig, "04_shell.png")

# 05 active mass accounting
fig, ax = canvas(12, 6.75, 12, 6.75)
base = 3.2; scale = 0.75
bars = [(2.6, 2 * scale, "Radiation", "+2 E/c²", PRESS, "//", ""),
        (6.0, -1 * scale, "Wall stress", "−1 E/c²", FLUX, "..", ""),
        (9.4, 1 * scale, "Combined", "+1 E/c²", ENERGY, "", "")]
ax.plot([1, 11], [base, base], color=INK, linewidth=2.5)
for x, h, lab, val, col, hatch, _ in bars:
    ax.add_patch(FancyBboxPatch((x - 1.0, min(base, base + h)), 2.0, abs(h),
                                boxstyle="square,pad=0", facecolor=col if hatch == "" else BG,
                                edgecolor=INK, linewidth=2.5, hatch=hatch))
    ax.text(x, base + h + (0.3 if h > 0 else -0.4), val, ha="center",
            va="bottom" if h > 0 else "top", fontsize=22, color=INK, weight="bold")
    ax.text(x, 0.9, lab, ha="center", fontsize=20, color=SOFT)
ax.text(6, 6.3, "Add the wall's stress; the box's energy is conserved", ha="center", fontsize=18, color=SOFT)
save(fig, "05_balance.png")
