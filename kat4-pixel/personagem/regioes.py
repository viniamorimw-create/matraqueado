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
def segmentar(sp,nome=''):
    h,w=sp.shape[:2]; op=sp[...,3]>0; reg=np.zeros((h,w),np.uint8)
    if not op.any(): return reg
    R=np.full((h,w),'',object)
    for y,x in zip(*np.where(op)): R[y,x]=rampa(sp[y,x])
    ys=np.where(op.any(1))[0]; top,bot=ys.min(),ys.max(); H=bot-top+1
    cre=(R=='creme')
    # linha da gola: primeira linha (depois de 18% da altura) com muito creme
    yn=None; azul=np.where(R=='azul')[0]
    y_ini=max(top+int(H*0.18), (int(azul.max())+3) if len(azul) else 0)
    for y in range(y_ini, top+int(H*0.6)):
        larg=np.ptp(np.where(op[y])[0]) if op[y].any() else 1
        if cre[y].sum()>=max(4,0.30*larg): yn=y; break
    if yn is None: yn=top+int(H*0.36)
    xs=np.where(cre[yn:yn+3].any(0))[0]; g0,g1=(xs.min(),xs.max()) if len(xs) else (0,w)
    ouro=np.where(R=='ouro'); faixa=[y for y in ouro[0] if yn<y<top+H*0.8]
    ycint=int(np.median(faixa)) if faixa else top+int(H*0.6)
    ybot=top+int(H*0.86)
    costas=nome in ('costas','costas_b','correr_costas','sentado_costas')
    xsop=np.where(op.any(0))[0]; cx_corpo=(g0+g1)/2 if len(xs) else (xsop.min()+xsop.max())/2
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
    if costas:   # de costas, abaixo da cintura: o maior pedaço marrom (separado das pernas pelo contorno) é a cauda
        abaixo=np.zeros_like(op); abaixo[ycint-2:ybot]=True
        marrom=np.isin(R,['pelo','couro'])&abaixo&np.isin(reg,[1,5,9])
        lab,n=nd.label(marrom)
        if n:
            tam=nd.sum(marrom,lab,range(1,n+1)); i=int(np.argmax(tam))+1
            if tam[i-1]>=0.25*marrom.sum():
                c=lab==i; reg[c]=1
                cima=np.zeros_like(op); cima[yn:ycint-1]=True   # a raiz da cauda que sobe um pouco acima da cintura
                raiz=nd.binary_dilation(c,iterations=3)&np.isin(R,['pelo','couro'])&cima&(reg==5)
                reg[raiz&(np.arange(reg.shape[1])[None,:]>=np.where(c.any(0))[0].min())&(np.arange(reg.shape[1])[None,:]<=np.where(c.any(0))[0].max())]=1
    return reg
def blocos(reg,R,top,H,ycint,yn):
    # cada pedaço do desenho é separado pelo contorno escuro: um pedaço marrom que mistura jaqueta/calça/pelagem é resolvido inteiro
    marrom=np.isin(R,['pelo','couro'])&np.isin(reg,[1,5,9,10])
    lab,n=nd.label(marrom)   # 4-vizinhos: o contorno de 1 px separa os pedaços
    for i in range(1,n+1):
        c=lab==i; area=int(c.sum())
        if area<25: continue
        ys=np.where(c.any(1))[0]; y0,y1=ys.min(),ys.max()
        conta={k:int((reg[c]==k).sum()) for k in (1,5,9,10)}
        # cauda de costas/frente: pedaço que atravessa a cintura de cima a baixo e mistura jaqueta e calça
        if y0<ycint-0.06*H and y1>ycint+0.12*H and conta[5]>0.15*area and conta[9]>0.15*area and y0>yn:
            reg[c]=1; continue
        k,v=max(conta.items(),key=lambda t:t[1])
        if v>=0.6*area and (k!=1 or y0>yn): reg[c]=k   # limpa a borda de cada pedaço (manchas soltas de outra parte)
    return reg
dest='/home/claude/matraqueado/kat4-pixel/assets/purim/'
for nome in ['purim_mestre','purim_extras']:
    at=np.array(Image.open(dest+nome+'.png')); m=json.load(open(dest+nome+'.json')); mapa=np.zeros(at.shape[:2],np.uint8)
    if 'celula' in m and nome=='purim_mestre':
        W,H=m['celula']; caixas=[(c*W,r*H,W,H,m['linhas'][r]) for r in range(len(m['linhas'])) for c in range(8)]
    else: caixas=[tuple(p)+(k,) for k,l in m['pos'].items() for p in l]
    for x,y,w,h,nm in caixas: mapa[y:y+h,x:x+w]=np.maximum(mapa[y:y+h,x:x+w],segmentar(at[y:y+h,x:x+w],nm))
    Image.fromarray(np.dstack([mapa,np.zeros_like(mapa),np.zeros_like(mapa),(mapa>0).astype(np.uint8)*255])).save(dest+nome+'_regioes.png')
    cores=np.array([[0,0,0],[160,80,40],[240,220,190],[40,120,255],[255,140,170],[90,50,30],[255,255,200],[230,20,30],[255,200,0],[60,70,140],[30,140,60],[150,255,150],[20,20,20]],np.uint8)
    v=cores[mapa]; Image.fromarray(v).resize((at.shape[1]*2,at.shape[0]*2),Image.NEAREST).save(f'/tmp/{nome}_regioes_ver.png')
    print(nome, {REG[k]:int((mapa==k).sum()) for k in REG})
json.dump(REG,open(dest+'regioes.json','w'),ensure_ascii=False)
