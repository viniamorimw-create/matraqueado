from partes import *
from functools import lru_cache
# ---------- pelagem: cinza da arte -> rampas do Criador ----------
def _ton(base,gs,ref): return [tuple(int(np.clip(round(c*(g/ref)**.95),0,255)) for c in base) for g in gs]
GP=[38,52,66,80,94,108,120,131,142,156];GC=[88,108,126,142,156,170,186]
X_PELO=_ton(R['pelo'][2],GP,124);X_CLARO=_ton((226,205,172),GC,158)
def pelagem(q,maos=None,semclaro=None):
    o=q.copy();m=q[...,3]>0;L=lum(q[...,:3].astype(float));G=np.where(m,L,0);w=m.astype(float);s=ndi.gaussian_filter(G,1.3)/np.maximum(ndi.gaussian_filter(w,1.3),.01)
    dk=m&(L<44);cl=m&(ndi.median_filter(np.where(m,s,0),3)>147)&~dk
    cl=ndi.binary_opening(cl,np.ones((2,2)))
    if maos is not None: cl|=maos&m&~dk
    if semclaro is not None: cl&=~semclaro
    pe=m&~dk&~cl
    o[dk,:3]=OUT
    for mk,gs,X in((pe,GP,X_PELO),(cl,GC,X_CLARO)):
        i=np.abs(L[...,None]-np.array(gs)).argmin(-1);o[mk,:3]=np.array(X)[i[mk]]
    return o
CORPOS_=dict(atletico=(3,(1144,677,1325,971),(1338,677,1519,969),1.0),esguio=(1,(1144,682,1322,968),(1340,682,1516,967),.95),cheinho=(2,(1142,683,1325,968),(1339,683,1523,966),1.16))
@lru_cache(None)
def corpo_arte(t):
    n,bf,bc,lg=CORPOS_[t];D={}
    for v,b in(('f',bf),('c',bc)):
        q=recorta(n,*b);q=assenta(reduz(q,80/q.shape[0]));O=esp(OS['corpo_f'])
        sem=[(1,faixa([(57,74),(57,104)],6)),(2,faixa(O['bE']+[O['mE']],2.2)),(3,faixa(O['bD']+[O['mD']],2.2)),(4,faixa(O['pE'][1:],3)),(5,faixa(O['pD'][1:],3)),(6,ret(40,136,49,140)),(7,ret(65,136,74,140))]
        lab,dk=separa(q,sem);q=pelagem(q,np.isin(lab,(2,3))&(yy>95.5),(np.abs(xx-57)<15)&(yy<112) if v=='c' else None);P=dict(ossos=O)
        for k,i in(('bE',2),('bD',3),('pE',4),('pD',5),('fE',6),('fD',7)):P[k]=parte(q,lab,dk,i)
        P['tr']=tronco(q,np.where(np.isin(lab,(4,5))&(yy<113)&(np.abs(xx-57)<14-(yy-104)*.6),1,lab),dk,1,(2,3),17,86)
        for k,i in(('pE',4),('pD',5)): P[k]=sobe(P[k],8)
        D[v]=P
    q=recorta(4,56,659,224,980);q=assenta(reduz(q,80/q.shape[0]),cx=57);O=OS['corpo_d']
    sem=[(1,ret(56,76,58,90)|ret(72,76,73,86)|ret(61,68,68,71)),(2,faixa(O['b']+[O['m']],2)),(4,faixa([(65,112),(63,128)],2.5)),(6,ret(61,136,72,140)),(8,ret(40,112,52,128))]
    lab,dk=separa(q,sem);D['dbg']=(q,lab);q=pelagem(q,(lab==2)&(yy>95.5));P=dict(ossos=O,lt=lg,lp=lg);quad=(lab==4)&(yy<107);l2=np.where(quad,1,lab)
    P['b']=parte(q,lab,dk,2);P['p']=sobe(parte(q,lab,dk,4),6);P['f']=parte(q,lab,dk,6);P['tr']=enche(q,l2,dk,1,2,57,73);D['d']=P;D['cauda_d']=parte(q,lab,dk,8);return D
def tronco(q,lab,dk,k,bracos,lx,ly):
    "tronco de frente/costas + o ombro que o braço cobre"
    l=lab.copy();l[np.isin(lab,bracos)&(np.abs(xx-57)<lx)&(yy<ly)]=k;return parte(q,l,dk,k)
def manga(o):
    o=o.copy();o[(np.abs(xx-57)<13.5)&(yy<82)]=0;return principal(o)
def desce(o,n):
    o=o.copy();c=(o[...,3]>0).sum(1)>5;t=np.where(c)[0].max();l=o[t-3].copy();o[t-2:min(H,t+n)]=l;return o
def sobe(o,n):
    "prolonga a peça para cima, por baixo da roupa de cima"
    o=o.copy();c=o[...,3]>0;t=np.where(c.any(1))[0].min();l=o[t+3].copy();a=max(0,t-n);o[a:t+3]=l;return o
def enche(q,lab,dk,k,b,x0,x1,suave=True):
    "tronco de perfil: completa o que o braço cobre com a cor ao lado"
    m=(lab==k)&(q[...,3]>0);ar=(lab==b)&(xx>=x0)&(xx<=x1);cheio=np.zeros((H,W),bool);o=q.copy();o[~m]=0;src=m&~dk&(lum(q[...,:3].astype(float))>30)
    for y in range(H):
        xs=np.where(src[y])[0];al=np.where(ar[y]|(dk[y]&(xx[y]>=x0)&(xx[y]<=x1)&(q[y,:,3]>0)))[0]
        if len(xs) and len(al):
            for x in al: o[y,x]=q[y,xs[np.abs(xs-x).argmin()]];cheio[y,x]=True
    if suave:
        p=o.copy()
        for y,x in zip(*np.where(cheio)):
            v=[p[j,x,:3] for j in range(max(0,y-4),min(H,y+5)) if cheio[j,x]];o[y,x,:3]=np.median(v,0)
    return bordas(o)
NOMES=['Jaqueta aviador','Jaqueta jeans','Jaqueta de couro','Jaqueta college','Moletom preto','Moletom patinha','Moletom vinho','Jaqueta militar','Suéter listrado','Suéter de tricô','Suéter gola alta','Camisa xadrez','Camiseta caveira','Camisa polo','Camisa com suspensório']
LONGOS=['Sobretudo preto','Trench coat','Capa com capuz','Traje encapuzado','Sobretudo com cachecol']
@lru_cache(None)
def casaco(k):
    D={};capa=k==17
    for n,v in((6,'f'),(7,'c')):
        q=recorta(n,*ordem(n)[k]);q=assenta(reduz(q,77/q.shape[0]));O=esp(OS['roupa_f']);O['tr']=[(57,70),(57,104),(57,128)]
        sem=[(1,ret(46,68,68,76)|ret(45,82,69,124)|ret(39,109,75,122)),(4,ret(44,130,50,132)),(5,ret(64,130,70,132)),(6,ret(38,136,49,140)),(7,ret(65,136,76,140))]
        if not capa: sem+=[(2,faixa(O['bE'],2)&(yy>79)&(yy<103)),(3,faixa(O['bD'],2)&(yy>79)&(yy<103))]
        lab,dk=separa(q,sem);P=dict(ossos=O,capa=capa)
        for z,i in(('bE',2),('bD',3),('pE',4),('pD',5),('fE',6),('fD',7)):
            if (lab==i).any(): P[z]=manga(parte(q,lab,dk,i)) if z[0]=='b' else parte(q,lab,dk,i)
        for z in('pE','pD','fE','fD'): P[z]=roupa(10)[v][z]
        for z in('pE','pD','fE','fD'): O[z]=roupa(10)[v]['ossos'][z]
        P['tr']=tronco(q,lab,dk,1,(2,3),17,88);D[v]=P
    q=recorta(8,*ordem(8)[k]);h=q.shape;q=assenta(reduz(q,77/q.shape[0]));bx=np.where((q[136:,:,3]>0).any(0))[0];q=np.roll(q,int(round(57.5-(bx.min()+bx.max())/2)),1)
    sem=[(1,ret(46,68,60,73)|ret(61,80,66,122)|ret(44,112,60,122)),(4,ret(49,130,56,132)),(6,ret(46,136,68,140))]
    if not capa: sem+=[(2,faixa([(51,84),(50,100)],2.5))]
    lab,dk=separa(q,sem);O=dict(OS['roupa_d']);O['tr']=[(57,70),(56.5,104),(55,128)]
    P=dict(ossos=O,capa=capa,p=roupa(10)['d']['p'],f=roupa(10)['d']['f'])
    if capa: P['tr']=parte(q,lab,dk,1)
    else: P['b']=parte(q,lab,dk,2);P['tr']=enche(q,lab,dk,1,2,46,62)
    D['d']=P;return D
@lru_cache(None)
def roupa(k):
    D={}
    for n,v in((6,'f'),(7,'c')):
        q=recorta(n,*ordem(n)[k]);q=assenta(reduz(q,76/q.shape[0]));O=esp(OS['roupa_f']);lab,dk=separa(q,sem_roupa_f(O))
        if k==13: O=dict(O);O['bE']=[(43.5,75.5),(37,86),(31.5,94)];O['bD']=[(114-x,y) for x,y in O['bE']]
        P=dict(ossos=O)
        for z,i in(('bE',2),('bD',3),('pE',4),('pD',5),('fE',6),('fD',7)):P[z]=manga(parte(q,lab,dk,i)) if z[0]=='b' else parte(q,lab,dk,i)
        P['tr']=tronco(q,lab,dk,1,(2,3),17,88);D[v]=P
    q=recorta(8,*ordem(8)[k]);q=assenta(reduz(q,76/q.shape[0]));sm=sem_roupa_d()
    if k==13: sm=[(1,sm[0][1]|ret(48,99,60,105)),(2,faixa([(50.5,82),(50,92)],2.5))]+sm[2:]
    lab,dk=separa(q,sm);l6=np.where(lab==7,6,lab);O=OS['roupa_d']
    if k==13: O=dict(O);O['b']=[(50.5,78),(50,86),(50,93)]
    D['d']=dict(ossos=O,b=parte(q,lab,dk,2),p=parte(q,lab,dk,4),f=parte(q,l6,dk,6),tr=enche(q,lab,dk,1,2,46,62,k not in(8,11)));return D
def cintura(P,prof):
    "faixa de cima da calça, refeita com o tecido dela"
    o=np.zeros((H,W,4),np.uint8)
    for z in(('p',) if prof else('pE','pD')):
        s=P[z];c=(s[...,3]>0)&(lum(s[...,:3].astype(float))>12);ys=np.where(c.sum(1)>6)[0];t=ys.min()+3
        for y in range(99,t+4):
            l=s[t+(y-99)%4];k=l[:,3]>0;o[y,k]=l[k]
    m=o[...,3]>0
    for y in range(99,118): # une as duas pernas no quadril
        xs=np.where(m[y])[0]
        if len(xs) and y<111:
            for x in range(xs.min(),xs.max()+1):
                if not m[y,x]: o[y,x]=o[y,xs[np.abs(xs-x).argmin()]]
    return bordas(o)
MG={'conjunto':('tr','bE','bD','b','pE','pD','p'),'cima':('tr','bE','bD','b'),'baixo':('pE','pD','p'),'pes':('fE','fD','f')}
def fora_(p,prof):
    "a barra esticada da calça só vale até 4 px depois do tornozelo (sem fiapo solto)"
    (x0,y0),(x1,y1)=p.pts[-2],p.pts[-1];l=np.hypot(x1-x0,y1-y0);dx,dy=(x1-x0)/l,(y1-y0)/l;u=(xx-x1)*dx+(yy-y1)*dy;w=np.abs(-(xx-x1)*dy+(yy-y1)*dx);return (u>(4 if prof else 7))|(w>8.5)
def quadro(D,lugar,r,c,corpo='atletico'):
    v=viste(r,c);u='d' if v=='e' else v;P=D[u];C_=corpo_arte(corpo)[u];q={k:P[k] for k in MG[lugar] if k in P};q['ossos']=P['ossos']
    if lugar=='baixo': q['tr']=cintura(P,u=='d')
    o=np.zeros((H,W,4),np.uint8);sk=esqueleto(*(par(r,c) if v=='e' else (r,c)));prof=u=='d';O=P['ossos'];OC=C_['ossos']
    final=None
    for p in sk:
        l=p.lado;e=p.esc if prof else p.esc*.6;im=None
        if p.nome=='tronco':
            if 'tr' in q:
                ex=p.eixo
                if len(O['tr'])==3:
                    ph=passo(c) if anda(r) else 0;h=ex[1];bal=sin(2*ph)*1.2 if anda(r) else 0
                    ex=(ex[0],h,(h[0]+bal,h[1]+(21 if r!=5 else 19)) if not (prof and r==5) else (h[0]-3,h[1]+19))
                im=move(q['tr'],O['tr'],ex)
                if P.get('capa'): final=im;im=None
        elif p.nome=='braco':
            k='b' if prof else 'b'+l
            if P.get('capa'): continue
            cb=move(C_[k],OC[k],p.pts)[...,3]>0
            if k in q: cb&=np.hypot(xx-p.pts[0][0],yy-p.pts[0][1])>13
            o[cb]=0
            if k in q:
                L_=0 if prof else (-1.3 if l=='E' else 1.3);im=move(q[k],O[k],[(x+L_,y) for x,y in p.pts],1,e)
        elif p.nome=='perna':
            k='p' if prof else 'p'+l
            if k in q:
                im=move(q[k],O[k],p.pts,1,e,folga(r,prof))
                if prof and r==5: im=alisa(im)
                kf='f'+k[1:];pp=[z for z in sk if z.nome=='pe' and z.lado==l][0];ex=move(desce(q[k],9),O[k],p.pts,1,e);sh=gira(D[u][kf],O[kf],pp.pos,pp.ang)[...,3]>0;ex[sh|(yy<p.pts[-1][1]-6)|fora_(p,prof)]=0;o=sobre(o,ex)
            elif lugar=='pes': cb=move(D[u][k],O[k],p.pts);o[cb[...,3]>0]=0
        elif p.nome=='pe':
            k='f' if prof else 'f'+l
            if k in q: im=gira(q[k],O[k],p.pos,p.ang,e)
            elif lugar=='baixo': cb=gira(C_[k],OC[k],p.pos,p.ang);o[cb[...,3]>0]=0
        if im is not None:o=sobre(o,im)
    if final is not None:o=sobre(o,final)
    o=tapa_furo(o);return o[:,::-1] if v=='e' else o
def quadro_corpo(t,r,c):
    v=viste(r,c);P=codigo(t)['d' if v=='e' else v];COD[0]=True
    try: o=boneco(r,c,P,None)
    finally: COD[0]=False
    return decodifica(o)
def chave_(q,S): a=q[...,:3].astype(int);k=(a[...,0]<<16)|(a[...,1]<<8)|a[...,2];return np.isin(k,[(r<<16)|(g<<8)|b for r,g,b in S])&(q[...,3]>0)
@lru_cache(None)
def codigo(t):
    D={}
    for v,P in corpo_arte(t).items():
        if v not in('f','c','d'): continue
        D[v]={k:(x if not (isinstance(x,np.ndarray) and x.ndim==3) else cod_(x)) for k,x in P.items()}
    return D
def cod_(q):
    o=q.copy();L=lum(q[...,:3].astype(float));cl=chave_(q,X_CLARO);pe=chave_(q,X_PELO);o[...,0]=np.where(cl,2,np.where(pe,1,0));o[...,1]=np.clip(L,0,255);o[...,2]=0;return o
def decodifica(o):
    q=o.copy();L=o[...,1].astype(float)
    for k,X in((1,X_PELO),(2,X_CLARO)):
        m=(o[...,0]==k)&(o[...,3]>0);i=np.abs(L[...,None]-np.array([lum(np.array(t,float)) for t in X])).argmin(-1);q[m,:3]=np.array(X)[i[m]]
    q[(o[...,0]==0)&(o[...,3]>0),:3]=OUT;return q
