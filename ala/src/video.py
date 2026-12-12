import sys, os, subprocess, math; sys.path.insert(0,'.')
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from matplotlib.colors import LinearSegmentedColormap
from ala_core import *

W,H,FPS=1280,720,30
REG='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; BLD='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def ft(s,b=False): return ImageFont.truetype(BLD if b else REG, s, layout_engine=ImageFont.Layout.RAQM)
def ftext(d,xy,s,font,fill,anchor='ra'): d.text(xy,s,font=font,fill=fill,anchor=anchor,direction='rtl',language='fa')
def fa(s): return str(s).replace('.','٫').translate(str.maketrans('0123456789','۰۱۲۳۴۵۶۷۸۹'))
NAVY=(11,31,51); NAVY2=(18,52,77); TEAL=(46,196,182); ORG=(255,159,28); GOLD=(244,180,0); ICE=(234,244,248); GREY=(154,169,184); BLUE=(120,170,255); WHITE=(255,255,255)
cmap=LinearSegmentedColormap.from_list('t',['#0B1F33','#12344D','#1C6E8C','#2EC4B6','#DDEFF7'])

def ease(x): x=max(0,min(1,x)); return x*x*(3-2*x)
class Writer:
    def __init__(s,path):
        s.path=path; s.tmp=path.replace('.mp4','.tmp.mp4')
        s.p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
            '-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p',s.tmp],stdin=subprocess.PIPE)
    def write(s,im): s.p.stdin.write(im.tobytes())
    def close(s):
        s.p.stdin.close(); rc=s.p.wait()
        if rc==0: os.replace(s.tmp,s.path)
        else: raise SystemExit('ffmpeg failed')
def fade(im,a):  # a: 0..1 visibility over navy
    if a>=1: return im
    return Image.blend(Image.new('RGB',(W,H),NAVY),im,max(0,a))
def fio(i,n,f=12): return min(1,i/f,(n-1-i)/f)

def sprite(color,r,star=False,ring=True):
    S=8; sz=int(r*2*S*2.2); im=Image.new('RGBA',(sz,sz),(0,0,0,0)); d=ImageDraw.Draw(im); c=sz//2
    if star:
        pts=[]; R0=r*S*1.6; r0=R0*0.42
        for k in range(10):
            a=-math.pi/2+k*math.pi/5; rr=R0 if k%2==0 else r0; pts.append((c+rr*math.cos(a),c+rr*math.sin(a)))
        d.polygon(pts,fill=color+(255,),outline=WHITE+(255,)); 
    else:
        g=Image.new('RGBA',(sz,sz),(0,0,0,0)); gd=ImageDraw.Draw(g); gd.ellipse([c-r*S*1.9,c-r*S*1.9,c+r*S*1.9,c+r*S*1.9],fill=color+(70,)); im=Image.alpha_composite(im,g); d=ImageDraw.Draw(im)
        d.ellipse([c-r*S,c-r*S,c+r*S,c+r*S],fill=color+(255,),outline=WHITE+(255,),width=int(S*1.6))
    return im.resize((sz//S,sz//S),Image.LANCZOS)
def paste_c(base,sp,x,y): base.paste(sp,(int(x-sp.width/2),int(y-sp.height/2)),sp)

# ---------- heat panel ----------
PS=640
xs=np.linspace(-5.12,5.12,PS); X,Y=np.meshgrid(xs,xs[::-1]); Z=rastrigin2d(np.c_[X.ravel(),Y.ravel()]).reshape(X.shape)
heat=(cmap(np.log1p(Z)/np.log1p(Z.max()))[:,:,:3]*255).astype(np.uint8); heat=Image.fromarray(heat)
def w2p(p): return ((p[0]+5.12)/10.24*PS, (5.12-p[1])/10.24*PS)

# ---------- scene 1: title ----------
def scene_title(path):
    w=Writer(path); hero=Image.open('../assets/hero.png').convert('RGB').resize((int(H*1100/1500),H))
    n=4*FPS
    for i in range(n):
        im=Image.new('RGB',(W,H),NAVY); im.paste(hero,(0,0)); d=ImageDraw.Draw(im)
        t=i/FPS; a1=ease(t/0.8); a2=ease((t-0.5)/0.8); a3=ease((t-1.0)/0.8)
        def col(c,a): return tuple(int(NAVY[k]+(c[k]-NAVY[k])*a) for k in range(3))
        ftext(d,(1210,210),'الگوریتم لمینگ مصنوعی',ft(60,True),col(WHITE,a1))
        d.text((1210,300),'Artificial Lemming Algorithm (ALA)',font=ft(30),fill=col(TEAL,a2),anchor='ra')
        ftext(d,(1210,400),'وقتی موش‌های قطبی به ما',ft(38),col(ICE,a3)); ftext(d,(1210,455),'بهینه‌سازی یاد می‌دهند',ft(38),col(ICE,a3))
        w.write(fade(im,fio(i,n,10)))
    w.close()

# ---------- scene 2: swarm ----------
hist,kinds,bh=ala(rastrigin2d,-5.12,5.12,seed=2,T=120)
KC={0:GREY,1:ORG,2:GOLD,3:TEAL,4:BLUE}
SP={k:sprite(KC[k],8) for k in KC}; STAR=sprite(GOLD,9,star=True)
def scene_swarm(path):
    w=Writer(path); sub=4; T=len(hist)-1; n=T*sub+FPS*2
    gm=w2p((1.6,-1.1))
    for i in range(n):
        im=Image.new('RGB',(W,H),NAVY); panel=heat.copy(); k=min(i//sub,T-1); fr=ease((i%sub)/sub) if i<T*sub else 1; 
        if i>=T*sub: k=T-1
        A=hist[k]; B=hist[k+1]; kd=kinds[k+1]
        for a in range(A.shape[0]):
            p=A[a]+(B[a]-A[a])*fr; moved=np.any(A[a]!=B[a]); kk=kd[a] if moved else 0
            paste_c(panel,SP[kk],*w2p(p))
        paste_c(panel,STAR,*gm); im.paste(panel,(40,40)); d=ImageDraw.Draw(im)
        d.rounded_rectangle([40,40,40+PS,40+PS],radius=4,outline=(60,100,130),width=2)
        tcur=k+1 if i<T*sub else T
        expl=np.mean([x in (1,2) for x in kd]) if tcur>0 else 1; expl_phase=(tcur/T)<0.4 if True else True
        ftext(d,(1240,52),'شبیه‌سازی ALA روی یک «دره‌ی پرتله»',ft(34,True),WHITE)
        ftext(d,(1240,108),'(۳۰ لمینگ، تابع رستریگین دوبعدی)',ft(24),GREY)
        phase=('فاز اکتشاف · بگرد!' if tcur/T<0.35 else ('گذار · نیمه‌نیمه' if tcur/T<0.65 else 'فاز بهره‌برداری · دقیق شو!'))
        pc=ORG if tcur/T<0.35 else (GOLD if tcur/T<0.65 else TEAL)
        d.rounded_rectangle([720,165,1240,235],radius=14,fill=NAVY2,outline=pc,width=3); ftext(d,(1220,200),phase,ft(32,True),pc,'rm')
        ftext(d,(1240,262),f'تکرار {fa(tcur)} از {fa(T)}',ft(30),WHITE)
        bhv=bh[tcur]; ftext(d,(1240,312),f'بهترین مقدار تابع: {fa(f"{bhv:.4f}")}',ft(30),GOLD)
        # progress
        d.rounded_rectangle([720,368,1240,384],radius=8,fill=NAVY2); d.rounded_rectangle([1240-int(520*tcur/T),368,1240,384],radius=8,fill=TEAL)
        # behaviour bar this iteration
        ftext(d,(1240,410),'رفتار لمینگ‌ها در این تکرار:',ft(26),GREY)
        cnt=[int(np.sum(kd==q)) for q in (1,2,3,4)]; tot=max(1,sum(cnt)); x=1240
        names=['مهاجرت','حفر لانه','غذایابی','فرار']
        for q,(c,nm) in enumerate(zip(cnt,names)):
            wq=int(520*c/tot)
            if wq>0: d.rectangle([x-wq,448,x,478],fill=KC[q+1]); x-=wq
        ly=500
        for q in range(4):
            xx=1240-(q%2)*270; yy=ly+(q//2)*42
            d.ellipse([xx-20,yy-10,xx,yy+10],fill=KC[q+1],outline=WHITE); ftext(d,(xx-30,yy),f'{names[q]}  {fa(cnt[q])}',ft(24),WHITE,'rm')
        d.ellipse([1240-20,600,1240,620],fill=GREY); ftext(d,(1240-30,610),'جابه‌جا نشد (بهتر نشد)',ft(22),GREY,'rm')
        d.polygon([(1236,650),(1222,650),(1229,636)],fill=GOLD); ftext(d,(1240-30,650),'ستاره = بهترین جواب ممکن',ft(22),GOLD,'rm')
        w.write(fade(im,fio(i,n,10)))
    w.close()

# ---------- scene 3: behaviours ----------
BEH=[('mig.png','مهاجرت دوربرد','اکتشاف',ORG,'از بهترین نقطه شروع کن','و یک جهش تصادفی براونی بزن','مثل ترکیدن آتش‌بازی'),
     ('dig.png','حفر لانه','اکتشاف',ORG,'از جای خودت، در راستای','«بهترین − یک همسایه» تونل بکن','مثل موشی که لانه‌ی تازه می‌کَند'),
     ('forage.png','غذایابی','بهره‌برداری',TEAL,'دور بهترین نقطه بچرخ؛','شعاع = فاصله‌ات تا بهترین','مثل سگ ردیاب'),
     ('evade.png','فرار از شکارچی','بهره‌برداری',TEAL,'بیشتر گام‌های ریز، گاهی','یک جهش بلند (Lévy)؛ با زمان آرام‌تر','مثل خرگوشِ فراری')]
def scene_behaviours(path):
    w=Writer(path); n=int(4.5*FPS); total=n*4
    for bi,(img,nm,tag,col,l1,l2,an) in enumerate(BEH):
        pic=Image.open('../assets/'+img).convert('RGB').resize((650,550))
        for i in range(n):
            im=Image.new('RGB',(W,H),NAVY); z=1+0.04*i/n; p=pic.resize((int(650*z),int(550*z)),Image.LANCZOS); cx,cy=(650*z-650)/2,(550*z-550)/2
            im.paste(p.crop((int(cx),int(cy),int(cx)+650,int(cy)+550)),(40,85)); d=ImageDraw.Draw(im)
            d.rounded_rectangle([40,85,690,635],radius=4,outline=(60,100,130),width=2)
            t=i/FPS
            def c(cc,a): return tuple(int(NAVY[k]+(cc[k]-NAVY[k])*a) for k in range(3))
            ftext(d,(1240,60),f'رفتار {fa(bi+1)} از ۴',ft(26),GREY)
            ftext(d,(1240,110),nm,ft(54,True),c(WHITE,ease(t/0.5)))
            d.rounded_rectangle([1240-210,200,1240,250],radius=25,fill=c(col,ease((t-0.3)/0.5))); ftext(d,(1240-105,225),tag,ft(28,True),c(NAVY,ease((t-0.3)/0.5)),'mm')
            ftext(d,(1240,320),l1,ft(34),c(ICE,ease((t-0.9)/0.6))); ftext(d,(1240,375),l2,ft(34),c(ICE,ease((t-1.3)/0.6)))
            d.rounded_rectangle([720,470,1240,560],radius=16,fill=NAVY2); ftext(d,(1215,515),an,ft(32,True),c(GOLD,ease((t-2.0)/0.6)),'rm')
            for q in range(4): d.ellipse([1240-q*28-16,640,1240-q*28,656],fill=col if q==bi else (50,80,105))
            w.write(fade(im,fio(i,n,8)))
    w.close()

# ---------- scene 4: energy ----------
def scene_energy(path):
    w=Writer(path); n=int(7*FPS); rng=np.random.default_rng(3); T=500; t_=np.arange(1,T+1)
    E=4*np.arctan(1-t_/T)*np.log(1/rng.random(T))
    for i in range(n):
        im=Image.new('RGB',(W,H),NAVY); d=ImageDraw.Draw(im); prog=ease(i/(n*0.8))
        ftext(d,(1240,50),'انرژی: ترمز و گازِ الگوریتم',ft(46,True),WHITE)
        ftext(d,(1240,120),'E > 1 ← بگرد (اکتشاف)  |  E ≤ 1 ← دقیق شو (بهره‌برداری)',ft(28),GREY)
        x0,y0,x1,y1=90,200,780,640; d.rectangle([x0,y0,x1,y1],outline=(60,100,130),width=2)
        ymax=9.0; yl=y1-(1/ymax)*(y1-y0); d.line([x0,yl,x1,yl],fill=ORG,width=3)
        d.text((x1-8,yl-30),'E = 1',font=ft(22),fill=ORG,anchor='ra')
        m=int(T*prog)
        for k in range(m):
            px=x0+(t_[k]/T)*(x1-x0); py=y1-min(E[k],ymax)/ymax*(y1-y0); d.ellipse([px-3,py-3,px+3,py+3],fill=ORG if E[k]>1 else TEAL)
        d.text((x0,y1+12),'t = 0',font=ft(22),fill=GREY); d.text((x1,y1+12),'t = Tmax',font=ft(22),fill=GREY,anchor='ra')
        d.text((x0+10,y0+10),'E(t)',font=ft(26,True),fill=WHITE)
        tcur=m/T; pexp=math.exp(-1/(4*math.atan(max(1e-6,1-tcur)))) if tcur<0.999 else 0
        d.rounded_rectangle([840,200,1240,420],radius=16,fill=NAVY2)
        ftext(d,(1220,235),'احتمال «گشتن» الان',ft(28),GREY,'rm'); ftext(d,(1220,310),f'{fa(int(round(pexp*100)))}٪',ft(80,True),ORG if pexp>0.3 else TEAL,'rm')
        d.rounded_rectangle([860,380,1220,396],radius=8,fill=(30,60,85)); d.rounded_rectangle([1220-int(360*pexp),380,1220,396],radius=8,fill=ORG)
        d.rounded_rectangle([840,450,1240,640],radius=16,fill=NAVY2)
        ftext(d,(1220,490),'اول: انرژی زیاد، بیشتر می‌گردد',ft(27),WHITE,'rm'); ftext(d,(1220,545),'آخر: انرژی کم، دقیق می‌شود',ft(27),WHITE,'rm'); ftext(d,(1220,600),'میانگین احتمال گشتن ≈ ۰٫۵',ft(27),GOLD,'rm')
        w.write(fade(im,fio(i,n,10)))
    w.close()

# ---------- scene 5: results ----------
def scene_results(path):
    w=Writer(path); n=int(8*FPS)
    data=[('ALA',1.7241,ORG),('LSHADE-SPACMA',2.5172,(28,110,140)),('GAEFA-HK',4.1724,(28,110,140)),('LSHADE',4.3103,(28,110,140)),('DMO',6.8966,(28,110,140))]
    for i in range(n):
        im=Image.new('RGB',(W,H),NAVY); d=ImageDraw.Draw(im); g=ease(i/(n*0.5))
        ftext(d,(1240,50),'نتیجه: رتبه‌ی اول در برابر ۱۷ رقیب',ft(44,True),WHITE)
        ftext(d,(1240,115),'میانگین رتبه‌ی فریدمن، CEC2017، ده‌بُعدی (کمتر = بهتر)',ft(26),GREY)
        for q,(nm,v,c) in enumerate(data):
            y=200+q*84; wb=int(560*(v/8)*g); d.rounded_rectangle([330,y,330+max(4,wb),y+54],radius=10,fill=c)
            d.text((310,y+27),nm,font=ft(24,True),fill=WHITE,anchor='rm'); d.text((330+max(4,wb)+14,y+27),f'{v*g:.2f}',font=ft(26,True),fill=ORG if q==0 else ICE,anchor='lm')
        a=ease((i/FPS-2.5)/0.7)
        def c2(cc): return tuple(int(NAVY[k]+(cc[k]-NAVY[k])*a) for k in range(3))
        d.rounded_rectangle([960,190,1240,330],radius=16,fill=NAVY2); ftext(d,(1220,235),'در ۱۰ بُعد بهترین در',ft(24),c2(GREY),'rm'); ftext(d,(1220,290),'۱۴ از ۲۹ تابع',ft(38,True),c2(ORG),'rm')
        d.rounded_rectangle([960,350,1240,490],radius=16,fill=NAVY2); ftext(d,(1220,395),'در ۱۰، ۳۰، ۵۰ و ۱۰۰ بُعد',ft(23),c2(GREY),'rm'); ftext(d,(1220,450),'رتبه‌ی اول',ft(38,True),c2(TEAL),'rm')
        d.rounded_rectangle([960,510,1240,650],radius=16,fill=NAVY2); ftext(d,(1220,555),'مسئله‌های مهندسی',ft(24),c2(GREY),'rm'); ftext(d,(1220,610),'اول یا هم‌رتبه‌ی اول',ft(30,True),c2(GOLD),'rm')
        w.write(fade(im,fio(i,n,10)))
    w.close()

# ---------- scene 6: end ----------
def scene_end(path):
    w=Writer(path); hero=Image.open('../assets/hero.png').convert('RGB').resize((int(H*1100/1500),H)); n=int(4*FPS)
    for i in range(n):
        im=Image.new('RGB',(W,H),NAVY); im.paste(hero,(0,0)); d=ImageDraw.Draw(im)
        ftext(d,(1210,230),'اول بگرد،',ft(66,True),WHITE); ftext(d,(1210,325),'بعد دقیق شو.',ft(66,True),TEAL)
        ftext(d,(1210,450),'پیام لمینگ‌ها به الگوریتم‌ها',ft(34),ICE)
        d.text((1210,560),'Xiao · Cui · Abu Khurma · Castillo — AI Review 2025',font=ft(22),fill=GREY,anchor='ra')
        w.write(fade(im,fio(i,n,10)))
    w.close()

if __name__=='__main__':
    os.makedirs('vid',exist_ok=True)
    which=sys.argv[1:] or ['title','swarm','beh','energy','results','end']
    fn={'title':scene_title,'swarm':scene_swarm,'beh':scene_behaviours,'energy':scene_energy,'results':scene_results,'end':scene_end}
    for k in which: fn[k](f'vid/{k}.mp4'); print('ok',k,flush=True)
