#!/usr/bin/env python3
# Cena do duelo e da mesa vazia em 2x (390x184 pixels), desenhada nas mesmas coordenadas de antes (195x92) com escala 2:
# o que já era pixel art de 1x fica igual, e as folhas em 2x (figurantes) ganham o dobro de detalhe.
p = '/home/claude/x1/base.html'
s = open(p, encoding='utf-8').read()
def r1(a, c):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, c)
r1('<canvas id="cena" width="195" height="92"', '<canvas id="cena" width="390" height="184"')
r1('var cv=$("cena"),g=cv.getContext("2d");', 'var cv=$("cena"),g=cv.getContext("2d");g.setTransform(2,0,0,2,0,0);   // cena em 2x: coordenadas continuam 195x92')
r1('var g0=g,pisc=1;g=cvx.getContext("2d");', 'var g0=g,pisc=1;g=cvx.getContext("2d");if(cvx.width>195)g.setTransform(cvx.width/195,0,0,cvx.width/195,0,0);')
r1('g.imageSmoothingEnabled=false;g.drawImage(FUNDO_ARTE,0,-8);', 'g.imageSmoothingEnabled=false;g.drawImage(FUNDO_ARTE,0,-8,195,Math.round(FUNDO_ARTE.height*195/FUNDO_ARTE.width));')   # o salão pode vir em 2x
open(p, 'w', encoding='utf-8').write(s); print('ok')
