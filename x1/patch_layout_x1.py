#!/usr/bin/env python3
# Duelo: barra do título (Sair · MATRAQUEADO · fase) no topo da tela, acima da cena; caixa de mensagens logo abaixo da cena.
import re
p = '/home/claude/x1/base.html'
s = open(p, encoding='utf-8').read()
m = re.search(r'  <canvas id="cena"[^>]*></canvas>\n(  <header class="topo px">.*?</header>\n)', s, re.S)
assert m
cena = m.group(0)[:m.group(0).index('\n') + 1]; topo = m.group(1)
dica = '    <p class="dica px" id="dica" aria-live="polite"></p>\n'
assert s.count(dica) == 1
s = s.replace(dica, '', 1)
s = s.replace(m.group(0), topo + cena + '  <p class="dica px fora" id="dica" aria-live="polite"></p>\n', 1)
s = s.replace('</style>', '.dica.fora{margin:0 12px}\n</style>', 1)   # placas só com o valor
open(p, 'w', encoding='utf-8').write(s); print('ok')
