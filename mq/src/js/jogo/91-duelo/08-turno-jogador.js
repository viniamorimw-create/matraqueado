

/* ---------- turno do jogador ---------- */
function espera(ms){return new Promise(function(r){setTimeout(r,ms)})}
function rapido(){return document.body.classList.contains("sf")}   // Noitada sem fim: dados e rival mais rápidos
function sorteia(){return 1+Math.floor(Math.random()*6)}
function sorteiaEu(){   // carta de dados viciados (uma rodada): 9 em 10 saem do grupo da carta (ouro: sempre)
  var c=J.carta,g=c==="par"?[2,4,6]:c==="alto"?[4,5,6]:c==="ouro"?[5,6]:null;
  if(!g)return sorteia();
  if(Math.random()<(c==="ouro"?1:0.9))return g[Math.floor(Math.random()*g.length)];
  var fora=[1,2,3,4,5,6].filter(function(x){return g.indexOf(x)<0});
  return fora[Math.floor(Math.random()*fora.length)];
}
async function rolar(){
  var f=ficha;
  if(J.vez!=="eu"||ocupado||J.lances>=maxL()||J.fim)return;
  ocupado=true;somRola();J.modo=-1;poderRouba();
  var todos=J.lances===0||J.guard.every(function(g){return !g});   // de boca: os 5 dados rolados juntos
  for(var k=0;k<5;k++){for(var i=0;i<5;i++)if(!J.guard[i])J.dados[i]=sorteiaEu();desenha(true);await espera(rapido()?60:90);if(f!==ficha)return}
  if(J.prev&&J.lances===0){J.dados=J.prev.slice();J.prev=null;balao(CFG.look===4?"Eu avisei.":"Eu disse.",null,1.6)}   // a previsão da coruja se cumpre
  if(window.TESTE_PROX){for(i=0;i<5;i++)if(!J.guard[i])J.dados[i]=window.TESTE_PROX[i]||J.dados[i];window.TESTE_PROX=null}   // modo de teste
  J.boca=todos;J.lances++;ocupado=false;desenha();
  falaJogada(J.dados,J.boca);
}
function falaJogada(d,boca){
  var s=boca?" DE BOCA!":"!";
  if(X1.pontos(9,d,boca))aviso("GENERAL"+s);else if(X1.pontos(8,d,boca))aviso("QUADRADA"+s,"p");else if(X1.pontos(7,d,boca))aviso("SEGUIDA"+s,"p");else if(X1.pontos(6,d,boca))aviso("FULL"+s,"p");
}
function valor(q,ci){                          // pontos de uma casa para quem está jogando
  var p=q==="eu"&&CFG.pontosEu?CFG.pontosEu(CATS[ci].id,J.dados,J.boca):X1.pontos(ci,J.dados,J.boca);
  if(q==="ele"&&CFG.forca&&p>0)p=Math.round(p*(1+CFG.forca));
  return p;
}
var LINHAS=[[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7,9],[2,5,8],[0,4,8],[2,4,6]];   // coluna do meio exige o General
function feitaPos(ch,k){return !!ch[CATS[ORDEM[k]].id]}
function linhasDe(sc){return LINHAS.filter(function(l){return l.every(function(k){return feitaPos(sc,k)})})}
function anota(q,ci){
  var p=valor(q,ci),k=ORDEM.indexOf(ci),v=E().velha||0,ch=J[q].ch||(J[q].ch={});J[q].sc[CATS[ci].id]=p;J[q].tot+=p;J.nova=q+CATS[ci].id;somAnota(p>0);
  if(p>0&&(ci>5||J.dados.filter(function(x){return x===ci+1}).length===5))ch[CATS[ci].id]=true;   // valor máximo: 5 dados na face (ou combinação que pontuou)
  J.velha=v&&ch[CATS[ci].id]?v*LINHAS.filter(function(l){return l.indexOf(k)>=0&&l.every(function(j){return feitaPos(ch,j)})}).length:0;   // jogo da velha
  J[q].tot+=J.velha;
  return p;
}
async function anotar(ci){
  var f=ficha;
  if(J.vez!=="eu"||ocupado||J.lances===0||J.fim||J.eu.sc[CATS[ci].id]!=null)return;
  if(ci===J.tranca){aviso("CASA TRANCADA NESTA RODADA","p");somAnota(false);return}
  ocupado=true;
  var p=anota("eu",ci),x=E().extraAoAnotar?E().extraAoAnotar(CATS[ci].id,p,J.dados.slice()):null;
  var tx=(p?"+"+p:"X")+(J.velha?" +"+J.velha+" velha!":"");
  if(x&&x.pts){J.eu.tot+=x.pts;aviso(tx+" +"+x.pts+" "+x.txt,"")}else aviso(tx,p?"":"p");
  J.dados=[0,0,0,0,0];J.guard=[false,false,false,false,false];J.lances=0;J.extra=0;J.carta=null;J.modo=-1;desenha();
  await espera(650);if(f!==ficha)return;
  if(J.primeiro==="ele"){confere();return}   // o adversário já jogou nesta rodada
  J.vez="ele";giraBomba();desenha();
  await espera(900);if(f!==ficha)return;
  vezDele();
}
