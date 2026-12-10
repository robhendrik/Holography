"""Figure 3: stress-energy tensor, full 4x4 with heavy diagonal. Output: figure_03.png."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle
from pathlib import Path
D = Path(__file__).resolve().parent
bg="#101c2a"; fg="#f5f4ed"; blue="#56b4e9"; gold="#e69f00"
plt.rcParams.update({"figure.facecolor":bg,"axes.facecolor":bg,"text.color":fg,"axes.labelcolor":fg,"font.size":13})

def tensor(n,name):
    fig,ax=plt.subplots(figsize=(8,5) if n==4 else (6,3.8)); ax.set(xlim=(-.6,n),ylim=(-.25,n+.55)); ax.axis("off")
    for i in range(n):
        ax.text(i+.5,n+.13,["ct","x","y","z"][i],ha="center"); ax.text(-.2,n-i-.5,["ct","x","y","z"][i],ha="center")
        for j in range(n):
            diag=i==j; color=gold if diag else blue if i==0 or j==0 else "#65758a"; y=n-i-1
            ax.add_patch(Rectangle((j+.025,y+.025),.95,.95,facecolor=color,alpha=.27,edgecolor="none"))
            ax.add_patch(Rectangle((j+.025,y+.025),.95,.95,fill=False,edgecolor=fg if diag else color,lw=2.5 if diag else .7))
            label=("$\\varepsilon$\nEnergy density" if i==j==0 else "$p_"+["","x","y","z"][i]+"$\nNormal stress" if diag else "Energy flux\n÷ c" if i==0 else "Momentum\ndensity × c" if j==0 else "Shear stress")
            ax.text(j+.5,y+.5,label,ha="center",va="center",fontsize=11)
    fig.savefig(D/name,dpi=180,bbox_inches="tight",pad_inches=.25); plt.close(fig)

tensor(4,"figure_03.png")
