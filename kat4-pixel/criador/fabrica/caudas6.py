"""Caudas v6: fio central que balança com atraso + mechas de pelo apontando pra ponta."""
from cabecas6 import *
from rig import viste,bal,anda,corre,par,passo
CAU6={ # nome, raios ao longo, comprimento, mechas (0 = pelo curto)
'mechas':('Cauda de mechas',[3.6,6.8,7.8,3.2],1.0,2),'fina':('Cauda fina',[2.3,2.4,2.5,2.0],1.12,0),'media':('Cauda média',[2.8,4.3,4.8,2.6],.86,1),'tigrada':('Cauda tigrada',[2.8,4.3,4.8,2.6],.86,1),'siames':('Cauda de ponta escura',[2.5,3.0,3.1,2.2],1.0,0),
'raposa':('Cauda de raposa',[3.2,7.2,8.8,4.4],1.0,2),'lobo':('Cauda de lobo',[3.4,6.6,7.6,3.6],.96,2),'anelada':('Cauda anelada',[3.4,7.0,8.4,5.2],.96,2),'leao':('Cauda de leão',[2.1,2.1,2.0,1.9],1.02,0),
'pinta':('Cauda pintada',[2.6,3.2,3.2,2.6],1.08,0),'salsicha':('Cauda de salsicha',[3.0,2.6,1.3],.72,0),'curta':('Cauda curta',[3.6,5.2,3.6],.34,1),'toco':('Toquinho',[3.2,3.0],.17,0),'pompom':('Pompom',[5.0,5.6],.13,3),'pena':('Cauda de penas',[3.5,5.0,6.6],.50,4)}
def fio(tipo,r,c,v):
    cm=CAU6[tipo][2];an=anda(r);ph=passo(c) if an else 0;s=r==5;co=corre(r);b=bal(r,c)
    if v in'fc': cur=[(0,0),(-13,3),(-24,11),(-29,23)] if not s else [(0,2),(-13,9),(-22,18),(-26,30)];ox,oy=(55,(101 if v=='f' else 99)+b-(2 if s else 0))
    else: cur=[(0,0),(-11,0),(-21,7),(-27,19)] if not s else [(0,2),(-8,9),(-13,19),(-16,31)];ox,oy=(54 if not s else 49),101+b-(2 if s else 0)
    if co: cur=[(0,0),(-13,-3),(-26,-3),(-36,3)] if v=='d' else [(0,0),(-13,0),(-25,5),(-32,15)]
    if tipo in('pompom','toco','curta','pena') and v=='f': ox-=8 if tipo!='pena' else 4
    if tipo=='pompom' and v=='c': ox=57
    if tipo in('fina','leao','pinta') and not s: cur=cur[:3]+[(cur[3][0]-2,cur[3][1]-5),(cur[3][0]-8,cur[3][1]-5)]
    C=np.array(cur,float);C=ndi.gaussian_filter1d(np.stack([np.interp(np.linspace(0,len(C)-1,40),range(len(C)),C[:,i]) for i in(0,1)],1),4,axis=0,mode='nearest');C-=C[0]
    D=np.r_[0,np.cumsum(np.hypot(*np.diff(C,axis=0).T))];n=18;q=np.linspace(0,D[-1]*min(cm*(.92 if s else 1),1),n);px=np.interp(q,D,C[:,0]);py=np.interp(q,D,C[:,1])
    if cm>1: px=px*(cm if not s else 1);py=py*(cm if not s else 1)
    k=q/D[-1];am=(2.4 if not co else 3.4) if an else 0;o=am*np.sin((ph if v!='d' else 2*ph if co else ph)-k*2.2)*k
    if v=='d': py=py+o*(1.1 if co else .9)
    else: px=px+o
    return ox+px-57,oy+py-67
def mecha_(c,x,y,ang,comp,lg,r,t,lw=0):
    "mecha em janela pequena (rápida)"
    ra=int((comp+lg+2)*K);i=int((x+57.5)*K);j=int((y+67.5)*K);a,b,e,f=max(0,j-ra),min(SH[0],j+ra),max(0,i-ra),min(SH[1],i+ra)
    if a>=b or e>=f: return
    X,Y=XF[a:b,e:f]-x,YF[a:b,e:f]-y;ca,sa=cos(ang),sin(ang);u=X*ca+Y*sa;w=-X*sa+Y*ca;k=np.clip(u/comp,0,1)
    m=(u>-lg)&(u<comp)&(np.abs(w)<lg*np.where(u<0,np.sqrt(np.clip(1-(u/lg)**2,0,1)),np.sqrt(1-k)))
    R_,T_=c.r[a:b,e:f],c.t[a:b,e:f];R_[m]=r[a:b,e:f][m] if not np.isscalar(r) else r;T_[m]=(t[0,0]+np.where(w*(1 if ca<0 else -1)>lg*.25,.15,0)-np.where(w*(1 if ca<0 else -1)<-lg*.35,.12,0))[m]
    return m
def cauda6(tipo,r,c):
    v=viste(r,c)
    if v=='e': return cauda6(tipo,*par(r,c))[:,::-1]
    px,py=fio(tipo,r,c,v);rs,pelo=CAU6[tipo][1],CAU6[tipo][3];n=len(px);rr=np.interp(np.linspace(0,1,n),np.linspace(0,1,len(rs)),rs);R_=np.random.RandomState(21)
    best=np.full(SH,99.);U=np.zeros(SH);V=np.zeros(SH)
    for i in range(n-1):
        dx,dy=px[i+1]-px[i],py[i+1]-py[i];l2=dx*dx+dy*dy+1e-6;q=np.clip(((XF-px[i])*dx+(YF-py[i])*dy)/l2,0,1);ra=rr[i]+(rr[i+1]-rr[i])*q;ex,ey=XF-px[i]-q*dx,YF-py[i]-q*dy;d=np.hypot(ex,ey)/ra;m=d<best
        best=np.where(m,d,best);U=np.where(m,(i+q)/(n-1),U);V=np.where(m,(ex*-dy+ey*dx)/(np.sqrt(l2)*ra),V)
    comp_=np.hypot(np.diff(px),np.diff(py)).sum()
    st=RU[(U*comp_*3.6+50).astype(int)%700,(V*rr.max()*9+450).astype(int)%900]   # riscos ao longo do fio
    u=U+np.abs(V)*.035+st*.012;reg=np.full(SH,PELO);P_=lambda m,z:reg.__setitem__(m,z)
    if tipo=='raposa': P_(u>.74,CLARO)
    if tipo=='lobo': P_(u>.80,MANCHA);P_((V>.45)&(u>.2)&(u<.8),MANCHA) if False else None
    if tipo=='anelada': P_((((u*4.6)%1)<.46)&(u>.1),MANCHA);P_(u>.9,MANCHA)
    if tipo=='tigrada': P_((((u*5.4)%1)<.36)&(u>.1),MANCHA);P_(u>.92,MANCHA)
    if tipo=='siames': P_(u>.28,MANCHA)
    if tipo=='pinta': P_((((u*8)%1)<.42)&(u>.1)&(V>-.55),MANCHA);P_(u>.9,MANCHA)
    if tipo=='pena': P_(((u*3.4)%1)<.34,MANCHA)
    # luz: de cima; V>0 é o lado de cima quando o fio vai pra esquerda
    lado=V;t=.50+np.sqrt(np.clip(1-V**2,0,1))*.12+lado*-.0+st*.045-(U-.5)*.06
    nyv=np.zeros(SH);nyv=np.where(True,V,V);t+=V*.20
    c_=Cam()
    if pelo==0: c_.poe(best<1,reg,np.clip(t,0,.99),False)
    else:
        b=best<(.96 if pelo!=3 else .9);c_.poe(b,reg,np.clip(t,0,.99),False)
        passo_=dict([(1,.085),(2,.062),(3,.12),(4,.11)])[pelo];L0={1:1.15,2:1.2,3:.8,4:1.2}[pelo];itens=[]
        for w in((.95,-.95,.5,-.5,0) if pelo!=1 else (.9,-.9,0)):
            for k in np.arange(.10 if pelo!=3 else .0,1.0,passo_*(1.0 if abs(w)>.6 else 1.35)): itens.append((k+R_.uniform(-.2,.2)*passo_,w*R_.uniform(.9,1.0)))
        itens.sort(key=lambda z:(-z[0],-abs(z[1])))   # da ponta pra raiz: a de trás cobre a da frente
        for k,w in itens:
            k=min(max(k,0),.985);i=k*(n-1);x=np.interp(i,range(n),px);y=np.interp(i,range(n),py);j=min(int(i),n-2);dx,dy=px[j+1]-px[j],py[j+1]-py[j];a=np.arctan2(dy,dx);ra=np.interp(i,range(n),rr);nx,ny=-sin(a),cos(a)
            abre_=(.5 if pelo==1 else .62 if pelo==2 else .8 if pelo==3 else .3)*w
            x0,y0=x+nx*w*ra*.66,y+ny*w*ra*.66;tt=np.clip(.55+w*.17+R_.uniform(-.10,.10)-(k-.5)*.05,.05,.95)
            mecha_(c_,x0,y0,a+abre_,ra*L0*(1+.35*k),ra*(.34 if pelo!=4 else .5),reg,np.full((1,1),tt))
        # ponta
        a=np.arctan2(py[-1]-py[-3],px[-1]-px[-3])
        if pelo<3: mecha_(c_,px[-1],py[-1],a,rr[-1]*2.0,rr[-1]*.8,reg,np.full((1,1),.5))
    if tipo=='leao':
        a=np.arctan2(py[-1]-py[-4],px[-1]-px[-4]);rg=np.full(SH,MANCHA)
        for da,l,tt in((-.75,7,.55),(.75,7,.35),(-.38,9,.62),(.38,9,.42),(0,10.5,.52)): mecha_(c_,px[-1],py[-1],a+da,l,2.6,rg,np.full((1,1),tt))
    d=ndi.distance_transform_edt(c_.r>0);c_.r[(c_.r>0)&(d<=3.2)]=LINHA
    return borda_fora(pixela(c_))
def borda_fora(img): return img
