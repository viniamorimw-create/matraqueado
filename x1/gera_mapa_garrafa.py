# ícones do mapa dos duelos: tira a bomba da placa e põe a garrafinha
from PIL import Image, ImageFilter
import numpy as np, sys
def gera(src,dst,garrafa):
    im=np.array(Image.open(src).convert('RGBA')).astype(int);h,w,_=im.shape
    yy,xx=np.mgrid[0:h,0:w];cx,cy=w/2-.5,h/2-.5
    disco=np.hypot(xx-cx,yy-cy)<34
    fa=(xx>=42)&(xx<=78)&(yy>=4)&(yy<=42)
    m=(np.hypot(xx-46,yy-57)<25)|fa
    # a faísca invade a borda: copia a borda espelhada do lado esquerdo
    rim=fa&~disco
    im[rim]=im[yy[rim],w-1-xx[rim]]
    m&=disco
    out=im.copy()
    for y in range(h):
        row=np.where(disco[y]&~m[y])[0]
        if len(row)==0:continue
        for x in np.where(m[y])[0]:
            L=row[row<x];R=row[row>x]
            if len(L) and (not len(R) or x-L.max()<=R.min()-x):
                seg=L[L>L.max()-12];s=seg[(len(seg)-1)-((x-L.max()-1)%len(seg))]
            else:
                seg=R[R<R.min()+12];s=seg[((R.min()-x-1)%len(seg))]
            out[y,x]=im[y,s]
    base=Image.fromarray(out.astype('uint8'))
    g=Image.open(garrafa).convert('RGBA');s=72/g.height
    g=g.resize((round(g.width*s),72),Image.LANCZOS).rotate(-16,Image.NEAREST,expand=True)
    # sombra leve
    sh=Image.new('RGBA',base.size,(0,0,0,0));al=g.split()[3].point(lambda v:110 if v>40 else 0)
    sh.paste((20,8,0,255),(round(cx-g.width/2)+3,round(cy-g.height/2)),al)
    sh=sh.filter(ImageFilter.GaussianBlur(1.6))
    base=Image.alpha_composite(base,sh)
    a=np.array(g);a[...,3]=np.where(a[...,3]>110,255,0);g=Image.fromarray(a)
    base.paste(g,(round(cx-g.width/2),round(cy-g.height/2)-2),g)
    base.putalpha(Image.fromarray(im[...,3].astype('uint8')))
    base.save(dst)
if __name__=='__main__':gera(*sys.argv[1:4])
