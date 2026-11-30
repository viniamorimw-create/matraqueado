# tela da mesa montada com as molduras/ícones novos (cena, dados e copo continuam os atuais)
import json,base64
P='/home/claude/bozo/Matraqueado.html'
s=open(P,encoding='utf-8').read()
A=json.load(open('/home/claude/x1/ui2_arte.json'));O=json.load(open('/home/claude/x1/mesa_arte.json'))
from PIL import Image,ImageEnhance
import io
def escurece(k,f,sat=1.0):
    b64=A[k]['src'].split(',',1)[1];im=Image.open(io.BytesIO(base64.b64decode(b64))).convert('RGBA')
    import numpy as np
    arr=np.array(im).astype(float);r,g,bb=arr[:,:,0],arr[:,:,1],arr[:,:,2]
    ouro=(r>140)&(g>90)&(bb<120)&(r-bb>70)          # borda dourada fica como está
    for c in range(3):arr[:,:,c]=np.where(ouro,arr[:,:,c],arr[:,:,c]*f)
    rgb=Image.fromarray(arr.clip(0,255).astype('uint8'),'RGBA');o=io.BytesIO();rgb.save(o,'WEBP',quality=92,method=6)
    A[k]['src']='data:image/webp;base64,'+base64.b64encode(o.getvalue()).decode()
# tela do jogo: paleta dos botões mais escura
for k,f in {'btn':.72,'rolar':.72,'rolar2':.62,'caixa':.72,'barra':.75,'painel':.78,'barra_v':.75,'fita':1}.items(): escurece(k,f,.92)
def u(k): return 'url('+A[k]['src']+')'
def r1(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]);s=s.replace(a,b)
r1('''+"Meta"+''','''+"Meta da mesa"+''')
fnt='data:font/woff2;base64,'+base64.b64encode(open('/tmp/fnt/x_jersey-15/package/files/jersey-15-latin-400-normal.woff2','rb').read()).decode()
css='@font-face{font-family:"PixB";src:url(%s) format("woff2")}\n'%fnt
def nine(k,bw): return 'border-style:solid!important;border-width:%s!important;border-image:%s %d fill/%s stretch!important;background:none!important;box-shadow:none!important'%(bw,u(k),A[k]['s'],bw)
css+='''
/* ===== tela da mesa — molduras novas ===== */
body.surv .pagina{--fx:"PixB","JerseyG",sans-serif;--creme:#fff2d6}
body.surv .pagina :is(#dica,#placas,.acao,#bonus,.cartela,.topo) *{font-family:var(--fx)!important;font-weight:400!important}
body.surv .topo{background:linear-gradient(#3a0c10,#22070a)!important;box-shadow:inset 0 -2px 0 #b8862f,0 2px 0 rgba(0,0,0,.5)!important;border:0!important;padding:4px 6px!important;align-items:center}
body.surv #btn-sair,body.surv #btn-novo{@BTN;height:34px;padding:0 4px!important;display:inline-flex!important;align-items:center;justify-content:center;gap:5px;
  font-size:19px!important;color:var(--creme)!important;letter-spacing:.5px;line-height:1;min-width:84px;flex:none}
body.surv #btn-sair::after,body.surv #btn-novo::after{display:none!important}
body.surv #btn-sair::before,body.surv #btn-novo::before{content:""!important;display:block!important;position:static!important;width:20px;height:18px;background:@SETA center/contain no-repeat!important;border:0!important;box-shadow:none!important}
body.surv #btn-novo::before{background-image:@MENU!important;width:18px;height:16px}
body.surv h1.tit{background:url(@TIT) center/contain no-repeat!important;height:40px!important}
@TOPO2
/* dica */
body.surv #dica{@BARRA;min-height:34px;display:flex!important;align-items:center;justify-content:center;padding:1px 14px!important;position:relative}
body.surv #dica-t{font-size:16px!important;color:var(--creme)!important;line-height:1.05;text-align:center;white-space:normal!important;overflow:visible!important;display:inline-flex;align-items:center;gap:6px}
body.surv #dica::before,body.surv #dica::after{content:"";position:absolute;top:50%;width:9px;height:9px;margin-top:-4.5px;background:@LOSANGO center/contain no-repeat}
body.surv #dica::before{left:0}body.surv #dica::after{right:0}
/* painel meta + mesa */
body.surv #placas{@PAINEL;display:grid!important;grid-template-columns:1fr auto;gap:0!important;padding:0 2px 1px}
body.surv #placas .placa{border:0!important;border-image:none!important;background:none!important;box-shadow:none!important;min-height:0!important;padding:0 4px 16px!important;position:relative;clip-path:none!important;overflow:visible!important;
  display:flex!important;flex-direction:column;align-items:center;justify-content:flex-start;gap:1px}
body.surv #placas .placa::before,body.surv #placas .placa::after{display:none!important}
body.surv #placas .placa.rodada{border-left:2px solid #c9952f!important;padding-left:12px!important;min-width:118px}
body.surv #placas .placa>span{@FITA;height:22px;display:inline-flex!important;align-items:center;justify-content:center;padding:0 4px!important;margin:0 0 0 26px!important;
  font-size:15px!important;line-height:1!important;color:#3a1406!important;text-transform:uppercase;letter-spacing:1px;opacity:1!important;position:relative;white-space:nowrap;overflow:visible!important}
body.surv #placas .placa>span::before{content:"";position:absolute;left:-42px;top:50%;margin-top:-12px;width:24px;height:24px;background:@FICHA center/contain no-repeat}
body.surv #placas .placa.rodada>span::before{background-image:@PRANCHETA}
body.surv #placas .placa b{font-size:32px!important;color:var(--creme)!important;text-shadow:2px 2px 0 #000;line-height:.85!important;letter-spacing:1px}
body.surv #placas .placa .bat{left:4px!important;right:4px!important;bottom:1px!important;height:10px!important;gap:2px!important}
body.surv #placas .placa .bat i{border:1px solid #4a5a86!important;background:#121a33!important}
body.surv #placas .placa .bat i.r{background:#c41c1c!important;border-color:#e04a3a!important}
body.surv #placas .placa .bat i.r.fraco{background:#7a1e1e!important}
body.surv #placas .placa .bat i.b{background:#d08a4a!important;border-color:#f0b07a!important;box-shadow:0 0 4px rgba(208,138,74,.6)}
body.surv #placas .placa .bat i.p{background:#dfe5ee!important;border-color:#fff!important;box-shadow:0 0 5px rgba(223,229,238,.7)}
body.surv #placas .placa .bat i.o{background:#ffd75a!important;border-color:#fff1b0!important;box-shadow:0 0 6px rgba(255,215,90,.85)}
body.surv #placas .placa .bat i.sep{background:#f0b937!important;border:0!important;opacity:1!important;height:14px!important}
body.surv #placas .placa .bat i.sep.b{background:#e0985a!important;box-shadow:0 0 4px 1px rgba(224,152,90,.75)!important}
body.surv #placas .placa .bat i.sep.p{background:#eef2f8!important;box-shadow:0 0 4px 1px rgba(230,236,245,.75)!important}
body.surv #placas .placa .bat i.sep.o{background:#ffd75a!important;box-shadow:0 0 5px 1px rgba(255,215,90,.85)!important}
body.surv #placas .placa .bat i.sep.ok{box-shadow:0 0 8px 3px currentColor!important;animation:sepBrilho 1.6s ease-in-out infinite}
body.surv #placas .placa .bat i.sep.b.ok{color:#ffae6a}body.surv #placas .placa .bat i.sep.p.ok{color:#ffffff}body.surv #placas .placa .bat i.sep.o.ok{color:#ffe27a}
@keyframes sepBrilho{50%{filter:brightness(1.35)}}
body.surv #placas .placa .cart{left:12px!important;right:4px!important;bottom:1px!important;height:10px!important;gap:1px!important;padding:1px;border:1px solid #c9952f;background:#120a0c}
body.surv #placas .placa .cart i{border:0!important;background:#2a3352!important}
body.surv #placas .placa .cart i.u{background:#8a6a2a!important}
body.surv #placas .placa .cart i.a{background:#f0b937!important}
/* ação */
body.surv .acao{align-items:center!important;gap:8px!important}
body.surv #btn-rolar{@ROLAR;min-height:54px;padding:0!important;font-size:36px!important;color:var(--creme)!important;text-shadow:2px 2px 0 #4a0606;letter-spacing:2px;line-height:1;white-space:nowrap;
  display:flex!important;align-items:center;justify-content:center;gap:8px}
body.surv #btn-rolar:active{border-image-source:@ROLAR2!important}
body.surv #btn-rolar:disabled{filter:grayscale(.45) brightness(.75)}
body.surv #btn-rolar::after{background:@PATA center/contain no-repeat!important;width:24px!important;height:22px!important;position:static!important;margin:0!important}
body.surv .acao .tent{@CAIXA;flex:none!important;width:98px!important;height:54px!important;padding:0 2px!important;display:grid!important;grid-template-columns:24px 1fr;grid-template-rows:auto auto;
  align-content:center;align-items:center;column-gap:4px;row-gap:0;position:relative}
body.surv .acao .tent::before{content:"";grid-row:1/3;width:24px;height:24px;background:@DADO center/contain no-repeat}
body.surv .acao .tent span{display:block!important;font-size:12px!important;letter-spacing:0;color:var(--creme)!important;line-height:1;text-align:center;margin:0!important}
body.surv .acao .tent b{position:static!important;font-size:30px!important;color:var(--creme)!important;text-shadow:2px 2px 0 #000;line-height:.85!important;text-align:center;margin:0!important}
body.surv #bonus .chip,body.surv #bonus [data-ling]{@BTN;height:30px;min-height:30px!important;padding:0 6px!important;font-size:17px!important;color:var(--creme)!important;line-height:1;display:inline-flex!important;align-items:center;gap:5px}
body.surv #slots{display:flex!important;gap:6px!important;flex:1;min-width:0;align-items:center}
body.surv #slots .slot{flex:1 1 0!important;min-width:0!important;width:auto!important;max-width:none!important}body.surv #bonus{display:flex!important;gap:6px;align-items:center}
body.surv #slots [data-ling]{flex:none!important;font-size:16px!important;letter-spacing:0!important}
body.surv #bonus [data-ling]::before{content:""!important;display:block!important;position:static!important;flex:none;width:18px;height:15px;background:@FALA center/contain no-repeat}
body.surv #bonus .slot.vazio{background:transparent!important;border:2px dashed #c66a1e!important;border-image:none!important;box-shadow:none!important;color:#d07a2a!important}
body.surv .etiquetas{height:16px!important;line-height:16px!important;margin:-5px auto 11px!important;font-size:15px!important;overflow:visible}
body.surv .cartela .casa b{text-underline-offset:2px!important;text-decoration-thickness:2px!important}
body.surv .cartela .casa{overflow:hidden;min-height:0!important}
body.surv .cartela .bozo{grid-template-rows:repeat(4,minmax(0,1fr))!important;flex:1 1 auto;min-height:0}
body.surv .cartela #tabela{min-height:0}
body.surv #placas .placa>span{margin:0 auto 3px!important}
body.surv #placas .placa.fase>span{margin:0 28px 3px!important}
body.surv #placas .placa.fase>span::after{content:"";position:absolute;right:-27px;top:50%;margin-top:-10px;width:20px;height:20px;background:@FICHA center/contain no-repeat;display:block!important}
body.surv #placas .placa.fase>span::before{left:-27px!important;width:20px!important;height:20px!important;margin-top:-10px!important}
body.surv #placas .placa.rodada>span::before{display:none!important}
body.surv #placas .placa b{margin-top:1px}
body.surv .cartela .casa{padding:4px 2px 6px!important;gap:2px!important}
/* painel compacto: fita e número na mesma linha, barra embaixo */
body.surv #placas{border-width:14px!important;border-image-width:14px!important;padding:0!important}
body.surv #placas .placa{display:flex!important;flex-direction:row!important;align-items:center!important;justify-content:center!important;gap:8px!important;padding:0 4px 11px!important}
body.surv #placas .placa>span{margin:0!important;height:19px!important;font-size:14px!important}
body.surv #placas .placa.fase>span{margin:0 26px!important}
body.surv #placas .placa.fase>span::before{left:-40px!important}
body.surv #placas .placa.fase>span::after{right:-40px!important}
body.surv #placas .placa.fase>span::before,body.surv #placas .placa.fase>span::after{width:18px!important;height:18px!important;margin-top:-9px!important}
body.surv #placas .placa b{font-size:24px!important;margin:0!important;line-height:1!important}
body.surv #placas .placa .bat,body.surv #placas .placa .cart{height:8px!important;bottom:1px!important}
body.surv #placas .placa.rodada{min-width:0!important;padding-left:10px!important}
body.surv #placas .placa>span,body.surv #placas .placa>b{transform:translateY(-3px)}
body.surv #placas .placa .bat,body.surv #placas .placa .cart{bottom:-2px!important}
body.surv #placas .placa.fase{padding-right:10px!important}
@media (max-width:380px){body.surv #placas .placa>span{font-size:12px!important;letter-spacing:0!important;padding:0!important}body.surv #placas .placa.fase>span{margin:0 21px!important}
 body.surv #placas .placa.fase>span::before{left:-35px!important}body.surv #placas .placa.fase>span::after{right:-35px!important}
 body.surv #placas .placa.fase>span::before,body.surv #placas .placa.fase>span::after{width:15px!important;height:15px!important;margin-top:-7.5px!important}
 body.surv #placas .placa b{font-size:21px!important}body.surv #placas .placa{gap:5px!important}}
@media (min-width:960px) and (min-aspect-ratio:4/3){body.surv #placas .placa b{font-size:30px!important}}
body.surv #placas .placa.mald{display:none!important}
body.surv.mald .mesa{box-shadow:none!important}
/* cartela */
body.surv .cartela{@CART;padding:0!important}
body.surv .cartela .bozo{background:transparent!important;padding:0!important;margin-top:-4px!important}
body.surv .cartela .casa{background:transparent!important;border-color:#3a1c0c!important;display:flex!important;flex-direction:column;align-items:center;justify-content:center;gap:0;padding:2px 2px 4px!important}
body.surv .cartela .casa>*{position:static!important;margin:0!important}
body.surv .cartela .casa strong{text-transform:uppercase;font-size:clamp(12px,2.1vh,18px)!important;color:#2a1306!important;letter-spacing:1px;line-height:.95}
body.surv .cartela .casa b{font-size:clamp(14px,2.6vh,26px)!important;line-height:.9}
body.surv .cartela .casa.pode b.x{font-size:clamp(10px,1.6vh,14px)!important;color:#b0895a!important;letter-spacing:2px;line-height:1}
body.surv .cartela .total{@TOTAL;margin:4px -18px -16px!important;min-height:clamp(30px,5vh,40px);padding:0 6px!important;display:flex!important;align-items:center;gap:6px}
body.surv .cartela .total::before,body.surv .cartela .total::after{content:"";flex:none;width:20px;height:24px;background:@LOUROE center/contain no-repeat}
body.surv .cartela .total::after{background-image:@LOUROD}
body.surv .cartela .total span{display:block!important;text-transform:uppercase;font-size:24px!important;color:var(--creme)!important;letter-spacing:2px;text-shadow:2px 2px 0 #3a0404}
body.surv .cartela .total b{margin-left:auto!important;font-size:34px!important;color:var(--creme)!important;text-shadow:2px 2px 0 #3a0404;line-height:1}
@media (max-height:700px){
 body.surv #btn-sair,body.surv #btn-novo{height:30px;font-size:17px!important}
 body.surv #dica{min-height:28px}body.surv #dica-t{font-size:14px!important}
 body.surv #placas .placa b{font-size:26px!important}body.surv #placas .placa{padding-bottom:14px!important}
 body.surv #btn-rolar{min-height:46px;font-size:30px!important}
 body.surv .acao .tent{height:46px!important}body.surv .acao .tent span{font-size:10px!important}body.surv .acao .tent b{font-size:24px!important}
 body.surv .cartela{border-width:11px 13px!important;border-image-width:11px 13px!important}
 body.surv .cartela .total{margin:3px -13px -11px!important;min-height:32px}
 body.surv .cartela .total span{font-size:19px!important}body.surv .cartela .total b{font-size:26px!important}
 body.surv .cartela .casa strong{font-size:12px!important}body.surv .cartela .casa b{font-size:14px!important}body.surv .cartela .casa.pode b.x{font-size:9px!important}
 body.surv .cartela .casa{padding:1px 2px 0!important;gap:0}
}
@media (min-width:960px) and (min-aspect-ratio:4/3){
 body.surv #dica-t{font-size:19px!important}
 body.surv #placas .placa b{font-size:40px!important}
 body.surv .cartela .casa strong{font-size:22px!important}body.surv .cartela .casa.pode b.x{font-size:15px!important}body.surv .cartela .casa b{font-size:30px!important}
}
'''
rep={'@BTN':nine('btn','10px'),'@BARRA':nine('barra','9px'),'@PAINEL':nine('painel','17px'),'@FITA':nine('fita','0 15px').replace(' %d fill'%A['fita']['s'],' 0 %d fill'%A['fita']['s']),
 '@ROLAR2':u('rolar2'),'@ROLAR':nine('rolar','18px 20px'),'@CAIXA':nine('caixa','11px'),'@CART':nine('cartela','16px 18px'),'@TOTAL':nine('barra_v','12px')}
for k,v in rep.items(): css=css.replace(k,v)
for k in ['seta','menu','info','losango','ficha','prancheta','pata','dado','fala','louroE','louroD']: css=css.replace('@'+k.upper(),u(k))
css=css.replace('@TOPO2','''body.surv .topo{background:none!important;box-shadow:none!important;border:0!important;padding:6px 6px 2px!important;display:flex!important;align-items:center!important;justify-content:space-between!important;gap:6px!important}
body.surv .topo::before,body.surv .topo::after{display:none!important}
body.surv h1.tit{background-image:url(@TSF)!important;flex:1 1 auto!important;height:64px!important;margin:0!important}
body.surv #btn-sair,body.surv #btn-novo{height:44px!important;min-width:82px!important;font-size:22px!important;flex:none!important}
body.surv h1.tit{background-size:contain!important;background-position:center!important;min-width:0!important}
body.surv .topo #btn-sair,body.surv .topo #btn-novo{font-size:17px!important;height:36px!important;min-width:70px!important}
body.surv .topo{padding:6px 0 2px!important;margin-left:-2px!important;margin-right:-2px!important}
body.surv #btn-sair::before{width:24px!important;height:21px!important}body.surv #btn-novo::before{width:22px!important;height:19px!important}
@media (max-width:380px){body.surv h1.tit{height:54px!important}body.surv #btn-sair,body.surv #btn-novo{height:40px!important;min-width:84px!important;font-size:19px!important}}
''').replace('@TSF',O['titulo_sf']['src'])
css=css.replace('@TIT',O['titulo']['src'])
css+='body.surv .cartela .casa{justify-content:flex-start!important;padding-top:3px!important}\nbody.surv .cartela .casa.general{justify-content:center!important}\n'
i=s.index('</style>');s=s[:i]+css+s[i:]
open(P,'w',encoding='utf-8').write(s);print('ok')
