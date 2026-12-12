import sys; sys.path.insert(0,'.')
import numpy as np, math, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from PIL import Image, ImageDraw, ImageFont
from ala_core import *

REG='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; BLD='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def ft(s,b=False): return ImageFont.truetype(BLD if b else REG, s, layout_engine=ImageFont.Layout.RAQM)
def ftext(d,xy,s,font,fill,anchor='ra'): d.text(xy,s,font=font,fill=fill,anchor=anchor,direction='rtl',language='fa')

NAVY='#0B1F33'; TEAL='#2EC4B6'; TEALD='#1C9C93'; ORG='#FF9F1C'; GOLD='#F4B400'; ICE='#EAF4F8'; GREY='#8A9BAA'
cmap = LinearSegmentedColormap.from_list('tundra',['#0F6E91','#2E9DB3','#6FCDC3','#C2EDE2','#FFF1D6'])
rng = np.random.default_rng(7)

def canvas(W,H,xl,yl,bg=ICE,dpi=100):
    fig=plt.figure(figsize=(W/dpi,H/dpi),dpi=dpi); ax=fig.add_axes([0,0,1,1])
    ax.set_xlim(*xl); ax.set_ylim(*yl); ax.axis('off'); fig.patch.set_facecolor(bg)
    return fig,ax
def px(x,y,W,H,xl,yl): return ((x-xl[0])/(xl[1]-xl[0])*W, (yl[1]-y)/(yl[1]-yl[0])*H)
def save(fig,path): fig.savefig(path,dpi=100,facecolor=fig.get_facecolor()); plt.close(fig)

# ---------- landscape (slide 2) ----------
def landscape_bg(W,H,xl,yl):
    xs=np.linspace(*xl,500); ys=np.linspace(*yl,int(500*H/W)); X,Y=np.meshgrid(xs,ys)
    Z=rastrigin2d(np.c_[X.ravel(),Y.ravel()]).reshape(X.shape); return X,Y,Z
W,H=1300,1100; xl=(-5.12,5.12); yl=(-4.4,4.4)
fig,ax=canvas(W,H,xl,yl,bg='#FFF8EC')
X,Y,Z=landscape_bg(W,H,xl,yl)
ax.contourf(X,Y,np.log1p(Z),60,cmap=cmap); ax.contour(X,Y,np.log1p(Z),14,colors='#1C6E8C',linewidths=.4,alpha=.5)
gm=(1.6,-1.1); lm=[(-2.4,1.9),(3.6,1.9),(-1.4,-3.1)]
ax.scatter(*gm,s=700,marker='*',color=GOLD,edgecolor='white',zorder=5)
for p in lm: ax.scatter(*p,s=170,color='white',edgecolor=ORG,linewidth=3,zorder=5)
fig.savefig('../assets/landscape_raw.png',dpi=100,facecolor='#FFF8EC'); plt.close(fig)
im=Image.open('../assets/landscape_raw.png').convert('RGB'); d=ImageDraw.Draw(im)
def tag(p,txt,dx,dy,col):
    x,y=px(*p,W,H,xl,yl); f=ft(46,True); bb=d.textbbox((0,0),txt,font=f,direction='rtl',language='fa'); w=bb[2]-bb[0]
    cx,cy=x+dx,y+dy; d.rounded_rectangle([cx-w-30,cy-42,cx+30,cy+42],radius=16,fill=(255,255,255),outline=col,width=4)
    ftext(d,(cx+15,cy),txt,f,(11,31,51),'rm'); d.line([x,y,cx-w/2-14,cy+(42 if dy<0 else -42)],fill=col,width=4)
tag(gm,'کمینه سراسری (بهترین جواب)',-120,270,(244,180,0))
tag(lm[0],'دره‌ی محلی (تله!)',200,-170,(255,159,28))
tag(lm[1],'دره‌ی محلی',-30,-170,(255,159,28))
im.save('../assets/landscape.png')

# ---------- hero (title slide) ----------
hist,kinds,bh=ala(rastrigin2d,-5.12,5.12,seed=2,T=120)
W2,H2=1100,1500; xl2=(-5.12,5.12); yl2=(-7.0,7.0)
fig,ax=canvas(W2,H2,xl2,yl2,bg='#FFF8EC')
xs=np.linspace(*xl2,500); ys=np.linspace(*yl2,1400); X,Y=np.meshgrid(xs,ys)
Zh=rastrigin2d(np.c_[X.ravel(),Y.ravel(),][:, :2]).reshape(X.shape)
ax.contourf(X,Y,np.log1p(Zh),60,cmap=cmap); ax.contour(X,Y,np.log1p(Zh),16,colors='#1C6E8C',linewidths=.4,alpha=.45)
H=np.array(hist)
for a in range(0,30,2):
    tr=H[:40,a,:]; ax.plot(tr[:,0],tr[:,1],color=TEAL,alpha=.55,lw=1.6)
    ax.scatter(*H[0,a],s=40,color=ORG,alpha=.9,zorder=4); ax.scatter(*H[40,a],s=14,color='white',alpha=.9,zorder=4)
ax.scatter(*gm,s=900,marker='*',color=GOLD,edgecolor='white',zorder=6)
fig.savefig('../assets/hero.png',dpi=100,facecolor='#FFF8EC'); plt.close(fig)

# ---------- schematics ----------
def base(W,H,xl,yl):
    fig,ax=canvas(W,H,xl,yl)
    for gx in np.arange(np.ceil(xl[0]),xl[1],1): ax.plot([gx,gx],yl,color='white',lw=1.2,zorder=0)
    for gy in np.arange(np.ceil(yl[0]),yl[1],1): ax.plot(xl,[gy,gy],color='white',lw=1.2,zorder=0)
    return fig,ax
def dot(ax,p,c,s=420,m='o'): ax.scatter(*p,s=s,color=c,edgecolor='white',linewidth=2.5,zorder=6,marker=m)
def arrow(ax,a,b,c=NAVY,ls='-',lw=3): ax.annotate('',xy=b,xytext=a,arrowprops=dict(arrowstyle='-|>',color=c,lw=lw,linestyle=ls,shrinkA=14,shrinkB=14),zorder=4)
def label(d,pt,txt,W,H,xl,yl,dx=0,dy=-60,size=40,col=(11,31,51),anchor='mm'):
    x,y=px(*pt,W,H,xl,yl); ftext(d,(x+dx,y+dy),txt,ft(size,True),col,anchor)
SW,SH=1300,1100; sxl=(-6,6); syl=(-5,5)
def legend(d,items,W):
    y=SH-70
    for col,txt in items:
        f=ft(30); bb=d.textbbox((0,0),txt,font=f,direction='rtl',language='fa'); w=bb[2]-bb[0]
        W_=W; 
    return

def finish(fig,name,labels,legend_items):
    save(fig,f'../assets/{name}_raw.png'); im=Image.open(f'../assets/{name}_raw.png').convert('RGB'); d=ImageDraw.Draw(im)
    for fn in labels: fn(d)
    x=SW-40
    for col,txt in legend_items:
        f=ft(36); bb=d.textbbox((0,0),txt,font=f,direction='rtl',language='fa'); w=bb[2]-bb[0]
        d.ellipse([x-28,SH-78,x,SH-50],fill=col,outline='white',width=2); ftext(d,(x-40,SH-64),txt,f,(11,31,51),'rm'); x-=w+120
    im.save(f'../assets/{name}.png')

# migration
fig,ax=base(SW,SH,sxl,syl); best=np.array([1.0,0.5]); zi=np.array([-3.2,-2.0]); za=np.array([-1.2,3.2])
S=[]
for _ in range(500):
    F=rng.choice([-1,1]); R=2*rng.random(2)-1; BM=rng.standard_normal(2); S.append(best+F*BM*(R*(best-zi)+(1-R)*(zi-za)))
S=np.array(S); m=(abs(S[:,0])<5.9)&(abs(S[:,1])<4.9); ax.scatter(S[m,0],S[m,1],s=26,color=ORG,alpha=.45,zorder=3)
arrow(ax,zi,best,TEALD,'--'); arrow(ax,zi,za,GREY,'--')
dot(ax,za,GREY); dot(ax,zi,TEALD); dot(ax,best,GOLD,800,'*')
finish(fig,'mig',[lambda d:label(d,best,'Z_best (بهترین)',SW,SH,sxl,syl,0,-70),lambda d:label(d,zi,'لمینگ فعلی',SW,SH,sxl,syl,0,70),lambda d:label(d,za,'همسایه‌ی تصادفی',SW,SH,sxl,syl,0,-60)],[(ORG,'مقصدهای ممکن (۵۰۰ نمونه)')])

# digging
fig,ax=base(SW,SH,sxl,syl); zi=np.array([-3.0,-2.0]); best=np.array([2.4,1.6]); zb=np.array([-1.0,2.6]); v=best-zb
ts=[];
for _ in range(60):
    F=rng.choice([-1,1]); L=rng.random()*(1+math.sin(rng.integers(1,500)/2)); ts.append(zi+F*L*v)
ts=np.array(ts); ax.scatter(ts[:,0],ts[:,1],s=90,color=ORG,alpha=.8,zorder=3)
ax.plot([zi[0]-2*v[0],zi[0]+2*v[0]],[zi[1]-2*v[1],zi[1]+2*v[1]],color=ORG,lw=1.5,ls=':',zorder=2)
arrow(ax,zb,best,GREY,'--'); arrow(ax,zi,zi+v,NAVY)
dot(ax,zb,GREY); dot(ax,zi,TEALD); dot(ax,best,GOLD,800,'*')
finish(fig,'dig',[lambda d:label(d,best,'Z_best',SW,SH,sxl,syl,0,-70),lambda d:label(d,zi,'لمینگ فعلی',SW,SH,sxl,syl,0,75),lambda d:label(d,zb,'همسایه‌ی تصادفی',SW,SH,sxl,syl,0,-60)],[(ORG,'لانه‌های جدید ممکن')])

# foraging
fig,ax=base(SW,SH,sxl,syl); best=np.array([1.6,0.8]); zi=np.array([0.7,-0.6]); rad=np.linalg.norm(best-zi)
S=[]
for _ in range(120):
    F=rng.choice([-1,1]); sp=rad*(math.sin(2*math.pi*rng.random())+math.cos(2*math.pi*rng.random())); S.append(best+F*sp*rng.random()*zi)
S=np.array(S); ax.scatter(S[:,0],S[:,1],s=70,color=ORG,alpha=.75,zorder=3)
th=np.linspace(0,2*np.pi,200); ax.plot(best[0]+rad*np.cos(th),best[1]+rad*np.sin(th),color=TEALD,lw=3,ls='--',zorder=2)
arrow(ax,zi,best,NAVY)
dot(ax,zi,TEALD); dot(ax,best,GOLD,800,'*')
finish(fig,'forage',[lambda d:label(d,best,'Z_best',SW,SH,sxl,syl,0,-75),lambda d:label(d,zi,'لمینگ فعلی',SW,SH,sxl,syl,-10,75),lambda d:label(d,(best[0]+rad*math.cos(0.9),best[1]+rad*math.sin(0.9)),'محدوده‌ی غذایابی',SW,SH,sxl,syl,60,-70,34,(28,156,147))],[(ORG,'نقاط جستجو در اطراف بهترین')])

# evading
fig,ax=base(SW,SH,sxl,syl); best=np.array([1.5,1.0]); zi=np.array([-3.6,-2.6])
def ev(G,n):
    out=[]
    for _ in range(n):
        F=rng.choice([-1,1]); out.append(best+F*G*30*levy(rng,2)*(best-zi))
    return np.array(out)
A=ev(2.0,220); B=ev(0.25,220)
for P,c,s in((A,ORG,60),(B,TEALD,60)):
    m=(abs(P[:,0])<5.9)&(abs(P[:,1])<4.9); ax.scatter(P[m,0],P[m,1],s=s,color=c,alpha=.7,zorder=3)
arrow(ax,zi,best,NAVY)
dot(ax,zi,GREY); dot(ax,best,GOLD,800,'*')
finish(fig,'evade',[lambda d:label(d,best,'Z_best',SW,SH,sxl,syl,0,-75),lambda d:label(d,zi,'لمینگ در خطر',SW,SH,sxl,syl,0,75)],[(ORG,'اول: G بزرگ'),(TEALD,'آخر: G کوچک')])

# ---------- energy ----------
EW,EH=1800,760; fig=plt.figure(figsize=(EW/100,EH/100),dpi=100); fig.patch.set_facecolor('white')
ax1=fig.add_axes([0.06,0.16,0.50,0.62]); ax2=fig.add_axes([0.64,0.16,0.33,0.62])
T=500; r=np.random.default_rng(3); t=np.arange(1,T+1)
E=4*np.arctan(1-t/T)*np.log(1/r.random(T))
ax1.scatter(t[E<=1],E[E<=1],s=14,color=TEALD,alpha=.75); ax1.scatter(t[E>1],E[E>1],s=14,color=ORG,alpha=.8)
ax1.axhline(1,color=NAVY,lw=2.2,ls='--'); ax1.set_ylim(0,9); ax1.set_xlim(0,T)
dl=1-t/T; P=np.exp(-1/(4*np.arctan(dl+1e-9))); ax2.plot(t,P,color=NAVY,lw=4); ax2.fill_between(t,P,color=ORG,alpha=.25)
ax2.set_ylim(0,1); ax2.set_xlim(0,T); ax2.axhline(P.mean(),color=TEALD,lw=2.5,ls=':')
for a in(ax1,ax2):
    for s in('top','right'): a.spines[s].set_visible(False)
    a.tick_params(labelsize=18,colors='#44566a'); a.set_xlabel('t',fontsize=20,color=NAVY)
ax1.set_ylabel('E(t)',fontsize=22,color=NAVY); ax2.set_ylabel('P(E > 1)',fontsize=22,color=NAVY)
fig.savefig('../assets/energy_raw.png',dpi=100,facecolor='white'); plt.close(fig)
im=Image.open('../assets/energy_raw.png').convert('RGB'); d=ImageDraw.Draw(im)
ftext(d,(int(EW*0.56),22),'انرژی هر لمینگ در هر تکرار (یک اجرا)',ft(34,True),(11,31,51))
ftext(d,(int(EW*0.97),22),'احتمال «گشتن» در طول زمان',ft(34,True),(11,31,51))
ftext(d,(int(EW*0.54),int(EH*0.2)),'E > 1 : اکتشاف',ft(30,True),(255,159,28))
ftext(d,(int(EW*0.54),int(EH*0.28)),'E ≤ 1 : بهره‌برداری',ft(30,True),(28,156,147))
im.save('../assets/energy.png'); print('mean P',P.mean())
