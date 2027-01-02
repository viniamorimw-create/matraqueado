#!/usr/bin/env python3
"""Checklist do Módulo 9 em forma de programa. Precisa de pillow, numpy e scipy.
  python3 audita.py folha.png --celula 115x146 --quadros 8,8,8,8,4,4 --previa saida.png
  python3 audita.py prancha.png --grade 2x4 --fundo "#00FF00"
Só aponta: quem decide se é defeito é o olho, em 100% e ampliado. Sai com código 1 se houver ERRO."""
import argparse,sys
import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as ndi
V4=np.array([[0,1,0],[1,0,1],[0,1,0]]);V8=np.ones((3,3))
def hexa(s): s=s.lstrip('#');return np.array([int(s[i:i+2],16) for i in(0,2,4)])
def audita(a,cel=None,grade=None,quadros=None,fundo=None,chao=None,tol_altura=3):
    """a: RGBA uint8. devolve lista de (nível, regra, linha, coluna, texto)"""
    R=[];h,w=a.shape[:2];add=lambda n,r,t,l=None,c=None:R.append((n,r,l,c,t));rgb=a[...,:3].astype(int)
    if fundo is not None:
        d=np.abs(rgb-hexa(fundo)).sum(-1);bg=d==0;m=~bg
        for y,x in((0,0),(0,w-1),(h-1,0),(h-1,w-1)):
            if not bg[y,x]: add('ERRO','fundo',f'canto ({x},{y}) não é {fundo}')
        q=int(((d>0)&(d<90)).sum())
        if q: add('ERRO','halo',f'{q} px quase da cor do fundo (resíduo ou halo)')
    else:
        al=a[...,3];m=al>127;q=int(((al>0)&(al<255)).sum())
        if q: add('ERRO','alfa',f'{q} px semitransparentes (suavização)')
    if cel: cw,ch=cel;nl,nc=h//ch,w//cw
    else: nl,nc=grade;cw,ch=w//nc,h//nl
    if h%ch or w%cw: add('ERRO','dimensão',f'{w}x{h} não divide em células de {cw}x{ch}')
    if quadros and len(quadros)!=nl: add('ERRO','grade',f'{nl} linhas, esperava {len(quadros)}')
    vistos={}
    for l in range(nl):
        alt=[];pes=[];n=0;esp=quadros[l] if quadros and l<len(quadros) else None
        for c in range(nc):
            k=m[l*ch:l*ch+ch,c*cw:c*cw+cw];p=rgb[l*ch:l*ch+ch,c*cw:c*cw+cw]
            if not k.any():
                if esp and c<esp: add('ERRO','quadro','quadro vazio',l,c)
                continue
            n+=1
            if esp is not None and c>=esp: add('ERRO','quadro','quadro a mais numa área vazia',l,c)
            ys=np.where(k.any(1))[0];xs=np.where(k.any(0))[0];alt.append(ys[-1]-ys[0]+1);pes.append(ys[-1])
            if ys[0]==0 or xs[0]==0 or xs[-1]==cw-1 or ys[-1]==ch-1: add('ERRO','corte','desenho encosta na borda da célula',l,c)
            lb,t=ndi.label(k,V8);s=ndi.sum(k,lb,range(1,t+1))
            if t>1 and (s<12).any(): add('AVISO','solto',f'{int((s<12).sum())} pedacinho(s) solto(s)',l,c)
            lb,t=ndi.label(~k,V4);s=ndi.sum(~k,lb,range(1,t+1));f=int((s<=4).sum())
            if f: add('AVISO','buraco',f'{f} buraco(s) de até 4 px',l,c)
            cod=(p[...,0]<<16)|(p[...,1]<<8)|p[...,2];cod=np.where(k,cod,-1);z=np.pad(cod,1,constant_values=-2)
            ig=sum((z[1+dy:ch+1+dy,1+dx:cw+1+dx]==cod) for dy in(-1,0,1) for dx in(-1,0,1) if dy or dx);orf=k&(ig==0);pc=100*orf.sum()/k.sum()
            if pc>4: add('AVISO','ruído',f'{pc:.0f}% de pixels isolados (máx. 4%)',l,c)
            bd=k&~ndi.binary_erosion(k,V4);esc=(p.sum(-1)<190);ok=100*(bd&esc).sum()/bd.sum()
            if ok<85: add('AVISO','contorno',f'só {ok:.0f}% da borda é escura',l,c)
            cores=len(np.unique(cod[k]))
            if cores>64: add('AVISO','paleta',f'{cores} cores no quadro (máx. 64)',l,c)
            b=np.where(k[...,None],p,0).tobytes()
            if b in vistos: add('AVISO','repetido','igual a %d:%d'%tuple(i+1 for i in vistos[b]),l,c)
            else: vistos[b]=(l,c)
        if esp is not None and n!=esp: add('ERRO','contagem',f'{n} quadros, esperava {esp}',l)
        if len(alt)>1 and max(alt)-min(alt)>tol_altura: add('AVISO','altura',f'altura varia de {min(alt)} a {max(alt)} px',l)
        if chao is not None and pes and max(pes)!=chao: add('AVISO','chão',f'sola mais baixa em y={max(pes)}, esperava {chao}',l)
    return R
def previa(a,R,cw,ch,z=2):
    h,w=a.shape[:2];o=Image.new('RGB',(w*z,h*z),(75,98,104));i=Image.fromarray(a).resize((w*z,h*z),0);o.paste(i,(0,0),i);d=ImageDraw.Draw(o)
    for n,r,l,c,t in R:
        if l is not None and c is not None: x,y=c*cw*z,l*ch*z;d.rectangle((x,y,x+cw*z-1,y+ch*z-1),outline=(230,60,50) if n=='ERRO' else (240,180,60));d.text((x+3,y+2),r,fill='white')
    return o
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter);p.add_argument('folha');p.add_argument('--celula');p.add_argument('--grade',help='LINHASxCOLUNAS');p.add_argument('--quadros',help='quadros por linha, ex. 8,8,4');p.add_argument('--fundo');p.add_argument('--chao',type=int);p.add_argument('--previa')
    g=p.parse_args()
    if not(g.celula or g.grade): p.error('informe --celula ou --grade')
    a=np.array(Image.open(g.folha).convert('RGBA'));par=lambda s:tuple(map(int,s.lower().split('x')))
    R=audita(a,par(g.celula) if g.celula else None,par(g.grade) if g.grade else None,[int(x) for x in g.quadros.split(',')] if g.quadros else None,g.fundo,g.chao)
    for n,r,l,c,t in R: print(f"{n:5} {r:9} {'' if l is None else f'linha {l+1}'}{'' if c is None else f' quadro {c+1}'}: {t}")
    e=sum(r[0]=='ERRO' for r in R);print(f'{e} erro(s), {len(R)-e} aviso(s)')
    if g.previa:
        h,w=a.shape[:2];cw,ch=par(g.celula) if g.celula else (w//par(g.grade)[1],h//par(g.grade)[0]);previa(a,R,cw,ch).save(g.previa)
    sys.exit(1 if e else 0)
