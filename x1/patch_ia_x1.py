#!/usr/bin/env python3
# Dificuldade dos adversários pela "inteligência" (pedido do Vinicius, 23/11/2026): a pontuação deles soma normal (sem % de bônus).
# CFG.erro = chance de, em cada decisão de guardar dados, jogar como iniciante (guarda a face mais repetida); CFG.pensa = planeja as próximas rodadas.
p = '/home/claude/x1/base.html'
s = open(p, encoding='utf-8').read()
def r1(a, c):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, c)
pass   # CFG.erro entra no integra.py
r1('''    r=X1.decide(mask(J.ele),J.dados,J.boca,rest,alpha);
    if(!r.fica)break;''', '''    r=X1.decide(mask(J.ele),J.dados,J.boca,rest,alpha);
    if(r.fica&&CFG.erro&&Math.random()<CFG.erro)r={fica:guardaIngenuo(J.dados)};   // erro de iniciante
    if(!r.fica)break;''')
r1('async function vezDele(){', '''function guardaIngenuo(d){   // guarda a face mais repetida (ou os 5 e 6 se não tiver par)
  var c={},best=0,bv=0,v;d.forEach(function(x){c[x]=(c[x]||0)+1});
  for(v in c)if(c[v]>bv||(c[v]===bv&&+v>best)){bv=c[v];best=+v}
  return d.map(function(x){return bv>=2?x===best:x>=5});
}
async function vezDele(){''')
open(p, 'w', encoding='utf-8').write(s); print('ok')
