"""Roupas v6: o corte e as dobras vêm das roupas do Vinicius; aqui só mudam estampa, comprimento e recorte (presos em cada membro)."""
from arte import *
from roupas import saia as saia_,pano,estampa,ROUPA as R0
from rig import cena,serra
FG=dict(tronco=4,braco=3,pulso=3,perna=2.5,canela=2.5)
@lru_cache(None)
def fonte(k,lugar,r,c):
    "quadro da roupa k: luz 0-1, onde tem pano, traço, e a que membro cada pixel pertence"
    q=quadro(roupa(k),lugar,r,c);op=q[...,3]>0;rgb=q[...,:3].astype(float);L=lum(rgb);ref=faixa_luz(k,lugar);dk=op&(L<ref[0]);t=np.interp(L,ref[1],ref[2]);sat=rgb.max(-1)-rgb.min(-1)
    sk=esqueleto(r,c,fs=FG);dono=np.full((H,W),99.);nm=np.full((H,W),-1)
    for i,p in enumerate(sk):
        if p.nome in(('tronco','braco','mao') if lugar=='cima' else ('tronco','perna','pe')):
            d=np.maximum(p.d,0);m=(d<3)&(d<=dono+.01);dono[m]=d[m];nm[m]=i
    f=nm<0
    if f.any() and not f.all(): ix=ndi.distance_transform_edt(f,return_distances=False,return_indices=True);nm=nm[ix[0],ix[1]]
    return q,op,t,dk,sat,sk,nm
@lru_cache(None)
def faixa_luz(k,lugar):
    "corte do traço e curva de luz (equalizada: pano preto e pano branco rendem o mesmo volume)"
    q=quadro(roupa(k),lugar,4,0);L=lum(q[...,:3].astype(float));m=q[...,3]>0;den=ndi.binary_erosion(m,iterations=2);c={12:15,14:60 if lugar=='cima' else 24}.get(k,26);v=L[den&(L>c)]
    if k==12: v=v[v<66]
    x=np.percentile(v,np.linspace(0,100,21))+np.arange(21)*1e-3;return c,x,np.linspace(0,1,21)*.6+.4*(x-x[0])/(x[-1]-x[0])
def tira(t,mau):
    "apaga um detalhe (caveira, suspensório) com a luz do pano em volta"
    if not mau.any(): return t
    mau=ndi.binary_dilation(mau);b=(~mau).astype(float);s=ndi.gaussian_filter(t*b,3)/np.maximum(ndi.gaussian_filter(b,3),.02);return np.where(mau,s,t)
def rotulos(sk,nm,f):
    "monta máscara por membro: f(parte) -> máscara"
    o=np.zeros((H,W),bool)
    for i,p in enumerate(sk):
        m=nm==i
        if m.any(): z=f(p);o[m]=np.broadcast_to(z,(H,W))[m]
    return o
def veste(r,c,k,lugar='cima',corta=None,cor2=None,extra=None,est=None,ganho=(.24,.52)):
    """corta(p)->onde some; cor2(p)->onde usa a 2ª cor; est = estampa; extra(img,...) desenha por cima"""
    v=viste(r,c);q,op,t,dk,sat,sk,nm=fonte(k,lugar,r,c);t=t.copy();op=op.copy();dk=dk.copy()
    R_,G,B=[q[...,i].astype(int) for i in range(3)]
    if k==12: bad=op&(lum(q[...,:3].astype(float))>74);t=tira(t,bad&rotulos(sk,nm,lambda p:p.nome=='tronco'))
    if k==12: # resto do contorno da caveira: risquinho solto no meio do peito
        l,n=ndi.label(dk&ndi.binary_erosion(op,iterations=2),np.ones((3,3)));s_=ndi.sum(dk,l,range(1,n+1));z=np.isin(l,[i+1 for i in range(n) if s_[i]<9])&rotulos(sk,nm,lambda p:p.nome=='tronco');t=tira(t,z);dk&=~z
    if k==14 and lugar=='cima':
        bad=op&(lum(q[...,:3].astype(float))<128)&ndi.binary_erosion(op,iterations=2)&rotulos(sk,nm,lambda p:((xy(p)[0]>(8 if v=='f' else 5))|(xy(p)[0]>1)&(np.abs(xx-57)>6.5)&(v!='d')) if p.nome=='tronco' else False);t=tira(t,bad);dk&=~ndi.binary_dilation(bad)|~ndi.binary_erosion(op)
    if corta:
        x=rotulos(sk,nm,corta)&op;op&=~x;bd=op&ndi.binary_dilation(x);dk|=bd
    img=np.zeros((H,W,4),np.uint8);tt=np.clip(ganho[0]+t*ganho[1],0,.99)
    pinta(img,op&~dk,'tecido',tt,.05)
    s=np.zeros((H,W),bool)
    if est: s|=rotulos(sk,nm,lambda p:estampa(p,est))
    c2=rotulos(sk,nm,cor2) if cor2 else np.zeros((H,W),bool)
    pinta(img,op&~dk&((s&~c2)|(c2&~s)),'tecido2',np.clip(tt*.9+.22,0,.95),.05)
    img[op&dk]=OUT+(255,)
    if extra: extra(img,op,sk,nm,v,tt)
    return img
T=lambda p:p.nome=='tronco'
def centro_(p,v,l):
    y,x=xy(p)
    return (np.abs(x)<l) if v=='f' else (x>9-l*.45) if v in'de' else np.zeros((H,W),bool)
def linha_(img,op,m,ra='tecido',i=0): z=m&op&(img[...,3]>0);img[z,:3]=RR[ra][i]
def decote_v(v,y0,ab):
    "abertura em V do colete e do paletó"
    return lambda p:(centro_(p,v,np.clip((y0-xy(p)[0])*ab,0,7))&(xy(p)[0]<y0)) if T(p) else False
def botoes(ys,v,ra='metal'):
    def f(img,op,sk,nm,v_,tt):
        if v!='f': return
        for i,p in enumerate(sk):
            if T(p):
                (x0,y0),(x1,y1)=p.eixo
                for y in ys:
                    a=int(round(x0+(x1-x0)*y));b=int(round(y0+(y1-y0)*y));
                    if op[b,a]: img[b,a,:3]=RR[ra][4];img[b+1,a,:3]=RR[ra][1]
    return f
def borda_v(v,y0,ab,lapela):
    f0=decote_v(v,y0,ab)
    def f(img,op,sk,nm,v_,tt):
        a=rotulos(sk,nm,f0);e=ndi.binary_dilation(a)&~a&rotulos(sk,nm,T);linha_(img,op,e,'tecido',0)
        if lapela:
            g=rotulos(sk,nm,lambda p:(centro_(p,v,np.clip((y0-xy(p)[0])*ab,0,7)+3.4*np.clip((y0-xy(p)[0])/12,0,1))&(xy(p)[0]<y0)) if T(p) else False)&~a&~e&op;pinta(img,g&(img[...,:3].sum(-1)>60),'tecido',np.clip(tt+.14,0,.99),.05);e2=ndi.binary_dilation(g)&~g&~a&~e&rotulos(sk,nm,lambda p:T(p)&(xy(p)[0]<y0+1) if T(p) else False);linha_(img,op,e2,'tecido',1)
    return f
def junta_(*fs):
    def f(*a):
        for g in fs: g(*a)
    return f
def por(b,t): o=b.copy();m=t[...,3]>0;o[m]=t[m];return o
def saiote(r,c,base,fs,est=None,prega=False,barra=None,cinto=False):
    "saia desenhada por cima da blusa e por baixo dos braços"
    def f(p,v,k):
        if p.nome!='saia': return []
        y,x=xy(p);n=(5.2 if not prega else 8.5);on=serra(p.v*n*.5+.35+(p.u*.10))*np.clip(p.u*1.5,0,1)*(.13 if not prega else .20);l=pano(p,np.ones((H,W),bool),'tecido',est);on=on+(.62-p.t)*.55;l=[(m,a,d+on) for m,a,d in l]
        if barra: l+=[(p.u>.89,barra,on+.08),(np.abs(p.u-.885)<.018,'tecido',-.6)]
        if cinto: l+=[(p.u<.13,'couro',.05),((np.abs(x)<2)&(p.u<.13)&(v=='f'),'metal',.2)]
        return l
    s=cena_saia(r,c,fs,f)
    if base is None: return s
    sk=esqueleto(r,c,fs=FG);br=np.zeros((H,W),bool)
    for p in sk:
        if p.nome in('braco','mao') and p.lado!='T': br|=p.d<=1.2
    m=(s[...,3]>0)&~(br&(base[...,3]>0));o=base.copy();y=np.where(s[...,3].any(1))[0].min()
    abaixo=(yy>y+2)&~br;o[abaixo&(base[...,3]>0)]=0;o[m]=s[m];return o
def cena_saia(r,c,fs,f):
    "só a saia, com os braços e mãos recortados por cima"
    return cena(r,c,fs,f)
SA=dict(tronco=1,braco=1,pulso=1)
def V6():
    vi=lambda r,c:'d' if viste(r,c)=='e' else viste(r,c)
    def mk(f):
        def g(r,c): return g(*par(r,c))[:,::-1] if viste(r,c)=='e' else f(r,c,viste(r,c))
        return g
    blusa=lambda r,c,**k:veste(r,c,12,**k)
    braco=lambda p:p.nome in('braco','mao')
    D={}
    D['camiseta']=mk(lambda r,c,v:blusa(r,c));D['camiseta_listra']=mk(lambda r,c,v:blusa(r,c,est='listra'))
    D['regata']=mk(lambda r,c,v:blusa(r,c,corta=lambda p:True if braco(p) else ((np.abs(xx-57)>10.2-np.clip(11-xy(p)[0],0,9)*.16)&(xy(p)[0]<14)|(np.hypot((xx-57)/5,xy(p)[0]/(8 if v=='f' else 4))<1)) if v!='d' else (np.hypot((xy(p)[1]+1)/5.5,(xy(p)[0]-8)/7)<1)))
    D['camisa']=mk(lambda r,c,v:veste(r,c,14))
    D['colete']=mk(lambda r,c,v:veste(r,c,14,cor2=lambda p:True if braco(p) else decote_v(v,19,.42)(p),extra=junta_(borda_v(v,19,.42,False),botoes((.54,.68,.82),v))))
    D['paleto']=mk(lambda r,c,v:veste(r,c,14,cor2=decote_v(v,27,.27),extra=junta_(borda_v(v,27,.27,True),botoes((.76,.88),v))))
    D['calca_risca']=mk(lambda r,c,v:veste(r,c,14,'baixo',est='risca'))
    D['shorts']=mk(lambda r,c,v:veste(r,c,13,'baixo',corta=lambda p:p.nome=='pe' or (p.nome=='perna')&(p.u>.46)))
    D['bermuda_xadrez']=mk(lambda r,c,v:veste(r,c,13,'baixo',corta=lambda p:p.nome=='pe' or (p.nome=='perna')&(p.u>.60),est='xadrez'))
    sf=lambda h,w,b:dict(tronco=.8,saia=(h,w,b))
    D['saia_curta']=mk(lambda r,c,v:saiote(r,c,None,sf(24,5,1.5),cinto=True));D['saia_prega']=mk(lambda r,c,v:saiote(r,c,None,sf(23,5.5,1.5),est='xadrez',prega=True))
    D['vestido']=mk(lambda r,c,v:saiote(r,c,blusa(r,c),sf(30,6.5,2),barra='tecido2'));D['vestido_flor']=mk(lambda r,c,v:saiote(r,c,blusa(r,c,est='flor'),sf(30,7,2),est='flor'))
    D['vestido_bola']=mk(lambda r,c,v:saiote(r,c,blusa(r,c,est='bolinha'),sf(28,8,2),est='bolinha',cinto=True));D['vestido_longo']=mk(lambda r,c,v:saiote(r,c,veste(r,c,14),sf(38,5.5,2.5),barra='tecido2'))
    D['tunica']=mk(lambda r,c,v:saiote(r,c,veste(r,c,14,cor2=lambda p:(p.nome=='braco')&(p.u>.84) if p.nome=='braco' else centro_(p,v,1.6) if T(p) else False),sf(34,4.5,2),barra='tecido2',cinto=True))
    D['terno']=mk(lambda r,c,v:por(veste(r,c,14,'baixo'),D['paleto'](r,c)))
    D['pijama']=mk(lambda r,c,v:por(veste(r,c,14,'baixo',est='risca'),veste(r,c,14,est='risca',extra=botoes((.3,.46,.62,.78),v))))
    def macacao(r,c,v):
        peito=(lambda p:T(p) and ((np.abs(xy(p)[1])<8.5)&(xy(p)[0]>15)|(np.abs(np.abs(xy(p)[1])-6.2)<1.5)&(xy(p)[0]<=16)|(xy(p)[0]>27))) if v=='f' else (lambda p:T(p) and ((xy(p)[0]>24)|(np.abs(np.abs(xy(p)[1])-(3+np.clip(xy(p)[0],0,24)*.12))<1.6))) if v=='c' else (lambda p:T(p) and ((xy(p)[0]>24-np.clip(xy(p)[1],0,9)*1.0)|(np.abs(xy(p)[1]-1)<1.5)))
        def ex(img,op,sk,nm,v_,tt):
            a=rotulos(sk,nm,lambda p:peito(p) if T(p) else False);e=ndi.binary_dilation(a)&~a&rotulos(sk,nm,T);linha_(img,op,e,'tecido',0)
            if v=='f':
                b=rotulos(sk,nm,lambda p:(np.abs(xy(p)[1])<4)&(np.abs(xy(p)[0]-22)<3.2) if T(p) else False);linha_(img,op,ndi.binary_dilation(b)&~b,'tecido',1)
                g=rotulos(sk,nm,lambda p:(np.abs(np.abs(xy(p)[1])-6.2)<1)&(np.abs(xy(p)[0]-16)<1) if T(p) else False);linha_(img,op,g,'metal',4)
        return por(veste(r,c,1,'baixo'),blusa(r,c,cor2=lambda p:True if braco(p) else ~np.broadcast_to(peito(p),(H,W)),extra=ex))
    D['macacao']=mk(macacao)
    return D
