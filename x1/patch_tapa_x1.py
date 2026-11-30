#!/usr/bin/env python3
# Último tapa: quando as rodadas do duelo acabam, a bomba vai para quem terminou atrás e detona.
# (empate: no duelo da noitada empate não salva, a bomba vai para o jogador; no X1 avulso continua o empate.)
# Roda depois de patch_velha_x1.py, sobre base.html.
p = '/home/claude/x1/base.html'
s = open(p, encoding='utf-8').read()
def r1(a, c, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90])
    s = s.replace(a, c)
r1('  if(J.rod>=RODADAS){fim(J.eu.tot===J.ele.tot?"empate":(J.eu.tot>J.ele.tot?"eu":"ele"),false);return}',
   '''  if(J.rod>=RODADAS){
    if(J.eu.tot===J.ele.tot&&!CFG.aoFim){fim("empate",false);return}
    var per=J.eu.tot>J.ele.tot?"ele":"eu";J.ultimo=true;
    await espera(500);
    CENA.alvo+=per==="eu"?Math.PI:2*Math.PI;somTapa();treme("tapa");aviso("ÚLTIMO TAPA!","p");   // a bomba vai para quem ficou atrás
    await espera(1100);explode(per);return;
  }''')
r1('''s=vence==="eu"?(bomba?"A bomba estourou do lado de "+nomeR()+". Você abriu mais de "+limite()+" pontos de diferença.":''',
   '''s=J.ultimo?(vence==="eu"?"Último tapa: as rodadas acabaram com você na frente e a bomba detonou do lado de "+nomeR()+".":"Último tapa: as rodadas acabaram com "+nomeR()+(J.eu.tot===J.ele.tot?" empatado (empate não salva)":" na frente")+" e a bomba detonou na sua mão."):
      vence==="eu"?(bomba?"A bomba estourou do lado de "+nomeR()+". Você abriu mais de "+limite()+" pontos de diferença.":''')
# turbo da caça-níquel continua só para a bomba que estoura pelo limite
r1('res={vence:vence==="eu",bomba:bomba,', 'res={vence:vence==="eu",bomba:bomba&&!J.ultimo,')
r1("<li>São <b>'+RODADAS+' rodadas</b>. Se a bomba não estourar, escapa quem estiver na frente; empate não salva ninguém.</li>",
   "<li>São <b>'+RODADAS+' rodadas</b>. No fim vem o <b>último tapa</b>: a bomba vai para quem terminou atrás e detona'+(CFG.aoFim?' (empate não salva)':'')+'.</li>")
# a luminária saiu da cena: tira o piscar dela (escurecia a mesa a cada ~0,3 s)
r1('var g0=g,pisc=Math.sin(t*23)>.86?0.82:1;', 'var g0=g,pisc=1;')
r1('pisc=Math.sin(t*23)>.86?0.82:1;      // a luminária falha de leve', 'pisc=1;      // sem luminária: luz constante')
open(p, 'w', encoding='utf-8').write(s)
print('ok')
