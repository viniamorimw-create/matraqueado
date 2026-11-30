

/* ---------- tutorial ----------
   Abre sozinho no primeiro acesso (marca "matraqueado-tutorial-v1" no localStorage ao fechar)
   e pelo botão "Tutorial" da tela inicial. É só explicação: não mexe na partida em andamento. */
var TUTO_CHAVE="matraqueado-tutorial-v1",tutoPasso=0,tutoDemo=null;
function tutoVisto(){try{return localStorage.getItem(TUTO_CHAVE)==="1"}catch(e){return true}}
function tutoDado(v,g,i){
  var h='<'+(i!=null?'button type="button" data-t="'+i+'" aria-pressed="'+!!g+'" aria-label="Dado '+(i+1)+', valor '+v+(g?', guardado':'')+'"':'div aria-hidden="true"')+' class="dado'+(g?' guardado':'')+'" data-v="'+v+'">';
  for(var p=0;p<9;p++)h+='<i'+(PINGOS[v].indexOf(p)>=0?' class="on"':'')+'></i>';
  return h+(i!=null?'</button>':'</div>');
}
function tutoMini(ds){return '<span class="tuto-mini" aria-hidden="true">'+ds.map(function(v){return tutoDado(v)}).join("")+'</span>'}
function tutoMesa(ds,g,pode){
  var h='<div class="tuto-mesa'+(pode?' pode':'')+'"><div class="dados">',e='<div class="etiquetas">';
  for(var i=0;i<5;i++){h+=pode?tutoDado(ds[i],g&&g[i],i):tutoDado(ds[i],g&&g[i]);e+='<span>'+(g&&g[i]?'fica':'')+'</span>'}
  return h+'</div>'+e+'</div></div>';
}
// nome da melhor jogada especial na mão de exemplo (só para o texto do tutorial)
function tutoJogada(d){
  var c=[0,0,0,0,0,0,0],i,mx=0,fc=0;for(i=0;i<5;i++)c[d[i]]++;
  for(i=1;i<=6;i++)if(c[i]>mx||(c[i]===mx&&i>fc)){mx=c[i];fc=i}
  var tem=function(a){return a.every(function(f){return c[f]===1})};
  if(mx===5)return "General! 5 dados iguais.";
  if(mx===4)return "Quadrada! 4 dados iguais.";
  if(mx===3&&c.indexOf(2)>0)return "Full! 3 iguais e 2 iguais.";
  if(tem([1,2,3,4,5])||tem([2,3,4,5,6]))return "Seguida!";
  return "Você tem "+mx+(mx>1?" dados ":" dado ")+fc+".";
}
function tutoDemoNovo(){tutoDemo={d:[6,3,6,1,6],g:[false,false,false,false,false],lance:1}}
function tutoDemoPinta(){
  var D=tutoDemo,resta=3-D.lance,msg;
  if(D.lance===1&&!D.g.some(Boolean))msg="Experimente: toque nos três 6 para guardar e role o resto.";
  else msg=tutoJogada(D.d)+(resta?"":" Acabaram os lances: agora você anotaria numa casa.");
  $("tuto-demo").innerHTML=tutoMesa(D.d,D.g,resta>0)+
    '<div class="tuto-acao"><button type="button" class="rolar px" id="tuto-rola">'+(resta?"ROLAR":"DE NOVO")+'</button>'+
    '<div class="tuto-lances px"><span>Lance</span><b>'+D.lance+'/3</b></div></div>'+
    '<p class="tuto-msg" aria-live="polite">'+msg+'</p>';
}
var TUTO=[
  {t:"Bem-vindo ao Matraqueado",h:function(){return tutoMesa([5,5,5,2,2])+
    '<p>Um jogo de dados de bar: cinco dados, uma cartela com 10 casas e uma jogada por rodada.</p>'+
    '<p>Em cada rodada você tenta formar a melhor combinação e anota os pontos numa casa. Em um minuto dá para aprender.</p>'}},
  {t:"Até 3 lances",h:function(){return '<p>Toque em JOGAR para lançar os dados. Depois, toque nos que quer <b>guardar</b>: eles ficam marcados com "fica" e não rolam de novo.</p><div id="tuto-demo"></div>'},
   depois:function(){tutoDemoNovo();tutoDemoPinta()}},
  {t:"Anote numa casa",h:function(){
    var L=[[[6,6,6,2,4],"Ás a Sena","soma dos dados do número","18"],[[3,3,3,5,5],"Full","3 iguais + 2 iguais","15"],
           [[2,3,4,5,6],"Seguida","1 a 5 ou 2 a 6","20"],[[4,4,4,4,1],"Quadrada","4 iguais","25"],[[1,1,1,1,1],"General","5 iguais","50"]];
    return '<p>Quando terminar os lances, toque numa casa livre da cartela. Exemplos:</p><div class="tuto-lista">'+
      L.map(function(x){return '<div class="tuto-linha">'+tutoMini(x[0])+'<strong>'+x[1]+'<small>'+x[2]+'</small></strong><em>'+x[3]+'</em></div>'}).join("")+
      '</div><p>No primeiro exemplo, três 6 na Sena valem 18.</p>'}},
  {t:"Cada casa, uma vez",h:function(){
    var C=[["Ás","3"],["Duque","6"],["Terno","—"],["Quadra","12"],["Quina","X"],["Sena","18"],["Full","15"],["Seguida","—"],["Quadrada","25"],["General","—"]];
    return '<div class="tuto-cartela" aria-hidden="true">'+C.map(function(x){return '<span class="'+(x[1]==="X"?"risc":x[1]==="—"?"livre":"")+'">'+x[0]+'<b>'+x[1]+'</b></span>'}).join("")+'</div>'+
      '<p>São 10 rodadas para 10 casas, e cada casa só pode ser usada uma vez.</p>'+
      '<p>Se nada servir, <b>risque</b> uma casa: ela vale zero e fica fechada até o fim. Vale mais riscar uma casa difícil, como o General, do que gastar a Sena com pouco.</p>'}},
  {t:"De boca vale mais",h:function(){
    return '<div class="tuto-boca"><span class="tuto-selo">5 dados<br>no copo</span>'+tutoMini([2,3,4,5,6])+'</div>'+
      '<p>Se Full, Seguida ou Quadrada sair num lance em que você rolou os <b>5 dados juntos</b>, sem guardar nenhum, vale 5 pontos a mais. O General de boca vale 100.</p><p>Vale no primeiro lance e também no segundo ou no terceiro, se você rolar os 5 de novo.</p>'+
      '<div class="tuto-lista">'+[["Full","20"],["Seguida","25"],["Quadrada","30"],["General","100"]].map(function(x){return '<div class="tuto-linha" style="grid-template-columns:1fr auto"><strong>'+x[0]+' de boca</strong><em>'+x[1]+'</em></div>'}).join("")+'</div>'}},
  {t:"Dois modos",h:function(){
    return '<div class="tuto-modos">'+
      '<div class="tuto-modo px"><b>MODO CLÁSSICO</b>Uma cartela, 10 rodadas. Faça o máximo de pontos e tente bater seu recorde.</div>'+
      '<div class="tuto-modo px"><b>MODO NOITADA</b>Uma noite no bar em 15 fases. Blocos de metas numa cartela que atravessa várias fases, com jogo da velha valendo pontos, e duelos contra os frequentadores, com uma garrafa que estoura em quem fica muito para trás. Bônus na caça-níquel pelo caminho.</div>'+
      '</div>'}},
  {t:"Pronto!",h:function(){return tutoMesa([6,6,6,6,6])+
    '<p>É isso. Comece pelo Modo clássico para pegar o jeito.</p>'+
    '<p>Para ver este tutorial de novo, toque em <b>Tutorial</b> na tela inicial. As regras completas ficam em <b>Configurações</b>, no botão Regras.</p>'}}
];
function tutoPinta(){
  var P=TUTO[tutoPasso],ult=tutoPasso===TUTO.length-1,i,pt="";
  $("tuto-n").textContent=(tutoPasso+1)+" de "+TUTO.length;
  $("tuto-tit").textContent=P.t;$("tuto-corpo").innerHTML=P.h();if(P.depois)P.depois();
  for(i=0;i<TUTO.length;i++)pt+='<i'+(i===tutoPasso?' class="on"':'')+'></i>';
  $("tuto-pontos").innerHTML=pt;
  $("tuto-volta").hidden=tutoPasso===0;$("tuto-prox").textContent=ult?"JOGAR":"PRÓXIMO";$("tuto-pular").hidden=ult;
  $("tuto").scrollTop=0;
}
function abrirTuto(){tutoPasso=0;tutoPinta();$("tuto").hidden=false;$("tuto-prox").focus({preventScroll:true})}
function fecharTuto(){
  $("tuto").hidden=true;try{localStorage.setItem(TUTO_CHAVE,"1")}catch(e){}
  if(!$("inicio").hidden)$("ini-tuto").focus({preventScroll:true});
}
$("ini-tuto").addEventListener("click",function(){somFica(true);abrirTuto()});
$("tuto-pular").addEventListener("click",fecharTuto);
$("tuto-volta").addEventListener("click",function(){if(tutoPasso>0){tutoPasso--;tutoPinta();somFica(false)}});
$("tuto-prox").addEventListener("click",function(){
  if(tutoPasso>=TUTO.length-1){fecharTuto();if(!$("inicio").hidden&&!$("inicio").classList.contains("so-menu"))$("ini-comecar").focus({preventScroll:true});return}
  tutoPasso++;tutoPinta();somFica(true);
});
$("tuto-corpo").addEventListener("click",function(e){
  if(!tutoDemo||!$("tuto-demo"))return;
  var D=tutoDemo,b=e.target.closest("[data-t]");
  if(b&&D.lance<3){var i=+b.getAttribute("data-t");D.g[i]=!D.g[i];somFica(D.g[i]);tutoDemoPinta();return}
  if(e.target.closest("#tuto-rola")){
    if(D.lance>=3){tutoDemoNovo();tutoDemoPinta();return}
    for(var j=0;j<5;j++)if(!D.g[j])D.d[j]=1+Math.floor(Math.random()*6);
    D.lance++;somPouso();
    tutoDemoPinta();$("tuto-rola").focus({preventScroll:true});
  }
});

function start(d){
  var salvo=valido(d);
  S=salvo?d:novoEstado(1);
  R=salvo&&d.run&&d.run.fase?d.run:null;recalcMods();
  if(!Array.isArray(S.nomes))S.nomes=[];
  if(!R&&S.fim&&!S.scores.every(completo))S.fim=false;
  if(!R&&!S.fim&&S.scores.every(completo))S=novoEstado(S.jogadores);
  if(!Array.isArray(S.db)||S.db.length!==S.jogadores){S.db=S.scores.map(function(){return {}});S.boca=false}
  if(!R)S.scores.forEach(function(sc){        // migração de partidas antigas (não vale para o survival: lá Full 25, Quadrada x2 etc. são válidos)
    if(sc.quadra>0&&sc.quadra!==25&&sc.quadra!==30)sc.quadra=25;
    if(sc.full===25)sc.full=10;else if(sc.full===30)sc.full=15;
    if(sc.general===55)sc.general=100;
    if(sc.seq===30)sc.seq=20;else if(sc.seq===35)sc.seq=25;
  });
  vendo=S.fim?0:S.vez;
  desenha();pintaInicio();
  if(R&&R.estado==="slot"&&R.slot)abrirSlot(true);
  else if(!salvo)abrirInicio(false);
  if(!tutoVisto()){if($("inicio").hidden&&!(R&&R.estado==="slot"))abrirInicio(false);setTimeout(function(){var v;try{v=localStorage.getItem("matraq-abertura-v1")}catch(e){v=1}void v},0)}   // primeiro acesso: abertura e depois tutorial
}
