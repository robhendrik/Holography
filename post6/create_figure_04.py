"""Figure 4: matter-to-radiation conversion at equal contents energy. Output: figure_04.png."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle
from pathlib import Path
D = Path(__file__).resolve().parent
bg="#101c2a"; fg="#f5f4ed"; blue="#56b4e9"; gold="#e69f00"
plt.rcParams.update({"figure.facecolor":bg,"axes.facecolor":bg,"text.color":fg,"axes.labelcolor":fg,"font.size":13})

fig,ax=plt.subplots(figsize=(9,4)); ax.set(xlim=(-4,4),ylim=(-1.9,1.7),aspect="equal"); ax.axis("off")
for x in [-2.4,2.4]: ax.add_patch(Circle((x,0),1,fill=False,ec=fg,lw=2.5))
for a in np.linspace(0,2*np.pi,7,endpoint=False): ax.plot(-2.4+.62*np.cos(a),.62*np.sin(a),"o",color=blue,ms=8)
for y in [-.5,0,.5]:
    x=np.linspace(-.65,.65,120); ax.plot(2.4+x,y+.1*np.sin(20*x),color=gold,lw=2)
ax.annotate("Conversion",(1.1,0),(-1.1,0),ha="center",va="bottom",arrowprops=dict(arrowstyle="->",color=fg,lw=2))
ax.text(-2.4,-1.3,"Matter: E/c²",ha="center"); ax.text(2.4,-1.3,"Radiation: 2E/c²",ha="center")
ax.text(0,1.4,"Same contents energy — twice the apparent contribution?",ha="center")
ax.text(0,-1.75,"Contents only • container excluded",ha="center",fontsize=11)
fig.savefig(D/"figure_04.png",dpi=180,bbox_inches="tight",pad_inches=.25); plt.close(fig)
