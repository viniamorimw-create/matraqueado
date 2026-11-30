from PIL import Image
import numpy as np, json, base64, io
im=np.array(Image.open('ref.jpg').convert('RGB')).astype(float)
from scipy import ndimage
def crop(b):
    x0,y0,x1,y1=b;c=im[y0:y1,x0:x1].copy()
    g=(c[:,:,1]>c[:,:,0]+35)&(c[:,:,1]>c[:,:,2]+20)
    g=ndimage.binary_dilation(g,iterations=3)
    for y in range(c.shape[0]):
        row=g[y]
        if not row.any():continue
        ok=np.where(~row)[0]
        if len(ok)==0:continue
        for x in np.where(row)[0]:
            j=ok[np.argmin(np.abs(ok-x))];c[y,x]=c[y,j]
    return c
def limpa(c,x0,y0,x1,y1):
    for y in range(y0,y1):
        L=c[y,x0];R=c[y,x1]
        for x in range(x0+1,x1):
            t=(x-x0)/(x1-x0);c[y,x]=L*(1-t)+R*t
    return c
def limpaV(c,x0,y0,x1,y1):   # vertical interpolation (for horizontal bands)
    for x in range(x0,x1):
        T=c[y0,x];B=c[y1,x]
        for y in range(y0+1,y1):
            t=(y-y0)/(y1-y0);c[y,x]=T*(1-t)+B*t
    return c
O={}
def salva(n,c,larg=None):
    img=Image.fromarray(np.clip(c,0,255).astype('uint8'))
    if larg and img.width>larg: img=img.resize((larg,round(img.height*larg/img.width)),Image.LANCZOS)
    img.save(n+'.png');b=io.BytesIO();img.save(b,'WEBP',quality=90,method=6)
    O[n]={'src':'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode(),'w':img.width,'h':img.height}
# estáticos
salva('sair',crop((30,14,216,86)));salva('menu',crop((807,14,995,86)));salva('titulo',crop((293,6,731,94)))
salva('info',crop((170,458,216,502)))
# pontos da noite: limpa o número
c=crop((692,322,921,423));c=limpa(c,62,38,166,94);salva('pnoite',c)
# dica: barra limpa
c=crop((34,455,991,508));c=limpa(c,40,8,917,45);salva('dica',c)
# painel meta: limpa todo o interior
c=crop((42,524,983,663));c=limpa(c,22,14,918,124);salva('painel',c)
salva('fita_meta',crop((276,535,530,570)))
c=crop((806,535,942,570));c=limpa(c,26,6,110,29);salva('fita',c)
# rolar
c=crop((218,823,737,947));c=limpa(c,40,22,478,100);salva('rolar',c)
# tentativas: limpa o número
c=crop((768,825,989,941));c=limpa(c,88,46,200,104);salva('tent',c)
# botões pequenos
c=crop((84,965,291,1023));c=limpa(c,14,10,192,47);salva('chip',c)
salva('lingua_ic',crop((782,972,832,1012)))
# cartela: moldura (interior limpo)
c=crop((36,1038,991,1427));c[22:367,24:931]=[244,224,182];salva('cartela',c)
# total: limpa número
c=crop((36,1438,991,1526));c=limpa(c,770,16,860,72);salva('total',c)
salva('louro',crop((95,1460,140,1505)))
json.dump(O,open('/home/claude/x1/mesa_arte.json','w'))
print({k:(v['w'],v['h'],len(v['src'])//1000) for k,v in O.items()})
# molduras compactas para border-image (cantos + faixa limpa)
def compacta(c,sx,sy,cx,cy,espelha=False):
    h,w,_=c.shape
    L=c[:,:sx];R=c[:,w-sx:]
    if espelha: L=R[:,::-1]
    rows=np.concatenate([L,c[:,cx:cx+4],R],1)
    if sy:
        T=rows[:sy];B=rows[h-sy:];rows=np.concatenate([T,rows[cy:cy+4],B],0)
    return rows
def leb(n): return np.array(Image.open(n+'.png').convert('RGB')).astype(float)
for n,a in {'dica':(40,0,700,0,False),'painel':(30,30,620,70,False),'rolar':(46,0,260,0,True),'cartela':(40,40,480,200,False),'chip':(16,0,100,0,False)}.items():
    c=compacta(leb(n),*a);salva(n+'_9',c);O[n+'_9']['s']=(a[0],a[1])
json.dump(O,open('/home/claude/x1/mesa_arte.json','w'))
