"""Figure 1: the three roles of mass. Output: figure_01.png (same folder)."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle
from pathlib import Path
D = Path(__file__).resolve().parent
bg="#101c2a"; fg="#f5f4ed"; blue="#56b4e9"; gold="#e69f00"
plt.rcParams.update({"figure.facecolor":bg,"axes.facecolor":bg,"text.color":fg,"axes.labelcolor":fg,"font.size":13})

fig,axs=plt.subplots(1,3,figsize=(11,3.3))
for ax,title in zip(axs,["Inertial mass","Passive gravitational mass","Active gravitational mass"]):
    ax.set(xlim=(-2,2),ylim=(-1.5,1.5),aspect="equal"); ax.axis("off"); ax.set_title(title,color=fg,fontsize=12)
    ax.add_patch(Rectangle((-.4,-.4),.8,.8,fc="#40536a",ec=fg,lw=2))
    def arrow(a,b,c=blue): ax.annotate("",b,a,arrowprops=dict(arrowstyle="-|>",color=c,lw=2.4))
    if ax==axs[0]:
        arrow((-1.5,0),(-.42,0)); arrow((.45,0),(1.4,0),gold)
        ax.text(-1,.2,"Force",ha="center"); ax.text(1,.2,"Acceleration",ha="center",fontsize=10)
    elif ax==axs[1]:
        arrow((0,-.45),(0,-1.25)); ax.text(.15,-.9,"Gravity",fontsize=11); ax.text(0,.8,"External field",ha="center")
    else:
        for a in np.linspace(0,2*np.pi,8,endpoint=False):
            u=np.array([np.cos(a),np.sin(a)]); arrow(1.3*u,.65*u)
        ax.text(0,-1.45,"Attracts test masses",ha="center",fontsize=11)
fig.savefig(D/"figure_01.png",dpi=180,bbox_inches="tight",pad_inches=.25); plt.close(fig)
