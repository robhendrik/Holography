"""
Figure 3: Two mirrors on a common accelerating support, read by two force gauges at the top.

Author: Rob Hendriks
Article: Why Isn't mc² = 4/3 E? (The Armchair Quantum Physicist, post 5)
Last updated: 2026-12-06

The bottom mirror is no longer supported by its own actuator. It hangs from the
common support by a massless suspension cord. Both gauges sit at the top and
use the same local clock:
  - the direct force gauge reads F_t, the radiation force on the top mirror;
  - the tension gauge reads 𝒯_t, the tension in the cord at the top.
The question posed in the article is whether 𝒯_t equals the radiation force
F_b at the bottom mirror. The figure labels the bottom tension 𝒯_b = F_b, the
balance condition the article uses.

Schematic, not to scale. The blue wavy lines are the light, as in figures 1 and 2.

Output: figure_03.png in this script's folder.
Dependencies: numpy, matplotlib (tested with numpy 2.2.6, matplotlib 3.10.9).
Run: python figure_03.py
"""
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyBboxPatch

# Colours. Dark background, as in the rest of this post.
BG = '#0d1117'
WHITE = '#e8e8e8'
BLUE = '#4a9eff'    # light
GREEN = '#52c77a'   # cord and tension
AMBER = '#f0a040'   # radiation forces
GREY = '#a4adbb'

OUTPUT = Path(__file__).with_suffix('.png')

fig, ax = plt.subplots(figsize=(9, 7), facecolor=BG)
ax.set(xlim=(0, 12), ylim=(0, 9), aspect='equal')
ax.axis('off')
ax.set_facecolor(BG)


def line(xs, ys, c=GREY, lw=2):
    """Plot a polyline with rounded ends."""
    ax.plot(xs, ys, color=c, lw=lw, solid_capstyle='round')


def text(x, y, s, c=WHITE, fs=12, **kw):
    """Centred text label unless ha is given."""
    ax.text(x, y, s, color=c, fontsize=fs, ha=kw.pop('ha', 'center'), va='center', **kw)


def arrow(x, y, Y, c):
    """Vertical arrow from (x, y) to (x, Y)."""
    ax.annotate('', (x, Y), (x, y),
                arrowprops=dict(arrowstyle='-|>', lw=2.2, color=c, mutation_scale=16))


def gauge(x, label, c):
    """Gauge box at the top, with its label."""
    ax.add_patch(FancyBboxPatch((x - .72, 6.85), 1.44, .65, boxstyle='round,pad=.06',
                                facecolor='#1a2030', edgecolor=c, lw=1.8, zorder=4))
    text(x, 7.17, label, c, 15, zorder=5)


# Common support bar, with the two gauges hanging from it.
text(6, 8.65, 'Common accelerating support', WHITE, 16, weight='bold')
ax.add_patch(Rectangle((2.5, 8.05), 6.5, .22, facecolor='#8993a5'))
for x in [4.1, 8.5]:
    line([x, x], [7.5, 8.05])
gauge(4.1, r'$F_t$', AMBER)
gauge(8.5, r'$\mathcal{T}_t\;=?$', GREEN)
text(3.2, 7.17, 'Direct force\ngauge', AMBER, 10, ha='right')
text(9.45, 7.17, 'Tension\ngauge', GREEN, 10, ha='left')

# Connections: the direct gauge rod goes straight to the top mirror,
# the cord goes down the right and then to the bottom mirror.
line([4.1, 4.1], [6.85, 5.7], AMBER, 3)
line([8.5, 8.5, 7.0], [6.85, 1.55, 1.55], GREEN, 3)

# Top and bottom mirrors.
for y, name in [(5.55, 'Top mirror'), (1.55, 'Bottom mirror')]:
    ax.add_patch(Rectangle((2.8, y - .15), 4.2, .30, facecolor='#c0c8d8', zorder=3))
    text(5.1, y, name, BG, 11, weight='bold', zorder=4)

# Light bouncing between the mirrors: two wavy paths, one down and one up.
for x, y_start, y_end in [(4.5, 1.95, 5.13), (5.65, 5.13, 1.95)]:
    t = np.linspace(0, 1, 400)
    y = y_start + (y_end - y_start) * t
    x_wave = x + .11 * np.sin(2 * np.pi * 4 * t)
    line(x_wave, y, BLUE, 1.8)
    arrow(x, y[-20], y[-1], BLUE)

# Radiation forces on the mirrors, and the acceleration arrow on the left.
arrow(3.1, 5.74, 6.48, AMBER)
text(2.85, 6.12, r'$F_t$', AMBER, 14, ha='right')
arrow(3.1, 1.36, .62, AMBER)
text(2.85, .99, r'$F_b$', AMBER, 14, ha='right')
text(8.8, 3.8, 'Suspension\ncord', GREEN, 12, ha='left')
text(8.8, 1.55, r'$\mathcal{T}_b=F_b$', GREEN, 13, ha='left')
arrow(1.05, 3.0, 4.45, WHITE)
text(1.05, 4.75, r'$a$', WHITE, 16)
text(6, .12, 'Both gauges use the same local clock.', GREY, 12)

fig.savefig(OUTPUT, dpi=240, bbox_inches='tight', pad_inches=.2, facecolor=BG)
plt.close(fig)
