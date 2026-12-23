import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))  # приклади сцен 24.12.2026; фото брались локально з P
from kit import *
P='/home/claude/build/photos/'
S=1080*1.08/938  # photo px -> over-canvas
def tram():
    im=photo(P+'tram.jpg'); f=fog(3); g=grad(.55,.75,(.45,.5)); sn=Snow(120,4,4)
    mk=(np.clip(1-np.abs(np.linspace(0,1,H)-.52)/.3,0,1)*255).astype(np.uint8)[:,None].repeat(W,1)
    t=Layer(); brand(t,'Новини',(255,150,110),credit='фото: Jar.ciurus / CC BY-SA 3.0 pl')
    t.text((60,250),'Трамвай',size=150); t.text((60,370),'раз на 30 хвилин',size=92,fill=YEL)
    t.text((64,1010),'Після 15:00 ці лінії вже не їздять',"bold",42)
    t.bake(); nums=['1','2','3','6','11','13','14','19','22','24']; on=[];off=[]
    for i,n in enumerate(nums):
        x=64+(i%5)*192; y=1050+(i//5)*112
        for lst,bg,fg in((on,(255,213,0),(9,14,30)),(off,(190,40,45),(255,255,255))):
            l=Layer(); l.rr((x,y,x+176,y+94),22,bg); l.text((x+88,y+48),n,size=58,fill=fg,anchor='mm')
            if lst is off: l.d.line((x+28,y+70,x+148,y+24),fill=(255,255,255),width=7)
            lst.append(l.bake())
    def fr(u):
        a=cam(im,u,.05,focus=(.5,.7)); a=addfog(a,f,u,mk,.45)
        k=.75+.25*math.sin(TAU*u*3)
        a=glow(a,128,555,230,(255,220,160),.35*k); a=glow(a,935,650,170,(255,240,210),.3*k)
        # headlight running up the rails
        q=(u*2)%1; X=1080*(.60-.10*q)+0; Y=1350-(1350-870)*ease(q); a=glow(a,X+90*(1-q)**2,Y,60+150*(1-q),(255,240,190),.8*math.sin(math.pi*q))
        a=mul(a,g); a=sn.draw(a,u,.55); paste(a,t)
        for i in range(10):
            s=(u-.18-i*.035)/.05; e=(u-.90)/.06
            v=ease(s)*(1-ease(e)); v=1-v if False else v
            # frame 0 = crossed out; flips to active and back
            w=ease((u-.08-i*.02)/.04)*(1-ease((u-.42-i*.045)/.04))
            paste(a,off[i],op=1-w); paste(a,on[i],dy=-10*math.sin(math.pi*w),op=w)
        return a
    return fr
def camel():
    im=photo(P+'camel.jpg',1.06); h,w=im.shape[:2]; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); K=1080*1.06/938
    cx,cy=150*K,597*K; m=np.exp(-(((xx-cx)/(95*K))**2+((yy-cy)/(34*K))**2)); m2=np.exp(-(((xx-540*K)/(60*K))**2+((yy-470*K)/(70*K))**2))
    g=grad(.35,.85,(.3,.55)); sn=Snow(150,9,7)
    t=Layer(); brand(t,'Батьки',(255,150,185),credit='фото ілюстративне: Roland zh / CC BY-SA 3.0')
    t.text((60,1010),'Верблюд, ослик',size=112); t.text((60,1118),'і кролики. 0 zł',size=112,fill=YEL)
    t.text((62,1190),'Живий вертеп на Wittiga 10',"bold",46); t.text((62,1248),'щодня 8:00–20:00, до 6 січня',"semi",38)
    def bub(s1,s2):
        b=Layer(); b.rr((560,150,1030,350),46,(255,255,255)); b.d.polygon([(610,340),(700,340),(560,430)],fill=(255,255,255))
        b.text((795,225),s1,size=54,fill=NAVY,anchor='mm',maxw=420); b.text((795,290),s2,size=54,fill=NAVY,anchor='mm',maxw=420); return b.bake()
    A,B=bub('Ну і де','ви всі?'),bub('Сіно є.','Чекаю!')
    def fr(u):
        c=math.sin(TAU*u*6); d=math.cos(TAU*u*6); e=math.sin(TAU*u*2)
        mx=xx-m*7*d; my=yy-m*(9+9*c)+m2*0; mx=mx-m2*6*max(0,math.sin(TAU*u*4))**4
        a=cv2.remap(im,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); a=cam(a,u,.04,focus=(.3,.4)); a=mul(a,g); a=sn.draw(a,u,.75); paste(a,t)
        w=ease((u-.46)/.04)*(1-ease((u-.95)/.04)); y=6*math.sin(TAU*u*2)
        paste(a,A,dy=y-20*w,op=1-w); paste(a,B,dy=y+20*(1-w),op=w); return a
    return fr
def shops():
    im=photo(P+'zabka.jpg',1.06); dark=(im*.33).astype(np.uint8); g=grad(.2,.35,(.4,.75))
    t=Layer(); brand(t,'Акції',YEL,credit='фото: Kottot2 / CC0'); t.text((60,215),'4 дні',size=150); t.text((60,325),'без маркетів',size=104,fill=YEL); t.text((64,392),'Żabka? Як пощастить','bold',46)
    t.bake(); days=[('24','чт'),('25','пт'),('26','сб'),('27','нд'),('28','пн')]; base=[];st=[]
    for i,(d,w) in enumerate(days):
        x=60+i*196; l=Layer(); ok=i==4; l.rr((x,1080,x+176,1290),26,(244,246,250) if not ok else (70,190,90)); c=NAVY if not ok else (255,255,255)
        l.text((x+88,1165),d,size=92,fill=c,anchor='mm'); l.text((x+88,1250),w if not ok else 'відкрито',"bold",34,c,anchor='mm',maxw=150); base.append(l.bake())
        if not ok:
            s=Image.new('RGBA',(300,120),(0,0,0,0)); dd=ImageDraw.Draw(s); dd.rounded_rectangle((38,28,262,92),10,fill=(205,25,38,255)); dd.text((150,61),'ЗАКРИТО',font=font('black',42),fill=(255,255,255,255),anchor='mm')
            s=s.resize((234,94),Image.LANCZOS).rotate(9,resample=Image.BICUBIC,expand=True); l=Layer(); l.im.paste(s,(x+88-s.width//2,1182-s.height//2+68),s); st.append(l.bake())
    fl=[0,0,0,0]
    def lit(u):
        q=u*180
        for a0,b0 in((8,10),(13,17),(20,21),(96,99),(103,104),(160,166)): 
            if a0<=q<b0: return .12
        return .92+.08*math.sin(TAU*u*5)
    def fr(u):
        k=lit(u); a=cv2.addWeighted(im,k,dark,1-k,0); a=cam(a,u,.05,focus=(.6,.5)); a=glow(a,745,625,330,(40,150,50),.35*k); a=mul(a,g); paste(a,t)
        for b in base: paste(a,b)
        for i,s in enumerate(st):
            q=(u-.12-i*.09)/.03; out=ease((u-.03)/.03)*(1 if u<.12+i*.09 else 0)
            if u<.03: paste(a,s)
            elif u<.06: paste(a,s,op=1-(u-.03)/.03)
            elif q>0:
                sh=(1-min(q,1)); paste(a,s,dy=-70*sh,op=min(1,q*1.5))
        return a
    return fr
def tunnel():
    im=photo(P+'tunnel.jpg',1.06); h,w=im.shape[:2]; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); K=1080*1.06/938
    # water area: everything above/outside the floor and people
    msk=np.zeros((h,w),np.uint8); poly=(np.array([[0,0],[938,0],[938,900],[890,900],[620,660],[620,500],[250,500],[230,690],[0,860]])*K).astype(int); cv2.fillPoly(msk,[poly],255); cv2.rectangle(msk,(int(340*K),int(470*K)),(int(625*K),int(700*K)),0,-1)
    msk=cv2.GaussianBlur(msk,(0,0),28).astype(np.float32)/255; g=grad(.72,.8,(.4,.5)); f=fog(8)
    r=np.random.default_rng(5); bb=[(r.random()*W,r.random(),1+r.integers(0,2),r.random()*7+3,r.random()*TAU) for _ in range(38)]
    t=Layer(); brand(t,'Відпочинок',(170,220,110),credit='фото: Lower Silesia / CC BY-SA 4.0'); t.text((60,220),'Не все зачинено',size=118); t.text((62,290),'Куди піти 25 і 26 грудня',"bold",50,YEL); t.bake()
    rows=[('Zoo й Африкаріум','9:00–15:00'),('Sky Tower, 49 поверх','12:00–18:00'),('Kolejkowo','з 10:00'),('Ковзанка Tarczyński Arena','12:00–22:00')]; rows[1]=('Тераса Sky Tower','12:00–18:00'); R=[];B=[]
    for i,(a,b) in enumerate(rows):
        y=850+i*108
        for lst,bg,fg in((R,(9,20,40,215),WHITE),(B,(255,213,0,255),NAVY)):
            l=Layer(); l.rr((56,y,1024,y+92),24,bg); l.text((90,y+47),a,"bold",44,fg,anchor='lm',maxw=590); l.text((992,y+47),b,"black",44,fg,anchor='rm'); lst.append(l.bake())
    def fr(u):
        dx=7*np.sin(yy/46+TAU*u*2)+4*np.sin(xx/70-TAU*u*3); dy=5*np.sin(xx/52+TAU*u*2)
        a=cv2.remap(im,xx+dx*msk,yy+dy*msk,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); a=cam(a,u,.07,focus=(.5,.5)); a=addfog(a,f,u,None,.10)
        ov=a.copy()
        for x,y,v,rr,ph in bb:
            Y=H-((y+u*v)%1)*(H+60)+30; X=x+14*math.sin(TAU*u*2+ph); cv2.circle(ov,(int(X*8),int(Y*8)),int(rr*8),(255,245,225),2,cv2.LINE_AA,3)
        a=cv2.addWeighted(ov,.65,a,.35,0); a=mul(a,g); paste(a,t)
        for i in range(4):
            c=(u*4-i-.0)%4; w=ease(c/.12)*(1-ease((c-.9)/.12)) if c<1.1 else 0
            if i==0: w=max(w,ease((u-.97)/.03)) if u>.97 else w if u>.03 else 1
            paste(a,R[i]); paste(a,B[i],op=w)
        return a
    return fr
def moon():
    im=photo(P+'ostrow.jpg',1.0); m=cv2.imread(P+'moon.jpg'); K=W/938
    m=m[594-466:594+466,470-466:470+466]; R=165; m=cv2.resize(m,(2*R,2*R),interpolation=cv2.INTER_AREA)
    yy,xx=np.mgrid[0:2*R,0:2*R]; al=np.clip((R*.985-np.hypot(xx-R,yy-R))/2.5,0,1).astype(np.float32); warm=np.array([.62,.85,1.0],np.float32); cold=np.array([1.0,.99,.96],np.float32)
    # sky mask
    sky=np.zeros((H,W),np.uint8); pts=np.array([[0,0],[938,0],[938,560],[800,640],[772,440],[620,415],[600,610],[525,690],[485,695],[410,700],[395,650],[375,655],[370,705],[300,705],[300,640],[275,480],[250,640],[240,770],[0,690]])*K; cv2.fillPoly(sky,[pts.astype(int)],255); sky=cv2.GaussianBlur(sky,(0,0),2.2).astype(np.float32)/255
    im=cv2.convertScaleAbs(im,alpha=1.12,beta=0); g=grad(.35,.55,(.3,.72)); rs=np.random.default_rng(2); st=[(rs.random()*W,rs.random()*620,rs.random()*TAU,1+rs.random()*1.6) for _ in range(70)]
    t=Layer(); brand(t,'Вроцлав',YEL,credit='колаж; фото: Mmaatt9933 / CC BY-SA 3.0, hedera.baltica / CC BY-SA 2.0'); t.text((56,276),'16:25',size=190); t.text((64,344),'перша зірка над Вроцлавом',"bold",47,YEL)
    t.text((64,1210),'І повня, якої на Святвечір',"bold",50); t.text((64,1272),'не буде до 2159 року',"bold",50,YEL); t.bake(); ry=(np.arange(H)[:,None]+0*np.arange(W)).astype(np.float32); rx=(np.arange(W)[None,:]+0*np.arange(H)[:,None]).astype(np.float32); wm=np.clip((ry-1215*1)/60,0,1); wm=np.clip((ry-1190)/50,0,1)
    def fr(u):
        # frame 0: moon already high; sinks behind haze is hidden by a slow dip, then rises
        p=(1+math.cos(TAU*u))/2; p=ease(p); cx=505+20*(1-p); cy=940-(940-575)*p
        a=im.astype(np.float32); x0,y0=int(cx-R),int(cy-R); fx,fy=cx-R-x0,cy-R-y0; M=np.float32([[1,0,fx],[0,1,fy]])
        mm=cv2.warpAffine(m,M,(2*R,2*R)).astype(np.float32); ma=cv2.warpAffine(al,M,(2*R,2*R)); col=warm*(1-p)+cold*p
        # glow
        q=cv2.resize
        X0,Y0,X1,Y1=0,250,W,1000; gy,gx=np.mgrid[Y0:Y1:4,X0:X1:4]; gl=np.exp(-np.hypot(gx-cx,gy-cy)/170).astype(np.float32); gl=cv2.resize(gl,(X1-X0,Y1-Y0)); a[Y0:Y1,X0:X1]+=(gl*sky[Y0:Y1,X0:X1])[...,None]*np.array([95,100,105],np.float32)*(.5+.5*p)*(col)
        sk=(ma*sky[y0:y0+2*R,x0:x0+2*R])[...,None]; roi=a[y0:y0+2*R,x0:x0+2*R]; roi[:]=roi*(1-sk)+np.minimum(255,mm*1.35*col)*sk
        a=np.clip(a,0,255).astype(np.uint8)
        for x,y,ph,r in st:
            if sky[int(y),int(x)]>.9 and abs(x-cx)+abs(y-cy)>260: 
                b=.35+.65*(.5+.5*math.sin(TAU*u*2+ph)); a=glow(a,x,y,3+r*2.6,(255,250,235),b)
        k=.6+.4*math.sin(TAU*u*3+1.57); a=glow(a,880,300,70,(255,245,215),.8*k); 
        for dx,dy in((1,0),(0,1)):
            L=int(34*k)+14; cv2.line(a,(880-dx*L,300-dy*L),(880+dx*L,300+dy*L),(225,245,255),2,cv2.LINE_AA)
        cv2.circle(a,(880,300),6,(245,252,255),-1,cv2.LINE_AA)
        w=5*np.sin(ry/7+TAU*u*4)*wm; a=cv2.remap(a,rx+w.astype(np.float32),ry,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
        a=mul(a,g); return paste(a,t)
    return fr
def rate():
    G=(13,44,46); t=Layer(); brand(t,'Робота',(93,220,175)); t.text((60,230),'Із 1 січня',size=120); t.text((60,330),'година дорожча',size=104,fill=(93,220,175)); t.text((64,1000),'мінімум за годину, брутто',"bold",48); t.text((64,1066),'umowa zlecenie',"semi",40,(180,215,210)); t.rr((56,1130,1024,1270),30,(23,71,74)); t.text((90,1200),'Повна ставка:',"bold",44,anchor='lm'); t.text((990,1200),'4806 → 4950 zł',"black",56,YEL,anchor='rm',maxw=560); t.bake()
    f=font('black',300); cw=205; ch=330; top=520
    def strip(seq):
        im=Image.new('RGB',(cw,ch*len(seq)),(23,71,74)); d=ImageDraw.Draw(im)
        for i,c in enumerate(seq): d.text((cw/2,ch*i+ch/2),str(c),font=f,fill=WHITE,anchor='mm')
        return np.asarray(im)[...,::-1].copy()
    # final digits 32,30 ; from 31,40
    # frame0 = 32,30 ; falls back to 31,40 then rolls up
    seqs=[[3],[1,2],[4,5,6,7,8,9,0,1,2,3],[0]]; xs=[70,295,585,810]; strips=[strip(s) for s in seqs]
    shade=np.ones(ch,np.float32); e=np.linspace(0,1,70); shade[:70]=.35+.65*e; shade[-70:]=.35+.65*e[::-1]; r=np.random.default_rng(3); coins=[(r.random()*W,r.random(),1+int(r.integers(0,2)),16+r.random()*26,r.integers(1,4),r.random()) for _ in range(26)]
    z=Layer(); z.text((520,790),',',size=230); z.bake()
    bg=np.zeros((H,W,3),np.uint8); yy,xx=np.mgrid[0:H,0:W]; v=np.clip(1-np.hypot((xx-540)/900,(yy-690)/900),0,1)[...,None]; bg[:]=(np.array(G[::-1])*(.55+.9*v)).astype(np.uint8)
    def fr(u):
        a=bg.copy()
        for x,y,sp,rr,tw,ph in coins:
            Y=((y+u*sp)%1)*(H+120)-60; c=abs(math.cos(TAU*(u*tw+ph)/1)); wd=max(2,rr*c); dim=.2+.3*(rr/42); col=tuple(int(q*dim) for q in (40,190,245)); 
            cv2.ellipse(a,((x,Y),(2*wd,2*rr),0),col,-1,cv2.LINE_AA); cv2.ellipse(a,((x,Y),(1.45*wd,1.45*rr),0),tuple(int(q*.8) for q in col),2,cv2.LINE_AA)
        p=1-ease((u-.10)/.10) if u<.32 else ease((u-.32)/.30); p=1 if u<.1 else p
        for x,s,sq in zip(xs,strips,seqs):
            n=len(sq)-1; o=int(p*n*ch); w=s[o:o+ch]; a[top:top+ch,x:x+cw]=(w*shade[:,None,None]).astype(np.uint8)
        k=ease((u-.60)/.04)*(1-ease((u-.72)/.1)); a=glow(a,540,685,620,(255,213,0),.35*k); paste(a,z); return paste(a,t)
    return fr
def ai():
    t=Layer(); brand(t,'AI & Tech',(127,184,240)); t.text((60,215),'Привітай шефа',size=122); t.text((60,315),'польською за 20 секунд',size=78,fill=(127,184,240)); t.bake()
    bg=np.zeros((H,W,3),np.uint8); yy,xx=np.mgrid[0:H,0:W]; v=np.clip(1-np.hypot((xx-850)/900,(yy-250)/1100),0,1)[...,None]; bg[:]=(np.array([58,38,18])*(.55+1.1*v)).astype(np.uint8)
    q=['Напиши шефу коротке привітання','з Різдвом польською. Тепло,','без пафосу, 2 речення.']; an=['Szefie, wesołych Świąt!','Dużo spokoju, odpoczynku','i ani jednego telefonu','z pracy. 🎄'.replace(' 🎄','')]
    def panel(nq,na,cur):
        l=Layer(); l.rr((150,390,1024,660),40,(47,107,255)); y=458
        left=nq
        for s in q: l.text((190,y+16),s[:max(0,left)],"semi",43,anchor='ls'); left-=len(s); y+=70
        if nq>0 or True:
            l.rr((56,710,960,1120),40,(27,53,80)); l.text((96,775),'Szef przeczyta to:'if False else 'Готово:',"semi",34,(127,184,240)); y=850; left=na
            for s in an:
                l.text((96,y),s[:max(0,left)],"black",58,WHITE,maxw=830); 
                if cur and 0<=left<=len(s) and na<sum(map(len,an)): 
                    w=fit(s,"black",58,830).getlength(s[:max(0,left)]); l.d.rectangle((96+w+6,y-46,96+w+12,y+8),fill=YEL)
                left-=len(s); y+=72
        l.rr((56,1170,1024,1282),32,(255,213,0)); l.text((540,1227),'Готовий запит — у пості',"black",50,NAVY,anchor='mm'); return l.bake()
    NQ,NA=sum(map(len,q)),sum(map(len,an)); cache={}
    fl=fog(12)
    def fr(u):
        if u<.12: a,b=NQ,NA
        elif u<.16: a,b=0,0
        elif u<.5: a,b=int(NQ*(u-.16)/.32),0
        elif u<.56: a,b=NQ,0
        else: a,b=NQ,int(NA*min(1,(u-.56)/.3))
        a=min(a,NQ); key=(a,b); 
        if key not in cache: cache.clear(); cache[key]=panel(a,b,True)
        im=addfog(bg.copy(),fl,u,None,.06); paste(im,t); paste(im,cache[key]); return im
    return fr
def borscht():
    im=photo(P+'borscht.jpg',1.06); f=fog(21); f2=fog(22); g=grad(.7,.75,(.25,.5)); h,w=im.shape[:2]; yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
    t=Layer(); brand(t,'Вроцлав',YEL,credit='фото: Michał Lech / CC0'); t.text((60,1050),'З вушками',size=140); t.text((60,1180),'чи з пампушкою?',size=112,fill=YEL); t.text((64,1252),'Голосуй нижче',"bold",46); t.bake()
    def fr(u):
        d=5*np.sin(yy/60+TAU*u)+4*np.sin(xx/80-TAU*u*2); a=cv2.remap(im,xx+d,yy+d*.6,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); a=cam(a,u,.08,focus=(.4,.4)); 
        for ff,tn,dy,o in((f,1,2,.34),(f2,-1,2,.2)): a=addfog(a,ff,u,None,o,dy,tn)
        a=mul(a,g); return paste(a,t)
    return fr

# --- друга частина: концерт і панорама міста ---
def concert():
    im=photo(P+'concert.jpg',1.08); K=im.shape[1]/938; h,w=im.shape[:2]; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); g=grad(.62,.8,(.36,.55)); f=fog(31)
    crowd=np.clip((yy-860*K)/(60*K),0,1); lamps=[(60,352),(170,350),(284,348),(396,346),(513,343),(627,342),(745,340),(863,338)]
    t=Layer(); brand(t,'Новини',(255,190,120),credit='фото ілюстративне: PinkBeachPlanet / CC BY-SA 4.0'); t.text((60,235),'Новий рік',size=150); t.text((60,345),'на площі. 0 zł',size=112,fill=YEL)
    t.text((64,1130),'31 грудня, Plac Wolności',"bold",54); t.text((64,1200),'вхід із 18:00, старт о 19:45',"bold",54,YEL); t.bake()
    def fr(u):
        beat=(u*12)%1; b=math.exp(-4*beat); dy=crowd*(7*np.sin(TAU*u*12+xx/70).astype(np.float32)); a=cv2.remap(im,xx,yy+dy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); a=cam(a,u,.07,focus=(.5,.6))
        lay=np.zeros((H//4,W//4,3),np.uint8)
        for i,(x,y) in enumerate(lamps):
            an=math.sin(TAU*u*2+i*.8)*.55; x0,y0=x*1080/938/4,y*1080/938/4; L=260; c=(255,120,200) if i%2 else (60,200,255); q=.35+.4*b if i%3==int(u*12)%3 else .16
            p=np.array([[x0,y0],[x0+L*math.sin(an-.05),y0+L*math.cos(an-.05)],[x0+L*math.sin(an+.05),y0+L*math.cos(an+.05)]]); ov=np.zeros_like(lay); cv2.fillPoly(ov,[p.astype(np.int32)],tuple(int(v*q) for v in c),cv2.LINE_AA); lay=cv2.add(lay,ov)
        lay=cv2.GaussianBlur(lay,(0,0),4); a=cv2.add(a,cv2.resize(lay,(W,H))); a=addfog(a,f,u,None,.10); a=mul(a,g)
        return paste(a,t)
    return fr
def sky():
    im=photo(P+'sky.jpg',1.08); g=grad(.35,.8,(.36,.5)); K=im.shape[1]/938; gray=im.max(2); r=np.random.default_rng(4)
    ys,xs=np.where((gray>235)&(np.arange(im.shape[0])[:,None]>585*K)); idx=r.choice(len(ys),90,replace=False); li=[(xs[i],ys[i],r.random()*TAU,int(r.integers(1,5))) for i in idx]
    t=Layer(); brand(t,'Відпочинок',(255,255,255),credit='фото: Michu17 / CC BY 3.0'); t.text((60,220),'Не все зачинено',size=118); t.text((62,292),'Куди вийти 25 і 26 грудня',"bold",52,YEL); t.bake()
    rows=[('Тераса Sky Tower','12:00–18:00'),('Ковзанка Tarczyński Arena','12:00–22:00'),('Muzeum Śląska Wrocław','10:00–18:00')]; R=[];B=[]
    for i,(a,b) in enumerate(rows):
        y=925+i*112
        for lst,bg,fg in((R,(9,20,40,225),WHITE),(B,(255,213,0,255),NAVY)):
            l=Layer(); l.rr((56,y,1024,y+96),24,bg); l.text((90,y+49),a,"bold",44,fg,anchor='lm',maxw=590); l.text((992,y+49),b,"black",44,fg,anchor='rm'); lst.append(l.bake())
    def fr(u):
        a=im.copy()
        for x,y,ph,k in li:
            q=max(0,math.sin(TAU*u*k+ph))**3; rr=int(16*K); y0,y1,x0,x1=max(0,y-rr),y+rr,max(0,x-rr),x+rr; s=a[y0:y1,x0:x1]
            if s.size: 
                gy,gx=np.mgrid[y0:y0+s.shape[0],x0:x0+s.shape[1]]; m=np.exp(-((gx-x)**2+(gy-y)**2)/(2*(5*K)**2))*150*q; s[:]=cv2.add(s,(m[...,None]*np.array([.6,.85,1.])).astype(np.uint8))
        a=cam(a,u,.07,px=14); a=mul(a,g); paste(a,t)
        for i in range(3):
            c=u*3-i; w=ease(c/.1)*(1-ease((c-.92)/.1)) if c<1.1 else 0
            if i==0: w=1 if u<=.03 else max(w,ease((u-.97)/.03))
            paste(a,R[i]); paste(a,B[i],op=w)
        return a
    return fr
SC=dict(tram=tram,camel=camel,shops=shops,tunnel=tunnel,moon=moon,rate=rate,ai=ai,borscht=borscht,concert=concert,sky=sky)
if __name__=='__main__':
    mode,names=sys.argv[1],sys.argv[2:] or list(SC)
    for n in names:
        fr=SC[n]()
        if mode=='still': cv2.imwrite(f'st_{n}.jpg',np.hstack([cv2.resize(fr(u),(432,540),interpolation=cv2.INTER_AREA) for u in(0,.22,.5,.8)]))
        else: render(fr,f'out_{n}.mp4',6)
        print(n,flush=True)
