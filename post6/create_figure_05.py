"""Figure 5: hemisphere force balance, pressure vs rim tension. Output: figure_05.png."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle
from pathlib import Path
D = Path(__file__).resolve().parent
bg="#101c2a"; fg="#f5f4ed"; blue="#56b4e9"; gold="#e69f00"
plt.rcParams.update({"figure.facecolor":bg,"axes.facecolor":bg,"text.color":fg,"axes.labelcolor":fg,"font.size":13})

fig,ax=plt.subplots(figsize=(7,4.5)); ax.set(xlim=(-1.8,1.8),ylim=(-.9,1.5),aspect="equal"); ax.axis("off")
a=np.linspace(0,np.pi,200); ax.plot(np.cos(a),np.sin(a),color=fg,lw=3); ax.plot([-1,1],[0,0],color=fg,ls="--")
for x in [-.6,-.3,0,.3,.6]: ax.annotate("",(x,.65),(x,.04),arrowprops=dict(arrowstyle="-|>",color=blue,lw=2))
for x in [-1,1]: ax.annotate("",(x,-.65),(x,0),arrowprops=dict(arrowstyle="-|>",color=gold,lw=3))
ax.text(0,1.17,"Pressure resultant: pπR²",ha="center"); ax.text(0,-.77,"Rim tension resultant: 2πτR",ha="center")
ax.text(0,-.25,"τ = pR/2",ha="center")
fig.savefig(D/"figure_05.png",dpi=180,bbox_inches="tight",pad_inches=.25); plt.close(fig)
