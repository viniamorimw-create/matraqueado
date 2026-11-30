# Recorta faces, copo e patinha da folha do ChatGPT (fundo magenta) e gera sprites pixel art.
import numpy as np, json, base64, io
from PIL import Image
from scipy import ndimage
from corta import reduz_moda
A=np.array(Image.open('in/dados_copo.png').convert('RGB')).astype(int)
def magm(a): return (a[...,0]>150)&(a[...,1]<120)&(a[...,2]>150)&((a[...,0]+a[...,2])/2-a[...,1]>110)
MAG=magm(A)
SO={}
def comps(y0,y1,minA=2000,dil=3):
    sub=~MAG[y0:y1];lab,n=ndimage.label(ndimage.binary_dilation(sub,iterations=dil))
    bb=[]
    for li,s in enumerate(ndimage.find_objects(lab)):
        mm=np.ones_like(MAG);mm[y0:y1]=lab!=li+1;mm|=MAG
        SO[(s[0].start+y0,s[0].stop+y0,s[1].start,s[1].stop)]=mm
        h=s[0].stop-s[0].start;w=s[1].stop-s[1].start
        if h*w>minA:bb.append((s[0].start+y0,s[0].stop+y0,s[1].start,s[1].stop))
    return sorted(bb,key=lambda b:b[2])
def corta(b,pad=0):
    y0,y1,x0,x1=b;return A[y0-pad:y1+pad,x0-pad:x1+pad],MAG[y0-pad:y1+pad,x0-pad:x1+pad]
def lum(c): return c[...,0]*.3+c[...,1]*.59+c[...,2]*.11
N=32
fb=comps(15,185);S=max(max(b[1]-b[0],b[3]-b[2]) for b in fb)
def quad(b):
    cy=(b[0]+b[1])//2;cx=(b[2]+b[3])//2;return (cy-S//2,cy-S//2+S,cx-S//2,cx-S//2+S)
faces=[reduz_moda(*corta(quad(b)),N,cores=24) for b in fb]
assert len(faces)==6,len(faces)
cor=[corta(b) for b in comps(380,535)]
assert len(cor)==3
def corpo(rgb,m):
    l=lum(rgb);k=(~m)&(l>90);return rgb[k].mean(0)
base=faces[0];B=base[...,:3].astype(float)
bodyB=np.array([B[...,c][(base[...,3]>0)&(lum(B)>170)].mean() for c in range(3)])
alvos={'osso':None,'verm':corpo(*cor[0]),'azul':corpo(*cor[1]),'gem':corpo(*cor[2]),
       'roxo':np.array([196,160,236.]),'ouro':np.array([244,200,86.])}
print({k:(None if v is None else v.round()) for k,v in alvos.items()})
lin=[]
for nome,T in alvos.items():
    fila=[]
    for f in faces:
        o=f.copy();
        if T is not None:
            F=f[...,:3].astype(float);L=lum(F);a=f[...,3]>0
            claro=a&(L>110)
            Tl=T*1.12
            o[...,:3][claro]=np.clip(Tl*(L[claro]/lum(bodyB))[:,None],0,255)
            esc=a&~claro
            o[...,:3][esc]=np.clip(F[esc]*.55+T*.18,0,255)
        fila.append(o)
    lin.append(np.concatenate(fila,1))
folha=Image.fromarray(np.concatenate(lin,0).astype(np.uint8),'RGBA')
folha.save('dados/faces.png');print('faces',folha.size)
folha.resize((folha.width*3,folha.height*3),Image.NEAREST).save('dados/v_faces.png')
# copo (4 quadros) e patas (3)
cb=comps(530,880,minA=20000)
pb=comps(800,1000,minA=8000)
print('copo',cb,'pata',pb)
H=max(b[1]-b[0] for b in cb);W=max(b[3]-b[2] for b in cb)
CN=48
qs=[]
for b in cb:
    y0,y1,x0,x1=b;cx=(x0+x1)//2;yb=y1  # alinha pela base
    r=A[yb-H:yb,cx-W//2:cx-W//2+W];m=SO[b][yb-H:yb,cx-W//2:cx-W//2+W]
    qs.append(reduz_moda(r,m,CN,cores=28))
copo=Image.fromarray(np.concatenate(qs,1),'RGBA');copo.save('dados/copo.png');print('copo',copo.size)
copo.resize((copo.width*4,copo.height*4),Image.NEAREST).save('dados/v_copo.png')
H=max(b[1]-b[0] for b in pb);W=max(b[3]-b[2] for b in pb)
ps=[]
for b in pb:
    y0,y1,x0,x1=b;cx=(x0+x1)//2;cy=(y0+y1)//2
    r=A[cy-H//2:cy-H//2+H,cx-W//2:cx-W//2+W];m=SO[b][cy-H//2:cy-H//2+H,cx-W//2:cx-W//2+W]
    ps.append(reduz_moda(r,m,22,cores=12))
pata=Image.fromarray(np.concatenate(ps,1),'RGBA');pata.save('dados/pata.png');print('pata',pata.size)
pata.resize((pata.width*8,pata.height*8),Image.NEAREST).save('dados/v_pata.png')
def b64(im):
    bio=io.BytesIO();im.save(bio,'PNG',optimize=True);return 'data:image/png;base64,'+base64.b64encode(bio.getvalue()).decode()
open('dados/dados_arte.js','w').write('var DADOS_ARTE='+json.dumps({'faces':b64(folha),'copo':b64(copo),'copoN':len(qs),'pata':b64(pata),'pataN':len(ps)})+';')
print('js bytes',len(open('dados/dados_arte.js').read()))
