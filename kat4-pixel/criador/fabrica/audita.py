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
def vistas(a,cw,ch,l,n):
    "compara as vistas de uma linha (parado): lado da luz, cor média e densidade de detalhe"
    R=[];D=[]
    for c in range(n):
        q=a[l*ch:l*ch+ch,c*cw:c*cw+cw];m=(q[...,3]>127)&(q[...,:3].astype(int).sum(-1)>78)
        if m.sum()<50: continue
        p=q[...,:3].astype(float);L=p@np.array([.3,.59,.11]);ys,xs=np.where(m)
        # inclinação da luz dentro de cada faixa horizontal de 12 px, sem confundir com troca de material
        s=[]
        for y in range(ys.min(),ys.max(),12):
            k=m[y:y+12];X=np.where(k)[1].astype(float);v=L[y:y+12][k]
            if len(X)>30 and X.std()>3: s.append(np.polyfit((X-X.mean())/X.std(),v,1)[0])
        g=np.abs(np.diff(L,axis=1))[m[:,1:]&m[:,:-1]];D.append((c,float(np.mean(s)) if s else 0,p[m].mean(0),float((g>9).mean())))
    if len(D)<2: return R
    dm=np.mean([d[3] for d in D])
    for c,lz,cor,de in D:
        if lz>6: R.append(('AVISO','luz',l,c,f'mais claro do lado direito da tela ({lz:+.0f}); a luz do padrão vem de cima e da esquerda'))
        if abs(de-dm)>.14: R.append(('AVISO','densidade',l,c,f'{de*100:.0f}% de detalhe, média das vistas {dm*100:.0f}%'))
    return R
def escalas(a,cw,ch,l,n):
    "100%, 50%, 25% e silhueta de uma linha, lado a lado, pra conferir a leitura no tamanho do jogo"
    f=Image.fromarray(a[l*ch:l*ch+ch,:n*cw]);o=Image.new('RGB',(n*cw*2,ch*2),(75,98,104));s=np.array(f);s[...,:3]=0;y=0;o.paste(f,(0,0),f);z=Image.fromarray(s);o.paste(z,(n*cw,0),z)
    for k,x,y in((2,0,ch),(4,n*cw//2+10,ch)): q=f.resize((f.width//k,f.height//k),Image.BOX);o.paste(q,(x,y),q)
    return o.resize((o.width*2,o.height*2),0)
def previa(a,R,cw,ch,z=2):
    h,w=a.shape[:2];o=Image.new('RGB',(w*z,h*z),(75,98,104));i=Image.fromarray(a).resize((w*z,h*z),0);o.paste(i,(0,0),i);d=ImageDraw.Draw(o)
    for n,r,l,c,t in R:
        if l is not None and c is not None: x,y=c*cw*z,l*ch*z;d.rectangle((x,y,x+cw*z-1,y+ch*z-1),outline=(230,60,50) if n=='ERRO' else (240,180,60));d.text((x+3,y+2),r,fill='white')
    return o
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter);p.add_argument('folha');p.add_argument('--celula');p.add_argument('--grade',help='LINHASxCOLUNAS');p.add_argument('--quadros',help='quadros por linha, ex. 8,8,4');p.add_argument('--fundo');p.add_argument('--chao',type=int);p.add_argument('--previa');p.add_argument('--vistas',type=int,help='linha (1 = primeira) com as vistas paradas: compara luz e densidade');p.add_argument('--escalas',help='salva 100/50/25%% e silhueta dessa linha (usar com --vistas)')
    g=p.parse_args()
    if not(g.celula or g.grade): p.error('informe --celula ou --grade')
    a=np.array(Image.open(g.folha).convert('RGBA'));par=lambda s:tuple(map(int,s.lower().split('x')))
    R=audita(a,par(g.celula) if g.celula else None,par(g.grade) if g.grade else None,[int(x) for x in g.quadros.split(',')] if g.quadros else None,g.fundo,g.chao)
    if g.vistas:
        h,w=a.shape[:2];cw,ch=par(g.celula) if g.celula else (w//par(g.grade)[1],h//par(g.grade)[0]);n=int(g.quadros.split(',')[g.vistas-1]) if g.quadros else w//cw;b=a.copy()
        if g.fundo: b[np.abs(a[...,:3].astype(int)-hexa(g.fundo)).sum(-1)==0,3]=0
        R+=[(x[0],x[1],x[2],x[3],x[4]) for x in vistas(b,cw,ch,g.vistas-1,n)]
        if g.escalas: escalas(b,cw,ch,g.vistas-1,n).save(g.escalas)
    for n,r,l,c,t in R: print(f"{n:5} {r:9} {'' if l is None else f'linha {l+1}'}{'' if c is None else f' quadro {c+1}'}: {t}")
    e=sum(r[0]=='ERRO' for r in R);print(f'{e} erro(s), {len(R)-e} aviso(s)')
    if g.previa:
        h,w=a.shape[:2];cw,ch=par(g.celula) if g.celula else (w//par(g.grade)[1],h//par(g.grade)[0]);previa(a,R,cw,ch).save(g.previa)
    sys.exit(1 if e else 0)
