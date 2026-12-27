# folhas de fatias (sprite stacking) da garrafa e da mesa, geradas do mesmo perfil da bancada 3D, na paleta mestra
import json, math, numpy as np
from PIL import Image
A='/home/claude/matraqueado/kat4-3d/assets/'; D='/home/claude/matraqueado/kat4-pixel/assets/objetos/'
PX=60  # px por metro (Purim 1,6 m = 96 px)
RAMPAS={'escuro':['#120709','#24100f'],'pelo':['#2e1512','#40201a','#552c21','#6b3a28','#844b31','#9d613f','#b77b52'],'couro':['#3a2a2c','#5a4440','#7d6458','#a08670'],
 'creme':['#b49278','#d2b394','#ead2b2','#fbeedd'],'vermelho':['#5e0d1d','#8f1424','#c42a2e','#e0583e'],'azul':['#1d3f66','#3f7fb0','#8cc8e8'],'ouro':['#8a5a1c','#d0a040'],'rosa':['#a8605c','#d08a80'],
 'feltro':['#14301e','#1f4a2c','#2e6a3a','#448a4a']}  # verde do feltro da mesa entra na paleta mestra
hx=lambda h:np.array([int(h[i:i+2],16) for i in (1,3,5)])
def lin(c): c=c/255.0; return np.where(c<=0.04045,c/12.92,((c+0.055)/1.055)**2.4)
def oklab(rgb):
    R,G,B=[lin(rgb[...,i]) for i in range(3)]
    l=np.cbrt(0.4122214708*R+0.5363325363*G+0.0514459929*B); m=np.cbrt(0.2119034982*R+0.6806995451*G+0.1073969566*B); s=np.cbrt(0.0883024619*R+0.2817188376*G+0.6299787005*B)
    return np.stack([0.2104542553*l+0.7936177850*m-0.0040720468*s,1.9779984951*l-2.4285922050*m+0.4505937099*s,0.0259040371*l+0.7827717662*m-0.8086757660*s],-1)
PAL=np.array([hx(c) for r in RAMPAS.values() for c in r]); PL=oklab(PAL.astype(float))
def quant(rgb): X=oklab(rgb.astype(float)); return PAL[((X[...,None,:]-PL)**2).sum(-1).argmin(-1)]
def tom(nome,k): r=RAMPAS[nome]; return hx(r[max(0,min(len(r)-1,k))])
# ---------------- garrafa (deitada, eixo no comprimento; 1,8x maior que o real pra ler na tela) ----------------
PERFIL=[[0,0.007],[0.012,0.0065],[0.024,0.004],[0.031,0.0008],[0.0355,0],[0.0392,0.0025],[0.0405,0.009],[0.0405,0.118],[0.0401,0.127],[0.0388,0.136],[0.0362,0.146],[0.0322,0.156],[0.0272,0.166],[0.0218,0.177],[0.0172,0.19],[0.0146,0.204],[0.0134,0.222],[0.0129,0.236],[0.0131,0.241],[0.0154,0.2425],[0.0162,0.246],[0.0162,0.2495],[0.0152,0.251],[0.0128,0.252],[0,0.252]]
def raio(a):  # raio externo na altura a (ignora o fundo côncavo)
    if a<0 or a>0.2615: return 0
    if a>=0.251: return 0.0172  # tampinha
    pts=[(y,r) for r,y in PERFIL if r>0]; pts.sort()
    for (y0,r0),(y1,r1) in zip(pts,pts[1:]):
        if y0<=a<=y1: return r0+(r1-r0)*(a-y0)/max(1e-9,y1-y0)
    return 0.0405 if a<0.12 else 0
ESC=1.8; k=PX*ESC; L=int(math.ceil(0.2615*k))+1; Dm=int(math.ceil(2*0.0405*k))+1; C=(Dm-1)/2
rot=np.array(Image.open(A+'garrafa_rotulo.png').convert('RGBA')); RH,RW=rot.shape[:2]
fat=[]
for z in range(Dm):
    sl=np.zeros((L,Dm,4),np.uint8)  # linhas = comprimento (fundo em cima, gargalo embaixo: a folha aponta pra +y)
    for x in range(L):
        a=(x+0.5)/k; R=raio(a)*k
        for y in range(Dm):
            dy,dz=y-C,z-C; r=math.hypot(dy,dz)
            if r>R+0.35: continue
            alt=(z)/(Dm-1)  # 0 embaixo, 1 em cima: sombreado pela altura (não gira junto com o objeto)
            ang=math.atan2(dz,dy)  # 90° = em cima
            if a>=0.251: c=tom('ouro',1 if alt>0.45 else 0)
            elif 0.024<=a<=0.108 and r>R-1.4:
                u=((ang/(2*math.pi))+0.25)%1.0; v=1-(a-0.024)/0.084; p=rot[min(RH-1,int(v*RH)),min(RW-1,int(u*RW))]
                c=p[:3].astype(float)*(0.78+0.3*alt) if p[3]>127 else None
                if c is None: c=tom('pelo',2+int(alt*3))
                else: c=quant(np.clip(c,0,255)[None])[0]
            else:
                c=tom('pelo',1+int(alt*3.4))  # vidro âmbar escuro
                if alt>0.8 and abs(dy)<R*0.35: c=tom('pelo',6)  # brilho do vidro em cima
            sl[x,y,:3]=c; sl[x,y,3]=255
    fat.append(sl)
folha=np.concatenate(fat,1); Image.fromarray(folha).save(D+'garrafa_fatias.png')
info={'garrafa':{'fatias':Dm,'w':Dm,'h':L,'nota':'deitada; gargalo pra +y (baixo da folha); 1,8x o tamanho real'}}
# ---------------- mesa redonda (90 cm, 72 cm): pé central, base, tampo de madeira com feltro verde ----------------
Rm=60  # tampo bem maior que o real (2 m na escala) pra caber garrafa girando, copo e dados
_Rm_real=int(round(0.45*PX)); Hm=int(round(0.72*PX*1.5)); Wm=2*Rm+1; cm=Rm  # mesa 50% maior (diâmetro e altura)
fm=[]
for z in range(Hm):
    sl=np.zeros((Wm,Wm,4),np.uint8)
    for y in range(Wm):
        for x in range(Wm):
            r=math.hypot(x-cm,y-cm); c=None
            if z<4 and r<=Rm*0.42: c=tom('pelo',1 if z<3 else 2)                       # base
            elif 4<=z<Hm-5 and r<=(4.8 if z>12 else 4.8+(12-z)*0.9): c=tom('pelo',1+int(2*z/Hm))  # pé (alarga embaixo)
            elif z>=Hm-5 and r<=Rm:                                                     # tampo
                if z==Hm-1 and r<=Rm-3: c=tom('feltro',2 if (x+y)%7 else 1)             # feltro em cima
                elif z==Hm-1 and r<=Rm-2: c=tom('ouro',0)                               # filete dourado
                else: c=tom('pelo',3 if z==Hm-1 else (2 if z>=Hm-4 else 1))           # borda de madeira
            if c is not None: sl[y,x,:3]=c; sl[y,x,3]=255
    fm.append(sl)
Image.fromarray(np.concatenate(fm,1)).save(D+'mesa_fatias.png')
info['mesa']={'fatias':Hm,'w':Wm,'h':Wm,'raio':Rm,'altura':Hm}
# ---------------- dados (12 px de lado, pontos de 2x2, bem maior que o real pra ler a face) ----------------
PIPS={1:[(3,3)],2:[(1,1),(5,5)],3:[(1,1),(3,3),(5,5)],4:[(1,1),(1,5),(5,1),(5,5)],5:[(1,1),(1,5),(5,1),(5,5),(3,3)],6:[(1,1),(1,3),(1,5),(5,1),(5,3),(5,5)]}
# para cada face de cima: frente (+y) e direita (+x) válidas (opostas somam 7, dado destro)
LADOS={1:(2,3),2:(1,4),3:(1,2),4:(1,5),5:(1,3),6:(2,4)}
N=12; INI={1:2,3:5,5:8}  # grade 3x3 de pontos de 2x2 px, centrada na face
def face(v,u,w):  # u,w em 0..N-1 na face; True se cai num ponto
    for (a,b) in PIPS[v]:
        if INI[a]<=u<=INI[a]+1 and INI[b]<=w<=INI[b]+1: return True
    return False
folhas=[]
for topo in range(1,7):
    fr,di=LADOS[topo]; fundo,tras,esq=7-topo,7-fr,7-di
    fat=[]
    for z in range(N):
        sl=np.zeros((N,N,4),np.uint8)
        for y in range(N):
            for x in range(N):
                canto=(x in (0,N-1)) and (y in (0,N-1))
                if canto and z in (0,N-1): continue           # cantos arredondados
                if canto: continue
                if (z in (0,N-1)) and (x in (0,N-1) or y in (0,N-1)) and False: continue
                c=tom('creme',3 if z==N-1 else 2); w=N-1-z
                if z==N-1 and face(topo,x,y): c=tom('vermelho',1) if topo==1 else tom('escuro',0)
                elif z==N-1 and (x in (1,N-2) or y in (1,N-2)): c=tom('creme',2)   # borda da face de cima um tom abaixo: a face "salta"
                elif y==N-1 and face(fr,x,w): c=tom('vermelho',1) if fr==1 else tom('escuro',1)
                elif y==0 and face(tras,N-1-x,w): c=tom('vermelho',1) if tras==1 else tom('escuro',1)
                elif x==N-1 and face(di,N-1-y,w): c=tom('vermelho',1) if di==1 else tom('escuro',1)
                elif x==0 and face(esq,y,w): c=tom('vermelho',1) if esq==1 else tom('escuro',1)
                elif z==0: c=tom('creme',0)
                elif z<N-1 and (x in (0,N-1) or y in (0,N-1)): c=tom('creme',0 if z<3 else 1)  # laterais mais escuras que o topo
                sl[y,x,:3]=c; sl[y,x,3]=255
        fat.append(sl)
    folhas.append(np.concatenate(fat,1))
Image.fromarray(np.concatenate(folhas,0)).save(D+'dados_fatias.png')  # 6 linhas: face de cima 1..6
info['dados']={'fatias':N,'w':N,'h':N,'linhas':'face de cima 1 a 6'}
# ---------------- copo de couro (2,2x): parede de couro com a pata, aros de latão, oco por dentro ----------------
couro=np.array(Image.open(A+'copo_couro.jpg').convert('RGB')); CH,CW=couro.shape[:2]
EC=PX*2.0;  Hc=int(round(0.1*EC)); Rt=0.042*EC; Rb=0.037*EC; Wc=int(math.ceil(2*Rt))+2; c0=(Wc-1)/2
fc=[]
for z in range(Hc):
    sl=np.zeros((Wc,Wc,4),np.uint8); t=z/(Hc-1); Rz=Rb+(Rt-Rb)*t
    for y in range(Wc):
        for x in range(Wc):
            r=math.hypot(x-c0,y-c0)
            if r>Rz+0.35: continue
            parede=r>Rz-1.25
            if z<=1: c=tom('ouro',0) if parede else tom('pelo',0)          # fundo + aro da base
            elif z==Hc-1: c=tom('ouro',1) if parede else None                # aro da boca
            elif parede:
                ang=math.atan2(y-c0,x-c0); u=((ang/(2*math.pi))+0.5+0.31)%1.0; v=1-t
                p=couro[min(CH-1,int(v*CH)),min(CW-1,int(u*CW))].astype(float)*(0.85+0.35*t)
                c=quant(np.clip(p,0,255)[None])[0]
            else: c=None                                                      # oco
            if c is not None: sl[y,x,:3]=c; sl[y,x,3]=255
    fc.append(sl)
Image.fromarray(np.concatenate(fc,1)).save(D+'copo_fatias.png')
info['copo']={'fatias':Hc,'w':Wc,'h':Wc}
json.dump(info,open(D+'objetos.json','w'),ensure_ascii=False,indent=1); print(info)
# ---------------- dado parado: sprite desenhado (não pilha), geometria de cubo visto de cima a 3/4 ----------------
# face de cima 12x10 com pontos de 2x2 (4 px); face da frente 12x7 com pontos de 2x1; contorno de 1 px por fora
TW,TH,FH=9,9,5   # dado menor: cima 9x9 com pontos de 1 px e 2 px de margem; frente lisa (pequena demais para pontos)
COLS=[2,4,6]; LIN_T=[2,4,6]; LIN_F=[]; PT=1
def grade(v): return [(a//2,b//2) for (a,b) in PIPS[v]]  # (1,3,5) -> (0,1,2)
def gira90(p): return [(2-b,a) for (a,b) in p]
spr=[]
for topo in range(1,7):
    fr,di=LADOS[topo]
    linha=[]
    for var in range(2):
        pt=grade(topo); frente=fr
        if var==1: pt=gira90(pt); frente=di      # dado virado 90° em cima da mesa
        im=np.zeros((TH+FH+2,TW+2,4),np.uint8)
        def px(x,y,c): im[y+1,x+1,:3]=c; im[y+1,x+1,3]=255
        for y in range(TH):
            for x in range(TW):
                if (x in (0,TW-1)) and y==0: continue                      # cantos de trás arredondados
                c=tom('creme',3)
                if x==TW-1 or y==TH-1: c=tom('creme',2)                    # aresta do lado da sombra
                px(x,y,c)
        for (a,b) in pt:
            col=tom('vermelho',1) if topo==1 else tom('escuro',0)
            for dy in range(PT):
                for dx in range(PT): px(COLS[a]+dx,LIN_T[b]+dy,col)
        for y in range(FH):
            for x in range(TW):
                if (x in (0,TW-1)) and y==FH-1: continue                   # cantos da frente arredondados
                px(x,TH+y,tom('creme',1) if y<FH-1 else tom('creme',0))
        for (a,b) in (grade(frente) if LIN_F else []):
            col=tom('vermelho',0) if frente==1 else tom('escuro',1)
            for dx in range(2): px(COLS[a]+dx,TH+LIN_F[b],col)
        # contorno por fora
        a=im[...,3]>0; o=np.zeros_like(a); o[1:]|=a[:-1]; o[:-1]|=a[1:]; o[:,1:]|=a[:,:-1]; o[:,:-1]|=a[:,1:]; o&=~a
        im[o,:3]=tom('escuro',0); im[o,3]=255
        linha.append(im)
    spr.append(np.concatenate(linha,1))
Image.fromarray(np.concatenate(spr,0)).save(D+'dados_parados.png')
info['dados_parados']={'w':TW+2,'h':TH+FH+2,'linhas':'face de cima 1 a 6','colunas':'0 = reto, 1 = virado 90°','base':'pés = última linha'}
json.dump(info,open(D+'objetos.json','w'),ensure_ascii=False,indent=1)
