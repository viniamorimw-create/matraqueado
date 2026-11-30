# tela inicial: logo como elemento próprio, logo abaixo da luminária; encolhe quando a tela é baixa
import json
p='/home/claude/bozo/Matraqueado.html';s=open(p,encoding='utf-8').read()
J=json.load(open('/home/claude/x1/inicio_arte.json'))
a='<div class="tit">MATRAQUEADO</div></div>\n'
assert s.count(a)==1;s=s.replace(a,a+'    <div id="ini-logo" role="img" aria-label="KAT4 House — Matraqueado"></div>\n')
css='''
#ini-logo{display:none}
#inicio:not(.cfg):not(.so-menu) #ini-logo{display:block;flex:none;width:min(80vw,416px);aspect-ratio:640/434;margin:0 auto 2px;
  max-height:max(150px,calc(100dvh - 430px - min(100vw,520px)*.42));background:url(%s) center top/contain no-repeat;filter:drop-shadow(2px 4px 4px rgba(10,0,0,.6))}
#inicio:not(.cfg):not(.so-menu) .col{justify-content:flex-start!important;padding-top:calc(min(100vw,520px)*.31)!important}
'''%J['logo']
i=s.index('</style>');s=s[:i]+css+s[i:]
open(p,'w',encoding='utf-8').write(s);print('ok logo home')
