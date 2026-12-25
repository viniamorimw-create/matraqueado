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
Rm=int(round(0.45*PX)); Hm=int(round(0.72*PX)); Wm=2*Rm+1; cm=Rm
fm=[]
for z in range(Hm):
    sl=np.zeros((Wm,Wm,4),np.uint8)
    for y in range(Wm):
        for x in range(Wm):
            r=math.hypot(x-cm,y-cm); c=None
            if z<3 and r<=Rm*0.42: c=tom('pelo',1 if z<2 else 2)                       # base
            elif 3<=z<Hm-4 and r<=(3.2 if z>8 else 3.2+(8-z)*0.9): c=tom('pelo',1+int(2*z/Hm))  # pé (alarga embaixo)
            elif z>=Hm-4 and r<=Rm:                                                     # tampo
                if z==Hm-1 and r<=Rm-3: c=tom('feltro',2 if (x+y)%7 else 1)             # feltro em cima
                elif z==Hm-1 and r<=Rm-2: c=tom('ouro',0)                               # filete dourado
                else: c=tom('pelo',3 if z==Hm-1 else (2 if z>=Hm-3 else 1))           # borda de madeira
            if c is not None: sl[y,x,:3]=c; sl[y,x,3]=255
    fm.append(sl)
Image.fromarray(np.concatenate(fm,1)).save(D+'mesa_fatias.png')
info['mesa']={'fatias':Hm,'w':Wm,'h':Wm,'raio':Rm,'altura':Hm}
json.dump(info,open(D+'objetos.json','w'),ensure_ascii=False,indent=1); print(info)
