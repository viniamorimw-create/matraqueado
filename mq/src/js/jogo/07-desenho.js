/* ---------- desenho ---------- */
function setFace(el,v){
  if(el._v===v)return;el._v=v;
  el.setAttribute("data-v",v);
  var ii=el.children,on=PINGOS[v];
  for(var p=0;p<9;p++)ii[p].className=on.indexOf(p)>=0?"on":"";
}
function htmlDado(i,v,g,oculto){
  var cl="dado"+(g?" guardado":"");
  if(M&&M.gem)M.gem.forEach(function(x){if(x.i===i){cl+=" m-gem";if(!oculto&&S.jogadas>0&&v===x.f)cl+=" dup"}});
  if(M){if(M.verm===i){cl+=" m-verm";if(!oculto&&S.jogadas>0&&v===1)cl+=" vale6"}if(M.azul===i)cl+=" m-azul"}
  if(S.carta)cl+=" carta-"+S.carta;
  if(!oculto&&S.jogadas>0&&v===6&&tem666(S.dados))cl+=" v666";
  var h='<button type="button" class="'+cl+'" data-v="'+v+'" data-i="'+i+'" aria-pressed="'+g+'" aria-label="Dado '+(i+1)+', valor '+v+(g?", guardado":"")+'"'+(oculto?' style="visibility:hidden"':'')+'>';
  for(var p=0;p<9;p++)h+='<i'+(PINGOS[v].indexOf(p)>=0?' class="on"':'')+'></i>';
  return h+'</button>';
}
// no início da rodada (S.jogadas===0) o campo fica vazio; os espaços continuam lá para a tela não pular
function desenhaDados(){
  if(cenaAtiva)return;                           // durante a animação quem mexe nos dados é a animação
  var h="",e="",cheio=S.jogadas>0;
  for(var i=0;i<5;i++){
    h+=cheio?htmlDado(i,S.dados[i],S.guardado[i],false):'<div class="dado vazio" aria-hidden="true"></div>';
    e+='<span>'+(cheio&&S.guardado[i]?"fica":"")+'</span>';
  }
  $("dados").innerHTML=h;$("etiquetas").innerHTML=e;
}
function desenhaMesa(){
  desenhaDados();
  var resta=maxJog()-S.jogadas,b=$("btn-rolar"),p="";
  if(R){                                        // survival: uma placa com fase, meta e pontos
    var pf=pontosFase();
    p+='<div class="placa fase px'+(pf>=R.alvo?' vez':'')+(R.alvo?' trilhada':'')+'" aria-label="Pontos '+pf+', meta '+R.alvo+'"><span>'+metaVis(pf).t+'</span><b id="fase-b">'+pf+'/'+metaVis(pf).a+'</b>'+(R.alvo?trilhoMaq(pf):'<i class="barra"><i id="fase-bar"></i></i>')+'</div>';
    p+='<div class="placa rodada px" aria-label="Mesa '+etapa(R.fase).mesa+', rodada '+Math.min((S.rod||0)+1,10)+' de 10 da cartela"><span class="selo">MESA '+etapa(R.fase).mesa+'</span><b>'+Math.min((S.rod||0)+1,10)+'/10</b>'+cartMaq()+'</div>';
    if(R.mald&&MALD[R.mald])p+='<button type="button" class="placa mald px" id="btn-mald" aria-label="Maldição: '+MALD[R.mald].nome+'"><span>Maldição</span><b>'+MALD[R.mald].curto+'</b></button>';
  }else{
    for(var i=0;i<S.jogadores;i++)p+='<button type="button" data-j="'+i+'" class="placa px'+(i===S.vez&&!S.fim?' vez':'')+(S.jogadores>1&&i===vendo?' vendo':'')+'" aria-label="Ver cartela de '+esc(nomeJog(i))+'"><span>'+esc(nomeJog(i))+'</span><b>'+total(S.scores[i])+'</b></button>';
    p+='<div class="placa rodada px"><span class="selo">CLÁSSICO</span><b>'+(S.fim?CATS.length:rodada())+'/'+CATS.length+'</b>'+(function(){var h='',u=S.fim?CATS.length:rodada()-1;for(var j=0;j<CATS.length;j++)h+='<i class="'+(j<u?'u':j===u?'a':'f')+'"></i>';return '<i class="cart" aria-hidden="true">'+h+'</i>'})()+'</div>';
  }
  $("placas").innerHTML=p;
  $("tent").textContent=S.fim?0:resta;
  if(S.fim){
    if(R){
      b.textContent="CONFERÊNCIA";b.disabled=true;
      $("dica-t").textContent=(pontosFase()>=R.alvo?"Meta batida! ":"Conferência: ")+pontosFase()+" de "+R.alvo+" pontos.";
      return;
    }
    b.textContent="DE NOVO";b.disabled=false;
    $("dica-t").textContent=textoFim();
    return;
  }
  b.disabled=rolando||resta===0;
  b.textContent=S.jogadas===0?"JOGAR":"ROLAR";
  var quem=S.jogadores===1?"":nomeJog(S.vez)+": ";
  $("dica-t").textContent=modoLing?"Língua comprida: toque no dado que quer rolar de novo.":modoItem>=0?"Ajuste: toque no dado que quer mudar (toque no item de novo para cancelar).":S.carta&&S.jogadas===0?"Carta ativa: os dados desta rodada saem viciados.":quem+(S.jogadas===0?"Lance os dados. São "+maxJog()+" tentativas por rodada."
    :resta>0?"Toque nos dados para manter, ou anote na cartela."
    :"Sem tentativas. Anote ou risque uma casa.");
}

function desenhaTabela(){
  if(vendo>=S.jogadores)vendo=0;
  var sc=S.scores[vendo],joga=vendo===S.vez&&!S.fim&&S.jogadas>0&&!rolando,h="";
  var neb=!!R&&R.mald==="neblina",tranca=R&&R.mald==="casa"&&(S.rod||0)<8?R.maldCasa:null,nv=ultCasa;ultCasa=null;
  if(S.jogadores>1)h+='<div class="cab">Cartela: '+esc(nomeJog(vendo))+(vendo!==S.vez&&!S.fim?" · só olhando":"")+'</div>';
  h+='<div class="bozo">';
  ORDEM.forEach(function(id,k){
    var c=CATS.filter(function(x){return x.id===id})[0],v=sc[id];
    var cls="casa"+(k<6?" linha":"")+(k<9&&k%3===1?" meio":"")+(k===7?" fundo":"")+(k===9?" general":"");
    var miolo='<strong>'+nomeCasa(c)+'</strong>';
    var tag='<small>de boca</small>';
    if(tranca===id&&v==null){h+='<div class="'+cls+' tranc" aria-label="'+c.nome+', trancada">'+miolo+'<b>TRANCA</b></div>';return}
    if(v===0)h+='<div class="'+cls+' riscada" aria-label="'+c.nome+', riscada">'+miolo+'<b>X</b></div>';
    else if(v!=null)h+='<div class="'+cls+' feita'+(id===nv?' nova':'')+'">'+miolo+'<b>'+v+'</b>'+(S.db[vendo][id]?tag:'')+'</div>';
    else if(joga&&neb)h+='<button type="button" class="'+cls+' pode" data-cat="'+id+'" aria-label="Anotar ou riscar '+c.nome+' (neblina)">'+miolo+'<b>?</b></button>';
    else if(joga){
      var p=pontos(c,S.dados,S.boca);
      var rz=M&&M.up&&M.up.risco&&p===2&&!c.n;h+='<button type="button" class="'+cls+' pode'+(p>0&&!rz?' bom':'')+'" data-cat="'+id+'" aria-label="'+(p>0?'Anotar '+p+' em ':'Riscar ')+c.nome+'">'+miolo+(p>0?'<b>'+p+'</b>'+(S.boca&&!c.n&&!rz?tag:''):'<b class="x">riscar</b>')+'</button>';
    }
    else h+='<div class="'+cls+'">'+miolo+'<b>&nbsp;</b></div>';
  });
  h+='</div><div class="total"><span>Total</span><b id="tot-b">'+(R&&vendo===0?pontosFase():total(sc))+'</b></div>';
  $("tabela").innerHTML=h;
  if(R)riscaVelha($("tabela").querySelector(".bozo"),S.cheia||{});
  sincTotal();
}
function riscaVelha(bz,sc){   // traço de pincel vermelho por cima das linhas feitas (como o jogo da velha no giz)
  Array.prototype.forEach.call(bz.children,function(el,k){if(k<10&&sc[ORDEM[k]])el.classList.add("cheia")});
  var ls=linhasDe(sc,ORDEM);if(!bz||!ls.length)return;
  var r=bz.getBoundingClientRect(),cs=bz.children,h='';if(!r.width)return;
  ls.forEach(function(l,n){
    var a=cs[l[0]].getBoundingClientRect(),b=cs[l[l.length-1]].getBoundingClientRect();
    var x1=a.left+a.width/2-r.left,y1=a.top+a.height/2-r.top,x2=b.left+b.width/2-r.left,y2=b.top+b.height/2-r.top,dx=(x2-x1)*.12,dy=(y2-y1)*.12;
    h+='<line x1="'+(x1-dx)+'" y1="'+(y1-dy)+'" x2="'+(x2+dx)+'" y2="'+(y2+dy)+'"/>';
  });
  bz.insertAdjacentHTML("beforeend",'<svg class="velha" width="'+r.width+'" height="'+r.height+'" aria-hidden="true">'+h+'</svg>');
}
window.addEventListener("resize",function(){if(R&&S&&!$("tabela").hidden)desenhaTabela()});

/* cartão do resultado (clássico, 1 jogador) — feito para print */
function mostraPlacar(){
  if(!S||!S.fim||R)return;
  var pts=total(S.scores[0]),rec=lerRecorde(),novo=pts>0&&pts>=rec,d=new Date();
  var dt=("0"+d.getDate()).slice(-2)+"/"+("0"+(d.getMonth()+1)).slice(-2)+"/"+d.getFullYear();
  var el=$("placar");
  var temNome=!!(S.nomes&&S.nomes[0]);
  el.innerHTML='<button type="button" class="pl-x" aria-label="Fechar">✕</button><div class="pl-modo">MODO CLÁSSICO</div>'+
    '<div class="pl-nome">'+esc(nomeJog(0))+'</div>'+
    '<div class="pl-pts">'+pts+'<small>pts</small></div>'+
    (novo?'<div class="pl-rec novo">NOVO RECORDE!</div>':'<div class="pl-rec">Recorde: '+rec+'</div>')+
    '<div class="pl-data">'+dt+'</div>'+
    '<div class="pl-bts"><button type="button" class="pl-nova">Jogar de novo</button></div><div class="pl-logo"></div>';
  el.classList.add("on");
}
function esc(t){return String(t).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}
$("placar").addEventListener("submit",function(e){
  e.preventDefault();var v=$("pl-nome-in").value.trim().slice(0,12);if(!v)return;
  try{var n=lerNomes();n[0]=v;localStorage.setItem("general5-nomes",JSON.stringify(n))}catch(x){}
  $("ini-nome1").value=v;if(S){S.nomes=S.nomes||[];S.nomes[0]=v}desenha();mostraPlacar();
});
$("placar").addEventListener("click",function(e){
  if(e.target.closest(".pl-x")){this.classList.remove("on");return}
  if(e.target.closest(".pl-nova")){this.classList.remove("on");$("ini-comecar").click()}
});
document.addEventListener("click",function(e){var pl=$("placar");if(pl.classList.contains("on")&&!e.target.closest("#placar")&&S&&!S.fim)pl.classList.remove("on")},true);
function textoFim(){
  var tot=S.scores.map(total),max=Math.max.apply(null,tot),venc=[];
  tot.forEach(function(t,i){if(t===max)venc.push(nomeJog(i))});
  if(S.jogadores===1)return "Fim de jogo: "+(S.nomes[0]?S.nomes[0]:"você")+" fez "+max+" pontos."+(max>=lerRecorde()&&max>0?" É o seu recorde.":" Seu recorde é "+lerRecorde()+".");
  if(venc.length>1)return "Fim de jogo: empate com "+max+" pontos entre "+venc.join(" e ")+".";
  return "Fim de jogo: "+venc[0]+" venceu com "+max+" pontos.";
}
function desenha(){
  document.body.classList.toggle("surv",true);document.body.classList.toggle("classico",!R);cenaNoite();
  document.body.classList.toggle("mald",!!(R&&R.mald));
  document.querySelector(".cartela").classList.toggle("neb",!!(R&&R.mald==="neblina"&&!S.fim));
  desenhaMesa();desenhaTabela();desenhaBonus();
}

