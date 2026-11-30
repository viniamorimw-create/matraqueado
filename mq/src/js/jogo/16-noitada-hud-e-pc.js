

// ---------- versão de PC: painel da noitada e atalhos ----------
function pintaLadoPC(){
  var el=$("lado-pc");if(!el)return;
  if(!window.matchMedia("(min-width:960px) and (min-aspect-ratio:4/3)").matches||(!R&&!S)){el.classList.add("vazio");return}
  if(!R){el.classList.remove("vazio");   // clássico: placar e atalhos no painel do lado
    var lin="";for(var i=0;i<S.jogadores;i++)lin+='<div class="lp-jog'+(i===S.vez&&!S.fim?' vez':'')+'"><span>'+esc(nomeJog(i))+'</span><b>'+total(S.scores[i])+'</b></div>';
    el.innerHTML='<h3>Modo Clássico</h3><div>10 rodadas, uma cartela. Faça o máximo de pontos.</div><div class="lp-placar">'+lin+'</div><small>Atalhos: Espaço joga · 1 a 5 guardam os dados.</small>';return}
  el.classList.remove("vazio");
  var pp=persoPor(R.perso),ben=R.relics.map(function(id){var b=BONUS.filter(function(x){return x.id===id})[0];return b?'<i style="border-color:'+RAR_COR[b.r]+'">'+b.nome+'</i>':""}).join("");
  el.innerHTML=mapaNoite(R.fase)+'<div class="lp-topo"><div class="lp-corpo" id="lp-corpo"></div><div>'+(pp?'<h3>'+pp.nome+'</h3><div class="lp-poder">'+pp.poder+'</div><div>'+pp.desc+'</div>':'')+'</div></div>'+
    '<div><b>Bênçãos</b></div><div class="lp-ben">'+(ben||'<small>Nenhuma ainda.</small>')+'</div><small>Atalhos: Espaço joga · 1 a 5 guardam os dados.</small>';
  if(pp&&PERSO_ARTE[R.perso]){var c=$("lp-corpo"),w=psFundo(c,PERSO_ARTE[R.perso].c,0,2,150);c.style.width=Math.round(w)+"px"}
}
// ---------- quadro fixo: pontos acumulados da noitada (mesas + duelos + chefes), nunca zera na run ----------
// fica DENTRO da página (ao lado da cena), então qualquer janela por cima o cobre naturalmente
var HUD_CSS=".pt-noite{position:absolute;z-index:3;pointer-events:none;display:flex;flex-direction:column;align-items:center;justify-content:center;border-style:solid;border-width:8px;border-image:url(assets/ui/quadro_noite.png?985e2b53) 14 fill/8px stretch;padding:0 4px 1px;min-width:104px;line-height:1;font-family:\"PixB\",\"JerseyG\",sans-serif}.pt-noite[hidden]{display:none!important}.pt-noite .ptn-l{font-size:12px;letter-spacing:1px;color:#f0b937;white-space:nowrap}.pt-noite .ptn-row{display:flex;align-items:center;gap:6px}.pt-noite .ptn-row i{width:15px;height:18px;background:center/contain no-repeat}.pt-noite .ptn-row i.e{background-image:url(assets/ui/cartela_icone.png?4b2ec72e)}.pt-noite .ptn-row i.d{background-image:url(assets/ui/cartela_icone_2.png?c36c0a85)}.pt-noite b{font-weight:400;font-size:26px;color:#fff2d6;text-shadow:2px 2px 0 #000;min-width:1ch;text-align:center}.pt-noite em{position:absolute;right:2px;top:-8px;font-style:normal;font-size:24px;color:#ffd75a;text-shadow:2px 2px 0 #000;opacity:0}.pt-noite em.on{animation:ptnMais 1.4s ease-out}.pt-noite.pulsa{animation:ptnPulsa .5s ease-out}@keyframes ptnMais{0%{opacity:0;transform:translateY(6px)}15%{opacity:1}100%{opacity:0;transform:translateY(-26px)}}@keyframes ptnPulsa{0%{transform:scale(1)}40%{transform:scale(1.1)}100%{transform:scale(1)}}.pt-bonus{position:absolute;z-index:3;cursor:pointer;display:flex;flex-direction:column;align-items:center;justify-content:center;border-style:solid;border-width:6px;border-image:url(assets/ui/quadro_noite.png?985e2b53) 14 fill/6px stretch;padding:0 3px 1px;min-width:46px;line-height:1;font-family:\"PixB\",\"JerseyG\",sans-serif;background:none;color:inherit}.pt-bonus[hidden]{display:none!important}.pt-bonus span{font-size:15px;letter-spacing:1px;color:#f0b937;padding:3px 2px}.pt-bonus b{font-weight:400;font-size:18px;color:#fff2d6;text-shadow:1px 1px 0 #000}.pt-bonus:active{transform:translateY(1px);filter:brightness(1.2)}@media (min-width:960px) and (min-aspect-ratio:4/3){.pt-bonus{min-width:70px;border-width:8px}.pt-bonus span{font-size:20px}.pt-bonus b{font-size:26px}}.pt-mald{position:absolute;z-index:4;cursor:pointer;font-family:\"PixB\",\"JerseyG\",sans-serif;line-height:1;background:linear-gradient(#4a0a0a,#1e0303);border:2px solid #ff3a2a;box-shadow:0 0 0 1px #000,0 0 10px rgba(255,58,42,.8);padding:3px 8px 4px;text-align:center;color:inherit;animation:maldPulsa 1.6s ease-in-out infinite}.pt-mald[hidden]{display:none!important}.pt-mald span{display:block;font-size:10px;letter-spacing:2px;color:#ffb4a4}.pt-mald b{display:block;font-weight:400;font-size:17px;color:#fff;text-shadow:0 0 5px #ff3a2a}body.maldita::after{content:\"\";position:fixed;inset:0;pointer-events:none;z-index:40;box-shadow:inset 0 0 0 3px rgba(255,58,42,.85),inset 0 0 40px 8px rgba(255,58,42,.3);animation:maldBorda 1.6s ease-in-out infinite}@keyframes maldPulsa{50%{box-shadow:0 0 0 1px #000,0 0 18px 4px rgba(255,58,42,1);filter:brightness(1.25)}}@keyframes maldBorda{0%,100%{opacity:.55}50%{opacity:1}}@media (min-width:960px) and (min-aspect-ratio:4/3){.pt-mald span{font-size:13px}.pt-mald b{font-size:24px}}@media (min-width:960px) and (min-aspect-ratio:4/3){.pt-noite{min-width:150px;border-width:11px}.pt-noite .ptn-l{font-size:16px}.pt-noite b{font-size:38px}.pt-noite .ptn-row i{width:22px;height:26px}}";
function hudCria(raiz,cena){
  var pai=cena.parentNode,el=pai.querySelector(":scope>.pt-noite");if(el)return el;
  if(!raiz.querySelector("style[data-ptn]")){var st=document.createElement("style");st.setAttribute("data-ptn","1");st.textContent=HUD_CSS;(raiz===document?document.head:raiz).appendChild(st)}
  if(getComputedStyle(pai).position==="static")pai.style.position="relative";
  el=document.createElement("div");el.className="pt-noite";el.hidden=true;el.setAttribute("aria-label","Pontos da noite");
  el.innerHTML='<span class="ptn-l">PONTOS DA NOITE</span><div class="ptn-row"><i class="e"></i><b>0</b><i class="d"></i></div><em></em>';
  pai.appendChild(el);HUDN.els.push(el);
  if(raiz===document){var bo=document.createElement("button");bo.type="button";bo.className="pt-bonus";bo.hidden=true;bo.setAttribute("aria-label","Bônus");
    bo.innerHTML='<span>BÔNUS</span>';bo.addEventListener("click",function(){var bb=$("btn-bonus");if(bb)bb.click()});pai.appendChild(bo);HUDN.bonus=bo;
    var ml=document.createElement("button");ml.type="button";ml.className="pt-mald";ml.hidden=true;ml.innerHTML='<span>MALDIÇÃO</span><b></b>';
    ml.addEventListener("click",function(){var m=R&&R.mald&&MALD[R.mald];if(m)abrePainel(m.nome,[(typeof linhaMald==="function"?linhaMald(m,R.mald):m.desc)],[{txt:"FECHAR"}])});pai.appendChild(ml)}
  return el}
function hudPoe(el,cena){
  var bo0=el.parentNode.querySelector(":scope>.pt-bonus");
  var ml0=el.parentNode.querySelector(":scope>.pt-mald");
  if(!R||cena.offsetParent===null||cena.hidden){el.hidden=true;if(bo0)bo0.hidden=true;if(ml0)ml0.hidden=true;return}
  var cr=cena.getBoundingClientRect();if(cr.height<20){el.hidden=true;return}
  var pr=el.parentNode.getBoundingClientRect(),w=Math.min(cr.width,cr.height*2.075),dir=cr.left+(cr.width+w)/2;
  el.hidden=!R.semfim;   // pontos da noite: só na Noitada sem fim
  el.style.top=Math.round(cr.bottom-pr.top-el.offsetHeight-6)+"px";el.style.left=Math.round(dir-pr.left-el.offsetWidth-6)+"px";
  var ml=el.parentNode.querySelector(":scope>.pt-mald"),mm=R&&!R.duelo&&R.mald&&MALD[R.mald];
  if(ml){ml.hidden=!mm;if(mm){ml.querySelector("b").textContent=mm.curto;var e2=cr.left+(cr.width-w)/2;ml.style.top=Math.round(cr.top-pr.top+6)+"px";ml.style.left=Math.round(e2-pr.left+6)+"px"}}
  var bo=el.parentNode.querySelector(":scope>.pt-bonus");
  if(bo){bo.hidden=false;var esq=cr.left+(cr.width-w)/2;
    bo.style.top=Math.round(cr.bottom-pr.top-bo.offsetHeight-6)+"px";bo.style.left=Math.round(esq-pr.left+6)+"px"}}
function hudNoite(){
  var lista=[],c=$("cena-n");if(c)lista.push([document,c]);
  var x1=document.getElementById("x1");if(x1&&x1.shadowRoot){var c2=x1.shadowRoot.getElementById("cena");if(c2)lista.push([x1.shadowRoot,c2])}
  lista.forEach(function(p){var el=hudCria(p[0],p[1]);hudPoe(el,p[1])});
  var noMesa=R&&!R.duelo&&R.mald&&$("inicio").hidden&&c&&c.offsetParent!==null;document.body.classList.toggle("maldita",!!noMesa);
  sfHud();
  if(!R)return;
  var v=pontosNoite(),pinta=function(n){HUDN.els.forEach(function(e){e.querySelector("b").textContent=n.toLocaleString("pt-BR")})};
  if(v!==HUDN.alvo){var ganho=v-HUDN.alvo;HUDN.alvo=v;
    if(ganho>0&&HUDN.run===R){HUDN.els.forEach(function(e){var m=e.querySelector("em");m.textContent="+"+ganho.toLocaleString("pt-BR");m.classList.remove("on");void m.offsetWidth;m.classList.add("on");e.classList.remove("pulsa");void e.offsetWidth;e.classList.add("pulsa")});
      var de=HUDN.mostra,t0=performance.now();cancelAnimationFrame(HUDN.anim);
      (function q(t){var u=Math.min(1,(t-t0)/900);HUDN.mostra=Math.round(de+(v-de)*(1-Math.pow(1-u,3)));pinta(HUDN.mostra);if(u<1)HUDN.anim=requestAnimationFrame(q)})(t0)}
    else{HUDN.mostra=v;pinta(v)}}
  HUDN.run=R;
}
