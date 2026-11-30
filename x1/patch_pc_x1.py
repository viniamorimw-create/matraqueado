#!/usr/bin/env python3
# Versão de PC do duelo (telas largas e deitadas): cena grande à esquerda com um painel do adversário embaixo;
# placas, dados e cartela à direita. Atalhos de teclado: Espaço/Enter = jogar, 1 a 5 = guardar dado.
p = '/home/claude/x1/base.html'
s = open(p, encoding='utf-8').read()
def r1(a, c):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, c)
CSS = '''
#lado{display:none}
@media (min-width:960px) and (min-aspect-ratio:4/3){
  .app{max-width:1180px;height:100%;min-height:0;display:grid;grid-template-columns:minmax(0,1.3fr) minmax(400px,1fr);grid-template-rows:auto auto auto minmax(0,1fr);column-gap:16px;row-gap:6px;padding:8px 16px}
  .app>.topo{grid-column:1/3;grid-row:1}
  .app>#cena{grid-column:1;grid-row:2/4;width:100%!important;height:auto!important;aspect-ratio:390/184;align-self:start}
  .app>.dica{grid-column:2;grid-row:2;margin:0}
  .app>.mesa{grid-column:2;grid-row:3}
  .app>.cartela{grid-column:2;grid-row:4;margin:0;min-height:0}
  #lado{display:flex;flex-direction:column;gap:8px;grid-column:1;grid-row:4;min-height:0;overflow:auto;background:#141b2b;border:3px solid #d49a48;box-shadow:inset 0 0 0 2px #2a1408;padding:12px 14px;color:#f1d9a8;font-size:16px;line-height:1.3}
  #lado h3{margin:0;font-family:var(--f-display);font-weight:400;font-size:28px;color:#e3a33a;letter-spacing:1px}
  #lado .ld-pod{display:flex;flex-wrap:wrap;gap:6px}
  #lado .ld-pod i{font-style:normal;background:#2a1a24;border:2px solid #6b3a42;padding:2px 8px;font-size:15px}
  #lado .ld-casas{font-family:var(--f-display);font-size:24px}
  #lado .ld-casas b{color:#ff8a8a}#lado .ld-casas em{font-style:normal;color:#9bb6ff}
  #lado small{opacity:.75}
}
'''
i = s.index('</style>'); s = s[:i] + CSS + s[i:]
r1('<section class="cartela px" id="cartela" aria-label="Cartela de pontos"></section>', '<section class="cartela px" id="cartela" aria-label="Cartela de pontos"></section>\n  <aside id="lado" aria-label="Sobre o adversário"></aside>')
JS = r'''
/* ---------- versão de PC ---------- */
function desenhaLado(){
  var el=$("lado");if(!el||!J)return;
  var txt="A bomba confere a diferença depois de cada rodada: passou de "+limite()+", estoura em quem está atrás. No fim, vence quem tiver mais pontos.";
  el.innerHTML='<h3>'+nomeR()+'</h3>'+(CFG.podTxt?'<div class="ld-pod">'+CFG.podTxt.split(" · ").map(function(x){return '<i>'+x+'</i>'}).join("")+'</div>':'<small>Sem poderes.</small>')+
    '<div class="ld-casas">Você <b>'+J.eu.tot+'</b> × <em>'+J.ele.tot+'</em></div><div>'+txt+'</div><small>Atalhos: Espaço joga · 1 a 5 guardam os dados.</small>';
}
document.addEventListener("keydown",function(e){
  if(host.hidden||!J||e.ctrlKey||e.metaKey||e.altKey)return;var t=e.target;if(t&&(t.tagName==="INPUT"||t.tagName==="TEXTAREA"))return;
  var tela=$("tela");if(tela&&!tela.hidden){if(e.key===" "||e.key==="Enter"){var b=tela.querySelector("button:not([disabled])");if(b){e.preventDefault();b.click()}}return}
  if(e.key===" "||e.key==="Enter"){var r=$("btn-rolar");if(r&&!r.disabled){e.preventDefault();r.click()}return}
  var n="12345".indexOf(e.key);if(n>=0){var dd=$("dados").children[n];if(dd){e.preventDefault();dd.click()}}
});
'''
i = s.rindex('})();\n</script>'); s = s[:i] + JS + s[i:]
r1('function desenha(rolando){', 'function desenha(rolando){if(typeof desenhaLado==="function")setTimeout(desenhaLado,0);')
open(p, 'w', encoding='utf-8').write(s); print('ok')
