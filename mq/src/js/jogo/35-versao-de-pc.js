/* ---------- versão de PC ---------- */
function desenhaLado(){
  var el=$("lado");if(!el||!J)return;
  var txt="A garrafa confere a diferença depois de cada rodada: passou de "+limite()+", estoura em quem está atrás. No fim, vence quem tiver mais pontos.";
  el.innerHTML='<h3>'+nomeR()+'</h3>'+(CFG.podTxt?'<div class="ld-pod">'+CFG.podTxt.split(" · ").map(function(x){return '<i>'+x+'</i>'}).join("")+'</div>':'<small>Sem poderes.</small>')+
    '<div class="ld-casas">Você <b>'+J.eu.tot+'</b> × <em>'+J.ele.tot+'</em></div><div>'+txt+'</div><small>Atalhos: Espaço joga · 1 a 5 guardam os dados.</small>';
}
document.addEventListener("keydown",function(e){
  if(host.hidden||!J||e.ctrlKey||e.metaKey||e.altKey)return;var t=e.target;if(t&&(t.tagName==="INPUT"||t.tagName==="TEXTAREA"))return;
  var tela=$("tela");if(tela&&!tela.hidden){if(e.key===" "||e.key==="Enter"){var b=tela.querySelector("button:not([disabled])");if(b){e.preventDefault();b.click()}}return}
  if(e.key===" "||e.key==="Enter"){var r=$("btn-rolar");if(r&&!r.disabled){e.preventDefault();r.click()}return}
  var n="12345".indexOf(e.key);if(n>=0){var dd=$("dados").children[n];if(dd){e.preventDefault();dd.click()}}
});
})(audio,fxOk);

pintaPano();pintaEnfeites();faixaInicia();
var hot=window.claude&&window.claude.hot;
if(hot&&hot.snapshot)hot.snapshot(function(){if(R)S.run=R;else delete S.run;return S});
if(hot&&hot.ready)hot.ready(start);else start((hot&&hot.data)||{});
})();

(function(raiz){   // clique nos botões: afunda no toque e dá um pulinho ao soltar
  var atual=null;
  function bt(e){var b=e.target&&e.target.closest?e.target.closest("button"):null;return b&&!b.disabled&&!b.classList.contains("dado")?b:null}
  raiz.addEventListener("pointerdown",function(e){var b=bt(e);if(!b)return;atual=b;b.classList.remove("bt-solta");b.classList.add("bt-aperta")},true);
  function solta(){if(!atual)return;var b=atual;atual=null;b.classList.remove("bt-aperta");void b.offsetWidth;b.classList.add("bt-solta");setTimeout(function(){b.classList.remove("bt-solta")},220)}
  raiz.addEventListener("pointerup",solta,true);raiz.addEventListener("pointercancel",solta,true);
  window.addEventListener("blur",solta);
})(document);
