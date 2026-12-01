"""
Figure 6 — Two perspectives on the same stress-energy tensor
Left panel: accelerating frame — radiation pressure + tension profiles
Right panel: moving inertial frame — momentum contributions
"""
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyArrowPatch

BG    = '#0d1117'
WHITE = '#e8e8e8'
GREY  = '#666677'
BLUE  = '#4a9eff'
GREEN = '#52c77a'
AMBER = '#f0a040'
DIM   = '#3a3a4a'

eps = 0.2
F_b = 156.25
F_t = 100.0
T_top = 125.0

xh = np.linspace(0, 1, 300)
N  = 1.0 - eps * xh
rad     = F_b * (N[-1]/N)**2
tension = F_b * (N[-1]/N)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 5.0))
fig.patch.set_facecolor(BG)

# -------------------------------------------------------------------------
# LEFT PANEL — Accelerating frame
# -------------------------------------------------------------------------
ax1.set_facecolor(BG)
ax1.grid(True, linestyle='--', alpha=0.25, color='#2a2a3a')
ax1.plot(xh, rad,     color=BLUE,  lw=2.2, label=r'Radiation  $\propto N^{-2}$')
ax1.plot(xh, tension, color=GREEN, lw=2.2, label=r'Tension  $\propto N^{-1}$')
ax1.fill_between(xh, tension, rad, where=(rad > tension),
                 color=AMBER, alpha=0.10)

# key value labels
ax1.plot(0, T_top, 'o', color=GREEN, ms=5, zorder=5)
ax1.text(-0.04, T_top, '125 N', color=GREEN, va='center', ha='right', fontsize=9)
ax1.plot(0, F_t, 'o', color=BLUE, ms=5, zorder=5)
ax1.text(-0.04, F_t, '100 N', color=BLUE, va='center', ha='right', fontsize=9)
ax1.annotate('', xy=(0.0, F_t), xytext=(0.0, T_top),
            arrowprops=dict(arrowstyle='<->', color=AMBER, lw=1.4))
ax1.text(0.04, (F_t+T_top)/2, '25 N net', color=AMBER, va='center', fontsize=9)
ax1.plot(1, F_b, 'o', color=WHITE, ms=5, zorder=5)
ax1.text(1.04, F_b, '156.25 N', color=WHITE, va='center', fontsize=9)

ax1.set_xlim(-0.22, 1.25)
ax1.set_ylim(88, 165)
ax1.set_xlabel('Position  (top → bottom)', color=WHITE, fontsize=10)
ax1.set_ylabel('Force  (N)', color=WHITE, fontsize=10)
ax1.set_title('Accelerating frame', color=WHITE, fontsize=11, pad=8)
ax1.tick_params(colors=GREY)
ax1.spines[:].set_color(GREY)
legend = ax1.legend(loc='upper left', framealpha=0.25,
                    facecolor='#1a1f28', edgecolor=GREY,
                    labelcolor=WHITE, fontsize=9)

# -------------------------------------------------------------------------
# RIGHT PANEL — Moving inertial frame
# -------------------------------------------------------------------------
ax2.set_facecolor(BG)
ax2.axis('off')
ax2.set_xlim(0, 10)
ax2.set_ylim(0, 6)
ax2.set_title('Moving inertial frame', color=WHITE, fontsize=11, pad=8)

# cavity outline (simple box)
cavity = patches.FancyBboxPatch((1.5, 1.2), 7.0, 3.6,
    boxstyle='round,pad=0.15', linewidth=1.2,
    edgecolor=GREY, facecolor='#111519')
ax2.add_patch(cavity)

# Radiation bar (+2Ev/c²)
rad_bar = patches.FancyBboxPatch((2.0, 3.6), 6.0, 0.8,
    boxstyle='round,pad=0.06', linewidth=0,
    facecolor=BLUE, alpha=0.75)
ax2.add_patch(rad_bar)
ax2.text(5.0, 4.0, r'+2$Ev/c^2$',
         color=WHITE, fontsize=11, fontweight='bold',
         ha='center', va='center')
ax2.text(1.3, 4.0, 'Radiation', color=BLUE, fontsize=9.5, ha='right', va='center')

# Stress bar (-Ev/c²)
str_bar = patches.FancyBboxPatch((2.0, 2.65), 6.0, 0.80,
    boxstyle='round,pad=0.06', linewidth=0,
    facecolor=GREEN, alpha=0.75)
ax2.add_patch(str_bar)
ax2.text(5.0, 3.05, r'$-Ev/c^2$',
         color=WHITE, fontsize=11, fontweight='bold',
         ha='center', va='center')
ax2.text(1.3, 3.05, 'Stress', color=GREEN, fontsize=9.5, ha='right', va='center')

# Separator line
ax2.plot([2.0, 8.0], [2.55, 2.55], color=GREY, lw=0.8, linestyle='--')

# Total bar
tot_bar = patches.FancyBboxPatch((2.0, 1.55), 6.0, 0.80,
    boxstyle='round,pad=0.06', linewidth=0,
    facecolor=AMBER, alpha=0.75)
ax2.add_patch(tot_bar)
ax2.text(5.0, 1.95, r'Total  $= Ev/c^2$',
         color='#111', fontsize=11, fontweight='bold',
         ha='center', va='center')
ax2.text(1.3, 1.95, 'Total', color=AMBER, fontsize=9.5, ha='right', va='center')

# equals sign area
ax2.text(5.0, 2.52, '+ (−) = ', color=GREY, fontsize=9,
         ha='center', va='center')

# velocity arrow at top
ax2.annotate('', xy=(8.5, 5.4), xytext=(6.5, 5.4),
             arrowprops=dict(arrowstyle='->', color=WHITE, lw=1.5))
ax2.text(7.5, 5.6, r'velocity $v$', color=WHITE, fontsize=9.5, ha='center')

plt.tight_layout(pad=1.5)
plt.savefig('/sessions/lucid-beautiful-allen/mnt/outputs/figure_06.png',
            dpi=180, bbox_inches='tight', facecolor=BG)
print("figure_06.png saved")
plt.close()
