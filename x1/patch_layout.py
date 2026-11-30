#!/usr/bin/env python3
# Tela de jogo: barra do título no topo (acima do banner / cena); caixa de mensagens logo abaixo da cena.
import re
p = '/home/claude/bozo/Matraqueado-antes-x1.html'
s = open(p, encoding='utf-8').read()
topo = re.search(r'  <header class="topo px">\n    <button class="mini-btn px" id="btn-sair".*?</header>\n', s, re.S).group(0)
s = s.replace(topo, '', 1)
ban = '  <canvas class="banner" width="841" height="250" role="img" aria-label="KAT4 House"></canvas>\n'
assert s.count(ban) == 1
s = s.replace(ban, topo + ban, 1)
dica = re.search(r'    <p class="dica px" id="dica" aria-live="polite">.*?</p>\n', s).group(0)
s = s.replace(dica, '', 1)
cn = '  <canvas class="cena-n" id="cena-n" width="195" height="92" aria-hidden="true" hidden></canvas>\n'
assert s.count(cn) == 1
s = s.replace(cn, cn + dica.replace('    <p class="dica px"', '  <p class="dica px fora"'), 1)
s = s.replace('</style>', '''.surv .etiquetas{max-width:312px;gap:8px;height:17px;line-height:17px;margin:3px auto 0}   /* FICA alinhado embaixo de cada dado */
.surv .dados{padding-top:8px}
.surv .bonus{justify-content:center;gap:14px}
@media (max-height:650px){.surv .etiquetas{max-width:262px}}
@media (max-height:720px){.surv .mesa{gap:3px}.surv .casa{min-height:33px;padding-top:1px}.surv .casa.general{min-height:31px}.surv .casa strong{font-size:16px}.surv .casa b{font-size:19px;min-height:16px}.surv .bonus,.surv .chip,.surv .slot{min-height:24px}.surv .acao{height:42px}}
''' + '.dica.fora{margin:0 12px}\n@media (max-height:800px) and (min-height:651px){.cena-n{height:min(calc(min(100vw,430px)*.472),18vh)}}   /* mesma altura da cena do duelo */\n</style>', 1)
open(p, 'w', encoding='utf-8').write(s); print('ok')
