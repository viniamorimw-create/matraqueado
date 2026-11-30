import re
P='/home/claude/bozo/Matraqueado.html'
s=open(P,encoding='utf-8').read()
novo=open('/home/claude/arte/copo/copo.b64').read()
ms=re.findall(r'"copo": "(data:image/[^"]+)"',s)+re.findall(r'\\"copo\\": \\"(data:image/[^"\\]+)\\"',s)
print(len(ms))
for m in set(ms): s=s.replace(m,novo)
# copo centralizado no canvas (não mais apoiado embaixo)
n=s.count('g.drawImage(ARTE_COPO,0,0,96,96,4,16,96,96)');print('draw',n)
s=s.replace('g.drawImage(ARTE_COPO,0,0,96,96,4,16,96,96)','g.drawImage(ARTE_COPO,0,0,96,96,4,8,96,96)')
css='''
body.surv .acao{align-items:center!important}
body.surv #btn-copo{align-self:center!important;justify-self:end;width:64px!important;height:68px;margin:0 -4px 0 0!important;display:flex!important;align-items:center;justify-content:center}
body.surv #btn-copo canvas{width:62px!important;height:67px!important;scale:1!important}
'''
i=s.index('</style>');s=s[:i]+css+s[i:]
open(P,'w',encoding='utf-8').write(s)
