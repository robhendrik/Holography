"""
Figure 4 — The suspension experiment.
Top fixture with two gauges, suspension line to bottom mirror.
"""
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches

BG    = '#0d1117'
WHITE = '#e8e8e8'
GREY  = '#666677'
BLUE  = '#4a9eff'
GREEN = '#52c77a'
AMBER = '#f0a040'
MIRROR_COLOR = '#c0c8d8'
DEVICE_BG    = '#1a2030'

fig, ax = plt.subplots(figsize=(8, 5.5))
fig.patch.set_facecolor(BG)
ax.set_facecolor(BG)
ax.set_xlim(0, 10)
ax.set_ylim(0, 7.5)
ax.axis('off')

# --- acceleration arrow ---------------------------------------------------
ax.annotate('', xy=(9.5, 7.1), xytext=(8.7, 7.1),
            arrowprops=dict(arrowstyle='->', color=AMBER, lw=2.0))
ax.text(9.1, 7.35, r'$a$', color=AMBER, fontsize=12, ha='center')

# --- fixture (top support bar) -------------------------------------------
fix_y = 6.3
fix = patches.FancyBboxPatch((2.0, fix_y), 6.0, 0.35,
    boxstyle='round,pad=0.06', linewidth=1.2,
    edgecolor=GREY, facecolor='#2a2f3a', zorder=3)
ax.add_patch(fix)
ax.text(5.0, fix_y + 0.17, 'fixture', color=GREY, fontsize=9,
        ha='center', va='center', zorder=4)

# Ceiling hatch above fixture
for xi in np.arange(2.2, 7.8, 0.3):
    ax.plot([xi, xi - 0.2], [fix_y + 0.35, fix_y + 0.65],
            color=GREY, lw=1.0, alpha=0.6)
ax.plot([2.0, 8.0], [fix_y + 0.65, fix_y + 0.65], color=GREY, lw=0.8, alpha=0.5)

# --- top mirror -----------------------------------------------------------
tm_y = 4.6
tm = patches.FancyBboxPatch((2.0, tm_y), 6.0, 0.22,
    boxstyle='round,pad=0.03', linewidth=0,
    facecolor=MIRROR_COLOR, zorder=3)
ax.add_patch(tm)
ax.text(5.0, tm_y + 0.11, 'top mirror', color=BG, fontsize=9,
        ha='center', va='center', fontweight='bold', zorder=4)

# --- bottom mirror --------------------------------------------------------
bm_y = 1.5
bm = patches.FancyBboxPatch((2.0, bm_y), 6.0, 0.22,
    boxstyle='round,pad=0.03', linewidth=0,
    facecolor=MIRROR_COLOR, zorder=3)
ax.add_patch(bm)
ax.text(5.0, bm_y + 0.11, 'bottom mirror', color=BG, fontsize=9,
        ha='center', va='center', fontweight='bold', zorder=4)

# --- radiation waves ------------------------------------------------------
def draw_wave(ax, x, y_start, y_end, color, freq=2.5, amp=0.09):
    y = np.linspace(y_start, y_end, 300)
    x_wave = x + amp * np.sin(2 * np.pi * freq * np.linspace(0, 1, 300))
    ax.plot(x_wave, y, color=color, lw=1.3, alpha=0.8, zorder=2)
    ax.annotate('', xy=(x_wave[-1], y[-1]),
                xytext=(x_wave[-3], y[-3]),
                arrowprops=dict(arrowstyle='->', color=color, lw=1.3))

for xpos, direction in [(3.5, 'up'), (5.0, 'down'), (6.5, 'up')]:
    if direction == 'up':
        draw_wave(ax, xpos, bm_y + 0.22, tm_y, BLUE)
    else:
        draw_wave(ax, xpos, tm_y, bm_y + 0.22, BLUE)

# --- radiation force arrows on mirrors -----------------------------------
# Top mirror: radiation pushes UP on bottom surface of top mirror
ax.annotate('', xy=(3.0, tm_y - 0.55), xytext=(3.0, tm_y - 0.05),
            arrowprops=dict(arrowstyle='<-', color=AMBER, lw=2.0))
ax.text(3.0, tm_y - 0.75, r'$F_t$', color=AMBER, fontsize=11, ha='center')

# Bottom mirror: radiation pushes DOWN on top surface of bottom mirror
ax.annotate('', xy=(7.0, bm_y + 0.75), xytext=(7.0, bm_y + 0.25),
            arrowprops=dict(arrowstyle='<-', color=AMBER, lw=2.0))
ax.text(7.0, bm_y + 0.9, r'$F_b$', color=AMBER, fontsize=11, ha='center')

# --- suspension line -------------------------------------------------------
# Runs from fixture (centre-left) down to bottom mirror (centre-left)
susp_x = 2.9
ax.plot([susp_x, susp_x], [fix_y, bm_y + 0.22], color=GREEN, lw=2.2, zorder=3,
        solid_capstyle='round')
ax.text(susp_x - 0.25, (fix_y + bm_y)/2 + 0.3, 'suspension\nline',
        color=GREEN, fontsize=8.5, ha='right', va='center')

# --- segment bracket on suspension line ----------------------------------
seg_y_mid = (fix_y + bm_y) / 2
seg_h = 0.4
ax.annotate('', xy=(susp_x + 0.45, seg_y_mid - seg_h/2),
            xytext=(susp_x + 0.45, seg_y_mid + seg_h/2),
            arrowprops=dict(arrowstyle='<->', color=GREY, lw=0.9))
ax.plot([susp_x, susp_x + 0.42], [seg_y_mid + seg_h/2, seg_y_mid + seg_h/2],
        color=GREY, lw=0.7, linestyle=':')
ax.plot([susp_x, susp_x + 0.42], [seg_y_mid - seg_h/2, seg_y_mid - seg_h/2],
        color=GREY, lw=0.7, linestyle=':')
ax.text(susp_x + 0.55, seg_y_mid, 'segment', color=GREY, fontsize=7.5,
        ha='left', va='center')

# --- two gauges at the fixture --------------------------------------------
def draw_gauge_small(ax, cx, cy, label, sublabel, color):
    circ = patches.Circle((cx, cy), 0.35, linewidth=1.5,
                           edgecolor=color, facecolor=DEVICE_BG, zorder=5)
    ax.add_patch(circ)
    ax.text(cx, cy + 0.07, label, color=color, fontsize=9.5,
            ha='center', va='center', fontweight='bold', zorder=6)
    ax.text(cx, cy - 0.16, sublabel, color=GREY, fontsize=7,
            ha='center', va='center', zorder=6)

# Gauge 1: direct top-mirror force
draw_gauge_small(ax, 4.3, fix_y + 0.17, '?', 'direct', GREEN)
ax.text(4.3, fix_y + 0.75, 'direct\ngauge', color=GREEN, fontsize=8,
        ha='center', va='bottom')

# Gauge 2: suspension line tension
draw_gauge_small(ax, 5.8, fix_y + 0.17, '?', 'tension', AMBER)
ax.text(5.8, fix_y + 0.75, 'tension\ngauge', color=AMBER, fontsize=8,
        ha='center', va='bottom')

# dashed line from suspension line up to tension gauge
ax.plot([susp_x, 5.45], [fix_y + 0.17, fix_y + 0.17],
        color=GREY, lw=0.6, linestyle=':', zorder=2)

# Same clock label
ax.text(5.05, fix_y - 0.35, 'same location, same clock',
        color=GREY, fontsize=8.5, ha='center', style='italic')

plt.tight_layout(pad=0.5)
plt.savefig('/sessions/lucid-beautiful-allen/mnt/outputs/figure_04.png',
            dpi=180, bbox_inches='tight', facecolor=BG)
print("figure_04.png saved")
plt.close()
