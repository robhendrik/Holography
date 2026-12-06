"""
Figure 1: Hasenöhrl's thermal cavity and the simplified one-dimensional model.

Author: Rob Hendriks
Article: Why Isn't mc² = 4/3 E? (The Armchair Quantum Physicist, post 5)
Last updated: 2026-12-06

Left panel: a reflecting cavity filled with thermal radiation. The random blue
arrows (fixed seed) stand for photons travelling in many directions.
Right panel: the simplified model, with light bouncing only along the
acceleration axis between two mirrors.

In both panels F_t and F_b are the outward radiation forces on the top and
bottom ends, and a is the (upward) acceleration. This is a schematic, not a
quantitative plot.

Output: figure_01.png in this script's folder.
Dependencies: numpy, matplotlib (tested with numpy 2.2.6, matplotlib 3.10.9).
Run: python figure_01.py
"""
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

# Colours. Dark background, as in the rest of this post.
BG = '#0d1117'
WHITE = '#e8e8e8'
GREY = '#929baa'
BLUE = '#4a9eff'     # radiation
AMBER = '#f0a040'    # radiation forces
MIRROR = '#c0c8d8'   # end caps and mirrors

OUTPUT = Path(__file__).with_suffix('.png')

# Two panels side by side. Each uses a 0-8 (x) by 0-10 (y) data coordinate system.
fig, axes = plt.subplots(1, 2, figsize=(10, 6), facecolor=BG)
panel_titles = ["Hasenöhrl's thermal cavity", 'Our one-dimensional model']
panel_subtitles = ['Reflecting walls · blackbody end caps', 'Two independently supported mirrors']

for ax, title, subtitle in zip(axes, panel_titles, panel_subtitles):
    ax.set(xlim=(0, 8), ylim=(0, 10), aspect='equal')
    ax.axis('off')
    ax.text(4, 9.6, title, ha='center', color=WHITE, fontsize=14, weight='bold')
    ax.text(4, .35, subtitle, ha='center', color=GREY, fontsize=10)

    # Radiation forces: F_t points up from the top end, F_b points down from the bottom end.
    for y, dy, label in [(7.6, 1, r'$F_t$'), (2.4, -1.25, r'$F_b$')]:
        ax.annotate('', (4, y + dy), (4, y),
                    arrowprops=dict(arrowstyle='-|>', color=AMBER, lw=2, mutation_scale=15))
        ax.text(4.35, y + dy * .65, label, color=AMBER, fontsize=13, va='center')

    # Acceleration arrow on the right, pointing up.
    ax.annotate('', (7, 6), (7, 4.2),
                arrowprops=dict(arrowstyle='-|>', color=WHITE, lw=2, mutation_scale=15))
    ax.text(7, 6.2, r'$a$', color=WHITE, ha='center', fontsize=14)

    # The two end caps (or mirrors), drawn above the arrows.
    for y in [2.4, 7.6]:
        ax.add_patch(Rectangle((2.3, y - .12), 3.4, .24,
                               facecolor=MIRROR, edgecolor=WHITE, lw=.7, zorder=4))

# Left panel: the thermal cavity walls and randomly oriented photon arrows.
ax = axes[0]
ax.add_patch(Rectangle((2.3, 2.52), 3.4, 4.96, facecolor='#111925', edgecolor=GREY, lw=1.5))
rng = np.random.default_rng(42)  # fixed seed, so the figure is reproducible
for _ in range(28):
    x = rng.uniform(2.8, 5.2)
    y = rng.uniform(3, 7)
    theta = rng.uniform(0, 2 * np.pi)   # direction of travel
    length = rng.uniform(.35, .7)
    dx = length * np.cos(theta)
    dy = length * np.sin(theta)
    ax.annotate('', (x + dx / 2, y + dy / 2), (x - dx / 2, y - dy / 2),
                arrowprops=dict(arrowstyle='-|>', color=BLUE, lw=1.2, mutation_scale=9))

# Right panel: light bouncing vertically. Each path is a wavy line, with a
# small sideways wiggle to suggest travelling light.
ax = axes[1]
for x, y_start, y_end in [(3.65, 2.55, 7.45), (4.35, 7.45, 2.55)]:
    t = np.linspace(0, 1, 400)
    y = y_start + (y_end - y_start) * t
    x_wave = x + .11 * np.sin(2 * np.pi * 7 * t)
    ax.plot(x_wave, y, color=BLUE, lw=1.7)
    # Arrowhead on the last part of the path.
    ax.annotate('', (x_wave[-1], y[-1]), (x_wave[-18], y[-18]),
                arrowprops=dict(arrowstyle='-|>', color=BLUE, lw=1.5))
# Dotted lines mark the reflection points at the mirrors.
for y in [2.55, 7.45]:
    ax.plot([3.65, 4.35], [y, y], color=BLUE, ls=':', lw=1)

fig.subplots_adjust(left=.025, right=.975, bottom=.03, top=.97, wspace=.06)
fig.savefig(OUTPUT, dpi=220, facecolor=BG, bbox_inches='tight', pad_inches=.15)
plt.close(fig)
