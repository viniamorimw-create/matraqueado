

/* ---------- desenho da interface ---------- */
var PIPS={1:[4],2:[0,8],3:[0,4,8],4:[0,2,6,8],5:[0,2,4,6,8],6:[0,2,3,5,6,8]};
function htmlDado(v,i,fica,rolando,meu,cx){
  var h="",k;
  if(!v)return '<div class="dado vazio"></div>';
  for(k=0;k<9;k++)h+='<i'+(PIPS[v].indexOf(k)>=0?' class="on"':'')+'></i>';
  var cl="dado"+(fica?" guardado":"")+(rolando?" rola":"")+(cx||"");
  cl+='" data-v="'+v;
  return meu?'<button type="button" class="'+cl+'" data-i="'+i+'" aria-pressed="'+!!fica+'" aria-label="Dado '+(i+1)+', valor '+v+(fica?", guardado":"")+'">'+h+'</button>':'<div class="'+cl+'">'+h+'</div>';
}
function desenhaDados(rolando){
  var h="",e="",i,meu=J.vez==="eu";
  var cor=meu&&E().classeDado;
  for(i=0;i<5;i++){h+=htmlDado(J.dados[i],i,J.guard[i],rolando&&!J.guard[i],meu&&!rolando&&J.lances>0&&(J.lances<maxL()||J.modo>=0),(cor?E().classeDado(i,J.dados[i],J.lances>0&&!rolando,J.dados):"")+(meu&&J.carta?" carta-"+J.carta:"")+(meu&&J.modo>=0?" alvo":""));e+="<span>"+(J.guard[i]&&J.dados[i]?"fica":"")+"</span>"}
  $("dados").innerHTML=h;$("etiquetas").innerHTML=e;
}
// a cartela segue o desenho da cartela do jogo: 3 x 3, General embaixo e a faixa do Total
function riscaVelha(bz,sc){   // traço vermelho por cima das linhas feitas
  if(bz)Array.prototype.forEach.call(bz.children,function(el,k){if(k<10&&feitaPos(sc,k))el.classList.add("cheia")});
  var ls=linhasDe(sc);if(!bz||!ls.length)return;
  var r=bz.getBoundingClientRect(),cs=bz.children,h='';if(!r.width)return;
  ls.forEach(function(l){
    var a=cs[l[0]].getBoundingClientRect(),b=cs[l[l.length-1]].getBoundingClientRect();
    var x1=a.left+a.width/2-r.left,y1=a.top+a.height/2-r.top,x2=b.left+b.width/2-r.left,y2=b.top+b.height/2-r.top,dx=(x2-x1)*.12,dy=(y2-y1)*.12;
    h+='<line x1="'+(x1-dx)+'" y1="'+(y1-dy)+'" x2="'+(x2+dx)+'" y2="'+(y2+dy)+'"/>';
  });
  bz.insertAdjacentHTML("beforeend",'<svg class="velha" width="'+r.width+'" height="'+r.height+'" aria-hidden="true">'+h+'</svg>');
}
function desenhaCartela(){
  var q=J[vendo],meu=vendo==="eu",pode=meu&&J.vez==="eu"&&J.lances>0&&!ocupado&&!J.fim,h='<div class="bozo">',k,ci,c,v,p,cl;
  for(k=0;k<10;k++){
    ci=ORDEM[k];c=CATS[ci];v=q.sc[c.id];
    cl="casa"+(k<6?" linha":"")+(k<9&&k%3===1?" meio":"")+(k===7?" fundo":"")+(k===9?" general":"");
    if(v!=null)h+='<div class="'+cl+(v===0?' riscada':' feita')+(J.nova===vendo+c.id?' nova':'')+'"><strong>'+c.nome+'</strong><b>'+(v===0?"X":v)+'</b></div>';
    else if(pode&&ci===J.tranca)h+='<div class="'+cl+' trancada"><strong>'+c.nome+'</strong><b>fechada</b></div>';
    else if(pode){p=valor("eu",ci);if(J.nevoa)h+='<button type="button" class="'+cl+' pode nevoa" data-c="'+ci+'" aria-label="Anotar em '+c.nome+'"><strong>'+c.nome+'</strong><b>?</b></button>';else h+='<button type="button" class="'+cl+' pode" data-c="'+ci+'" aria-label="'+(p?"Anotar "+p+" em ":"Riscar ")+c.nome+'"><strong>'+c.nome+'</strong><b'+(p?'':' class="x"')+'>'+(p||"riscar")+'</b></button>'}
    else h+='<div class="'+cl+'"><strong>'+c.nome+'</strong><b></b></div>';
  }
  var vc='<button type="button" class="ver-cart" id="btn-vercart">'+(meu?"Ver "+nomeR()+"<i>▶</i>":"<i>◀</i>Minha cartela")+'</button>';
  $("cartela").innerHTML=h+'</div><div class="total"><span>'+"Total"+'</span>'+(J.fim?'':vc)+'<b>'+q.tot+'</b></div>';
  if(E().velha)riscaVelha($("cartela").querySelector(".bozo"),q.ch||{});
  if(J.nevoa&&meu&&!J.fim)nevoaCartela();
  $("cartela").className="cartela px"+(meu?"":" dele");
}
// placas: você, a bomba (diferença / limite, com a barra enchendo), ele e a rodada. Tocar em "Você" ou "Ele" troca a cartela à mostra
function desenhaPlacas(){
  var d=dif(),L=limite(),joga=!J.fim;
  $("placas").innerHTML=
    '<button type="button" class="placa px'+(joga&&J.vez==="eu"?' vez':'')+(vendo==="eu"?' vendo':'')+'" data-v="eu" aria-label="Você, '+J.eu.tot+' pontos. Ver a sua cartela"><span>Você</span><b>'+J.eu.tot+'</b></button>'+
    '<div class="placa px bomba'+(d>=.8*L?' perigo':'')+'" aria-label="Diferença de '+d+' pontos. A garrafa estoura acima de '+L+'"><span>Pressão</span><b>'+d+'/'+L+'</b><i class="barra"><i style="width:'+Math.min(100,100*d/L)+'%"></i></i></div>'+
    '<button type="button" class="placa px'+(joga&&J.vez==="ele"?' vez':'')+(vendo==="ele"?' vendo':'')+'" data-v="ele" aria-label="'+nomeR()+', '+J.ele.tot+' pontos. Ver a cartela de '+nomeR()+'"><span'+((CFG.curto||nomeR()).length>8?' class="longo"':'')+'>'+(CFG.curto||nomeR())+'</span><b>'+J.ele.tot+'</b></button>'+
    '<div class="placa rodada px"><span>Rodada</span><b>'+Math.min(J.rod+1,RODADAS)+'/'+RODADAS+'</b></div>';
}
function desenha(rolando){if(typeof desenhaLado==="function")setTimeout(desenhaLado,0);
  var meu=J.vez==="eu",b=$("btn-rolar");
  desenhaPlacas();desenhaDados(rolando);desenhaCartela();
  $("tent").textContent=meu&&!J.fim?maxL()-J.lances:"-";
  b.disabled=!meu||ocupado||J.lances>=maxL()||!!J.fim;desenhaItens();b.textContent=J.lances===0?"JOGAR":"ROLAR";
  if(J.fim){$("dica").innerHTML="<span>Fim do duelo.</span>";return}
  var d=dif(),L=limite(),t;
  if(!meu)t="Vez de "+nomeR()+".";
  else if(J.lances===0&&J.carta)t="Carta ativa: os dados desta rodada saem viciados.";
  else if(J.lances===0)t=J.eu.tot<J.ele.tot?"<b>"+d+"</b> atrás. Passou de <b>"+L+"</b>, estoura em você.":J.eu.tot>J.ele.tot?"<b>"+d+"</b> na frente. Abra mais de <b>"+L+"</b> e estoura do outro lado.":"Empatados. Abrir mais de <b>"+L+"</b> estoura o outro.";
  else if(J.modo>=0)t="Toque no dado que quer mudar (toque no item de novo para cancelar).";
  else if(J.lances<maxL())t="Toque nos dados para manter, ou anote.";
  else t="Sem tentativas: anote ou risque uma casa.";
  $("dica").innerHTML="<span>"+t+"</span>";
}
// pega do jogo o fundo manchado e o desenho do copo, para a tela do X1 ficar com a mesma cara
function tema(){
  try{var ini=document.getElementById("inicio");if(ini&&ini.style.backgroundImage)$("app").style.backgroundImage=ini.style.backgroundImage}catch(e){}
  try{var cp=document.getElementById("copo");if(cp)$("copo").getContext("2d").drawImage(cp,0,0)}catch(e){}
}
function aviso(txt,cls){var e=document.createElement("div");e.className="aviso"+(cls?" "+cls:"");e.textContent=txt;$("app").appendChild(e);setTimeout(function(){e.remove()},950)}
function treme(c){if(!efeitosOk())return;var a=$("app");a.classList.remove("treme","tapa");void a.offsetWidth;a.classList.add(c)}

/* ---------- versão de PC ---------- */
function desenhaLado(){
  var el=$("lado");if(!el||!J)return;
  var txt="A garrafa confere a diferença depois de cada rodada: passou de "+limite()+", estoura em quem está atrás. No fim, vence quem tiver mais pontos.";
  el.innerHTML='<h3>'+nomeR()+'</h3>'+(CFG.podTxt?'<div class="ld-pod">'+CFG.podTxt.split(" · ").map(function(x){return '<i>'+x+'</i>'}).join("")+'</div>':'<small>Sem poderes.</small>')+
    '<div class="ld-casas">Você <b>'+J.eu.tot+'</b> × <em>'+J.ele.tot+'</em></div><div>'+txt+'</div><small>Atalhos: Espaço joga · 1 a 5 guardam os dados.</small>';
}
// neblina do Chefe 1: três faixas de névoa passando por cima da cartela
function nevoaCartela(){
  var c=$("cartela");if(!c||c.querySelector(".nevoa-fx"))return;
  if(!raiz.getElementById("nevoa-css")){var st=document.createElement("style");st.id="nevoa-css";
    st.textContent="#cartela{position:relative}.nevoa-fx{position:absolute;inset:0;overflow:hidden;pointer-events:none;z-index:4}"+
      ".nevoa-fx i{position:absolute;left:-30%;width:160%;height:30%;background-repeat:repeat-x;background-size:auto 100%;background-position:0 50%;image-rendering:pixelated;opacity:.92;animation:nvPassa 7s linear infinite}"+
      ".nevoa-fx i:nth-child(1){top:4%;background-image:url(assets/rivais/nevoa_0.png?00000000)}"+
      ".nevoa-fx i:nth-child(2){top:34%;background-image:url(assets/rivais/nevoa_1.png?00000000);animation-duration:9s;animation-direction:reverse}"+
      ".nevoa-fx i:nth-child(3){top:64%;background-image:url(assets/rivais/nevoa_2.png?00000000);animation-duration:8s}"+
      "@keyframes nvPassa{0%{transform:translateX(-12%)}50%{transform:translateX(12%)}100%{transform:translateX(-12%)}}";
    raiz.appendChild(st)}
  var d=document.createElement("div");d.className="nevoa-fx";d.setAttribute("aria-hidden","true");d.innerHTML="<i></i><i></i><i></i>";c.appendChild(d);
}
