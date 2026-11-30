#!/usr/bin/env python3
# Pontuação nova (nov/2026), em todos os modos: Full 15 (20 de boca), Quadrada 25 (30 de boca).
# Roda por último, sobre o arquivo final (pega todas as cópias do cálculo: jogo, cérebro do rival e duelo).
import re
p = '/home/claude/bozo/Matraqueado.html'
s = open(p, encoding='utf-8').read()
def rn(a, c, n=None):
    global s
    k = s.count(a)
    assert k >= 1 and (n is None or k == n), (k, a[:80])
    s = s.replace(a, c)
rn('(c.indexOf(3)>=0&&c.indexOf(2)>=0)?10+b5:0;', '(c.indexOf(3)>=0&&c.indexOf(2)>=0)?15+b5:0;')
rn('max>=4?30+b5:0;', 'max>=4?25+b5:0;')
rn('case "quadra":v=mc>=4?30+b5:0;', 'case "quadra":v=mc>=4?25+b5:0;', 1)
rn('(m?m.full:10)+b5', '(m?m.full:15)+b5', 1)
rn('genB:100,gen:50,full:10,as:1', 'genB:100,gen:50,full:15,as:1', 1)
rn('var BASE=[2,5,8,11,13.5,16.5,8,9,9,4];', 'var BASE=[2,5,8,11,13.5,16.5,12,9,7.5,4];')
# metas: pontos esperados por rodada, reajustados pela simulação com os valores novos
fat = [0.9522,0.9594,0.9679,0.9757,0.9827,0.9893,0.9949,1.0005,1.0036,1.0028]
def esc(arr): return '[' + ','.join(str(round(float(x)*f,1)) for x, f in zip(arr.split(','), fat)) + ']'
m = re.search(r'var E3=\[([^\]]+)\];', s); s = s.replace(m.group(0), 'var E3=' + esc(m.group(1)) + ';', 1)
for L in ('2', '4'):
    m = re.search(L + r':\[([^\]]+)\]', s[s.index('var EL={'):s.index('var EL={') + 400])
    s = s.replace(L + ':[' + m.group(1) + ']', L + ':' + esc(m.group(1)), 1)
# textos
for a, c in [('Full 10 (15 de boca), Seguida 20 (25), Quadrada 30 (35)', 'Full 15 (20 de boca), Seguida 20 (25), Quadrada 25 (30)'),
             ('3 iguais + 2 iguais. 10 pontos, 15 de boca.', '3 iguais + 2 iguais. 15 pontos, 20 de boca.'),
             ('4 iguais. 30 pontos, 35 de boca.', '4 iguais. 25 pontos, 30 de boca.'),
             ('Anote o Full na hora, são 15 garantidos.', 'Anote o Full na hora, são 20 garantidos.'),
             ('3 + 2 iguais · 10 (15 de boca)', '3 + 2 iguais · 15 (20 de boca)'),
             ('4 iguais · 30 (35 de boca)', '4 iguais · 25 (30 de boca)'),
             ('"Full","3 iguais + 2 iguais","10"]', '"Full","3 iguais + 2 iguais","15"]'),
             ('"Quadrada","4 iguais","30"]', '"Quadrada","4 iguais","25"]'),
             ('["Full","10"],["Seguida","—"],["Quadrada","30"]', '["Full","15"],["Seguida","—"],["Quadrada","25"]'),
             ('[["Full","15"],["Seguida","25"],["Quadrada","35"]', '[["Full","20"],["Seguida","25"],["Quadrada","30"]'),
             # partidas clássicas salvas: a Quadrada válida agora é 25/30
             ('if(sc.quadra>0&&sc.quadra!==30&&sc.quadra!==35)sc.quadra=30;', 'if(sc.quadra>0&&sc.quadra!==25&&sc.quadra!==30)sc.quadra=25;')]:
    rn(a, c)
# Na boquinha: só nas jogadas que têm bônus de boca (Full, Seguida, Quadrada e General), não nas casas de número
rn('  if(boca&&m&&m.bocaPct)v=Math.round(v*(1+m.bocaPct));', '  if(boca&&m&&m.bocaPct&&/^(full|seq|quadra|general)$/.test(cat.id))v=Math.round(v*(1+m.bocaPct));', 1)
for n,pc in (('1','25'),('2','40'),('3','60')):
    rn('desc:"Pontuações de boca valem +'+pc+'%."', 'desc:"Full, Seguida, Quadrada e General de boca valem +'+pc+'%."', 1)
open(p, 'w', encoding='utf-8').write(s)
print('ok')
