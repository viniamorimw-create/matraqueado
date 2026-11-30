#!/usr/bin/env python3
# Versão de PC da tela principal (telas largas e deitadas, 960px+): cena à esquerda com um painel da noitada embaixo
# (mapa, personagem, bênçãos); dica, mesa e cartela à direita. Atalhos: Espaço/Enter = jogar, 1 a 5 = guardar dado.
# O celular continua igual. Roda no arquivo final, depois do patch_casa_host.
p = '/home/claude/bozo/Matraqueado.html'
s = open(p, encoding='utf-8').read()
def r1(a, c, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, c)
CSS = '''
#lado-pc{display:none}
@media (min-width:960px) and (min-aspect-ratio:4/3){
  .pagina{max-width:1180px;height:100vh;min-height:0;display:grid;grid-template-columns:minmax(0,1.3fr) minmax(400px,1fr);grid-template-rows:auto auto auto minmax(0,1fr);column-gap:16px;row-gap:6px;padding:8px 16px}
  .pagina>.topo{grid-column:1/3;grid-row:1;margin:0}
  .pagina>.banner,.pagina>.cena-n{grid-column:1;grid-row:2/4;width:100%!important;height:auto!important;min-height:0!important;max-height:none!important;align-self:start}
  .pagina>.cena-n{aspect-ratio:390/184}
  .pagina>.banner{aspect-ratio:841/250;object-fit:cover!important}
  .pagina>.dica{grid-column:2;grid-row:2;margin:0}
  .pagina>.mesa{grid-column:2;grid-row:3}
  .pagina>.cartela{grid-column:2;grid-row:4;margin:0;min-height:0}
  .pagina>.pata{display:none}
  .surv .dados,.surv .etiquetas{max-width:360px}
  #lado-pc{display:flex;flex-direction:column;gap:10px;grid-column:1;grid-row:4;min-height:0;overflow:auto;background:#141b2b;border:3px solid #d49a48;box-shadow:inset 0 0 0 2px #2a1408;padding:12px 14px;color:#f1d9a8;font-size:16px;line-height:1.3}
  #lado-pc.vazio{display:none}
  #lado-pc .lp-topo{display:flex;gap:14px;align-items:flex-end}
  #lado-pc .lp-corpo{flex:none;width:90px;height:150px;background-repeat:no-repeat;image-rendering:pixelated}
  #lado-pc h3{margin:0;font-family:var(--f-display);font-weight:400;font-size:30px;color:#e3a33a;letter-spacing:1px;line-height:1}
  #lado-pc .lp-poder{color:#ffcf6a;margin-top:2px}
  #lado-pc .lp-ben{display:flex;flex-wrap:wrap;gap:5px}
  #lado-pc .lp-ben i{font-style:normal;font-size:14px;padding:2px 7px;border:2px solid;background:#1d1520}
  #lado-pc small{opacity:.75}
}
'''
i = s.find('</style>'); s = s[:i] + CSS + s[i:]
r1('''  <section class="cartela px" aria-label="Cartela de pontos">
    <div id="tabela"></div>
  </section>''', '''  <section class="cartela px" aria-label="Cartela de pontos">
    <div id="tabela"></div>
  </section>
  <aside id="lado-pc" class="vazio" aria-label="Sua noitada"></aside>''')
JS = r'''
// ---------- versão de PC: painel da noitada e atalhos ----------
function pintaLadoPC(){
  var el=$("lado-pc");if(!el)return;
  if(!R||!window.matchMedia("(min-width:960px) and (min-aspect-ratio:4/3)").matches){el.classList.add("vazio");return}
  el.classList.remove("vazio");
  var pp=persoPor(R.perso),ben=R.relics.map(function(id){var b=BONUS.filter(function(x){return x.id===id})[0];return b?'<i style="border-color:'+RAR_COR[b.r]+'">'+b.nome+'</i>':""}).join("");
  el.innerHTML=mapaNoite(R.fase)+'<div class="lp-topo"><div class="lp-corpo" id="lp-corpo"></div><div>'+(pp?'<h3>'+pp.nome+'</h3><div class="lp-poder">'+pp.poder+'</div><div>'+pp.desc+'</div>':'')+'</div></div>'+
    '<div><b>Bênçãos</b></div><div class="lp-ben">'+(ben||'<small>Nenhuma ainda.</small>')+'</div><small>Atalhos: Espaço joga · 1 a 5 guardam os dados.</small>';
  if(pp&&PERSO_ARTE[R.perso]){var c=$("lp-corpo"),w=psFundo(c,PERSO_ARTE[R.perso].c,0,2,150);c.style.width=Math.round(w)+"px"}
}
(function(){var d0=desenha;desenha=function(){var r=d0.apply(this,arguments);try{pintaLadoPC()}catch(e){}return r}})();
window.addEventListener("resize",function(){try{pintaLadoPC()}catch(e){}});
document.addEventListener("keydown",function(e){
  if(e.ctrlKey||e.metaKey||e.altKey)return;var t=e.target;if(t&&(t.tagName==="INPUT"||t.tagName==="TEXTAREA"))return;
  var x1=document.getElementById("x1");if(x1&&!x1.hidden)return;   // o duelo tem os atalhos dele
  var pn=$("painel");if(pn&&!pn.hidden){if(e.key===" "||e.key==="Enter"){var b=pn.querySelector("button[data-k='0']");if(b){e.preventDefault();b.click()}}return}
  if(!$("inicio").hidden||!$("perso").hidden||!$("balcao").hidden)return;
  if(e.key===" "||e.key==="Enter"){var r=$("btn-rolar");if(r&&!r.disabled){e.preventDefault();r.click()}return}
  var n="12345".indexOf(e.key);if(n>=0){var dd=$("dados").children[n];if(dd){e.preventDefault();dd.click()}}
});
'''
r1('// ganchos para os testes automáticos', JS + '// ganchos para os testes automáticos')
open(p, 'w', encoding='utf-8').write(s); print('ok')
