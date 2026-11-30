#!/usr/bin/env python3
# Duelo: dados com as faces novas (data-v), copo em resolução dobrada (52x56) copiado do jogo.
from dados_css import CSS
p = '/home/claude/x1/base.html'
s = open(p, encoding='utf-8').read()
def r1(a, c):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, c)
r1("""  var cl="dado"+(fica?" guardado":"")+(rolando?" rola":"")+(cx||"");
  return meu?'<button type="button" class="'+cl+'" data-i="'+i+'" """,
   """  var cl="dado"+(fica?" guardado":"")+(rolando?" rola":"")+(cx||"");
  cl+='" data-v="'+v;
  return meu?'<button type="button" class="'+cl+'" data-i="'+i+'" """)
r1('<canvas id="copo" width="26" height="28" aria-hidden="true">', '<canvas id="copo" width="104" height="112" aria-hidden="true">')
s = s.replace('</style>', CSS + '.copo-btn canvas{scale:1.25}\n</style>', 1)
open(p, 'w', encoding='utf-8').write(s); print('ok')
