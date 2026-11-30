# menu principal com as mesmas molduras da mesa (sem os botões recortados da arte)
import json,base64,io
import numpy as np
from PIL import Image
P='/home/claude/bozo/Matraqueado.html'
s=open(P,encoding='utf-8').read()
A=json.load(open('/home/claude/x1/ui2_arte.json'))
def escurece(k,f):
    im=Image.open(io.BytesIO(base64.b64decode(A[k]['src'].split(',',1)[1]))).convert('RGBA');arr=np.array(im).astype(float)
    r,g,b=arr[:,:,0],arr[:,:,1],arr[:,:,2];ouro=(r>140)&(g>90)&(b<120)&(r-b>70)
    for c in range(3):arr[:,:,c]=np.where(ouro,arr[:,:,c],arr[:,:,c]*f)
    o=io.BytesIO();Image.fromarray(arr.clip(0,255).astype('uint8'),'RGBA').save(o,'WEBP',quality=92);A[k]['src']='data:image/webp;base64,'+base64.b64encode(o.getvalue()).decode()
for k,f in {'btn':.72,'rolar':.72,'rolar2':.62,'painel':.78}.items():escurece(k,f)
def u(k):return 'url('+A[k]['src']+')'
def nine(k,bw):return 'border-style:solid!important;border-width:%s!important;border-image:%s %d fill/%s stretch!important;background:none!important;box-shadow:none!important;filter:none!important'%(bw,u(k),A[k]['s'],bw)
B='#inicio #ini-survival,#inicio #ini-cont,#inicio #ini-comecar,#inicio #ini-tuto,#inicio #ini-cfg'
css='''
/* ===== menu principal: molduras da mesa ===== */
@SEL{aspect-ratio:auto!important;width:100%!important;display:flex!important;flex-direction:column;align-items:center;justify-content:center;gap:2px;padding:0 8px!important;font-family:"PixB","JerseyG",sans-serif!important}
#inicio #ini-survival>*,#inicio #ini-cont>*,#inicio #ini-comecar>*,#inicio #ini-tuto>*,#inicio #ini-cfg>*{visibility:visible!important}
#inicio #ini-cont[hidden]{display:none!important}
#inicio .ini-ico,#inicio #ini-cont .ini-seta{display:none!important}
#inicio #ini-survival{@ROLAR;min-height:112px!important;height:112px!important}
#inicio #ini-survival:active{border-image-source:@ROLAR2!important}
#inicio #ini-survival>.ini-txt{position:static!important;display:flex!important;flex-direction:column;align-items:center;gap:4px!important}
#inicio #ini-survival .nt-tit{display:flex!important;align-items:center;gap:10px;font-size:36px!important;color:#fff2d6!important;text-shadow:2px 2px 0 #4a0606;letter-spacing:2px;line-height:1;border:0!important;padding:0!important;margin:0!important;white-space:nowrap}
#inicio #ini-survival .nt-tit i{display:block;width:11px;height:11px;background:@LOSANGO center/contain no-repeat;transform:none!important}
#inicio #ini-survival .ini-txt small{font-family:"PixB","JerseyG",sans-serif!important;font-size:18px!important;color:#ffd75a!important;text-shadow:1px 1px 0 #000;line-height:1!important;letter-spacing:.5px}
#inicio #ini-cont{@PAINEL;min-height:58px!important;height:58px!important}
#inicio #ini-cont .ini-txt{display:flex!important;flex-direction:column!important;align-items:center!important;justify-content:center;gap:1px;flex:0 1 auto!important;text-align:center;margin:0 auto!important;width:auto!important}
#inicio #ini-cont .ini-txt>span{font-size:24px!important;color:#ffd75a!important;text-transform:uppercase;letter-spacing:1px;text-shadow:2px 2px 0 #000}
#inicio #ini-cont .ini-txt small{display:block!important;font-size:14px!important;color:#e8d3b0!important}
#inicio #ini-comecar{@BTN;min-height:54px!important;height:54px!important}
#inicio #ini-comecar .ini-txt{font-family:"PixB","JerseyG",sans-serif!important;font-size:26px!important;color:#fff2d6!important;letter-spacing:1px;text-shadow:2px 2px 0 #000}
#inicio #ini-tuto,#inicio #ini-cfg{@BTN;min-height:48px!important;height:48px!important;padding:0 4px!important}
#inicio #ini-tuto span,#inicio #ini-cfg span{font-family:"PixB","JerseyG",sans-serif!important;font-size:22px!important;color:#fff2d6!important;text-transform:uppercase;letter-spacing:.5px;text-shadow:2px 2px 0 #000;white-space:nowrap}
@media (max-width:370px){#inicio #ini-survival .nt-tit{font-size:28px!important}#inicio #ini-tuto span,#inicio #ini-cfg span{font-size:16px!important}}
'''.replace('@SEL',B)
rep={'@BTN':nine('btn','10px'),'@PAINEL':nine('painel','14px'),'@ROLAR2':u('rolar2'),'@ROLAR':nine('rolar','18px 20px'),'@LOSANGO':u('losango')}
for k,v in rep.items():css=css.replace(k,v)
import base64 as _b
copo='data:image/png;base64,'+_b.b64encode(open('/home/claude/arte/copo/copo96.png','rb').read()).decode()
gim=Image.open('/home/claude/arte/garrafa/q0.png');gim=gim.crop(gim.getchannel('A').point(lambda v:255 if v>80 else 0).getbbox());gim=gim.resize((round(gim.width*96/gim.height),96),Image.LANCZOS)
_o=io.BytesIO();gim.save(_o,'PNG');garr='data:image/png;base64,'+_b.b64encode(_o.getvalue()).decode()
css+='''
#inicio #ini-survival{position:relative;padding:0 44px!important}
#inicio #ini-survival .nt-tit{font-size:32px!important;gap:7px!important}
#inicio #ini-survival .ini-ico{display:block!important;position:absolute!important;left:14px;top:50%%;width:30px!important;height:62px!important;margin:-31px 0 0!important;padding:0!important;border:0!important;background:url(%s) center/contain no-repeat!important;transform:rotate(-14deg);filter:drop-shadow(0 2px 1px rgba(0,0,0,.45))}
#inicio #ini-survival::after{content:"";display:block!important;position:absolute;right:14px;top:50%%;width:30px;height:62px;margin-top:-31px;background:url(%s) center/contain no-repeat;transform:scaleX(-1) rotate(-14deg);filter:drop-shadow(0 2px 1px rgba(0,0,0,.45))}
#inicio #ini-comecar{flex-direction:row!important;gap:10px!important}
#inicio #ini-comecar .ini-ico{filter:drop-shadow(0 2px 1px rgba(0,0,0,.45));display:block!important;position:static!important;width:32px!important;height:32px!important;margin:0!important;padding:0!important;border:0!important;background:url(%s) center/contain no-repeat!important}
/* brilho em degradê por cima da moldura e sombra leve */
#inicio #ini-survival,#inicio #ini-cont,#inicio #ini-comecar,#inicio #ini-tuto,#inicio #ini-cfg{position:relative;filter:drop-shadow(0 3px 2px rgba(0,0,0,.4))!important}
#inicio #ini-survival::before,#inicio #ini-cont::before,#inicio #ini-comecar::before,#inicio #ini-tuto::before,#inicio #ini-cfg::before{content:""!important;display:block!important;position:absolute!important;inset:-4px;pointer-events:none;z-index:0;
  background:linear-gradient(180deg,rgba(255,240,210,.22) 0%%,rgba(255,240,210,.06) 38%%,rgba(0,0,0,0) 55%%,rgba(0,0,0,.28) 100%%)!important;border:0!important;box-shadow:none!important;transform:none!important;width:auto!important;height:auto!important}
#inicio #ini-survival>*,#inicio #ini-cont>*,#inicio #ini-comecar>*,#inicio #ini-tuto>*,#inicio #ini-cfg>*{position:relative;z-index:1}
#inicio #ini-survival .ini-ico{position:absolute!important}
'''%(garr,garr,copo)
i=s.index('</style>');s=s[:i]+css+s[i:]
open(P,'w',encoding='utf-8').write(s);print('ok')
