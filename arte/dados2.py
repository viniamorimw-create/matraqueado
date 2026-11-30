# Versão lisa: recorte em alta resolução (reamostragem suave, sem "moda" de blocos), para ficar igual à folha original.
import numpy as np, json, base64, io
from PIL import Image
from scipy import ndimage
exec(open('dados.py').read().split("N=32")[0])          # reaproveita A, MAG, comps, SO, corta, lum
def alfa(m):                                           # tira 2px da borda (franja magenta) e suaviza
    a=ndimage.binary_erosion(~m,iterations=2).astype(np.float32)
    return ndimage.gaussian_filter(a,0.7)
def lisa(rgb,m,W,H=None):
    a=alfa(m);h,w=m.shape;H=H or round(W*h/w)
    pre=np.dstack([rgb*a[...,None],a*255]).astype(np.float32)
    ch=[np.array(Image.fromarray(pre[...,k]).resize((W,H),Image.LANCZOS)) for k in range(4)]
    al=np.clip(ch[3],0,255);rgbo=np.clip(np.dstack(ch[:3])/np.maximum(al[...,None]/255,1e-3),0,255)
    o=np.dstack([rgbo,al]);o[al<8]=0;return o.astype(np.uint8)
fb=comps(15,185);S=max(max(b[1]-b[0],b[3]-b[2]) for b in fb)+6
def quad(b):
    cy=(b[0]+b[1])//2;cx=(b[2]+b[3])//2;return (cy-S//2,cy-S//2+S,cx-S//2,cx-S//2+S)
N=112
ESC=0.8                                                # tamanho das pintas (1 = original)
def pintas(rgb,m):
    rgb=rgb.copy().astype(float);L=lum(rgb);esc=(L<90)&~m
    lab,n=ndimage.label(esc);h,w=m.shape;novas=[]
    for k,sl in enumerate(ndimage.find_objects(lab)):
        pm=lab==k+1;ar=pm.sum()
        if ar<80 or ar>4000 or sl[0].start<8 or sl[1].start<8 or sl[0].stop>h-8 or sl[1].stop>w-8:continue
        d=ndimage.binary_dilation(pm,iterations=3);anel=ndimage.binary_dilation(pm,iterations=8)&~d&~m&(L>120)
        cyx=np.array(ndimage.center_of_mass(pm))
        y0,y1,x0,x1=sl[0].start-3,sl[0].stop+3,sl[1].start-3,sl[1].stop+3
        novas.append((cyx,rgb[y0:y1,x0:x1].copy(),d[y0:y1,x0:x1].astype(float),(y0,x0)))
        rgb[d]=np.median(rgb[anel],0)                    # apaga a pinta com a cor do corpo em volta
    for cyx,pat,pm,(y0,x0) in novas:
        ph,pw=pm.shape;nh,nw=max(1,round(ph*ESC)),max(1,round(pw*ESC))
        P=np.dstack([np.array(Image.fromarray(pat[...,c].astype(np.float32)).resize((nw,nh),Image.LANCZOS)) for c in range(3)])
        M=np.clip(np.array(Image.fromarray(ndimage.gaussian_filter(pm,0.8).astype(np.float32)).resize((nw,nh),Image.LANCZOS)),0,1)[...,None]
        cy=y0+ph/2;cx=x0+pw/2;yy=int(round(cy-nh/2));xx=int(round(cx-nw/2))
        rgb[yy:yy+nh,xx:xx+nw]=rgb[yy:yy+nh,xx:xx+nw]*(1-M)+P*M
    return rgb.clip(0,255).astype(int),m
faces=[lisa(*pintas(*corta(quad(b))),N) for b in fb]
cor=[corta(b) for b in comps(380,535)]
def corpo(rgb,m):
    l=lum(rgb);k=(~m)&(l>90);return rgb[k].mean(0)
B=faces[0][...,:3].astype(float);bodyB=B[(faces[0][...,3]>200)&(lum(B)>170)].mean(0)
alvos=[None,corpo(*cor[0]),corpo(*cor[1]),corpo(*cor[2]),np.array([196,160,236.]),np.array([244,200,86.])]
lin=[]
for T in alvos:
    fila=[]
    for f in faces:
        o=f.copy()
        if T is not None:
            F=f[...,:3].astype(float);L=lum(F)
            t=np.clip((L-70)/60,0,1)[...,None]           # mistura suave entre "corpo" (claro) e contorno/pinta (escuro)
            claro=np.clip(T*1.12*(L/lum(bodyB))[...,None],0,255)
            esc=np.clip(F*.55+T*.18,0,255)
            o[...,:3]=(claro*t+esc*(1-t)).astype(np.uint8)
        fila.append(o)
    lin.append(np.concatenate(fila,1))
folha=Image.fromarray(np.concatenate(lin,0),'RGBA')
cb=comps(530,880,minA=20000);pb=comps(800,1000,minA=8000)
H=max(b[1]-b[0] for b in cb);W=max(b[3]-b[2] for b in cb)
qs=[]
for b in cb[:1]:
    y0,y1,x0,x1=b;cx=(x0+x1)//2;yb=y1+4
    qs.append(lisa(A[yb-H-8:yb,cx-W//2-4:cx-W//2+W+4],SO[b][yb-H-8:yb,cx-W//2-4:cx-W//2+W+4],96,96))
copo=Image.fromarray(qs[0],'RGBA')
H=max(b[1]-b[0] for b in pb)+8;W=max(b[3]-b[2] for b in pb)+8
ps=[]
for b in pb[:2]:
    y0,y1,x0,x1=b;cx=(x0+x1)//2;cy=(y0+y1)//2
    ps.append(lisa(A[cy-H//2:cy-H//2+H,cx-W//2:cx-W//2+W],SO[b][cy-H//2:cy-H//2+H,cx-W//2:cx-W//2+W],64))
pata=Image.fromarray(np.concatenate(ps,1),'RGBA')
def b64(im):
    bio=io.BytesIO();im.save(bio,'WEBP',quality=88,method=6);d=bio.getvalue();print(len(d));return 'data:image/webp;base64,'+base64.b64encode(d).decode()
folha.save('dados/faces2.png');copo.save('dados/copo2.png');pata.save('dados/pata2.png')
open('dados/dados_arte.js','w').write('var DADOS_ARTE='+json.dumps({'faces':b64(folha),'copo':b64(copo),'copoN':1,'pata':b64(pata),'pataN':2})+';')
