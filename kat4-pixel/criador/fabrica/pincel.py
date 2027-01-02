"""Pincel do Criador v6: rampas com mudança de matiz, faixas chapadas com pontilhado só na emenda, mechas de pelo."""
from base import *
h_=lambda s:[hx(c) for c in s.split()]
# rampas de desenho (paleta do Purim do jogo). As de base.py continuam sendo a chave de cor do app.
RR={'pelo':h_('#2e1512 #40201a #552c21 #6b3a29 #844b31 #9d613f #b77b52'),
'claro':h_('#7d6458 #a08670 #b49278 #d2b394 #ead2b2 #fbeedd'),
'mancha':h_('#1a1011 #271918 #33211d #4a302a #63423a #7d5648'),
'rosa':h_('#6e3634 #8f4b48 #b0625c #d08a80 #e6aaa0'),
'olho':h_('#1d3f67 #3f7fb1 #8cc8e9'),
'tecido':h_('#350f1c #4a1420 #6d1c28 #8f2a31 #b23c3c #cf5a4c #e38467'),
'tecido2':h_('#6b5748 #8d7a63 #b5a183 #d8c6a2 #f0e4c6 #fff6de'),
'couro':h_('#1f100d #331b14 #47281d #653a28 #865235 #a9744c #c6966a'),
'metal':h_('#5c3714 #8b5a1d #b27f2f #d0a141 #f2d27c #fff0b0'),
'mancha_':h_('#15131c #25222f #3b3747 #5c576c #8d89a3')}
CHAVE_={t for l in R.values() for t in l}
def indice(ra,t,x0=0,y0=0,faixa=.13):
    "luz 0-1 -> degrau da rampa; só a beirada entre dois degraus é pontilhada"
    faixa=0   # aula avançada: nada de pontilhado no lugar de sombra
    n=len(RR[ra]);v=np.clip(np.asarray(t,float),0,.9999)*n;k=np.floor(v);f=v-k;h,w=v.shape
    ad=((np.add.outer(np.arange(h)+y0,np.arange(w)+x0))%2==0)
    k=np.where((f<faixa)&ad,k-1,np.where((f>1-faixa)&ad,k+1,k));return np.clip(k,0,n-1).astype(int)
def pinta(img,m,ra,t,faixa=.13):
    t=np.broadcast_to(t,m.shape);i=indice(ra,t,faixa=faixa);img[m]=np.dstack([np.array(RR[ra],np.uint8)[i],np.full(m.shape,255,np.uint8)])[m]
def limpa(img):
    "tira ponto solto: pixel de cor sem nenhum vizinho igual e parecido com a volta"
    a=img.astype(int);m=img[...,3]>0;p=np.pad(a,((1,1),(1,1),(0,0)));viz=[p[:-2,1:-1],p[2:,1:-1],p[1:-1,:-2],p[1:-1,2:]]
    ig=sum((np.abs(v[...,:3]-a[...,:3]).sum(-1)==0)&(v[...,3]>0) for v in viz);n=sum((v[...,3]>0) for v in viz);out=img.copy()
    for y,x in zip(*np.where(m&(ig==0)&(n>1))):
        if a[y,x,:3].sum()<60: continue
        vs=[tuple(v[y,x,:3]) for v in viz if v[y,x,3]>0];c=max(set(vs),key=vs.count)
        if np.abs(np.array(c)-a[y,x,:3]).sum()<95: out[y,x,:3]=c
    return out
def junta(img,vezes=2,lim=170):
    "agrupa: pixel sem nenhum vizinho da mesma cor vira a cor do vizinho mais parecido"
    a=img.copy()
    for _ in range(vezes):
        c=a[...,:3].astype(int);m=a[...,3]>0;z=np.pad(c,((1,1),(1,1),(0,0)));zm=np.pad(m,1);D=[];V=[]
        for dy in(-1,0,1):
            for dx in(-1,0,1):
                if dy or dx: v=z[1+dy:z.shape[0]-1+dy,1+dx:z.shape[1]-1+dx];D.append(np.where(zm[1+dy:zm.shape[0]-1+dy,1+dx:zm.shape[1]-1+dx],np.abs(v-c).sum(-1),9999));V.append(v)
        D=np.array(D);so=m&(D.min(0)>0)&(D.min(0)<lim);k=D.argmin(0);V=np.array(V);n=np.take_along_axis(V,k[None,...,None],0)[0];a[so,:3]=n[so]
    return a
