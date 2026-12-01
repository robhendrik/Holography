"""
Figure 5 — Radiation pressure and suspension tension profiles
Armchair Quantum Physicist: Why Isn't mc² = 4/3 E?
Dark background, AQP visual style.
Blue: radiation pressure ∝ N(x)^{-2}
Green: suspension tension ∝ N(x)^{-1}
Both normalised to the bottom value F_b = 156.25 N
ε = 0.2, N(x) = 1 - ε·(x/h)
x/h ∈ [0, 1], with 0 = top, 1 = bottom
"""
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

# --- parameters ----------------------------------------------------------
eps  = 0.2         # ε = ah/c²
F_b  = 156.25      # bottom radiation force (N)
F_t  = 100.0       # top radiation force = F_b * (1-ε)^2  (N)
T_top = 125.0      # tension at top gauge = N(h)*F_b  (N)

# position axis: x/h from 0 (top) to 1 (bottom)
xh = np.linspace(0, 1, 500)
N  = 1.0 - eps * xh          # N(x) = 1 - ε·(x/h)

# profiles, normalised so that at x/h=1 (bottom) both = F_b
rad     = F_b * (N[-1]/N)**2   # ∝ N^{-2}, = F_b at bottom
tension = F_b * (N[-1]/N)      # ∝ N^{-1}, = F_b at bottom

# --- style ---------------------------------------------------------------
BG    = '#0d1117'
BLUE  = '#4a9eff'
GREEN = '#52c77a'
WHITE = '#e8e8e8'
GREY  = '#888888'
AMBER = '#f0a040'

plt.rcParams.update({
    'font.family': 'DejaVu Sans',
    'font.size': 11,
    'axes.facecolor': BG,
    'figure.facecolor': BG,
    'axes.edgecolor': GREY,
    'axes.labelcolor': WHITE,
    'xtick.color': GREY,
    'ytick.color': GREY,
    'grid.color': '#2a2a3a',
    'grid.linewidth': 0.5,
})

fig, ax = plt.subplots(figsize=(8, 5.2))
fig.patch.set_facecolor(BG)

# grid
ax.grid(True, which='both', linestyle='--', alpha=0.35)

# curves
ax.plot(xh, rad,     color=BLUE,  lw=2.5, label=r'Radiation pressure  $\propto N(x)^{-2}$')
ax.plot(xh, tension, color=GREEN, lw=2.5, label=r'Suspension tension  $\propto N(x)^{-1}$')

# fill gap between curves
ax.fill_between(xh, tension, rad, where=(rad > tension),
                color=AMBER, alpha=0.12)

# --- key value annotations -----------------------------------------------
# bottom (x=1): both at 156.25 N
ax.annotate('', xy=(1.0, F_b), xytext=(1.065, F_b),
            arrowprops=dict(arrowstyle='->', color=WHITE, lw=1.2))
ax.text(1.07, F_b, f'{F_b:.2f} N', color=WHITE, va='center', fontsize=10)

# suspension gauge at top (x=0): 125 N
ax.plot(0, T_top, 'o', color=GREEN, ms=6, zorder=5)
ax.annotate('', xy=(0, T_top), xytext=(-0.065, T_top),
            arrowprops=dict(arrowstyle='->', color=GREEN, lw=1.2))
ax.text(-0.07, T_top, f'{T_top:.0f} N', color=GREEN, va='center', ha='right', fontsize=10)

# direct mirror force at top (x=0): 100 N
ax.plot(0, F_t, 'o', color=BLUE, ms=6, zorder=5)
ax.annotate('', xy=(0, F_t), xytext=(-0.065, F_t),
            arrowprops=dict(arrowstyle='->', color=BLUE, lw=1.2))
ax.text(-0.07, F_t, f'{F_t:.0f} N', color=BLUE, va='center', ha='right', fontsize=10)

# net gap arrow at x=0
mid_gap = (F_t + T_top) / 2
ax.annotate('', xy=(0.0, F_t),   xytext=(0.0, T_top),
            arrowprops=dict(arrowstyle='<->', color=AMBER, lw=1.5))
ax.text(0.025, mid_gap, '25 N\nnet', color=AMBER, va='center', fontsize=9.5)

# --- axes labels / limits ------------------------------------------------
ax.set_xlabel('Position in cavity  (top at left → bottom at right)', color=WHITE, fontsize=11)
ax.set_ylabel('Force  (N)', color=WHITE, fontsize=11)
ax.set_xlim(-0.18, 1.14)
ax.set_ylim(88, 165)
ax.set_xticks([0, 0.25, 0.5, 0.75, 1.0])
ax.set_xticklabels(['0\n(top)', '0.25', '0.5', '0.75', '1.0\n(bottom)'])

# top / bottom region labels
ax.text(0.03, 162, r'$x/h = 0$ (top)', color=GREY, fontsize=9, va='top')
ax.text(0.97, 162, r'$x/h = 1$ (bottom)', color=GREY, fontsize=9, va='top', ha='right')

# --- legend --------------------------------------------------------------
legend = ax.legend(loc='upper left', framealpha=0.25,
                   facecolor='#1a1f28', edgecolor=GREY,
                   labelcolor=WHITE, fontsize=10)

# --- tick formatting for x-axis (clean) ----------------------------------
ax.tick_params(axis='both', which='major', length=4)

plt.tight_layout(pad=1.4)
plt.savefig('/sessions/lucid-beautiful-allen/mnt/outputs/figure_05.png',
            dpi=180, bbox_inches='tight', facecolor=BG)
print("figure_05.png saved")
plt.close()
