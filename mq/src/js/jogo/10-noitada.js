

/* ---------- modo survival ---------- */
// Uma run são FASES fases. Cada fase é uma cartela com RODADAS[n] rodadas e uma meta mínima: bateu, pode avançar na hora (ou seguir
// jogando para sobrar pontos) e escolhe 1 de 3 bônus sorteados numa caça-níquel; errou, a run acaba.
// Os números abaixo (rodadas, metas, taxa, raridades) foram calibrados por simulação com o cálculo exato das regras do jogo.
var FASES=5,TAXA=1,MAX_ITENS=3;   // dez/2026: Noitada curta (introdução à Noitada sem fim): Mesa 1, Rival 1, Mesa 2, Chefe 1, Black Cat
// a cartela atravessa o bloco: RODADAS = rodadas acumuladas do bloco ao fim de cada fase (0 nas fases de duelo)
var RODADAS=[10,0,10,0,0];
var INI_BLOCO={1:1,3:1},SLOT_FASES={};   // dez/2026: sem caça-níquel na Noitada (ele é uma das mesas da Noitada sem fim)
var GORJ_CASA=[3,5,10];   // prêmio das fases sem caça-níquel: bronze, prata, ouro
// prata e ouro contam os pontos feitos NESTA fase (a folga que veio da fase anterior e os pontos da caça-níquel não valem)
function precisa(){return Math.max(1,R.alvo-(R.alvoAnt||0))}
function faroPurim(){return temPerso("purim")?.25+.1*nivHab("purim"):0}
function metaVis(v){try{if(R&&!R.duelo&&R.alvo){if(v<R.alvo)return {a:R.alvo,t:"Meta da mesa"};var p=alvoPrata();if(v<p)return {a:p,t:"Meta prata"};return {a:alvoOuro(),t:"Meta ouro"}}}catch(e){}return {a:R?R.alvo:0,t:"Meta da mesa"}}
function alvoPrata(){return Math.max(R.alvo+1,(R.inicio||0)+Math.ceil(precisa()*(1+((R.semfim?SF_PRATA:MAQ_PRATA)-1)*(1-faroPurim()))*(1-.05*nivel("fregues"))))}
function alvoOuro(){return Math.max(alvoPrata()+1,(R.inicio||0)+Math.ceil(precisa()*(1+((R.semfim?SF_OURO:MAQ_OURO)-1)*(1-faroPurim()))*(1-.05*nivel("fregues"))))}
function nivelMaq(pts){return !R||!R.alvo||pts<R.alvo?-1:pts>=alvoOuro()?2:pts>=alvoPrata()?1:0}
var R=null,M=null,modoItem=-1,painelCb=[];   // R: a run (null = modo clássico) · M: efeitos das relíquias · modoItem: item esperando o dado a ser mudado
// ajuste fino da meta por fase, vindo do teste de balanceamento: o começo era fácil demais e o chefe final era mais fácil que a fase 9
var AJ_META=[1,1,1,1,1],META_MESA=[.68,.75];   // Mesa 1: meta 85 (dez/2026)   // fração do esperado de um jogador perfeito, por mesa (simrun7)   // nov/2026: início de bloco mais leve (3-4 rodadas de cartela vazia), fim de bloco mais duro
function kAnt(){return INI_BLOCO[R.fase]?0:RODADAS[R.fase-2]}   // rodadas do bloco já jogadas antes desta fase
function espBloco(n){return n>0?E3[n-1]+VELHA*LIN_ESP[n-1]:0}
function calcMeta(){   // meta = total do bloco ao fim desta fase; a maldição só pesa nos pontos esperados desta fase
  var f=R.semfim?SF_META:META_MESA[(R.fase-1)>>1]||.7,m=f*espBloco(R.k)+(R.semfim?0:TAXA*poder());   // sem fim: sem a taxa das bênçãos (a curva já cobre; com a escala ela virava parede para quem pega bênção)
  m-=COMP*custoMald()*(temPerso("lobo")?2+.5*nivHab("lobo"):1)*f*(espBloco(R.k)-espBloco(kAnt()));   // lobo-guará: dobro
  m*=AJ_META[R.fase-1]||1;
  m*=1-.02*nivel("meta");   // balcão: meta mais leve
  if(R.semfim){m*=sfEscala();if(R.metaProx)m*=R.metaProx}   // sem fim: a meta cresce a cada sala
  return Math.max(5,Math.round(m/5)*5);
}
function brutoFase(){var t=total(S.scores[0])+(S.extraPts||0),f=1+((M&&M.gor)||0);return f!==1?Math.round(t*f):t}
function pontosFase(){
  var t=brutoFase();
  if(R&&R.mald==="imposto"&&R.base!=null&&t>R.base)t=R.base+Math.round((t-R.base)*.85);   // maldição Imposto: só o que entra nesta fase
  return t+(S.velha||0)+(R?R.cred:0);
}

/* run: início, fases, fim */
function novaRun(sf){cancelaCena();fecharInicio();$("painel").hidden=true;   // Noitada (introdução): sempre com o Purim, sem seleção
  if(sf===true)escolhePerso(function(p){novaRunCom(p,true)});else novaRunCom("purim")}
function novaRunSemFim(){novaRun(true)}
function novaRunCom(perso,sf){try{if(arguments[0])localStorage.setItem("matraq-perso-ult",arguments[0])}catch(e){}
  R={v:5,semfim:!!sf,perso:perso||"purim",fase:1,k:0,relics:[],itens:[],cred:0,credProx:0,alvo:0,chefe:false,rext:false,cedo:false,estado:"jogando",slot:null,hist:[],mald:null,maldAnt:null,maldCasa:null};
  contaSt("noitadas");R.fichas=0;
  (function(){var nb=nivel("benc"),com=BONUS.filter(function(b){return b.t==="rel"&&b.r==="c"&&R.relics.indexOf(b.id)<0});
    for(var k=0;k<nb&&com.length;k++){var j=Math.floor(Math.random()*com.length);R.relics.push(com[j].id);com.splice(j,1)}
    if(nivel("item")){var its=BONUS.filter(function(b){return b.t==="item"&&(b.r==="c"||b.r==="i")});R.itens.push(its[Math.floor(Math.random()*its.length)].id)}})();
  if(R.perso==="onca"){var raras=BONUS.filter(function(b){return b.t==="rel"&&b.r==="r"});R.relics.push(raras[Math.floor(Math.random()*raras.length)].id);if(nivHab("onca")>=1){var ii=BONUS.filter(function(b){return b.t==="item"&&b.r==="i"});if(ii.length)R.itens.push(ii[Math.floor(Math.random()*ii.length)].id)}}   // onça: começa com uma bênção rara
  if(R.semfim)sfInicia();else{FASES=5;R.fase=1}
  recalcMods();comecaFase(true);
}
function marcaIni(){if(R&&!R.ini&&R.fase===(R.semfim?SF_OFF+1:1))R.ini=R.relics.concat(R.itens)}
function comecaFase(mostra){if(R.semfim&&!R.salas[R.fase]){sfPortas();return}marcaIni();
  R.chefe=!!CHEFES[R.fase];R.k=RODADAS[R.fase-1];R.duelo=DUELOS[R.fase]?{res:null}:null;
  var novo=!S||R.duelo||INI_BLOCO[R.fase];
  if(novo)S=novoEstado(1,[]);
  else{S.fim=false;S.vez=0;S.boca=false;S.guardado=[false,false,false,false,false];S.jogadas=0;S.extra=0;S.carta=null}
  if(!R.duelo&&nivel("sorte"))S.extra=(S.extra||0)+nivel("sorte");   // balcão: copo da sorte
  if(R.duelo){R.mald=null;R.maldCasa=null}
  else if(INI_BLOCO[R.fase]||(R.fase>=FASE_MALD&&R.maldMesa!==etapa(R.fase).mesa)){R.maldMesa=etapa(R.fase).mesa;R.mald=sorteiaMald();if(R.mald)R.maldUlt=R.mald;var tv=trancaveis();R.maldCasa=R.mald==="casa"?tv[Math.floor(Math.random()*tv.length)]:null}   // maldição da mesa
  R.cred=novo?R.credProx:(R.cred||0)+R.credProx;R.credProx=0;if(novo&&!R.duelo)R.cred+=3*nivel("gorj");   // balcão: couvertR.base=R.duelo?null:brutoFase();
  var aAnt=novo?0:(R.alvo||0);R.alvo=R.duelo?0:calcMeta();R.alvoAnt=aAnt;R.inicio=R.duelo?0:pontosFase();R.rext=false;R.lingua=false;R.lingN=0;modoLing=false;R.estado=R.duelo?"duelo":"jogando";R.slot=null;
  if(R.semfim&&!R.duelo){R.metaProx=0;R.combo=0}vendo=0;modoItem=-1;guardaInicioFase();
  desenha();salvaRun();
  if(mostra)abrePainelFase();
}
function abrePainelFase(){
  if(R.duelo){abrePainelDuelo();return}
  var m=R.mald&&MALD[R.mald],et=etapa(R.fase),iniMesa=!!INI_BLOCO[R.fase],l=R.semfim?[]:[mapaNoite(R.fase)];
  abrePainel("Mesa "+et.mesa,l,[{txt:iniMesa?"SENTAR NA MESA":"CONTINUAR",cb:function(){
    faixa(iniMesa?"MESA "+et.mesa:"CONFERÊNCIA "+et.conf,iniMesa?"":"até a rodada "+R.k);tremer(1);
    if(m&&iniMesa)setTimeout(function(){if(!R)return;faixa(m.nome.toUpperCase(),"","m");clarao("#4a0c0c");tremer(2);somDiabo()},1250);
  }}]);
}
var cenaN=false;
function cenaNoite(){   // anima a mesa vazia (X1UI.pintaVazia, no bloco do X1) enquanto a noitada está na tela
  var c=$("cena-n");c.hidden=false;
  if(!cenaN&&typeof X1UI!=="undefined"&&X1UI&&X1UI.pintaVazia){
    cenaN=true;
    (function quadro(now){if(c.hidden){cenaN=false;return}X1UI.pintaVazia(c,now/1000);requestAnimationFrame(quadro)})(performance.now());
  }
}
function fimDeFase(){
  var pts=pontosFase();
  if(!R.hist.length||R.hist[R.hist.length-1].f!==R.fase)R.hist.push({f:R.fase,pts:pts,alvo:R.alvo});
  setTimeout(function(){
    if(!R)return;
    if(pts<R.alvo){encerraRun(false,pts);return}
    if(R.semfim)sfRecompensa(sfMedalha(pts));   // recompensa da mesa (uma vez só)
    if(false){faixa("+"+cxg+" NO CAIXA","","o")}
    if(R.fichaFase!==R.fase){R.fichaFase=R.fase;ganhaFichas(3);contaSt("fases")}
   // mesa vencida: 3 fichas
    if(R.fase>=FASES)encerraRun(true,pts);
    else if(SLOT_FASES[R.fase])abrirSlot(false);
    else passaFase(pts);
  },600);
}
function passaFase(pts){
  if(R.estado!=="passou"){var nv=Math.max(0,nivelMaq(pts));R.gorjNv=nv;R.gorjCasa=GORJ_CASA[nv]+2*nivel("gorj");R.credProx=(R.credProx||0)+R.gorjCasa}
  if(R.semfim){R.estado="passou";salvaRun();abrePainel("Mesa "+sfM()+" vencida!",['<span class="pn-meta"><b>'+pts+'</b> de '+R.alvo+'</span>',R.recTxt||"",R.gorjCasa?"Gorjeta da casa: <b>+"+R.gorjCasa+"</b> na próxima.":"",sfLinha()].filter(Boolean),
    [{txt:"CONTINUAR",cb:function(){if(!R)return;R.fase++;comecaFase(true)}}]);return}
  R.estado="passou";salvaRun();
  var du=DUELOS[R.fase+1],gj=R.gorjCasa||0,et=etapa(R.fase);
  abrePainel(et.conf>=et.n?"Mesa "+et.mesa+" fechada":"Conferência "+et.conf+" ok",['<span class="pn-meta"><b>'+pts+'</b> de '+R.alvo+'</span>',
    gj?"Gorjeta da casa: <b>+"+gj+"</b> na próxima.":"",du?"Agora: duelo com <b>"+du.nome+"</b>.":""].filter(Boolean),
    [{txt:"CONTINUAR",cb:function(){if(!R)return;R.fase++;comecaFase(true)}}]);
}
function pontosEtapa(h){return h.pts+(h.pts>=h.alvo?h.pts-h.alvo:0)}   // cartela inteira + sobra (acima da meta / vantagem sobre o rival) conta em dobro
function pontosNoite(){var t=0;if(!R)return 0;(R.hist||[]).forEach(function(h){t+=pontosEtapa(h)});return t+(R.bcBonus?BONUS_BC:0)}
function encerraRun(venceu,pts){
  if(venceu&&R&&!R.semfim&&!R.viuCena&&window.MQCena){R.viuCena=1;MQCena("cutscene-gato.html",function(){encerraRun(venceu,pts)});return}   // cena: a verdadeira KAT4 House
  if(!venceu&&R&&R.semfim&&R.vidas>1&&sfPerdeVida())return;
  if(!venceu&&usaSegundaChance()){somAnota(0);clarao("#4a0c0c");tremer(2);return}
  if(venceu){ganhaFichas(10);contaSt("vitorias")}
  var feitas=venceu?FASES:R.fase-1;
  R.estado="fim";if(venceu)R.bcBonus=1;
  var noite=pontosNoite(),recAnt=recorde(),novoRec=noite>recAnt;
  try{if(novoRec&&R.semfim)localStorage.setItem(RECORDE_K,String(noite))}catch(e){}
  try{if(!R.semfim&&feitas>melhor())localStorage.setItem("matraq-melhor-v7",String(feitas))}catch(e){}
  limpaRun();
  if(venceu){somFim();clarao("#e3b341");chuva(OURO,160);setTimeout(function(){chuva(OURO,120)},500)}
  else{somAnota(0);clarao("#4a0c0c");tremer(3)}
  var du=R.duelo&&R.duelo.res,D=DUELOS[R.fase],jaSF=semFimLiberado(),libs=venceu?liberaTudo():[];if(venceu&&!R.semfim&&!jaSF)faixaMenu=["NOITADA SEM FIM LIBERADA","a verdadeira KAT4 House","o",3600];
  abrePainel(venceu?(R.semfim?"Jornada completa!":"Noitada completa!"):R.semfim?"A noite acabou":"Noitada encerrada",[
    libs.length?'<b style="color:#e3b341">Liberados: Noitada sem fim e '+libs.join(", ")+'!</b>':"",
    venceu?'<span class="pn-meta">Você venceu o <b>Black Cat</b>!</span>':
      du?'<span class="pn-meta"><b>'+du.eu+'</b> × '+du.ele+'</span>'+(du.bomba?"A garrafa estourou na sua cara.":D.nome+" venceu."):
      '<span class="pn-meta"><b>'+pts+'</b> de '+R.alvo+'</span>Faltaram '+(R.alvo-pts)+'.',
    R.semfim&&'Pontos da noite: <b style="font-size:1.35em;color:#8a1414">'+noite.toLocaleString("pt-BR")+'</b>'+(novoRec?' <b style="color:#a8560e">· Novo recorde!</b>':'<span class="pn-pouco">Recorde: '+recAnt.toLocaleString("pt-BR")+'</span>'),
    "Chegou até: <b>"+(R.semfim?"Mesa "+sfM()+" de "+SF_MESAS:melhorTxt(feitas))+"</b>",
    R.semfim&&'<b style="color:#c98a1a">+'+(R.fichas||0)+' fichas</b> <span class="pn-pouco">(total '+lerSave().fichas+')</span>'].filter(Boolean),
    [{txt:"NOVA NOITADA",cb:R.semfim?novaRunSemFim:novaRun},{txt:"MENU",cls:"opc",cb:function(){abrirInicio(false)}}]);
}
function etapa(f){
  if(R&&R.semfim){var sf=R.salas&&R.salas[f]||{sala:R.sala};return sf.rival?{duelo:true,j:1,nome:sf.rival.nome,curto:sf.rival.nome}:{duelo:false,mesa:sf.mesa||sfM(),conf:1,n:1,curto:"Mesa "+(sf.mesa||sfM())}}
  if(DUELOS[f]){var j=DU_ORD.indexOf(f);return {duelo:true,j:j+1,nome:DUELOS[f].nome,curto:DUELOS[f].nome}}
  var m=(f+1)>>1;return {duelo:false,mesa:m,conf:1,n:1,curto:"Mesa "+m};
}
function etapaTxt(f){var e=etapa(f);return e.duelo?"Duelo com "+e.nome:"Mesa "+e.mesa}
function melhorTxt(feitas){if(feitas>=FASES)return "noitada vencida";var e=etapa(feitas+1);return e.duelo?"duelo com "+e.nome:"Mesa "+e.mesa}
function mapaNoite(f){if(R&&R.semfim)return sfLinha();   // as 5 paradas com ícones (arte em ui_arte.json, CSS do patch_ui)
  var paradas=[{f:[1],t:"Mesa 1",ic:"mesa1"},{f:[2],t:DUELOS[2].nome,ic:"duelo1"},{f:[3],t:"Mesa 2",ic:"mesa2"},{f:[4],t:DUELOS[4].nome,ic:"chefe"},{f:[5],t:DUELOS[5].nome,ic:"gato"}];
  return '<span class="mapa" role="img" aria-label="Mapa da noitada">'+paradas.map(function(p,k){var ag=p.f.indexOf(f)>=0,ok=p.f[p.f.length-1]<f;
    return (k?'<b class="mp-seta"></b>':'')+'<i class="mp'+(ag?' ag':ok?' ok':'')+'" title="'+p.t+'" style="background-image:var(--mp-'+p.ic+')"></i>'}).join("")+'</span>';
}
