"""Lê a folha de modelo (arte_origem/11): separa a cabeça em regiões (pelo, claro, mancha, rosa) e luz, em 5x."""
from base import *
from functools import lru_cache
K=5;S=.205*K
REF=np.array(Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'arte_origem','11_modelo_gato.webp')).convert('RGB')).astype(float)
# vista: (x do centro, y do queixo) na folha
CENTRO={'f':(275,264),'c':(794,262),'d':(1325,262)}
YF,XF=np.mgrid[:H*K,:W*K].astype(float);XF=(XF+.5)/K-.5-57;YF=(YF+.5)/K-.5-67     # px do jogo, a partir do queixo
REG=['nada','pelo','claro','mancha','rosa','linha']
def lum(a): return a[...,0]*.3+a[...,1]*.59+a[...,2]*.11
def amostra(v,dx=0,dy=0):
    "traz a folha para a tela 5x, com o queixo na âncora"
    cx,cy=CENTRO[v];ix=np.rint(cx+(XF+dx)/.205).astype(int);iy=np.rint(cy+(YF+dy)/.205).astype(int);ok=(ix>=0)&(ix<REF.shape[1])&(iy>=0)&(iy<REF.shape[0])
    o=np.zeros(XF.shape+(3,));o[...]=(255,0,255);o[ok]=REF[iy[ok],ix[ok]];return o
def fundo(a): return (a[...,0]>150)&(a[...,2]>150)&(a[...,1]<a[...,0]*.55)|(np.abs(a[...,0]-a[...,2])<34)&(a[...,0]-a[...,1]>70)
def el(x,y,rx,ry): return np.hypot((XF-x)/rx,(YF-y)/ry)
@lru_cache(None)
def cabeca_ref(v):
    """devolve (região, luz 0-1) da cabeça inteira, sem bigode e sem olho"""
    a=amostra(v);m=~fundo(a);m=ndi.binary_opening(m,np.ones((5,5)));L=lum(a)
    R_,G,B=a[...,0],a[...,1],a[...,2]
    reg=np.zeros(m.shape,int);reg[m]=1
    sg=ndi.median_filter(L,7)
    claro=m&(L>118)&(G>R_*.70);rosa=m&(R_>112)&(G<R_*.70)&(B>G*.72)&(L>70)&(YF<-28)
    reg[claro]=2;reg[rosa]=4;reg[m&(L<24)]=5
    return a,m,L,reg
