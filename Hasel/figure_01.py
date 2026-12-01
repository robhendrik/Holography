"""Figure 1 — Hasenöhrl's two thought experiments"""
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches

BG = '#0d1117'; WHITE = '#e8e8e8'; GREY = '#666677'
BLUE = '#4a9eff'; AMBER = '#f0a040'; MIRROR = '#c0c8d8'; DBG = '#1a2030'

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.5))
fig.patch.set_facecolor(BG)

def setup_ax(ax, title):
    ax.set_facecolor(BG); ax.set_xlim(0,10); ax.set_ylim(0,6); ax.axis('off')
    ax.set_title(title, color=WHITE, fontsize=11, pad=6)

setup_ax(ax1, 'I.  Filling a moving cavity')
setup_ax(ax2, 'II.  Accelerating an already-filled cavity')

def cavity_box(ax, label_color=MIRROR):
    # walls
    ax.add_patch(patches.FancyBboxPatch((1.5,1.5),7.0,3.0,
        boxstyle='round,pad=0.08',linewidth=1.2,edgecolor=GREY,facecolor='#111519'))
    # endcaps
    ax.add_patch(patches.Rectangle((1.5,1.5),0.25,3.0,color=label_color,zorder=3))
    ax.add_patch(patches.Rectangle((8.25,1.5),0.25,3.0,color=label_color,zorder=3))

# ---- Left panel: filling --------------------------------------------------
cavity_box(ax1)
# velocity arrow
ax1.annotate('', xy=(9.5,5.3), xytext=(8.5,5.3),
    arrowprops=dict(arrowstyle='->',color=WHITE,lw=1.8))
ax1.text(9.0,5.55,'v',color=WHITE,fontsize=11,ha='center')

# photons going right (blue-shifted)
for y in [2.2,3.0,3.8,4.6]:
    ax1.annotate('', xy=(7.8,y), xytext=(2.1,y),
        arrowprops=dict(arrowstyle='-|>',color='#7ac8ff',lw=1.1,
                        mutation_scale=8))
# photons going left (red-shifted)
for y in [2.6,3.4,4.2]:
    ax1.annotate('', xy=(2.1,y), xytext=(7.8,y),
        arrowprops=dict(arrowstyle='-|>',color='#ff8080',lw=1.1,
                        mutation_scale=8))

# external forces
ax1.annotate('', xy=(0.6,3.0), xytext=(1.4,3.0),
    arrowprops=dict(arrowstyle='->',color=AMBER,lw=2.0))
ax1.text(0.3,3.0,'F₋',color=AMBER,fontsize=12,ha='center',va='center')
ax1.annotate('', xy=(9.4,3.0), xytext=(8.6,3.0),
    arrowprops=dict(arrowstyle='->',color=AMBER,lw=2.0))
ax1.text(9.7,3.0,'F₊',color=AMBER,fontsize=12,ha='center',va='center')

# labels
ax1.text(1.62,2.8,'A',color=BG,fontsize=10,fontweight='bold',va='center')
ax1.text(8.37,2.8,'B',color=BG,fontsize=10,fontweight='bold',va='center')
ax1.text(5.0,0.9,'Doppler: blue-shifted right, red-shifted left',
    color=GREY,fontsize=8.5,ha='center')

# ---- Right panel: accelerating -------------------------------------------
cavity_box(ax2, label_color='#b0b8c8')
ax2.annotate('', xy=(9.5,5.3), xytext=(8.5,5.3),
    arrowprops=dict(arrowstyle='->',color=AMBER,lw=2.0))
ax2.text(9.0,5.55,'a',color=AMBER,fontsize=11,ha='center')

# radiation bouncing
for y in [2.2,3.0,3.8,4.6]:
    ax2.annotate('', xy=(7.8,y), xytext=(2.1,y),
        arrowprops=dict(arrowstyle='-|>',color=BLUE,lw=1.1,mutation_scale=8))
for y in [2.6,3.4,4.2]:
    ax2.annotate('', xy=(2.1,y), xytext=(7.8,y),
        arrowprops=dict(arrowstyle='-|>',color=BLUE,lw=1.1,mutation_scale=8))

# independent force arrows on each end
ax2.annotate('', xy=(0.6,3.0), xytext=(1.4,3.0),
    arrowprops=dict(arrowstyle='->',color=AMBER,lw=2.0))
ax2.text(0.3,3.2,'F₋',color=AMBER,fontsize=11,ha='center')
ax2.annotate('', xy=(9.4,3.0), xytext=(8.6,3.0),
    arrowprops=dict(arrowstyle='->',color=AMBER,lw=2.0))
ax2.text(9.7,3.2,'F₊',color=AMBER,fontsize=11,ha='center')

ax2.text(5.0,0.9,'Forces on the two end caps are independent',
    color=GREY,fontsize=8.5,ha='center')

plt.tight_layout(pad=1.2)
plt.savefig('/sessions/lucid-beautiful-allen/mnt/outputs/figure_01.png',
            dpi=180,bbox_inches='tight',facecolor=BG)
print("figure_01.png saved")
plt.close()
