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
    if(!R&&max>lerRecorde())gravarRecorde(max);
    vendo=S.scores.map(total).indexOf(max);
    if(!R)setTimeout(somFim,700);
    if(!R&&S.jogadores===1)setTimeout(mostraPlacar,1400);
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
var nIni=1,podeFechar=false;
function pintaInicio(){
  $("ini-n").textContent=nIni;$("ini-linha2").hidden=nIni<2;$("ini-rot1").textContent=nIni<2?"Nome":"Nome 1";$("ini-nome1").placeholder=nIni<2?"Você":"Jogador 1";$("ini-menos").disabled=nIni<=1;$("ini-mais").disabled=nIni>=2;
  $("ini-som-v").textContent=mudo?"desligado":"ligado";
  $("ini-fx-v").textContent=fxOff?"desligados":"ligados";
}
function pintaPerfilInicio(){var d=lerSave(),l1=document.getElementById("nt-l1"),l2=document.getElementById("nt-l2");if(!l1)return;l1.textContent="Encare a noite na KAT4 House";l2.textContent="";return;
  if(!d.st.noitadas){l1.textContent="3 mesas e 4 duelos";l2.textContent="até o Black Cat";return}
  var rc=recorde();l1.textContent=(d.nome||"Jogador")+" • "+d.fichas+" Fichas";
  l2.textContent=""}
function abrirInicio(cont,soMenu){pintaPerfilInicio();   // soMenu: só Som, Efeitos, Regras e Voltar ao jogo (botão Menu); sem ele, a tela inicial completa (botão Sair)
  nIni=1;$("inicio").classList.toggle("so-menu",!!soMenu);$("inicio").classList.remove("cfg");$("ini-voltar").textContent=soMenu?"VOLTAR AO JOGO":"VOLTAR";
  var nm=(S&&S.nomes&&S.nomes.length)?S.nomes:lerNomes();
  $("ini-nome1").value=nm[0]||"";$("ini-nome2").value=nm[1]||"";podeFechar=!!cont;pintaInicio();pintaCont();
  $("inicio").hidden=false;$(soMenu?"ini-voltar":"ini-comecar").focus();
}
function fecharInicio(){$("inicio").hidden=true;$("regras").hidden=true}
function alternaSom(){mudo=!mudo;try{localStorage.setItem("general5-mudo",mudo?"1":"0")}catch(e){}pintaInicio();if(!mudo)somFica(true)}
function lerNomes(){try{return JSON.parse(localStorage.getItem("general5-nomes"))||[]}catch(e){return []}}
$("ini-comecar").addEventListener("click",function(){
  var nomes=[$("ini-nome1").value.trim().slice(0,12)];if(nIni>1)nomes.push($("ini-nome2").value.trim().slice(0,12));
  try{localStorage.setItem("general5-nomes",JSON.stringify(nomes))}catch(e){}
  cancelaCena();R=null;recalcMods();modoItem=-1;S=novoEstado(nIni,nomes);vendo=0;fecharInicio();desenha();window.scrollTo(0,0);somFica(true)});
$("ini-menos").addEventListener("click",function(){if(nIni>1)nIni--;pintaInicio()});
$("ini-mais").addEventListener("click",function(){if(nIni<2)nIni++;pintaInicio()});
$("ini-som").addEventListener("click",function(){alternaSom()});
$("ini-fx").addEventListener("click",function(){
  fxOff=!fxOff;try{localStorage.setItem("general5-fx",fxOff?"0":"1")}catch(e){}
  pintaInicio();if(S)desenha();
  if(!fxOff){var o=centro(this);particulas(o.x,o.y,30,OURO);tremer(1)}
});
$("ini-regras").addEventListener("click",function(){$("regras").hidden=false;$("regras").scrollTop=0;$("regras-voltar").focus({preventScroll:true})});
$("regras-voltar").addEventListener("click",function(){$("regras").hidden=true;$("ini-regras").focus()});

$("btn-rolar").addEventListener("click",rolar);
$("btn-copo").addEventListener("click",function(){
  if(rolando)return;
  var b=this;somCopo();b.classList.remove("balanco");void b.offsetWidth;b.classList.add("balanco");
  setTimeout(function(){b.classList.remove("balanco")},520);
});
$("placas").addEventListener("click",function(e){if(e.target.closest("#btn-mald")&&R&&!rolando){painelMald();return}var b=e.target.closest("[data-j]");if(b&&!rolando){vendo=+b.getAttribute("data-j");desenha()}});
$("btn-novo").addEventListener("click",function(){abrirInicio(true,true)});
$("btn-sair").addEventListener("click",function(){abrirInicio(true,false)});
$("ini-voltar").addEventListener("click",function(){
  var ini=$("inicio");
  if(ini.classList.contains("cfg")){ini.classList.remove("cfg");$("ini-cfg").focus()}   // veio da tela inicial: volta para ela
  else fecharInicio();                                                                  // veio do botão Menu: volta ao jogo
});
$("ini-cfg").addEventListener("click",function(){$("inicio").classList.add("cfg");$("ini-voltar").textContent="VOLTAR";somFica(true);$("ini-voltar").focus()});
$("dados").addEventListener("click",function(e){var b=e.target.closest("[data-i]");if(!b)return;if(modoLing&&R&&!rolando){linguaDado(+b.getAttribute("data-i"));return}if(modoItem>=0&&R&&!rolando){escolheDado(+b.getAttribute("data-i"));return}guardar(+b.getAttribute("data-i"))});
$("tabela").addEventListener("click",function(e){var b=e.target.closest("[data-cat]");if(b)anotar(b.getAttribute("data-cat"))});
document.addEventListener("keydown",function(e){
  if(e.key!=="Escape")return;
  if(!$("tuto").hidden){fecharTuto();return}
  if(!$("regras").hidden)$("regras").hidden=true;
  else if(podeFechar)fecharInicio();
});

