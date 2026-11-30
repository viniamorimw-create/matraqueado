# fundo novo da tela inicial (com quadro TOP 5) + logo nova
import numpy as np, json, base64, io
from PIL import Image, ImageFilter
W=820
im=Image.open('fundo2/fundo.png').convert('RGB');im=im.resize((W,round(im.height*W/im.width)),Image.LANCZOS)
A=np.array(im).astype(float);H=A.shape[0]
def fade(arr,lado,n):
    a=np.full(arr.shape[:2],255.0);r=np.linspace(0,1,n)
    if lado=='baixo':a[-n:]*=r[::-1][:,None]
    else:a[:n]*=r[:,None]
    return np.dstack([arr,a])
# faixa de tijolo que repete (2 fiadas), escolhida onde a emenda fica menos visível
best=min(range(640,880),key=lambda y:np.abs(A[y]-A[y+63]).mean());T=A[best:best+63]
print('tile y',best)
TOPH=820;topo=fade(A[:TOPH],'baixo',90)
base=fade(A[H-300:],'cima',80)
topo=Image.fromarray(topo.clip(0,255).astype(np.uint8),'RGBA')
L=Image.open('/tmp/logo/logo_kat4_completa.png').convert('RGBA')
ww=640;hh=round(L.height*ww/L.width)
p=L.resize((ww//2,hh//2),Image.LANCZOS);a=np.array(p);a[...,3]=np.where(a[...,3]>128,255,0)
p=Image.fromarray(a).resize((ww//2*2,hh//2*2),Image.NEAREST)
x=(W-p.width)//2;y=235
sh=Image.new('RGBA',topo.size,(0,0,0,0));sh.paste((10,0,0,150),(x+5,y+7),p.split()[3]);sh=sh.filter(ImageFilter.GaussianBlur(6))
p.save('fundo2/logo.png')  # a logo agora é um elemento separado (encolhe em telas baixas)
print('logo',p.size,x,y,'fim',y+p.height)
topo.save('fundo2/topo.png');Image.fromarray(base.clip(0,255).astype(np.uint8),'RGBA').save('fundo2/base.png');Image.fromarray(T.astype(np.uint8)).save('fundo2/tijolo.png')
def webp(im):
    b=io.BytesIO();im.save(b,'WEBP',quality=90,method=6);return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
J=json.load(open('/home/claude/x1/inicio_arte.json'))
J['topo']=webp(topo);J['logo']=webp(Image.open('fundo2/logo.png'));J['base']=webp(Image.open('fundo2/base.png'));J['tijolo']=webp(Image.open('fundo2/tijolo.png'))
json.dump(J,open('/home/claude/x1/inicio_arte.json','w'))
