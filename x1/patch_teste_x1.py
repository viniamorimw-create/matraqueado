#!/usr/bin/env python3
# Ganchos do modo de teste no duelo: dados forçados no próximo lance (window.TESTE_PROX) e vencer/perder na hora (window.X1TESTE).
p = '/home/claude/x1/base.html'
s = open(p, encoding='utf-8').read()
def r1(a, c, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90])
    s = s.replace(a, c)
r1('  for(var k=0;k<5;k++){for(var i=0;i<5;i++)if(!J.guard[i])J.dados[i]=sorteiaEu();desenha(true);await espera(90)}\n  J.boca=todos;',
   '  for(var k=0;k<5;k++){for(var i=0;i<5;i++)if(!J.guard[i])J.dados[i]=sorteiaEu();desenha(true);await espera(90)}\n  if(window.TESTE_PROX){for(i=0;i<5;i++)if(!J.guard[i])J.dados[i]=window.TESTE_PROX[i]||J.dados[i];window.TESTE_PROX=null}   // modo de teste\n  J.boca=todos;')
r1('/* ---------- itens da noitada ---------- */', 'window.X1TESTE={vence:function(){if(!J.fim)explode("ele")},perde:function(){if(!J.fim)explode("eu")}};   // modo de teste\n/* ---------- itens da noitada ---------- */')
open(p, 'w', encoding='utf-8').write(s);print('ok')
