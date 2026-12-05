import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyBboxPatch
from pathlib import Path
BG='#0d1117'; WHITE='#e8e8e8'; BLUE='#4a9eff'; GREEN='#52c77a'; AMBER='#f0a040'; GREY='#a4adbb'
fig,ax=plt.subplots(figsize=(8,6.6),facecolor=BG); ax.set_facecolor(BG); ax.set(xlim=(0,10),ylim=(0,8.5),aspect='equal'); ax.axis('off')
def line(x,y,c=GREY,lw=2): ax.plot(x,y,color=c,lw=lw,solid_capstyle='round')
def text(x,y,s,c=WHITE,fs=12,**kw): ax.text(x,y,s,color=c,fontsize=fs,ha=kw.pop('ha','center'),va=kw.pop('va','center'),**kw)
def arrow(x,y0,y1,c): ax.annotate('',(x,y1),(x,y0),arrowprops=dict(arrowstyle='-|>',lw=2.3,color=c,mutation_scale=17))
def gauge(x,label,c):
 ax.add_patch(FancyBboxPatch((x-.65,6.65),1.3,.65,boxstyle='round,pad=.06',facecolor='#1a2030',edgecolor=c,lw=1.8,zorder=4)); text(x,6.98,label,c,15,zorder=5)
# common accelerating support
ax.add_patch(Rectangle((2,7.65),6,.22,facecolor='#8993a5')); text(5,8.12,'Common accelerating support',WHITE,13)
for x in [3.5,7.5]: line([x,x],[7.3,7.65])
gauge(3.5,r'$F_t$',AMBER); gauge(7.5,r'$\mathcal{T}_t\;=?$',GREEN)
text(3.5,6.35,'Direct force gauge',AMBER,10); text(7.5,6.35,'Tension gauge',GREEN,10)
# separate load paths; labels are outside paths
line([3.5,3.5],[6.65,5.55],AMBER,3)
line([7.5,7.5],[6.65,1.45],GREEN,3)
line([6.25,7.5],[1.45,1.45],GREEN,3)
for y in [5.4,1.3]: ax.add_patch(Rectangle((2.1,y),4.15,.22,facecolor='#c0c8d8',zorder=3))
text(4.2,5.51,'Top mirror',BG,11,zorder=4); text(4.2,1.41,'Bottom mirror',BG,11,zorder=4)
for x,d in [(3.5,1),(4.8,-1)]:
 y=np.linspace(1.55,5.35,300) if d==1 else np.linspace(5.35,1.55,300); xx=x+.12*np.sin(np.linspace(0,12*np.pi,300)); line(xx,y,BLUE,1.8); arrow(x,y[-15],y[-1],BLUE)
arrow(2.5,5.65,6.25,AMBER); text(2.25,5.98,r'$F_t$',AMBER,13,ha='right')
arrow(2.5,1.25,.55,AMBER); text(2.25,.85,r'$F_b$',AMBER,13,ha='right')
text(7.75,3.7,'Suspension\ncord',GREEN,12,ha='left'); text(7.75,1.7,r'$\mathcal{T}_b=F_b$',GREEN,13,ha='left')
arrow(.85,3.3,4.65,AMBER); text(.85,4.95,r'$a$',AMBER,16)
text(5,0.12,'Both gauges use the same local clock.',GREY,12)
fig.savefig(Path(__file__).with_suffix('.png'),dpi=200,bbox_inches='tight',pad_inches=.2,facecolor=BG)
