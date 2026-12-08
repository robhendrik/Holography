"""Post 6: 1+1 stress-energy tensor as a grey equation-style matrix image.

Style matches the equation renderer (light grey panel #F3F3F1, soft shadow),
so it reads as a formula, not as a figure.
NOTE: caption and alt text intentionally omitted by author decision. The
publishing contract requires them for every image; confirm with the importer.

Output: post6/post6_tensor_matrix_eq.png (transparent RGBA, 1800 px wide)
"""
import os
import matplotlib
matplotlib.use("Agg")
matplotlib.rcParams["mathtext.fontset"] = "stix"
matplotlib.rcParams["font.family"] = "STIXGeneral"
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from PIL import Image, ImageFilter, ImageChops

PANEL = "#F3F3F1"
DPI = 300
W_PX, H_PX = 1800, 720
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(HERE, "post6", "post6_tensor_matrix_eq.png")

fig = plt.figure(figsize=(W_PX / DPI, H_PX / DPI), dpi=DPI, facecolor=PANEL)
ax = fig.add_axes([0, 0, 1, 1])
ax.set_axis_off()
ax.set_xlim(0, W_PX)
ax.set_ylim(0, H_PX)
ax.set_facecolor(PANEL)

INK = "#111111"
fs = 30
cell_w, cell_h = 340, 230
x_left = 780
y_top = H_PX / 2 + cell_h
cells = [
    [r"$\varepsilon$", r"$T^{01}$"],
    [r"$T^{10}$", r"$p$"],
]
ax.text(x_left - 150, H_PX / 2, r"$T^{\mu\nu}=$", ha="right", va="center",
        fontsize=fs, color=INK)
for r in range(2):
    for c in range(2):
        cx = x_left + c * cell_w + cell_w / 2
        cy = y_top - r * cell_h - cell_h / 2
        ax.text(cx, cy, cells[r][c], ha="center", va="center", fontsize=fs, color=INK)

# Brackets
bl = x_left - 40
br = x_left + 2 * cell_w + 40
top = y_top + 20
bot = y_top - 2 * cell_h - 20
arm = 26
for xb, sgn in [(bl, 1), (br, -1)]:
    ax.plot([xb + sgn * arm, xb, xb, xb + sgn * arm], [bot, bot, top, top],
            color=INK, linewidth=4, solid_capstyle="butt")

import tempfile; tmp = os.path.join(tempfile.gettempdir(), "_tmp_eq_panel.png")
fig.savefig(tmp, dpi=DPI, facecolor=PANEL, pad_inches=0)
plt.close(fig)

# Soft shadow below/right, same as the equation renderer
panel = Image.open(tmp).convert("RGBA")
panel.putalpha(255)
blur, ox, oy, opacity, margin = 8, 5, 5, 65, 20
cs = (panel.width + margin + ox + blur * 2, panel.height + margin + oy + blur * 2)
mask = Image.new("L", cs, 0)
mask.paste(255, (ox, oy, ox + panel.width, oy + panel.height))
mask = mask.filter(ImageFilter.GaussianBlur(blur))
clip = Image.new("L", cs, 0)
clip.paste(255, (panel.width, 0, cs[0], cs[1]))
clip.paste(255, (0, panel.height, cs[0], cs[1]))
mask = ImageChops.multiply(mask, clip).point(lambda p: round(p * opacity / 255))
shadow = Image.new("RGBA", cs, (0, 0, 0, 0))
shadow.putalpha(mask)
canvas = Image.new("RGBA", cs, (0, 0, 0, 0))
canvas.alpha_composite(shadow)
canvas.alpha_composite(panel, (0, 0))
canvas.save(OUT)
os.remove(tmp) if os.path.exists(tmp) else None
print("wrote", OUT, canvas.size)
