from PIL import Image
import numpy as np
from collections import deque
im=np.array(Image.open('ref.png').convert('RGB')).astype(int)
B={'noit':(50,485,975,765),'cont':(45,785,980,950),'cla':(65,965,955,1095),'tut':(55,1105,505,1235),'cfg':(515,1105,970,1235)}
for n,(x0,y0,x1,y1) in B.items():
    c=im[y0:y1,x0:x1];h,w,_=c.shape
    frame=(c[:,:,1]>105)&(c[:,:,0]>160)   # dourado
    bg=np.zeros((h,w),bool);q=deque()
    for x in range(w):
        for y in (0,h-1): q.append((y,x))
    for y in range(h):
        for x in (0,w-1): q.append((y,x))
    while q:
        y,x=q.popleft()
        if y<0 or x<0 or y>=h or x>=w or bg[y,x] or frame[y,x]:continue
        bg[y,x]=True;q.extend([(y+1,x),(y-1,x),(y,x+1),(y,x-1)])
    # erode bg 3px so the dark outline next to the gold stays
    from PIL import ImageFilter
    m=Image.fromarray((~bg*255).astype('uint8')).filter(ImageFilter.MaxFilter(5))
    a=np.array(m)
    rgba=np.dstack([c.astype('uint8'),a])
    ys,xs=np.where(a>0);rgba=rgba[ys.min():ys.max()+1,xs.min():xs.max()+1]
    Image.fromarray(rgba,'RGBA').save(n+'.png');print(n,rgba.shape)
# mantém só o maior componente e limpa o texto dinâmico da Noitada
from scipy import ndimage
for n in B:
    im2=np.array(Image.open(n+'.png'));a=im2[:,:,3]>0
    lab,k=ndimage.label(a)
    if k>1:
        sz=ndimage.sum(a,lab,range(1,k+1));keep=lab==(1+int(np.argmax(sz)));keep=ndimage.binary_fill_holes(keep)
        im2[:,:,3]=np.where(keep,im2[:,:,3],0)
        ys,xs=np.where(im2[:,:,3]>0);im2=im2[ys.min():ys.max()+1,xs.min():xs.max()+1]
    if n=='noit':
        x0,x1,y0,y1=422,832,138,232
        rng=np.random.default_rng(1)
        for y in range(y0,y1):
            L=im2[y,x0,:3].astype(float);R=im2[y,x1,:3].astype(float)
            for x in range(x0+1,x1):
                t=(x-x0)/(x1-x0);im2[y,x,:3]=np.clip(L*(1-t)+R*t+rng.normal(0,2.5,3),0,255)
    Image.fromarray(im2,'RGBA').save(n+'.png');print(n,im2.shape)
