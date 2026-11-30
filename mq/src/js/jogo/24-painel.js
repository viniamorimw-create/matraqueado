

/* painel genérico (avisos, escolhas) */
var PAINEL_TEMA="";
function abrePainel(titulo,linhas,botoes,grade){
  var h='<div class="regras px pn'+(PAINEL_TEMA?' '+PAINEL_TEMA:'')+'"><h2>'+titulo+'</h2>';PAINEL_TEMA="";
  linhas.forEach(function(l){h+='<p>'+l+'</p>'});
  h+='<div class="'+(grade?'grade':'bts')+'">';
  botoes.forEach(function(b,k){h+='<button type="button" class="'+(b.cls||'rolar')+' px" data-k="'+k+'"'+(b.dis?' disabled':'')+'>'+b.txt+'</button>'});
  $("painel-col").innerHTML=h+'</div></div>';
  painelCb=botoes;$("painel").hidden=false;
}
$("painel").addEventListener("click",function(e){
  var b=e.target.closest("[data-k]");if(!b||b.disabled)return;
  var bt=painelCb[+b.getAttribute("data-k")];$("painel").hidden=true;if(bt&&bt.cb)bt.cb();
});
