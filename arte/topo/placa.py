# recorta a placa de madeira "MATRAQUEADO" da arte da página inicial (sem tijolo, gato e dados)
import numpy as np
from PIL import Image
from scipy import ndimage
A=np.array(Image.open('/home/claude/site/assets/home/fundo_icone.png').convert('RGB')).astype(int)
x0,y0,x1,y1=120,270,700,400
C=A[y0:y1,x0:x1];r,g,b=C[...,0],C[...,1],C[...,2]
wood=(r>140)&(g>70)&(b<140)&(r>g)&(r-b>60)
lab,n=ndimage.label(wood);sz=ndimage.sum(wood,lab,range(1,n+1));big=np.argmax(sz)+1
# a placa é o maior pedaço de madeira, mais o que estiver dentro dela (letras, estrelas)
w=lab==big
h,W=w.shape;col=np.zeros_like(w);row=np.zeros_like(w)
for x in range(W):
    ys=np.where(w[:,x])[0]
    if len(ys):col[ys[0]:ys[-1]+1,x]=True
for y in range(h):
    xs=np.where(w[y])[0]
    if len(xs):row[y,xs[0]:xs[-1]+1]=True
m=col&row
m=ndimage.binary_fill_holes(m)
lum=r*.3+g*.5+b*.2
d=ndimage.binary_dilation(m,iterations=3)&~m&(lum<75)
m=m|d
ys,xs=np.where(m);m=m[ys.min():ys.max()+1,xs.min():xs.max()+1];C=C[ys.min():ys.max()+1,xs.min():xs.max()+1]
m=np.pad(m,3);C=np.pad(C,((3,3),(3,3),(0,0)))
m=ndimage.binary_opening(m,iterations=1)
bo=ndimage.binary_dilation(m,iterations=2)&~m
out=np.zeros(m.shape+(4,),np.uint8);out[...,:3]=C;out[...,3]=m*255;out[bo]=(42,16,10,255)
Image.fromarray(out).save('topo/placa_madeira.png');print(out.shape)
