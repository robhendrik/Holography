import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle
from pathlib import Path
D=Path(__file__).parent
bg='#101c2a'; fg='#f5f4ed'; blue='#56b4e9'; gold='#e69f00'
plt.rcParams.update({'figure.facecolor':bg,'axes.facecolor':bg,'text.color':fg,'axes.labelcolor':fg,'font.size':13})
def save(fig,name): fig.savefig(D/name,dpi=180,bbox_inches='tight',pad_inches=.25); plt.close(fig)
def tensor(n,name):
 fig,ax=plt.subplots(figsize=(8,5) if n==4 else (6,3.8)); ax.set(xlim=(-.6,n),ylim=(-.25,n+.55)); ax.axis('off')
 for i in range(n):
  ax.text(i+.5,n+.13,['ct','x','y','z'][i],ha='center'); ax.text(-.2,n-i-.5,['ct','x','y','z'][i],ha='center')
  for j in range(n):
   diag=i==j; color=gold if diag else blue if i==0 or j==0 else '#65758a'; y=n-i-1
   ax.add_patch(Rectangle((j+.025,y+.025),.95,.95,facecolor=color,alpha=.27,edgecolor='none'))
   ax.add_patch(Rectangle((j+.025,y+.025),.95,.95,fill=False,edgecolor=fg if diag else color,lw=2.5 if diag else .7))
   label=('$\\varepsilon$\nEnergy density' if i==j==0 else '$p_'+['','x','y','z'][i]+'$\nNormal stress' if diag else 'Energy flux\n÷ c' if i==0 else 'Momentum\ndensity × c' if j==0 else 'Shear stress')
   ax.text(j+.5,y+.5,label,ha='center',va='center',fontsize=11)
 save(fig,name)
tensor(2,'02a_tensor_1d.png'); tensor(4,'02_tensor.png')
fig,axs=plt.subplots(1,3,figsize=(11,3.3))
for ax,title in zip(axs,['Inertial mass','Passive gravitational mass','Active gravitational mass']):
 ax.set(xlim=(-2,2),ylim=(-1.5,1.5),aspect='equal'); ax.axis('off'); ax.set_title(title,color=fg,fontsize=12); ax.add_patch(Rectangle((-.4,-.4),.8,.8,fc='#40536a',ec=fg,lw=2))
 def arrow(a,b,c=blue): ax.annotate('',b,a,arrowprops=dict(arrowstyle='-|>',color=c,lw=2.4))
 if ax==axs[0]: arrow((-1.5,0),(-.42,0)); arrow((.45,0),(1.4,0),gold); ax.text(-1, .2,'Force',ha='center'); ax.text(1,.2,'Acceleration',ha='center',fontsize=10)
 elif ax==axs[1]: arrow((0,-.45),(0,-1.25)); ax.text(.15,-.9,'Gravity',fontsize=11); ax.text(0,.8,'External field',ha='center')
 else:
  for a in np.linspace(0,2*np.pi,8,endpoint=False):
   u=np.array([np.cos(a),np.sin(a)]); arrow(1.3*u,.65*u)
  ax.text(0,-1.45,'Attracts test masses',ha='center',fontsize=11)
save(fig,'01_three_masses.png')
fig,ax=plt.subplots(figsize=(9,4)); ax.set(xlim=(-4,4),ylim=(-1.9,1.7),aspect='equal'); ax.axis('off')
for x in [-2.4,2.4]: ax.add_patch(Circle((x,0),1,fill=False,ec=fg,lw=2.5))
for a in np.linspace(0,2*np.pi,7,endpoint=False): ax.plot(-2.4+.62*np.cos(a),.62*np.sin(a),'o',color=blue,ms=8)
for y in [-.5,0,.5]:
 x=np.linspace(-.65,.65,120); ax.plot(2.4+x,y+.1*np.sin(20*x),color=gold,lw=2)
ax.annotate('Conversion',(1.1,0),(-1.1,0),ha='center',va='bottom',arrowprops=dict(arrowstyle='->',color=fg,lw=2)); ax.text(-2.4,-1.3,'Matter: E/c²',ha='center'); ax.text(2.4,-1.3,'Radiation: 2E/c²',ha='center'); ax.text(0,1.4,'Same contents energy — twice the apparent contribution?',ha='center'); ax.text(0,-1.75,'Contents only • container excluded',ha='center',fontsize=11); save(fig,'03_tolman.png')
fig,ax=plt.subplots(figsize=(7,4.5)); ax.set(xlim=(-1.8,1.8),ylim=(-.9,1.5),aspect='equal'); ax.axis('off'); a=np.linspace(0,np.pi,200); ax.plot(np.cos(a),np.sin(a),color=fg,lw=3); ax.plot([-1,1],[0,0],color=fg,ls='--');
for x in [-.6,-.3,0,.3,.6]: ax.annotate('',(x,.65),(x,.04),arrowprops=dict(arrowstyle='-|>',color=blue,lw=2))
for x in [-1,1]: ax.annotate('',(x,-.65),(x,0),arrowprops=dict(arrowstyle='-|>',color=gold,lw=3))
ax.text(0,1.17,'Pressure resultant: pπR²',ha='center'); ax.text(0,-.77,'Rim tension resultant: 2πτR',ha='center'); ax.text(0,-.25,'τ = pR/2',ha='center'); save(fig,'04_shell.png')
fig,ax=plt.subplots(figsize=(8,4)); bars=ax.bar([0,1,2],[2,-1,1],color=[blue,gold,'#aab8c6'],edgecolor=fg,hatch=['//','..','']); ax.axhline(0,color=fg,lw=1); ax.set_xticks([0,1,2],['Radiation energy\nand pressure','Wall tension','Combined\ncontribution']); ax.set_ylabel('Active mass in units of E/c²'); ax.tick_params(colors=fg); ax.spines[['top','right']].set_visible(False); ax.spines[['left','bottom']].set_color(fg); ax.set_ylim(-1.4,2.5); ax.bar_label(bars,labels=['+2','−1','+1'],color=fg,padding=4); ax.set_title('Wall energy excluded'); save(fig,'05_balance.png')
# 3D illustration, using matplotlib as a portable preview.
fig=plt.figure(figsize=(10,5.6)); ax=fig.add_subplot(121,projection='3d'); ax.set_facecolor(bg); u,v=np.meshgrid(np.linspace(0,2*np.pi,90),np.linspace(0,np.pi,55)); X=np.cos(u)*np.sin(v); Y=np.sin(u)*np.sin(v); Z=np.cos(v); ax.plot_surface(X,Y,Z,color=blue,alpha=.17,linewidth=0); ax.plot_wireframe(X,Y,Z,rstride=8,cstride=12,color=blue,alpha=.28,linewidth=.6)
for z in [-.65,0,.65]:
 for a in np.linspace(0,2*np.pi,7,endpoint=False):
  q=np.array([np.sqrt(1-z*z)*np.cos(a),np.sqrt(1-z*z)*np.sin(a),z]); ax.quiver(*(.78*q),*(.55*q),color=blue,linewidth=1.6,arrow_length_ratio=.25)
ax.set(xlim=(-1.5,1.5),ylim=(-1.5,1.5),zlim=(-1.5,1.5)); ax.set_box_aspect((1,1,1)); ax.view_init(22,-55); ax.set_axis_off(); ax.set_title('Outward radiation pressure',color=fg,pad=0)
b=fig.add_subplot(122); b.set(xlim=(-1.5,1.5),ylim=(-1.5,1.5),aspect='equal'); b.axis('off'); b.add_patch(Rectangle((-.65,-.65),1.3,1.3,fc='#31495c',ec=fg,lw=2));
for a,c in [((-1.2,0),(1.2,0)),((0,-1.2),(0,1.2))]: b.annotate('',c,a,arrowprops=dict(arrowstyle='<->',color=gold,lw=3))
b.text(.85,.13,'τ₁',color=gold); b.text(.12,1.05,'τ₂',color=gold); b.text(0,-1.43,'Two tangential directions',ha='center'); b.set_title('Local wall element',color=fg); fig.suptitle('A box of light under tension',fontsize=21); save(fig,'06_cavity_stress.png')
