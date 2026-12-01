"""
Figure 7 — Three-row comparison table (as a figure, for Medium compatibility)
Armchair Quantum Physicist: Why Isn't mc² = 4/3 E?
"""
import matplotlib.pyplot as plt
import matplotlib.patches as patches

BG    = '#0d1117'
WHITE = '#e8e8e8'
GREY  = '#888888'
BLUE  = '#4a9eff'
GREEN = '#52c77a'
AMBER = '#f0a040'
HEADER_BG = '#1a2030'
ROW_BG1   = '#141820'
ROW_BG2   = '#111519'

fig, ax = plt.subplots(figsize=(8.5, 3.0))
fig.patch.set_facecolor(BG)
ax.set_facecolor(BG)
ax.set_xlim(0, 10)
ax.set_ylim(0, 4)
ax.axis('off')

# Column widths and row heights
col_x = [0.25, 7.5]       # left edges of columns
col_w = [7.0,  2.3]       # column widths
row_y = [3.0, 2.1, 1.2, 0.3]  # top edges of rows (header + 3 data rows)
row_h = 0.8

headers = ['Experiment', 'Result  (units of Ea/c²)']
rows = [
    ('Independent forces,  inertial simultaneity',   '2'),
    ('Independent forces,  comoving simultaneity',   '1'),
    ('Mechanically connected mirrors,  common support', '1'),
]
result_colors = [AMBER, GREEN, GREEN]

# Draw header background
for ci, (cx, cw) in enumerate(zip(col_x, col_w)):
    rect = patches.FancyBboxPatch(
        (cx - 0.15, row_y[0] - 0.05), cw + 0.1, row_h + 0.1,
        boxstyle='round,pad=0.04', linewidth=0,
        facecolor=HEADER_BG, zorder=1)
    ax.add_patch(rect)

# Header text
ax.text(col_x[0] + col_w[0]/2, row_y[0] + row_h/2,
        headers[0], color=WHITE, fontsize=11.5, fontweight='bold',
        ha='center', va='center', zorder=2)
ax.text(col_x[1] + col_w[1]/2, row_y[0] + row_h/2,
        headers[1], color=WHITE, fontsize=11.5, fontweight='bold',
        ha='center', va='center', zorder=2)

# Data rows
for ri, (label, result) in enumerate(rows):
    ry = row_y[ri + 1]
    bg = ROW_BG1 if ri % 2 == 0 else ROW_BG2
    for ci, (cx, cw) in enumerate(zip(col_x, col_w)):
        rect = patches.FancyBboxPatch(
            (cx - 0.15, ry - 0.05), cw + 0.1, row_h + 0.05,
            boxstyle='round,pad=0.02', linewidth=0,
            facecolor=bg, zorder=1)
        ax.add_patch(rect)
    # label text
    ax.text(col_x[0] + 0.1, ry + row_h/2,
            label, color=WHITE, fontsize=10.5,
            ha='left', va='center', zorder=2)
    # result text — large, coloured
    ax.text(col_x[1] + col_w[1]/2, ry + row_h/2,
            result, color=result_colors[ri], fontsize=16, fontweight='bold',
            ha='center', va='center', zorder=2)

# Thin separator line under header
ax.plot([col_x[0]-0.15, col_x[1]+col_w[1]-0.05], [row_y[0]-0.05, row_y[0]-0.05],
        color=GREY, lw=0.6, zorder=3)

plt.tight_layout(pad=0.3)
plt.savefig('/sessions/lucid-beautiful-allen/mnt/outputs/figure_07.png',
            dpi=180, bbox_inches='tight', facecolor=BG)
print("figure_07.png saved")
plt.close()
