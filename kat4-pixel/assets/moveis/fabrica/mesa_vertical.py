# mesa grande de 8 lugares na vertical (comprida para baixo), montada em camadas como o sprite stacking, já no ângulo do salão
import numpy as np, json
from PIL import Image
L={}; exec(open('/home/claude/kat4px_src/moveis/recortar.py').read().split('def mascara')[0],L); G=L['G']; G['OUT']=L['OUT']
R=G['RAMPAS']; hx=G['hx']; OUT=G['OUT']
M=[hx(c) for c in R['madeira']]; F=[hx(c) for c in R['feltro']]; O=[hx(c) for c in R['ouro']]; ESC=hx(R['escuro'][0])
S=0.40            # achatamento do chão (o mesmo das mesas desenhadas)
a,b=64,230        # meia largura e meio comprimento do tampo: comprida para baixo, 8 lugares com espaço entre as banquetas
H=74              # altura do tampo
W=2*a+6; HS=int(H+2*b*S+12); cx=W//2; cy=HS-int(b*S)-4   # cy = linha do chão no centro da mesa
img=np.zeros((HS,W,4),np.uint8)
uu,vv=np.meshgrid(np.arange(W),np.arange(HS))
rng=np.random.default_rng(3); veio=rng.random((400,400))
def camada(z,dentro,cor):
    X=uu-cx; Y=(vv-(cy-z))/S; m=dentro(X,Y)
    c=cor(X,Y,z,m); img[m,:3]=c[m]; img[m,3]=255
def sombra_lado(X,Y,ra,rb,base):  # lado da peça: claro à esquerda, escuro à direita, meio na frente
    ang=np.arctan2(Y/rb,X/ra); k=np.clip(base+np.round(-1.6*np.cos(ang)+0.4*np.sin(ang)),0,6).astype(int)
    return np.array(M)[k]
# bases e pés (dois pedestais)
for py in (-b*0.46,b*0.46):
    for z in range(0,7):
        r=26-max(0,z-3)*2
        camada(z,lambda X,Y,py=py,r=r:((X/r)**2+((Y-py)/r)**2)<=1,lambda X,Y,z,m,py=py,r=r:sombra_lado(X,Y-py,r,r,2 if z<6 else 3))
    for z in range(7,H-9):
        r=9+max(0,10-z)*0.8+ (2 if z>H-16 else 0)
        camada(z,lambda X,Y,py=py,r=r:((X/r)**2+((Y-py)/r)**2)<=1,lambda X,Y,z,m,py=py,r=r:sombra_lado(X,Y-py,r,r,2))
# tampo: borda de madeira grossa (9 camadas) com a de cima mais clara
for z in range(H-9,H+1):
    def cor(X,Y,z,m):
        if z<H: return sombra_lado(X,Y,a,b,3 if z>H-4 else 2)
        e=(X/a)**2+(Y/b)**2; g=veio[(np.clip(Y,-199,199)*0.5+200).astype(int)%400,(np.clip(X,-199,199)*3+200).astype(int)%400]
        k=np.where(e>0.93,5,np.where(g>0.7,4,3)); k=np.where((X<-a*0.3)&(e>0.8),k+1,k)
        return np.array(M)[np.clip(k,0,6)]
    camada(z,lambda X,Y:((X/a)**2+(Y/b)**2)<=1,cor)
# feltro com fio dourado
fa,fb=a-11,b-12
def feltro(X,Y,z,m):
    e=(X/fa)**2+(Y/fb)**2; g=veio[(Y.astype(int)*7+200)%400,(X.astype(int)*13+200)%400]
    c=np.where((g>0.82)[...,None],F[3],F[2]); c=np.where((e>0.9)[...,None],np.array(F[1]),c)
    return np.where((e>0.965)[...,None],np.array(O[1]),c)
X=uu-cx; Y=(vv-(cy-H))/S; mf=((X/fa)**2+(Y/fb)**2)<=1; img[mf,:3]=feltro(X,Y,H,mf)[mf]
# 8 porta-copos na borda, um por lugar (3 de cada lado comprido e 1 em cada ponta)
lug=[(-1,-0.62),(-1,0),(-1,0.62),(1,-0.62),(1,0),(1,0.62),(0,-1),(0,1)]
for sx,sy in lug:
    if sx: px,py=sx*(a-5.5),sy*b*0.9
    else: px,py=0,sy*(b-5.5)
    d=((X-px)**2+((Y-py)*S)**2)
    img[(d<=9)&(d>3),:3]=O[1]; img[d<=3,:3]=M[0]
# contorno de 1 px
op=img[...,3]>0; from scipy import ndimage as nd
borda=nd.binary_dilation(op)&~op; img[borda,:3]=ESC; img[borda,3]=255
ys,xs=np.where(img[...,3]>0); y0,x0=ys.min(),xs.min(); img=img[y0:ys.max()+1,x0:xs.max()+1]
# canecas de chope em alguns porta-copos (das peças do salão)
import os
if os.path.exists(OUT+'caneca.png'):
    im=Image.fromarray(img); cans=[Image.open(OUT+'caneca.png').convert('RGBA'),Image.open(OUT+'caneca2.png').convert('RGBA')]
    for k,(sx,sy) in enumerate([(-1,-0.62),(1,0),(-1,0.62),(1,-0.62)]):
        py=sy*b*0.9; px=sx*(a-16)*(1-(py/b)**2)**0.5; c=cans[k%2]; u=int(cx-x0+px); v=int(cy-y0-H+py*S)
        im.alpha_composite(c,(u-c.width//2,v-c.height+3))
    img=np.array(im)
Image.fromarray(img).save(OUT+'mesa_vertical.png')
info=json.load(open(OUT+'moveis.json'))
info['mesa_vertical']={'w':int(img.shape[1]),'h':int(img.shape[0]),'ox':int(cx-x0),'oy':int(cy-y0),'alt':H,'a':a,'b':b,'sq':S,'feltro_rx':fa,'feltro_ry':int(fb*S),
  'lugares':[[round(sx*(a+24)) if sx else 0, round(sy*(b if sx else b+26))] for sx,sy in lug]}
json.dump(info,open(OUT+'moveis.json','w'),indent=1); print(info['mesa_vertical'])
Image.fromarray(img).resize((img.shape[1]*3,img.shape[0]*3),Image.NEAREST).save('/tmp/mv/mv.png')
