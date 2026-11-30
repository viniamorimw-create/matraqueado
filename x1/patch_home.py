import re
P='/home/claude/bozo/Matraqueado.html'
s=open(P,encoding='utf-8').read()
def r1(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]);s=s.replace(a,b)
def corta(k):
    global s
    a=s.index(k);a=s.rindex('<button',0,a);b=s.index('</button>',a)+9
    t=s[a:b];s=s[:a]+s[b:];return t
cla=corta('id="ini-comecar"')
r1('<div class="ini-dupla">','<div class="ini-dupla">'+cla)
r1('<span class="ini-txt">MODO NOITADA<small>3 mesas e 4 duelos, até o Black Cat</small></span>',
   '<span class="ini-txt"><span class="nt-tit"><i></i>MODO NOITADA<i></i></span><small id="nt-l1">3 mesas e 4 duelos</small><small id="nt-l2">até o Black Cat</small></span>')
r1('<span class="ini-txt">MODO CLÁSSICO<small>10 rodadas, uma cartela</small></span>','<span class="ini-txt">MODO CLÁSSICO</span>')
# perfil na home: nome · fichas / recorde
a=s.index('function pintaPerfilInicio(){');b=s.index('function abrirInicio(',a)
s=s[:a]+'''function pintaPerfilInicio(){var d=lerSave(),l1=document.getElementById("nt-l1"),l2=document.getElementById("nt-l2");if(!l1)return;
  if(!d.st.noitadas){l1.textContent="3 mesas e 4 duelos";l2.textContent="até o Black Cat";return}
  var rc=recorde();l1.textContent=(d.nome||"Jogador")+" • "+d.fichas+" Fichas";
  l2.textContent=""}
'''+s[b:]
mv=re.search(r'#ini-survival\{border-image-source:(url\([^)]*\))',s).group(1)
import json
A=json.load(open('/home/claude/x1/home_arte.json'))
def bt(i,k):
    x=A[k];return ('#%s{background:url(%s) center/100%% 100%% no-repeat!important;border:0!important;border-image:none!important;box-shadow:none!important;'
      'aspect-ratio:%d/%d;height:auto!important;min-height:0!important;padding:0!important;filter:drop-shadow(0 3px 0 rgba(0,0,0,.45))}\n'
      '#%s>*{visibility:hidden}#%s::before,#%s::after{display:none!important}\n')%(i,x['src'],x['w'],x['h'],i,i,i)
css='''
/* home igual à arte de referência: botões são a própria arte */
.ini-dupla{display:grid!important;grid-template-columns:1fr 1fr;gap:var(--gapb,16px) 10px!important}
.inicio.cfg .ini-dupla{display:none!important}
.ini-dupla #ini-comecar{grid-column:1/-1;width:96%;justify-self:center}
#ini-cont[hidden]{display:none!important}
#ini-survival,#ini-cont,#ini-comecar,#ini-tuto,#ini-cfg{position:relative;width:100%}
#ini-survival:active,#ini-cont:active,#ini-comecar:active,#ini-tuto:active,#ini-cfg:active{transform:translateY(2px);filter:brightness(.92)}
#ini-survival>.ini-txt{visibility:visible!important;position:absolute;left:44%;right:6%;top:51%;bottom:12%;display:flex!important;flex-direction:column;
  justify-content:center;align-items:center;gap:2px!important;margin:0!important;padding:0!important;border:0!important}
#ini-survival .nt-tit{display:none!important}
#ini-survival .ini-txt small{font-family:"Trebuchet MS","Segoe UI",Roboto,Arial,sans-serif!important;font-weight:400!important;font-size:clamp(11px,3.6vw,15px)!important;
  line-height:1.25!important;color:#f6dfb3!important;white-space:nowrap;text-shadow:1px 1px 0 rgba(0,0,0,.5);letter-spacing:.2px}
'''+bt('ini-survival','noit')+bt('ini-cont','cont')+bt('ini-comecar','cla')+bt('ini-tuto','tut')+bt('ini-cfg','cfg')+'''
#inicio:not(.cfg):not(.so-menu) .col{--gapb:clamp(14px,2.8vh,24px);gap:var(--gapb)!important;min-height:100dvh;box-sizing:border-box;justify-content:center;
  padding:calc(min(100vw,520px)*.84) 0 calc(min(100vw,520px)*.28)!important}
#inicio #ini-survival,#inicio #ini-cont,#inicio #ini-comecar,#inicio #ini-tuto,#inicio #ini-cfg{min-height:0!important;height:auto!important}
@media (min-width:960px){#ini-survival .ini-txt small{font-size:15px!important}}
'''+mv+'''!important;min-height:66px!important;height:66px;justify-content:center!important;gap:12px!important;padding:2px 12px!important}
#ini-cont[hidden]{display:none!important}
#ini-cont .ini-ico{width:46px!important;height:30px!important;margin:0!important;padding:0!important;border:0!important}
#ini-cont .ini-txt{flex:0 1 auto!important;flex-direction:row!important;font-family:var(--f-display)!important;font-size:24px!important;white-space:nowrap;color:#ffd27a!important;text-shadow:2px 2px 0 #3a0a0a;text-transform:uppercase}
#ini-cont .ini-txt small,#ini-cont .ini-seta{display:none!important}
#ini-comecar,#ini-tuto,#ini-cfg{min-height:58px!important;height:58px;padding:2px 8px!important;justify-content:center!important;gap:10px!important}
#ini-comecar .ini-ico{width:44px!important;height:28px!important;margin:0!important;padding:0!important;border:0!important}
#ini-comecar .ini-txt{flex:0 1 auto!important;font-family:var(--f-display)!important;font-size:24px!important;color:#1a0a0e!important}
#ini-tuto,#ini-cfg{gap:7px!important;padding:2px 4px!important}
#ini-tuto span,#ini-cfg span{font-family:var(--f-display)!important;font-size:15px!important;text-transform:uppercase;color:#fff2d6!important;white-space:nowrap;overflow:visible!important;letter-spacing:.5px}
#ini-tuto .ini-ico{width:32px!important;height:24px!important}
#ini-cfg .ini-ico{width:24px!important;height:24px!important}
@media (max-width:370px){#ini-survival .nt-tit{font-size:20px}#ini-survival .ini-ico{width:70px!important;height:44px!important}#ini-tuto span,#ini-cfg span{font-size:14px!important}#ini-cont .ini-txt{font-size:20px!important}}
'''
i=s.index('</style>');s=s[:i]+css+s[i:]
open(P,'w',encoding='utf-8').write(s);print('ok')
