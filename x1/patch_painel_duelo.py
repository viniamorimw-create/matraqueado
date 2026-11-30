# painel do duelo: sem a linha de rodadas/pressão; mapa em cima, título embaixo, tudo bem distribuído
p='/home/claude/bozo/Matraqueado.html';s=open(p,encoding='utf-8').read()
a="""  l.push('<span class="pn-meta"><b>'+D.rod+'</b> rodadas · bomba <b>'+L[0]+'</b>→'+L[L.length-1]+'</span>');\n"""
assert s.count(a)==1;s=s.replace(a,'')
for a,c in [("""  l.push('<span class="pn-meta">Meta: <b>'+R.alvo+'</b> pontos</span>');\n""",""),
          ("""  if(m)l.push(linhaMald(m,R.mald));\n""",""),
          ("""  if(m&&iniMesa)PAINEL_TEMA="t-vinho";\n""",""),
          ("""  if(D.pod)l.push('<span class="pn-pouco">Poderes: '+D.pod+'</span>');\n""",""),
          ("""  if(D.forca>0)l.push(D.nome+' joga com <b>+'+Math.round(D.forca*100)+'%</b> nos pontos.');\n""",""),
          ("""  PAINEL_TEMA="t-azul";\n""","")]:
    assert s.count(a)==1,a[:60];s=s.replace(a,c)
css='''
.pn:has(.mapa){display:flex!important;flex-direction:column;align-items:center}
.pn:has(.mapa)>p:first-of-type{order:-1;margin:6px 0 12px!important}
.pn:has(.mapa)>h2{margin:0 0 4px!important}
.pn:has(.mapa)>.bts{width:100%;margin-top:6px!important}
'''
i=s.index('</style>');s=s[:i]+css+s[i:]
open(p,'w',encoding='utf-8').write(s);print('ok painel duelo')
