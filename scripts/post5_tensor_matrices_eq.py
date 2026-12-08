"""Post 5: stress-energy tensor matrices as grey equation-style PNGs.

Replaces the two comma-separated $$ blocks in Hasel/post5_article.md.
Notation follows post 5: u (energy density), S/c (energy flux), cg (momentum
density), p (pressure). Same panel/shadow style as post6_tensor_matrix_eq.py.
Caption and alt text intentionally omitted (author decision).
Outputs: Hasel/post5_tensor_general.png, post5_tensor_rest.png,
         post5_tensor_alice.png (T_A), post5_tensor_bob.png (T_B, first order in beta)
"""
import os, tempfile
import matplotlib
matplotlib.use("Agg")
matplotlib.rcParams["mathtext.fontset"] = "stix"
matplotlib.rcParams["font.family"] = "STIXGeneral"
import matplotlib.pyplot as plt
from PIL import Image, ImageFilter, ImageChops

PANEL = "#F3F3F1"; INK = "#111111"; DPI = 300
W_PX, H_PX = 1800, 720
FS = 20; CW, CH = 200, 150; XL = 780; LW = 3
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTDIR = os.path.join(HERE, "Hasel")

def make(cells, label, out_name, cw=CW, xl=XL):
    fig = plt.figure(figsize=(W_PX / DPI, H_PX / DPI), dpi=DPI, facecolor=PANEL)
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_axis_off()
    ax.set_xlim(0, W_PX); ax.set_ylim(0, H_PX)
    ax.text(xl - 150, H_PX / 2, label, ha="right", va="center", fontsize=FS, color=INK)
    y_top = H_PX / 2 + CH
    for r in range(2):
        for c in range(2):
            cx = xl + c * cw + cw / 2
            cy = y_top - r * CH - CH / 2
            ax.text(cx, cy, cells[r][c], ha="center", va="center", fontsize=FS, color=INK)
    bl, br = xl - 40, xl + 2 * cw + 40
    top, bot = y_top + 20, y_top - 2 * CH - 20
    arm = 26
    for xb, s in [(bl, 1), (br, -1)]:
        ax.plot([xb + s * arm, xb, xb, xb + s * arm], [bot, bot, top, top],
                color=INK, linewidth=LW, solid_capstyle="butt")
    tmp = os.path.join(tempfile.gettempdir(), "_tmp_p5.png")
    fig.savefig(tmp, dpi=DPI, facecolor=PANEL, pad_inches=0); plt.close(fig)
    panel = Image.open(tmp).convert("RGBA"); panel.putalpha(255)
    blur, ox, oy, opacity, margin = 8, 5, 5, 65, 20
    cs = (panel.width + margin + ox + blur * 2, panel.height + margin + oy + blur * 2)
    mask = Image.new("L", cs, 0); mask.paste(255, (ox, oy, ox + panel.width, oy + panel.height))
    mask = mask.filter(ImageFilter.GaussianBlur(blur))
    clip = Image.new("L", cs, 0)
    clip.paste(255, (panel.width, 0, cs[0], cs[1])); clip.paste(255, (0, panel.height, cs[0], cs[1]))
    mask = ImageChops.multiply(mask, clip).point(lambda p: round(p * opacity / 255))
    shadow = Image.new("RGBA", cs, (0, 0, 0, 0)); shadow.putalpha(mask)
    canvas = Image.new("RGBA", cs, (0, 0, 0, 0))
    canvas.alpha_composite(shadow); canvas.alpha_composite(panel, (0, 0))
    out = os.path.join(OUTDIR, out_name); canvas.save(out)
    if os.path.exists(tmp): os.remove(tmp)
    print("wrote", out)

make([[r"$u$", r"$\frac{S}{c}$"], [r"$cg$", r"$p$"]], r"$T^{\mu\nu}=$", "post5_tensor_general.png")
make([[r"$u$", r"$0$"], [r"$0$", r"$p$"]], r"$T^{\mu\nu}=$", "post5_tensor_rest.png")
make([[r"$u$", r"$0$"], [r"$0$", r"$p$"]], r"$T_A^{\mu\nu}=$", "post5_tensor_alice.png")
make([[r"$u$", r"$\beta(u+p)$"], [r"$\beta(u+p)$", r"$p$"]], r"$T_B^{\mu\nu}\simeq$", "post5_tensor_bob.png", cw=520, xl=640)
