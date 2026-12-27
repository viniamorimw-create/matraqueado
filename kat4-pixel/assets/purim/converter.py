# converte as 4 folhas de caminhada (fundo magenta) em pixel art 96 px, mesma paleta, e monta o atlas
import numpy as np, json, sys
MODO=sys.argv[1] if len(sys.argv)>1 else 'auto'  # 'auto' = paleta tirada das folhas; 'mestre' = paleta mestra do jogo
from PIL import Image, ImageOps
from scipy import ndimage as nd
FOLHAS={'direita':'/mnt/user-data/uploads/3384d7d6-image.png','frente':'/mnt/user-data/uploads/a04f1b33-image.png',
        'costas':'/mnt/user-data/uploads/bd36ff09-image.png','costas_b':'/mnt/user-data/uploads/8568df6a-image.png',
        'diag_fd':'/mnt/user-data/uploads/ae1f98b5-image.png','diag_cd':'/mnt/user-data/uploads/1df12e36-image.png','parados':'/mnt/user-data/uploads/0cb737c9-image.png'}
QTD={'parados':4}
E=1.5  # escala do personagem (1,5× para ficar proporcional à mesa e aos dados)
ALT=round(96*E)
def eh_fundo(a):
    r,g,b=a[...,0].astype(int),a[...,1].astype(int),a[...,2].astype(int)
    return (r>110)&(b>110)&(g<0.62*np.minimum(r,b))
def quadros(path,n_q=8):
    im=np.array(Image.open(path).convert('RGB')); f=eh_fundo(im); m=~f
    m=nd.binary_opening(m,iterations=1); m=nd.binary_erosion(m,iterations=2)
    lab,n=nd.label(nd.binary_dilation(m,iterations=5)); tam=nd.sum(m,lab,range(1,n+1))
    ids=np.argsort(tam)[::-1][:n_q]+1; sl=nd.find_objects(lab)
    out=[]
    for i in ids:
        s=sl[i-1]; sub=im[s].copy(); mm=(lab[s]==i)&m[s]
        # buracos pequenos de fundo dentro do personagem (ex.: miolo da cauda): fecha e pinta com a cor vizinha
        cheio=nd.binary_fill_holes(mm); bur=cheio&~mm; lb,nb=nd.label(bur)
        for j in range(1,nb+1):
            if (lb==j).sum()<1500: mm=mm|(lb==j)
        idx=nd.distance_transform_edt(~((lab[s]==i)&m[s]),return_distances=False,return_indices=True)
        sub=sub[idx[0],idx[1]]
        rgba=np.dstack([sub,(mm*255).astype(np.uint8)]); out.append((s[1].start,rgba))
    out.sort(key=lambda t:t[0]); return [r for _,r in out]
def lin(c): c=c/255.0; return np.where(c<=0.04045,c/12.92,((c+0.055)/1.055)**2.4)
def oklab(rgb):
    R,G,B=[lin(rgb[...,i]) for i in range(3)]
    l=np.cbrt(0.4122214708*R+0.5363325363*G+0.0514459929*B); m=np.cbrt(0.2119034982*R+0.6806995451*G+0.1073969566*B); s=np.cbrt(0.0883024619*R+0.2817188376*G+0.6299787005*B)
    return np.stack([0.2104542553*l+0.7936177850*m-0.0040720468*s,1.9779984951*l-2.4285922050*m+0.4505937099*s,0.0259040371*l+0.7827717662*m-0.8086757660*s],-1)
def kmeans(rgb,k,it=20,seed=3):
    rng=np.random.default_rng(seed); X=oklab(rgb.astype(float)); C=X[rng.choice(len(X),1)]
    for _ in range(k-1):
        d=((X[:,None]-C[None])**2).sum(-1).min(1); C=np.vstack([C,X[rng.choice(len(X),p=d/d.sum())]])
    for _ in range(it):
        a=((X[:,None]-C[None])**2).sum(-1).argmin(1)
        C=np.array([X[a==j].mean(0) if (a==j).any() else C[j] for j in range(k)])
    a=((X[:,None]-C[None])**2).sum(-1).argmin(1)
    return np.array([rgb[a==j].mean(0) for j in range(k) if (a==j).any()]).round().astype(int)
def encolher_cabeca(q, f=0.82, corte=0.42):
    # a folha de andar de frente veio mais "chibi" (cabeça ~15% maior que na pose parada de frente): reduz só a cabeça, presa no pescoço, na resolução da fonte
    h,w=q.shape[:2]; op=q[...,3]>0; ys=np.where(op.any(1))[0]; top=ys.min(); yc=int(top+(ys.max()-top)*corte)
    xs=np.where(op[yc])[0]; xc=int(xs.mean()) if len(xs) else w//2
    cab=Image.fromarray(q[:yc]); cw,ch=cab.size; nova=cab.resize((max(1,round(cw*f)),max(1,round(ch*f))),Image.LANCZOS)
    limpo=q.copy(); limpo[:yc]=0; out=Image.fromarray(limpo); out.alpha_composite(nova,(int(round(xc-xc*f)),yc-nova.size[1]))
    a=np.array(out); a[...,3]=np.where(a[...,3]>=128,255,0)
    ys=np.where((a[...,3]>0).any(1))[0]; return a[ys.min():]  # corta as linhas vazias que sobram em cima
CABECA={'frente':0.76}; ALT_MED={'frente':round(91*E)}; LARG={'frente':0.88}
# 1) recorta e reduz cada quadro (mesma escala dentro de cada folha)
red={}
for nome,p in FOLHAS.items():
    qs=quadros(p,QTD.get(nome,8))
    if nome in CABECA: qs=[encolher_cabeca(q,CABECA[nome]) for q in qs]
    if nome in LARG: qs=[np.array(Image.fromarray(q,'RGBA').resize((max(1,round(q.shape[1]*LARG[nome])),q.shape[0]),Image.LANCZOS)) for q in qs]  # a folha de frente desenhou o corpo mais largo que a pose parada
    mh=max(q.shape[0] for q in qs); k=ALT/mh; lista=[]
    if nome in ALT_MED: k=ALT_MED[nome]/float(np.median([q.shape[0] for q in qs]))  # altura mediana certa (cabeça reduzida deixa ele mais baixo)
    for q in qs:
        h,w=q.shape[:2]; im=Image.fromarray(q,'RGBA'); W=max(1,round(w*k)); H=max(1,round(h*k))
        lista.append(np.array(im.resize((W,H),Image.BOX)))
    red[nome]=lista; print(nome,len(qs),'altura fonte',mh,'escala',round(k,3))
# 2) paleta única de todas as folhas
px=np.concatenate([q[q[...,3]>140][:,:3] for l in red.values() for q in l]); px=px[np.random.default_rng(1).choice(len(px),min(len(px),40000),replace=False)]
pal=kmeans(px,18)
# cores de destaque (olho azul etc.): pixels longe de todas as cores da paleta
X=oklab(px.astype(float)); dm=((X[:,None]-oklab(pal.astype(float))[None])**2).sum(-1).min(1); longe=px[dm>0.004]
print('pixels longe',len(longe))
if len(longe)>30: pal=np.vstack([pal,kmeans(longe,3,seed=5)])
L=oklab(pal.astype(float)); pal=pal[np.argsort(L[:,0])]
# ---------- paleta mestra: rampas com variação de matiz (sombra puxa pro roxo/vinho, luz pro laranja/amarelo) ----------
RAMPAS={
 'escuro':['#120709','#24100f'],
 'pelo':['#2e1512','#40201a','#552c21','#6b3a28','#844b31','#9d613f','#b77b52'],
 'couro':['#3a2a2c','#5a4440','#7d6458','#a08670'],
 'creme':['#b49278','#d2b394','#ead2b2','#fbeedd'],
 'vermelho':['#5e0d1d','#8f1424','#c42a2e','#e0583e'],
 'azul':['#1d3f66','#3f7fb0','#8cc8e8'],
 'ouro':['#8a5a1c','#d0a040'],
 'rosa':['#a8605c','#d08a80'],
}
hx=lambda h:[int(h[i:i+2],16) for i in (1,3,5)]
if MODO=='mestre':
    pal=np.array([hx(c) for r in RAMPAS.values() for c in r]); RAMPA_DE={}
    k=0
    for nome,r in RAMPAS.items():
        for i,_ in enumerate(r): RAMPA_DE[k]=(nome,i); k+=1
PL=oklab(pal.astype(float))
def quant(q):
    a=q.copy(); op=a[...,3]>=128; X=oklab(a[...,:3].astype(float)); d=((X[...,None,:]-PL)**2); d[...,0]*=1.2
    idx=d.sum(-1).argmin(-1); a[...,:3]=pal[idx]; a[...,3]=np.where(op,255,0); return a
def limpa(a):
    m=a[...,3]>0; lab,n=nd.label(m,structure=np.ones((3,3))); tam=nd.sum(m,lab,range(1,n+1))
    if n: princ=1+int(np.argmax(tam)); perto=nd.binary_dilation(lab==princ,iterations=2)
    for i in range(1,n+1):
        c=lab==i
        if i!=princ and (tam[i-1]<6 or not (c&perto).any()) and tam[i-1]<40: a[c]=0
    # pixel solto: sem vizinho igual -> cor dominante dos vizinhos
    H,W=m.shape; b=a.copy()
    for y in range(H):
        for x in range(W):
            if not a[y,x,3]: continue
            v=[tuple(a[yy,xx]) for yy in range(max(0,y-1),min(H,y+2)) for xx in range(max(0,x-1),min(W,x+2)) if (yy,xx)!=(y,x)]
            if tuple(a[y,x]) in v: continue
            from collections import Counter
            c,nn=Counter(v).most_common(1)[0]
            if nn>=3: b[y,x]=c
    return b
def contorno(a):
    p=np.pad(a,((1,1),(1,1),(0,0))); op=p[...,3]>0; viz=nd.binary_dilation(op,structure=np.array([[0,1,0],[1,1,1],[0,1,0]]))&~op
    if MODO!='mestre':
        p[viz,:3]=pal[0]; p[viz,3]=255; return p
    # contorno colorido (sel-out): cada pixel do contorno é o tom mais escuro da rampa da cor vizinha; embaixo e à direita (lado da sombra) fica o escuro geral
    cor_idx=lambda c: int(np.argmin(((pal-c)**2).sum(1)))
    H,W=op.shape
    for y,x in zip(*np.where(viz)):
        viz_c=[(yy,xx) for yy,xx in ((y-1,x),(y+1,x),(y,x-1),(y,x+1)) if 0<=yy<H and 0<=xx<W and op[yy,xx]]
        nome,_=RAMPA_DE[cor_idx(p[viz_c[0]][:3])]
        lado_sombra=any(yy<y for yy,_ in viz_c) or any(xx<x for _,xx in viz_c)  # contorno embaixo/à direita do personagem = lado da sombra (luz vem de cima à esquerda)
        if nome in ('escuro','pelo','couro') or lado_sombra: c=hx(RAMPAS['escuro'][0])
        else: c=hx(RAMPAS[nome][0]) if nome!='creme' else hx(RAMPAS['pelo'][2])
        p[y,x,:3]=c; p[y,x,3]=255
    return p
fin={n:[contorno(limpa(quant(q))) for q in l] for n,l in red.items()}
# nas costas-diagonal o lenço não aparece embaixo do pescoço: vermelho na metade de baixo é resto do fundo magenta
from collections import Counter
def sem_vermelho_baixo(a):
    H=a.shape[0]; r,g,b=a[...,0].astype(int),a[...,1].astype(int),a[...,2].astype(int); verm=(a[...,3]>0)&(r>g*1.8)&(r>b*1.6)&(r>90)
    for y,x in zip(*np.where(verm)):
        if y<H*0.4: continue
        viz=[tuple(a[yy,xx]) for yy in range(max(0,y-2),min(H,y+3)) for xx in range(max(0,x-2),min(a.shape[1],x+3)) if a[yy,xx,3] and not verm[yy,xx]]
        if viz: a[y,x]=Counter(viz).most_common(1)[0][0]
    return a
for n in ['diag_cd','costas','costas_b']: fin[n]=[sem_vermelho_baixo(q) for q in fin[n]]
esp=lambda l:[np.ascontiguousarray(q[:,::-1]) for q in l]
fin['esquerda']=esp(fin['direita']); fin['diag_fe']=esp(fin['diag_fd']); fin['diag_ce']=esp(fin['diag_cd'])
P=fin.pop('parados')  # ordem da folha: frente, costas, direita, diagonal frente-direita
# parado = quadro com as pernas mais juntas (menor largura na faixa das pernas)
def larg_pernas(a):
    h=a.shape[0]; m=a[int(h*0.8):,:,3]>0; xs=np.where(m.any(0))[0]; return xs.max()-xs.min() if len(xs) else 999
idle={n:int(np.argmin([larg_pernas(q) for q in l])) for n,l in fin.items()}
# poses paradas próprias (linha 'parados'): frente, costas, direita, esquerda, diag_fd, diag_fe
fin['parados']=[P[0],P[1],P[2],P[2][:,::-1].copy(),P[3],P[3][:,::-1].copy()]
PAR={'frente':0,'costas':1,'direita':2,'esquerda':3,'diag_fd':4,'diag_fe':5}
print('quadro parado',idle)
ordem=['frente','direita','costas','esquerda','costas_b','diag_fd','diag_cd','diag_fe','diag_ce','parados']
# ---------- alinhamento: o tronco (25% a 60% da altura) fica na mesma coluna em todos os quadros da direção ----------
def centro_tronco(q):
    h=q.shape[0]; m=q[int(h*0.25):int(h*0.6),:,3]>0; xs=np.where(m)[1]; return xs.mean() if len(xs) else q.shape[1]/2
DESL={n:[0]*len(l) for n,l in fin.items()}
for n,l in fin.items():
    if n=='parados': continue
    cs=[centro_tronco(q)-q.shape[1]/2 for q in l]; med=float(np.median(cs)); DESL[n]=[int(round(med-c)) for c in cs]
# ---------- medidas pro passo: abertura das pernas por quadro -> quadros de contato e tamanho do passo ----------
MED={}
for n,l in fin.items():
    if n=='parados': continue
    ab=[larg_pernas(q) for q in l]; mx,mn=max(ab),min(ab)
    MED[n]={'contato':[i for i,v in enumerate(ab) if v>=mx-2][:2],'passo_px':int(mx-mn+6)}
print('medidas',MED)
# ---------- piscar: nas poses paradas de frente/diagonal, o olho (azul) vira pálpebra (a cor logo acima) ----------
def piscar(q):
    a=q.copy(); r,g,b=a[...,0].astype(int),a[...,1].astype(int),a[...,2].astype(int); olho=(a[...,3]>0)&(b>r+25)&(b>90)
    olho=nd.binary_dilation(olho,iterations=1)&(a[...,3]>0)&(a[...,:3].sum(2)<360)|olho
    ys,xs=np.where(olho)
    if not len(ys): return a
    for y,x in zip(ys,xs):
        yy=y-1
        while yy>0 and olho[yy,x]: yy-=1
        a[y,x]=a[yy,x]
    # traço da pálpebra fechada na linha do meio do olho
    lab,n=nd.label(olho)
    for i in range(1,n+1):
        yy,xx=np.where(lab==i); ym=int(np.round(yy.mean()))
        for x in range(xx.min(),xx.max()+1): a[ym,x,:3]=hx(RAMPAS['escuro'][0]) if MODO=='mestre' else pal[0]
    return a
fin['piscando']=[piscar(q) for q in fin['parados']]
ordem.append('piscando')
W=max(q.shape[1] for l in fin.values() for q in l)+10; H=max(q.shape[0] for l in fin.values() for q in l)
at=np.zeros((H*len(ordem),W*8,4),np.uint8)
for r,n in enumerate(ordem):
    for c,q in enumerate(fin[n]):
        h,w=q.shape[:2]; x=c*W+(W-w)//2+DESL.get(n,[0]*8)[c] if n in DESL else c*W+(W-w)//2; x=max(c*W,min(c*W+W-w,x)); at[r*H+H-h:r*H+H, x:x+w]=q
dest='/home/claude/matraqueado/kat4-pixel/assets/purim/'
NOME='purim_mestre' if MODO=='mestre' else 'purim_andar'
Image.fromarray(at).save(dest+NOME+'.png')
json.dump({'celula':[W,H],'linhas':ordem,'quadros':8,'parado':idle,'parados':PAR,'medidas':MED,'modo':MODO,'paleta':['#%02x%02x%02x'%tuple(c) for c in pal],'origem':'base centro de cada célula = pés'},open(dest+NOME+'.json','w'),ensure_ascii=False)
big=Image.fromarray(at).resize((at.shape[1]*2,at.shape[0]*2),Image.NEAREST); bg=Image.new('RGBA',big.size,(40,26,18,255)); bg.alpha_composite(big); bg.save('/tmp/'+NOME+'_ver.png'); print('celula',W,H)
