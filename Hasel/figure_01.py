"""Hasenöhrl's thermal cavity and the simplified axial model."""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
BG='#0d1117'; WHITE='#e8e8e8'; GREY='#929baa'; BLUE='#4a9eff'; AMBER='#f0a040'; MIRROR='#c0c8d8'
fig, axes=plt.subplots(1,2,figsize=(10,6),facecolor=BG)
for ax,title,sub in zip(axes,["Hasenöhrl's thermal cavity",'Our one-dimensional model'],['Reflecting walls · blackbody end caps','Two independently supported mirrors']):
    ax.set(xlim=(0,8),ylim=(0,10),aspect='equal'); ax.axis('off')
    ax.text(4,9.6,title,ha='center',color=WHITE,fontsize=14,weight='bold')
    ax.text(4,.35,sub,ha='center',color=GREY,fontsize=10)
    for y,dy,label in [(7.6,1,r'$F_t$'),(2.4,-1.25,r'$F_b$')]:
        ax.annotate('',(4,y+dy),(4,y),arrowprops=dict(arrowstyle='-|>',color=AMBER,lw=2,mutation_scale=15))
        ax.text(4.35,y+dy*.65,label,color=AMBER,fontsize=13,va='center')
    ax.annotate('',(7,6),(7,4.2),arrowprops=dict(arrowstyle='-|>',color=WHITE,lw=2,mutation_scale=15))
    ax.text(7,6.2,r'$a$',color=WHITE,ha='center',fontsize=14)
    for y in [2.4,7.6]:
        ax.add_patch(Rectangle((2.3,y-.12),3.4,.24,facecolor=MIRROR,edgecolor=WHITE,lw=.7,zorder=4))
ax=axes[0]
ax.add_patch(Rectangle((2.3,2.52),3.4,4.96,facecolor='#111925',edgecolor=GREY,lw=1.5))
rng=np.random.default_rng(42)
for i in range(28):
    x=rng.uniform(2.8,5.2); y=rng.uniform(3,7); theta=rng.uniform(0,2*np.pi); l=rng.uniform(.35,.7)
    dx=l*np.cos(theta); dy=l*np.sin(theta)
    ax.annotate('',(x+dx/2,y+dy/2),(x-dx/2,y-dy/2),arrowprops=dict(arrowstyle='-|>',color=BLUE,lw=1.2,mutation_scale=9))
ax=axes[1]
for x,ys,ye in [(3.65,2.55,7.45),(4.35,7.45,2.55)]:
    t=np.linspace(0,1,400); y=ys+(ye-ys)*t; xx=x+.11*np.sin(2*np.pi*7*t)
    ax.plot(xx,y,color=BLUE,lw=1.7); ax.annotate('',(xx[-1],y[-1]),(xx[-18],y[-18]),arrowprops=dict(arrowstyle='-|>',color=BLUE,lw=1.5))
for y in [2.55,7.45]: ax.plot([3.65,4.35],[y,y],color=BLUE,ls=':',lw=1)
fig.subplots_adjust(left=.025,right=.975,bottom=.03,top=.97,wspace=.06)
fig.savefig(Path(__file__).with_suffix('.png'),dpi=220,facecolor=BG,bbox_inches='tight',pad_inches=.15)
plt.close(fig)
