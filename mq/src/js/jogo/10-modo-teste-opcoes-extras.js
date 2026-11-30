/* ---------- modo teste: opções extras ---------- */
if(typeof TESTE!=="undefined"&&TESTE){
  var _tAbre=testeAbre;
  testeAbre=function(){_tAbre();
    var sec=function(t,itens,nota){return '<h3>'+t+'</h3><div class="gr">'+itens.map(function(x){return '<button type="button" data-t2="'+x[0]+'">'+x[1]+'</button>'}).join("")+'</div>'+(nota?'<small>'+nota+'</small>':'')};
    var h=sec("Duelo (use durante um duelo)",[["d_quaseele","Rival quase estourando"],["d_quaseeu","Eu quase estourando"],["d_press10","+10 pressão"],["d_press30","+30 pressão"],
      ["d_eu20","Eu +20"],["d_ele20","Rival +20"],["d_eu-20","Eu −20"],["d_ele-20","Rival −20"],["d_zera","Zerar placar"],["d_inv","Inverter placar (gira)"],
      ["d_rod1","Rodada 1"],["d_rod5","Rodada 5"],["d_ult","Última rodada"],["d_tent","Repor tentativas"],["d_queda","Ver queda do rival"],["d_plat","Plateia toda assistindo"],
      ["d_estele","Estourar no rival"],["d_esteu","Estourar em mim"]],"Ganhar/perder agora também estão em Ações.");
    h+=sec("Mesa",[["m_reset","Resetar mesa"],["m_p10","+10 pontos"],["m_p100","+100 pontos"],["m_m50","−50 pontos"],["m_meta","Bater a meta agora"],["m_ouro","Ir para o ouro"],
      ["m_rod9","Ir para a rodada 10"],["m_fim","Encerrar a mesa"],["m_tent","Repor tentativas"],["m_quina","Preencher quase tudo"]]);
    h+=sec("Maldição",[["x_nenhuma","Sem maldição"]].concat(Object.keys(MALD).map(function(k){return ["x_"+k,MALD[k].nome]})),"Aplica na mesa atual.");
    h+=sec("Run e personagem",[["r_nova","Nova noitada"],["r_vencer","Vencer a noitada"],["r_perder","Perder a noitada"],["r_noite500","Pontos da noite +500"],["r_rec0","Zerar recorde"],["r_rec9","Recorde 9.999"],
      ["r_itens","Encher itens"],["r_semitens","Limpar itens"],["r_capi","Virar capivara"],["r_tama","Virar tamanduá"],["r_arara","Virar arara"],["r_lobo","Virar lobo"],["r_onca","Virar onça"]]);
    h+=sec("Perfil e Balcão",[["s_f100","+100 fichas"],["s_f0","Zerar fichas"],["s_lib","Liberar todos personagens"],["s_trava","Travar lobo e onça"],["s_max","Balcão no máximo"],["s_zera","Balcão do zero"],["s_balcao","Abrir Balcão"]]);
    h+=sec("Visual e som",[["v_faixa","Faixa de teste"],["v_diabo","Efeito 666"],["v_mus","Ligar/desligar música"],["v_amb","Ligar/desligar ambiente"],["v_lento","Recarregar em câmera lenta"],["v_tudo","Apagar todo o save"]]);
    document.getElementById("tst").insertAdjacentHTML("beforeend",h);
  };
  document.getElementById("tst-bt").onclick=testeAbre;
  var _x1=function(){return window.X1DBG};
  document.addEventListener("click",function(e){
    var b=e.target.closest&&e.target.closest("[data-t2]");if(!b)return;
    var a=b.getAttribute("data-t2"),X=_x1(),fecha=true,msg="";
    try{
    if(a.indexOf("d_")===0){if(!X||!document.getElementById("x1")||document.getElementById("x1").hidden){msg="Abra um duelo primeiro.";fecha=false}else{
      ({d_quaseele:function(){X.quase("ele")},d_quaseeu:function(){X.quase("eu")},d_press10:function(){X.pressao(10)},d_press30:function(){X.pressao(30)},
        d_eu20:function(){X.eu(20)},d_ele20:function(){X.ele(20)},"d_eu-20":function(){X.eu(-20)},"d_ele-20":function(){X.ele(-20)},d_zera:X.zera,d_inv:X.giro,
        d_rod1:function(){X.rodada(0)},d_rod5:function(){X.rodada(4)},d_ult:X.ultima,d_tent:X.tentativas,d_queda:X.queda,d_plat:X.plateia,
        d_estele:function(){X.boom("ele")},d_esteu:function(){X.boom("eu")}})[a]()}}
    else if(a.indexOf("m_")===0){if(!R||!S||R.duelo){msg="Abra uma mesa primeiro.";fecha=false}else{
      if(a==="m_reset"){testeFase(R.fase);return}
      if(a==="m_p10")S.extraPts=(S.extraPts||0)+10;
      if(a==="m_p100")S.extraPts=(S.extraPts||0)+100;
      if(a==="m_m50")S.extraPts=(S.extraPts||0)-50;
      if(a==="m_meta")S.extraPts=(S.extraPts||0)+Math.max(0,R.alvo-pontosFase());
      if(a==="m_ouro")S.extraPts=(S.extraPts||0)+Math.max(0,Math.ceil(R.alvo*1.6)-pontosFase());
      if(a==="m_tent"){S.jogadas=0;}
      if(a==="m_rod9"||a==="m_quina"){var livres=ORDEM.filter(function(id){return S.scores[0][id]==null&&id!==R.maldCasa});var deixa=a==="m_rod9"?1:2;
        while(livres.length>deixa){var id=livres.shift(),c=CATS.filter(function(x){return x.id===id})[0],d=[0,0,0,0,0].map(function(){return 1+Math.floor(Math.random()*6)});S.scores[0][id]=pontos(c,d,false);S.rod=(S.rod||0)+1}}
      if(a==="m_fim"){fimDeFase();document.getElementById("tst").hidden=true;return}
      desenha();salvaRun()}}
    else if(a.indexOf("x_")===0){if(!R||R.duelo){msg="Abra uma mesa primeiro.";fecha=false}else{var k=a.slice(2);R.mald=k==="nenhuma"?null:k;R.maldCasa=k==="casa"?trancaveis()[0]:null;recalcMods&&recalcMods();desenha();salvaRun()}}
    else if(a.indexOf("r_")===0){
      if(a==="r_nova"){novaRunCom(R&&R.perso||"capivara");document.getElementById("tst").hidden=true;return}
      if(!R){msg="Comece uma noitada primeiro.";fecha=false}
      else if(a==="r_vencer")encerraRun(true,0);
      else if(a==="r_perder"){R.segunda=1;encerraRun(false,0)}
      else if(a==="r_noite500"){R.hist.push({f:R.fase,pts:500,alvo:500});desenha()}
      else if(a==="r_itens"){var its=BONUS.filter(function(x){return x.t==="item"});R.itens=its.slice(0,3).map(function(x){return x.id});desenha();salvaRun()}
      else if(a==="r_semitens"){R.itens=[];desenha();salvaRun()}
      else {var pid={r_capi:"capivara",r_tama:"tamandua",r_arara:"arara",r_lobo:"lobo",r_onca:"onca"}[a];if(pid){R.perso=pid;recalcMods&&recalcMods();desenha();salvaRun()}}
      if(a==="r_rec0"||a==="r_rec9"){localStorage.setItem(RECORDE_K,a==="r_rec0"?"0":"9999");msg="Recorde alterado.";fecha=false}}
    else if(a.indexOf("s_")===0){var d=lerSave();
      if(a==="s_f100")d.fichas=(d.fichas||0)+100;if(a==="s_f0")d.fichas=0;
      if(a==="s_max"){d.nv=d.nv||{};Object.keys(UPG).forEach(function(k){d.nv[k]=(UPG[k].max||UPG[k].preco&&UPG[k].preco.length)||5})}
      if(a==="s_zera")d.nv={};
      gravaSave(d);
      if(a==="s_lib")localStorage.setItem("matraq-perso-v1",JSON.stringify({capivara:1,tamandua:1,arara:1,lobo:1,onca:1}));
      if(a==="s_trava")localStorage.setItem("matraq-perso-v1",JSON.stringify({capivara:1,tamandua:1,arara:1}));
      if(a==="s_balcao"){document.getElementById("tst").hidden=true;abreBalcao();return}
      try{pintaPerfilInicio()}catch(_){}msg="Feito.";fecha=false}
    else if(a.indexOf("v_")===0){
      if(a==="v_faixa")faixa("TESTE","faixa de teste","o");
      if(a==="v_diabo")diabo();
      if(a==="v_mus"){var bm=document.getElementById("ini-mus");bm&&bm.click()}
      if(a==="v_amb"){var ba=document.getElementById("ini-amb");ba&&ba.click()}
      if(a==="v_lento"){location.href=location.pathname+"?teste&lento=3";return}
      if(a==="v_tudo"){if(confirm("Apagar todo o save?")){Object.keys(localStorage).filter(function(k){return /^(matraq|general5)/.test(k)}).forEach(function(k){localStorage.removeItem(k)});location.reload()}return}}
    }catch(err){msg="Erro: "+err.message;fecha=false}
    if(msg){b.textContent=msg;setTimeout(function(){testeAbre()},1200)}
    if(fecha)document.getElementById("tst").hidden=true;
  },true);
}
/* salvar e retomar a run (localStorage) */
function salvaRun(){if(!R)return;try{localStorage.setItem("general5-run-v2",JSON.stringify({R:R,S:S}))}catch(e){}marca("s")}
function lerRun(){try{var d=JSON.parse(localStorage.getItem("general5-run-v2"));return d&&d.R&&d.R.v===4&&d.R.fase&&valido(d.S)?d:null}catch(e){return null}}
function limpaRun(){try{localStorage.removeItem("general5-run-v2")}catch(e){}}
function retomarRun(){
  var d=lerRun();if(!d)return;
  cancelaCena();R=d.R;S=d.S;recalcMods();modoItem=-1;vendo=0;fecharInicio();desenha();marca("s");
  if(R.estado==="slot"&&R.slot)abrirSlot(true);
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
  if(u.m==="s"){r=u.m===naMemoria()?R:u.d.R;t="Noitada · "+etapaTxt(r.fase)}
  else{
    d=u.m===naMemoria()?S:u.d;
    CATS.forEach(function(c){if(d.scores[d.vez][c.id]!=null)n++});
    t="Clássico · rodada "+Math.min(n+1,CATS.length)+" de "+CATS.length+(d.jogadores>1?" · 2 jogadores":"");
  }
  $("ini-cont-d").textContent=t;
}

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

/* bônus, cartas e itens na mesa */
function desenhaBonus(){
  var el=$("bonus");el.hidden=!R;if(!R)return;
  $("btn-bonus").textContent="Bônus "+R.relics.length;
  var h="",i,b;
  for(i=0;i<MAX_ITENS;i++){
    b=R.itens[i]?bonusPor(R.itens[i]):null;
    h+=b?'<button type="button" class="slot b4 px'+(modoItem===i?' ativo':'')+'" data-it="'+i+'" aria-label="Item: '+b.nome+'" style="--rar:'+RAR_COR[b.r]+'">'+b.curto+'</button>':'<span class="slot b4 vazio px">Vazio</span>';
  }
  if(M&&M.rolext)h+='<button type="button" class="slot px rext'+(R.rext?' vazio':'')+'" data-rext="1" aria-label="Rolamento extra da mesa">+1/F</button>';
  var pp=persoPor(R.perso)||PERSOS[0];
  if(temPerso("tamandua"))h+='<button type="button" class="slot b4 hab px'+(R.lingua?' usado':'')+(modoLing?' ativo':'')+'" data-ling="1" aria-label="Língua comprida">Língua</button>';
  else h+='<button type="button" class="slot b4 hab px" data-hab="1" aria-label="Habilidade: '+pp.poder+'">'+({capivara:"Calma",arara:"Olho vivo",lobo:"Notívago",onca:"Rainha",purim:"Faro"}[pp.id]||pp.poder)+'</button>';
  $("slots").innerHTML=h;
}
$("btn-bonus").addEventListener("click",function(){
  var l=R.relics.map(function(id){var b=bonusPor(id);return '<b style="color:'+(b.r==="c"?"#7a6a40":RAR_COR[b.r])+'">'+b.nome+'</b>: '+b.desc});
  if(!l.length)l=["Nenhum bônus ainda. A caça-níquel oferece três a cada mesa e duelo vencidos e você escolhe um."];
  var pp=persoPor(R.perso);if(pp)l.unshift('<b>'+pp.nome+'</b> · '+pp.poder+': '+pp.desc);
  abrePainel("Seus bônus",l,[{txt:"FECHAR"}]);
});
$("slots").addEventListener("click",function(e){
  var b=e.target.closest("[data-it],[data-rext],[data-ling],[data-hab]");if(!b)return;
  if(b.hasAttribute("data-hab")){$("btn-bonus").click();return}
  if(b.hasAttribute("data-ling"))usaLingua();else if(b.hasAttribute("data-rext"))usaRext();else usaItem(+b.getAttribute("data-it"));
});
var modoLing=false;
function usaLingua(){
  if(!R||S.fim||rolando)return;
  if(modoLing){modoLing=false;desenha();return}
  if(R.lingua){abrePainel("Língua comprida",["Já usada nesta mesa. Volta na próxima."],[{txt:"OK"}]);return}
  if(S.jogadas===0){abrePainel("Língua comprida",["Role os dados antes de usar a língua."],[{txt:"OK"}]);return}
  modoItem=-1;modoLing=true;desenha();
}
function linguaDado(i){
  modoLing=false;R.lingN=(R.lingN||0)+1;R.lingua=R.lingN>=1+nivHab("tamandua");var antes=S.dados.slice(),v=sorteia();
  if(window.TESTE_PROX){v=TESTE_PROX[i];window.TESTE_PROX=null}
  S.dados[i]=v;S.boca=false;S.guardado[i]=false;somFica(true);desenha();salvaRun();
  var cd=centro($("dados").children[i]);particulas(cd.x,cd.y,18,["#c98a5a","#f1d9a8","#fff6dc"],{v:260});tremer(1);
  checa666(antes);
}
function usaRext(){
  if(!R||S.fim||rolando)return;
  if(R.rext){abrePainel("Rolamento extra",["Já usado nesta mesa. Recarrega na próxima."],[{txt:"OK"}]);return}
  if(S.jogadas===0){abrePainel("Rolamento extra",["Role os dados antes de usar o rolamento extra."],[{txt:"OK"}]);return}
  abrePainel("Rolamento extra",["Ganha mais 1 lance na rodada atual (uma vez por mesa)."],[{txt:"USAR",cb:function(){R.rext=true;S.extra=(S.extra||0)+1;somFica(true);desenha();salvaRun()}},{txt:"CANCELAR",cls:"opc"}]);
}
function usaItem(i){
  if(!R||S.fim||rolando)return;
  if(modoItem===i){modoItem=-1;desenha();return}
  var b=bonusPor(R.itens[i]);if(!b)return;
  if(b.carta){
    if(S.jogadas>0){abrePainel(b.nome,[b.desc,"Use no início da rodada, antes de rolar."],[{txt:"OK"}]);return}
    if(S.carta){abrePainel(b.nome,["Já há uma carta valendo nesta rodada."],[{txt:"OK"}]);return}
    abrePainel(b.nome,[b.desc],[{txt:"USAR",cb:function(){S.carta=b.carta;R.itens.splice(i,1);somFica(true);desenha();salvaRun()}},{txt:"CANCELAR",cls:"opc"}]);
    return;
  }
  if(S.jogadas===0){abrePainel(b.nome,[b.desc,"Role os dados antes de usar um item."],[{txt:"OK"}]);return}
  abrePainel(b.nome,[b.desc],[{txt:"USAR",cb:function(){
    if(b.id==="i_extra"){R.itens.splice(i,1);S.extra=(S.extra||0)+1;somFica(true);desenha();salvaRun()}
    else{modoItem=i;desenha()}
  }},{txt:"CANCELAR",cls:"opc"}]);
}
function mudaDado(i,val){
  var antes=S.dados.slice();
  S.dados[i]=val;S.boca=false;R.itens.splice(modoItem,1);modoItem=-1;somFica(true);desenha();salvaRun();
  var cd=centro($("dados").children[i]);particulas(cd.x,cd.y,18,["#5fb36a","#c6f0d6","#fff6dc"],{v:260});tremer(1);
  checa666(antes);
}
function escolheDado(i){
  var b=bonusPor(R.itens[modoItem]),v=S.dados[i],ops=[],f;
  if(b.id==="i_vira"){mudaDado(i,7-v);return}
  if(b.id==="i_clone"){
    var vistos={};for(f=0;f<5;f++)if(f!==i&&S.dados[f]!==v)vistos[S.dados[f]]=1;
    Object.keys(vistos).sort().forEach(function(k){ops.push({txt:k,val:+k})});
    if(!ops.length){abrePainel("Clone",["Os outros dados já mostram a mesma face deste."],[{txt:"OK",cb:function(){modoItem=-1;desenha()}}]);return}
  }else for(f=1;f<=6;f++){
    if(f===v)continue;
    if(b.id==="i_aj1"&&Math.abs(f-v)!==1)continue;
    ops.push({txt:String(f),val:f});
  }
  abrePainel("Dado "+(i+1)+" vale "+v,[b.id==="i_clone"?"Copiar qual face?":b.id==="i_aj1"?"Somar ou tirar 1: qual face?":"Mudar para qual face?"],
    ops.map(function(o){return {txt:o.txt,cb:function(){mudaDado(i,o.val)}}}).concat([{txt:"CANCELAR",cls:"opc",cb:function(){modoItem=-1;desenha()}}]),true);
}

/* caça-níquel: 3 rolos, cada um para num bônus; você escolhe 1. 3 da mesma raridade (menos comum) dão uma 4ª opção, de raridade acima */
// geometria da máquina nova (MAQ_GEO, em maq_arte.js): janelas de 28×54 px, um símbolo inteiro no centro e meio em cima e embaixo
var SL_W=161,SL_H=175,TH=27,REEL_X=[21,57,93],REEL_W=28,REEL_Y=53,REEL_H=54;
var SL={tiles:[[],[],[]],ini:[0,0,0],F:[18,26,36],stop:[1500,2300,3200],esc:[]};   // tiles: o cilindro de cada rolo · ini: casa em que ele começa · F: quantas casas ele gira
var GL={
  rel:[".....k...","....kwk..","...kwwwk.","..kwwwwwk",".kwwwwwwwk","..kwwwwwk.","...kwwwk..","....kwk...",".....k..."],
  dado:["kkkkkkkkk","kwwwwwwwk","kwkwwwkwk","kwwwwwwwk","kwwwkwwwk","kwwwwwwwk","kwkwwwkwk","kwwwwwwwk","kkkkkkkkk"],
  item:[".kkkkkkk.",".kwwwwwk.",".kwwkwwk.",".kwwkwwk.",".kwwkwwk.",".kwwwwwk.",".kwwkwwk.",".kwwwwwk.",".kkkkkkk."],
  pts:["....k....","....k....","...kwk...","kkkkwkkkk",".kwwwwwk.","..kwwwk..","..kwkwk..",".kwk.kwk.",".kk...kk."]
};
function sorteiaRar(w){var x=Math.random(),acc=0;for(var i=0;i<4;i++){acc+=w[RAR_ORDEM[i]];if(x<acc)return RAR_ORDEM[i]}return "l"}
function pegaBonus(r,esc){
  var ordem=[r].concat(RAR_ORDEM.slice(0,RAR_ORDEM.indexOf(r)).reverse(),RAR_ORDEM.slice(RAR_ORDEM.indexOf(r)+1)),k,pool;
  var itensJa=R.itens.length+esc.filter(function(x){return x.t==="item"}).length;
  for(k=0;k<ordem.length;k++){
    pool=BONUS.filter(function(b){return b.r===ordem[k]&&esc.indexOf(b)<0&&!(b.t==="rel"&&R.relics.indexOf(b.id)>=0)&&!(b.t==="item"&&itensJa>=MAX_ITENS)});
    if(pool.length)return pool[Math.floor(Math.random()*pool.length)];
  }
  return bonusPor("pt10");
}
function glifo(b){return b.t==="rel"?((b.gem||b.verm||b.azul)?GL.dado:GL.rel):b.t==="item"?GL.item:GL.pts}
// letrinhas 3x5 para o letreiro da máquina
var F35={A:"010101111101101",B:"110101110101110",C:"011100100100011",E:"111100110100111",J:"001001001101010",K:"101101110101101",L:"100100100100111",O:"111101101101111",P:"110101110100100",Q:"111101101111001",R:"110101110101101",S:"011100010001110",T:"111010010010010",U:"101101101101111","4":"101101111001001"};
function txtLarg(s){var w=0,i;for(i=0;i<s.length;i++)w+=s[i]===" "?2:4;return w-1}
function txtPx(g,s,x,y,cor){
  var i,k,f;g.fillStyle=cor;
  for(i=0;i<s.length;i++){f=F35[s[i]];if(f){for(k=0;k<15;k++)if(f[k]==="1")g.fillRect(x+k%3,y+Math.floor(k/3),1,1);x+=4}else x+=2}
}
var PATA_PX=["...##.##...","...##.##...","##.......##","##..###..##","...#####...","..#######..","..#######..","...#####..."];
// peças da máquina (imagens em maq_arte.js)
var MAQ={gab:null,alav:null,sim:null,ok:false};
function maqMetais(){var a=arguments;MAQ.met={g:[],a:[]};for(var i=0;i<3;i++){var g=new Image();g.src=a[i];MAQ.met.g.push(g);var v=new Image();v.src=a[3+i];MAQ.met.a.push(v)}}
function maqImg(tipo){var n=nivelSlot(R&&R.slot),im=MAQ.met&&MAQ.met[tipo][n];return im&&im.complete&&im.naturalWidth?im:(tipo==="g"?MAQ.gab:MAQ.alav)}
function maqCarrega(a,b,c){var n=0,fim=function(){if(++n===3)MAQ.ok=true};
  [["gab",a],["alav",b],["sim",c]].forEach(function(x){var im=new Image();im.onload=fim;im.src=x[1];MAQ[x[0]]=im})}
// caça-níquel em bronze, prata e ouro (gabinete e placa da alavanca recoloridos de maq_gabinete/maq_alavanca); gerado em /home/claude/arte
maqMetais("assets/caca_niquel/metais_0.png?75847cfa","assets/caca_niquel/metais_1.png?3568c8e4","assets/caca_niquel/metais_2.png?241b47a8","assets/caca_niquel/metais_3.png?fe33927c","assets/caca_niquel/metais_4.png?7ce027ef","assets/caca_niquel/metais_5.png?7e5ca7d7");
// figura de cada prêmio: lendária = cabeça do gato de ouro; dado colorido = dado; relíquia = amuleto; item = carta; pontos = saco de moedas
var SIMB={dado:0,amuleto:1,carta:2,saco:3,ficha:4,gato:5,chope:6};
function simbolo(b){return b.r==="l"?SIMB.gato:b.t==="rel"?((b.gem||b.verm||b.azul)?SIMB.dado:SIMB.amuleto):b.t==="item"?SIMB.carta:SIMB.saco}
function desenhaTile(g,x,y,b){   // moldura na cor da raridade, fundo escuro e a figura no meio
  var S=MAQ_GEO.S;
  g.fillStyle=RAR_COR[b.r];g.fillRect(x+1,y+1,REEL_W-2,TH-2);
  g.fillStyle="#1a1116";g.fillRect(x+3,y+3,REEL_W-6,TH-6);
  g.drawImage(MAQ.sim,simbolo(b)*S,0,S,S,x+Math.floor((REEL_W-S)/2),y+Math.floor((TH-S)/2),S,S);
}
function txtPx2(g,s,x,y,cor){   // letreiro com as letrinhas 3×5 em dobro
  var i,k,f;g.fillStyle=cor;
  for(i=0;i<s.length;i++){f=F35[s[i]];if(f){for(k=0;k<15;k++)if(f[k]==="1")g.fillRect(x+(k%3)*2,y+Math.floor(k/3)*2,2,2);x+=8}else x+=4}
}
// t = ms desde o giro (0 = parada antes, 99999 = parada depois). Rolos atrás, gabinete por cima, lâmpadas, letreiro e alavanca.
function pintaSlot(t,flash){
  var cv=$("sl-cv"),g=cv.getContext("2d"),s=R&&R.slot,i,j,x,u,pos,ty,d2,fim=t>=SL.stop[2];
  if(!MAQ.ok){setTimeout(function(){pintaSlot(t,flash)},60);return}
  var quase=SL.esc.length>2&&SL.esc[0].r===SL.esc[1].r&&SL.esc[0].r!=="c",fase=Math.floor(t/110),turbo=nivelSlot(s)>0,nomeM=["KAT4 SLOT","PRATA","OURO"][nivelSlot(s)],txt,cor,G=MAQ_GEO;
  g.clearRect(0,0,SL_W,SL_H);g.imageSmoothingEnabled=false;
  for(i=0;i<3;i++){
    x=REEL_X[i];u=lim(t/SL.stop[i]);pos=SL.ini[i]+(1-Math.pow(1-u,3))*SL.F[i];d2=t-SL.stop[i];
    if(d2>0&&d2<240)pos=SL.ini[i]+SL.F[i]-.22*Math.sin(Math.PI*d2/240)*(1-d2/240);   // o rolo passa um tiquinho e assenta
    g.save();g.beginPath();g.rect(x,REEL_Y,REEL_W,REEL_H);g.clip();
    g.fillStyle="#0e0a0d";g.fillRect(x,REEL_Y,REEL_W,REEL_H);
    for(j=Math.floor(pos)-2;j<=Math.floor(pos)+2;j++){
      ty=Math.round(REEL_Y+REEL_H/2-TH/2+(pos-j)*TH);
      desenhaTile(g,x,ty,SL.tiles[i][((j%SL_N)+SL_N)%SL_N]);   // o cilindro dá a volta: depois da última figura vem a primeira
    }
    g.fillStyle="rgba(9,9,13,.7)";g.fillRect(x,REEL_Y,REEL_W,5);g.fillRect(x,REEL_Y+REEL_H-5,REEL_W,5);        // sombra de cilindro
    g.fillStyle="rgba(9,9,13,.35)";g.fillRect(x,REEL_Y+5,REEL_W,6);g.fillRect(x,REEL_Y+REEL_H-11,REEL_W,6);
    g.restore();
  }
  g.drawImage(maqImg("g"),0,0);
  if(flash){g.save();g.globalCompositeOperation="source-atop";g.fillStyle="rgba(255,246,220,.28)";g.fillRect(0,0,SL_W,SL_H);g.restore()}
  for(i=0;i<3;i++){                                         // lâmpada de cada rolo acende na cor da raridade
    var lx=G.lampadas[i][0],ly=G.lampadas[i][1];u=lim(t/SL.stop[i]);
    if(u>=1&&SL.esc[i]){var c=RAR_COR[SL.esc[i].r],gl=g.createRadialGradient(lx,ly,1,lx,ly,9);
      gl.addColorStop(0,c);gl.addColorStop(1,"rgba(0,0,0,0)");g.globalAlpha=.55;g.fillStyle=gl;g.fillRect(lx-9,ly-9,18,18);g.globalAlpha=1;
      g.fillStyle=c;g.beginPath();g.arc(lx,ly,3.2,0,7);g.fill();g.fillStyle="#fff6dc";g.fillRect(lx-2,ly-2,1,1)}
  }
  // letreiro na testa do gato
  txt=fim?(s&&s.jack?"JACKPOT":nomeM):(quase&&t>=SL.stop[1]?"QUASE":nomeM);
  cor=((fim&&s&&s.jack)||turbo)?"#f6d77a":"#f1d9a8";if(txt==="QUASE"&&fase%2)cor="#ff252d";if(flash)cor="#fff6dc";
  var lw=0;for(i=0;i<txt.length;i++)lw+=txt[i]===" "?4:8;lw-=2;
  txtPx2(g,txt,G.letreiro[0]-Math.floor(lw/2),G.letreiro[1]-5,cor);
  // linha de pagamento
  var ym=REEL_Y+Math.floor(REEL_H/2);
  g.fillStyle="#ff252d";g.fillRect(REEL_X[0]-4,ym-1,3,3);g.fillRect(REEL_X[2]+REEL_W+1,ym-1,3,3);
  if(fim){g.fillStyle=flash?"rgba(255,246,220,.9)":"rgba(255,37,45,.7)";g.fillRect(REEL_X[0]-4,ym,REEL_X[2]+REEL_W+8-REEL_X[0],1)}   // linha inteira, de uma marca à outra
  // alavanca: desce rápido (o quadro do meio só de passagem) e volta
  var q=t>0&&t<420?(t<50?0:t<100?1:t<300?2:t<350?1:0):0,A=G.alavanca;
  g.drawImage(maqImg("a"),q*A.w,0,A.w,A.h,A.x,A.y,A.w,A.h);
}
// peças da caça-níquel (arte do ChatGPT reduzida; gerado em /home/claude/arte com maquina.py)
var MAQ_GEO={"gab": [141, 174], "janelas": [[21, 53, 28, 54], [57, 53, 28, 54], [93, 53, 28, 54]], "lampadas": [[35, 117], [71, 117], [107, 117]], "letreiro": [71, 28], "alavanca": {"w": 26, "h": 58, "x": 134, "y": 59}, "canvas": [161, 175], "simbolos": ["dado", "amuleto", "carta", "saco", "ficha", "gato", "chope"], "S": 22};
maqCarrega("assets/caca_niquel/maquina.png?5d911ef3","assets/caca_niquel/carrega_1.png?c87a5c29","assets/caca_niquel/carrega_2.png?cd78a070");
function paraRolo(i){   // rolo parou: a máquina treme e solta faíscas na cor da raridade
  var cv=$("sl-cv"),r=cv.getBoundingClientRect(),k=r.width/SL_W,b=SL.esc[i];
  tremer(i===2?2:1,cv);
  particulas(r.left+(REEL_X[i]+REEL_W/2)*k,r.top+(REEL_Y+REEL_H/2)*k,b.r==="c"?8:b.r==="i"?14:b.r==="r"?24:40,[RAR_COR[b.r],"#fff6dc"],{v:b.r==="l"?380:240});
  if(b.r==="l")clarao("#e3b341");
}
// Cada rolo é um cilindro fechado de SL_N figuras, sem começo nem fim: as comuns aparecem várias vezes e as lendárias quase nunca
// (SL_FAIXA; a máquina turbinada tem um cilindro com mais raras). O prêmio de cada rolo é sorteado em abrirSlot(), com as mesmas
// proporções; aqui ele é posto numa casa do cilindro e o giro para nela. A força do giro (voltas e tempo) é sorteada a cada vez.
var SL_N=16,SL_FAIXA={n:{c:8,i:5,r:2,l:1},t:{c:4,i:6,r:4,l:2}};
function preparaSlot(){
  var s=R.slot,q=s.turbo?SL_FAIXA.t:SL_FAIXA.n,i,rars,alvo,d;
  SL.esc=s.ids.map(bonusPor);SL.ini=[];SL.stop=[];
  for(i=0;i<3;i++){
    rars=[];RAR_ORDEM.forEach(function(r){for(var n=0;n<q[r];n++)rars.push(r)});mistura(rars);
    alvo=rars.indexOf(SL.esc[i].r);if(alvo<0)alvo=0;
    SL.tiles[i]=rars.map(function(r){var pool=BONUS.filter(function(b){return b.r===r});return pool[Math.floor(Math.random()*pool.length)]});
    SL.tiles[i][alvo]=SL.esc[i];
    SL.ini[i]=Math.floor(Math.random()*SL_N);
    d=((alvo-SL.ini[i])%SL_N+SL_N)%SL_N;
    SL.F[i]=d+SL_N*(1+i+Math.floor(Math.random()*2));            // força do giro: a distância até o prêmio + voltas inteiras sorteadas
    SL.stop[i]=900+SL.F[i]*34+Math.floor(Math.random()*350);
    if(i&&SL.stop[i]<SL.stop[i-1]+550)SL.stop[i]=SL.stop[i-1]+550;
  }
  if(SL.esc[0].r===SL.esc[1].r&&SL.esc[0].r!=="c")SL.stop[2]+=1100;   // suspense: os dois primeiros rolos combinam
}
function abrirSlot(retomar){
  if(!retomar){
    var du=R.duelo&&R.duelo.res,pts=du?du.eu:pontosFase(),niv=du?(du.bomba?1:0):Math.max(0,nivelMaq(pts)),turbo=niv>0,w=MAQ_PESOS[niv],esc=[],rs=[],i;
    for(i=0;i<3;i++){var r=sorteiaRar(w);rs.push(r);esc.push(pegaBonus(r,esc))}
    var jack=rs[0]===rs[1]&&rs[1]===rs[2]&&rs[0]!=="c";
    if(jack)esc.push(pegaBonus(PROX[rs[0]],esc));
    var cx=-1;if(R.mald){cx=esc.length;esc.push(pegaBonus(sorteiaRar(w),esc))}
    if(temPerso("arara"))for(var ka=0;ka<1+nivHab("arara");ka++)esc.push(pegaBonus(sorteiaRar(w),esc));   // arara: olho vivo   // maldição vencida: uma opção a mais
    for(var kf=0;kf<nivel("ficha");kf++)esc.push(pegaBonus(sorteiaRar(w),esc));   // balcão: ficha extra
    R.estado="slot";
    R.slot={ids:esc.map(function(b){return b.id}),jack:jack,cx:cx,turbo:turbo,nivel:niv,pts:pts,alvo:du?du.ele:R.alvo,duelo:!!du,pick:null};
    salvaRun();
  }
  var s=R.slot;
  preparaSlot();
  $("sl-tit").textContent=(function(){var e=etapa(R.fase);return e.duelo?"Venceu "+e.nome+"!":e.conf>=e.n?"Mesa "+e.mesa+" fechada":"Conferência "+e.conf+" superada"})();
  $("sl-sub").innerHTML=subSlot()+(function(){var h=R.hist[R.hist.length-1];return h?'<br><span class="sl-noite">+'+pontosEtapa(h)+' · Noite: <b>'+pontosNoite().toLocaleString("pt-BR")+'</b> pts</span>':""})();
  $("sl-res").hidden=true;$("sl-res").innerHTML="";$("slot").classList.remove("com-res");$("sl-ok").hidden=true;$("sl-girar").hidden=false;$("sl-girar").disabled=false;
  pintaSlot(0,false);
  $("slot").hidden=false;$("slot").scrollTop=0;requestAnimationFrame(setaSlot);
  if(s.pick){pintaSlot(99999,false);mostraSlot(false)}
}
function setaSlot(){var sl=$("slot"),b=$("sl-seta");b.hidden=sl.hidden||sl.scrollHeight-sl.clientHeight-sl.scrollTop<12}
$("slot").addEventListener("scroll",setaSlot);window.addEventListener("resize",setaSlot);
$("sl-seta").addEventListener("click",function(){$("slot").scrollTo({top:$("slot").scrollHeight,behavior:"smooth"})});
function subSlot(){var s=R.slot;
  if(s.duelo)return "Duelo vencido: <b>"+s.pts+" × "+s.alvo+"</b>. "+(nivelSlot(s)===1?"A garrafa estourou do outro lado: <b>máquina de PRATA!</b>":"<b>Máquina de BRONZE.</b>");
  return "Você fez <b>"+s.pts+"</b> de "+s.alvo+" ("+(s.pts>=s.alvo?"+":"")+Math.round((s.pts/s.alvo-1)*100)+"%)."+" <b>Máquina de "+MAQ_NOME[nivelSlot(s)]+(nivelSlot(s)===2?"!":nivelSlot(s)===1?": mais raras.":".")+"</b>"}
function somParo(i){toca([196-i*18],0,.07)}
function giraSlot(){
  var dur=semMovimento()?0:SL.stop[2]+400,ult=[-1,-1,-1],parou=[false,false,false],tk=-99;
  $("sl-girar").disabled=true;
  if(dur)toca([160,120,90],.04,.08);   // alavanca
  function quadro(t){
    var i,u,p;
    pintaSlot(t,false);
    for(i=0;i<3;i++){
      u=lim(t/SL.stop[i]);p=Math.floor((1-Math.pow(1-u,3))*SL.F[i]);
      if(u<1&&p!==ult[i]){ult[i]=p;if(t-tk>55){tk=t;somTick()}}
      if(u>=1&&!parou[i]&&dur){parou[i]=true;somParo(i);paraRolo(i)}
    }
  }
  rodaCena(dur,quadro,function(){
    var s=R.slot,n=0;
    rodaCena(dur?800:0,function(t){pintaSlot(99999,Math.floor(t/130)%2===0)},function(){
      pintaSlot(99999,false);
      mostraSlot(true);
    },40);
  },40);
}
function aplicaBonus(b){
  if(b.t==="rel"){if(R.relics.indexOf(b.id)<0)R.relics.push(b.id);recalcMods()}
  else if(b.t==="item")R.itens.push(b.id);
  else R.credProx+=b.v;
}
function mostraSlot(som){
  var h="",s=R.slot,n=SL.esc.length;
  SL.esc.forEach(function(b,k){
    var tipo=b.t==="rel"?"Bênção":b.t==="item"?"Item de uso único":"Pontos";
    var selo=(s.jack&&k===3?'<i class="selo">JACKPOT</i>':'')+(s.cx===k?'<i class="selo m">MALDIÇÃO VENCIDA</i>':'');
    var corpo='<small><b>'+RAR_NOME[b.r].toUpperCase()+'</b> · '+tipo+selo+'</small><strong>'+b.nome+'</strong><span>'+b.desc+'</span>';
    var st=' style="--rc:'+RAR_COR[b.r]+';animation-delay:'+(s.pick?0:k*90)+'ms"';
    if(s.pick)h+='<div class="res'+(s.pick===b.id?' sel':' out')+'"'+st+'>'+corpo+'</div>';
    else h+='<button type="button" class="res op" data-op="'+k+'"'+st+'>'+corpo+'</button>';
  });
  $("sl-res").innerHTML=h;$("sl-res").hidden=false;$("slot").classList.add("com-res");requestAnimationFrame(setaSlot);$("sl-girar").hidden=true;$("sl-ok").hidden=!s.pick;
  $("sl-sub").innerHTML=subSlot()+(s.pick?"":" <b>Escolha 1 dos "+n+" bônus.</b>"+(s.jack?" Jackpot: uma opção extra!":"")+(s.cx>=0?" Maldição vencida: uma opção extra!":""));
  if(som){
    var top=SL.esc.reduce(function(a,b){return RAR_ORDEM.indexOf(b.r)>a?RAR_ORDEM.indexOf(b.r):a},0);
    if(s.jack||top===3){somFim();clarao("#e3b341");chuva(OURO,130);tremer(2)}
    else if(top===2){somGeneral();chuva(["#4aa3e0","#cfe3f8","#fff6dc"],60)}
    else somAnota(1);
  }
}
$("sl-res").addEventListener("click",function(e){
  var b=e.target.closest("[data-op]");if(!b||!R||!R.slot||R.slot.pick)return;
  var o=SL.esc[+b.getAttribute("data-op")];
  var cb=centro(b);particulas(cb.x,cb.y,36,[RAR_COR[o.r],"#fff6dc"],{v:320});
  aplicaBonus(o);R.slot.pick=o.id;salvaRun();somAnota(1);mostraSlot(false);
});
$("sl-girar").addEventListener("click",giraSlot);
$("sl-ok").addEventListener("click",function(){$("slot").hidden=true;R.fase++;comecaFase(true)});
function somTick(){toca([1900],0,.02)}

/* tela inicial */
$("ini-survival").addEventListener("click",function(){
  var d=lerRun();
  if(d&&d.R.estado!=="fim"){
    abrePainel("Noitada em aberto",["Já existe uma noitada salva ("+etapaTxt(d.R.fase)+"). Começar outra apaga a anterior."],
      [{txt:"CONTINUAR NOITADA",cb:retomarRun},
       {txt:"APAGAR E COMEÇAR",cls:"opc",cb:function(){cancelaCena();fecharInicio();novaRun()}},{txt:"VOLTAR",cls:"opc"}]);
    return;
  }
  cancelaCena();fecharInicio();novaRun();
});
$("ini-cont").addEventListener("click",continuar);
window.MQ={arte:function(){return PERSO_ARTE},abrirTuto:function(){abrirTuto()}};$("ini-tuton").addEventListener("click",function(){abrirTutoNoite(null)});
