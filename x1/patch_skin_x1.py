# duelo com o mesmo visual da mesa: molduras novas, painel único, 4 botões (3 itens + habilidade)
import json,base64,io
import numpy as np
from PIL import Image
p='/home/claude/x1/base.html'
s=open(p,encoding='utf-8').read()
def r1(a,c):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,c)
A=json.load(open('/home/claude/x1/ui2_arte.json'));O=json.load(open('/home/claude/x1/mesa_arte.json'))
def escurece(k,f):
    im=Image.open(io.BytesIO(base64.b64decode(A[k]['src'].split(',',1)[1]))).convert('RGBA');arr=np.array(im).astype(float)
    r,g,b=arr[:,:,0],arr[:,:,1],arr[:,:,2];ouro=(r>140)&(g>90)&(b<120)&(r-b>70)
    for c in range(3):arr[:,:,c]=np.where(ouro,arr[:,:,c],arr[:,:,c]*f)
    o=io.BytesIO();Image.fromarray(arr.clip(0,255).astype('uint8'),'RGBA').save(o,'WEBP',quality=92);A[k]['src']='data:image/webp;base64,'+base64.b64encode(o.getvalue()).decode()
for k,f in {'btn':.72,'rolar':.72,'rolar2':.62,'caixa':.72,'barra':.75,'painel':.78,'barra_v':.75}.items():escurece(k,f)
def u(k):return 'url('+A[k]['src']+')'
def nine(k,bw):return 'border-style:solid!important;border-width:%s!important;border-image:%s %d fill/%s stretch!important;background:none!important;box-shadow:none!important'%(bw,u(k),A[k]['s'],bw)
css='''
/* ===== duelo com o visual novo da mesa ===== */
.app{--fx:"PixB","JerseyG",sans-serif}
.app :is(.topo,.dica,.placas,.acao,.itens,.cartela) *{font-family:var(--fx)!important;font-weight:400!important}
.topo{background:none!important;box-shadow:none!important;border:0!important;padding:6px 0 2px!important;margin-left:-2px!important;margin-right:-2px!important;align-items:center!important}
.topo::before,.topo::after{display:none!important}
.topo .placa-m{background-image:url(@TSF)!important;height:64px!important;background-size:contain!important;background-position:center!important}
.topo .tit{flex:1 1 auto!important;margin:0 4px!important}.topo .tit b{display:none!important}
#btn-sair,#btn-regras{@BTN;height:36px;padding:0 4px!important;font-size:17px!important;color:#fff2d6!important;min-width:70px;display:inline-flex!important;align-items:center;justify-content:center;gap:5px}
#btn-sair::before{content:"";width:20px;height:18px;background:@SETA center/contain no-repeat}
#btn-sair::after,#btn-regras::after{display:none!important}
.dica{@BARRA;min-height:34px;display:flex!important;align-items:center;justify-content:center;padding:1px 14px!important;position:relative;margin:4px 6px!important}
.dica span{font-size:16px!important;color:#fff2d6!important;line-height:1.05;text-align:center}
.dica::before,.dica::after{content:"";position:absolute;top:50%;width:9px;height:9px;margin-top:-4.5px;background:@LOSANGO center/contain no-repeat}
.dica::before{left:0}.dica::after{right:0}
.placas{@PAINEL;display:grid!important;grid-template-columns:1fr 1.3fr 1fr auto;gap:0!important;padding:0!important;border-width:14px!important;border-image-width:14px!important}
.placa{border:0!important;border-image:none!important;background:none!important;box-shadow:none!important;min-height:0!important;padding:0 4px 4px!important;display:flex!important;flex-direction:column;align-items:center;justify-content:center;gap:2px;position:relative;color:#fff2d6!important}
.placa::before,.placa::after{display:none!important}
.placa+.placa{border-left:2px solid #c9952f!important}
.placa>span{@FITA;height:20px;display:inline-flex!important;align-items:center;justify-content:center;padding:0 3px!important;font-size:14px!important;line-height:1!important;color:#3a1406!important;text-transform:uppercase;letter-spacing:1px;white-space:nowrap;opacity:1!important}
.placa b{font-size:26px!important;color:#fff2d6!important;text-shadow:2px 2px 0 #000;line-height:.9!important}
.placa.vendo{outline:0!important}.placa.vez b{color:#ffd75a!important}
.placa.bomba .barra{position:static!important;display:block;width:90%;height:7px!important;border:1px solid #c9952f!important;background:#120a0c!important;margin-top:1px}
.placa.bomba .barra i{background:linear-gradient(90deg,#ffd75a,#ff7a1e)!important}
.placa.bomba.perigo .barra i{background:#ff3a2a!important}
.acao{align-items:center!important;gap:8px!important}
#btn-rolar{@ROLAR;min-height:54px;padding:0!important;font-size:34px!important;color:#fff2d6!important;text-shadow:2px 2px 0 #4a0606;letter-spacing:2px;line-height:1;white-space:nowrap;display:flex!important;align-items:center;justify-content:center;gap:8px}
#btn-rolar:active{border-image-source:@ROLAR2!important}
#btn-rolar:disabled{filter:grayscale(.45) brightness(.75)}
.tent{@CAIXA;flex:none!important;width:98px!important;height:54px!important;padding:0 2px!important;display:grid!important;grid-template-columns:24px 1fr;align-content:center;align-items:center;column-gap:4px}
.tent::before{content:"";grid-row:1/3;width:24px;height:24px;background:@DADO center/contain no-repeat}
.tent span{font-size:12px!important;color:#fff2d6!important;line-height:1;text-align:center}
.tent b{font-size:28px!important;color:#fff2d6!important;text-shadow:2px 2px 0 #000;line-height:.85!important;text-align:center}
.itens{display:grid!important;grid-template-columns:repeat(4,1fr);gap:6px!important;margin:8px 0 2px!important}
.itens:empty{display:grid!important}
.item{@BTN;height:36px!important;min-height:0!important;min-width:0!important;padding:0 2px!important;display:flex!important;align-items:center;justify-content:center;font-size:16px!important;letter-spacing:.5px;color:#fff2d6!important;text-transform:uppercase;white-space:nowrap;overflow:hidden;opacity:1!important}
.item[data-it]{color:var(--rar,#fff2d6)!important}
.item.vazio{color:#7d6a52!important;filter:brightness(.8)}
.item.hab{color:#ffd75a!important}
.item.usado{filter:grayscale(.7) brightness(.7)}
.item.ativo{filter:brightness(1.3) drop-shadow(0 0 4px #ffd75a)}
.cartela{@CART;padding:0!important}
@media not all and (min-width:960px) and (min-aspect-ratio:4/3){
 .app{height:100dvh;min-height:0;overflow:hidden}
 #cena{height:min(calc(min(100vw,430px)*.472),27vh)!important;min-height:0!important;flex:none}
 .cartela{flex:1 1 0!important;min-height:0!important}
 .cartela .bozo{grid-template-rows:repeat(3,minmax(0,1fr)) auto!important;min-height:0}
 .cartela .casa{min-height:0!important;overflow:hidden;padding:1px 2px!important;gap:0!important}
 .cartela .bozo{flex:1 1 0!important;height:auto!important;padding:0 4px 0!important;margin-top:-4px!important}
 .cartela .casa b:empty{display:none!important}
 .cartela .casa b{min-height:0!important;line-height:1!important}
 .cartela .casa strong{line-height:1!important}
 .cartela .casa.general{padding:2px!important}
}
@media (max-height:800px) and (max-width:959px){#cena{height:min(calc(min(100vw,430px)*.472),22vh)!important}.item{height:30px!important}}
@media (max-height:700px) and (max-width:959px){#cena{height:min(calc(min(100vw,430px)*.472),21vh)!important}.dados{margin:0!important}.dado{width:min(14vw,46px)!important;height:min(14vw,46px)!important}}
.cartela .bozo{background:transparent!important}
.cartela .casa{background:transparent!important;border-color:#3a1c0c!important}
.cartela .casa strong{text-transform:uppercase;font-size:clamp(12px,2.1vh,18px)!important;color:#2a1306!important;letter-spacing:1px}
.cartela .casa b{font-size:clamp(14px,2.6vh,26px)!important}
.cartela .total{@TOTAL;margin:4px -18px -16px!important;min-height:40px;padding:0 6px!important;display:flex!important;align-items:center;gap:6px}
.cartela .total::before,.cartela .total::after{content:"";flex:none;width:20px;height:24px;background:@LOUROE center/contain no-repeat}
.cartela .total::after{background-image:@LOUROD}
.cartela .total span{font-size:24px!important;color:#fff2d6!important;text-transform:uppercase;letter-spacing:2px;text-shadow:2px 2px 0 #3a0404}
.cartela .total b{margin-left:auto!important;font-size:32px!important;color:#fff2d6!important;text-shadow:2px 2px 0 #3a0404}
.cartela .total{position:relative}.cartela .total .ver-cart{position:absolute!important;left:50%;top:50%;transform:translate(-50%,-50%);margin:0!important}
.ver-cart{@BTN;height:28px;padding:0 6px!important;font-size:14px!important;color:#fff2d6!important}
@media (max-height:760px){
 .dica{min-height:28px;margin:2px 6px!important}.dica span{font-size:14px!important}
 .placas{border-width:11px!important;border-image-width:11px!important}.placa>span{height:17px;font-size:12px!important}.placa b{font-size:21px!important}
 .placa.bomba .barra{height:5px!important}
 #btn-rolar{min-height:44px;font-size:28px!important}.tent{height:44px!important}.tent b{font-size:22px!important}.tent span{font-size:10px!important}
 .itens{margin:4px 0 0!important}.item{height:30px!important;font-size:14px!important}
 .cartela{border-width:11px 13px!important;border-image-width:11px 13px!important}
 .cartela .total{margin:3px -13px -11px!important;min-height:32px}.cartela .total span{font-size:19px!important}.cartela .total b{font-size:24px!important}
 .cartela .casa strong{font-size:12px!important}.cartela .casa b{font-size:14px!important}
}
/* placar compacto */
.placas{border-width:10px!important;border-image-width:10px!important}
.placa{flex-direction:column!important;flex-wrap:nowrap;gap:1px!important;padding:0 2px 2px!important}
.placa>span{height:15px!important;font-size:11px!important;padding:0 1px!important;letter-spacing:.3px!important}
.placa b{font-size:19px!important;line-height:1!important}
.placa.bomba .barra{width:86%!important;height:5px!important;margin-top:1px}
@media (min-width:381px){.placa>span{font-size:13px!important;height:17px!important}.placa b{font-size:23px!important}}
.placas{grid-template-columns:1fr 1fr 1fr!important;grid-template-rows:auto auto!important;border-width:10px!important;border-image-width:10px!important;padding:0!important}
.placa{flex-direction:row!important;flex-wrap:nowrap!important;justify-content:center!important;align-items:center!important;column-gap:4px!important;row-gap:1px!important;padding:1px 2px 2px!important}
.placa>span{height:16px!important;font-size:11px!important;padding:0 1px!important;letter-spacing:0!important}
.placa b{font-size:19px!important}
.placa.bomba{grid-column:1/-1!important;grid-row:1!important;flex-wrap:wrap!important;border-left:0!important;border-bottom:2px solid #c9952f!important;padding-bottom:4px!important;margin-bottom:2px}
.placa.bomba .barra{flex-basis:100%;width:96%!important;height:6px!important;margin:1px 0 3px!important;order:-1}
.placa[data-v="ele"]{grid-column:2;grid-row:2}.placa.rodada{grid-column:3;grid-row:2}.placa[data-v="eu"]{grid-column:1;grid-row:2;border-left:0!important}
.placa{padding:1px 5px 2px!important}
@media (min-width:400px){.placa>span{font-size:13px!important;height:18px!important}.placa b{font-size:23px!important}}
.etiquetas{height:14px!important;line-height:14px!important;margin:1px auto 2px!important;font-size:14px!important}
.cartela .casa{display:flex!important;flex-direction:column;align-items:center;justify-content:center;gap:1px!important;padding:2px!important}
.cartela .casa>*{position:static!important;margin:0!important}
.cartela .casa strong{line-height:1!important}
.cartela .casa b{line-height:1!important;min-height:0!important}
.cartela .casa.pode b.x{font-size:clamp(9px,1.6vh,13px)!important;color:#b0895a!important;letter-spacing:2px!important;line-height:1!important}
.cartela .casa b:empty{display:none!important}
@media (max-width:380px){.placa>span{font-size:11px!important;letter-spacing:0}.placa b{font-size:21px!important}.item{font-size:13px!important;height:32px!important}}
'''
rep={'@BTN':nine('btn','10px'),'@BARRA':nine('barra','9px'),'@PAINEL':nine('painel','17px'),'@FITA':nine('fita','0 14px').replace(' %d fill'%A['fita']['s'],' 0 %d fill'%A['fita']['s']),
 '@ROLAR2':u('rolar2'),'@ROLAR':nine('rolar','18px 20px'),'@CAIXA':nine('caixa','11px'),'@CART':nine('cartela','16px 18px'),'@TOTAL':nine('barra_v','12px')}
for k,v in rep.items():css=css.replace(k,v)
for k in ['seta','losango','dado','louroE','louroD']:css=css.replace('@'+k.upper(),u(k))
css=css.replace('@TSF',O['titulo_sf']['src'])
css+='.cartela .casa{justify-content:flex-start!important;padding-top:3px!important}\n.cartela .casa.general{justify-content:center!important}\n'
i=s.index('</style>');s=s[:i]+css+s[i:]
r1('    <div class="itens px" id="itens"></div>\n','')
r1('      <div class="tent px"><span>Tentativas</span><b id="tent">3</b></div>\n    </div>\n','      <div class="tent px"><span>Tentativas</span><b id="tent">3</b></div>\n    </div>\n    <div class="itens px" id="itens"></div>\n')
# 4 botões fixos: 3 itens + habilidade (abre as bênçãos)
r1('''  if(bn.length)h+='<button type="button" class="item benc" data-benc="1" aria-label="Ver bênçãos">Bênçãos '+bn.length+'</button>';
  l.forEach(function(b,i){h+='<button type="button" class="item'+(J.modo===i?' ativo':'')+'" data-it="'+i+'" style="border-color:'+b.cor+'" aria-label="Item: '+b.nome+'">'+b.curto+'</button>'});
  if(rx)h+='<button type="button" class="item'+(rx.usado?' usado':'')+'" data-rext="1" aria-label="Rolamento extra da fase">+1/F</button>';''',
'''  var n=0;l.slice(0,3).forEach(function(b,i){n++;h+='<button type="button" class="item'+(J.modo===i?' ativo':'')+'" data-it="'+i+'" style="--rar:'+b.cor+'" aria-label="Item: '+b.nome+'">'+b.curto+'</button>'});
  if(rx&&n<3){n++;h+='<button type="button" class="item'+(rx.usado?' usado':'')+'" data-rext="1" aria-label="Rolamento extra da fase">+1/F</button>'}
  for(;n<3;n++)h+='<span class="item vazio">Vazio</span>';
  var pp=E().perso?E().perso():null;
  h+='<button type="button" class="item hab" data-benc="1" aria-label="Habilidade e bênçãos">'+(pp?pp.curto:"Bênçãos")+'</button>';''')
open(p,'w',encoding='utf-8').write(s);print('ok')
