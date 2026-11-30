


/* ---------- ações ---------- */
function sorteia(){   // carta de dados viciados (uma rodada): 9 em 10 saem do grupo da carta (ouro: sempre)
  var c=S&&S.carta,g=c==="par"?[2,4,6]:c==="alto"?[4,5,6]:c==="ouro"?[5,6]:null;
  if(g){
    if(Math.random()<(c==="ouro"?1:0.9))return g[Math.floor(Math.random()*g.length)];
    var fora=[1,2,3,4,5,6].filter(function(x){return g.indexOf(x)<0});
    return fora[Math.floor(Math.random()*fora.length)];
  }
  return 1+Math.floor(Math.random()*6);
}
function rolar(){
  if(S.fim){abrirInicio(true);return}
  if(rolando||S.jogadas>=maxJog())return;
  modoItem=-1;
  var todos=S.guardado.every(function(g){return !g}),haDados=S.jogadas>0;
  var antigos=S.dados.slice(),novos=S.dados.slice(),guard=S.guardado.slice(),i;
  for(i=0;i<5;i++)if(!guard[i])novos[i]=sorteia();   // o sorteio sai antes; a animação só revela o resultado
  if(window.TESTE_PROX){for(i=0;i<5;i++)if(!guard[i])novos[i]=window.TESTE_PROX[i]||novos[i];window.TESTE_PROX=null}   // modo de teste
  function conclui(){var ant=haDados?antigos:[0,0,0,0,0];S.dados=novos;S.jogadas++;S.boca=todos&&!(R&&R.mald==="seca");desenha();if(R)salvaRun();else salvaClassico();efeitoRolagem();checa666(ant)}
  if(semMovimento()||guard.every(function(g){return g})){conclui();return}   // sem movimento, ou nada para rolar: sem animação
  rolando=true;cenaAtiva=true;
  $("btn-copo").classList.remove("balanco");
  if(!haDados){var h="";for(i=0;i<5;i++)h+=htmlDado(i,1,false,true);$("dados").innerHTML=h}   // dados escondidos, prontos para sair do copo
  desenhaMesa();desenhaTabela();
  var g=geoCena(),p=planoRolagem(antigos,novos,guard,haDados);
  mostraAtor(g);
  rodaCena(p.dur,function(t){
    aplicaDados(t,p,g);
    if(!p.sc&&t>=p.chac){p.sc=true;somCopo()}
    desenhaAtor(poseAtor(t,p),g);
  },function(){rolando=false;cenaAtiva=false;escondeAtor();conclui()});
}
function guardar(i){
  if(S.fim||rolando||S.jogadas===0||S.jogadas>=maxJog())return;
  if(R&&R.mald==="mao3"&&!S.guardado[i]&&S.guardado.filter(Boolean).length>=3){   // maldição Mão curta
    somAnota(0);tremer(1);$("dica-t").textContent='Mão curta: só 3 dados no "fica". Solte um para trocar.';return;
  }
  S.guardado[i]=!S.guardado[i];somFica(S.guardado[i]);desenhaDados();
  if(S.guardado[i]){var cg=centro($("dados").children[i]);particulas(cg.x,cg.y,8,["#ff252d","#ff8a8f","#fff6dc"],{v:150,vida:.35})}
}
function anotar(id){
  if(S.fim||rolando||S.jogadas===0)return;
  var cat=CATS.filter(function(c){return c.id===id})[0],sc=S.scores[S.vez];
  if(!cat||sc[id]!=null)return;
  if(R&&R.mald==="casa"&&id===R.maldCasa&&(S.rod||0)<8)return;                // maldição Casa trancada
  var antigos=S.dados.slice();
  var elCasa=$("tabela").querySelector('[data-cat="'+id+'"]'),ori=elCasa?centro(elCasa):null,antesPts=R?pontosFase():0,eraBoca=S.boca&&!cat.n,embGanho=0;
  sc[id]=pontos(cat,S.dados,S.boca);
  if(R&&R.semfim&&!R.duelo)sc[id]=sfAnota(sc[id]).p;   // sem fim: combo e medidor MATRAQUEADO
  if(R&&M&&M.consol&&sc[id]===0)S.extraPts=(S.extraPts||0)+5;   // Consolação: riscar dá +5
  if(R){
    if(sc[id]===0&&R.mald==="pedagio")S.extraPts=(S.extraPts||0)-10;   // maldição Pedágio
    S.cheia=S.cheia||{};if(casaCheia(id,antigos,sc[id]))S.cheia[id]=true;embGanho=velhaGanho(S.cheia,id);if(embGanho)S.velha=(S.velha||0)+embGanho;   // jogo da velha
  }
  var combo=R&&sc[id]>0?comboCores(antigos):0;if(combo)S.extraPts=(S.extraPts||0)+combo;   // combo de cores
  if(S.boca&&!cat.n&&sc[id]>0)S.db[S.vez][id]=true;
  S.boca=false;
  if(id==="general"&&sc[id]>0)somGeneral();else somAnota(sc[id]);
  S.guardado=[false,false,false,false,false];S.jogadas=0;S.extra=0;S.carta=null;modoItem=-1;if(R)S.rod=(S.rod||0)+1;
  S.vez=(S.vez+1)%S.jogadores;
  if(R?S.rod>=R.k:S.scores.every(completo)){
    S.fim=true;S.vez=0;
    var max=Math.max.apply(null,S.scores.map(total));
    var jaOk=classicoOk();
    if(!R&&max>lerRecorde())gravarRecorde(max);
    vendo=S.scores.map(total).indexOf(max);
    if(!R)setTimeout(somFim,700);
    if(!R&&S.jogadores===1){setTimeout(mostraPlacar,1400);try{if(!jaOk){if(max>=MIN_NOITADA){localStorage.setItem("matraq-classico-ok","70");faixaMenu=["NOITADA LIBERADA","Encare a noite na KAT4 House","o"]}else faixaMenu=["QUASE LÁ","Faça "+MIN_NOITADA+" pontos para liberar a Noitada","o"]}}catch(x){}}
  }
  else vendo=S.vez;
  ultCasa=id;
  efeitoAnotar(cat,sc[id],eraBoca&&sc[id]>0,ori,embGanho,antesPts);
  if(combo&&ori)setTimeout(function(){pop(ori.x,ori.y-58,"+"+combo+" combo de cores","f");particulas(ori.x,ori.y,26,["#5fb36a","#e8685a","#4aa3e0","#fff6dc"],{v:300})},420);
  if(semMovimento()){desenha();posAnotar();return}
  rolando=true;cenaAtiva=true;           // os dados voltam ao copo enquanto o resto da tela já mostra a nova rodada
  desenha();
  var g=geoCena(),p=planoRetorno(antigos,g);
  $("etiquetas").innerHTML="<span></span><span></span><span></span><span></span><span></span>";
  rodaCena(p.dur,function(t){aplicaDados(t,p,g)},function(){cenaAtiva=false;rolando=false;desenha();posAnotar()});
}
function posAnotar(){
  if(!R){salvaClassico();return}
  salvaRun();
  if(S.fim)fimDeFase();
  else if(S.rod===R.k-1&&pontosFase()<R.alvo){          // última rodada com a meta em aberto: avisa
    var falta=R.alvo-pontosFase();
    setTimeout(function(){if(R&&!S.fim&&S.jogadas===0){faixa("ÚLTIMA RODADA","faltam "+falta+" pontos","m");tremer(1);somDiabo()}},900);
  }
}
