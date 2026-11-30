#!/usr/bin/env python3
# Duelo com BOMBA (decisão do Vinicius, 24/11/2026): cartela inteira (10 rodadas), cada um com a sua cartela,
# botão para ver a do rival; ganha quem pontuar mais no fim ou quem abrir vantagem e estourar a bomba no outro.
# (O casa a casa / linha mortal foi testado em 23/11 e saiu; patch_casa_x1.py ficou fora do build.)
# Aqui: poderes no painel do duelo. Roda no arquivo final, depois do patch_7.
p = '/home/claude/bozo/Matraqueado.html'
s = open(p, encoding='utf-8').read()
def r1(a, c, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, c)
r1('rod:10,l0:70,pensa:0,erro:.75,forca:0}', 'rod:10,l0:70,pensa:0,erro:.75,forca:0,pod:""}')
r1('rod:10,l0:60,pensa:1,erro:.25,forca:0}', 'rod:10,l0:60,pensa:1,erro:.25,forca:0,pod:"Mão leve"}')
r1('rod:10,l0:55,pensa:1,erro:.1,forca:0}', 'rod:10,l0:55,pensa:1,erro:.1,forca:0,pod:"Previsão"}')
r1('rod:10,l0:50,pensa:1,erro:0,forca:0}', 'rod:10,l0:50,pensa:1,erro:0,forca:0,pod:"Previsão · Mão leve · Tranca"}')
r1('pensa:D.pensa,forca:D.forca,erro:D.erro,', 'pensa:D.pensa,forca:D.forca,erro:D.erro,podTxt:D.pod,')
r1('''  l.push('<span class="pn-meta"><b>'+D.rod+'</b> rodadas · bomba <b>'+L[0]+'</b>→'+L[L.length-1]+'</span>');''',
   '''  l.push('<span class="pn-meta"><b>'+D.rod+'</b> rodadas · bomba <b>'+L[0]+'</b>→'+L[L.length-1]+'</span>');
  if(D.pod)l.push('<span class="pn-pouco">Poderes: '+D.pod+'</span>');''')
open(p, 'w', encoding='utf-8').write(s); print('ok')
