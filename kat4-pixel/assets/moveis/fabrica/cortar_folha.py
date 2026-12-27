# recorta todas as peças de uma folha com fundo magenta, em ordem de leitura (linhas e colunas)
import sys, numpy as np
from PIL import Image
from scipy import ndimage as nd
def mascara(a):
    r,g,b=[a[...,i].astype(int) for i in range(3)]
    fundo=(r>150)&(b>150)&(g<110)&(abs(r-b)<90)
    m=~fundo; m=nd.binary_opening(m,iterations=1); return nd.binary_erosion(m,iterations=2)
def pecas(path,min_area=3000,dil=6):
    a=np.array(Image.open(path).convert('RGB')); m=mascara(a)
    lab,n=nd.label(nd.binary_dilation(m,iterations=dil)); out=[]
    for i,s in enumerate(nd.find_objects(lab)):
        if (s[0].stop-s[0].start)*(s[1].stop-s[1].start)<min_area: continue
        mm=m[s]&(lab[s]==i+1); out.append(((s[0].start+s[0].stop)/2,s[1].start,np.dstack([a[s],(mm*255).astype(np.uint8)])))
    # linhas: agrupa por centro vertical
    out.sort(key=lambda t:t[0]); linhas=[]; 
    for t in out:
        if linhas and abs(t[0]-linhas[-1][-1][0])<120: linhas[-1].append(t)
        else: linhas.append([t])
    res=[]
    for l in linhas: res+= [p for *_,p in sorted(l,key=lambda t:t[1])]
    return res
if __name__=='__main__':
    for nome in sys.argv[1:]:
        ps=pecas('/mnt/user-data/uploads/'+nome+'-image.png')
        print(nome,[(i,p.shape[1],p.shape[0]) for i,p in enumerate(ps)])
