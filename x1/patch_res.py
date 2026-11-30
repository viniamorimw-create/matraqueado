#!/usr/bin/env python3
# Cena da noitada (mesa vazia) em 2x, como a do duelo (patch_res_x1.py).
p = '/home/claude/bozo/Matraqueado-antes-x1.html'
s = open(p, encoding='utf-8').read()
a = 'id="cena-n" width="195" height="92"'
assert s.count(a) == 1
s = s.replace(a, 'id="cena-n" width="390" height="184"')
open(p, 'w', encoding='utf-8').write(s); print('ok')
