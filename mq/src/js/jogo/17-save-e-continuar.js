
function lerRecorde(){try{return parseInt(localStorage.getItem("general5-recorde-v4"),10)||0}catch(e){return 0}}
function gravarRecorde(v){try{localStorage.setItem("general5-recorde-v4",String(v))}catch(e){}}
/* TOP 5 do Clássico (quadro-negro do menu): [{p:pontos,d:"dd/mm"}] */
var TOP5_K="matraq-top5-v1";
function lerTop5(){var l=null;try{l=JSON.parse(localStorage.getItem(TOP5_K))}catch(e){}
  if(!Array.isArray(l)){l=[];var r=lerRecorde();if(r>0)l.push({p:r,d:""})}return l.slice(0,5)}
function entraTop5(p){   // devolve a posição (1-5) ou 0
  if(!(p>0))return 0;var l=lerTop5(),d=new Date(),dt=("0"+d.getDate()).slice(-2)+"/"+("0"+(d.getMonth()+1)).slice(-2),it={p:p,d:dt,n:1,k:sigla()};
  l.forEach(function(x){delete x.n});l.push(it);l.sort(function(a,b){return b.p-a.p});l=l.slice(0,5);var pos=l.indexOf(it)+1;
  try{localStorage.setItem(TOP5_K,JSON.stringify(l))}catch(e){}pintaTop5();return pos}
function sigla(){var n=(lerNomes()[0]||"").normalize("NFD").replace(/[^A-Za-z]/g,"").toUpperCase();return (n+"---").slice(0,3)}   // 3 primeiras letras do nome do slot
function pintaTop5(){var el=document.getElementById("ini-top5");if(!el)return;var l=lerTop5(),h="";
  for(var i=0;i<5;i++)h+='<li'+(l[i]&&l[i].n?' class="novo"':'')+'><i>'+(i+1)+'.</i>'+(l[i]?'<b>'+(l[i].d||'--/--')+'</b><span>'+l[i].p+'</span>':'<b>--/--</b><span>---</span>')+'</li>';el.innerHTML=h}
var RECORDE_K="matraq-recorde-v1",BONUS_BC=100;
function recorde(){try{return parseInt(localStorage.getItem(RECORDE_K),10)||0}catch(e){return 0}}
function melhor(){try{return parseInt(localStorage.getItem("matraq-melhor-v7"),10)||0}catch(e){return 0}}
/* salvar e retomar a run (localStorage) */
function salvaRun(){if(!R)return;try{localStorage.setItem("general5-run-v2",JSON.stringify({R:R,S:S}))}catch(e){}marca("s")}
function lerRun(){try{var d=JSON.parse(localStorage.getItem("general5-run-v2"));return d&&d.R&&d.R.v===5&&d.R.fase&&valido(d.S)&&!(d.R.semfim&&d.R.jornada!==SF_JORNADA)?d:null}catch(e){return null}}   // sem fim antiga (noites de 12 salas) não é compatível com a jornada de 50 mesas
function limpaRun(){try{localStorage.removeItem("general5-run-v2")}catch(e){}}
function retomarRun(){
  var d=lerRun();if(!d)return;
  cancelaCena();R=d.R;S=d.S;R.itens=(R.itens||[]).filter(function(id){return bonusPor(id)});if(R.slot&&R.slot.ids)R.slot.ids=R.slot.ids.filter(function(id){return bonusPor(id)});if(S)S.carta=null;sfAplicaTudo();recalcMods();modoItem=-1;vendo=0;fecharInicio();desenha();marca("s");
  if(R.semfim&&sfRetoma())return;
  if(R.estado==="slot"&&R.slot)abrirSlot(true);
  else if(R.estado==="entre")comecaFase(true);
  else if(R.estado==="duelo")abrePainelDuelo();
  else if(R.estado==="passou")passaFase(pontosFase());
  else if(S.fim)fimDeFase();
}

/* partida clássica salva, e qual foi a última partida em aberto (é a que o "Continuar partida" do menu oferece) */
function marca(m){try{localStorage.setItem("general5-ultimo",m)}catch(e){}}
function comecou(d){return d.jogadas>0||d.scores.some(function(sc){return Object.keys(sc).length>0})}
function salvaClassico(){
  if(R||!S)return;
  try{
    if(S.fim||!comecou(S))localStorage.removeItem("general5-classico-v1");
    else{localStorage.setItem("general5-classico-v1",JSON.stringify(S));marca("c")}
  }catch(e){}
}
function lerClassico(){
  try{var d=JSON.parse(localStorage.getItem("general5-classico-v1"));return valido(d)&&Array.isArray(d.db)&&!d.fim&&!d.scores.every(completo)?d:null}catch(e){return null}
}
function naMemoria(){return R?(R.estado!=="fim"?"s":null):(S&&!S.fim&&comecou(S)?"c":null)}   // partida em aberto carregada agora
// a última partida em aberto: {m:"s" ou "c", d: o que está salvo (null = só na memória)}
function ultima(){
  var u=null,s=lerRun(),c=lerClassico(),mem=naMemoria();
  try{u=localStorage.getItem("general5-ultimo")}catch(e){}
  if(s&&s.R.estado==="fim")s=null;
  if(u==="c"&&c)return {m:"c",d:c};
  if(u==="s"&&s)return {m:"s",d:s};
  if(mem)return {m:mem,d:null};
  if(s)return {m:"s",d:s};
  if(c)return {m:"c",d:c};
  return null;
}
function continuar(){
  var u=ultima();if(!u)return;
  if(u.m==="s"){retomarRun();return}                               // noitada: retoma do que está salvo (reabre duelo ou caça-níquel)
  if(u.m===naMemoria()||!u.d){marca(u.m);fecharInicio();return}   // já está aberta: só fecha o menu
  cancelaCena();R=null;recalcMods();modoItem=-1;S=u.d;if(!Array.isArray(S.nomes))S.nomes=[];vendo=S.vez;fecharInicio();desenha();marca("c");
}
function pintaCont(){
  var u=ultima(),b=$("ini-cont"),t,r,d,n=0;
  b.hidden=!u;if(!u)return;b.querySelector(".ini-txt>span").textContent=u.m==="s"?"Continuar noitada":"Continuar clássico";
  if(u.m==="s"){r=u.m===naMemoria()?R:u.d.R;t=r.semfim?"Sem fim · mesa "+(r.mesa||1)+" de 50":"Noitada · "+etapaTxt(r.fase)}
  else{
    d=u.m===naMemoria()?S:u.d;
    CATS.forEach(function(c){if(d.scores[d.vez][c.id]!=null)n++});
    t="Clássico · rodada "+Math.min(n+1,CATS.length)+" de "+CATS.length+(d.jogadores>1?" · 2 jogadores":"");
  }
  $("ini-cont-d").textContent=t;
}
$("slot").addEventListener("scroll",setaSlot);

/* tela inicial */
function iniciaNoitada(sf){
  var d=lerRun();
  if(d&&d.R.estado!=="fim"){
    abrePainel("Noitada em aberto",["Já existe uma noitada salva ("+etapaTxt(d.R.fase)+"). Começar outra apaga a anterior."],
      [{txt:"CONTINUAR NOITADA",cb:retomarRun},
       {txt:"APAGAR E COMEÇAR",cls:"opc",cb:function(){cancelaCena();fecharInicio();novaRun(sf)}},{txt:"VOLTAR",cls:"opc"}]);
    return;
  }
  cancelaCena();fecharInicio();novaRun(sf);
}
$("ini-survival").addEventListener("click",function(){iniciaNoitada(false)});
$("ini-cont").addEventListener("click",continuar);$("ini-tuton").addEventListener("click",function(){abrirTutoNoite(null)});
