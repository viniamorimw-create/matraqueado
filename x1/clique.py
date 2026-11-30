# Animação de clique comum (jogo e duelo): afunda ao apertar e dá um pulinho ao soltar. Dados ficam de fora (já se mexem ao guardar).
CSS = """
/* ---------- clique nos botões ---------- */
button.bt-aperta:not(.dado):not(:disabled){transform:translateY(2px) scale(.96)!important;filter:brightness(.9)!important;transition:transform .05s,filter .05s}
button.bt-solta:not(.dado){animation:bt-pop .2s ease-out!important}
@keyframes bt-pop{0%{transform:translateY(2px) scale(.96)}55%{transform:translateY(-1px) scale(1.04)}100%{transform:none}}
@media (prefers-reduced-motion:reduce){button.bt-aperta,button.bt-solta{animation:none!important;transform:none!important}}
"""
JS = r"""
(function(raiz){   // clique nos botões: afunda no toque e dá um pulinho ao soltar
  var atual=null;
  function bt(e){var b=e.target&&e.target.closest?e.target.closest("button"):null;return b&&!b.disabled&&!b.classList.contains("dado")?b:null}
  raiz.addEventListener("pointerdown",function(e){var b=bt(e);if(!b)return;atual=b;b.classList.remove("bt-solta");b.classList.add("bt-aperta")},true);
  function solta(){if(!atual)return;var b=atual;atual=null;b.classList.remove("bt-aperta");void b.offsetWidth;b.classList.add("bt-solta");setTimeout(function(){b.classList.remove("bt-solta")},220)}
  raiz.addEventListener("pointerup",solta,true);raiz.addEventListener("pointercancel",solta,true);
  window.addEventListener("blur",solta);
})(RAIZ);
"""
