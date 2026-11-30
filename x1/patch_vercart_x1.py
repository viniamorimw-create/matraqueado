#!/usr/bin/env python3
# Duelo: botão na barra do Total para alternar entre a sua cartela e a do adversário.
p = '/home/claude/x1/base.html'
s = open(p, encoding='utf-8').read()
def r1(a, c):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, c)
r1("""  $("cartela").innerHTML=h+'</div><div class="total"><span>'+(meu?"Total":"Total de "+nomeR())+'</span><b>'+q.tot+'</b></div>';""",
   """  var vc='<button type="button" class="ver-cart" id="btn-vercart">'+(meu?"Ver "+nomeR()+"<i>▶</i>":"<i>◀</i>Minha cartela")+'</button>';
  $("cartela").innerHTML=h+'</div><div class="total"><span>'+"Total"+'</span>'+(J.fim?'':vc)+'<b>'+q.tot+'</b></div>';""")
r1("""$("cartela").addEventListener("click",function(e){var b=e.target.closest("[data-c]");if(b)anotar(+b.getAttribute("data-c"))});""",
   """$("cartela").addEventListener("click",function(e){
  if(e.target.closest("#btn-vercart")){vendo=vendo==="eu"?"ele":"eu";desenhaPlacas();desenhaCartela();return}
  var b=e.target.closest("[data-c]");if(b)anotar(+b.getAttribute("data-c"))});""")
s = s.replace('</style>', """.total{display:grid;grid-template-columns:auto 1fr auto;gap:8px;padding:3px 12px}
.total span{justify-self:start;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0;max-width:100%}
.total b{justify-self:end;grid-column:3}
.ver-cart{grid-column:2;justify-self:center;display:inline-flex;align-items:center;justify-content:center;gap:6px;min-width:118px;height:28px;padding:0 10px;background:var(--marinho);color:var(--creme);border:2px solid var(--ouro);box-shadow:0 3px 0 #3a0d12;font-family:var(--f-corpo);font-size:13px;font-weight:700;letter-spacing:.5px;line-height:1;white-space:nowrap;cursor:pointer}
.ver-cart i{font-style:normal;color:var(--ouro);font-size:11px}
.ver-cart:active{transform:translateY(2px);box-shadow:none}
.cartela.dele .total{background:#1b2740}
</style>""", 1)
open(p, 'w', encoding='utf-8').write(s); print('ok')
