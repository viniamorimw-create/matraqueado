#!/usr/bin/env python3
# Dado gêmeo: a cópia passa a valer também no Full (pedido do Vinicius, nov/2026). Ex.: 4(verde) 4 5 5 5... ou 4(verde) 5 5 5 2 = Full.
p = '/home/claude/bozo/Matraqueado-antes-x1.html'
s = open(p, encoding='utf-8').read()
def r1(a, c, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:80]); s = s.replace(a, c)
r1('case "full":v=(c.indexOf(3)>0&&c.indexOf(2)>0)?(m?m.full:10)+b5:0;break;',
   'case "full":v=temFull(cc)?(m?m.full:10)+b5:0;break;   // com o dado gêmeo, a cópia conta')
r1('function pontosBase(cat,d,boca){',
   'function temFull(cc){for(var a=1;a<=6;a++)if(cc[a]>=3)for(var b=1;b<=6;b++)if(b!==a&&cc[b]>=2)return true;return false}   // trinca + par (com 5 dados: exatamente 3+2)\nfunction pontosBase(cat,d,boca){')
r1('dado gêmeo: se cai a face dele, ganha uma cópia (casas de número, Quadrada e General)', 'dado gêmeo: se cai a face dele, ganha uma cópia (casas de número, Full, Quadrada e General)')
r1('ganha uma cópia (conta a mais nas casas de número, na Quadrada e no General).', 'ganha uma cópia (conta a mais nas casas de número, no Full, na Quadrada e no General).', 2)
open(p, 'w', encoding='utf-8').write(s); print('ok')
