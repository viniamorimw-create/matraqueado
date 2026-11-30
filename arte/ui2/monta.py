from PIL import Image
import numpy as np, json, base64, io
def chave(img):
    a=np.array(img.convert('RGB')).astype(int)
    r,g,b=a[:,:,0],a[:,:,1],a[:,:,2]
    mag=np.clip(((np.minimum(r,b)-g)-60)/80,0,1)   # 1 = magenta puro
    al=(1-mag)
    # despill: tira magenta das bordas
    m2=np.minimum(r,b)-g;sp=np.clip(m2-40,0,None)
    a[:,:,0]=np.clip(r-sp*.5,0,255);a[:,:,2]=np.clip(b-sp*.5,0,255)
    return Image.fromarray(np.dstack([a,(al*255)]).astype('uint8'),'RGBA')
M=Image.open('molduras.png');I=Image.open('icones.png')
def corta(src,box,pad=2):
    x0,y0,x1,y1=box;im=chave(src.crop((x0-pad,y0-pad,x1+pad,y1+pad)))
    bb=im.getchannel('A').point(lambda v:255 if v>60 else 0).getbbox();return im.crop(bb)
O={}
def salva(n,im,esc=.5,extra=None):
    im=im.resize((max(1,round(im.width*esc)),max(1,round(im.height*esc))),Image.LANCZOS)
    b=io.BytesIO();im.save(b,'WEBP',quality=92,method=6);d={'src':'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode(),'w':im.width,'h':im.height}
    if extra:d.update(extra)
    O[n]=d;im.save('o_'+n+'.png')
F={'btn':((56,48,308,150),13),'barra':((355,54,1487,142),12),'painel':((48,178,1009,342),23),'fita':((1052,215,1487,300),23),
   'rolar':((49,375,510,530),26),'rolar2':((538,375,992,531),26),'caixa':((1025,382,1226,520),14),'caixa_v':((1260,382,1487,520),14),
   'cartela':((88,565,1448,829),32),'barra_v':((41,859,1494,972),15)}
for n,(box,sl) in F.items(): salva(n,corta(M,box),extra={'s':sl})
IC={'seta':(112,106,352,324),'menu':(483,117,696,314),'info':(819,87,1066,336),'dado':(1182,87,1415,333),'fala':(105,425,352,626),
    'louroE':(485,396,682,638),'louroD':(850,396,1044,638),'pata':(1169,413,1415,629),'losango':(162,749,312,902),'ficha':(464,711,696,944),'prancheta':(806,687,1066,958)}
for n,box in IC.items(): salva(n,corta(I,box),esc=.35)
json.dump(O,open('/home/claude/x1/ui2_arte.json','w'))
print({k:(v['w'],v['h'],len(v['src'])//1000) for k,v in O.items()})
