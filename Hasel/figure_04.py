"""
Figure 4: One cord, two observers.

Author: Rob Hendriks
Article: Why Isn't mc² = 4/3 E? (The Armchair Quantum Physicist, post 5)
Last updated: 2026-12-06

Shows the same massless, non-stretching cord (tension 𝒯) as seen by two observers:
  - Alice (left) moves with the cord. Neither end force does work, so the
    energy flux S and momentum density g are zero. The stress-energy tensor
    is diagonal: T_A = [[u, 0], [0, p]].
  - Bob (right) sees the cord move at velocity v. A Lorentz boost (first order
    in β = v/c) gives an energy flux S ≈ v(u + p) and momentum density
    g = S/c², so the off-diagonal entries of T_B become β(u + p).

Here u is the energy density and p the momentum flux (p = -𝒯/A for the cord).

Output: figure_04.png in this script's folder (2880 x 1440 px).
Dependencies: matplotlib (tested with 3.10.9). No random numbers are used.
Run: python figure_04.py
"""
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

# Colours. Dark background, as in the rest of this post.
BG = '#101b2c'
WHITE = '#e8eef5'
BLUE = '#75bfff'     # stress-energy flux and off-diagonal terms
GREEN = '#81d7b4'    # the cord and momentum flux p
ORANGE = '#f6a04b'   # the tension at the cord ends
MUTED = '#a5b4c6'    # secondary text and zero entries

OUTPUT = Path(__file__).with_suffix('.png')

# Two panels side by side (Alice on the left, Bob on the right).
# Each panel uses a 10 x 8 data coordinate system.
fig, axes = plt.subplots(1, 2, figsize=(12, 6), facecolor=BG)
fig.subplots_adjust(left=.04, right=.96, top=.83, bottom=.08, wspace=.16)
fig.suptitle('One cord, two observers', color=WHITE, fontsize=25, y=.96)

for i, ax in enumerate(axes):
    ax.set(xlim=(0, 10), ylim=(0, 8))
    ax.axis('off')
    ax.set_facecolor(BG)

    # Small helpers so each label and arrow is one readable line.
    def txt(x, y, s, c=WHITE, size=15):
        """Centred text label in data coordinates."""
        ax.text(x, y, s, color=c, fontsize=size, ha='center', va='center')

    def arrow(x, y, X, Y, c):
        """Straight arrow from (x, y) to (X, Y)."""
        ax.annotate('', (X, Y), (x, y),
                    arrowprops=dict(arrowstyle='-|>', color=c, lw=2.4, mutation_scale=16))

    # Panel title.
    txt(5, 7.6, ['Alice — comoving observer', 'Bob — lab observer'][i], size=22)

    # The cord segment (green bar) and the tension forces at its two ends.
    ax.add_patch(Rectangle((2.8, 5.55), 4.4, .32, facecolor='#388b78', edgecolor=GREEN, lw=1.5))
    arrow(2.8, 5.71, 1.1, 5.71, ORANGE)
    arrow(7.2, 5.71, 8.9, 5.71, ORANGE)
    txt(1.7, 6.1, r'$-\mathcal{T}$', ORANGE)
    txt(8.3, 6.1, r'$+\mathcal{T}$', ORANGE)

    if i:  # Bob: the cord moves to the right at v.
        arrow(4, 6.65, 6, 6.65, WHITE)
        txt(5, 6.98, r'$v$')
        # Energy flux carried by the stress, pointing against the motion (pv < 0).
        arrow(7.5, 4.95, 2.5, 4.95, BLUE)
        txt(5, 4.53, r'Stress energy flux: $pv<0$', BLUE, 18)
        # Work rates at the two ends: -𝒯v on the left, +𝒯v on the right.
        txt(1.8, 4.1, r'$-\mathcal{T}v$', BLUE, 16)
        txt(8.2, 4.1, r'$+\mathcal{T}v$', BLUE, 16)
    else:  # Alice: the cord is at rest, so no force does work.
        txt(5, 4.95, 'Neither force does work', MUTED, 18)
        txt(5, 4.35, r'$S=0,\quad g=0$', BLUE, 19)

    # Tensor label and bracket outline of the 2 x 2 matrix.
    txt(1.3, 2.55, r'$T_A=$' if not i else r'$T_B\simeq$', size=22)
    ax.plot([2.6, 2.35, 2.35, 2.6], [3.5, 3.5, 1.6, 1.6], color=WHITE, lw=1.5)
    ax.plot([8.5, 8.75, 8.75, 8.5], [3.5, 3.5, 1.6, 1.6], color=WHITE, lw=1.5)

    # For Bob, highlight the two off-diagonal entries (the boost terms).
    if i:
        for x, y in [(5.6, 2.62), (2.65, 1.73)]:
            ax.add_patch(Rectangle((x, y), 2.8, .72, color=BLUE, alpha=.12, lw=0))

    # Matrix entries, in the order T^{00}, T^{01}, T^{10}, T^{11}:
    # row 1 is (u, S/c), row 2 is (c g, p). Alice's cord has S = g = 0.
    txt(4, 3.0, r'$u$', size=23)
    txt(7, 3.0, r'$\beta(u+p)$' if i else '$0$', BLUE if i else MUTED, 22)
    txt(4, 2.1, r'$\beta(u+p)$' if i else '$0$', BLUE if i else MUTED, 22)
    txt(7, 2.1, r'$p$', GREEN, 23)

    # Definitions under each matrix.
    txt(5, .95, r'$p=-\mathcal{T}/A$' if not i else r'$\beta=v/c,\quad S\simeq v(u+p)$', MUTED, 18)

# Transformation arrow between the two panels, and captions for the figure.
fig.text(.5, .51, '→', color=MUTED, ha='center', va='center', fontsize=27)
fig.text(.5, .455, 'Lorentz\nboost', color=MUTED, ha='center', va='center', fontsize=14)
fig.text(.5, .035,
         'Same physical cord • first order in v/c • blue arrow shows only the stress contribution',
         color=MUTED, ha='center', fontsize=16)

fig.savefig(OUTPUT, dpi=240, facecolor=BG)
