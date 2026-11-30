/* ---------- modo survival ---------- */
// Uma run são FASES fases. Cada fase é uma cartela com RODADAS[n] rodadas e uma meta mínima: bateu, pode avançar na hora (ou seguir
// jogando para sobrar pontos) e escolhe 1 de 3 bônus sorteados numa caça-níquel; errou, a run acaba.
// Os números abaixo (rodadas, metas, taxa, raridades) foram calibrados por simulação com o cálculo exato das regras do jogo.
var FASES=7,TAXA=1,F1=0.5,F10=1.0,MARGEM_TURBO=0.6,MAX_ITENS=3;
// a cartela atravessa o bloco: RODADAS = rodadas acumuladas do bloco ao fim de cada fase (0 nas fases de duelo)
var RODADAS=[10,0,10,0,10,0,0];
var INI_BLOCO={1:1,3:1,5:1},SLOT_FASES={1:1,3:1,5:1};
var CHEFES={6:1,7:1};
// jogo da velha: linhas da grade 3x3 (posições de ORDEM). VELHA = pontos por linha; LIN_ESP = linhas que um bom jogador
// fecha em média até a rodada k (simulação com o cérebro do X1, sem mirar nas linhas)
var VELHA=10,LINHAS=[[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7,9],[2,5,8],[0,4,8],[2,4,6]];   // a coluna do meio (Full, Seguida, Quadrada) também exige o General
var LIN_ESP=[0,0,0,.001,.003,.008,.022,.047,.091,.144];   // com a regra do valor máximo (quase só a coluna do meio sai)
// a casa só conta para a velha com o valor máximo: casa de número com os 5 dados naquela face; Full, Seguida e Quadrada valem se pontuarem
function casaCheia(id,d,p){if(!(p>0))return false;var n=+(/^u(\d)$/.exec(id)||[])[1];return n?d.filter(function(v){return v===n}).length===5:true}
function linhasDe(ch,ord){return LINHAS.filter(function(l){return l.every(function(k){return ch[ord[k]]})})}
function velhaGanho(ch,id){   // linhas que a casa id acabou de fechar
  var k=ORDEM.indexOf(id);if(k<0||!ch[id])return 0;
  return LINHAS.filter(function(l){return l.indexOf(k)>=0&&l.every(function(j){return ch[ORDEM[j]]})}).length*VELHA;
}
// Modo Noitada: fases de duelo, com a bomba do X1, no lugar da meta. rod = rodadas; l0 = limite inicial da bomba (cai até 25);
// pensa = quanto o adversário guarda casas boas para depois (0 = só pensa na rodada); forca = bônus nos pontos dele.
// Nomes genéricos e números provisórios (a simulação de balanceamento ainda vai ajustar). O visual de cada um: rivalPinta(), no bloco do X1.
var DUELOS={2:{look:0,nome:"Rival 1",rod:10,l0:70,pensa:0,erro:.75,forca:0,pod:""},   // 23/11/2026: dificuldade só pela inteligência (erro = jogadas de iniciante)
            4:{look:2,nome:"Rival 2",rod:10,l0:60,pensa:1,erro:.25,forca:0,pod:"Mão leve"},
            6:{look:1,nome:"Chefe 1",rod:10,l0:55,pensa:1,erro:.1,forca:0,pod:"Previsão"},
            7:{look:4,nome:"Black Cat",rod:10,l0:50,pensa:1,erro:0,forca:0,pod:"Previsão · Mão leve · Tranca"}};
function limitesDuelo(D){var out=[],i,x=(temPerso("capivara")?10+5*nivHab("capivara"):0)+5*nivel("pavio")+(CHEFES[R.fase]?8*nivel("frio"):0),g=1+.1*nivel("gelo");for(i=0;i<D.rod;i++)out.push(Math.round((Math.round((D.l0-(D.l0-25)*i/(D.rod-1))/5)*5+x)*g));return out}   // capivara: +10                          // chefe: 1 lance a menos; a meta cai na proporção do valor esperado desse lance
var SLOT_PESOS={n:{c:.50,i:.30,r:.15,l:.05},t:{c:.25,i:.35,r:.28,l:.12}};
var MAQ_PESOS=[{c:.60,i:.30,r:.09,l:.01},{c:.35,i:.40,r:.20,l:.05},{c:.15,i:.40,r:.33,l:.12}];   // bronze, prata, ouro (nov/2026: menos raras, a noitada estava fácil)
var GORJ_CASA=[3,5,10];   // prêmio das fases sem caça-níquel: bronze, prata, ouro
var MAQ_NOME=["BRONZE","PRATA","OURO"],MAQ_PRATA=1.2,MAQ_OURO=1.4;
// prata e ouro contam os pontos feitos NESTA fase (a folga que veio da fase anterior e os pontos da caça-níquel não valem)
function precisa(){return Math.max(1,R.alvo-(R.alvoAnt||0))}
function faroPurim(){return temPerso("purim")?.25+.1*nivHab("purim"):0}
function metaVis(v){try{if(R&&!R.duelo&&R.alvo){if(v<R.alvo)return {a:R.alvo,t:"Meta da mesa"};var p=alvoPrata();if(v<p)return {a:p,t:"Meta prata"};return {a:alvoOuro(),t:"Meta ouro"}}}catch(e){}return {a:R?R.alvo:0,t:"Meta da mesa"}}
function alvoPrata(){return Math.max(R.alvo+1,(R.inicio||0)+Math.ceil(precisa()*(1+(MAQ_PRATA-1)*(1-faroPurim()))*(1-.05*nivel("fregues"))))}
function alvoOuro(){return Math.max(alvoPrata()+1,(R.inicio||0)+Math.ceil(precisa()*(1+(MAQ_OURO-1)*(1-faroPurim()))*(1-.05*nivel("fregues"))))}
function nivelMaq(pts){return !R||!R.alvo||pts<R.alvo?-1:pts>=alvoOuro()?2:pts>=alvoPrata()?1:0}
var BAT_Z=[8,3,3,2];   // blocos da bateria: até a meta, meta→prata, prata→ouro, acima do ouro
function zonasMaq(){var a=R.alvo,p=alvoPrata(),o=alvoOuro();return [[0,a],[a,p],[p,o],[o,Math.ceil(o*1.15)]]}
function blocosMaq(v){   // cada zona acende proporcionalmente aos pontos dentro dela
  var z=zonasMaq(),cor=["r","b","p","o"],h="";
  BAT_Z.forEach(function(n,k){
    if(k)h+='<i class="sep '+cor[k]+(v>=z[k][0]?' ok':'')+'"></i>';
    var f=Math.max(0,Math.min(1,(v-z[k][0])/(z[k][1]-z[k][0])));
    for(var q=0;q<n;q++)h+='<i class="'+(f*n>q+.0001?cor[k]+(k===0&&v<.8*R.alvo?" fraco":""):"")+'"></i>';
  });
  return h;
}
function rotMaq(v){return '<s class="m'+(v>=R.alvo?' ok':'')+'">meta '+R.alvo+'</s> · <s class="p'+(v>=alvoPrata()?' ok':'')+'">prata '+alvoPrata()+'</s> · <s class="o'+(v>=alvoOuro()?' ok':'')+'">ouro '+alvoOuro()+'</s>'}
function cartMaq(){var h='',u=S.rod||0;for(var j=0;j<10;j++)h+='<i class="'+(j<u?'u':j<R.k?'a':'f')+'"></i>';return '<i class="cart" aria-hidden="true">'+h+'</i>'}   // cartela do bloco: usadas · desta fase · próximas fases
function trilhoMaq(pf){return '<i class="bat" id="fase-bat" aria-hidden="true">'+blocosMaq(pf)+'</i>'}   // sem legenda: só os blocos
function nivelSlot(s){return s&&s.nivel!=null?s.nivel:(s&&s.turbo?1:0)}   // raridade de cada rolo: normal / turbinada (folga >= MARGEM_TURBO)
var RAR_COR={c:"#cfc8b2",i:"#5fb36a",r:"#4aa3e0",l:"#e3b341"},RAR_NOME={c:"Comum",i:"Incomum",r:"Rara",l:"Lendária"},RAR_ORDEM=["c","i","r","l"],PROX={c:"i",i:"r",r:"l",l:"l"};
var E3=[17.6,34.3,49.8,64.4,77.6,89.5,100.2,109.5,117.0,122.0];
var EL={2:[13.6,26.4,38.4,49.5,59.5,68.4,76.1,82.8,88.1,91.7],3:E3,4:[21.4,41.5,60.3,77.6,93.4,107.7,120.6,132.1,141.5,148.1]};   // pontos esperados (jogador perfeito) em k rodadas, por número de lances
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
  {id:"pt10",t:"pts",r:"c",v:10,nome:"+10 pontos",desc:"Soma 10 pontos na próxima mesa."},
  {id:"pt20",t:"pts",r:"i",v:20,nome:"+20 pontos",desc:"Soma 20 pontos na próxima mesa."},
  {id:"pt35",t:"pts",r:"r",v:35,nome:"+35 pontos",desc:"Soma 35 pontos na próxima mesa."}
];
var R=null,M=null,modoItem=-1,painelCb=[];   // R: a run (null = modo clássico) · M: efeitos das relíquias · modoItem: item esperando o dado a ser mudado
// MALDIÇÕES: da fase 3 em diante, cada fase sorteia uma. custo = fração dos pontos que ela tira de um bom jogador, por nº de rodadas
// (k=1..10), estimada por simulação. A meta cai COMP x custo: a maldição ainda aperta, e vencer dá 1 opção a mais na caça-níquel.
var COMP=0.6,FASE_MALD=3;
var MALD={
  imposto:{nome:"Imposto",curto:"IMPOSTO",desc:"Os pontos desta mesa valem 15% a menos.",custo:.15},
  mao3:{nome:"Mão curta",curto:"MÃO CURTA",desc:'Só dá para marcar "fica" em 3 dados por vez.',custo:[.03,.03,.03,.03,.03,.04,.05,.06,.065,.07]},
  casa:{nome:"Casa trancada",curto:"TRANCA",desc:"Uma casa da cartela fica trancada até a rodada 8.",custo:[.075,.075,.075,.08,.085,.09,.095,.105,.11,.11]},
  pedagio:{nome:"Pedágio",curto:"PEDÁGIO",desc:"Cada casa riscada tira 10 pontos.",custo:[0,0,0,0,0,.005,.015,.035,.07,.13]},
  seca:{nome:"Boca seca",curto:"BOCA SECA",desc:"Jogadas de boca não valem bônus nesta mesa.",custo:.015},
  neblina:{nome:"Neblina",curto:"NEBLINA",desc:"A cartela não mostra quanto cada casa vale. Faça a conta antes de tocar.",custo:0}
};
var CASAS_TRANCA=["u6","u5","quadra","seq","full"];
function trancaveis(){return CASAS_TRANCA.filter(function(id){return !S||S.scores[0][id]==null})}
function sorteiaMald(){
  if(R.fase<FASE_MALD)return null;
  var ids=Object.keys(MALD).filter(function(id){
    return id!==R.maldUlt&&!(id==="casa"&&!trancaveis().length);   // uma por mesa; não repete a da mesa anterior
  });
  return ids[Math.floor(Math.random()*ids.length)];
}
function custoMald(){if(R.mald==="casa"&&!R.maldCasa)return 0;var c=R.mald&&MALD[R.mald]?MALD[R.mald].custo:0;return typeof c==="number"?c:c[Math.max(0,R.k-kAnt()-1)]}
function painelMald(){
  var m=MALD[R.mald];if(!m)return;
  var l=[m.desc];
  if(R.mald==="casa")l.push("Casa trancada: <b>"+CATS.filter(function(c){return c.id===R.maldCasa})[0].nome+"</b>.");
  l.push("Vencer a mesa dá uma opção a mais na caça-níquel.");
  abrePainel("Maldição: "+m.nome,l,[{txt:"OK"}]);
}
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
// ajuste fino da meta por fase, vindo do teste de balanceamento: o começo era fácil demais e o chefe final era mais fácil que a fase 9
var AJ_META=[1,1,1,1,1,1,1],META_MESA=[.73,.75,.84];   // fração do esperado de um jogador perfeito, por mesa (simrun7)   // nov/2026: início de bloco mais leve (3-4 rodadas de cartela vazia), fim de bloco mais duro
function kAnt(){return INI_BLOCO[R.fase]?0:RODADAS[R.fase-2]}   // rodadas do bloco já jogadas antes desta fase
function espBloco(n){return n>0?E3[n-1]+VELHA*LIN_ESP[n-1]:0}
function calcMeta(){   // meta = total do bloco ao fim desta fase; a maldição só pesa nos pontos esperados desta fase
  var f=META_MESA[(R.fase-1)>>1]||.7,m=f*espBloco(R.k)+TAXA*poder();
  m-=COMP*custoMald()*(temPerso("lobo")?2+.5*nivHab("lobo"):1)*f*(espBloco(R.k)-espBloco(kAnt()));   // lobo-guará: dobro
  m*=AJ_META[R.fase-1]||1;
  m*=1-.02*nivel("meta");   // balcão: meta mais leve
  return Math.max(5,Math.round(m/5)*5);
}
function brutoFase(){var t=total(S.scores[0])+(S.extraPts||0),f=1+((M&&M.gor)||0);return f!==1?Math.round(t*f):t}
function pontosFase(){
  var t=brutoFase();
  if(R&&R.mald==="imposto"&&R.base!=null&&t>R.base)t=R.base+Math.round((t-R.base)*.85);   // maldição Imposto: só o que entra nesta fase
  return t+(S.velha||0)+(R?R.cred:0);
}
function nomeCasa(c){if(!M)return c.nome;if(c.id==="u1"&&M.as>1)return c.nome+" ×"+M.as;return M.dobra[c.id]?c.nome+" ×2":c.nome}
function listaBonus(){return R.relics.length?R.relics.map(function(id){return bonusPor(id).nome}).join(", "):"nenhum bônus"}
function seis(a){var n=0;for(var i=0;i<5;i++)if(a[i]===6)n++;return n}
function tem666(a){   // exatamente três seis, lado a lado: dados 1-2-3, 2-3-4 ou 3-4-5
  return seis(a)===3&&((a[0]===6&&a[1]===6&&a[2]===6)||(a[1]===6&&a[2]===6&&a[3]===6)||(a[2]===6&&a[3]===6&&a[4]===6));
}

/* o 666: três ou mais seis na mesa deixam os seis vermelhos e soltam um diabinho correndo */
var DB_PAL={r:"#d63a2a",d:"#8f1b14",h:"#f0d8a8",w:"#fff2b0",k:"#2a0a0a",p:"#8a6a44"};
var DB_A=["...h......h...","...hh....hh...","....hrrrrrh...","...rrrrrrrrr..","...rwkrrwkrr..","...rrrrrrrrr..","....rrkkkrr...","....rrrrrrr...","..p..rrrrr....","..p.rrrrrrr...",".pppdrrrrrr.r.","..p.rrrrrrr.rr","..p..rr.rr.r..","..p.rr...rr...","....rr....rr..","...rr......rr."];
var DB_B=["...h......h...","...hh....hh...","....hrrrrrh...","...rrrrrrrrr..","...rwkrrwkrr..","...rrrrrrrrr..","....rrkkkrr...","....rrrrrrr...","..p..rrrrr....","..p.rrrrrrr...",".pppdrrrrrr.r.","..p.rrrrrrr.rr","..p..rrrrrr...","..p...rr.rr...","......rr.rr...","......rr..rr.."];
function somDiabo(){toca([123,110,98,87,82],.09,.14)}
function diabo(){
  somDiabo();
  if(semMovimento())return;
  var cv=$("diabo"),mr=$("mesa").getBoundingClientRect(),dr=$("dados").getBoundingClientRect(),K=3.4,W=14,H=16,dur=2200,ant=-1;
  var yb=dr.bottom-mr.top-H*K+6;
  cv.style.width=W*K+"px";cv.style.height=H*K+"px";cv.style.display="block";
  function pinta(f){var g=cv.getContext("2d");g.clearRect(0,0,W,H);(f?DB_B:DB_A).forEach(function(l,y){for(var x=0;x<l.length;x++){var c=DB_PAL[l[x]];if(c){g.fillStyle=c;g.fillRect(x,y,1,1)}}})}
  rodaCena(dur,function(t){
    var f=Math.floor(t/90)%2,x=Math.round((mr.width+10-(mr.width+80)*(t/dur))/4)*4,y=yb+(f?-2:0);
    if(f!==ant){ant=f;pinta(f)}
    cv.style.transform="translate("+x+"px,"+y+"px)";
  },function(){cv.style.display="none"},60);
}
function checa666(antes){
  if(!(tem666(S.dados)&&!tem666(antes)))return;
  var o=centro($("dados"));clarao("#8f1b14");tremer(2);particulas(o.x,o.y,40,VERM,{v:300});
  diabo();
}

/* run: início, fases, fim */
function novaRun(){cancelaCena();fecharInicio();$("painel").hidden=true;escolhePerso(novaRunCom)}
function novaRunCom(perso){try{if(arguments[0])localStorage.setItem("matraq-perso-ult",arguments[0])}catch(e){}
  R={v:4,perso:perso||"capivara",fase:1,k:0,relics:[],itens:[],cred:0,credProx:0,alvo:0,chefe:false,rext:false,cedo:false,estado:"jogando",slot:null,hist:[],mald:null,maldAnt:null,maldCasa:null};
  contaSt("noitadas");R.fichas=0;
  (function(){var nb=nivel("benc"),com=BONUS.filter(function(b){return b.t==="rel"&&b.r==="c"&&R.relics.indexOf(b.id)<0});
    for(var k=0;k<nb&&com.length;k++){var j=Math.floor(Math.random()*com.length);R.relics.push(com[j].id);com.splice(j,1)}
    if(nivel("item")){var its=BONUS.filter(function(b){return b.t==="item"&&(b.r==="c"||b.r==="i")});R.itens.push(its[Math.floor(Math.random()*its.length)].id)}})();
  if(R.perso==="onca"){var raras=BONUS.filter(function(b){return b.t==="rel"&&b.r==="r"});R.relics.push(raras[Math.floor(Math.random()*raras.length)].id);if(nivHab("onca")>=1){var ii=BONUS.filter(function(b){return b.t==="item"&&b.r==="i"});if(ii.length)R.itens.push(ii[Math.floor(Math.random()*ii.length)].id)}}   // onça: começa com uma bênção rara
  recalcMods();comecaFase(true);
}
function marcaIni(){if(R&&!R.ini&&R.fase===1)R.ini=R.relics.concat(R.itens)}
function comecaFase(mostra){marcaIni();
  R.chefe=!!CHEFES[R.fase];R.k=RODADAS[R.fase-1];R.duelo=DUELOS[R.fase]?{res:null}:null;
  var novo=!S||R.duelo||INI_BLOCO[R.fase];
  if(novo)S=novoEstado(1,[]);
  else{S.fim=false;S.vez=0;S.boca=false;S.guardado=[false,false,false,false,false];S.jogadas=0;S.extra=0;S.carta=null}
  if(!R.duelo&&nivel("sorte"))S.extra=(S.extra||0)+nivel("sorte");   // balcão: copo da sorte
  if(R.duelo){R.mald=null;R.maldCasa=null}
  else if(INI_BLOCO[R.fase]||(R.fase>=FASE_MALD&&R.maldMesa!==etapa(R.fase).mesa)){R.maldMesa=etapa(R.fase).mesa;R.mald=sorteiaMald();if(R.mald)R.maldUlt=R.mald;var tv=trancaveis();R.maldCasa=R.mald==="casa"?tv[Math.floor(Math.random()*tv.length)]:null}   // maldição da mesa
  R.cred=novo?R.credProx:(R.cred||0)+R.credProx;R.credProx=0;if(novo&&!R.duelo)R.cred+=3*nivel("gorj");   // balcão: couvertR.base=R.duelo?null:brutoFase();
  var aAnt=novo?0:(R.alvo||0);R.alvo=R.duelo?0:calcMeta();R.alvoAnt=aAnt;R.inicio=R.duelo?0:pontosFase();R.rext=false;R.lingua=false;R.lingN=0;modoLing=false;R.estado=R.duelo?"duelo":"jogando";R.slot=null;
  vendo=0;modoItem=-1;guardaInicioFase();
  desenha();salvaRun();
  if(mostra)abrePainelFase();
}
function abrePainelFase(){
  if(R.duelo){abrePainelDuelo();return}
  var m=R.mald&&MALD[R.mald],et=etapa(R.fase),iniMesa=!!INI_BLOCO[R.fase],l=[mapaNoite(R.fase)];
  abrePainel("Mesa "+et.mesa,l,[{txt:iniMesa?"SENTAR NA MESA":"CONTINUAR",cb:function(){
    faixa(iniMesa?"MESA "+et.mesa:"CONFERÊNCIA "+et.conf,iniMesa?"":"até a rodada "+R.k);tremer(1);
    if(m&&iniMesa)setTimeout(function(){if(!R)return;faixa(m.nome.toUpperCase(),"","m");clarao("#4a0c0c");tremer(2);somDiabo()},1250);
  }}]);
}
function faseDoBloco(){var b=R.fase<6?1:R.fase<11?2:3,i0=b===1?1:b===2?6:11,n=b===3?3:4;return {b:b,i:R.fase-i0+1,n:n}}
var cenaN=false;
function cenaNoite(){   // anima a mesa vazia (X1UI.pintaVazia, no bloco do X1) enquanto a noitada está na tela
  var c=$("cena-n");c.hidden=false;
  if(!cenaN&&typeof X1UI!=="undefined"&&X1UI&&X1UI.pintaVazia){
    cenaN=true;
    (function quadro(now){if(c.hidden){cenaN=false;return}X1UI.pintaVazia(c,now/1000);requestAnimationFrame(quadro)})(performance.now());
  }
}
function abrePainelDuelo(){
  var D=DUELOS[R.fase],L=limitesDuelo(D),l=[mapaNoite(R.fase)];
  abrePainel(R.fase>=FASES?"Chefe final: "+D.nome:R.chefe?"Chefe: "+D.nome:"Duelo: "+D.nome,l,[{txt:"COMEÇAR DUELO",cb:abrirDuelo}]);
}
function abrirDuelo(){
  var D=DUELOS[R.fase];
  X1UI.abrir({tag:"D"+(DU_ORD.indexOf(R.fase)+1),rodadas:D.rod,limites:limitesDuelo(D),look:D.look,nome:D.nome,pensa:D.pensa,forca:D.forca,erro:D.erro,podTxt:D.pod,
    pontosEu:function(id,d,boca){var p=pontos(CATS.filter(function(c){return c.id===id})[0],d,boca);return M&&M.gor&&p>0?Math.round(p*(1+M.gor)):p},   // relíquias e gorjeta valem no duelo
    ext:extDuelo(),
    aoFim:fimDuelo,aoSair:function(){abrirInicio(false)}});
}
// tudo o que a noitada dá ao jogador, levado para o duelo: quarto lance, dados coloridos, itens, rolamento extra, combo de cores, consolação e gorjeta
function extDuelo(){
  return {
    lances:3+(M&&M.lance?1:0),velha:VELHA,tampa:nivel("tampa")>0,ptsIni:5*nivel("saca"),
    classeDado:function(i,v,lancou){var cl="";if(!M)return cl;
      M.gem.forEach(function(x){if(x.i===i){cl+=" m-gem";if(lancou&&v===x.f)cl+=" dup"}});
      if(M.verm===i){cl+=" m-verm";if(lancou&&v===1)cl+=" vale6"}if(M.azul===i)cl+=" m-azul";return cl},
    extraAoAnotar:function(id,p,d){var x=0,t=[],c;
      if(M&&M.consol&&p===0){x+=5;t.push("consolação")}
      c=p>0?comboCores(d):0;if(c){x+=c;t.push("cores")}
      if(x&&M&&M.gor)x=Math.round(x*(1+M.gor));
      return {pts:x,txt:t.join(" + ")}},
    itens:function(){return R.itens.map(function(id){var b=bonusPor(id);return {id:b.id,nome:b.nome,curto:b.curto,desc:b.desc,carta:b.carta||null,cor:RAR_COR[b.r]}})},
    gastaItem:function(i){R.itens.splice(i,1);salvaRun()},
    rolext:function(){return M&&M.rolext?{usado:!!R.rext}:null},
    bencaos:function(){return R.relics.map(function(id){var b=bonusPor(id);return {nome:b.nome,desc:b.desc,cor:RAR_COR[b.r]}})},
    usaRext:function(){R.rext=true;salvaRun()},
    perso:function(){var id=R.perso||"capivara";return {id:id,curto:({capivara:"Calma",tamandua:"Língua",arara:"Olho vivo",lobo:"Notívago",onca:"Rainha",purim:"Faro"})[id]||"Bênçãos"}}
  };
}
function fimDuelo(res){
  if(!R)return;
  R.duelo={res:res};R.hist.push({f:R.fase,pts:res.eu,alvo:res.ele,duelo:1});salvaRun();
  if(res.vence&&R.fase===2)liberaMeta("capivara","Capivara");if(res.vence&&R.fase===4)liberaMeta("lobo","Lobo-guará");
  if(res.vence){ganhaFichas(3+(res.bomba?2:0));contaSt("duelos");contaSt("fases");
    if(nivel("garcom")&&R.itens.length<MAX_ITENS){var ic=BONUS.filter(function(b){return b.t==="item"&&b.r==="c"});if(ic.length){R.itens.push(ic[Math.floor(Math.random()*ic.length)].id);salvaRun()}}}
  if(!res.vence)encerraRun(false,res.eu);
  else if(R.fase>=FASES)encerraRun(true,res.eu);
  else abrirSlot(false);
}
function fimDeFase(){
  var pts=pontosFase();
  if(!R.hist.length||R.hist[R.hist.length-1].f!==R.fase)R.hist.push({f:R.fase,pts:pts,alvo:R.alvo});
  setTimeout(function(){
    if(!R)return;
    if(pts<R.alvo){encerraRun(false,pts);return}
    if(R.fichaFase!==R.fase){R.fichaFase=R.fase;ganhaFichas(3);contaSt("fases")}
    if(R.fase===1&&pts>=120)liberaMeta("tamandua","Tamanduá");if(nivelMaq(pts)===2)liberaMeta("arara","Arara-azul");   // mesa vencida: 3 fichas
    if(R.fase>=FASES)encerraRun(true,pts);
    else if(SLOT_FASES[R.fase])abrirSlot(false);
    else passaFase(pts);
  },600);
}
function passaFase(pts){
  if(R.estado!=="passou"){var nv=Math.max(0,nivelMaq(pts));R.gorjNv=nv;R.gorjCasa=GORJ_CASA[nv]+2*nivel("gorj");R.credProx=(R.credProx||0)+R.gorjCasa}
  R.estado="passou";salvaRun();
  var du=DUELOS[R.fase+1],gj=R.gorjCasa||0,et=etapa(R.fase);
  abrePainel(et.conf>=et.n?"Mesa "+et.mesa+" fechada":"Conferência "+et.conf+" ok",['<span class="pn-meta"><b>'+pts+'</b> de '+R.alvo+'</span>',
    gj?"Gorjeta da casa: <b>+"+gj+"</b> na próxima.":"",du?"Agora: duelo com <b>"+du.nome+"</b>.":""].filter(Boolean),
    [{txt:"CONTINUAR",cb:function(){if(!R)return;R.fase++;comecaFase(true)}}]);
}
var RECORDE_K="matraq-recorde-v1",BONUS_BC=100;
function recorde(){try{return parseInt(localStorage.getItem(RECORDE_K),10)||0}catch(e){return 0}}
function pontosEtapa(h){return h.pts+(h.pts>=h.alvo?h.pts-h.alvo:0)}   // cartela inteira + sobra (acima da meta / vantagem sobre o rival) conta em dobro
function pontosNoite(){var t=0;if(!R)return 0;(R.hist||[]).forEach(function(h){t+=pontosEtapa(h)});return t+(R.bcBonus?BONUS_BC:0)}
function melhor(){try{return parseInt(localStorage.getItem("matraq-melhor-v7"),10)||0}catch(e){return 0}}
function encerraRun(venceu,pts){
  if(!venceu&&usaSegundaChance()){somAnota(0);clarao("#4a0c0c");tremer(2);return}
  if(venceu){ganhaFichas(10);contaSt("vitorias")}
  var feitas=venceu?FASES:R.fase-1;
  R.estado="fim";if(venceu)R.bcBonus=1;
  var noite=pontosNoite(),recAnt=recorde(),novoRec=noite>recAnt;
  try{if(novoRec)localStorage.setItem(RECORDE_K,String(noite))}catch(e){}
  try{if(feitas>melhor())localStorage.setItem("matraq-melhor-v7",String(feitas))}catch(e){}
  limpaRun();
  if(venceu){somFim();clarao("#e3b341");chuva(OURO,160);setTimeout(function(){chuva(OURO,120)},500)}
  else{somAnota(0);clarao("#4a0c0c");tremer(3)}
  var du=R.duelo&&R.duelo.res,D=DUELOS[R.fase],novaOnca=venceu&&persoLibera("onca");
  abrePainel(venceu?"Noitada completa!":"Noitada encerrada",[
    novaOnca?'<b style="color:#e3b341">Onça-pintada liberada!</b>':"",
    venceu?'<span class="pn-meta">Você venceu o <b>Black Cat</b>!</span>':
      du?'<span class="pn-meta"><b>'+du.eu+'</b> × '+du.ele+'</span>'+(du.bomba?"A garrafa estourou na sua cara.":D.nome+" venceu."):
      '<span class="pn-meta"><b>'+pts+'</b> de '+R.alvo+'</span>Faltaram '+(R.alvo-pts)+'.',
    'Pontos da noite: <b style="font-size:1.35em;color:#8a1414">'+noite.toLocaleString("pt-BR")+'</b>'+(novoRec?' <b style="color:#a8560e">· Novo recorde!</b>':'<span class="pn-pouco">Recorde: '+recAnt.toLocaleString("pt-BR")+'</span>'),
    "Chegou até: <b>"+melhorTxt(feitas)+"</b>",
    '<b style="color:#c98a1a">+'+(R.fichas||0)+' fichas</b> <span class="pn-pouco">(total '+lerSave().fichas+')</span>'].filter(Boolean),
    [{txt:"NOVA NOITADA",cb:novaRun},{txt:"MENU",cls:"opc",cb:function(){abrirInicio(false)}}]);
}


