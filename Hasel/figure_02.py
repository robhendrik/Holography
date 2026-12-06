"""
Figure 2: Two independently supported mirrors, each with its own force gauge and clock.

Author: Rob Hendriks
Article: Why Isn't mc² = 4/3 E? (The Armchair Quantum Physicist, post 5)
Last updated: 2026-12-06

Each mirror has a local force gauge (F_t at the top, F_b at the bottom) and a
local clock (dτ_t, dτ_b). Light bounces vertically between the mirrors. The
bottom mirror feels a larger radiation force because the light is blueshifted
and its clock runs slower, giving F_b = F_t / (1 - ε)², with ε = a h / c².

The orange arrows are the outward radiation forces on the mirrors, not the
actuator forces. The arrow labelled a is the acceleration of the frame.
Schematic, not to scale.

Output: figure_02.png in this script's folder.
Dependencies: numpy, matplotlib (tested with numpy 2.2.6, matplotlib 3.10.9).
Run: python figure_02.py
"""
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle

# Colours. Dark background, as in the rest of this post.
BG = '#0d1117'
WHITE = '#e8e8e8'
GREY = '#9299aa'
BLUE = '#4a9eff'    # radiation
AMBER = '#f0a040'   # radiation forces
GREEN = '#52c77a'   # local gauge readings

OUTPUT = Path(__file__).with_suffix('.png')

fig, ax = plt.subplots(figsize=(8, 6))
fig.patch.set_facecolor(BG)
ax.set_facecolor(BG)
ax.set(xlim=(0, 10), ylim=(0, 8.8), aspect='equal')
ax.axis('off')


def arrow(x, y, X, Y, c, lw=2):
    """Straight arrow from (x, y) to (X, Y)."""
    ax.annotate('', (X, Y), (x, y),
                arrowprops=dict(arrowstyle='-|>', color=c, lw=lw, mutation_scale=15))


# Top mirror (y = 6) and bottom mirror (y = 2), each with its gauge and clock on the left.
for y, name, lab, clock in [(6, 'Top mirror', r'$F_t$', r'$d\tau_t$'),
                            (2, 'Bottom mirror', r'$F_b$', r'$d\tau_b$')]:
    # Mirror bar with its name.
    ax.add_patch(FancyBboxPatch((3, y - .13), 4, .26, boxstyle='round,pad=.02',
                                facecolor='#c0c8d8', linewidth=0, zorder=3))
    ax.text(5, y, name, color=BG, ha='center', va='center', fontsize=10, weight='bold', zorder=4)
    # Dotted line from the force gauge to the mirror.
    ax.plot([2.35, 3], [y, y], color=GREY, ls=':')
    # Force gauge (circle with the gauge label).
    ax.add_patch(Circle((1.85, y), .43, facecolor='#1a2030', edgecolor=GREEN, lw=1.5))
    ax.text(1.85, y, lab, color=GREEN, ha='center', va='center', fontsize=15)
    # Clock (circle with hands) below the gauge.
    ax.add_patch(Circle((1.85, y - .95), .26, facecolor='#1a2030', edgecolor=WHITE, lw=1.2))
    ax.plot([1.85, 1.85, 2.0], [y - .78, y - .95, y - .99], color=WHITE, lw=1.3)
    ax.text(2.23, y - .95, clock, color=WHITE, va='center', fontsize=12)
    # Outward radiation force on the mirror: up for the top, down for the bottom.
    # This is a force on the mirror, not the actuator force.
    dy = .85 if y == 6 else -1.15
    arrow(6.65, y, 6.65, y + dy, AMBER)
    ax.text(7.0, y + dy * .65, lab, color=AMBER, va='center', fontsize=14)

# Light bouncing between the mirrors: two wavy paths, one down and one up.
for x, y_start, y_end in [(4.5, 2.2, 5.8), (5.5, 5.8, 2.2)]:
    t = np.linspace(0, 1, 400)
    y = y_start + (y_end - y_start) * t
    x_wave = x + .11 * np.sin(2 * np.pi * 4 * t)
    ax.plot(x_wave, y, color=BLUE, lw=1.7)
    arrow(x_wave[-15], y[-15], x_wave[-1], y[-1], BLUE, 1.5)

# Acceleration arrow and the separation h between the mirrors.
arrow(9.25, 3.4, 9.25, 4.7, WHITE)
ax.text(9.25, 4.95, r'$a$', color=WHITE, ha='center', fontsize=15)
ax.annotate('', (3.35, 5.82), (3.35, 2.18), arrowprops=dict(arrowstyle='<->', color=GREY, lw=1.2))
ax.text(3.1, 4, r'$h$', color=GREY, ha='right', va='center', fontsize=14)

# Title, result, and legend.
ax.text(5, 8.05, 'Independent mirrors', color=WHITE, ha='center', fontsize=17, weight='bold')
ax.text(5, .35, r'$F_b=\frac{F_t}{(1-\varepsilon)^2}$', color=GREEN, ha='center', fontsize=19)
ax.text(8.15, 7.3, 'Orange: radiation force', color=AMBER, ha='center', fontsize=9)

fig.savefig(OUTPUT, dpi=200, bbox_inches='tight', facecolor=BG)
plt.close(fig)
