/* ---------- eventos ---------- */
$("btn-rolar").addEventListener("click",rolar);
$("dados").addEventListener("click",function(e){var b=e.target.closest("[data-i]");if(!b||J.vez!=="eu"||ocupado)return;var i=+b.getAttribute("data-i");if(J.modo>=0){escolheDado(i);return}if(J.lances>=maxL())return;J.guard[i]=!J.guard[i];somTique();desenhaDados()});
$("cena").addEventListener("click",function(){introPula()});

(function(raiz){   // clique nos botões: afunda no toque e dá um pulinho ao soltar
  var atual=null;
  function bt(e){var b=e.target&&e.target.closest?e.target.closest("button"):null;return b&&!b.disabled&&!b.classList.contains("dado")?b:null}
  raiz.addEventListener("pointerdown",function(e){var b=bt(e);if(!b)return;atual=b;b.classList.remove("bt-solta");b.classList.add("bt-aperta")},true);
  function solta(){if(!atual)return;var b=atual;atual=null;b.classList.remove("bt-aperta");void b.offsetWidth;b.classList.add("bt-solta");setTimeout(function(){b.classList.remove("bt-solta")},220)}
  raiz.addEventListener("pointerup",solta,true);raiz.addEventListener("pointercancel",solta,true);
  window.addEventListener("blur",solta);
})($("cartela").getRootNode());
$("cartela").addEventListener("click",function(e){
  if(e.target.closest("#btn-vercart")){vendo=vendo==="eu"?"ele":"eu";desenhaPlacas();desenhaCartela();return}
  var b=e.target.closest("[data-c]");if(b)anotar(+b.getAttribute("data-c"))});
$("placas").addEventListener("click",function(e){var b=e.target.closest("[data-v]");if(!b||J.vez!=="eu")return;vendo=b.getAttribute("data-v");desenhaPlacas();desenhaCartela()});
$("btn-copo").addEventListener("click",rolar);
$("btn-regras").addEventListener("click",regras);
$("btn-sair").addEventListener("click",function(){var cb=CFG.aoSair;fechar();if(cb)cb()});
// abrir(cfg): cfg = {tag (texto ao lado da placa), rodadas, limites, look, nome, pensa, forca, pontosEu(id,dados,boca), aoFim(res), aoSair()}; sem cfg = duelo avulso padrão
function abrir(cfg){
  cfg=cfg||{};CFG={look:cfg.look||0,nome:cfg.nome||"Rival",pensa:cfg.pensa==null?1:cfg.pensa,forca:cfg.forca||0,erro:cfg.erro||0,podTxt:cfg.podTxt||"",pontosEu:cfg.pontosEu||null,aoFim:cfg.aoFim||null,aoSair:cfg.aoSair||null,ext:cfg.ext||null};
  RODADAS=cfg.rodadas||8;LIMITES=cfg.limites||[60,55,50,45,40,35,30,25];
  $("tag-fase").textContent=cfg.tag||"X1";
  host.hidden=false;X1.prepara();tema();novo();if(!rodando){rodando=true;CENA.ult=0;requestAnimationFrame(desenhaCena)}}
function fechar(){ficha++;rodando=false;host.hidden=true}
return {abrir:abrir,fechar:fechar,pintaVazia:pintaVazia};

