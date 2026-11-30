# Recorta uma folha de expressões 3x2 (fundo magenta) em quadros alinhados, tira o fundo e reduz para o tamanho de pixel da cena.
import sys
from PIL import Image
import numpy as np
def faixas(v,th=.97):
    out=[];ini=None
    for i,x in enumerate(v):
        if x>=th and ini is None:ini=i
        if x<th and ini is not None:out.append((ini,i-1));ini=None
    if ini is not None:out.append((ini,len(v)-1))
    return out
def quadros(path):
    a=np.array(Image.open(path).convert('RGB')).astype(int)
    mag=(a[:,:,0]>170)&(a[:,:,1]<110)&(a[:,:,2]>170)
    fc=faixas(mag.mean(0));fr=faixas(mag.mean(1))
    cols=[(fc[i][1]+1,fc[i+1][0]-1) for i in range(len(fc)-1)]
    rows=[(fr[i][1]+1,fr[i+1][0]-1) for i in range(len(fr)-1)]
    w=min(c1-c0+1 for c0,c1 in cols);h=min(r1-r0+1 for r0,r1 in rows)
    out=[]
    for r0,r1 in rows:
        for c0,c1 in cols:
            cx=(c0+c1)//2;x0=cx-w//2
            out.append((a[r1-h+1:r1+1,x0:x0+w],mag[r1-h+1:r1+1,x0:x0+w]))
    return out,w,h
def reduz_moda(rgb,mag,N,cores=40):
    """Cada pixel final recebe a cor que mais aparece no seu bloco (depois de reduzir a paleta): pixel art nítida, sem cores lavadas."""
    h,w=mag.shape;M=round(N*h/w)
    base=rgb.copy();base[mag]=(18,10,12)                     # o magenta não ocupa lugar na paleta
    pal=Image.fromarray(base.astype(np.uint8)).quantize(colors=cores,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE)
    idx=np.array(pal);P=np.array(pal.getpalette()[:cores*3]).reshape(-1,3)
    mx=P.max(1)/255.;mn=P.min(1)/255.;sat=np.where(mx>0,(mx-mn)/np.maximum(mx,1e-6),0)
    peso=1+4*sat*mx                                           # cores vivas (olhos, gravata, brasa) pesam mais que o pelo escuro
    ys=np.linspace(0,h,M+1).astype(int);xs=np.linspace(0,w,N+1).astype(int)
    o=np.zeros((M,N,4),np.uint8)
    for j in range(M):
        for i in range(N):
            m=mag[ys[j]:ys[j+1],xs[i]:xs[i+1]]
            if m.mean()>.5:continue
            v=idx[ys[j]:ys[j+1],xs[i]:xs[i+1]][~m]
            c=(np.bincount(v,minlength=cores)*peso).argmax()
            o[j,i,:3]=P[c];o[j,i,3]=255
    return o
def reduz(rgb,mag,N):
    h,w=mag.shape;M=round(N*h/w)
    alpha=(~mag).astype(float)
    ys=np.linspace(0,h,M+1).astype(int);xs=np.linspace(0,w,N+1).astype(int)
    o=np.zeros((M,N,4),np.uint8)
    for j in range(M):
        for i in range(N):
            al=alpha[ys[j]:ys[j+1],xs[i]:xs[i+1]];c=rgb[ys[j]:ys[j+1],xs[i]:xs[i+1]]
            if al.mean()<.5:continue
            wts=al[...,None];col=(c*wts).sum((0,1))/max(1,wts.sum())
            o[j,i,:3]=col.clip(0,255);o[j,i,3]=255
    return o
if __name__=="__main__":
    path,N,saida=sys.argv[1],int(sys.argv[2]),sys.argv[3]
    modo=sys.argv[4] if len(sys.argv)>4 else "moda"
    qs,w,h=quadros(path)
    def realce(r,m):   # média por bloco + cor e contraste realçados (personagens escuros, como o chefe final)
        from PIL import ImageEnhance
        im=Image.fromarray(reduz(r,m,N),'RGBA');al=im.split()[3]
        rgb=ImageEnhance.Contrast(ImageEnhance.Color(im.convert('RGB')).enhance(1.35)).enhance(1.15)
        return np.array(Image.merge('RGBA',(*rgb.split(),al)))
    fr=[(reduz_moda(r,m,N) if modo=="moda" else realce(r,m) if modo=="realce" else reduz(r,m,N)) for r,m in qs]
    M=fr[0].shape[0]
    folha=np.zeros((M,N*len(fr),4),np.uint8)
    for k,f in enumerate(fr):folha[:,k*N:(k+1)*N]=f
    img=Image.fromarray(folha,'RGBA')
    # paleta reduzida (cores parecidas viram uma só), mantendo a transparência
    if modo=="media":
        rgb=img.convert('RGB').quantize(colors=48,method=Image.Quantize.MEDIANCUT).convert('RGB')
        img=Image.merge('RGBA',(*rgb.split(),img.split()[3]))
    img.save(saida);print(saida,img.size,'quadro',N,'x',M)
