#!/usr/bin/env python3
# Duelo configurável por fase (Modo Noitada) + personagens dos adversários no lugar dos olhos.
p = '/home/claude/x1/base.html'
s = open('/home/claude/x1/base-antes-noitada.html', encoding='utf-8').read()

def r1(a, c, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90])
    s = s.replace(a, c)

# configuração do duelo (padrão = X1 avulso de antes; a noitada passa outra em abrir)
r1('var CATS=X1.CATS,RODADAS=8,LIMITES=[60,55,50,45,40,35,30,25];   // limite da diferença em cada rodada',
   'var CATS=X1.CATS,RODADAS=8,LIMITES=[60,55,50,45,40,35,30,25];   // limite da diferença em cada rodada\n'
   '// CFG: o duelo da vez. No Modo Noitada cada fase de duelo passa o seu (rodadas, limites, adversário, força, relíquias do jogador)\n'
   'var CFG={look:0,nome:"Rival",pensa:1,forca:0,pontosEu:null,aoFim:null,aoSair:null};\n'
   'function nomeR(){return CFG.nome}')

# pontuação: o jogador usa as relíquias da noitada; o adversário ganha a força da fase
r1('function anota(q,ci){var p=X1.pontos(ci,J.dados,J.boca);',
   'function valor(q,ci){                          // pontos de uma casa para quem está jogando\n'
   '  var p=q==="eu"&&CFG.pontosEu?CFG.pontosEu(CATS[ci].id,J.dados,J.boca):X1.pontos(ci,J.dados,J.boca);\n'
   '  if(q==="ele"&&CFG.forca&&p>0)p=Math.round(p*(1+CFG.forca));\n'
   '  return p;\n'
   '}\n'
   'function anota(q,ci){var p=valor(q,ci);')
r1('else if(pode){p=X1.pontos(ci,J.dados,J.boca);', 'else if(pode){p=valor("eu",ci);')
r1('var alpha=0.6*(RODADAS-1-J.rod)/9,rest=2,r,i;', 'var alpha=CFG.pensa*0.6*(RODADAS-1-J.rod)/9,rest=2,r,i;')

# textos: o adversário pelo nome
r1('(meu?"Total":"Total dele")', '(meu?"Total":"Total de "+nomeR())')
r1("""aria-label="Ele, '+J.ele.tot+' pontos. Ver a cartela dele"><span>Ele</span>""",
   """aria-label="'+nomeR()+', '+J.ele.tot+' pontos. Ver a cartela de '+nomeR()+'"><span>'+nomeR()+'</span>""")
r1('if(!meu)t="Vez dele. A bomba está do lado dele.";', 'if(!meu)t="Vez de "+nomeR()+". A bomba está do outro lado.";')
r1('"</b> e estoura nele."', '"</b> e estoura do outro lado."')
r1('"A bomba estourou do lado dele. Você abriu mais de "', '"A bomba estourou do lado de "+nomeR()+". Você abriu mais de "')
r1('"A bomba estourou na sua mão. Ele abriu mais de "', '"A bomba estourou na sua mão. "+nomeR()+" abriu mais de "')
r1('"As 8 rodadas acabaram e você estava na frente."', '"As "+RODADAS+" rodadas acabaram e você estava na frente."')
r1('"As 8 rodadas acabaram e ele estava na frente."', '"As "+RODADAS+" rodadas acabaram e "+nomeR()+" estava na frente."')
r1('"As 8 rodadas acabaram empatadas. A bomba falhou."', '"As "+RODADAS+" rodadas acabaram empatadas. A bomba falhou."')
r1("""× '+J.ele.tot+' ELE</p>""", """× '+J.ele.tot+' '+nomeR().toUpperCase()+'</p>""")

# fim: na noitada o botão devolve o resultado para a fase (empate não salva)
r1("""<button type="button" id="de-novo">DE NOVO</button>';
  $("tela").hidden=false;$("de-novo").onclick=novo;""",
   """<button type="button" id="de-novo">'+(CFG.aoFim?"CONTINUAR":"DE NOVO")+'</button>';
  $("tela").hidden=false;
  $("de-novo").onclick=CFG.aoFim?function(){var cb=CFG.aoFim,res={vence:vence==="eu",bomba:bomba,eu:J.eu.tot,ele:J.ele.tot,rod:Math.min(J.rod+1,RODADAS)};fechar();cb(res)}:novo;""")

# regras do duelo com os números da vez
r1("""<li>O limite começa em <b>60</b> e cai 5 por rodada. O pavio encurta junto.</li><li>São <b>8 rodadas</b>. Se a bomba não estourar, escapa quem estiver na frente.</li>""",
   """<li>O limite começa em <b>'+LIMITES[0]+'</b> e cai a cada rodada, até <b>'+LIMITES[RODADAS-1]+'</b>. O pavio encurta junto.</li>"""
   """<li>São <b>'+RODADAS+' rodadas</b>. Se a bomba não estourar, escapa quem estiver na frente; empate não salva ninguém.</li>"""
   """'+(CFG.forca?'<li>'+nomeR()+' joga com <b>+'+Math.round(CFG.forca*100)+'%</b> nos pontos.</li>':'')+"""
   """(CFG.pontosEu?'<li>As suas relíquias da noitada valem no duelo.</li>':'')+'""")
r1("""<h2 class="bom">MODO X1</h2>""", """<h2 class="bom">'+(CFG.aoFim?"DUELO":"MODO X1")+'</h2>""")

# personagem no lugar do vulto e dos olhos
a = s.index('  // vulto do gato: só um pouco mais claro que o escuro\n'); b = s.index('  // mesa em perspectiva\n')
s = s[:a] + '''  // o adversário da vez, desenhado inteiro (rivalPinta: logo acima de desenhaCena)
  CENA.proxPisca-=dt;if(CENA.proxPisca<=0){CENA.pisca=.16;CENA.proxPisca=2+Math.random()*4}
  if(CENA.pisca>0)CENA.pisca-=dt;
  var dd=J.ele.tot-J.eu.tot,L2=limite(),est={abre:CENA.pisca>0?Math.abs(CENA.pisca-.08)/.08:1,
      humor:J.fim?(J.fim==="ele"?"calmo":"bravo"):(J.vez==="ele"&&dd<-.6*L2)?"tenso":dd<-.4*L2?"bravo":dd>.4*L2?"calmo":"normal",
      ox:Math.round(Math.sin(CENA.ang)*2),morto:CENA.morto==="ele",t:t};
  rivalPinta(CFG.look,est);
''' + s[b:]
r1('  px(38,52,119,1,"#6a2a1c");\n', '  px(38,52,119,1,"#6a2a1c");\n  rivalNaMesa(CFG.look,est);\n')
a = s.index('  // olhos\n  if(CENA.morto!=="ele"){'); b = s.index('  // luminária\n')
s = s[:a] + s[b:]
rv = open('/home/claude/x1/rivais.js', encoding='utf-8').read()
import os
if os.path.exists('/home/claude/x1/rivais_arte.js'): rv += '\n' + open('/home/claude/x1/rivais_arte.js', encoding='utf-8').read()
r1('function desenhaCena(now){', rv + '\nfunction desenhaCena(now){')
r1('aria-label="Mesa de bar escura, com os olhos do adversário e a bomba no meio"',
   'aria-label="Mesa de bar escura, com o adversário do outro lado e a bomba no meio"')
# cabeçalho: no lugar de "X1", o número da fase da noitada (preenchido em abrir)
r1('<h1 class="tit"><span class="placa-m" role="img" aria-label="Matraqueado"></span><b>X1</b></h1>',
   '<h1 class="tit"><span class="placa-m" role="img" aria-label="Matraqueado"></span><b id="tag-fase">X1</b></h1>')
open(p, 'w', encoding='utf-8').write(s)
print('ok')
