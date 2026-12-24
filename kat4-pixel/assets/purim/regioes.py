# mapa de regiões automático para os atlas na paleta mestra (purim_mestre.png e purim_extras.png)
# cada pixel do mapa: R = id da região (0 = vazio). Depois dá pra corrigir com o pincel no Ateliê.
import json, numpy as np
from PIL import Image
from scipy import ndimage as nd
REG={1:'pelo',2:'pelo_claro',3:'olhos',4:'pele',5:'jaqueta',6:'gola',7:'lenco',8:'metal',9:'calca',10:'botas',11:'botas_detalhe',12:'contorno'}
RAMPAS={'escuro':['#120709','#24100f'],'pelo':['#2e1512','#40201a','#552c21','#6b3a28','#844b31','#9d613f','#b77b52'],'couro':['#3a2a2c','#5a4440','#7d6458','#a08670'],
 'creme':['#b49278','#d2b394','#ead2b2','#fbeedd'],'vermelho':['#5e0d1d','#8f1424','#c42a2e','#e0583e'],'azul':['#1d3f66','#3f7fb0','#8cc8e8'],'ouro':['#8a5a1c','#d0a040'],'rosa':['#a8605c','#d08a80']}
hx=lambda h:tuple(int(h[i:i+2],16) for i in (1,3,5))
RAMPA_COR={hx(c):n for n,l in RAMPAS.items() for c in l}
def rampa(px):
    t=tuple(int(v) for v in px[:3])
    if t in RAMPA_COR: return RAMPA_COR[t]
    return min(RAMPAS, key=lambda n: min(sum((a-b)**2 for a,b in zip(t,hx(c))) for c in RAMPAS[n]))
def segmentar(sp):
    h,w=sp.shape[:2]; op=sp[...,3]>0; reg=np.zeros((h,w),np.uint8)
    if not op.any(): return reg
    R=np.full((h,w),'',object)
    for y,x in zip(*np.where(op)): R[y,x]=rampa(sp[y,x])
    ys=np.where(op.any(1))[0]; top,bot=ys.min(),ys.max(); H=bot-top+1
    cre=(R=='creme')
    # linha da gola: primeira linha (depois de 18% da altura) com muito creme
    yn=None
    for y in range(top+int(H*0.18), top+int(H*0.6)):
        larg=np.ptp(np.where(op[y])[0]) if op[y].any() else 1
        if cre[y].sum()>=max(4,0.30*larg): yn=y; break
    if yn is None: yn=top+int(H*0.36)
    xs=np.where(cre[yn:yn+3].any(0))[0]; g0,g1=(xs.min(),xs.max()) if len(xs) else (0,w)
    ouro=np.where(R=='ouro'); faixa=[y for y in ouro[0] if yn<y<top+H*0.8]
    ycint=int(np.median(faixa)) if faixa else top+int(H*0.6)
    ybot=top+int(H*0.86)
    marrom=np.isin(R,['pelo','couro'])
    fora=marrom&(np.arange(w)[None,:]<g0-2)|marrom&(np.arange(w)[None,:]>g1+2); fora[:yn]=False; fora[ybot:]=False
    lab,n=nd.label(fora); cauda=np.zeros_like(fora)
    for i in range(1,n+1):
        c=lab==i
        if c.sum()>=60: cauda|=nd.binary_dilation(c,iterations=2)&marrom  # pega a cauda inteira, inclusive o pedaço que entra na coluna do corpo
    cauda[:yn]=False
    for y,x in zip(*np.where(op)):
        r=R[y,x]
        if r=='escuro': v=12
        elif r=='vermelho': v=7
        elif r=='azul': v=3
        elif r=='ouro': v=8
        elif r=='rosa': v=4
        elif y<yn: v=2 if r=='creme' else 1
        elif y>=ybot: v=11 if r=='creme' else 10
        elif cauda[y,x]: v=1 if r!='creme' else 2
        elif r=='creme': v=6
        elif y>ycint: v=9
        else: v=5
        reg[y,x]=v
    return reg
dest='/home/claude/matraqueado/kat4-pixel/assets/purim/'
for nome in ['purim_mestre','purim_extras']:
    at=np.array(Image.open(dest+nome+'.png')); m=json.load(open(dest+nome+'.json')); mapa=np.zeros(at.shape[:2],np.uint8)
    if 'celula' in m and nome=='purim_mestre':
        W,H=m['celula']; caixas=[(c*W,r*H,W,H) for r in range(len(m['linhas'])) for c in range(8)]
    else: caixas=[tuple(p) for l in m['pos'].values() for p in l]
    for x,y,w,h in caixas: mapa[y:y+h,x:x+w]=np.maximum(mapa[y:y+h,x:x+w],segmentar(at[y:y+h,x:x+w]))
    Image.fromarray(np.dstack([mapa,np.zeros_like(mapa),np.zeros_like(mapa),(mapa>0).astype(np.uint8)*255])).save(dest+nome+'_regioes.png')
    cores=np.array([[0,0,0],[160,80,40],[240,220,190],[40,120,255],[255,140,170],[90,50,30],[255,255,200],[230,20,30],[255,200,0],[60,70,140],[30,140,60],[150,255,150],[20,20,20]],np.uint8)
    v=cores[mapa]; Image.fromarray(v).resize((at.shape[1]*2,at.shape[0]*2),Image.NEAREST).save(f'/tmp/{nome}_regioes_ver.png')
    print(nome, {REG[k]:int((mapa==k).sum()) for k in REG})
json.dump(REG,open(dest+'regioes.json','w'),ensure_ascii=False)
