import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyBboxPatch
from pathlib import Path
BG='#0d1117'; WHITE='#e8e8e8'; BLUE='#4a9eff'; GREEN='#52c77a'; AMBER='#f0a040'; GREY='#a4adbb'
fig, ax = plt.subplots(figsize=(9,7),facecolor=BG)
ax.set(xlim=(0,12),ylim=(0,9),aspect='equal'); ax.axis('off'); ax.set_facecolor(BG)
def line(xs,ys,c=GREY,lw=2): ax.plot(xs,ys,color=c,lw=lw,solid_capstyle='round')
def text(x,y,s,c=WHITE,fs=12,**kw): ax.text(x,y,s,color=c,fontsize=fs,ha=kw.pop('ha','center'),va='center',**kw)
def arrow(x,y,Y,c): ax.annotate('',(x,Y),(x,y),arrowprops=dict(arrowstyle='-|>',lw=2.2,color=c,mutation_scale=16))
def gauge(x,label,c):
    ax.add_patch(FancyBboxPatch((x-.72,6.85),1.44,.65,boxstyle='round,pad=.06',facecolor='#1a2030',edgecolor=c,lw=1.8,zorder=4))
    text(x,7.17,label,c,15,zorder=5)
text(6,8.65,'Common accelerating support',WHITE,16,weight='bold')
ax.add_patch(Rectangle((2.5,8.05),6.5,.22,facecolor='#8993a5'))
for x in [4.1,8.5]: line([x,x],[7.5,8.05])
gauge(4.1,r'$F_t$',AMBER); gauge(8.5,r'$\mathcal{T}_t\;=?$',GREEN)
text(3.2,7.17,'Direct force\ngauge',AMBER,10,ha='right')
text(9.45,7.17,'Tension\ngauge',GREEN,10,ha='left')
line([4.1,4.1],[6.85,5.7],AMBER,3)
line([8.5,8.5,7.0],[6.85,1.55,1.55],GREEN,3)
for y,name in [(5.55,'Top mirror'),(1.55,'Bottom mirror')]:
    ax.add_patch(Rectangle((2.8,y-.15),4.2,.30,facecolor='#c0c8d8',zorder=3))
    text(5.1,y,name,BG,11,weight='bold',zorder=4)
for x,ys,ye in [(4.5,1.95,5.13),(5.65,5.13,1.95)]:
    t=np.linspace(0,1,400); y=ys+(ye-ys)*t; xx=x+.11*np.sin(2*np.pi*4*t)
    line(xx,y,BLUE,1.8); arrow(x,y[-20],y[-1],BLUE)
arrow(3.1,5.74,6.48,AMBER); text(2.85,6.12,r'$F_t$',AMBER,14,ha='right')
arrow(3.1,1.36,.62,AMBER); text(2.85,.99,r'$F_b$',AMBER,14,ha='right')
text(8.8,3.8,'Suspension\ncord',GREEN,12,ha='left')
text(8.8,1.55,r'$\mathcal{T}_b=F_b$',GREEN,13,ha='left')
arrow(1.05,3.0,4.45,WHITE); text(1.05,4.75,r'$a$',WHITE,16)
text(6,.12,'Both gauges use the same local clock.',GREY,12)
fig.savefig(Path(__file__).with_suffix('.png'),dpi=240,bbox_inches='tight',pad_inches=.2,facecolor=BG)
plt.close(fig)
