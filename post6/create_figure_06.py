"""Figure 6: outward pressure and two tangential tensions on a wall element. Output: figure_06.png."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle
from pathlib import Path
D = Path(__file__).resolve().parent
bg="#101c2a"; fg="#f5f4ed"; blue="#56b4e9"; gold="#e69f00"
plt.rcParams.update({"figure.facecolor":bg,"axes.facecolor":bg,"text.color":fg,"axes.labelcolor":fg,"font.size":13})

fig=plt.figure(figsize=(10,5.6)); ax=fig.add_subplot(121,projection="3d"); ax.set_facecolor(bg)
u,v=np.meshgrid(np.linspace(0,2*np.pi,90),np.linspace(0,np.pi,55))
X=np.cos(u)*np.sin(v); Y=np.sin(u)*np.sin(v); Z=np.cos(v)
ax.plot_surface(X,Y,Z,color=blue,alpha=.17,linewidth=0); ax.plot_wireframe(X,Y,Z,rstride=8,cstride=12,color=blue,alpha=.28,linewidth=.6)
for z in [-.65,0,.65]:
    for a in np.linspace(0,2*np.pi,7,endpoint=False):
        q=np.array([np.sqrt(1-z*z)*np.cos(a),np.sqrt(1-z*z)*np.sin(a),z])
        ax.quiver(*(.78*q),*(.55*q),color=blue,linewidth=1.6,arrow_length_ratio=.25)
ax.set(xlim=(-1.5,1.5),ylim=(-1.5,1.5),zlim=(-1.5,1.5)); ax.set_box_aspect((1,1,1)); ax.view_init(22,-55)
ax.set_axis_off(); ax.set_title("Outward radiation pressure",color=fg,pad=0)
b=fig.add_subplot(122); b.set(xlim=(-1.5,1.5),ylim=(-1.5,1.5),aspect="equal"); b.axis("off")
b.add_patch(Rectangle((-.65,-.65),1.3,1.3,fc="#31495c",ec=fg,lw=2))
for a,c in [((-1.2,0),(1.2,0)),((0,-1.2),(0,1.2))]: b.annotate("",c,a,arrowprops=dict(arrowstyle="<->",color=gold,lw=3))
b.text(.85,.13,"τ₁",color=gold); b.text(.12,1.05,"τ₂",color=gold)
b.text(0,-1.43,"Two tangential directions",ha="center"); b.set_title("Local wall element",color=fg)
fig.suptitle("A box of light under tension",fontsize=21)
fig.savefig(D/"figure_06.png",dpi=180,bbox_inches="tight",pad_inches=.25); plt.close(fig)
