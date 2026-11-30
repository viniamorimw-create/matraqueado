# Prepara as peças da caça-níquel: gabinete (sem a alavanca embutida), 3 quadros da alavanca e os símbolos dos rolos.
from PIL import Image, ImageEnhance
import numpy as np, json
from scipy import ndimage
K=1/7                                   # escala do gabinete: a janela de cada rolo fica com 28 px de largura
def mag(a): return (a[:,:,0]>150)&(a[:,:,1]<120)&(a[:,:,2]>150)&(a[:,:,0]-a[:,:,1]>90)
def reduz(a,alfa,W,H):                  # média por bloco só dos pixels opacos; alfa final binário
    h,w=alfa.shape;ys=np.linspace(0,h,H+1).astype(int);xs=np.linspace(0,w,W+1).astype(int);o=np.zeros((H,W,4),np.uint8)
    for j in range(H):
        for i in range(W):
            al=alfa[ys[j]:ys[j+1],xs[i]:xs[i+1]]
            if al.size==0 or al.mean()<.5:continue
            c=a[ys[j]:ys[j+1],xs[i]:xs[i+1]][al].mean(0);o[j,i,:3]=c.clip(0,255);o[j,i,3]=255
    return o
def realca(o,cor=1.2,con=1.1):
    im=Image.fromarray(o,'RGBA');al=im.split()[3];rgb=ImageEnhance.Contrast(ImageEnhance.Color(im.convert('RGB')).enhance(cor)).enhance(con)
    return Image.merge('RGBA',(*rgb.split(),al))
geo={}
# ---- gabinete
a=np.array(Image.open('in/gabinete.jpg').convert('RGB')).astype(int);m=mag(a)
lab,n=ndimage.label(m);janelas=[]
for k in range(1,n+1):
    ys,xs=np.where(lab==k)
    if len(ys)>2000 and not(ys.min()==0 or xs.min()==0):janelas.append((xs.min(),ys.min(),xs.max(),ys.max()))
janelas.sort()
op=~m;op[330:791,1070:]=False            # tira a alavanca que veio desenhada junto
X0,Y0=128,10;X1,Y1=1112,1230
W=round((X1-X0)*K);H=round((Y1-Y0)*K)
gab=reduz(a[Y0:Y1,X0:X1],op[Y0:Y1,X0:X1],W,H)
realca(gab).save('maq_gabinete.png')
geo['gab']=[W,H]
geo['janelas']=[[round((x0-X0)*K),round((y0-Y0)*K),round((x1-x0+1)*K),round((y1-y0+1)*K)] for x0,y0,x1,y1 in janelas]
geo['lampadas']=[[round((x-X0)*K),round((830-Y0)*K)] for x in (375,625,875)]
geo['letreiro']=[round((625-X0)*K),round((205-Y0)*K)]
placaX=round((1070-X0)*K);placaY=round((535-Y0)*K);placaH=round(230*K)
# ---- alavanca: 3 quadros alinhados pela placa dourada
b=np.array(Image.open('in/alavanca.jpg').convert('RGB')).astype(int);mb=mag(b)
ouro=(b[:,:,0]>190)&(b[:,:,1]>130)&(b[:,:,2]<90)
lab,n=ndimage.label(~mb);objs=[]
for k in range(1,n+1):
    ys,xs=np.where(lab==k)
    if len(ys)>20000:objs.append((xs.min(),xs.max(),ys.min(),ys.max(),k))
objs.sort()
fr=[];pl=[]
for x0,x1,y0,y1,k in objs:
    msk=lab==k;oy,ox=np.where(msk&ouro)
    pl.append((ox.min(),ox.max(),oy.min(),oy.max()))
s=placaH/np.mean([p[3]-p[2]+1 for p in pl])   # placa da alavanca com a altura da placa do gabinete
LW=0;quadros=[]
for (x0,x1,y0,y1,k),p in zip(objs,pl):
    # recorte com a placa como referência: 0 = canto superior esquerdo da placa
    cx0=x0-p[0];cy0=y0-p[2];cx1=x1-p[0];cy1=y1-p[2]
    quadros.append((x0,y0,x1,y1,cx0,cy0,cx1,cy1,k))
gx0=min(q[4] for q in quadros);gy0=min(q[5] for q in quadros);gx1=max(q[6] for q in quadros);gy1=max(q[7] for q in quadros)
FW=round((gx1-gx0+1)*s);FH=round((gy1-gy0+1)*s)
folha=np.zeros((FH,FW*3,4),np.uint8)
for i,((x0,x1,y0,y1,k),p) in enumerate(zip(objs,pl)):
    X=p[0]+gx0;Y=p[2]+gy0;sub=b[Y:Y+(gy1-gy0+1),X:X+(gx1-gx0+1)];msk=(lab==k)[Y:Y+(gy1-gy0+1),X:X+(gx1-gx0+1)]
    pad_h=(gy1-gy0+1)-sub.shape[0];pad_w=(gx1-gx0+1)-sub.shape[1]
    if pad_h>0 or pad_w>0:
        sub=np.pad(sub,((0,max(0,pad_h)),(0,max(0,pad_w)),(0,0)));msk=np.pad(msk,((0,max(0,pad_h)),(0,max(0,pad_w))))
    folha[:,i*FW:(i+1)*FW]=reduz(sub,msk,FW,FH)
realca(folha).save('maq_alavanca.png')
geo['alavanca']={'w':FW,'h':FH,'x':placaX+round(gx0*s),'y':placaY+round(gy0*s)}
geo['canvas']=[max(W,geo['alavanca']['x']+FW)+1,max(H,geo['alavanca']['y']+FH)+1]
# ---- símbolos: grade 4x2, sem o diabo (índice 6)
c=np.array(Image.open('in/simbolos.jpg').convert('RGB')).astype(int);mc=mag(c)
nomes=["dado","amuleto","carta","saco","ficha","gato","diabo","chope"];S=22;sim=[]
for idx in range(8):
    r,q=divmod(idx,4);cell=slice(r*512,(r+1)*512),slice(q*384,(q+1)*384)
    op=~mc[cell];ys,xs=np.where(op);sub=c[cell][ys.min():ys.max()+1,xs.min():xs.max()+1];msk=op[ys.min():ys.max()+1,xs.min():xs.max()+1]
    h,w=msk.shape;f=S/max(h,w);o=reduz(sub,msk,max(1,round(w*f)),max(1,round(h*f)))
    t=np.zeros((S,S,4),np.uint8);oy=(S-o.shape[0])//2;ox=(S-o.shape[1])//2;t[oy:oy+o.shape[0],ox:ox+o.shape[1]]=o
    sim.append(t)
usar=[0,1,2,3,4,5,7];geo['simbolos']=[nomes[i] for i in usar]
folha=np.concatenate([sim[i] for i in usar],1)
realca(folha,1.08,1.08).save("maq_simbolos.png");geo['S']=S
json.dump(geo,open('maq_geo.json','w'),indent=1,default=int);print(json.dumps(geo,default=int))
