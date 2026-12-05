import matplotlib.pyplot as plt
from pathlib import Path
from matplotlib.patches import Rectangle

BG='#101b2c'; WHITE='#e8eef5'; BLUE='#75bfff'; GREEN='#81d7b4'; ORANGE='#f6a04b'; MUTED='#a5b4c6'
fig, axes=plt.subplots(1,2,figsize=(12,6),facecolor=BG)
fig.subplots_adjust(left=.04,right=.96,top=.83,bottom=.08,wspace=.16)
fig.suptitle('One cord, two observers',color=WHITE,fontsize=25,y=.96)
for i,ax in enumerate(axes):
    ax.set(xlim=(0,10),ylim=(0,8)); ax.axis('off'); ax.set_facecolor(BG)
    def txt(x,y,s,c=WHITE,size=15): ax.text(x,y,s,color=c,fontsize=size,ha='center',va='center')
    def arrow(x,y,X,Y,c): ax.annotate('',(X,Y),(x,y),arrowprops=dict(arrowstyle='-|>',color=c,lw=2.4,mutation_scale=16))
    txt(5,7.6,['Alice — comoving observer','Bob — inertial observer'][i],size=19)
    ax.add_patch(Rectangle((2.8,5.55),4.4,.32,facecolor='#388b78',edgecolor=GREEN,lw=1.5))
    arrow(2.8,5.71,1.1,5.71,ORANGE); arrow(7.2,5.71,8.9,5.71,ORANGE)
    txt(1.7,6.1,r'$-\mathcal{T}$',ORANGE); txt(8.3,6.1,r'$+\mathcal{T}$',ORANGE)
    if i:
        arrow(4,6.65,6,6.65,WHITE); txt(5,6.98,r'$v$')
        arrow(7.5,4.95,2.5,4.95,BLUE)
        txt(5,4.53,r'Stress energy flux: $pv$',BLUE,14)
        txt(1.8,4.1,r'$-\mathcal{T}v$',BLUE,13); txt(8.2,4.1,r'$+\mathcal{T}v$',BLUE,13)
    else:
        txt(5,4.95,'Neither force does work',MUTED,15)
        txt(5,4.35,r'$S=0,\quad g=0$',BLUE,16)
    txt(1.3,2.55,r'$T_A=$' if not i else r'$T_B\simeq$',size=19)
    ax.plot([2.6,2.35,2.35,2.6],[3.5,3.5,1.6,1.6],color=WHITE,lw=1.5)
    ax.plot([8.5,8.75,8.75,8.5],[3.5,3.5,1.6,1.6],color=WHITE,lw=1.5)
    if i:
        for x,y in [(5.6,2.62),(2.65,1.73)]: ax.add_patch(Rectangle((x,y),2.8,.72,color=BLUE,alpha=.12,lw=0))
    txt(4,3.0,r'$u$',size=20); txt(7,3.0,r'$\beta(u+p)$' if i else '$0$',BLUE if i else MUTED,19)
    txt(4,2.1,r'$\beta(u+p)$' if i else '$0$',BLUE if i else MUTED,19); txt(7,2.1,r'$p$',GREEN,20)
    txt(5,.95,r'$p=-\mathcal{T}/A$' if not i else r'$\beta=v/c,\quad S\simeq v(u+p)$',MUTED,15)
fig.text(.5,.51,'→',color=MUTED,ha='center',va='center',fontsize=27)
fig.text(.5,.455,'Lorentz\nboost',color=MUTED,ha='center',va='center',fontsize=10)
fig.text(.5,.035,'Same physical cord • first order in v/c • blue arrow shows only the stress contribution',color=MUTED,ha='center',fontsize=12)
fig.savefig(Path(__file__).with_suffix('.png'),dpi=200,facecolor=BG)
