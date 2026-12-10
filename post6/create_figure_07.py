"""Figure 7: active mass accounting, wall energy excluded. Output: figure_07.png."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle
from pathlib import Path
D = Path(__file__).resolve().parent
bg="#101c2a"; fg="#f5f4ed"; blue="#56b4e9"; gold="#e69f00"
plt.rcParams.update({"figure.facecolor":bg,"axes.facecolor":bg,"text.color":fg,"axes.labelcolor":fg,"font.size":13})

fig,ax=plt.subplots(figsize=(8,4))
bars=ax.bar([0,1,2],[2,-1,1],color=[blue,gold,"#aab8c6"],edgecolor=fg,hatch=["//","..",""])
ax.axhline(0,color=fg,lw=1)
ax.set_xticks([0,1,2],["Radiation energy\nand pressure","Wall tension","Combined\ncontribution"])
ax.set_ylabel("Active mass in units of E/c²"); ax.tick_params(colors=fg)
ax.spines[["top","right"]].set_visible(False); ax.spines[["left","bottom"]].set_color(fg)
ax.set_ylim(-1.4,2.5); ax.bar_label(bars,labels=["+2","−1","+1"],color=fg,padding=4)
ax.set_title("Wall energy excluded")
fig.savefig(D/"figure_07.png",dpi=180,bbox_inches="tight",pad_inches=.25); plt.close(fig)
