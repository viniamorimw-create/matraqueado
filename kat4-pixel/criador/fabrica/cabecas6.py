"""Cabeças v6: todas partem da folha de modelo do Vinicius (região + luz), trocando orelha, focinho, pelagem e manchas."""
from modelo import *
from pincel import *
from math import sin,cos,pi,radians
from PIL import ImageDraw
NADA,PELO,CLARO,MANCHA,ROSA,LINHA,METAL=range(7);RAMPA=[None,'pelo','claro','mancha','rosa',None,'metal']
SH=XF.shape
def poli(pts,sub=1):
    im=Image.new('L',(SH[1],SH[0]));ImageDraw.Draw(im).polygon([((x+57.5)*K,(y+67.5)*K) for x,y in pts],fill=1);return np.array(im)>0
_rs=np.random.RandomState(3)
def ruido(sy,sx,sem): 
    g=ndi.gaussian_filter(np.random.RandomState(sem).rand(700,900),(sy,sx),mode='wrap');return (g-g.mean())/g.std()
RU=ruido(14,1.6,1);RV=ruido(9,3.2,4)
def fios(cx,cy,g=RU,kt=88,kr=4.2):
    "riscos de pelo que saem de um centro (focinho) pra fora"
    th=np.arctan2(YF-cy,XF-cx);r=np.hypot(XF-cx,YF-cy);return g[(r*kr).astype(int)%700,((th+pi)*kt).astype(int)%900]
FR={'f':fios(0,-12),'c':fios(0,-44,kt=120),'d':fios(18,-12)}
FV={'f':fios(0,-12,RV,70,3),'c':fios(0,-44,RV,90,3),'d':fios(18,-12,RV,70,3)}
class Cam:
    def __init__(s): s.r=np.zeros(SH,int);s.t=np.zeros(SH)
    def poe(s,m,r,t,linha=True,lw=4.4):
        t=np.broadcast_to(t,SH);rr=np.where(m,r,0) if np.isscalar(r) else np.where(m,r,0)
        s.r[m]=rr[m];s.t[m]=t[m]
        if linha: d=ndi.distance_transform_edt(m);s.r[m&(d<=lw)]=LINHA
    def cola(s,o,m=None):
        m=(o.r>0) if m is None else m;s.r[m]=o.r[m];s.t[m]=o.t[m]
def leve(x,y,rx,ry):
    nx,ny=(XF-x)/rx,(YF-y)/ry;z=np.sqrt(np.clip(1-nx**2-ny**2,.03,1));return np.clip(nx*-.40+ny*-.58+z*.70,0,1)
@lru_cache(None)
def base_ref(v):
    """cabeça da folha: região, luz e máscaras das orelhas, já sem olho, nariz, boca e bigodes"""
    a,m,L,reg=cabeca_ref(v);verm=(a[...,0]>120)&(a[...,1]<75)
    if v=='f': m=m&(YF<np.where(np.abs(XF)<9.3,3.2-np.abs(XF)*.12,-.3))&~ndi.binary_dilation(verm&(YF>-3),np.ones((7,7)))
    elif v=='c': m=m&(YF<-.2)
    else: m=m&(YF<np.where(XF>10,.5,-.1))&~(verm&(YF>-4)&(YF<5))
    m=ndi.binary_opening(m,np.ones((7,7)));m=ndi.binary_fill_holes(m);lb,n=ndi.label(m);m=lb==(1+np.argmax(ndi.sum(m,lb,range(1,n+1))))
    tira=np.zeros(SH,bool)
    if v=='f':
        for l in(-1,1): tira|=(el(l*7.9,-15.2,6.9,5.2)<1)|((np.abs(XF*l-10)<5.5)&(YF>-20)&(YF<-10.5))
        tira|=(el(0,-9.6,3.9,3.1)<1)|((np.abs(XF)<5)&(YF>-7.4)&(YF<-2.6))
        for l in(-1,1): tira|=poli([(l*3.9,-20),(l*6,-20.5),(l*18,-25),(l*15,-30),(l*9,-29)])&(reg==2)
        for l in(-1,1): tira|=(np.abs(XF*l-15)<7)&(YF>-12.5)&(YF<-7.5)
    if v=='d':
        tira|=(el(14.7,-15.2,5.6,5)<1)|((XF>8)&(YF<-19)&(YF>-31)&(reg==2)&(XF<17.6))|((XF>13)&(YF>-6)&(YF<-2.5))|((XF>6)&(XF<17)&(YF>-11)&(YF<-6.5)&(reg==2))
    if v=='c': pass
    r=np.where(m,reg,0);cla=(r==2)
    bom=m&~tira&(r!=5)&(r>0);ix=ndi.distance_transform_edt(~bom,return_distances=False,return_indices=True)
    Ls=ndi.median_filter(L,5);r2=np.where(tira&m,reg[ix[0],ix[1]],r);L2=np.where(tira&m,Ls[ix[0],ix[1]],Ls)
    return m,r2,L2
def orelhas_ref(v):
    m,r,L=base_ref(v)
    if v=='f': E=[m&poli([(l*6.6,-35),(l*7.4,-29.8),(l*9.4,-26.5),(l*13,-23),(l*17.3,-20.5),(l*21,-21.5),(l*23,-36),(l*25,-54),(l*12,-54)]) for l in(-1,1)]
    elif v=='c': E=[m&poli([(l*5.9,-36),(l*6.4,-30),(l*9,-26),(l*14,-22.6),(l*19,-21),(l*21.5,-24),(l*23,-40),(l*22,-55),(l*12,-53)]) for l in(-1,1)]
    else: E=[m&poli([(5,-37),(9,-29.6),(14.5,-27.4),(17,-40),(15,-54),(8,-44)]),m&poli([(-9.3,-36),(-9,-22),(-6,-17.8),(-2.6,-17.6),(0,-21.5),(4.5,-27),(8.4,-31),(7.6,-43),(6,-55),(-1,-50)])]
    return E # perfil: [de trás, da frente]
def luz_ref(r,L): 
    t=np.zeros(SH);t[r==1]=((L-27)/88)[r==1];t[r==2]=((L-95)/142)[r==2];t[r==4]=((L-62)/100)[r==4];return np.clip(t,0,.999)
def ctr(v): return dict(f=(0,-17.5,21.5,18.5),c=(0,-17.5,21.5,18.5),d=(0,-18,21,18.5))[v]
@lru_cache(None)
def cranio(v,tufo,larg):
    """máscara da cabeça sem orelha. tufo 1 = pelo comprido da folha, 0 = pelo curto"""
    m,_,_=base_ref(v);e=np.zeros(SH,bool)
    for o in orelhas_ref(v): e|=ndi.binary_dilation(o,np.ones((3,3)))
    cx,cy,rx,ry=ctr(v);b=(m&~e)|((((XF-cx)/rx)**2+((YF-cy)/ry)**2<1)&(YF<-14))
    if v=='d': b|=(((XF+1)/20.5)**2+((YF+18)/18)**2<1)&(YF<-11)
    b=ndi.binary_fill_holes(b)
    liso=abre(fechaF(np.pad(b,60),16),40)[60:-60,60:-60];liso&=((np.abs(XF-(0 if v!='d' else 1))/21.6)**2.6+(np.abs(YF+17)/19.2)**2.6)<1;liso&=(np.abs(XF)<21.5-np.clip(YF+11,0,20)**2*.042) if v!='d' else (XF>-20.5+np.clip(YF+13,0,20)**2*.062)
    b=b if v=='c' or tufo>=.5 else b
    if tufo<=0: b=liso
    elif tufo<1:
        d=ndi.distance_transform_edt(~liso);b=b&(d<tufo*26)|liso
    if v=='d' and tufo>=.5: b&=XF>-24+np.clip(YF+9,0,20)**2*.11+FR[v]*.9
    if larg!=1:
        ix=np.clip(np.rint((XF/larg+57.5)*K-.5).astype(int),0,SH[1]-1);b=b[np.arange(SH[0])[:,None],ix]
    return b
def abre(m,r):
    a=ndi.distance_transform_edt(m)>r;return ndi.distance_transform_edt(~a)<=r
def fechaF(m,r): return ~abre(~m,r)
def disco(r): y,x=np.mgrid[-r:r+1,-r:r+1];return x*x+y*y<=r*r
def muda(o,piv,sx=1,sy=1,rot=0,to=None):
    "gira/estica uma camada em volta de um ponto"
    to=to or piv;X,Y=XF-to[0],YF-to[1];c,s=cos(rot),sin(rot);x=(X*c+Y*s)/sx+piv[0];y=(-X*s+Y*c)/sy+piv[1]
    ix=np.rint((x+57.5)*K-.5).astype(int);iy=np.rint((y+67.5)*K-.5).astype(int);ok=(ix>=0)&(ix<SH[1])&(iy>=0)&(iy<SH[0]);n=Cam();n.r[ok]=o.r[iy[ok],ix[ok]];n.t[ok]=o.t[iy[ok],ix[ok]];return n
def mecha(c,x,y,ang,comp,lg,r,t,linha=True):
    "uma mecha de pelo: gota com a ponta virada"
    ca,sa=cos(ang),sin(ang);u=(XF-x)*ca+(YF-y)*sa;w=-(XF-x)*sa+(YF-y)*ca-np.clip(u/comp,0,1)**2*lg*.35
    k=np.clip(u/comp,0,1);m=(u>-lg*.6)&(u<comp)&(np.abs(w)<lg*np.sqrt(np.clip(1-k,0,1))*np.where(u<0,np.sqrt(np.clip(1-(u/(lg*.6))**2,0,1)),1))
    c.poe(m,r,t+.16*(w<-.1*lg)-.10*(w>.45*lg),linha,3.2);return m
def orelha(tipo,v,lado,P):
    """camada de uma orelha. lado -1/1; no perfil -1 = a de trás"""
    c=Cam();mk=MANCHA if P.get('orm') else PELO;k=0 if lado<0 else 1;esc=.13 if v=='d' and lado<0 else 0
    if tipo in('longa',):
        pts=[(7.5,-31),(9.5,-44),(13,-58)] if v!='d' else ([(-1,-31),(-3.5,-44),(-9,-57)] if k else [(6,-32),(4.5,-45),(0,-58)]);rs=[4.6,6.2,4.2];L_=lado if v!='d' else 1
        def cap(f,dx=0):
            b=np.full(SH,9.);N=np.zeros(SH)
            for i in range(2):
                (x0,y0),(x1,y1)=pts[i],pts[i+1];x0=(x0+dx)*L_;x1=(x1+dx)*L_;a_,e_=x1-x0,y1-y0;q=np.clip(((XF-x0)*a_+(YF-y0)*e_)/(a_*a_+e_*e_),0,1);ra=(rs[i]+(rs[i+1]-rs[i])*q)*f;ex=XF-x0-q*a_;d=np.hypot(ex,YF-y0-q*e_)/ra;m=d<b;b=np.where(m,d,b);N=np.where(m,-ex/ra,N)
            return b,N
        b,N=cap(1);c.poe(b<1,mk,.50+N*.22+FR[v]*.03-esc)
        if v=='f' or k and v=='d':
            b,N=cap(.56,.3);q=(b<1)&(YF<-33);c.poe(q,ROSA,.52+N*.2+(YF+46)*-.008,False)
        return c
    if tipo in('gato',):
        m,r,L=base_ref(v);e=orelhas_ref(v)[k];o=Cam();t=luz_ref(r,L);r_=r.copy()
        if P.get('dent')=='claro': s=(r==4);r_[s]=2;t[s]=t[s]*.55+.05
        pel=(r==1);t2=np.clip(.44+(t-.30)*.9+FR[v]*.03-(XF*lado*.004 if v!='d' else 0),0,.99)
        o.poe(e,r_,np.where(pel,t2,t)-esc,False);b=ndi.distance_transform_edt(e);o.r[e&(b<=4)]=LINHA
        if mk==MANCHA and not P.get('soponta'): o.r[o.r==PELO]=MANCHA
        sx,sy,rot,dx,dy=P.get('oe',(1,1,0,0,0));L_=lado if v!='d' else 1
        pv=(lado*14.5,-25) if v!='d' else ((11,-29) if lado<0 else (0,-24))
        if tipo=='longa': sx,sy,rot,dx,dy=(.62,1.22,-.30,-4.0,-4) if v!='d' else (.72,1.2,-.38,-3 if lado>0 else -7,-4)
        o=muda(o,pv,sx,sy,rot*L_,(pv[0]+dx*L_,pv[1]+dy))
        if P.get('soponta'): q=(o.r==PELO)&(YF<P['soponta']+FR[v]*.7);o.r[q]=MANCHA
        return o
    if tipo in('redonda','rato','mini'):
        cx,cy,rx,ry={'redonda':(15.6,-34.5,8.2,8.2),'rato':(19,-37.5,11.6,12),'mini':(14,-35.5,4.8,5.4)}[tipo]
        if v=='d': cx,cy,rx={'redonda':(-3.5 if k else 8.5,-35,7.4),'rato':(-4 if k else 9,-38.5,9.8),'mini':(-4 if k else 6,-35.5,4.4)}[tipo]
        else: cx*=lado
        m=el(cx,cy,rx,ry)<1+FR[v]*.018;c.poe(m,mk,leve(cx,cy,rx*1.15,ry*1.15)*.62+.12+FR[v]*.035-esc)
        if v=='f' or (v=='d' and k):
            mi=el(cx-(.6*lado if v!='d' else -.6),cy+1.1,rx*.60,ry*.64)<1;c.poe(mi,ROSA if P.get('dent')!='claro' else CLARO,.66-(YF-cy)*.0-np.clip(-(YF-cy)/ry,0,1)*.42,False)
            if tipo!='mini':
                for j,(a,q) in enumerate(((-.9,.9),(-1.25,1.15),(-1.6,1.25),(-1.95,1.1))): mecha(c,cx+(j-1.5)*rx*.24,cy+ry*.72,a+(0 if lado<0 else 0),ry*q*.85,rx*.15,CLARO,.62+j%2*.12,False)
        return c
    if tipo in('caida','salsicha'):
        if v=='d' and not k: return c
        lo=tipo=='salsicha'
        pts=[(12.5,-34),(20,-32),(24.5,-22),(25,-10 if lo else -15)];rs=[3.6,6.2,7.0,6.4 if lo else 5]
        if v=='d': pts=[(-1.5,-33.5),(-5.5,-28),(-7.5,-19),(-7,-8 if lo else -13)];rs=[4,6.6,7.6,6.8 if lo else 5.6]
        if v=='d':lado=1
        best=np.full(SH,9.);N=np.zeros(SH);U=np.zeros(SH)
        for i in range(3):
            (x0,y0),(x1,y1)=pts[i],pts[i+1];x0*=lado;x1*=lado;dx,dy=x1-x0,y1-y0;q=np.clip(((XF-x0)*dx+(YF-y0)*dy)/(dx*dx+dy*dy),0,1);r=rs[i]+(rs[i+1]-rs[i])*q;ex,ey=XF-x0-q*dx,YF-y0-q*dy;d=np.hypot(ex,ey)/r
            b=d<best;best=np.where(b,d,best);N=np.where(b,(-ex*.5-ey*.35)/r,N);U=np.where(b,(i+q)/3,U)
        st=RU[(YF*3.4+XF*lado*1.2+300).astype(int)%700,((XF*lado-YF*.18)*17+2000).astype(int)%900]
        c.poe(best<1,mk,.44+N*.34+st*.055-U*.05+np.exp(-((U-.3)/.12)**2)*.10);return c
    if tipo=='meia':
        L_=lado if v!='d' else 1;X=0 if v!='d' else (-8.5 if k else 3.5)
        q=lambda p:poli([(L_*x+X if v!='d' else x+X,y) for x,y in p])
        a=q([(5.5,-32),(9,-42),(15,-46),(21,-41),(22,-26),(12,-26)]) if v!='d' else q([(-1,-28),(1,-41),(7,-46),(12,-40),(13,-30),(6,-26)])
        c.poe(a,PELO,.46+FR[v]*.05-esc)
        b=q([(11,-45.5),(16,-47),(22,-43),(28.5,-33.5),(27,-30),(22,-30.5),(15,-37)]) if v!='d' else q([(3,-45.5),(8,-47),(14,-42),(18,-34.5),(15.5,-31.5),(8,-36)])
        c.poe(b,mk,.60+(YF+38)*-.022+FR[v]*.05-esc);return c
    if tipo=='penacho':
        for j,(a,cp,lg,co) in enumerate(((.62,13,4.6,MANCHA),(.34,19,5.4,PELO))):
            x,y=(lado*(14.5-j*1.5),-28) if v!='d' else ((-3 if k else 8)-j*1.,-29);mecha(c,x,y,-pi/2+(lado if v!='d' else -.7)*a,cp,lg,co,.52-esc,True)
        return c
def marca(tipo,v,tufo):
    """regiões de cor desenhadas na cabeça (com a borda serrilhada pelo pelo)"""
    X,Y=XF,YF;w=FR[v]*.055+FV[v]*.03;M={};ax=np.abs(X)
    E=lambda x,y,rx,ry:el(x,y,rx,ry)+w*1.5<1
    F=lambda x,y,rx,ry:(np.hypot((ax-x)/rx,(Y-y)/ry)+w*1.5)<1
    if v=='f':
        foc=E(0,-5.6,9.6,8.2)
        if tipo in('focinho','tigre','pinta','leao','salsicha','coelho','urso'): M[CLARO]=foc
        if tipo=='urso': M[CLARO]=E(0,-6.5,10.4,7.6)
        if tipo=='raposa' or tipo=='lobo': M[CLARO]=foc|F(13,-5,13,7.6)
        if tipo=='lobo': M[CLARO]|=F(8.5,-22,3.4,1.7);M[MANCHA]=(ax<3.2+w*8)&(Y<-21)|F(15,-33,11,6)&(Y<-29)
        if tipo=='salsicha': M[CLARO]=E(0,-5,8.4,6.4)|F(7.8,-22.4,2.5,1.7)
        if tipo=='mascara': M[CLARO]=E(0,-6.2,9,6.4)|F(13,-7,11.5,6.2)|F(10,-21,10.5,4.6);M[MANCHA]=(np.hypot((ax-9.5)/9.4,(Y+15-(ax-9)*.14)/5.3)+w)<1;M[PELO]=(ax<2.6+w*5)&(Y<-17)
        if tipo=='panda': M[MANCHA]=(np.hypot((ax-8.6+(Y+15)*.25)/6.0,(Y+14.6)/6.8)+w)<1
        if tipo=='siames': M[MANCHA]=(np.hypot(X/15,(Y+10.5)/12)+w*1.3)<1
        if tipo=='tigre':
            M[MANCHA]=((ax<1.3)|(np.abs(ax-4.8-(Y+28)*.12)<1.35))&(Y<-23+w*14-ax*.3)&(Y>-35)|(ax>12.5+w*9)&(np.abs(((Y+ax*.42+30)%6.6)-3.3)<1.25)&(Y>-24)&(Y<-5)
        if tipo=='pinta': M[MANCHA]=rosetas(v)&(el(0,-7,10.5,8.5)>1)&(np.hypot((ax-8)/7.5,(Y+15)/5.6)>1)
        if tipo=='tricolor': M[MANCHA]=(X<-2+w*16)&(Y<-13+w*14)&(X>-30)
        if tipo=='coruja': M[CLARO]=F(8.2,-15,9.0,9.6);M[MANCHA]=F(8.2,-15,11.2,11.8)&~M[CLARO]
        if tipo=='capivara': M[MANCHA]=E(0,-8.2,8.4,6.6)
        if tipo=='leao': M[CLARO]=foc|F(8.5,-20,3.6,1.6)
    elif v=='c':
        if tipo in('raposa','lobo','mascara'): M[CLARO]=Y>-4.6+w*26
        if tipo=='lobo': M[MANCHA]=(ax<4.5+w*14)&(Y<-8)
        if tipo=='mascara': M[MANCHA]=np.zeros(SH,bool)
        if tipo=='tigre': M[MANCHA]=((ax<1.4)|(np.abs(ax-5.6-(Y+30)*.25)<1.5))&(Y<-13+w*20)|(ax>11+w*9)&(np.abs(((Y+ax*.3+30)%6.8)-3.4)<1.3)
        if tipo=='pinta': M[MANCHA]=rosetas(v)
        if tipo=='tricolor': M[MANCHA]=(X>1+w*18)&(Y<-7+w*16)
        if tipo=='coruja': M[MANCHA]=(np.hypot((X+((np.floor(Y/5.4)%2)*3.4)+60)%6.8-3.4,(Y+60)%5.4-1.2)<2.0)
    else:
        foc=E(15.5,-5.8,9.4,7.6)
        if tipo in('focinho','tigre','pinta','leao','coelho'): M[CLARO]=foc
        if tipo=='urso': M[CLARO]=E(17.5,-6.6,8.2,7)
        if tipo in('raposa','lobo'): M[CLARO]=(Y>-7.6+w*22-np.clip(X-8,0,30)*.10)
        if tipo=='lobo': M[CLARO]|=E(13.5,-22,3.2,1.8);M[MANCHA]=(Y<-30+w*18-X*.0)&(X<14)|(X<-13+w*14)&(Y<-10)
        if tipo=='salsicha': M[CLARO]=(Y>-6+w*10)&(X>5+w*30)|E(13,-22.4,2.6,1.8)
        if tipo=='mascara': M[CLARO]=(Y>-8+w*22)|E(10,-20.5,11,4);M[MANCHA]=(np.hypot((X-10.5)/9.6,(Y+14.6)/5.2)+w)<1
        if tipo=='panda': M[MANCHA]=E(13.4,-14.6,5.6,6.4)
        if tipo=='siames': M[MANCHA]=(np.hypot((X-16)/13,(Y+10.5)/12)+w*1.3)<1
        if tipo=='tigre': M[MANCHA]=(X<5+w*12)&(np.abs(((Y-X*.38+40)%6.8)-3.4)<1.3)&(Y>-26)&(Y<-4)|(Y<-26)&(np.abs((X+30)%5.6-2.8)<1.1)
        if tipo=='pinta': M[MANCHA]=rosetas(v)&(el(16,-7,10.5,8.4)>1)&(el(14,-15,6.4,5.6)>1)
        if tipo=='tricolor': M[MANCHA]=(X<3+w*20)&(Y<-10+w*18)
        if tipo=='coruja': M[CLARO]=E(12.5,-15,8.2,9.6);M[MANCHA]=E(11.5,-15,10.6,11.8)&~M[CLARO]
        if tipo=='capivara': M[MANCHA]=E(19,-8,6.6,7)
        if tipo=='leao': M[CLARO]=foc|E(13.5,-20.5,3.4,1.6)
    return M
def rosetas(v):
    R_=np.random.RandomState(8);M=np.zeros(SH,bool);X=XF if v=='d' else np.abs(XF)
    for i in range(-5,5):
        for j in range(0,8):
            x=i*6.9+(j%2)*3.4+R_.uniform(-.8,.8);y=-37+j*5.3+R_.uniform(-.6,.6);a=R_.uniform(0,6.28);d=np.hypot((X-x)/2.9,(YF-y)/2.45);th=np.arctan2(YF-y,X-x);M|=(d<1)&((d>.46)&(np.abs(((th-a+pi)%(2*pi))-pi)>.55))
    return M
def juba(c,v,frente=False):
    R_=np.random.RandomState(12 if not frente else 5);cx=0 if v!='d' else -5;cy=-16
    if v=='c' and frente:
        for lin_,y in enumerate((-31,-24,-17,-10)):
            n=5 if y<-28 else 7
            for i in range(n): x=(i-(n-1)/2)*(6.2 if n==7 else 6.6);mecha(c,x+(lin_%2)*3+R_.uniform(-1.2,1.2),y+R_.uniform(-2.6,2.6),pi/2+x*-.0+x*.018,11.5,5.6,MANCHA,.66+y*.006-x*.006,True)
        return
    an=((17.5,14,7.6,15),(15.5,10.5,7.2,14)) if not frente else ((17.2,6.5,4.6,17),)
    for anel,(ra,co,lg,n) in enumerate(an):
        pc=[2*pi*(i+anel*.5)/n for i in range(n)]
        if v=='d': pc=[a for a in pc if cos(a)<(.40 if not frente else .05)]
        for a in sorted(pc,key=lambda a:sin(a)):
            comp=co*(1+.25*max(0,sin(a)))*R_.uniform(.92,1.08);mecha(c,cx+ra*cos(a),cy+ra*sin(a)*.95,a+.30*cos(a)*(1 if sin(a)>-.5 else .4),comp,lg,MANCHA,(.48+.10*anel+.14*frente)-.15*sin(a)-.07*cos(a),True)
SN={'gato':(1,1),'cao':(1.55,1.1),'longo':(2.0,.95),'fino':(1.65,.85),'urso':(1.4,1.2),'quadrado':(1.6,1.5),'bico':(.55,1)}
def focinho_perfil(m,foc):
    "alonga o focinho da folha sem mexer na testa"
    k,a=SN[foc];env=np.exp(-((YF+7)/(7.5*a))**4);kx=1+(k-1)*env;x=np.where(XF>17,17+(XF-17)/kx,XF);ix=np.rint((x+57.5)*K-.5).astype(int);return m[np.arange(SH[0])[:,None],np.clip(ix,0,SH[1]-1)]
@lru_cache(None)
def detalhe(v):
    m,r,L=base_ref(v);o=np.zeros(SH)
    for k,g in((1,75),(2,120)):
        q=(r==k);
        if v=='f': q&=~((np.abs(XF)<4.6)&(YF>-25))
        e=ndi.binary_erosion(q,iterations=3).astype(float);b=ndi.gaussian_filter(L*e,8)/np.maximum(ndi.gaussian_filter(e,8),.05);d=(L-b)/g*(e>0);o+=np.clip(d,-.16,.16)*np.clip(ndi.distance_transform_edt(e)/5,0,1)
    return o
def cabeca6(v,orel='gato',mk='focinho',foc='gato',tufo=1.,juba_=False,larg=1.,nariz=ROSA,bruto=False,**P):
    c=Cam();atras=orel not in('caida','salsicha')
    m0,r0,L0=base_ref(v)
    if juba_: juba(c,v)
    if v=='d' and atras: c.cola(orelha(orel,v,-1,P))
    m=cranio(v,tufo,larg)
    if v=='d': m=focinho_perfil(m,foc)
    cx,cy,rx,ry=ctr(v);det=detalhe(v)*min(1,tufo+.3)
    t=.16+leve(cx,cy,rx*1.25,ry*1.3)*.60+FR[v]*.042+FV[v]*.03+det
    if v=='c': t=np.where(YF>-6,t+.06,t)
    c.poe(m,PELO,t)
    lin=c.r==LINHA
    if bruto: # bicolor: as regiões são as da própria folha
        r=r0.copy();tt=luz_ref(r0,L0);esc=(r==1)&(ndi.gaussian_filter(L0,3)<(56 if v=='f' else 49))&(YF>-24)&((np.abs(XF)<19) if v=='f' else (XF>3))&(v!='c');q=m&(r>0)&(r!=5)&~lin
        c.r[q]=r[q];c.t[q]=tt[q];c.r[q&esc]=MANCHA;c.t[q&esc]=np.clip((L0-16)/50+.08,0,.99)[q&esc]
    if bruto and mk=='tricolor' or not bruto:
        for r,q in marca(mk,v,tufo).items():
            q=q&m&~lin;
            if bruto: q&=c.r!=CLARO
            base={CLARO:.20+.40*min(1,1)+(t-.45)*.75+.14,MANCHA:t*.9+.02,PELO:t}[r] if r in(CLARO,MANCHA,PELO) else t
            c.r[q]=r;c.t[q]=np.clip(base,0,.99)[q]
    if v=='f' and foc not in('gato','bico'): # focinho saliente
        fx,fy,fr,fh={'cao':(0,-6.3,9.6,6.6),'longo':(0,-5.8,8.8,7),'fino':(0,-6,7.4,6),'urso':(0,-6.5,10.4,7),'quadrado':(0,-7.4,11.4,8.4)}[foc];q=(el(fx,fy,fr,fh)<1)&m&~lin
        c.t[q]=np.clip(.22+leve(fx,fy,fr*1.1,fh*1.15)*.66+FR[v]*.03,0,.99)[q]
        s=(el(fx,fy,fr,fh)<1)&(el(fx,fy-.9,fr*1.02,fh)>1)&(YF>fy)&m&~lin;c.t[s]-=.2
    if juba_: juba(c,v,True)
    if v=='d':c.cola(orelha(orel,v,1,P))
    else:
        for l in(-1,1): c.cola(orelha(orel,v,l,P))
    return rosto(v,pixela(c),foc,nariz,mk)
def pixela(c):
    """5x -> tamanho do jogo: cada pixel fica com a região mais comum e a luz média dela"""
    R4=c.r.reshape(H,K,W,K).transpose(0,2,1,3).reshape(H,W,K*K);T4=c.t.reshape(H,K,W,K).transpose(0,2,1,3).reshape(H,W,K*K)
    n=np.stack([(R4==i).sum(-1) for i in range(7)],-1).astype(float);vaz=n[...,0]>K*K*.5;n2=n.copy();n2[...,0]=-1;n2[...,LINHA]=np.where(n[...,LINHA]>=K*K*.39,99,-1);r=n2.argmax(-1);r[vaz]=0
    ms=(R4==r[...,None]);t=(T4*ms).sum(-1)/np.maximum(ms.sum(-1),1);m=r>0
    lb,k=ndi.label(m,np.ones((3,3)));
    if k>1: s=ndi.sum(m,lb,range(1,k+1));m=lb==(1+np.argmax(s));r[~m]=0
    bd=m&~ndi.binary_erosion(m);r[bd]=LINHA
    img=np.zeros((H,W,4),np.uint8)
    for i,ra in enumerate(RAMPA):
        if ra:pinta(img,r==i,ra,t,.10)
    img[r==LINHA]=OUT+(255,);return limpa(img)
# nariz e boca desenhados no tamanho do jogo
NZ={'gato':["#NNN#","nNNNn",".nNn.","..n.."],'cao':[".#####.","#NHHNN#","#NNNNN#",".#nNn#.","...#..."],'urso':[".#####.","#NHHNN#","#NNNNN#",".#nNn#.","...#..."],'fino':["#NHN#","#NNN#",".#n#."],'longo':[".####.","#NHNN#","#NNNN#",".#nn#."],'quadrado':["##.....##","#N#...#N#",".#######."]}
def rosto(v,img,foc,nariz,mk):
    if v=='c': return img
    ra=RR[RAMPA[nariz]];C={'#':OUT,'N':ra[2 if nariz==ROSA else 1],'n':ra[1 if nariz==ROSA else 0],'H':ra[3 if nariz==ROSA else 4]}
    X0,Y0=57,67
    def bota(l,x,y):
        for j,s in enumerate(l):
            for i,q in enumerate(s):
                if q!='.': img[y+j,x+i]=C[q]+(255,)
    lin=(64,32,26) if nariz==ROSA or mk in('siames',) else OUT
    if v=='f':
        if foc=='bico':
            q=[".mMm.","mMMMm","mMMMd",".mMd.","..d.."];M_=RR['metal'];D={'m':M_[2],'M':M_[4],'d':M_[1]}
            for j,s in enumerate(q):
                for i,z in enumerate(s):
                    if z!='.': img[Y0-14+j,X0-2+i]=D[z]+(255,)
            return img
        n=NZ[foc];w=len(n[0]);y={'gato':-12,'cao':-12,'urso':-12,'fino':-11,'longo':-11,'quadrado':-13}[foc];bota(n,X0-w//2,Y0+y);y+=len(n)
        b={'gato':[(0,0),(0,1),(1,2),(2,2),(3,3)],'cao':[(0,0),(1,1),(2,1),(3,1),(4,0)],'urso':[(0,0),(1,1),(2,1),(3,0)],'fino':[(0,0),(0,1),(1,2),(2,2),(3,1)],'longo':[(0,0),(0,1),(1,2),(2,2),(3,2),(4,1)],'quadrado':[(0,0),(0,1),(0,2),(1,3),(2,3),(3,2)]}[foc]
        if foc=='gato': b=[(0,0),(0,1),(1,2),(2,2),(3,1)]
        for a,e in b:
            for l in(-1,1): img[Y0+y+e,X0+l*a]=lin+(255,)
    else:
        m=img[...,3]>0
        if foc=='bico':
            M_=RR['metal'];xs=np.where(m[Y0-12])[0].max()
            for j,(a,b) in enumerate(((0,3),(-1,5),(-1,6),(-1,5),(3,5))):
                for i in range(a,b+1): img[Y0-14+j,xs+i-1]=(OUT if i==b or (j==0) else M_[4 if j<2 else 2])+(255,)
            return img
        yy_=Y0-{'gato':10,'cao':10,'urso':10,'fino':9,'longo':9,'quadrado':12}[foc];x=np.where(m[yy_])[0].max();g=foc in('cao','urso','quadrado','longo')
        for j,l in enumerate(([ "NN#","NNN#","nN#"] if not g else ["#NH#","#NNN#","#nNN#",".nn#"])):
            for i,q in enumerate(l):
                if q!='.': img[yy_-1+j,x-len(l)+2+i-(0 if j else 0)]=C[q]+(255,)
        m=img[...,3]>0;yb=Y0-{'gato':5,'cao':5,'urso':5,'fino':5,'longo':5,'quadrado':5}[foc];xm=np.where(m[yb])[0].max()
        for i in range(1,6+2*(foc in('longo','fino','cao'))): img[yb-(1 if i>(5 if foc!='gato' else 4) else 0),xm-i]=lin+(255,)
    return img
G=dict
ESP6={
'gato':('Gato',G()),
'gato_bicolor':('Gato bicolor',G(bruto=True,nariz=MANCHA)),
'gato_tricolor':('Gato tricolor',G(bruto=True,mk='tricolor')),
'gato_tigrado':('Gato tigrado',G(mk='tigre')),
'gato_siames':('Gato siamês',G(mk='siames',orm=1,tufo=.25,nariz=MANCHA)),
'gato_liso':('Gato liso',G(mk='liso',tufo=.35)),
'cachorro':('Cachorro',G(orel='caida',foc='cao',tufo=.12,nariz=MANCHA,orm=1)),
'salsicha':('Cachorro salsicha',G(orel='salsicha',foc='longo',mk='salsicha',tufo=0,nariz=MANCHA,larg=.90)),
'viralata':('Vira-lata',G(orel='meia',foc='cao',tufo=.3,nariz=MANCHA)),
'lobo':('Lobo',G(foc='cao',mk='lobo',nariz=MANCHA,dent='claro',oe=(.92,1.0,.05,0,0))),
'guara':('Lobo-guará',G(foc='fino',mk='raposa',tufo=.45,nariz=MANCHA,dent='claro',oe=(1.12,1.28,.10,1,0),larg=.93,soponta=-52)),
'raposa':('Raposa',G(foc='fino',mk='raposa',nariz=MANCHA,dent='claro',oe=(1.06,1.10,.04,0,0),orm=1,soponta=-43)),
'guaxinim':('Guaxinim',G(foc='fino',mk='mascara',nariz=MANCHA,dent='claro',oe=(.92,.84,.12,0,1))),
'onca':('Onça',G(orel='redonda',mk='pinta',tufo=.22)),
'leao':('Leão',G(orel='redonda',mk='leao',tufo=0,juba_=True,larg=.92)),
'urso':('Urso',G(orel='redonda',foc='urso',mk='urso',tufo=.35,nariz=MANCHA)),
'panda':('Panda',G(orel='redonda',foc='urso',mk='panda',orm=1,tufo=.3,nariz=MANCHA)),
'coelho':('Coelho',G(orel='longa',mk='coelho',tufo=.3)),
'rato':('Rato',G(orel='rato',foc='fino',tufo=.2,larg=.92)),
'capivara':('Capivara',G(orel='mini',foc='quadrado',mk='capivara',tufo=.12,nariz=MANCHA,larg=.94)),
'coruja':('Coruja',G(orel='penacho',foc='bico',mk='coruja',tufo=.5)),
}
