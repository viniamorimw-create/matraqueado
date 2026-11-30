#!/usr/bin/env python3
# Tela inicial nova (arte do ChatGPT recortada em /home/claude/arte/inicio.py): logo e bar no topo, mesa na base,
# parede de tijolo no meio e botões com moldura em pixel art e ícones. Só a tela inicial muda; Configurações e o menu continuam como estão.
import json
p = '/home/claude/bozo/Matraqueado-antes-x1.html'
s = open(p, encoding='utf-8').read()
A = json.load(open('/home/claude/x1/inicio_arte.json'))
def r1(a, c):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, c)
r1('<button class="rolar px modo" id="ini-comecar" type="button">MODO CLÁSSICO<small>10 rodadas, uma cartela</small></button>',
   '<button class="rolar px modo" id="ini-comecar" type="button"><i class="ini-ico" aria-hidden="true"></i><span class="ini-txt">MODO CLÁSSICO<small>10 rodadas, uma cartela</small></span></button>')
r1('<button class="rolar px modo sv" id="ini-survival" type="button">MODO NOITADA<small>15 fases: blocos de metas, duelos e chefes</small></button>',
   '<button class="rolar px modo sv" id="ini-survival" type="button"><i class="ini-ico" aria-hidden="true"></i><span class="ini-txt">MODO NOITADA<small>15 fases: metas, duelos e chefes</small></span></button>')
r1('<button class="opc px cont" id="ini-cont" type="button" hidden><span>Continuar partida</span><small id="ini-cont-d"></small></button>',
   '<button class="opc px cont" id="ini-cont" type="button" hidden><i class="ini-ico" aria-hidden="true"></i><span class="ini-txt"><span>Continuar partida</span><small id="ini-cont-d"></small></span><i class="ini-seta" aria-hidden="true"></i></button>')
r1('<button class="opc px" id="ini-tuto" type="button"><span>Tutorial</span></button>', '<button class="opc px" id="ini-tuto" type="button"><i class="ini-ico" aria-hidden="true"></i><span>Tutorial</span></button>')
r1('<button class="opc px" id="ini-cfg" type="button"><span>Configurações</span></button>', '<button class="opc px" id="ini-cfg" type="button"><i class="ini-ico" aria-hidden="true"></i><span>Configurações</span></button>')
B = lambda k: 'url(%s)' % A[k]
css = '''
/* ---------- tela inicial nova (arte do ChatGPT) ---------- */
#inicio:not(.cfg):not(.so-menu){background:B_TOPO center top/min(100%,520px) auto no-repeat,B_BASE center bottom/min(100%,520px) auto no-repeat,
  radial-gradient(ellipse at 50% 35%,rgba(0,0,0,0) 35%,rgba(0,0,0,.6) 100%),B_TIJ center calc(min(100vw,520px) * -0.0195)/min(100vw,520px) auto repeat!important;background-color:#0e040a!important;padding:0 14px}
#inicio:not(.cfg):not(.so-menu) .col{margin:0 auto;padding:calc(min(100vw,520px)*.535) 0 calc(min(100vw,520px)*.2);gap:12px;max-width:390px}
#inicio:not(.cfg):not(.so-menu) .capa,#inicio:not(.cfg):not(.so-menu) .sep{display:none!important}
#ini-comecar,#ini-survival,#ini-cont,#ini-tuto,#ini-cfg{position:relative;display:flex!important;align-items:center;gap:0;margin:0;min-height:0;
  border-width:12px!important;border-style:solid!important;border-color:transparent!important;border-image:B_MC 16 fill / 12px stretch!important;background:none!important;box-shadow:none!important;
  image-rendering:pixelated;text-align:left;text-shadow:none;letter-spacing:1px;filter:drop-shadow(0 3px 0 rgba(0,0,0,.55))}
#ini-survival{border-image-source:B_MV!important}
#ini-cont{border-image-source:B_MR!important}
#ini-tuto,#ini-cfg{border-image-source:B_ME!important;justify-content:center;gap:6px;padding:2px 4px;min-width:0;flex:1 1 0!important}
#ini-cont{flex-direction:row!important;justify-content:flex-start!important;padding:2px 4px!important}
#ini-comecar:active,#ini-survival:active,#ini-cont:active,#ini-tuto:active,#ini-cfg:active{transform:translateY(2px);filter:none}
#inicio .ini-ico{flex:none;display:block;background:center/contain no-repeat;image-rendering:auto}
#ini-comecar .ini-ico,#ini-survival .ini-ico,#ini-cont .ini-ico{width:74px;height:46px;margin:2px 12px 2px 4px;padding-right:12px;box-sizing:content-box;border-right:2px solid rgba(80,30,20,.55);background-origin:content-box;background-clip:content-box}
#ini-survival .ini-ico{border-right-color:rgba(255,200,120,.45)}
#ini-cont .ini-ico{border-right-color:rgba(227,179,65,.4)}
#ini-comecar .ini-ico{background-image:B_ID}
#ini-survival .ini-ico{background-image:B_IC;height:50px}
#ini-cont .ini-ico{background-image:B_IH}
#ini-tuto .ini-ico{width:34px;height:26px;background-image:B_IL}
#ini-cfg .ini-ico{width:26px;height:26px;background-image:B_IG}
#inicio .ini-txt{display:flex;flex-direction:column;gap:3px;min-width:0;flex:1;font-family:var(--f-display);font-size:30px;line-height:1}
#inicio .ini-txt small{display:block;margin:0;font-family:var(--f-corpo);font-size:13px;font-weight:700;letter-spacing:0;line-height:1.2}
#ini-comecar .ini-txt{color:#1a0a0e}#ini-comecar .ini-txt small{color:#5e1a14}
#ini-survival .ini-txt{color:#fff2d6}#ini-survival .ini-txt small{color:#ffd79a}
#ini-cont .ini-txt{font-size:24px;color:#fff2d6}#ini-cont .ini-txt>span{font:inherit}#ini-cont .ini-txt small{color:#ff7b7b}
#ini-cont .ini-seta{flex:none;width:16px;height:22px;margin:0 4px 0 8px;background:B_IS center/contain no-repeat}
#ini-tuto span,#ini-cfg span{font-size:15px;color:#fff2d6;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0}
#ini-comecar::after,#ini-survival::after{display:none!important}
@media (max-width:370px){#inicio .ini-txt{font-size:26px}#ini-comecar .ini-ico,#ini-survival .ini-ico,#ini-cont .ini-ico{width:60px;margin-right:10px;padding-right:10px}#ini-tuto span,#ini-cfg span{font-size:15px}}
'''
for k, v in {'B_TOPO':'topo','B_BASE':'base','B_TIJ':'tijolo','B_MC':'m_creme','B_MV':'m_verm','B_MR':'m_escvm','B_ME':'m_escuro',
             'B_ID':'i_dados','B_IC':'i_cartas','B_IH':'i_chope','B_IL':'i_livro','B_IG':'i_engr','B_IS':'i_seta'}.items():
    css = css.replace(k, B(v))
i = s.rfind('</style>'); s = s[:i] + css + s[i:]
open(p, 'w', encoding='utf-8').write(s); print('ok')
