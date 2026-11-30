

/*[inicio]*/ pintaPano();/*[inicio]*/ pintaEnfeites();/*[inicio]*/ faixaInicia();
/*[inicio]*/ var hot=window.claude&&window.claude.hot;
/*[inicio]*/ if(hot&&hot.snapshot)hot.snapshot(function(){if(R)S.run=R;else delete S.run;return S});
/*[inicio]*/ if(hot&&hot.ready)hot.ready(start);else start((hot&&hot.data)||{});
})();

(function(raiz){   // clique nos botões: afunda no toque e dá um pulinho ao soltar
  var atual=null;
  function bt(e){var b=e.target&&e.target.closest?e.target.closest("button"):null;return b&&!b.disabled&&!b.classList.contains("dado")?b:null}
  raiz.addEventListener("pointerdown",function(e){var b=bt(e);if(!b)return;atual=b;b.classList.remove("bt-solta");b.classList.add("bt-aperta")},true);
  function solta(){if(!atual)return;var b=atual;atual=null;b.classList.remove("bt-aperta");void b.offsetWidth;b.classList.add("bt-solta");setTimeout(function(){b.classList.remove("bt-solta")},220)}
  raiz.addEventListener("pointerup",solta,true);raiz.addEventListener("pointercancel",solta,true);
  window.addEventListener("blur",solta);
})(document);
