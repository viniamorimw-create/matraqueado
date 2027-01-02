"""Boneco articulado: um esqueleto só gera todos os quadros. Cada parte devolve forma, sombra, posição ao longo (u) e através (v)."""
from base import *
from pincel import pinta,RR
from math import sin,cos,pi,radians
yy,xx=np.mgrid[:H,:W].astype(float)
LUZ=np.array([-.42,-.62,.66]);LUZ/=np.linalg.norm(LUZ)
class Parte: pass
def capsula(pts,rs,nome,lado='',achata=1.0,escuro=0.):
    """membro: linha quebrada com raio variável; u vai de 0 (raiz) a 1 (ponta)"""
    best=np.full((H,W),1e9);U=np.zeros((H,W));V=np.zeros((H,W));RR=np.ones((H,W));NX=np.zeros((H,W));NY=np.zeros((H,W))
    L=[np.hypot(pts[i+1][0]-pts[i][0],pts[i+1][1]-pts[i][1]) for i in range(len(pts)-1)];T=sum(L) or 1;ac=0;_pts=[tuple(map(float,q)) for q in pts]
    for i in range(len(pts)-1):
        (x0,y0),(x1,y1)=pts[i],pts[i+1];dx,dy=x1-x0,y1-y0;ll=dx*dx+dy*dy or 1e-6
        t=np.clip(((xx-x0)*dx+(yy-y0)*dy)/ll,0,1);px,py=x0+t*dx,y0+t*dy;r=rs[i]+(rs[i+1]-rs[i])*t
        ex,ey=xx-px,yy-py;d=np.hypot(ex,ey)-r;m=d<best
        best=np.where(m,d,best);U=np.where(m,(ac+t*L[i])/T,U);RR=np.where(m,r,RR);NX=np.where(m,ex/r,NX);NY=np.where(m,ey/r,NY)
        V=np.where(m,(ex*-dy+ey*dx)/(np.sqrt(ll)*r),V);ac+=L[i]
    p=fecha(best,U,V,NX,NY,nome,lado,escuro);p.pts=_pts;p.esc=escuro;return p
def perfilado(linhas,nome,escuro=0.,lado=''):
    """tronco, saia: lista (y, centro, meia largura) interpolada"""
    a=np.array(linhas,float);Y=np.arange(H);c=np.interp(Y,a[:,0],a[:,1])[:,None];w=np.interp(Y,a[:,0],a[:,2])[:,None]
    V=(xx-c)/np.maximum(w,.1);d=np.where((yy<a[0,0])|(yy>a[-1,0]),9,(np.abs(V)-1)*w)
    u=(yy-a[0,0])/(a[-1,0]-a[0,0]);return fecha(d,u,V,V,np.clip((.5-u)*-.35,-1,1)*.6,nome,lado,escuro)
def elipse(x,y,rx,ry,nome,lado='',escuro=0.):
    nx,ny=(xx-x)/rx,(yy-y)/ry;d=(np.hypot(nx,ny)-1)*min(rx,ry);return fecha(d,(nx+1)/2,ny,nx,ny,nome,lado,escuro)
def fecha(d,U,V,NX,NY,nome,lado,escuro):
    p=Parte();p.m=d<=0;p.u=U;p.v=V;z=np.sqrt(np.clip(1-NX**2-NY**2,0.02,1));n=np.dstack([NX,NY,z]);n/=np.linalg.norm(n,axis=-1,keepdims=True)
    p.t=np.clip(n@LUZ,0,1)-escuro;p.nome=nome;p.lado=lado;p.d=d;p.nx=NX;p.ny=NY;return p
# ---------- poses ----------
CX=57
def passo(k): return 2*pi*k/8
def perna_perfil(a,cor_):
    "ângulos da coxa e do joelho. a: fase da perna"
    if cor_: return radians(7)+radians(42)*sin(a),radians(16+84*max(0,cos(a))**1.1+34*max(0,-sin(a))**2)
    return radians(2)+radians(32)*sin(a),radians(7+48*max(0,cos(a))**1.5)
AJ={(False, 0): 1, (False, 1): -1, (False, 2): -3, (False, 3): 0, (True, 0): 0, (True, 1): -5, (True, 2): 0, (True, 3): 0}   # acerto medido na arte: sola em y=143 no perfil
def bal(r,c):
    "altura do corpo no quadro (+ = mais baixo): o pé de apoio fica sempre no chão; na corrida há um instante no ar"
    if not anda(r): return 0
    ph=passo(c)
    if viste(r,c) in 'fc': return round(-cos(2*ph)) if not corre(r) else round(1-3.4*sin(ph)**2)
    m=0
    for s in(0,pi):
        th,fl=perna_perfil(ph+s,corre(r));m=max(m,14.6*cos(th)+13*cos(th-fl))
    b=26.2-m;return (round(min(b,3)) if not corre(r) else round(min(b,4)-4.6*sin(ph)**2))+AJ.get((corre(r),c%4),0)
INC=9.  # inclinação do tronco na corrida, em graus
def esqueleto(r,c,f=0.,fs=None):
    """devolve partes de trás pra frente. f = folga da roupa (px) por grupo"""
    fs=fs or {};g=lambda n:fs.get(n,0)
    v=viste(r,c);andar=anda(r);cor_=corre(r);sent=r==5
    if v=='e': # espelho do perfil direito
        ps=esqueleto(*par(r,c),f,fs)
        for p in ps:
            for k_ in('m','u','v','t','d','nx','ny'): setattr(p,k_,getattr(p,k_)[:,::-1])
            p.nx=-p.nx
            p.espelho=True
        return ps
    ph=passo(c) if andar else 0;b=0
    b=bal(r,c)
    P=[]
    if v in 'fc':
        s0=1 if v=='f' else -1
        ch=67 if v=='f' else 64;top=ch-3+b
        if sent: top+=-2
        cin=101+b-(3 if sent else 0);qua=108+b-(3 if sent else 0)
        tr=[(top,CX,6.5),(top+4,CX,7.5),(top+8,CX,12),(top+14,CX,11.6),(top+27,CX,10.4),(cin-3,CX,12.2),(cin+2,CX,13.6),(qua,CX,13.2),(qua+2,CX,8)]
        tr=[(y,x,w+g('tronco')) for y,x,w in tr]
        pernas=[];bracos=[]
        for L in(-1,1):
            # avanço da perna (1 = pé na frente), oposto em cada lado
            a=sin(ph+(0 if L<0 else pi)) if andar else 0;vel=cos(ph+(0 if L<0 else pi)) if andar else 0
            e=a*s0 # mais perto da câmera
            hx_,hy=CX+L*7,105+b-(3 if sent else 0);r0=7.4+g('perna')
            if sent:
                kx,ky=CX+L*13.2,107;fx,fy=CX+L*14,136
                pernas.append((1,L,[(hx_+L*2,hy),(kx,ky),(kx,119),(fx,fy-5)],[r0,8.6+g('perna'),6.8+g('perna'),5.8+g('canela')],(fx+L*.8,fy+2.5,8.2,5.5),0))
            elif cor_:
                sobe_=max(0,-e) if True else 0;lev=max(0,vel)
                fy=138-2*max(0,e)-lev*3.5-12*sobe_;kx=CX+L*6.2;ky=119+e*1.0-lev*2.4-1.5*sobe_;fx=CX+L*5.0;esc=.2*max(0,-e)
                pernas.append((e,L,[(hx_,hy),(kx,ky),(fx,max(fy-6,ky+3))],[r0,7.1+.6*e+g('perna'),5.8+.3*e+g('canela')],(fx+L*.9,fy,8.1+.9*e,5.4+.8*e),esc))
            elif andar:
                lev=max(0,vel)*5 if True else 0
                fy=138-lev*.7-6.5*max(0,-e);kx=CX+L*6.4;ky=120+e*1.3-lev*.8;fx=CX+L*6.0
                esc=.16*max(0,-e)
                pernas.append((e,L,[(hx_,hy),(kx,ky),(fx,fy-6)],[r0,6.9+.5*e+g('perna'),5.8+.3*e+g('canela')],(fx+L*.9,fy,8.1+.8*e,5.4+.7*e),esc))
            else:
                pernas.append((0,L,[(hx_,hy),(CX+L*8.4,120),(CX+L*9.4,131)],[r0,6.8+g('perna'),5.8+g('canela')],(CX+L*11,138,8.3,5.5),0))
            # braço oposto à perna do mesmo lado
            q=-a*s0;sx,sy=CX+L*(12.2),top+10.5
            if sent: el,ha=(CX+L*19,sy+12),(CX+L*13.5,98)
            elif cor_: el=(CX+L*(18-.8*max(0,q)),sy+10.5-1.2*max(0,q));ha=(CX+L*(19-6*max(0,q)+1.5*max(0,-q)),sy+19-4.6*max(0,q)-1.2*max(0,-q))
            elif andar: el=(CX+L*(16.8-1.0*max(0,q)),sy+11-1.5*max(0,q));ha=(CX+L*(19-5.5*max(0,q)),sy+21-4*max(0,q)-1.2*max(0,-q))
            else: el,ha=(CX+L*16.8,sy+11),(CX+L*19.2,sy+21.5)
            bracos.append((q if andar else 0,L,[(sx,sy),el,ha],[5.8+g('braco'),5.3+g('braco'),4.9+g('pulso')],(ha[0],ha[1]+3.5,6.2+.4*q*andar,5.9+.3*q*andar),.1*max(0,-q)*andar))
        pernas.sort(key=lambda z:z[0]);bracos.sort(key=lambda z:z[0])
        for z,L,pt,rs,pe,es in pernas:
            l='E' if L<0 else 'D';P.append(('pe',elipse(*pe[:2],pe[2]+g('pe'),pe[3]+g('pe'),'pe',l,es)));P.append(('perna',capsula(pt,rs,'perna',l,escuro=es)))
        P.append(('tronco',perfilado(tr,'tronco')))
        if 'saia' in fs:
            h,w,ba_=fs['saia'];y0=cin-4;y1=y0+h*(.72 if sent else 1);d=sin(ph)*ba_ if andar else 0
            P.append(('saia',perfilado([(y0,CX,12.8+g('tronco')),(y0+5,CX,15),(y0+(y1-y0)*.6,CX+d*.4,15+w*.55+(1 if sent else 0)),(y1,CX+d,15+w+(1 if sent else 0))],'saia')))
        for z,L,pt,rs,ma,es in bracos:
            l='E' if L<0 else 'D';P.append(('mao',elipse(*ma[:2],ma[2]+g('mao'),ma[3]+g('mao'),'mao',l,es)));P.append(('braco',capsula(pt,rs,'braco',l,escuro=es)))
        if sent and v=='f': pass
    else:
        cx=61 if not sent else 57;inc=radians(INC) if cor_ else 0;top=64+b-(2 if sent else 0);cin=101+b-(3 if sent else 0);qua=108+b-(3 if sent else 0)
        tr=[(top,cx+2,5.5),(top+4,cx+1.5,6.5),(top+8,cx+.8,9),(top+18,cx+.3,9),(cin-4,cx-.3,8.8),(cin+2,cx-.6,9.8),(qua,cx-.5,9.4),(qua+2,cx,6)]
        tr=[(y,x+(qua-y)*sin(inc),w+g('tronco')) for y,x,w in tr];P2=[]
        for L in(-1,1):  # -1 = lado de trás (longe)
            a=passo(c)+(0 if L>0 else pi) if andar else 0;es=.17 if L<0 else 0;hx_,hy=cx-.5+L*.6,105+b-(3 if sent else 0);r0=7.8+g('perna')
            if sent:
                kn=(hx_+15+L*-1.2,hy+.5);an=(kn[0]+1.5,129);pt=[(hx_-1,hy),kn,an];rs=[r0,7+g('perna'),5.7+g('canela')];fo=(an[0]+4,137.8,10,5.6)
            elif andar:
                th,fl=perna_perfil(a,cor_);l1,l2=14.6,13
                kn=(hx_+l1*sin(th),hy+l1*cos(th));an=(kn[0]+l2*sin(th-fl),kn[1]+l2*cos(th-fl));pt=[(hx_,hy),kn,an];rs=[r0,6.7+g('perna'),5.6+g('canela')]
                pit=(th-fl*.9)*(.85 if cor_ else .58-.12*max(0,cos(a)))+radians(3)*max(0,sin(a));fo=(an[0]+4*cos(pit)+3*sin(pit),an[1]+5*cos(pit)-3.4*sin(pit),10,5.7,pit)
            else: kn=(hx_+.8+L,119);an=(hx_-.5+L*.5,131);pt=[(hx_,hy),kn,an];rs=[r0,6.7+g('perna'),5.6+g('canela')];fo=(an[0]+4,138,10,5.7)
            q=-sin(a) if andar else 0;sx,sy=cx+.3+L*-.3+(qua-top-10.5)*sin(inc),top+10.5
            if sent: el,ha=(sx+2.5,sy+12),(sx+12,sy+20)
            elif cor_:
                t1=radians(-9)+radians(38)*q;t2=t1+radians(64+4*q);el=(sx+10*sin(t1),sy+10*cos(t1));ha=(el[0]+9.5*sin(t2),el[1]+9.5*cos(t2))
            elif andar:
                t1=radians(30)*q;t2=t1+radians(16+14*max(0,q));el=(sx+11*sin(t1),sy+11*cos(t1));ha=(el[0]+10.5*sin(t2),el[1]+10.5*cos(t2))
            else: el,ha=(sx-.3,sy+11),(sx+1,sy+21.5)
            d_=np.hypot(ha[0]-el[0],ha[1]-el[1]);uq=((ha[0]-el[0])/d_,(ha[1]-el[1])/d_)
            bp=[(sx,sy),el,ha];br=[5.8+g('braco'),5.3+g('braco'),4.9+g('pulso')];mo=(ha[0]+uq[0]*3.5,ha[1]+uq[1]*3.5,6,5.9)
            P2.append((L,pt,rs,fo,bp,br,mo,es))
        def pe(fo,es,l):
            if len(fo)==5:
                pi_=fo[4];X=(xx-fo[0])*cos(pi_)-(yy-fo[1])*sin(pi_);Y=(xx-fo[0])*sin(pi_)+(yy-fo[1])*cos(pi_);rx,ry=fo[2]+g('pe'),fo[3]+g('pe');nx,ny=X/rx,Y/ry
                sola=Y>3.9+g('pe')
                p=fecha((np.hypot(nx,ny)-1)*min(rx,ry),(nx+1)/2,ny,nx,ny,'pe',l,es);p.m&=~sola;p.v=Y/ry;return p
            p=elipse(*fo[:2],fo[2]+g('pe'),fo[3]+g('pe'),'pe',l,es);p.m&=~(yy-fo[1]>4.2+g('pe'));return p
        t_,pt,rs,fo,bp,br,mo,es=P2[0]
        P+=[('mao',elipse(*mo[:2],mo[2]+g('mao'),mo[3]+g('mao'),'mao','T',es)),('braco',capsula(bp,br,'braco','T',escuro=es)),('pe',pe(fo,es,'T')),('perna',capsula(pt,rs,'perna','T',escuro=es))]
        t_,pt,rs,fo,bp,br,mo,es=P2[1]
        per=[('pe',pe(fo,es,'P')),('perna',capsula(pt,rs,'perna','P',escuro=es))];tr_=[('tronco',perfilado(tr,'tronco'))]
        P+=tr_+per if sent else per+tr_
        if 'saia' in fs:
            h,w,ba_=fs['saia'];y0=cin-4;y1=y0+h-(8 if sent else 0);d=sin(2*ph)*ba_*.5 if andar else 0;k=6 if sent else 0;ab=abs(sin(ph))*3 if andar else 0
            P.append(('saia',perfilado([(y0,cx-.3,10.3+g('tronco')),(y0+5,cx-.4+k*.4,12.2+k*.5),(y0+(y1-y0)*.6,cx+k,12+w*.5+k+ab*.6),(y1,cx+d+k*1.2,12+w*.9+k+ab)],'saia')))
        P+=[('mao',elipse(*mo[:2],mo[2]+g('mao'),mo[3]+g('mao'),'mao','P',es)),('braco',capsula(bp,br,'braco','P',escuro=es))]
    for p in P: p[1].m&=yy<144
    if v in 'fc':
        for n,p in P:
            if n=='pe': p.pos=[z[4] for z in pernas if (z[1]<0)==(p.lado=='E')][0][:2];p.ang=0
            if n=='tronco': p.eixo=((CX,top+5),(CX,qua-2))
            p.esc=getattr(p,'esc',0)
    else:
        for n,p in P:
            q=P2[0] if p.lado=='T' else P2[1]
            if n=='pe': p.pos=q[3][:2];p.ang=-q[3][4] if len(q[3])==5 else 0;p.esc=q[7]
            if n=='tronco': p.eixo=((cx+1+(qua-top-5)*sin(inc),top+5),(cx-.5,qua-2))
            p.esc=getattr(p,'esc',q[7] if p.lado else 0)
    # pé apoiado: nunca passa do chão
    return [p for _,p in P]
def ancora(r,c):
    v=viste(r,c);b=bal(r,c)
    if v=='f':q=[CX,68+b-(2 if r==5 else 0)]
    elif v=='c':q=[CX,66+b-(2 if r==5 else 0)]
    else:
        x=(64 if r!=5 else 60)+(6 if corre(r) else 0);q=[x if v=='d' else W-1-x,68+b-(2 if r==5 else 0)]
    return q+[q[0],98+b]
_r=np.random.RandomState(11).rand(H*2,W*2)
FIOS=ndi.gaussian_filter(_r,(2.1,.55))[:H,:W];FIOS=(FIOS-FIOS.mean())/FIOS.std()
DOBRA=ndi.gaussian_filter(np.random.RandomState(5).rand(H,W),(1.2,3.2));DOBRA=(DOBRA-DOBRA.mean())/DOBRA.std()
RAIZ=dict(braco=.16,perna=.28)
def cena(r,c,fs,cor):
    """desenha a cena; cor(parte,vista,cela) -> lista de (máscara, rampa, tom) pintada nessa parte, ou None/[] = o corpo nu tapa ali"""
    img=np.zeros((H,W,4),np.uint8);v=viste(r,c);base=esqueleto(r,c);ves=esqueleto(r,c,fs=fs) if fs else base
    nu=getattr(cor,'nu',False);bi=0
    for p in ves:
        b=None
        if p.nome!='saia': b=base[bi];bi+=1
        ms=cor(p,v,(r,c)) or [];tot=np.zeros((H,W),bool)
        for m,ra,dt in ms: tot|=m&p.m
        if b is not None and not nu:
            solta=b.m&~tot;ap=ndi.binary_dilation(solta&(b.u>RAIZ.get(p.nome,-1)))&~tot|solta;img[ap]=0
        if not tot.any(): continue
        e=ndi.binary_dilation(tot)&~tot
        junta=(p.nome=='braco')&(p.u<.17)|(p.nome=='perna')&(p.u<.3)|(p.nome=='perna')&(p.u>.96)|(p.nome=='braco')&(p.u>.97)
        if p.nome=='tronco': junta=(p.u>.9) if nu else np.zeros((H,W),bool)
        img[e&~(junta&(img[...,3]>0))]=OUT+(255,)
        bo=np.exp(np.clip(p.d,-20,0)/2.0);luz=(p.t-(.20 if p.nome!='pe' else .02))/.92+bo*(-p.nx*.5-p.ny*.55)*.16-bo*.05
        for m,ra,dt in ms: pinta(img,m&p.m,ra,np.clip(luz+dt,0,.999),.09)
    return img
TD=np.ones((H,W),bool)
MED=dict(tronco=(41,14),braco=(29,6),perna=(34,7),saia=(30,20),mao=(12,6),pe=(11,8))
def xy(p):
    "coordenada da própria parte, em px: ao longo e em volta (acompanha o movimento)"
    k,w=MED.get(p.nome,(12,6));return p.u*k,np.arcsin(np.clip(p.v,-1,1))/1.57*w
def serra(z): f=z%1;return 1-2*f
def dobra(p):
    "dobras do tecido: presas no corpo (ombro, cotovelo, cintura, joelho), com um lado claro e um escuro"
    y,x=xy(p);ax=np.abs(x);g=lambda c,l:np.exp(-((p.u-c)/l)**2)
    if p.nome=='tronco': return serra((y*.9+ax*.62)/10.5)*np.clip(np.abs(p.v)-.1,0,1)*.17*g(.55,.38)+serra((y-ax*.5)/7.5)*.10*g(.78,.12)
    if p.nome=='braco': return serra((y+x*.75)/6.2)*.15*(g(.5,.2)+.35*g(.86,.14))
    if p.nome=='perna': return serra((y-x*.7)/7)*.14*(g(.52,.16)+.6*g(.9,.12)+.6*g(.18,.14))
    return np.zeros((H,W))
CELS=list(cells())
