"""Figure 3 — Two definitions of simultaneity (no scipy)"""
import numpy as np
import matplotlib.pyplot as plt

BG = '#0d1117'; WHITE = '#e8e8e8'; GREY = '#666677'
BLUE = '#4a9eff'; GREEN = '#52c77a'; AMBER = '#f0a040'

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 5))
fig.patch.set_facecolor(BG)

def setup_spacetime(ax, title):
    ax.set_facecolor(BG)
    ax.set_xlim(-0.3, 4.5); ax.set_ylim(-0.1, 5.0)
    for sp in ax.spines.values(): sp.set_color(GREY)
    ax.tick_params(colors=GREY, labelsize=8)
    ax.set_xticks([]); ax.set_yticks([])
    ax.set_title(title, color=WHITE, fontsize=10.5, pad=6)
    ax.annotate('', xy=(4.4,0), xytext=(-0.1,0),
        arrowprops=dict(arrowstyle='->', color=GREY, lw=1.0))
    ax.annotate('', xy=(0,4.9), xytext=(0,-0.05),
        arrowprops=dict(arrowstyle='->', color=GREY, lw=1.0))
    ax.text(4.35, -0.25, 'x', color=GREY, fontsize=9)
    ax.text(0.08, 4.75, 'ct', color=GREY, fontsize=9)

setup_spacetime(ax1, 'Inertial simultaneity')
setup_spacetime(ax2, 'Comoving simultaneity')

# Rindler worldlines: x(t) = sqrt(1/a² + t²) - 1/a + x0
# Top mirror: a=0.9, x0=1.6  (wider radius, sits higher)
# Bottom mirror: a=1.5, x0=0.6 (smaller radius, lower potential)
t_vals = np.linspace(0.0, 4.5, 500)

def x_wl(t, a, x0):
    return np.sqrt(1/a**2 + t**2) - 1/a + x0

a_top, x0_top = 0.9, 1.6
a_bot, x0_bot = 1.5, 0.6

xt = x_wl(t_vals, a_top, x0_top)
xb = x_wl(t_vals, a_bot, x0_bot)

for ax in [ax1, ax2]:
    ax.plot(xt, t_vals, color=GREEN, lw=2.2, label='top mirror (N=1)', zorder=3)
    ax.plot(xb, t_vals, color=BLUE,  lw=2.2, label='bottom mirror (N<1)', zorder=3)
    ax.legend(loc='upper left', framealpha=0.25, facecolor='#1a1f28',
              edgecolor=GREY, labelcolor=WHITE, fontsize=8)

# LEFT: horizontal inertial simultaneity surfaces
for t_sim in [1.5, 2.5, 3.5]:
    ax1.axhline(t_sim, color=AMBER, lw=0.9, linestyle='--', alpha=0.7, zorder=2)
    for a_v, x0_v, color in [(a_top, x0_top, GREEN), (a_bot, x0_bot, BLUE)]:
        xi = x_wl(t_sim, a_v, x0_v)
        ax1.plot(xi, t_sim, 'o', color=color, ms=5, zorder=4)

# bracket: show unequal proper time intervals between t=1.5 and t=2.5
def proper_time_interval(t1, t2, a):
    # integrate sqrt(1 - v²/c²) dt where v=dx/dt=at/sqrt(1+a²t²)
    t_int = np.linspace(t1, t2, 200)
    gamma_inv = 1.0 / np.sqrt(1 + a**2 * t_int**2 / 1.0)  # c=1
    return np.trapz(gamma_inv, t_int)

dtau_top = proper_time_interval(1.5, 2.5, a_top)
dtau_bot = proper_time_interval(1.5, 2.5, a_bot)
# show brackets
for t1, t2 in [(1.5, 2.5)]:
    x1_t = x_wl(t1, a_top, x0_top); x2_t = x_wl(t2, a_top, x0_top)
    x1_b = x_wl(t1, a_bot, x0_bot); x2_b = x_wl(t2, a_bot, x0_bot)
    ax1.annotate('', xy=(x2_t+0.28, t2), xytext=(x1_t+0.28, t1),
        arrowprops=dict(arrowstyle='<->', color=GREEN, lw=1.2))
    ax1.text(x2_t+0.5, (t1+t2)/2, f'Δτ = {dtau_top:.2f}', color=GREEN, fontsize=7.5, va='center')
    ax1.annotate('', xy=(x2_b-0.3, t2), xytext=(x1_b-0.3, t1),
        arrowprops=dict(arrowstyle='<->', color=BLUE, lw=1.2))
    ax1.text(x1_b-1.0, (t1+t2)/2, f'Δτ = {dtau_bot:.2f}', color=BLUE, fontsize=7.5, va='center')

ax1.text(2.1, 0.22, '(inertial surfaces cut worldlines unequally)', color=GREY, fontsize=8, ha='center')

# RIGHT: comoving Rindler simultaneity surfaces (radial lines through origin)
# In Rindler coords, comoving surfaces satisfy t/x = const (lines through origin in (x,t) plane)
for slope in [0.6, 1.0, 1.7]:
    # line: t = slope * x, from x=0.1 to x=4.4
    x_line = np.linspace(0.3, 4.3, 100)
    y_line = slope * x_line
    mask = (y_line > 0) & (y_line < 4.9)
    ax2.plot(x_line[mask], y_line[mask], color=AMBER, lw=0.9, linestyle='--', alpha=0.7, zorder=2)
    # intersection with worldlines: t = slope * (sqrt(1/a²+t²) - 1/a + x0)
    # → t = slope*(sqrt(1/a²+t²) - 1/a + x0)
    # solve by scanning
    for a_v, x0_v, color in [(a_top, x0_top, GREEN), (a_bot, x0_bot, BLUE)]:
        t_scan = np.linspace(0.05, 4.4, 2000)
        f = t_scan - slope * x_wl(t_scan, a_v, x0_v)
        sign_changes = np.where(np.diff(np.sign(f)))[0]
        if len(sign_changes) > 0:
            i = sign_changes[0]
            t_int = t_scan[i] - f[i]*(t_scan[i+1]-t_scan[i])/(f[i+1]-f[i])
            x_int = x_wl(t_int, a_v, x0_v)
            if 0.2 < x_int < 4.3:
                ax2.plot(x_int, t_int, 'o', color=color, ms=5, zorder=4)

ax2.text(2.1, 0.22, '(comoving surfaces cut worldlines equally)', color=GREY, fontsize=8, ha='center')
ax2.text(3.8, 1.5, 'equal\nΔτ', color=GREY, fontsize=8, ha='center', style='italic')

plt.tight_layout(pad=1.3)
plt.savefig('/sessions/lucid-beautiful-allen/mnt/outputs/figure_03.png',
            dpi=180, bbox_inches='tight', facecolor=BG)
print("figure_03.png saved")
plt.close()
