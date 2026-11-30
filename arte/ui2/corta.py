from PIL import Image
import numpy as np
from scipy import ndimage
def pecas(arq,minpx=400):
    a=np.array(Image.open(arq).convert('RGB')).astype(int)
    mag=(a[:,:,0]>200)&(a[:,:,2]>200)&(a[:,:,1]<90)
    fg=~mag
    lab,k=ndimage.label(ndimage.binary_closing(fg,iterations=3))
    out=[]
    for sl in ndimage.find_objects(lab):
        h=sl[0].stop-sl[0].start;w=sl[1].stop-sl[1].start
        if h*w<minpx: continue
        c=a[sl];m=fg[sl]
        # despill: pixels near magenta
        rgba=np.dstack([c,np.where(m,255,0)]).astype('uint8')
        out.append((sl[0].start,sl[1].start,Image.fromarray(rgba,'RGBA')))
    return a.shape,out
for arq in ['molduras.png','icones.png']:
    sh,ps=pecas(arq)
    # ordena por linha (faixas de 120px) depois coluna
    ps.sort(key=lambda p:(round(p[0]/150),p[1]))
    print(arq,sh,len(ps))
    for i,(y,x,im) in enumerate(ps):
        n=arq[0]+str(i);im.save(n+'.png');print(n,y,x,im.size)
