# Purim como adversário no duelo (X1): folha de expressões (56x60, 7 quadros) e queda (78x82, 8 quadros), a partir das folhas com fundo magenta
import sys, os, numpy as np
from PIL import Image
from scipy import ndimage as nd
UP='/mnt/user-data/uploads/'; CONTORNO_FINO=True; OUT=sys.argv[1] if len(sys.argv)>1 else '/home/claude/matraqueado/assets/rivais'
def mascara(a):
    r,g,b=[a[...,i].astype(int) for i in range(3)]
    fundo=(r>150)&(b>150)&(g<110)&(abs(r-b)<90)
    m=~fundo; m=nd.binary_opening(m,iterations=1); return m
def colunas(m,gap=12,minw=40):
    occ=m.any(0); segs=[]; x=0; W=len(occ)
    while x<W:
        if not occ[x]: x+=1; continue
        x0=x
        while x<W:
            if occ[x]: x+=1; continue
            k=x
            while k<W and not occ[k]: k+=1
            if k-x>=gap or k>=W: break
            x=k
        segs.append([x0,x])
    # pedaço pequeno (ficha no ar, fumaça) junta com o vizinho mais próximo
    out=[]
    for s in segs:
        if s[1]-s[0]<minw and out: out[-1][1]=s[1]
        else: out.append(s)
    return out
def reduz(rgba,k):
    a=rgba.astype(float); al=a[...,3:4]/255; pm=np.concatenate([a[...,:3]*al,a[...,3:4]],-1)
    h,w=rgba.shape[:2]; W,H=max(1,round(w*k)),max(1,round(h*k))
    im=Image.fromarray(np.clip(pm,0,255).astype(np.uint8),'RGBA').resize((W,H),Image.BOX)
    b=np.array(im).astype(float); A=b[...,3:4]/255; rgb=np.where(A>0,b[...,:3]/np.maximum(A,1e-6),0)
    return np.concatenate([np.clip(rgb,0,255),b[...,3:4]],-1)
def paleta(rgba_list,n=64):
    px=np.concatenate([x[x[...,3]>200][:,:3] for x in rgba_list]).astype(float)
    rng=np.random.default_rng(1); c=px[rng.choice(len(px),n,replace=False)]
    for _ in range(12):
        d=((px[:,None,:]-c[None])**2).sum(-1); l=d.argmin(1)
        for i in range(n):
            if (l==i).any(): c[i]=px[l==i].mean(0)
    return c
def quantiza(x,pal,esc):
    out=np.zeros(x.shape[:2]+(4,),np.uint8); m=x[...,3]>=128
    d=((x[...,:3][m][:,None,:]-pal[None])**2).sum(-1); out[m,:3]=pal[d.argmin(1)].astype(np.uint8); out[m,3]=255
    # contorno de 1 px escuro em volta do desenho
    # sem contorno extra: o contorno do desenho original já vem na redução; só fecha falhas de 1 px na borda
    borda=m&~nd.binary_erosion(m); clara=borda&(out[...,:3].astype(int).sum(-1)>3*110)
    vizinho_vazio=nd.binary_dilation(~m)&m
    if CONTORNO_FINO: out[clara&vizinho_vazio,:3]=esc
    return out
def colunas_n(m,n):   # quadros com espaço igual: corta nas colunas mais vazias perto das divisões esperadas
    occ=m.sum(0); xs=np.where(occ>0)[0]; x0,x1=xs[0],xs[-1]+1; L=(x1-x0)/n; cortes=[x0]
    for i in range(1,n):
        c=int(x0+i*L); j0,j1=int(c-L*0.3),int(c+L*0.3); cortes.append(j0+int(np.argmin(occ[j0:j1])))
    cortes.append(x1); return [[cortes[i],cortes[i+1]] for i in range(n)]
def quadros(path,corta_tabua=False,n=None):
    a=np.array(Image.open(path).convert('RGB')); m=mascara(a)
    segs=colunas_n(m,n) if n else colunas(m); fr=[]
    for x0,x1 in segs:
        mm=m[:,x0:x1]; ys=np.where(mm.any(1))[0]; xs=np.where(mm.any(0))[0]; fr.append((x0+xs[0],x0+xs[-1]+1,ys[0],ys[-1]+1))
    if corta_tabua:   # tira a tábua de mesa embaixo de cada quadro: a cena do duelo já tem a mesa
        topo=[]
        for x0,x1,y0,y1 in fr:
            mm=m[:,x0:x1]; larg=mm.sum(1); w=x1-x0
            y=y1-1
            while y>y0 and larg[y]>0.8*w: y-=1
            if y1-1-y>0.3*(y1-y0): y=y1-1   # não achou tábua (quadro da explosão): ignora
            topo.append(y+1)
        corte=int(np.median(topo))
        fr=[(x0,x1,y0,min(y1,corte)) for (x0,x1,y0,y1) in fr]
    return a,m,fr
def monta(path,W,H,k,corta=False,pal=None,n=None):
    a,m,fr=quadros(path,corta,n); base=max(f[3] for f in fr)
    peças=[]
    for x0,x1,y0,y1 in fr:
        rgba=np.dstack([a[y0:y1,x0:x1],(m[y0:y1,x0:x1]*255).astype(np.uint8)])
        peças.append((reduz(rgba,k),base-y1))
    if pal is None: pal=paleta([p for p,_ in peças])
    esc=pal[pal.sum(1).argmin()].astype(np.uint8)
    res=[]
    for p,desce in peças:
        q=quantiza(p,pal,esc); h,w=q.shape[:2]; c=np.zeros((H,W,4),np.uint8)
        yb=H-1-round(desce*k); yt=yb-h+1; xl=(W-w)//2
        sy0=max(0,-yt); sx0=max(0,-xl); ty=max(0,yt); tx=max(0,xl)
        hh=min(h-sy0,H-ty); ww=min(w-sx0,W-tx)
        c[ty:ty+hh,tx:tx+ww]=q[sy0:sy0+hh,sx0:sx0+ww]; res.append(c)
    return res,pal,len(fr)
# escala: a largura do busto (sem a ficha no ar) fica perto da dos rivais (~52 px num quadro de 56)
a,m,fr=quadros(UP+'332bf722-image.png',n=7); larg=np.median([f[1]-f[0] for f in fr[:5]]); k=48/larg
print('expressões', len(fr),'quadros, k',round(k,4))
ex,pal,n=monta(UP+'332bf722-image.png',56,60,k,n=7)
Image.fromarray(np.concatenate(ex,1),'RGBA').save(OUT+'/expressoes_purim.png')
aq,mq,frq=quadros(UP+'199bda99-image.png',True,8); kq=k*(fr[0][1]-fr[0][0])/(frq[0][1]-frq[0][0]); print('k queda',round(kq,4))
qd,_,nq=monta(UP+'199bda99-image.png',78,82,kq,corta=True,pal=pal,n=8)
os.makedirs(OUT+'/queda_purim',exist_ok=True)
for i,c in enumerate(qd): Image.fromarray(c,'RGBA').save(OUT+'/queda_purim/%02d.png'%(i+1))
print('queda',nq,'quadros')
# chegada: 6 quadros andando de lado (linha 1) e em pé / agachando / busto (linha 2)
sys.path.insert(0,'/home/claude/kat4px_src/moveis'); from cortar_folha import pecas
ps=pecas(UP+'41a70f91-image.png',min_area=3000,dil=6); print('chegada',len(ps),'peças',[p.shape[:2] for p in ps])
anda,senta=ps[:6],ps[6:9]
hA=max(p.shape[0] for p in anda); kA=95/hA
def q1(p,kk):
    r=reduz(p,kk); return quantiza(r,pal,pal[pal.sum(1).argmin()].astype(np.uint8))
A=[q1(p,kA) for p in anda]; aw=max(x.shape[1] for x in A)+2; ah=max(x.shape[0] for x in A)+1
S=[q1(senta[0],k),q1(senta[1],k),ex[0]]
sw=[max(x.shape[1],56) for x in S]; sh=max(x.shape[0] for x in S)
W=max(6*aw,sum(sw)); H=ah+sh; folha=np.zeros((H,W,4),np.uint8)
for i,x in enumerate(A):
    h,w=x.shape[:2]; folha[ah-h:ah, i*aw+(aw-w)//2:i*aw+(aw-w)//2+w]=x
senta_cfg=[]; sx=0
for i,x in enumerate(S):
    h,w=x.shape[:2]; cw=sw[i]; folha[ah+sh-h:ah+sh, sx+(cw-w)//2:sx+(cw-w)//2+w]=x
    # posição final (y) na cena: o busto final cai exatamente onde fica a folha de expressões (topo em 1)
    y=-2-(sh-60) if i==2 else -2-(sh-60)-6
    senta_cfg.append([sx,ah,cw,sh,int(97-cw/2),int(y)]); sx+=cw
Image.fromarray(folha,'RGBA').save(OUT+'/chegada_purim.png')
import json; cfg={"aw":int(aw),"ah":int(ah),"senta":senta_cfg}; json.dump(cfg,open(OUT+'/chegada_purim.json','w')); print(cfg)
