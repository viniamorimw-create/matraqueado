/* ---------- itens da noitada ---------- */
function listaItens(){return E().itens?E().itens():[]}
function desenhaItens(){
  var l=listaItens(),rx=E().rolext?E().rolext():null,bn=E().bencaos?E().bencaos():[],h="";
  var n=0;l.slice(0,3).forEach(function(b,i){n++;h+='<button type="button" class="item'+(J.modo===i?' ativo':'')+'" data-it="'+i+'" style="--rar:'+b.cor+'" aria-label="Item: '+b.nome+'">'+b.curto+'</button>'});
  if(rx&&n<3){n++;h+='<button type="button" class="item'+(rx.usado?' usado':'')+'" data-rext="1" aria-label="Rolamento extra da mesa">+1/F</button>'}
  for(;n<3;n++)h+='<span class="item vazio">Vazio</span>';
  var pp=E().perso?E().perso():null;
  h+='<button type="button" class="item hab" data-benc="1" aria-label="Habilidade e bênçãos">'+(pp?pp.curto:"Bênçãos")+'</button>';
  $("itens").innerHTML=h;
}
function painel(tit,linhas,bts,ops){
  var h='<h2 class="bom">'+tit+'</h2>'+linhas.map(function(t){return "<p>"+t+"</p>"}).join("")+'<div class="'+(ops?"ops":"")+'">';
  bts.forEach(function(b,i){h+='<button type="button" data-b="'+i+'">'+b.txt+'</button>'});
  $("cx").innerHTML=h+'</div>';$("tela").hidden=false;
  Array.prototype.forEach.call($("cx").querySelectorAll("[data-b]"),function(el){el.onclick=function(){$("tela").hidden=true;var cb=bts[+el.getAttribute("data-b")].cb;if(cb)cb()}});
}
function podeItem(){return J.vez==="eu"&&!ocupado&&!J.fim}
function usaRext(){
  if(!podeItem())return;
  var rx=E().rolext&&E().rolext();if(!rx)return;
  if(rx.usado){painel("Rolamento extra",["Já usado nesta mesa."],[{txt:"OK"}]);return}
  if(J.lances===0){painel("Rolamento extra",["Role os dados antes de usar o rolamento extra."],[{txt:"OK"}]);return}
  painel("Rolamento extra",["Ganha mais 1 lance na rodada atual (uma vez por mesa)."],[{txt:"USAR",cb:function(){E().usaRext();J.extra++;somTique();desenha()}},{txt:"CANCELAR"}]);
}
function usaItem(i){
  if(!podeItem())return;
  if(J.modo===i){J.modo=-1;desenha();return}
  var b=listaItens()[i];if(!b)return;
  if(b.carta){
    if(J.lances>0){painel(b.nome,[b.desc,"Use no início da rodada, antes de rolar."],[{txt:"OK"}]);return}
    if(J.carta){painel(b.nome,["Já há uma carta valendo nesta rodada."],[{txt:"OK"}]);return}
    painel(b.nome,[b.desc],[{txt:"USAR",cb:function(){J.carta=b.carta;E().gastaItem(i);somTique();desenha()}},{txt:"CANCELAR"}]);
    return;
  }
  if(J.lances===0){painel(b.nome,[b.desc,"Role os dados antes de usar um item."],[{txt:"OK"}]);return}
  painel(b.nome,[b.desc],[{txt:"USAR",cb:function(){
    if(b.id==="i_extra"){E().gastaItem(i);J.extra++;somTique();desenha()}
    else{J.modo=i;desenha()}
  }},{txt:"CANCELAR"}]);
}
function mudaDado(i,val){J.dados[i]=val;J.boca=false;E().gastaItem(J.modo);J.modo=-1;somTique();desenha()}
function escolheDado(i){
  var b=listaItens()[J.modo],v=J.dados[i],ops=[],f,cancela={txt:"X",cb:function(){J.modo=-1;desenha()}};
  if(!b){J.modo=-1;desenha();return}
  if(b.id==="i_vira"){mudaDado(i,7-v);return}
  if(b.id==="i_clone"){
    var vistos={};for(f=0;f<5;f++)if(f!==i&&J.dados[f]!==v)vistos[J.dados[f]]=1;
    Object.keys(vistos).sort().forEach(function(k){ops.push(+k)});
    if(!ops.length){painel("Clone",["Os outros dados já mostram a mesma face deste."],[{txt:"OK",cb:cancela.cb}]);return}
  }else for(f=1;f<=6;f++){if(f===v)continue;if(b.id==="i_aj1"&&Math.abs(f-v)!==1)continue;ops.push(f)}
  painel("Dado "+(i+1)+" vale "+v,[b.id==="i_clone"?"Copiar qual face?":b.id==="i_aj1"?"Somar ou tirar 1: qual face?":"Mudar para qual face?"],
    ops.map(function(o){return {txt:String(o),cb:function(){mudaDado(i,o)}}}).concat([cancela]),true);
}
function verBencaos(){   // lista das bênçãos da noitada que valem neste duelo
  var bn=E().bencaos?E().bencaos():[];
  painel("Bênçãos",bn.map(function(b){return '<b style="color:'+b.cor+'">'+b.nome+'</b>: '+b.desc}).concat(["Todas valem neste duelo."]),[{txt:"OK"}]);
}
$("itens").addEventListener("click",function(e){var b=e.target.closest("[data-it],[data-rext],[data-benc]");if(!b)return;if(b.hasAttribute("data-benc"))verBencaos();else if(b.hasAttribute("data-rext"))usaRext();else usaItem(+b.getAttribute("data-it"))});

