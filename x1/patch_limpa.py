#!/usr/bin/env python3
# Limpeza (nov/2026): "relíquia" vira "bênção" nos textos da tela, sai o código morto do embalo e do AVANÇAR,
# e o cabeçalho do código passa a descrever o Modo Noitada atual. Roda no arquivo final, depois de patch_pontos.
p = '/home/claude/bozo/Matraqueado.html'
s = open(p, encoding='utf-8').read()
def r1(a, c, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, c)
def corta(ini, fim):                       # remove de ini (inclusive) até fim (exclusive), uma ocorrência
    global s
    assert s.count(ini) == 1, (s.count(ini), ini[:80]); i = s.index(ini); j = s.index(fim, i); s = s[:i] + s[j:]
# --- textos da tela ---
r1('<li>As suas relíquias valem nos duelos.', '<li>As suas bênçãos valem nos duelos.')
r1('nos pontos. As suas relíquias também valem no duelo.");', 'nos pontos. As suas bênçãos também valem no duelo.");')
r1('l.push("As suas relíquias valem no duelo.");', 'l.push("As suas bênçãos valem no duelo.");')
r1('<small>Relíquias ficam acesas quando já estão com você.', '<small>Bênçãos ficam acesas quando já estão com você.')
r1('var tipo=b.t==="rel"?"Relíquia":', 'var tipo=b.t==="rel"?"Bênção":')
# --- código morto: botão AVANÇAR ---
r1('<span id="dica-t"></span><button type="button" id="btn-avancar" hidden>AVANÇAR</button></p>', '<span id="dica-t"></span></p>')
corta('#btn-avancar{', '.surv #dica-t{')
r1(',av=$("btn-avancar");', ';')
r1('  av.hidden=true;   // a cartela atravessa o bloco: não dá para encerrar a fase antes\n', '')
corta('// meta batida: libera o botão AVANÇAR', '\n\n/* ---------- modo de teste')
r1('R.lingua=false;modoLing=false;R.cedo=false;', 'R.lingua=false;modoLing=false;')
# --- código morto: embalo (brasas e placa) ---
corta('function fogoLiga(on){', '// o total conta até o valor novo')
r1('  fogoLiga(false);\n', '', 2)
corta('.placa.mald,.placa.emb{', '.placa.mald{')
s = s.replace('.placa.mald{', '.placa.mald{flex:0 0 auto;padding-left:6px;padding-right:6px;', 1)
corta('.placa.emb{border-color', '@keyframes fogo{')
r1(',.placa.emb.fogo{animation:none}}', '{animation:none}}')
r1('var COMP=0.6,EMB_PTS=2,FASE_MALD=3;', 'var COMP=0.6,FASE_MALD=3;')
r1('/* ---------- maldições, embalo e efeitos de tela ---------- */', '/* ---------- maldições e efeitos de tela ---------- */')
r1('function fogoLiga', 'function fogoLiga', 0)
# --- cabeçalho ---
corta('- Noitada (nov/2026): 15 fases', '- 666: exatamente')
r1('- 666: exatamente', """- MODO NOITADA (nov/2026): 15 fases. Blocos de metas 1-4, 6-9 e 11-13: a mesma cartela atravessa o bloco (RODADAS acumuladas)
  e a meta é o total do bloco no fim da fase; errou = fim da noitada. Duelos com bomba nas fases 5 e 10 (rivais), 14 e 15 (chefes).
  Jogo da velha: linha de 3 casas com o valor máximo vale +10 (também nos duelos).
  Caça-níquel nas fases 2, 4, 7, 9, 12 e 13 e depois de cada duelo vencido: bronze (bateu), prata (+20% na fase), ouro (+40%);
  duelo: vitória = bronze, bomba no rival = prata. Fases sem máquina dão gorjeta (+3/+5/+10). Bênçãos e itens valem nos duelos.
- 666: exatamente""")
corta('- Embalo (survival):', '- Efeitos de tela:')
r1("- Os duelos com bomba (fases 4, 5, 8, 9 e 10) abrem", "- Os duelos com bomba (fases 5, 10, 14 e 15) abrem")
s = s.replace("e o objeto X1 (pontuação e cérebro do adversário) no script anterior. Cada adversário é desenhado em rivalPinta().",
  "e o objeto X1 (pontuação e cérebro do adversário) no script anterior. Cada adversário é desenhado em rivalPinta().\n"
  "- Último tapa: se a bomba não estourar, no fim ela vai para quem terminou atrás (empate: o jogador perde).", 1)
r1("- pintaPano(), pintaGatos(), pintaPata(), pintaFeltro(), pintaCopo(): cenário, mascote e copo desenhados por código.",
   "- pintaPano(), pintaGatos(), pintaFeltro(): cenário e mascote desenhados por código. Dados, copo e patinha vêm da arte em\n"
   "  DADOS_ARTE (folha de faces 6 cores x 6 valores em var(--dados); pintaCopo() e pintaPata() usam essa arte).")
r1("M = efeitos das relíquias lidos", "M = efeitos das bênçãos (no código: relics) lidos")
open(p, 'w', encoding='utf-8').write(s); print('ok')
