#!/usr/bin/env python3
# Duelo: avisa a arte do adversário quando ele venceu (7º quadro da folha: vitória).
p = '/home/claude/x1/base.html'
s = open(p, encoding='utf-8').read()
a = 'morto:CENA.morto==="ele",t:t};'
assert s.count(a) == 1, s.count(a)
s = s.replace(a, 'morto:CENA.morto==="ele",vence:J.fim==="ele",t:t};')
open(p, 'w', encoding='utf-8').write(s); print('ok')
