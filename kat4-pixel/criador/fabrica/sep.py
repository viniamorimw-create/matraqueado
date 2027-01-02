import numpy as np,os,glob
from PIL import Image
from scipy import ndimage as ndi
def abre(n):
    a=np.array(Image.open(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)),'arte_origem',f'{n}_*.webp'))[0]).convert('RGB')).astype(int);R,G,B=a[...,0],a[...,1],a[...,2]
    verde=(G>120)&(G>R*1.5)&(G>B*1.5)
    # interior verde fechado (vão de boné) também some; verde das roupas é bem mais escuro
    o=np.dstack([a,np.where(verde,0,255)]).astype(np.uint8);return o
def sprites(n,minimo=900):
    a=abre(n);m=ndi.binary_opening(a[...,3]>0,np.ones((3,3)));l,k=ndi.label(m,np.ones((3,3)));s=ndi.find_objects(l);r=[]
    for i,q in enumerate(s):
        ar=(l[q]==i+1).sum()
        if ar>=minimo: r.append((q[1].start,q[0].start,q[1].stop,q[0].stop,int(ar),i+1))
    return a,l,r
