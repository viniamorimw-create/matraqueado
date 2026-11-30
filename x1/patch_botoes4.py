# fileira de 4 botões iguais: 3 itens ativáveis + habilidade do personagem
P='/home/claude/bozo/Matraqueado.html'
s=open(P,encoding='utf-8').read()
def r1(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]);s=s.replace(a,b)
r1('''h+=b?'<button type="button" class="slot px'+(modoItem===i?' ativo':'')+'" data-it="'+i+'" aria-label="Item: '+b.nome+'" style="border-color:'+RAR_COR[b.r]+'">'+b.curto+'</button>':'<span class="slot vazio px">–</span>';''',
'''h+=b?'<button type="button" class="slot b4 px'+(modoItem===i?' ativo':'')+'" data-it="'+i+'" aria-label="Item: '+b.nome+'" style="--rar:'+RAR_COR[b.r]+'">'+b.curto+'</button>':'<span class="slot b4 vazio px">Vazio</span>';''')
r1('''  if(temPerso("tamandua"))h+='<button type="button" class="slot px rext'+(R.lingua?' vazio':'')+(modoLing?' ativo':'')+'" data-ling="1" aria-label="Língua comprida">Língua</button>';''',
'''  var pp=persoPor(R.perso)||PERSOS[0];
  if(temPerso("tamandua"))h+='<button type="button" class="slot b4 hab px'+(R.lingua?' usado':'')+(modoLing?' ativo':'')+'" data-ling="1" aria-label="Língua comprida">Língua</button>';
  else h+='<button type="button" class="slot b4 hab px" data-hab="1" aria-label="Habilidade: '+pp.poder+'">'+({capivara:"Calma",arara:"Olho vivo",lobo:"Notívago",onca:"Rainha"}[pp.id]||pp.poder)+'</button>';''')
r1('''var b=e.target.closest("[data-it],[data-rext],[data-ling]");if(!b)return;''','''var b=e.target.closest("[data-it],[data-rext],[data-ling],[data-hab]");if(!b)return;
  if(b.hasAttribute("data-hab")){$("btn-bonus").click();return}''')
import json,base64,io
import numpy as np
from PIL import Image
A=json.load(open('/home/claude/x1/ui2_arte.json'))
im=Image.open(io.BytesIO(base64.b64decode(A['btn']['src'].split(',',1)[1]))).convert('RGBA');arr=np.array(im).astype(float)
r,g,bb=arr[:,:,0],arr[:,:,1],arr[:,:,2];ouro=(r>140)&(g>90)&(bb<120)&(r-bb>70)
for c in range(3):arr[:,:,c]=np.where(ouro,arr[:,:,c],arr[:,:,c]*.72)
o=io.BytesIO();Image.fromarray(arr.clip(0,255).astype('uint8'),'RGBA').save(o,'WEBP',quality=92);A['btn']['src']='data:image/webp;base64,'+base64.b64encode(o.getvalue()).decode()
css='''
/* 4 botões iguais */
body.surv #bonus{display:flex!important;margin:11px 0 -6px!important}
body.surv #bonus #btn-bonus{display:none!important}
body.surv #slots{display:grid!important;grid-template-columns:repeat(4,1fr);gap:6px!important;flex:1;width:100%}
body.surv #slots .slot.b4,body.surv #bonus .slot.b4[data-ling]{border-style:solid!important;border-width:10px!important;border-image:url(@BTN) 13 fill/10px stretch!important;background:none!important;box-shadow:none!important;outline:0!important;
  height:36px!important;min-height:0!important;width:auto!important;max-width:none!important;padding:0 2px!important;margin:0!important;display:flex!important;align-items:center;justify-content:center;
  font-family:var(--fx)!important;font-size:16px!important;letter-spacing:.5px!important;line-height:1;color:var(--creme)!important;text-transform:uppercase;white-space:nowrap;overflow:hidden;opacity:1!important;filter:none}
body.surv #slots .slot.b4::before,body.surv #slots .slot.b4::after{display:none!important}
body.surv #slots .slot.b4[data-it]{color:var(--rar,#fff2d6)!important}
body.surv #slots .slot.b4.vazio{color:#7d6a52!important;filter:brightness(.8)}
body.surv #slots .slot.b4.hab{color:#ffd75a!important}
body.surv #slots .slot.b4.usado{filter:grayscale(.7) brightness(.7)}
body.surv #slots .slot.b4.ativo{filter:brightness(1.3) drop-shadow(0 0 4px #ffd75a)}
@media (max-width:380px){body.surv #slots .slot.b4{font-size:13px!important;height:32px!important;letter-spacing:0!important}}
'''.replace('@BTN',A['btn']['src'])
i=s.index('</style>');s=s[:i]+css+s[i:]
open(P,'w',encoding='utf-8').write(s);print('ok')
