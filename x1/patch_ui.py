#!/usr/bin/env python3
# Arte nova da interface (folhas do ChatGPT recortadas em /home/claude/arte/ui_web.py → ui_arte.json):
# janelas (creme, azul, vinho), botões (creme, azul, ouro, cinza; normal e apertado), mapa da noitada, Balcão do Black Cat,
# ícones das vantagens, ficha, tela de personagens (palco, molduras, cadeado). Roda no arquivo final, depois do patch_mesas.
import json
p = '/home/claude/bozo/Matraqueado.html'
s = open(p, encoding='utf-8').read()
A = json.load(open('/home/claude/x1/ui_arte.json'))
def r1(a, c, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, c)
var = {'jan_creme':'--ui-jan','jan_azul':'--ui-jan-azul','jan_vinho':'--ui-jan-vinho','bt_creme':'--ui-bt','bt_creme2':'--ui-bt2','bt_azul':'--ui-bta','bt_azul2':'--ui-bta2',
       'bt_ouro':'--ui-bto','bt_ouro2':'--ui-bto2','bt_cinza':'--ui-btc','bt_cinza2':'--ui-btc2','ficha':'--ui-ficha','cadeado':'--ui-cad','palco':'--ui-palco',
       'moldura':'--ui-mold','moldura_sel':'--ui-mold-sel','balcao':'--ui-balcao','mp_placa_ouro':'--mp-ouro','mp_placa_x':'--mp-x','mp_seta':'--mp-seta'}
for k in ['mesa1','duelo1','mesa2','duelo2','mesa3','chefe','gato']: var['mp_'+k] = '--mp-'+k
for k in ['meta','pavio','gorj','benc','item','chance']: var['vt_'+k] = '--vt-'+k
for k in ['tomada','escudo','roubo','perdida']: var['ic_'+k] = '--ic-'+k
ROOT = ':root{' + ';'.join('%s:url(%s)' % (v, A[k]) for k, v in var.items()) + '}'
CSS = ROOT + r'''
/* janelas */
#painel .regras.pn{clip-path:none!important;background:none!important;border:0!important;box-shadow:none!important;
  border-image:var(--ui-jan) 26 fill / 18px stretch!important;padding:24px 22px 22px!important}
#painel .regras.pn.t-azul{border-image:var(--ui-jan-azul) 22 fill / 16px stretch!important;color:#f1d9a8}
#painel .regras.pn.t-vinho{border-image:var(--ui-jan-vinho) 22 fill / 16px stretch!important;color:#f6e3bd}
#painel .regras.pn.t-azul h2{color:#e3a33a}#painel .regras.pn.t-vinho h2{color:#ffcf6a}
#painel .regras.pn.t-azul b,#painel .regras.pn.t-vinho b{color:#fff2c8}
/* botões */
#painel .pn button.rolar,#perso .rolar,#balcao .rolar,#sl button.rolar{clip-path:none!important;background:none!important;border:0!important;box-shadow:none!important;outline:0;
  border-image:var(--ui-bt) 14 fill / 10px stretch!important;color:#2a0d10!important;text-shadow:none!important}
#painel .pn button.rolar:active,#perso .rolar:active,#balcao .rolar:active{border-image-source:var(--ui-bt2)!important}
#painel .pn button.opc{clip-path:none!important;background:none!important;border:0!important;box-shadow:none!important;border-image:var(--ui-bta) 14 fill / 10px stretch!important;min-height:52px;font-family:var(--f-display);font-size:24px!important;letter-spacing:2px}
#painel .pn button.opc,#perso .rolar.opc,#balcao .rolar.opc{border-image-source:var(--ui-bta)!important;color:#f1d9a8!important}
#painel .regras.pn h2{font-size:34px!important}
#painel .pn button.opc:active,#perso .rolar.opc:active,#balcao .rolar.opc:active{border-image-source:var(--ui-bta2)!important}
#balcao .rolar[data-upg]{border-image-source:var(--ui-bto)!important;color:#2a1208!important}
#balcao .rolar[data-upg]:active{border-image-source:var(--ui-bto2)!important}
#painel .pn button.rolar[disabled],#perso .rolar[disabled],#balcao .rolar[disabled]{border-image-source:var(--ui-btc)!important;color:#3a3a40!important;opacity:1!important;filter:none!important}
#painel .pn button.rolar{font-size:26px!important;white-space:nowrap;padding:12px 14px 13px!important}
#balcao .bc-item button.rolar{padding:9px 14px 10px!important;font-size:17px!important}
#balcao .bc-nome{font-size:17px!important}
/* mapa da noitada */
.mapa{display:flex;flex-wrap:nowrap;justify-content:center;align-items:center;gap:0;margin:2px 0 6px}
.mapa .mp{flex:none;width:36px;height:36px;background:center/contain no-repeat;position:relative}
.mapa .mp.ag{width:44px;height:44px;filter:drop-shadow(0 0 4px #ffd23e)}
.mapa .mp.ag::after{content:"";position:absolute;inset:-2px;background:var(--mp-ouro) center/contain no-repeat;opacity:.55;mix-blend-mode:screen}
.mapa .mp.ok{filter:grayscale(.8) brightness(.7)}
.mapa .mp.ok::after{content:"";position:absolute;inset:0;background:var(--mp-x) center/contain no-repeat;opacity:.6}
.mapa .mp-seta{flex:none;width:9px;height:9px;background:var(--mp-seta) center/contain no-repeat;opacity:.8}
/* fichas */
.ps-fichas i,.bc-fichas i{width:20px!important;height:20px!important;border-radius:0!important;box-shadow:none!important;background:var(--ui-ficha) center/contain no-repeat!important;vertical-align:-3px!important}
/* Balcão */
.bc-banner{width:100%;aspect-ratio:1948/691;background:var(--ui-balcao) center/cover no-repeat;border:3px solid #4a2a1a;box-shadow:inset 0 0 0 2px #000,0 3px 0 #000;image-rendering:auto}
.bc-item{grid-template-columns:48px 1fr auto!important}
.bc-ic{grid-row:1/4;grid-column:1;width:44px;height:44px;background:center/contain no-repeat}
.bc-item .bc-nome,.bc-item .bc-desc,.bc-item .bc-nv{grid-column:2}
.bc-item button{grid-column:3!important}
/* tela de personagens */
.ps-palco{background:var(--ui-palco) center 70%/cover no-repeat!important}
.ps-palco::after{display:none}
.ps-card{border:0!important;box-shadow:none!important;background-color:#2a160f!important}
.ps-card.sel{box-shadow:none!important}
.ps-fwrap{display:block}
.ps-fwrap::after{content:"";position:absolute;inset:0;pointer-events:none;border:7px solid transparent;border-image:var(--ui-mold) 16 / 7px stretch}
.ps-fwrap:has(.sel)::after{border-image-source:var(--ui-mold-sel);filter:drop-shadow(0 0 4px #e3b341)}
.ps-cad{width:18px!important;height:18px!important;right:5px!important;top:5px!important;background:var(--ui-cad) center/contain no-repeat!important;z-index:3}
'''
i = s.find('</style>'); s = s[:i] + CSS + s[i:]
# painéis com tema: duelo em azul; mesa que começa com maldição em vinho
r1("""  var h='<div class="regras px pn"><h2>'+titulo+'</h2>';""", """  var h='<div class="regras px pn'+(PAINEL_TEMA?' '+PAINEL_TEMA:'')+'"><h2>'+titulo+'</h2>';PAINEL_TEMA="";""")
r1('function abrePainel(titulo,linhas,botoes,grade){', 'var PAINEL_TEMA="";\nfunction abrePainel(titulo,linhas,botoes,grade){')
r1('''  abrePainel(R.fase>=FASES?"Chefe final: "+D.nome''', '''  PAINEL_TEMA="t-azul";
  abrePainel(R.fase>=FASES?"Chefe final: "+D.nome''')
r1('''  abrePainel("Mesa "+et.mesa,l,''', '''  if(m&&iniMesa)PAINEL_TEMA="t-vinho";
  abrePainel("Mesa "+et.mesa,l,''')
r1('''<b style="color:#a81c1f">'+(iniMesa?''', '''<b style="color:'+(iniMesa?'#ffcf6a':'#a81c1f')+'">'+(iniMesa?''')
# Balcão: faixa com o Black Cat e ícones das vantagens
r1('<div class="bc-topo"><h2 class="bc-tit px">', '<div class="bc-banner" role="img" aria-label="Black Cat no balcão"></div><div class="bc-topo"><h2 class="bc-tit px">')
r1("""'"><div class="bc-nome px">'+u.nome""", """'"><i class="bc-ic" style="background-image:var(--vt-'+u.id+')"></i><div class="bc-nome px">'+u.nome""")
open(p, 'w', encoding='utf-8').write(s); print('ok')
