import re,base64,io
from PIL import Image,ImageFilter
import numpy as np
P='/home/claude/bozo/Matraqueado.html'
s=open(P,encoding='utf-8').read()
i=s.index('#inicio:not(.cfg):not(.so-menu){background:url(')
m=re.search(r'url\((data:image/webp;base64,([^)]+))\)',s[i:])
im=np.array(Image.open(io.BytesIO(base64.b64decode(m.group(2)))).convert('RGBA'))
h=im.shape[0];y0=360
rgb=im[y0:,:,:3].astype(int)
obj=(rgb.max(2)>115)   # dados creme e louros dourados (tijolo é escuro)
mk=Image.fromarray((obj*255).astype('uint8')).filter(ImageFilter.MaxFilter(9))
mk=np.array(mk.filter(ImageFilter.GaussianBlur(1.2))).astype(float)/255
a=im[y0:,:,3].astype(float);im[y0:,:,3]=np.clip(np.maximum(a,mk*255),0,255).astype('uint8')
b=io.BytesIO();Image.fromarray(im,'RGBA').save(b,'WEBP',quality=92,method=6)
novo='data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
assert s.count(m.group(1))==1
s=s.replace(m.group(1),novo)
open(P,'w',encoding='utf-8').write(s);print('ok')
# arte de baixo: tira o degradê da espuma do chope e das cadeiras
s=open(P,encoding='utf-8').read()
i=s.index('#inicio:not(.cfg):not(.so-menu){background:url(')
m=list(re.finditer(r'url\((data:image/webp;base64,([^)]+))\)',s[i:i+3000000]))[1]
im=np.array(Image.open(io.BytesIO(base64.b64decode(m.group(2)))).convert('RGBA'))
h,w=im.shape[:2];Y=70
rgb=im[:Y,:,:3].astype(int);xs=np.arange(w)[None,:]
obj=(rgb.max(2)>115)|(((xs<100)|(xs>720))&(rgb[:,:,0]>88))
mk=Image.fromarray((obj*255).astype('uint8')).filter(ImageFilter.MaxFilter(7))
mk=np.array(mk.filter(ImageFilter.GaussianBlur(1.2))).astype(float)/255
a=im[:Y,:,3].astype(float);im[:Y,:,3]=np.clip(np.maximum(a,mk*255),0,255).astype('uint8')
b=io.BytesIO();Image.fromarray(im,'RGBA').save(b,'WEBP',quality=92,method=6)
assert s.count(m.group(1))==1
s=s.replace(m.group(1),'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode())
open(P,'w',encoding='utf-8').write(s);print('ok baixo')
