"""Acabamento da aula avançada: luz do mesmo lado em todas as vistas, hierarquia de linhas, sombra de contato,
cor igual entre vistas e pixels em grupos (sem pontilhado)."""
from rig import *
import pincel
from arte import X_PELO,X_CLARO
LU=lambda a:np.asarray(a,float)@np.array([.30,.59,.11])
RAM={k:sorted({*l,*R.get(k,[])},key=LU) for k,l in pincel.RR.items()}
_j={t for l in RAM.values() for t in l};RAM['pelo_x']=sorted(set(X_PELO)-_j,key=LU);RAM['claro_x']=sorted(set(X_CLARO)-_j,key=LU)
DONO={t:k for k,l in RAM.items() for t in l};_cod=lambda a:(a[...,0].astype(int)<<16)|(a[...,1].astype(int)<<8)|a[...,2]
_KC=np.array(sorted((t[0]<<16)|(t[1]<<8)|t[2] for t in DONO));_NR=list(RAM);_KR=np.array([_NR.index(DONO[(k>>16,k>>8&255,k&255)]) for k in _KC])
def rampa_de(q):
    "-1 = cor livre (arte do Vinicius); senão o índice da rampa-chave"
    c=_cod(q);i=np.clip(np.searchsorted(_KC,c),0,len(_KC)-1);return np.where((_KC[i]==c)&(q[...,3]>0),_KR[i],-1)
def clareia(q,m,L2):
    "leva os pixels de m pra luz L2, sem sair da rampa (peça recolorível) ou da matiz (arte)"
    m=m&(q[...,3]>0)
    if not m.any(): return
    rd=rampa_de(q);L=LU(q[...,:3])
    for i in np.unique(rd[m]):
        k=m&(rd==i)
        if i<0: f=np.clip(L2[k]/np.maximum(L[k],4),.3,1.7);q[k,:3]=np.clip(q[k,:3]*f[:,None],0,255).astype(np.uint8)
        else: P=np.array(RAM[_NR[i]]);q[k,:3]=P[np.abs(L2[k][:,None]-LU(P)[None]).argmin(1)]
def escuro(q): return (q[...,3]>0)&(q[...,:3].astype(int).sum(-1)<78)
def vira_luz(q,m,nx):
    "se a região está mais clara do lado direito da tela, inverte só a inclinação da luz; a textura fica"
    k=m&(q[...,3]>0)&~escuro(q);rd=rampa_de(q)
    for i in np.unique(rd[k]):
        z=k&(rd==i)
        if z.sum()<25: continue
        L=LU(q[...,:3]);x=np.clip(nx,-1,1);X=x[z]-x[z].mean();v=(X*X).sum()
        if v<1: continue
        b=(X*L[z]).sum()/v
        if b>2.5: clareia(q,z,L-2*min(b,26)*(x-x[z].mean()))
def membros(r,c,slot):
    sk=esqueleto(r,c,fs=dict(tronco=4,braco=3,pulso=3,perna=2.5,canela=2.5) if slot!='corpo' else None);dono=np.full((H,W),99.);nm=np.full((H,W),-1)
    ok={'cima':('tronco','braco','mao'),'baixo':('tronco','perna'),'pes':('pe','perna')}.get(slot)
    for i,p in enumerate(sk):
        if ok and p.nome not in ok: continue
        d=np.maximum(p.d,0);m=(d<4)&(d<=dono+.01);dono[m]=d[m];nm[m]=i
    return sk,nm
def linhas(q,rosto_=None):
    """traço de fora é o mais escuro; linha de dentro usa o tom fundo do próprio material;
    onde a luz bate (borda de cima/esquerda) o contorno também clareia um pouco"""
    m=q[...,3]>0;D=escuro(q);z=np.pad(m,1);cima,esq=~z[:-2,1:-1],~z[1:-1,:-2];borda=m&~ndi.binary_erosion(m,np.array([[0,1,0],[1,1,1],[0,1,0]]))
    v=m&~D
    if not v.any(): return q
    ix=ndi.distance_transform_edt(~v,return_indices=True);d,ix=ix[0],ix[1];per=d<2.3;viz=q[ix[0],ix[1]];rd=rampa_de(viz);o=q.copy()
    alvo=D&per&~borda
    if rosto_ is not None: alvo&=~rosto_
    luz=D&per&borda&cima&(esq|np.roll(esq,1,1))
    for sel,f,g in((alvo,.34,0),(luz,.42,0)):
        for i in np.unique(rd[sel]):
            k=sel&(rd==i)
            if i<0:
                c=viz[k,:3].astype(float)*f;s=c.sum(1);c*=np.clip(150/np.maximum(s,1),0,1)[:,None];o[k,:3]=np.maximum(c,np.array(OUT)).astype(np.uint8)
            else: n=_NR[i];P=RAM[n if n not in('claro','claro_x','tecido2','metal') else 'pelo' if n[:5]=='claro' else 'couro'];o[k,:3]=P[0]
    return o
def contato(q,r,c,slot):
    "sombra debaixo do queixo (roupa e corpo) e debaixo da barra da blusa (calça)"
    a=ancora(r,c);f=np.ones((H,W));v=viste(r,c)
    if slot in('corpo','cima','conjunto'): y=yy-(a[1]-(0 if v!='c' else 1));x=np.abs(xx-a[0]);f=np.where((x<12.5-np.clip(y,0,9)*.9)&(y>-4)&(y<3.2),.62,np.where((x<12-np.clip(y,0,9)*.9)&(y>=3.2)&(y<5.2),.80,1))
    elif slot=='baixo': y=yy-(106+bal(r,c)-(3 if r==5 else 0));f=np.where((y>=0)&(y<2.6),.66,np.where((y>=2.6)&(y<4.2),.82,1))
    m=(f<1)&(q[...,3]>0)&~escuro(q)
    if m.any(): clareia(q,m,LU(q[...,:3])*f)
def acaba(q,r,c,slot):
    if not (q[...,3]>0).any() or slot in('olhos',): return q
    q=q.copy();v=viste(r,c)
    if slot in('corpo','cima','baixo','conjunto','pes'):
        sk,nm=membros(r,c,slot)
        for i,p in enumerate(sk):
            if (nm==i).any(): vira_luz(q,nm==i,p.nx)
        contato(q,r,c,slot);return linhas(q)
    if slot in('cabeca','chapeu'):
        a=ancora(r,c)
        if slot=='cabeca' and v!='c': # risquinho escuro solto na bochecha não tem função
            D=escuro(q);l,n=ndi.label(D,np.ones((3,3)));t=np.bincount(l.ravel());t[0]=99;s=0 if v=='f' else 17 if v=='d' else -17
            x=(t[l]<5)&D&~((np.abs(xx-a[0]-s)<7)&(yy>a[1]-14));x&=ndi.binary_erosion(q[...,3]>0)
            if x.any(): ix=ndi.distance_transform_edt(D|(q[...,3]==0),return_distances=False,return_indices=True);q[x]=q[ix[0],ix[1]][x]
        vira_luz(q,q[...,3]>0,(xx-a[0])/22)
        if v=='c': rs=None
        else: s=0 if v=='f' else 17 if v=='d' else -17;rs=(np.abs(xx-a[0]-s)<8)&(yy>a[1]-15)
        return linhas(q,rs)
    return linhas(q) if slot!='cauda' else q
def grupos(q,mi=3,lim=95):
    "grupo com menos de mi pixels e cor parecida com a volta se junta ao vizinho (2 a 5 px é o menor detalhe)"
    q=q.copy()
    for _ in range(2):
        c=_cod(q);m=q[...,3]>0;peq=np.zeros((H,W),bool)
        for u in np.unique(c[m]):
            l,n=ndi.label(m&(c==u))
            if n: s=np.bincount(l.ravel());s[0]=99;peq|=s[l]<mi
        peq&=~escuro(q);ys,xs=np.where(peq);o=q.copy()
        for y,x in zip(ys,xs):
            vz={}
            for dy,dx in((-1,0),(1,0),(0,-1),(0,1),(-1,-1),(1,1),(-1,1),(1,-1)):
                a,b=y+dy,x+dx
                if 0<=a<H and 0<=b<W and m[a,b] and not peq[a,b]: t=tuple(int(z) for z in q[a,b,:3]);vz[t]=vz.get(t,0)+(2 if dy*dx==0 else 1)
            vz={t:n for t,n in vz.items() if sum(t)>=78 and sum(abs(t[i]-int(q[y,x,i])) for i in range(3))<lim}
            if vz: o[y,x,:3]=max(vz,key=vz.get)
        q=o
    return q
def iguala(ref,alvo):
    """cor igual à da frente: separa as famílias de matiz das duas vistas, casa cada uma com a sua e iguala matiz e escala de luz
    (por posição na escala, então sombra continua sombra). devolve f(quadro)"""
    def fam(q):
        m=(q[...,3]>0)&~escuro(q)&ndi.binary_erosion(q[...,3]>0);p=q[m][:,:3].astype(float)
        if len(p)<40: return []
        cr=(p-p.mean(1,keepdims=True))/np.maximum(p.mean(1,keepdims=True),18);C=[cr[0]]
        while len(C)<4:
            d=np.min([((cr-k)**2).sum(1) for k in C],0);j=np.argsort(d)[int(len(d)*.97)]
            if d[j]<.07: break
            C.append(cr[j])
        C=np.array(C)
        for _ in range(12): l=((cr[:,None]-C[None])**2).sum(-1).argmin(1);C=np.array([cr[l==i].mean(0) if (l==i).any() else C[i] for i in range(len(C))])
        return [(C[i],np.percentile(p[l==i].mean(1),np.linspace(4,96,9)),(l==i).mean()) for i in range(len(C)) if (l==i).mean()>.07]
    A,B=fam(ref),fam(alvo)
    if not A or not B: return lambda q:q
    par_=[]
    for cb,lb,nb in B:
        d,ca,la=min(((((ca-cb)**2).sum()**.5+abs(la[4]-lb[4])/160-.6*na,ca,la) for ca,la,na in A),key=lambda z:z[0]);par_.append((cb,lb+np.arange(9)*1e-3,ca,la) if d<.45 else (cb,lb+np.arange(9)*1e-3,cb,lb))
    def f(q):
        m=(q[...,3]>0)&~escuro(q)
        if not m.any(): return q
        o=q.copy();p=q[m][:,:3].astype(float);L=p.mean(1);cr=(p-L[:,None])/np.maximum(L[:,None],18);i=np.array([((cr-z[0])**2).sum(1) for z in par_]).argmin(0);r=p.copy()
        for j,(cb,lb,ca,la) in enumerate(par_):
            k=i==j;L2=np.clip(la[4]+(L[k]-lb[4])*np.clip((la[7]-la[1])/max(lb[7]-lb[1],4),.75,1.2),la[0]*.6,max(la[-1]*1.08,1));r[k]=L2[:,None]*(1+cr[k]+(ca-cb))
        o[m,:3]=np.clip(r,0,255).astype(np.uint8);return o
    return f
