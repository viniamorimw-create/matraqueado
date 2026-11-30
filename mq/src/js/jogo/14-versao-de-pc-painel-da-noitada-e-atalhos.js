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
(function(){var d0=desenha;desenha=function(){var r=d0.apply(this,arguments);try{pintaLadoPC()}catch(e){}return r}})();
window.addEventListener("resize",function(){try{pintaLadoPC()}catch(e){}});
