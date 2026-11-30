# Recorta as folhas de interface (fundo magenta) em peças: componentes conectados, ordenados por linha e coluna.
import numpy as np, sys, json
from PIL import Image
from scipy import ndimage
U='/mnt/user-data/uploads/'
def pecas(src,minarea=2000):
    A=np.array(Image.open(src).convert('RGB')).astype(int)
    mag=((A[:,:,0]-A[:,:,1])>70)&((A[:,:,2]-A[:,:,1])>70)
    ob=~mag
    ob=ndimage.binary_opening(ob,iterations=2)
    lab,n=ndimage.label(ndimage.binary_dilation(ob,iterations=6))
    out=[]
    for sl in ndimage.find_objects(lab):
        y0,y1,x0,x1=sl[0].start,sl[0].stop,sl[1].start,sl[1].stop
        if (y1-y0)*(x1-x0)<minarea:continue
        rgba=np.zeros((y1-y0,x1-x0,4),np.uint8);rgba[:,:,:3]=A[y0:y1,x0:x1];rgba[:,:,3]=np.where(ob[y0:y1,x0:x1],255,0)
        # despilha a franja magenta: puxa o vermelho/azul excedente
        r,g,b=rgba[:,:,0].astype(int),rgba[:,:,1].astype(int),rgba[:,:,2].astype(int)
        m=np.minimum(r,b)-g;fr=(m>40)&(rgba[:,:,3]>0)
        rgba[fr,3]=0
        out.append(((y0+y1)//2,(x0+x1)//2,Image.fromarray(rgba),(x0,y0,x1,y1)))
    # ordena em linhas
    out.sort(key=lambda t:t[0]);linhas=[];
    for t in out:
        if linhas and abs(linhas[-1][0][0]-t[0])<120:linhas[-1].append(t)
        else:linhas.append([t])
    res=[]
    for l in linhas:res+=sorted(l,key=lambda t:t[1])
    return res
F={'janelas':'9c65df90','botoes':'684e12cb','mapa':'ebe31141','gato_velho':'66243c4f','vant':'9167b425','palco':'cf4a76c9','balcao':'cb8bfb67'}
for k,v in F.items():
    ps=pecas(U+v+'-image.png')
    print(k,[(p[2].size,p[3][:2]) for p in ps])
    for i,p in enumerate(ps):p[2].save('ui/%s_%d.png'%(k,i))
