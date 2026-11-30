# Tela inicial nova (arte do ChatGPT): topo com o logo, base com a mesa, tijolo para o meio, molduras dos botões e ícones.
import numpy as np, base64, io, json
from PIL import Image, ImageDraw
from scipy import ndimage
SRC=Image.open('in/tela_inicial.png').convert('RGB');A=np.array(SRC).astype(int)
def webp(im,q=86):
    b=io.BytesIO();im.save(b,'WEBP',quality=q,method=6);return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
def png(im):
    b=io.BytesIO();im.save(b,'PNG',optimize=True);return 'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
def esmaece(im,lado,n):   # transparência em degradê numa borda (para fundir com o tijolo)
    im=im.convert('RGBA');a=np.array(im);h=a.shape[0]
    g=np.linspace(0,1,n)
    if lado=='baixo':a[h-n:,:,3]=(a[h-n:,:,3]*g[::-1,None]).astype(np.uint8)
    else:a[:n,:,3]=(a[:n,:,3]*g[:,None]).astype(np.uint8)
    return Image.fromarray(a)
W=820
topo=esmaece(SRC.crop((0,0,1024,575)),'baixo',80).resize((W,round(575*W/1024)),Image.LANCZOS)
base=esmaece(SRC.crop((0,1258,1024,1536)),'cima',70).resize((W,round(278*W/1024)),Image.LANCZOS)
# tijolo desenhado na mesma paleta (2 fiadas, tijolos de 80x51 na escala da arte, metade disso aqui)
TW,TH=80,52;til=Image.new('RGB',(TW,TH));d=ImageDraw.Draw(til);rng=np.random.default_rng(3)
d.rectangle([0,0,TW,TH],fill=(14,4,10))
for row in range(2):
    y0=row*26;off=0 if row==0 else -20
    for k in range(-1,3):
        x0=off+k*40
        d.rectangle([x0+2,y0+2,x0+38,y0+23],fill=(52,9,17))
        d.rectangle([x0+2,y0+2,x0+38,y0+3],fill=(64,11,18))
ta=np.array(til).astype(int)
noise=rng.integers(-6,7,size=ta.shape[:2]);m=ta.sum(2)>60
for c in range(3):ta[...,c]=np.where(m,np.clip(ta[...,c]+noise*(1 if c==0 else .3),0,255),ta[...,c])
til=Image.fromarray(ta.astype(np.uint8))
# molduras dos botões (pixel art, 9 partes): contorno preto, faixa colorida com luz em cima e sombra embaixo, linha preta, chanfro de 3
def moldura(faixa,luz,sombra,fundo,bevel):
    U=32;im=Image.new('RGBA',(U,U),(0,0,0,0));d=ImageDraw.Draw(im)
    def octo(i,c):
        ch=max(0,4-i);pts=[(i+ch,i),(U-1-i-ch,i),(U-1-i,i+ch),(U-1-i,U-1-i-ch),(U-1-i-ch,U-1-i),(i+ch,U-1-i),(i,U-1-i-ch),(i,i+ch)];d.polygon(pts,fill=c)
    octo(0,(10,6,10));octo(1,luz);octo(2,faixa);octo(3,faixa);
    a=np.array(im);a[U-3:U-1]=np.where(a[U-3:U-1,:,3:4]>0,list(sombra)+[255],a[U-3:U-1]);im=Image.fromarray(a);d=ImageDraw.Draw(im)
    octo(4,(10,6,10));octo(5,bevel);
    d.rectangle([6,7,U-7,U-6],fill=fundo)
    return im.resize((U*2,U*2),Image.NEAREST)
OURO=((240,160,32),(255,214,90),(176,96,18))
M={'creme':moldura(*OURO,(246,218,162),(255,238,200)),
   'verm':moldura(*OURO,(160,26,34),(198,52,58)),
   'escuro':moldura(*OURO,(21,22,38),(36,38,58)),
   'escvm':moldura((232,44,52),(255,110,110),(150,20,28),(21,22,38),(36,38,58))}
# ícones: recorte com o fundo do botão apagado por inundação a partir das bordas
def icone(box,alt):
    x0,y0,x1,y1=box;r=A[y0:y1,x0:x1];bg=np.median(np.concatenate([r[0],r[-1],r[:,0],r[:,-1]]),0)
    perto=np.abs(r-bg).sum(2)<70;lab,_=ndimage.label(perto);borda=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))-{0}
    fora=np.isin(lab,list(borda))
    lb,n=ndimage.label(~fora);tam=ndimage.sum(np.ones_like(lb),lb,range(1,n+1))
    fica=np.isin(lb,[i+1 for i,t in enumerate(tam) if t>=.08*tam.max()])   # tira restos finos da moldura do botão
    o=np.dstack([r,np.where(fica,255,0)]).astype(np.uint8)
    im=Image.fromarray(o,'RGBA');bb=im.getbbox();im=im.crop(bb)
    return im.resize((round(im.width*alt/im.height),alt),Image.LANCZOS)
I={'dados':icone((138,618,335,728),84),'cartas':icone((128,790,328,928),96),'chope':icone((125,975,262,1108),96),
   'livro':icone((120,1152,248,1235),60),'engr':icone((554,1158,640,1236),62),'seta':icone((832,1002,898,1082),48)}
for k,v in I.items():v.save('inicio/i_%s.png'%k)
for k,v in M.items():v.save('inicio/m_%s.png'%k)
topo.save('inicio/topo.png');base.save('inicio/base.png');til.save('inicio/tijolo.png')
out={'topo':webp(topo),'base':webp(base),'tijolo':png(til)}
out.update({'m_'+k:png(v) for k,v in M.items()});out.update({'i_'+k:png(v) for k,v in I.items()})
open('/home/claude/x1/inicio_arte.json','w').write(json.dumps(out))
print({k:len(v) for k,v in out.items()},topo.size,base.size)
# prévia dos ícones e molduras
pv=Image.new('RGBA',(700,260),(60,20,20,255));x=10
for k,v in M.items():pv.alpha_composite(v.resize((96,96),Image.NEAREST),(x,10));x+=110
x=10
for k,v in I.items():pv.alpha_composite(v,(x,130));x+=v.width+10
pv.save('inicio/v.png')
