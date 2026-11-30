#!/usr/bin/env python3
# Placa da rodada com selo da fase e a rodada do bloco (cartela de 10); trilha da cartela embaixo da barra da Meta.
p = '/home/claude/bozo/Matraqueado-antes-x1.html'
s = open(p, encoding='utf-8').read()
def r1(a, c):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, c)
r1("""    p+='<div class="placa rodada px"><span>Rodada</span><b>'+Math.min((S.rod||0)+1,R.k)+'/'+R.k+'</b></div>';""",
   """    p+='<div class="placa rodada px" aria-label="Fase '+R.fase+', rodada '+Math.min((S.rod||0)+1,10)+' de 10 da cartela"><span class="selo">FASE '+R.fase+'</span><b>'+Math.min((S.rod||0)+1,10)+'/10</b>'+cartMaq()+'</div>';""")
r1("""function trilhoMaq(pf){return '<i class="bat" id="fase-bat" aria-hidden="true">'+blocosMaq(pf)+'</i>'}""",
   """function cartMaq(){var h='',u=S.rod||0;for(var j=0;j<10;j++)h+='<i class="'+(j<u?'u':j<R.k?'a':'f')+'"></i>';return '<i class="cart" aria-hidden="true">'+h+'</i>'}   // cartela do bloco: usadas · desta fase · próximas fases
function trilhoMaq(pf){return '<i class="bat" id="fase-bat" aria-hidden="true">'+blocosMaq(pf)+'</i>'}""")
i = s.index('</style>'); s = s[:i] + """.surv .placa.rodada{position:relative;padding-bottom:12px}
.placa .cart{position:absolute;left:6px;right:6px;bottom:4px;height:5px;display:flex;gap:1px}
.placa .cart i{flex:1;display:block;background:#0a0f1c;border:1px solid #3a4560}
.placa .cart i.u{background:#8a6a3a;border-color:#8a6a3a}.placa .cart i.a{background:#ffd75a;border-color:#ffd75a}.placa .cart i.f{background:#2a3550;border-color:#2a3550}
.surv .placa.rodada .selo{display:inline-block;background:#d9a54a;color:#121a2c;font-size:11px;line-height:13px;padding:0 4px;margin-bottom:1px;opacity:1}
""" + s[i:]
open(p, 'w', encoding='utf-8').write(s); print('ok')
