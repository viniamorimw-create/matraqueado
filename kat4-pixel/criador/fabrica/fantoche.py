"""Move a arte pronta (pose parada) com o esqueleto do Criador. A arte não é redesenhada: cada pedaço só gira e desliza com o osso dele."""
from rig import *
from norm import recorta,reduz,poe as assenta,ordem,C
import heapq
COD=[False]   # corpo: a arte viaja codificada (região, luz), pra sombra não virar cor solta
def escurece(o,e):
    if COD[0]: o[...,1]=(o[...,1]*(1-e*1.5)).astype(np.uint8)
    else: o[...,:3]=(o[...,:3]*(1-e*1.5)).astype(np.uint8)
def folga(r,prof): return None if not prof or r==4 else 4 if r==5 or corre(r) else 6
def lum(a): return a[...,0]*.3+a[...,1]*.59+a[...,2]*.11
def separa(q,sem):
    """divide a figura em partes; sementes crescem até o traço escuro"""
    rgb=q[...,:3].astype(float);op=q[...,3]>0;L=lum(rgb);ref=np.percentile(L[op],8);dk=op&(L<max(14,min(34,ref+7)))
    D=np.full((H,W),1e9);lab=np.zeros((H,W),int);f=[]
    for k,m in sem:
        for y,x in zip(*np.where(m&op&~dk)):
            D[y,x]=0;lab[y,x]=k;heapq.heappush(f,(0,y,x))
    while f:
        d,y,x=heapq.heappop(f)
        if d>D[y,x]: continue
        for a,b in((y+1,x),(y-1,x),(y,x+1),(y,x-1)):
            if 0<=a<H and 0<=b<W and op[a,b]:
                e=d+1+np.abs(rgb[a,b]-rgb[y,x]).sum()*.08+(22 if dk[a,b] else 0)
                if e<D[a,b]: D[a,b]=e;lab[a,b]=lab[y,x];heapq.heappush(f,(e,a,b))
    return lab,dk
def faixa(pts,r): return capsula([tuple(p) for p in pts],[r]*len(pts),'x').m
def parte(q,lab,dk,k,extra=None):
    """recorta uma parte levando o traço que a cerca"""
    m=lab==k;m|=dk&(q[...,3]>0)&ndi.binary_dilation(m&~dk,np.ones((3,3)),iterations=2);o=q.copy();o[~m]=0;return principal(o)
def principal(o):
    'só o pedaço grande: pontinhos de outra parte ficam de fora'
    l,n=ndi.label(o[...,3]>0,np.ones((3,3)))
    if n>1:
        t=ndi.sum(o[...,3]>0,l,range(1,n+1));o=o.copy();o[np.isin(l,[i+1 for i in range(n) if t[i]<.3*t.max()])]=0
    return o
def bordas(o):
    "garante traço fechado"
    m=o[...,3]>0;L=lum(o[...,:3].astype(float));e=m&ndi.binary_dilation(~m);b=e&(L>45);o=o.copy();o[b,:3]=(o[b,:3]*.25+np.array(OUT)*.75).astype(np.uint8);return o
_N={}
def nitido(src):
    "amplia 4x redondando só os degraus (scale2x duas vezes): girar a partir daqui não serrilha nem inventa cor"
    k=src.tobytes()
    if k not in _N:
        if len(_N)>400: _N.clear()
        a=src.astype(np.uint32);p=np.where(a[...,3]>0,(a[...,0]<<16)|(a[...,1]<<8)|a[...,2]|(1<<24),0).astype(np.int64)
        for _ in range(2):
            z=np.pad(p,1);A,B,C,D=z[:-2,1:-1],z[1:-1,2:],z[1:-1,:-2],z[2:,1:-1];o=np.repeat(np.repeat(p,2,0),2,1)
            o[::2,::2]=np.where((C==A)&(C!=D)&(A!=B),A,p);o[::2,1::2]=np.where((A==B)&(A!=C)&(B!=D),B,p);o[1::2,::2]=np.where((D==C)&(D!=B)&(C!=A),C,p);o[1::2,1::2]=np.where((B==D)&(B!=A)&(D!=C),D,p);p=o
        _N[k]=np.dstack([p>>16&255,p>>8&255,p&255,np.where(p>0,255,0)]).astype(np.uint8)
    return _N[k]
def colhe(src,SX,SY):
    g=nitido(src);ix=np.floor((SX+.5)*4).astype(int);iy=np.floor((SY+.5)*4).astype(int);ok=(ix>=0)&(ix<W*4)&(iy>=0)&(iy<H*4);o=np.zeros((H,W,4),np.uint8);o[ok]=g[iy[ok],ix[ok]];return o
def arremate(q,contorno=True):
    "acabamento do checklist: sem pedacinho solto, sem buraquinho, borda sempre escura"
    m=q[...,3]>0
    if not m.any(): return q
    q=q.copy();l,k=ndi.label(m,np.ones((3,3)));t=ndi.sum(m,l,range(1,k+1))
    if k>1 and t.max()>30: q[np.isin(l,[i+1 for i in range(k) if t[i]<14])]=0
    q=tapa_furo(q,5)
    if contorno:
        m=q[...,3]>0;z=np.pad(m,1,constant_values=True);e=m&z[:-2,1:-1]&z[2:,1:-1]&z[1:-1,:-2]&z[1:-1,2:];b=m&~e&ndi.binary_dilation(e)&(q[...,:3].astype(int).sum(-1)>190);q[b,:3]=OUT
    return q
def move(src,so,to,larg=1.,esc=0.,raiz=None):
    """leva src (ossos so) para os ossos to; raiz = quantos px a peça pode passar antes do primeiro osso"""
    if len(to)==4 and len(so)==3: to=[to[0],to[2],to[3]]   # sentado de frente: coxa encurtada
    if len(to)==2 and len(so)==3: to=[to[0],((to[0][0]+to[1][0])/2,(to[0][1]+to[1][1])/2),to[1]]
    bi=np.full((H,W),1e9);canto=np.zeros((H,W),bool);SX=np.zeros((H,W));SY=np.zeros((H,W));n=len(so)-1
    for i in range(n):
        a,b=map(np.array,(to[i],to[i+1]));p,q=map(np.array,(so[i],so[i+1]));lt=max(np.hypot(*(b-a)),.1);ls=max(np.hypot(*(q-p)),.1);d=(b-a)/lt;e=(q-p)/ls
        X,Y=xx-a[0],yy-a[1];t=X*d[0]+Y*d[1];s=-X*d[1]+Y*d[0];tc=np.clip(t,0,lt);dist=np.hypot(t-tc,s)
        if i>0: dist+=.01
        ts=np.where(t<0,t if i==0 else t,np.where(t>lt,ls+(t-lt),t*ls/lt));m=dist<bi
        bi=np.where(m,dist,bi);ss=s/larg;SX=np.where(m,p[0]+e[0]*ts-e[1]*ss,SX);SY=np.where(m,p[1]+e[1]*ts+e[0]*ss,SY)
        canto=np.where(m,((i<n-1)&(t>lt+5.5))|((i>0)&(t<-5.5)),canto)
        if i==0 and raiz is not None: fora=m&(t<-raiz)
        elif raiz is not None: fora&=~m
    o=colhe(src,SX,SY)
    o[canto]=0
    if raiz is not None:o[fora]=0
    o=espinho(o)
    if esc: escurece(o,esc)
    return o
def espinho(o):
    'tira pontas soltas de 1 px que a rotação deixa'
    for _ in range(2):
        m=o[...,3]>0;p=np.pad(m,1).astype(int);n=p[:-2,1:-1]+p[2:,1:-1]+p[1:-1,:-2]+p[1:-1,2:];o[m&(n<2)]=0
    return o
def alisa(o):
    m=o[...,3]>0;k=ndi.binary_dilation(ndi.binary_opening(m,np.ones((3,3))),np.ones((2,2)))&m;o=o.copy();o[~k]=0;return o
def gira(src,c,to,ang,esc=0.):
    """pé e calçado: peça rígida em volta do centro"""
    X,Y=xx-to[0],yy-to[1];ca,sa=cos(ang),sin(ang);o=colhe(src,c[0]+X*ca+Y*sa,c[1]-X*sa+Y*ca)
    if esc: escurece(o,esc)
    return o
def sobre(b,t):
    o=b.copy();m=t[...,3]>0;o[m]=t[m];return o
# ---------- ossos da arte parada (medidos nas folhas) ----------
OS={
'corpo_f':dict(bE=[(44,75),(39.5,86),(37.5,95)],mE=(37.5,100),tr=[(57,70),(57,106)],pE=[(50,105),(48.5,120),(47.5,130)],fE=(44.5,138)),
'roupa_f':dict(bE=[(43.5,75.5),(35.5,91),(30.5,105.5)],tr=[(57,70),(57,108)],pE=[(50,106),(48,119),(46.5,130)],fE=(43.5,138)),
'corpo_d':dict(b=[(64.5,75),(65.5,86),(68,95)],m=(69,100),tr=[(65,70),(65,106)],p=[(65,105),(66,119),(62.5,130)],f=(66.5,138)),
'roupa_d':dict(b=[(50.5,78),(50,92),(50,106)],tr=[(57,70),(56.5,108)],p=[(55,106),(54.5,119),(54,130)],f=(56.5,138)),
}
def esp(o): # lado direito = espelho das medidas
    e=dict(o);
    for a,b in(('bE','bD'),('pE','pD')):
        if a in o:e[b]=[(114-x,y) for x,y in o[a]]
    for a,b in(('mE','mD'),('fE','fD')):
        if a in o:e[b]=(114-o[a][0],o[a][1])
    return e
def tapa_furo(o,n=7):
    "fecha buraquinho que sobra entre duas peças que giram"
    m=o[...,3]>0;l,k=ndi.label(~m)
    if k<2: return o
    t=ndi.sum(~m,l,range(1,k+1));f=np.isin(l,[i+1 for i in range(k) if t[i]<=n])
    if f.any(): ix=ndi.distance_transform_edt(~m,return_distances=False,return_indices=True);o=o.copy();o[f]=o[ix[0],ix[1]][f]
    return o
def virilha(o):
    "sentado de frente: fecha o vão entre a barriga e as coxas"
    m=o[...,3]>0;f=ndi.binary_closing(np.pad(m,12),np.ones((9,15)))[12:-12,12:-12]&~m&(yy>98)&(yy<114)&(np.abs(xx-57)<13);ix=ndi.distance_transform_edt(~m,return_distances=False,return_indices=True);o=o.copy();o[f]=o[ix[0],ix[1]][f];return o
def boneco(r,c,pecas,cam):
    """monta o quadro: pecas={'tronco':img,'bE':..} ; cam(nome) diz se a camada entra (None = o corpo tapa)"""
    v=viste(r,c);o=np.zeros((H,W,4),np.uint8);sk=esqueleto(*(par(r,c) if v=='e' else (r,c)));O=pecas['ossos'];prof=v in'de'
    for p in sk:
        l=p.lado;im=None
        if p.nome=='tronco' and 'tr' in pecas: im=move(pecas['tr'],O['tr'],p.eixo,pecas.get('lt',1))
        elif p.nome=='braco':
            k='b' if prof else 'b'+l
            if k in pecas: im=move(pecas[k],O[k],p.pts if not pecas.get('ateh') else p.pts,1,p.esc if prof else p.esc*.6)
        elif p.nome=='perna':
            k='p' if prof else 'p'+l
            if k in pecas: im=move(pecas[k],O[k],p.pts,pecas.get('lp',1),p.esc if prof else p.esc*.6,folga(r,prof));im=alisa(im) if prof and r==5 else im
        elif p.nome=='pe':
            k='f' if prof else 'f'+l
            if k in pecas: im=gira(pecas[k],O[k],p.pos,p.ang,p.esc if prof else p.esc*.6)
        if im is not None: o=sobre(o,im)
        elif cam: # parte do corpo que fica na frente desta roupa
            m=ndi.binary_dilation(p.m) if cam(p) else None
            if m is not None:o[m]=0
    o=tapa_furo(virilha(o) if r==5 and not prof else o);return o[:,::-1] if v=='e' else o
