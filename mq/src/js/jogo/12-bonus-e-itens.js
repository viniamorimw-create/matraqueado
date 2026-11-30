
var RAR_COR={c:"#cfc8b2",i:"#5fb36a",r:"#4aa3e0",l:"#e3b341"},RAR_NOME={c:"Comum",i:"Incomum",r:"Rara",l:"Lendária"},RAR_ORDEM=["c","i","r","l"],PROX={c:"i",i:"r",r:"l",l:"l"};
var E3=[17.6,34.3,49.8,64.4,77.6,89.5,100.2,109.5,117.0,122.0];
   // pontos esperados (jogador perfeito) em k rodadas, por número de lances
// preço de cada bônus em pontos esperados na fase, por número de rodadas k=1..10 (programação dinâmica; dados gêmeos por Monte Carlo)
var PRECO={
  as3:[0.1,0.2,0.4,0.8,1.3,2,2.7,3.5,4.1,4.3],
  x2_u2:[0.2,0.6,1,1.7,2.4,3.2,3.9,4.4,4.7,4.9],
  nb1:[0.3,0.6,0.9,1.2,1.7,2.2,2.5,2.8,2.9,3.1],
  gor5:[0.9,1.8,2.6,3.3,3.9,4.5,5,5.5,5.8,6.1],
  rolext:[4.1,4.5,4.7,4.8,5,5,5.1,5.2,5.3,5.4],
  gen75:[0.4,0.8,1.2,1.5,1.9,2.2,2.4,2.7,2.9,3],   // idem
  x2_u3:[1,2.1,3.4,4.7,5.8,6.5,7,7.4,7.7,7.9],
  gem6:[1.5,3,4,5.1,5.6,6.1,6.7,7.3,7.9,8.5],
  gem4:[1.2,2.3,3.4,4.5,5,5.5,6,6.5,7.1,7.8],
  verm:[0.4,0.7,1.1,1.4,1.8,2.1,2.4,2.6,2.8,3],   // medido por simulação (fase 8), já com o 1 valendo 1 ou 6
  azul:[0.9,1.8,2.6,3.4,4,4.4,4.7,4.9,5,5],   // medido por simulação (fase 8)
  x2_full:[0.9,1.9,3.2,4.5,6,7.3,8.3,9.1,9.6,10],
  seqc:[1.9,3.7,5.4,7,8.3,9.2,9.9,10.3,10.5,10.4],
  x2_u4:[2.6,4.8,6.7,8.1,9.1,9.7,10.1,10.5,10.9,11.3],
  consol:[0,0.1,0.2,0.5,1,1.9,3.2,5.2,7.9,11.3],
  gor10:[1.8,3.6,5.2,6.6,7.9,9.1,10.1,10.9,11.7,12.2],
  nb2:[0.8,1.4,2.2,3,3.8,4.6,5.3,5.8,6.1,6.6],
  full25:[1.7,3.5,5.3,7.2,9,10.6,11.9,12.8,13.4,13.8],
  x2_u5:[5.3,8.3,10.2,11.4,12.3,12.8,13.3,13.8,14.3,14.8],
  x2_general:[0.5,0.8,1.2,1.6,1.9,2.2,2.5,2.8,3,3.1],   // reduzido após o teste de balanceamento: rende raramente, pesava demais na meta
  x2_seq:[1.9,3.8,5.8,7.8,9.8,11.6,13.1,14.5,15.8,16.6],
  x2_u6:[8.6,11.9,13.6,14.7,15.5,16.2,16.8,17.4,17.9,18.3],
  gor15:[2.8,5.3,7.7,9.9,11.8,13.6,15.1,16.4,17.5,18.3],
  lance:[4.1,7.6,10.8,13.6,16,18.3,20.5,22.5,24.4,26],
  x2_quadra:[7.6,13,17.1,20.3,22.7,24.5,25.8,26.8,27.6,28.2],
  nb3:[2,3.9,5.7,7.6,9.4,11.1,12.6,13.9,14.8,15.5],
  i_extra:[4.1,4.5,4.7,4.8,5,5,5.1,5.2,5.3,5.4],
  i_par:[10.9,10.6,10.3,10,9.8,9.5,9.3,9.2,9,9],
  i_alto:[11.4,11.1,10.8,10.5,10.2,9.9,9.7,9.5,9.3,9.3],
  i_vira:[7.9,10.3,11.6,12.6,13.5,14.4,15.4,16.4,17.5,18.2],
  i_aj1:[9.3,12.1,13.7,15,16.3,17.6,18.9,20.1,21.3,22.3],
  i_ajx:[14,16.9,18.8,20.4,22,23.4,24.7,25.9,27.1,28.2],
  i_clone:[13.5,16.6,18.6,20.2,21.7,23.1,24.3,25.5,26.7,27.8],
  i_ouro:[27.1,27.2,27.3,27.3,27.3,27.3,27.3,27.3,27.3,27.5]
};
// t: rel = relíquia (vale até o fim da run) · item = carta de uso único (cabem MAX_ITENS) · pts = pontos na próxima fase
var BONUS=[
  {id:"as3",t:"rel",r:"c",nome:"Ás ×3",desc:"O Ás vale o triplo.",as3:1},
  {id:"x2_u2",t:"rel",r:"c",nome:"Duque ×2",desc:"O Duque vale o dobro.",x2:"u2"},
  {id:"nb1",t:"rel",r:"c",nome:"Na boquinha I",desc:"Full, Seguida, Quadrada e General de boca valem +25%.",nb:.25},
  {id:"gor5",t:"rel",r:"c",nome:"Gorjeta 5%",desc:"+5% nos pontos.",gor:.05},
  {id:"rolext",t:"rel",r:"c",nome:"Rolamento extra",desc:"Uma vez por mesa, ganha +1 lance numa rodada (botão +1/F).",rolext:1},
  {id:"gen75",t:"rel",r:"i",nome:"General 75",desc:"O General vale 75, e 150 de boca.",gen75:1},
  {id:"x2_u3",t:"rel",r:"i",nome:"Terno ×2",desc:"O Terno vale o dobro.",x2:"u3"},
  {id:"gem6",t:"rel",r:"i",nome:"Dado gêmeo 6",desc:"Um dado verde: se cair 6, ganha uma cópia (conta a mais nas casas de número, no Full, na Quadrada e no General).",gem:6},
  {id:"gem4",t:"rel",r:"i",nome:"Dado gêmeo 4",desc:"Um dado verde: se cair 4, ganha uma cópia (conta a mais nas casas de número, no Full, na Quadrada e no General).",gem:4},
  {id:"verm",t:"rel",r:"i",nome:"Dado vermelho",desc:"Um dado vermelho: se cair 1, vale 1 ou 6, o que render mais.",verm:1},
  {id:"azul",t:"rel",r:"r",nome:"Dado azul",desc:"Um dado azul: na Seguida ele vale como a face que faltar.",azul:1},
  {id:"x2_full",t:"rel",r:"i",nome:"Full ×2",desc:"O Full vale o dobro.",x2:"full"},
  {id:"seqc",t:"rel",r:"i",nome:"Seguida curta",desc:"Quatro dados em sequência já valem a Seguida.",seqc:1},
  {id:"x2_u4",t:"rel",r:"i",nome:"Quadra ×2",desc:"A Quadra vale o dobro.",x2:"u4"},
  {id:"consol",t:"rel",r:"i",nome:"Consolação",desc:"Cada casa riscada (0 pontos) dá +5 pontos.",consol:1},
  {id:"gor10",t:"rel",r:"i",nome:"Gorjeta 10%",desc:"+10% nos pontos.",gor:.10},
  {id:"nb2",t:"rel",r:"i",nome:"Na boquinha II",desc:"Full, Seguida, Quadrada e General de boca valem +40%.",nb:.40},
  {id:"full25",t:"rel",r:"r",nome:"Full 25",desc:"O Full vale 25 (+5 de boca).",full25:1},
  {id:"x2_u5",t:"rel",r:"r",nome:"Quina ×2",desc:"A Quina vale o dobro.",x2:"u5"},
  {id:"x2_general",t:"rel",r:"r",nome:"General ×2",desc:"O General vale o dobro.",x2:"general"},
  {id:"x2_seq",t:"rel",r:"r",nome:"Seguida ×2",desc:"A Seguida vale o dobro.",x2:"seq"},
  {id:"x2_u6",t:"rel",r:"r",nome:"Sena ×2",desc:"A Sena vale o dobro.",x2:"u6"},
  {id:"gor15",t:"rel",r:"r",nome:"Gorjeta 15%",desc:"+15% nos pontos.",gor:.15},
  {id:"lance",t:"rel",r:"l",nome:"Quarto lance",desc:"Um lance a mais por rodada: 4 em vez de 3.",lance:1},
  {id:"x2_quadra",t:"rel",r:"l",nome:"Quadrada ×2",desc:"A Quadrada vale o dobro.",x2:"quadra"},
  {id:"nb3",t:"rel",r:"l",nome:"Na boquinha III",desc:"Full, Seguida, Quadrada e General de boca valem +60%.",nb:.60},
  {id:"i_extra",t:"item",r:"c",nome:"Lance extra",curto:"+1",desc:"Uso único: ganha mais 1 lance na rodada atual."},
  {id:"i_par",t:"item",r:"i",nome:"Dados pares",curto:"Par",desc:"Carta de uso único: use antes de rolar. Nesta rodada, 9 em cada 10 dados saem pares (2, 4 ou 6).",carta:"par"},
  {id:"i_alto",t:"item",r:"i",nome:"Dados altos",curto:"Alto",desc:"Carta de uso único: use antes de rolar. Nesta rodada, 9 em cada 10 dados saem altos (4, 5 ou 6).",carta:"alto"},
  {id:"i_vira",t:"item",r:"r",nome:"Virar dado",curto:"Vira",desc:"Uso único: vira um dado para a face oposta (7 menos o valor)."},
  {id:"i_aj1",t:"item",r:"l",nome:"Ajuste ±1",curto:"±1",desc:"Uso único: soma ou tira 1 do valor de um dado (um 3 vira 2 ou 4). Não é virar o dado."},
  {id:"i_ajx",t:"item",r:"l",nome:"Ajuste livre",curto:"Livre",desc:"Uso único: muda um dado para qualquer face."},
  {id:"i_clone",t:"item",r:"l",nome:"Clone",curto:"Clone",desc:"Uso único: um dado vira cópia da face de outro dado."},
  {id:"i_ouro",t:"item",r:"l",nome:"Dados de ouro",curto:"Ouro",desc:"Carta de uso único: use antes de rolar. Nesta rodada os dados só saem 5 ou 6.",carta:"ouro"},
  {id:"m1",t:"mult",r:"c",v:1,nome:"+1 Mult",desc:"Seus pontos valem mais: +1 no multiplicador."},
  {id:"m2",t:"mult",r:"i",v:2,nome:"+2 Mult",desc:"+2 no multiplicador."},
  {id:"m3",t:"mult",r:"r",v:3,nome:"+3 Mult",desc:"+3 no multiplicador."},
  {id:"mx15",t:"mult",r:"l",x:1.5,nome:"Mult ×1,5",desc:"O multiplicador inteiro vale ×1,5."},
  {id:"pt10",t:"pts",r:"c",v:10,nome:"+10 pontos",desc:"Soma 10 pontos na próxima mesa."},
  {id:"pt20",t:"pts",r:"i",v:20,nome:"+20 pontos",desc:"Soma 20 pontos na próxima mesa."},
  {id:"pt35",t:"pts",r:"r",v:35,nome:"+35 pontos",desc:"Soma 35 pontos na próxima mesa."}
];
function bonusPor(id){for(var i=0;i<BONUS.length;i++)if(BONUS[i].id===id)return BONUS[i];return null}
function mistura(a){for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1)),t=a[i];a[i]=a[j];a[j]=t}return a}
function recalcMods(){
  if(!R){M=null;return}
  var m={dobra:{},bocaPct:0,gor:0,genB:100,gen:50,full:15,as:1,seqc:false,lance:false,consol:false,rolext:false,gem:[],verm:null,azul:null,cores:[]},ng=0;   // cores: índices dos dados coloridos, na ordem em que as relíquias chegaram
  R.relics.forEach(function(id){
    var b=bonusPor(id);if(!b)return;
    if(b.nb)m.bocaPct+=b.nb;
    if(b.gor)m.gor+=b.gor;
    if(b.as3)m.as=3;
    if(b.x2)m.dobra[b.x2]=2;
    if(b.gen75){m.gen=75;m.genB=150}
    if(b.full25)m.full=25;
    if(b.seqc)m.seqc=true;
    if(b.lance)m.lance=true;
    if(b.consol)m.consol=true;
    if(b.rolext)m.rolext=true;
    if(b.gem){m.cores.push(ng);m.gem.push({i:ng++,f:b.gem})}
    if(b.verm){m.cores.push(ng);m.verm=ng++}
    if(b.azul){m.cores.push(ng);m.azul=ng++}          // o dado verde de índice i duplica quando cai a face f
  });
  var nv0=lerSave().nv;m.up={};["mao","bocab","sena","risco"].forEach(function(k){m.up[k]=nv0[k]|0});
  MAX_ITENS=3+(nv0.bolso|0);document.body.classList.toggle("bolso4",MAX_ITENS>3);
  M=m;
}
function maxJog(){var n=MAX_JOGADAS;if(R){if(M&&M.lance)n++;if(R.chefe)n--}return n+((S&&S.extra)||0)}
function poder(){var t=0,k=R.k-1,ini=(R.ini||[]).slice();R.relics.concat(R.itens).forEach(function(id){var j=ini.indexOf(id);if(j>=0){ini.splice(j,1);return}if(PRECO[id])t+=PRECO[id][k]});return t}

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
// segunda chance: guarda a noitada no começo de cada fase
function guardaInicioFase(){if(!R)return;var r=Object.assign({},R);delete r.snap;R.snap=JSON.stringify({R:r,S:S})}
function usaSegundaChance(){
  if(!R||!R.snap||R.chanceUsada||!nivel("chance"))return false;
  var o=JSON.parse(R.snap);R=o.R;S=o.S;R.chanceUsada=true;R.snap=null;recalcMods();guardaInicioFase();R.snap=null;
  vendo=0;modoItem=-1;desenha();salvaRun();
  abrePainel("Segunda chance!",["Por conta da casa: "+(R.duelo?"o duelo":"a mesa")+" recomeça."],
    [{txt:"JOGAR DE NOVO",cb:function(){abrePainelFase()}}]);
  return true;
}
