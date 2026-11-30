# habilidade diferente dos ativáveis: botão vinho com brilho dourado (mesa e duelo)
import json,base64,io
import numpy as np
from PIL import Image
p='/home/claude/bozo/Matraqueado.html';s=open(p,encoding='utf-8').read()
A=json.load(open('/home/claude/x1/ui2_arte.json'))
im=Image.open(io.BytesIO(base64.b64decode(A['btn']['src'].split(',',1)[1]))).convert('RGBA');arr=np.array(im).astype(float)
r,g,b=arr[...,0],arr[...,1],arr[...,2];ouro=(r>140)&(g>90)&(b<120)&(r-b>70)
L=(r*.3+g*.5+b*.2)*.72
for c,(a0,k) in zip(range(3),((70,3.2),(10,.8),(18,1.0))):arr[...,c]=np.where(ouro|(L<6)|(r>b+8),arr[...,c],a0+L*k)
o=io.BytesIO();Image.fromarray(arr.clip(0,255).astype('uint8'),'RGBA').save(o,'PNG');V='data:image/png;base64,'+base64.b64encode(o.getvalue()).decode()
css='body.surv #slots .slot.b4.hab{border-image-source:url(%s)!important;color:#ffe08a!important;filter:none;box-shadow:0 0 10px 2px rgba(255,207,74,.55)!important;border-radius:7px!important}body.surv #slots .slot.b4.hab.usado{filter:grayscale(.7) brightness(.7)}body.surv #slots .slot.b4.hab.ativo{filter:brightness(1.3) drop-shadow(0 0 5px #ffd75a)}\n'%V
i=s.index('</style>');s=s[:i]+css+s[i:]
a='.item.hab{color:#ffd75a!important}';assert s.count(a)==1
s=s.replace(a,'.item.hab{color:#ffe08a!important;border-image-source:url(%s)!important;filter:none;box-shadow:0 0 10px 2px rgba(255,207,74,.55)!important;border-radius:7px!important}.item.hab.usado{filter:grayscale(.7) brightness(.7)}'%V)
open(p,'w',encoding='utf-8').write(s);print('ok hab')
