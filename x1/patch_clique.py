#!/usr/bin/env python3
# Jogo: animação de clique em todos os botões (clique.py).
from clique import CSS, JS
p = '/home/claude/bozo/Matraqueado-antes-x1.html'
s = open(p, encoding='utf-8').read()
i = s.rfind('</style>'); s = s[:i] + CSS + s[i:]
i = s.rfind('</script>'); s = s[:i] + JS.replace('RAIZ', 'document') + s[i:]
open(p, 'w', encoding='utf-8').write(s); print('ok')
