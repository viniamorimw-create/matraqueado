#!/usr/bin/env python3
# Duelo: a mesma animação de clique, dentro da tela do duelo.
from clique import CSS, JS
p = '/home/claude/x1/base.html'
s = open(p, encoding='utf-8').read()
s = s.replace('</style>', CSS + '</style>', 1)
a = '$("cartela").addEventListener("click",function(e){'
assert s.count(a) == 1
s = s.replace(a, JS.replace('RAIZ', '$("cartela").getRootNode()') + a)
open(p, 'w', encoding='utf-8').write(s); print('ok')
