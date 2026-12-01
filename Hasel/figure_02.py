"""
Figure 2 — Two independently actuated mirrors with local gauges and clocks
Schematic in AQP dark style.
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

fig, ax = plt.subplots(figsize=(8, 5))
fig.patch.set_facecolor(BG)
ax.set_facecolor(BG)
ax.set_xlim(0, 10)
ax.set_ylim(0, 7)
ax.axis('off')

# --- acceleration arrow ---------------------------------------------------
ax.annotate('', xy=(9.6, 6.6), xytext=(8.8, 6.6),
            arrowprops=dict(arrowstyle='->', color=AMBER, lw=2.0))
ax.text(9.2, 6.9, 'acceleration  $a$', color=AMBER, fontsize=9.5, ha='center')

# --- cavity walls (top and bottom, open sides) ----------------------------
# Top mirror at y=5.5
tm_y = 5.5
# Bottom mirror at y=1.5
bm_y = 1.5

mirror_x0 = 2.2
mirror_x1 = 7.8
mirror_h  = 0.22

# Top mirror plate
tm = patches.FancyBboxPatch((mirror_x0, tm_y), mirror_x1 - mirror_x0, mirror_h,
    boxstyle='round,pad=0.03', linewidth=0,
    facecolor=MIRROR_COLOR, zorder=3)
ax.add_patch(tm)
ax.text(5.0, tm_y + mirror_h/2 + 0.02, 'top mirror',
        color=BG, fontsize=9, ha='center', va='center', fontweight='bold', zorder=4)

# Bottom mirror plate
bm = patches.FancyBboxPatch((mirror_x0, bm_y), mirror_x1 - mirror_x0, mirror_h,
    boxstyle='round,pad=0.03', linewidth=0,
    facecolor=MIRROR_COLOR, zorder=3)
ax.add_patch(bm)
ax.text(5.0, bm_y + mirror_h/2 + 0.02, 'bottom mirror',
        color=BG, fontsize=9, ha='center', va='center', fontweight='bold', zorder=4)

# --- radiation: sinusoidal arrows between mirrors --------------------------
def draw_wave_arrow(ax, x, y_start, y_end, color, freq=2.5, amp=0.12):
    y = np.linspace(y_start, y_end, 300)
    t = np.linspace(0, 1, 300)
    x_wave = x + amp * np.sin(2 * np.pi * freq * t)
    ax.plot(x_wave, y, color=color, lw=1.4, alpha=0.85, zorder=2)
    # arrowhead at end
    ax.annotate('', xy=(x_wave[-1], y[-1] - 0.0),
                xytext=(x_wave[-3], y[-3]),
                arrowprops=dict(arrowstyle='->', color=color, lw=1.4))

for xpos in [3.5, 5.0, 6.5]:
    if xpos == 5.0:  # downward
        draw_wave_arrow(ax, xpos, tm_y, bm_y + mirror_h + 0.01, BLUE)
    else:            # upward
        draw_wave_arrow(ax, xpos, bm_y + mirror_h, tm_y - 0.01, BLUE)

# --- actuators (small arrows on right side) --------------------------------
# Top mirror actuator
ax.annotate('', xy=(mirror_x1 + 1.2, tm_y + mirror_h/2),
            xytext=(mirror_x1 + 0.1, tm_y + mirror_h/2),
            arrowprops=dict(arrowstyle='->', color=AMBER, lw=2.0))
ax.text(mirror_x1 + 0.65, tm_y + mirror_h/2 - 0.3, 'actuator',
        color=GREY, fontsize=8, ha='center')

# Bottom mirror actuator
ax.annotate('', xy=(mirror_x1 + 1.2, bm_y + mirror_h/2),
            xytext=(mirror_x1 + 0.1, bm_y + mirror_h/2),
            arrowprops=dict(arrowstyle='->', color=AMBER, lw=2.0))
ax.text(mirror_x1 + 0.65, bm_y + mirror_h/2 - 0.3, 'actuator',
        color=GREY, fontsize=8, ha='center')

# --- gauges and clocks (left side) ----------------------------------------
def draw_gauge(ax, cx, cy, reading, unit, color, label_color=WHITE):
    circ = patches.Circle((cx, cy), 0.42, linewidth=1.5,
                           edgecolor=color, facecolor=DEVICE_BG, zorder=5)
    ax.add_patch(circ)
    ax.text(cx, cy + 0.08, reading, color=color, fontsize=11,
            ha='center', va='center', fontweight='bold', zorder=6)
    ax.text(cx, cy - 0.22, unit, color=GREY, fontsize=7.5,
            ha='center', va='center', zorder=6)

# Top gauge (100 N)
draw_gauge(ax, mirror_x0 - 1.1, tm_y + mirror_h/2 + 0.1, '100', 'N', GREEN)
ax.text(mirror_x0 - 1.1, tm_y + mirror_h/2 + 0.72, 'gauge', color=GREY,
        fontsize=8, ha='center')

# Bottom gauge (156.25 N)
draw_gauge(ax, mirror_x0 - 1.1, bm_y + mirror_h/2 + 0.1, '156', 'N', AMBER)
ax.text(mirror_x0 - 1.1, bm_y + mirror_h/2 + 0.72, 'gauge', color=GREY,
        fontsize=8, ha='center')

# Small clock icons (simple circle with hands)
def draw_clock(ax, cx, cy, color):
    circ = patches.Circle((cx, cy), 0.25, linewidth=1.2,
                           edgecolor=color, facecolor=DEVICE_BG, zorder=5)
    ax.add_patch(circ)
    # hour hand
    ax.plot([cx, cx + 0.12], [cy, cy + 0.1], color=color, lw=1.3, zorder=6)
    ax.plot([cx, cx - 0.03], [cy, cy + 0.14], color=color, lw=1.3, zorder=6)
    ax.text(cx, cy - 0.42, 'clock', color=GREY, fontsize=7.5, ha='center', zorder=6)

draw_clock(ax, mirror_x0 - 1.1, tm_y + mirror_h/2 - 0.72, GREEN)
draw_clock(ax, mirror_x0 - 1.1, bm_y + mirror_h/2 - 0.72, AMBER)

# Dashed lines connecting gauges/clocks to mirrors
ax.plot([mirror_x0 - 0.65, mirror_x0], [tm_y + mirror_h/2, tm_y + mirror_h/2],
        color=GREY, lw=0.7, linestyle=':', zorder=2)
ax.plot([mirror_x0 - 0.65, mirror_x0], [bm_y + mirror_h/2, bm_y + mirror_h/2],
        color=GREY, lw=0.7, linestyle=':', zorder=2)

# --- dimension annotation h -----------------------------------------------
ax.annotate('', xy=(1.0, bm_y + mirror_h), xytext=(1.0, tm_y),
            arrowprops=dict(arrowstyle='<->', color=GREY, lw=1.0))
ax.text(0.75, (bm_y + tm_y)/2, '$h$', color=GREY, fontsize=12, ha='center', va='center')

# --- reading labels (right side) ------------------------------------------
ax.text(9.4, tm_y + mirror_h/2, '100 N', color=GREEN, fontsize=11,
        ha='left', va='center', fontweight='bold')
ax.text(9.4, bm_y + mirror_h/2, '156.25 N', color=AMBER, fontsize=11,
        ha='left', va='center', fontweight='bold')

ax.text(9.5, tm_y + mirror_h/2 + 0.45, r'$\varepsilon = 0.2$', color=GREY,
        fontsize=9.5, ha='center')

plt.tight_layout(pad=0.3)
plt.savefig('/sessions/lucid-beautiful-allen/mnt/outputs/figure_02.png',
            dpi=180, bbox_inches='tight', facecolor=BG)
print("figure_02.png saved")
plt.close()
