/* ---------- Noitada sem fim: jornada de 50 mesas ----------
   Laço: ESCOLHER (3 opções com tipo, recompensa e risco) → JOGAR → VENCER (Bronze/Prata/Ouro) → RECOMPENSA → AVANÇAR.
   Toda opção escolhida conta como uma mesa da jornada (R.mesa, 1..50), seja jogo ou não. A mesa 50 é o Black Cat.
   Duelos e chefes aparecem por sorte, com chance que cresce a cada mesa e zera quando acontecem (SF_CHANCE).
   Vidas: começa com 1, máximo 3, muito difíceis de ganhar. Perder com vida extra repete a mesa do zero (snapshot do começo da mesa).
   Estado da jornada (fica em R): mesa, vidas, caixa, multAdd/multX, multN, pD/pC (passos desde o último duelo/chefe), ult, ops.
   As mesas usam o motor da Noitada: cada uma ganha um índice próprio (a partir de SF_OFF) nas tabelas RODADAS/DUELOS/CHEFES. */
var SF_OFF=100,SF_MESAS=50,SF_VIDA_INI=1,SF_VIDA_MAX=3,SF_META=.6,SF_RIVAL=.65,SF_JORNADA=2;
// ===== AJUSTES (tudo num lugar só) =====
var SF_CURVA={ini:.8,rampa:10,lin:.115,pot:1,quad:.0114};          // meta e rivais: 1 + lin·(m-1)^pot + quad·(m-1)²; nas 10 primeiras mesas começa em 80% (calibrado com robô em jornadas longas, dez/2026)
var SF_PRATA=1.35,SF_OURO=1.75;                                     // medalhas da Noitada sem fim: Prata e Ouro mais longe da meta que na Noitada (1,25 e 1,5)
var SF_CHANCE={duelo:{base:.07,fim:.25},chefe:{min:6,passo:.03},max:.9};   // duelo: (base+(fim-base)·(m/50)²)·passos · chefe: passo·(passos-min+1)·(1+m/50)
var SF_VIDA_CH={chefe:.35,mesa:.03,mesaMin:10};                     // vida: 35% como prêmio de chefe; 3% como recompensa de mesa (só a partir da 10, só com Ouro)
var SF_PRECO={c:7,i:12,r:18,l:28},SF_PRECO_MULT={c:20,i:30,r:42,l:60},SF_MULT_SOBE=1.35;   // o Mult encarece 35% a cada compra
var SF_MAT_BASE=120;                                                // medidor: enche a cada ~120 pontos BASE (sem Mult)
var SF_MEDALHA=["Bronze","Prata","Ouro"];
var SF_REC={caixa:"Caixa",bencao:"Bênção",item:"Item",maquina:"Caça-níquel",mult:"Mult",fichas:"Fichas",vida:"Vida"};
var SF_REC_PESO={caixa:3,bencao:2,item:2,maquina:2,mult:2,fichas:1};   // Mult aparece mais, mas vale pouco por vez (menos sorte/azar)
var SF_ICONE={mesa:0,duelo:0,slot:1,balcao:2,blackcat:3,treino:4,evento:5,chefe:6};
var SF_NOMES={0:["Caco","Toco","Bolinha","Rex","Tico","Pipoca"],2:["Lalau","Ligeiro","Dedé","Gatuno"]};
var SF_CHEFES=[{look:1,nome:"Madame Oracular",curto:"Sra.Oracular",pod:"Previsão · Neblina"},{look:2,nome:"Lalau, o Ligeiro",curto:"Lalau",pod:"Mão leve"}],
    SF_FINAL={look:4,nome:"Black Cat",pod:"Previsão · Mão leve · Tranca"};
var SF_PORTA={mesa:{t:"MESA",d:""},duelo:{t:"DUELO",d:""},balcao:{t:"BALCÃO DO JASPER",d:"gastar o caixa"},blackcat:{t:"BALCÃO DO BLACK CAT",d:"melhorias fixas com fichas"},slot:{t:"CAÇA-NÍQUEL",d:"uma máquina comum"},treino:{t:"MESA DE TREINO",d:"o Jasper ensina macetes (fichas)"},evento:{t:"EVENTO DO BAR",d:"escolha com risco"},chefe:{t:"CHEFE",d:""}};
var SF_FORA=["slot","balcao","evento","blackcat","treino"];        // opções sem jogo (também contam como mesa)

function multAtual(){return R&&R.semfim?Math.round((1+(R.multAdd||0))*(R.multX||1)*10)/10:1}
function sfM(){return Math.max(1,R.mesa||1)}
function sfEscala(m){m=m||sfM();var k=m-1,c=SF_CURVA;return (1+c.lin*Math.pow(k,c.pot)+c.quad*k*k)*(c.ini+(1-c.ini)*Math.min(1,k/c.rampa))}
function sfPr(){return Math.pow(1.012,sfM()-1)}   // preços e caixa sobem devagar
function sfPreco(b){return b.t==="mult"?Math.round(SF_PRECO_MULT[b.r]*sfPr()*Math.pow(SF_MULT_SOBE,R.multN||0)):Math.round(SF_PRECO[b.r]*sfPr())}
function sfChanceDuelo(m,p){var c=SF_CHANCE.duelo;return p<1?0:Math.min(SF_CHANCE.max,(c.base+(c.fim-c.base)*Math.pow(m/SF_MESAS,2))*p)}
function sfChanceChefe(m,p){var c=SF_CHANCE.chefe;return p<c.min?0:Math.min(SF_CHANCE.max,c.passo*(p-c.min+1)*(1+m/SF_MESAS))}
function sfVidaMais(){if(R.vidas>=SF_VIDA_MAX)return false;R.vidas++;return true}   // único jeito de ganhar vida (respeita o máximo)
function sfVidas(){var h="";for(var i=0;i<SF_VIDA_MAX;i++)h+=sfIc(i<R.vidas?0:1);return '<span class="sf-vids">'+h+'</span>'}
function sfLinha(){return '<span class="sf-info"><span>'+sfIc(9)+'Mesa <b>'+sfM()+'</b>/'+SF_MESAS+'</span>'+sfVidas()+'<br><span>'+sfIc(5)+'<b>'+(R.caixa||0)+'</b></span><span>'+sfIc(7)+'<b>×'+String(multAtual()).replace(".",",")+'</b></span></span>'}

function sfInicia(){   // chamado por novaRunCom quando sf
  R.jornada=SF_JORNADA;R.fase=SF_OFF+1;R.mesa=1;R.vidas=SF_VIDA_INI;R.caixa=0;R.multAdd=0;R.multX=1;R.multN=0;R.salas={};R.pD=1;R.pC=1;R.ult="mesa";R.ops=null;
  R.salas[R.fase]={tipo:"mesa",mesa:1,rec:"caixa",risco:null};sfAplicaTudo();
}
function sfAplica(f){
  var s=R.salas[f];if(!s)return;
  if(s.tipo==="mesa"){RODADAS[f-1]=10;INI_BLOCO[f]=1;delete SLOT_FASES[f];delete DUELOS[f];delete CHEFES[f]}
  else if(s.rival){DUELOS[f]=s.rival;RODADAS[f-1]=0;delete INI_BLOCO[f];delete SLOT_FASES[f];if(s.tipo==="chefe")CHEFES[f]=1;else delete CHEFES[f]}
}
function sfAplicaTudo(){FASES=R&&R.semfim?99999:5;if(R&&R.semfim)Object.keys(R.salas||{}).forEach(function(f){sfAplica(+f)})}
function sfRival(chefe,niv,m){   // niv: 0 fraco, 1 médio, 2 forte
  var esc=sfEscala(m),b,dif=[.85,.95,1.07][niv||0];
  if(chefe)b=chefe==="final"?SF_FINAL:SF_CHEFES[Math.floor(Math.random()*SF_CHEFES.length)];
  else{var look=m>12&&Math.random()<.4?2:0,nm=SF_NOMES[look];b={look:look,nome:nm[Math.floor(Math.random()*nm.length)],pod:look===2?"Mão leve":""}}
  return {look:b.look,nome:b.nome,curto:b.curto,pod:b.pod,rod:10,
    l0:Math.max(45,(chefe?62:75)-m),pensa:chefe||m>6?1:0,erro:chefe?0:Math.max(0,.7-.05*m),
    forca:Math.max(0,Math.round((esc*(chefe?1.05:.9*dif)*SF_RIVAL-1)*100)/100),escL:esc};
}

/* ---------- ESCOLHER: 3 opções a cada mesa ---------- */
function sfSorteiaRec(m){
  if(m>=SF_VIDA_CH.mesaMin&&R.vidas<SF_VIDA_MAX&&Math.random()<SF_VIDA_CH.mesa)return "vida";
  var t=0,k;for(k in SF_REC_PESO)t+=SF_REC_PESO[k];var x=Math.random()*t;
  for(k in SF_REC_PESO){x-=SF_REC_PESO[k];if(x<0)return k}return "caixa";
}
function sfGeraOps(m){
  if(m>=SF_MESAS)return [{tipo:"chefe",final:1,rec:"vida"}];
  if(R.pD>=1&&Math.random()<sfChanceChefe(m,R.pC))return [{tipo:"chefe",rec:R.vidas<SF_VIDA_MAX&&Math.random()<SF_VIDA_CH.chefe?"vida":"bencao"}];
  if(Math.random()<sfChanceDuelo(m,R.pD)){var u=[];return [0,1,2].map(function(n){var r;do r=sfSorteiaRec(m);while(r==="vida"&&n<2||u.indexOf(r)>=0&&u.length<3);u.push(r);return {tipo:"duelo",niv:n,rec:r}})}
  var ops=[],usadas=[],fora=SF_FORA.indexOf(R.ult)<0&&Math.random()<.6;   // depois de uma opção sem jogo, as 3 são jogáveis
  if(fora){var f=SF_FORA[Math.floor(Math.random()*SF_FORA.length)];ops.push({tipo:f})}
  while(ops.length<3){var rec=sfSorteiaRec(m);if(usadas.indexOf(rec)>=0)continue;usadas.push(rec);
    var x=Math.random(),risco=m<3?null:x<.25?"maldicao":x<.4?"meta":null;ops.push({tipo:"mesa",rec:rec,risco:risco})}
  mistura(ops);return ops;
}
/* ---------- ESCOLHER em cards: as 3 opções como cartas em leque (só visual; a lógica é a de sfGeraOps) ----------
   1º toque: levanta o card e mostra os detalhes · 2º toque (ou ESCOLHER): confirma. CSS em 31-escolha-em-cards.css. */
var SF_CARD_ICO={caixa:["st",6],fichas:["fi",0],bencao:["sm",1],item:["sm",2],mult:["st",7],maquina:["mi",1],vida:["st",0],balcao:["st",6],blackcat:["fi",0],treino:["fi",0],evento:["mi",5],slot:["mi",1]};
var SF_CARD_NOME={caixa:"Caixa",fichas:"Fichas",bencao:"Bênção",item:"Item",mult:"Mult",maquina:"Caça-níquel",vida:"Vida",balcao:"Compras",blackcat:"Melhorias",treino:"Macetes",evento:"Surpresa",slot:"Máquina"};
var SF_CARD_TIT={mesa:"Mesa",duelo:"Duelo",chefe:"Chefe",slot:"Caça-níquel",evento:"Evento do bar",balcao:"Balcão do Jasper",treino:"Mesa de treino",blackcat:"Black Cat"};
var SF_CARD_DICA={mesa:"Uma cartela inteira. A medalha (Bronze, Prata ou Ouro) define o tamanho do prêmio.",duelo:"Vença o rival para levar o prêmio. Quanto mais forte, melhor o prêmio.",chefe:"Um chefe com poderes. Não dá para fugir.",
  slot:"Uma rodada de caça-níquel. Não é jogo, mas conta como mesa.",evento:"Uma escolha com risco no meio do bar.",balcao:"Gaste o caixa com o Jasper.",treino:"Melhorias permanentes com fichas.",blackcat:"Melhorias permanentes com fichas.",final:"O dono da casa. Vença e a jornada termina."};
var SF_RIS={nada:["Sem risco","#3f6e45","#9bd8a2"],mald:["Maldição","#9a4ad0","#e0a8ff"],meta:["Meta +20%","#d0602a","#ffb07a"],duelo:["Rival","#d63a2a","#ff9a8a"],chefe:["Chefe","#b04ad6","#f0b8ff"]};
function sfCardTier(o){   // só para a apresentação: 0 comum · 1 incomum · 2 rara · 3 lendária
  if(o.final||o.rec==="vida")return 3;if(o.tipo==="chefe")return 2;
  var t=o.tipo==="duelo"?o.niv:o.risco?1:0;if(o.rec==="mult"||o.rec==="maquina")t++;return Math.min(3,t)}
function sfCardRis(o){return o.tipo==="chefe"?"chefe":o.tipo==="duelo"?"duelo":o.risco==="maldicao"?"mald":o.risco==="meta"?"meta":"nada"}
function sfRiIco(k){
  if(k==="nada")return '<i class="ri"><svg viewBox="0 0 10 10" width="20" height="20" shape-rendering="crispEdges"><path fill="#6fd27a" d="M1 1h8v4h-1v2h-1v1h-1v1h-2v-1h-1v-1h-1v-2h-1z"/><path fill="#0c2412" d="M3 5h1v1h1v-1h1v-1h1v1h-1v1h-1v1h-1v-1h-1z"/></svg></i>';
  if(k==="mald")return '<i class="ri"><svg viewBox="0 0 8 8" width="20" height="20" shape-rendering="crispEdges"><path fill="#e0a8ff" d="M2 0h4v1h1v3h-1v1h-1v1h-2v-1h-1v-1h-1v-3h1z"/><path fill="#1a0626" d="M2 2h1v1h-1zM5 2h1v1h-1zM3 4h2v1h-2z"/><path fill="#e0a8ff" d="M2 6h1v1h-1zM4 6h1v2h-1zM6 6h-1v1h1z"/></svg></i>';
  if(k==="meta")return '<i class="ri"><svg viewBox="0 0 8 8" width="20" height="20" shape-rendering="crispEdges"><path fill="#ff8a4a" d="M3 0h2v1h1v1h1v1h1v1h-2v4h-4v-4h-2v-1h1v-1h1v-1h1z"/></svg></i>';
  if(k==="duelo")return '<i class="ri" style="background:url(assets/semfim/fx/enc_duelo.png?00000000) 9% 50%/1100% auto no-repeat"></i>';
  return '<i class="ri mi" style="--k:6;background-size:700% 100%"></i>'}
var SF_ILU={mesa:0,duelo:1,chefe:2,slot:3,evento:4,balcao:5,treino:6,blackcat:7};
var SF_ICO_REC={caixa:0,fichas:1,bencao:2,item:3,mult:4,maquina:5,vida:6,balcao:0,blackcat:1,treino:1,evento:7,slot:5};
var SF_ICO_RIS={mald:0,meta:1,duelo:2,chefe:3,nada:5};
function sfCard(o,i){   // moldura própria por encontro (assets/semfim/cards): título na fita, ilustração, recompensa e risco nas duas faixas, selo de raridade
  var t=o.final?"blackcat":o.tipo,rec=o.rec||o.tipo,r=sfCardTier(o),rk=sfCardRis(o),RS=SF_RIS[rk],fora=SF_FORA.indexOf(o.tipo)>=0;
  var em=o.tipo==="duelo"?"nível "+SF_MEDALHA[o.niv]:rec==="vida"?"só com Ouro":o.tipo==="chefe"?"nível Ouro":fora?"sem jogo":o.risco?"+1 nível":"pela medalha";
  var tit=o.final?"BLACK CAT":({mesa:"MESA",duelo:"DUELO",chefe:"CHEFE",slot:"MÁQUINA",evento:"EVENTO",balcao:"BALCÃO",treino:"TREINO",blackcat:"BLACK CAT"})[t];
  var aura=o.tipo==="chefe"?'<div class="aura" style="--r:'+(o.final?3:2)+'"></div>':"";
  var fumo=rk==="mald"?'<div class="fumo">'+[10,35,60,85].map(function(x,k){return '<i style="left:'+x+'%;animation-delay:'+(-k*.75)+'s"></i>'}).join("")+'</div>':"";
  var fa=r>=2?'<div class="faisca">'+[[12,34],[82,30],[18,60],[84,56],[50,32]].slice(0,r===3?5:3).map(function(p,k){return '<i style="left:'+p[0]+'%;top:'+p[1]+'%;animation-delay:'+(k*.35)+'s"></i>'}).join("")+'</div>':"";
  var rb=rk==="duelo"?["Fraco","Médio","Forte"][o.niv]+' <span class="pip">'+"●●●".slice(0,o.niv+1)+'<em>'+"●●●".slice(o.niv+1)+'</em></span>':o.final?"Final":RS[0];
  return '<div class="card c2 t-'+t+' r'+r+'" style="--i:'+i+'" data-i="'+i+'" role="button" tabindex="0"><div class="flut"><div class="mold2" style="background-image:url(assets/semfim/cards/moldura_'+t+'.png?00000000)">'+fumo+
    '<div class="jan2"><div class="raios"></div>'+aura+'<div class="ilu2" style="--k:'+SF_ILU[t]+'"></div></div>'+
    '<div class="tit2">'+tit+'</div><div class="selo" style="--r:'+r+'"></div>'+
    '<div class="rec2"><i class="ico2" style="--k:'+SF_ICO_REC[rec]+';--l:0"></i><span><b>'+(SF_CARD_NOME[rec]||rec)+'</b><em>'+em+'</em></span></div>'+
    '<div class="ris2'+(rk!=="nada"?" perigo":"")+'" style="--rc:'+RS[1]+';--rt:'+RS[2]+'"><i class="ico2" style="--k:'+SF_ICO_RIS[rk]+';--l:1"></i><b>'+rb+'</b></div>'+
    '</div>'+fa+'</div><button class="escolher" type="button">ESCOLHER</button></div>';
}
function sfDet(o){
  if(!o)return '<h3>Três caminhos</h3><div class="sx-dica">Toque num card para ver os detalhes. Compare recompensa e risco antes de escolher.</div>';
  var rk=sfCardRis(o),r=sfCardTier(o),rec=o.rec||o.tipo,t=o.final?"final":o.tipo;
  return '<h3>'+(o.final?"Black Cat · mesa final":SF_CARD_TIT[o.tipo])+'</h3><div class="sx-l"><b>Recompensa:</b> '+(SF_CARD_NOME[rec]||rec)+' <span style="color:'+["#7a7060","#2f8a3a","#1f6fb0","#b07a00"][r]+'">('+RAR_NOME[RAR_ORDEM[r]]+')</span></div>'+
    '<div class="sx-l"><b>Risco:</b> '+(rk==="duelo"?"rival "+["fraco","médio","forte"][o.niv]:SF_RIS[rk][0].toLowerCase())+'</div><div class="sx-dica">'+SF_CARD_DICA[t]+'</div>';
}
function sfFechaCards(){var e=$("sfx");if(e)e.remove()}
function sfPortas(){
  if(R.premioSlot!=null){var n=R.premioSlot;R.premioSlot=null;R.slotPorta=1;R.maqNiv=n;R.duelo=null;R.mald=null;salvaRun();abrirSlot(false);return}   // recompensa "caça-níquel" da mesa anterior
  var m=sfM()+1;
  if(!R.ops||R.ops.f!==R.fase){R.ops={f:R.fase,l:sfGeraOps(m)};salvaRun()}   // sorteio fica salvo: recarregar não muda as opções
  var ops=R.ops.l,sub=ops[0].final?"O DONO DA CASA":ops[0].tipo==="chefe"?"UM CHEFE BLOQUEIA O CAMINHO":ops[0].tipo==="duelo"?"ESCOLHA SEU RIVAL":"ESCOLHA SEU CAMINHO";
  R.estado="portas";salvaRun();$("painel").hidden=true;sfFechaCards();
  var vid="";for(var v=0;v<SF_VIDA_MAX;v++)vid+='<i class="ic st" style="--k:'+(v<R.vidas?0:1)+'"></i>';
  var w=document.createElement("div");w.id="sfx";if(!(fxOk()&&fxN()>=2))w.className="calmo";
  w.innerHTML='<div class="sx-luz"></div><button class="fecha" type="button">Sair</button><div class="sx-topo"><div class="sx-correntes"></div><div class="sx-placa"><h1>MESA '+m+'</h1><small>'+sub+'</small></div>'+
    '<div class="sx-hud"><span>'+vid+'</span><span><i class="ic st" style="--k:6"></i>'+(R.caixa||0)+'</span><span><i class="ic st" style="--k:7"></i>×'+String(multAtual()).replace(".",",")+'</span></div></div>'+
    '<div class="sx-mao">'+ops.map(sfCard).join("")+'</div><div class="sx-det">'+sfDet(null)+'</div>';
  document.body.appendChild(w);
  var ativo=-1,foi=false;
  w.querySelector(".fecha").addEventListener("click",function(){sfFechaCards();abrirInicio(false)});
  w.querySelector(".sx-mao").addEventListener("click",function(e){
    var c=e.target.closest(".card");if(!c||foi)return;var i=+c.dataset.i,cs=[].slice.call(w.querySelectorAll(".card"));
    if(e.target.closest(".escolher")||ativo===i){   // confirma
      foi=true;somAnota(1);
      if(!fxOk()){sfFechaCards();sfEntra(i);return}
      cs.forEach(function(x){x.style.animation="none";x.classList.remove("ativo","apaga");x.classList.add(x===c?"vai":"cai")});
      var r=c.getBoundingClientRect();fxEv("estouro",{x:r.left+r.width/2,y:r.top+r.height/2-30,n:Math.min(3,sfCardTier(ops[i])+1),esc:2});
      setTimeout(function(){sfFechaCards();if(R&&R.estado==="portas")sfEntra(i)},380);return}
    ativo=i;somFica(true);cs.forEach(function(x,k){x.style.animation="none";x.classList.toggle("ativo",k===i);x.classList.toggle("apaga",k!==i)});w.querySelector(".sx-det").innerHTML=sfDet(ops[i]);
  });
}
function sfEntra(i){
  var o=R.ops&&R.ops.l[i];if(!o)return;var tipo=o.tipo;
  R.ops=null;R.mesa=sfM()+1;R.ult=tipo;
  R.pD=tipo==="duelo"||tipo==="chefe"?0:(R.pD||0)+1;   // logo depois de um duelo/chefe a chance de duelo é 0 (nunca dois seguidos)
  R.pC=tipo==="chefe"?0:(R.pC||0)+1;
  var s={tipo:tipo,mesa:R.mesa,rec:o.rec||null,risco:o.risco||null,niv:o.niv||0};
  if(tipo==="duelo"||tipo==="chefe")s.rival=sfRival(tipo==="chefe"?(o.final?"final":true):false,o.niv,R.mesa);
  R.salas[R.fase]=s;sfAplica(R.fase);fxEv("encontro",{tipo:tipo,final:o.final});
  if(tipo==="mesa"&&o.risco==="meta")R.metaProx=1.2;
  if(tipo==="balcao"){R.estado="balcao";salvaRun();sfBalcao();return}
  if(tipo==="evento"){R.estado="evento";salvaRun();sfEvento();return}
  if(tipo==="slot"){R.duelo=null;R.mald=null;R.slotPorta=1;R.maqNiv=0;abrirSlot(false);return}
  if(tipo==="treino"){R.estado="treino";salvaRun();SO_VER=false;$("tr-voltar").textContent="SAIR";abreTreino();return}
  if(tipo==="blackcat"){R.estado="blackcat";salvaRun();SO_VER=false;$("bc-voltar").textContent="SAIR";abreBalcao();return}
  comecaFase(true);
}
function sfSegue(){R.loja=null;R.ev=null;R.slotPorta=0;R.fase++;comecaFase(true)}   // opção sem jogo terminada

/* ---------- RECOMPENSA: dada uma vez só (R.recF), conforme a medalha ---------- */
function sfMedalha(pts){return Math.max(0,nivelMaq(pts))}
function sfPegaRar(t,r){var k=RAR_ORDEM.indexOf(r);for(var d=0;d<4;d++){var rr=RAR_ORDEM[Math.max(0,k-d)],pool=BONUS.filter(function(b){return b.t===t&&b.r===rr&&!(t==="rel"&&R.relics.indexOf(b.id)>=0)});if(pool.length)return pool[Math.floor(Math.random()*pool.length)]}return null}
function sfRecompensa(niv){   // niv = medalha (0 Bronze, 1 Prata, 2 Ouro); devolve o texto do painel
  if(R.recF===R.fase)return R.recTxt||"";R.recF=R.fase;
  var s=R.salas[R.fase]||{},rec=s.rec||"caixa",n=Math.min(3,niv+(s.risco?1:0)),rar=RAR_ORDEM[n],t,b;
  var caixa=function(v){v=Math.round(v*sfPr());R.caixa=(R.caixa||0)+v;return "<b>+"+v+"</b> no caixa"};
  if(rec==="vida")t=niv>=2&&sfVidaMais()?"<b>+1 vida</b>!":caixa(5)+(niv<2?" (a vida só vinha com Ouro)":" (vidas no máximo)");
  else if(rec==="caixa")t=caixa([4,7,12,18][n]);
  else if(rec==="bencao"){b=sfPegaRar("rel",rar);if(b){aplicaBonus(b);fxEv("bencao",{b:b});t="Bênção: <b>"+b.nome+"</b>"}else t=caixa(8)}
  else if(rec==="item"){b=R.itens.length<MAX_ITENS&&sfPegaRar("item",rar);if(b){aplicaBonus(b);fxEv("bencao",{b:b});t="Item: <b>"+b.nome+"</b>"}else t=caixa(6)+" (bolso cheio)"}
  else if(rec==="mult"){var v=[.25,.5,.75,1][n];R.multAdd=(R.multAdd||0)+v;t="<b>+"+String(v).replace(".",",")+" Mult</b>"}
  else if(rec==="fichas"){var f=[2,4,6,8][n];ganhaFichas(f);fxEv("fichas",{n:12+4*f,cor:3});t="<b>+"+f+" fichas</b>"}
  else if(rec==="maquina"){R.premioSlot=Math.min(1,n);t="Caça-níquel de <b>"+MAQ_NOME[R.premioSlot]+"</b> a seguir"}
  R.recTxt='<span class="sf-medalha m'+niv+'"><i class="fx-med" style="--r:'+niv+'"></i>'+SF_MEDALHA[niv]+'</span> '+t;salvaRun();fxEv("medalha",{niv:niv});return R.recTxt;
}

/* ---------- SAIR DA MESA: só depois do Ouro, termina a mesa pelo fluxo normal ---------- */
function sfPodeEncerrar(){return !!(R&&R.semfim&&!R.duelo&&S&&!S.fim&&R.estado==="jogando"&&R.alvo&&pontosFase()>=alvoOuro())}
function sfEncerra(){
  if(!sfPodeEncerrar())return;
  abrePainel("Sair da mesa?",["Você já garantiu o <b>Ouro</b>. Sair agora leva a recompensa e segue para a próxima escolha."],
    [{txt:"SAIR DA MESA",cb:function(){if(!sfPodeEncerrar())return;S.fim=true;desenha();salvaRun();fimDeFase()}},{txt:"CONTINUAR JOGANDO",cls:"opc",cb:function(){}}]);
}

/* ---------- perder com vida extra: gasta a vida e repete a mesa do zero ---------- */
function sfPerdeVida(){
  if(!R.snap)return false;
  var o=JSON.parse(R.snap),v=R.vidas-1,fi=R.fichas;
  R=o.R;S=o.S;R.vidas=v;R.fichas=fi;R.snap=null;recalcMods();guardaInicioFase();   // volta ao começo da mesa: cartela vazia, mesma meta e maldição
  vendo=0;modoItem=-1;desenha();salvaRun();
  somAnota(0);clarao("#4a0c0c");tremer(3);
  abrePainel("Perdeu uma vida",['<span class="sf-faixa vida"></span>',sfVidas()+'<i class="sf-st sf-quebra"></i>',(R.duelo?"O duelo":"A mesa")+" recomeça do zero."],[{txt:"TENTAR DE NOVO",cb:function(){if(R)abrePainelFase()}}]);
  return true;
}

/* Balcão do Jasper: loja da jornada (mesmo visual da Mesa de treino). Não vende vida. */
function sfBalcao(ok){
  if(!R.loja||R.loja.f!==R.fase){var esc=[];for(var i=0;i<4;i++)esc.push(pegaBonus(sorteiaRar(MAQ_PESOS[1]),esc));R.loja={f:R.fase,ids:esc.map(function(b){return b.id}),feito:[]};salvaRun()}
  var L=R.loja,cx=R.caixa||0,h="";
  L.ids.forEach(function(id,k){var b=bonusPor(id);if(!b)return;var p=sfPreco(b),feito=L.feito.indexOf(k)>=0,cheio=b.t==="item"&&R.itens.length>=MAX_ITENS,
      tipo=b.t==="mult"?"Multiplicador":b.t==="rel"?"Bênção":"Item";
    h+='<div class="bc-item lj-item'+(feito?' feito':'')+(ok===k?' comprou':'')+'"><i class="lj-ic" style="--k:'+simbolo(b)+';--rc:'+RAR_COR[b.r]+'"></i>'+
      '<div class="bc-nome px">'+b.nome+'</div><div class="bc-desc">'+b.desc+' <span class="lj-rar" style="color:'+RAR_COR[b.r]+'">'+RAR_NOME[b.r]+' · '+tipo+'</span></div><div class="bc-nv"></div>'+
      (feito?'<button type="button" class="rolar px" disabled>LEVOU</button>':'<button type="button" class="rolar px" data-lj="'+k+'"'+(cx<p||cheio?' disabled':'')+'>'+(cheio?'BOLSO CHEIO':'<i style="font-style:normal">'+p+'</i> caixa')+'</button>')+'</div>'});
  $("lj-lista").innerHTML=h;$("lj-caixa").innerHTML='<i></i>'+cx;
  $("lj-info").innerHTML=sfLinha();
  var lj=$("loja");if(lj.hidden){lj.hidden=false;lj.scrollTop=0}
}
$("lj-lista").addEventListener("click",function(e){
  var bt=e.target.closest("[data-lj]");if(!bt||bt.disabled||!R||!R.loja)return;
  var L=R.loja,k=+bt.getAttribute("data-lj"),o=centro(bt),b=bonusPor(L.ids[k]),p=sfPreco(b);
  if(L.feito.indexOf(k)>=0||R.caixa<p)return;R.caixa-=p;aplicaBonus(b);if(b.t==="mult")R.multN=(R.multN||0)+1;L.feito.push(k);fxEv("estouro",{x:o.x,y:o.y,n:fxRar(b.r),esc:1});
  salvaRun();somAnota(1);particulas(o.x,o.y,22,["#e3b341","#fff6dc"],{v:220});sfBalcao(k);
});
$("lj-sair").addEventListener("click",function(){$("loja").hidden=true;if(R&&R.semfim)sfSegue()});

/* evento do bar: uma escolha com risco */
var SF_EVENTOS=[
  {id:"aposta",tit:"Aposta com o sapo",txt:"Um sapo te desafia: aposte <b>3</b> do caixa num dado. Deu 4 ou mais, você leva <b>8</b>.",
   ops:[{txt:"APOSTAR",pode:function(){return (R.caixa||0)>=3},faz:function(){var d=1+Math.floor(Math.random()*6);R.caixa-=3;if(d>=4){R.caixa+=8;return "O dado deu <b>"+d+"</b>. Você levou <b>8</b>!"}return "O dado deu <b>"+d+"</b>. O sapo ri e embolsa as moedas."}},
        {txt:"RECUSAR",faz:function(){return "O sapo dá de ombros e procura outro trouxa."}}]},
  {id:"briga",tit:"Briga no balcão",txt:"Começou uma briga perto do balcão. Entrar nela custa <b>1 vida</b>, mas quem sai de pé leva uma <b>bênção rara</b>.",
   ops:[{txt:"ENTRAR NA BRIGA",pode:function(){return R.vidas>1},faz:function(){R.vidas--;var b=sfPegaRar("rel","r");if(b)aplicaBonus(b);return b?"Saiu no braço e ganhou <b>"+b.nome+"</b>.":"Saiu no braço, mas não sobrou nada pra levar."}},
        {txt:"SAIR DE FININHO",faz:function(){return "Melhor não. Você assiste de longe."}}]},
  {id:"dose",tit:"Dose da casa",txt:"O garçom oferece uma dose especial: <b>+0,5 no multiplicador</b>, mas a próxima mesa tem <b>meta 30% maior</b>.",
   ops:[{txt:"VIRAR A DOSE",faz:function(){R.multAdd=(R.multAdd||0)+.5;R.metaProx=1.3;return "Desceu queimando. Mult <b>×"+multAtual()+"</b>."}},
        {txt:"RECUSAR",faz:function(){return "Hoje não. O garçom guarda a garrafa."}}]},
  {id:"carteira",tit:"Carteira no chão",txt:"Um cliente bêbado deixou a carteira cair.",
   ops:[{txt:"DEVOLVER",faz:function(){ganhaFichas(4);return "Ele te abraça, agradecido, e paga em fichas: <b>+4 fichas</b>."}},
        {txt:"FICAR COM ELA",faz:function(){var v=Math.round(6*sfPr());R.caixa=(R.caixa||0)+v;return "Ninguém viu. <b>+"+v+"</b> no caixa."}}]},
  {id:"freguês",tit:"Jogar pelo freguês",txt:"Um freguês pede pra você jogar a próxima mesa por ele: <b>meta 15% maior</b>, mas ele paga <b>12</b> adiantado.",
   ops:[{txt:"ACEITAR",faz:function(){var v=Math.round(12*sfPr());R.caixa=(R.caixa||0)+v;R.metaProx=1.15;return "Fechado. <b>+"+v+"</b> no caixa."}},
        {txt:"RECUSAR",faz:function(){return "Cada um com seus dados."}}]},
  {id:"troca",tit:"O velho do canto",txt:"Um velho jogador oferece trocar uma bênção sua por outra <b>de raridade maior</b>. Você não escolhe qual sai.",
   ops:[{txt:"TROCAR",pode:function(){return R.relics.some(function(id){var b=bonusPor(id);return b&&b.r!=="l"})},faz:function(){
          var l=R.relics.filter(function(id){var b=bonusPor(id);return b&&b.r!=="l"}),id=l[Math.floor(Math.random()*l.length)],sai=bonusPor(id),vem=sfPegaRar("rel",PROX[sai.r]);
          if(!vem||vem.r===sai.r)return "O velho olha suas bênçãos e desiste da troca.";
          R.relics.splice(R.relics.indexOf(id),1);aplicaBonus(vem);recalcMods();return "Saiu <b>"+sai.nome+"</b>, entrou <b>"+vem.nome+"</b>."}},
        {txt:"RECUSAR",faz:function(){return "O velho volta pro copo dele."}}]}
];
function sfEvento(){
  if(!R.ev||R.ev.f!==R.fase){R.ev={f:R.fase,id:SF_EVENTOS[Math.floor(Math.random()*SF_EVENTOS.length)].id};salvaRun()}
  var E=SF_EVENTOS.filter(function(e){return e.id===R.ev.id})[0];
  abrePainel(E.tit,[E.txt,sfLinha()],E.ops.map(function(o){return {txt:o.txt,cls:o===E.ops[0]?"rolar":"opc",dis:o.pode&&!o.pode(),cb:function(){
    if(R.ev.feito)return;R.ev.feito=1;var res=o.faz();salvaRun();somAnota(1);abrePainel(E.tit,[res,sfLinha()],[{txt:"CONTINUAR",cb:sfSegue}])}}}));
}
function sfRetoma(){   // continuar uma jornada salva no meio da escolha, balcão ou evento
  if(R.estado==="slot"&&R.slot)return false;
  var s=R.salas[R.fase];
  if(!s){sfPortas();return true}
  if(s.tipo==="balcao"){sfBalcao();return true}
  if(s.tipo==="evento"){if(R.ev&&R.ev.feito){sfSegue();return true}sfEvento();return true}
  if(s.tipo==="treino"){SO_VER=false;$("tr-voltar").textContent="SAIR";abreTreino();return true}
  if(s.tipo==="blackcat"){SO_VER=false;$("bc-voltar").textContent="SAIR";abreBalcao();return true}
  return false;
}

/* ---------- suco: contagem com Mult, combo, medidor MATRAQUEADO e General em câmera lenta (só na Noitada sem fim) ---------- */
var SF_COMBO=.05,SF_COMBO_MAX=.5;   // combo: +5% por jogada seguida que pontua (até +50%) · medidor: enche com pontos base (SF_MAT_BASE)
function sfAnota(p,cru){   // chamado em anotar(): devolve os pontos já com combo e dobro
  var f={p:p,base:p,combo:0,dobro:false,encheu:false,mult:multAtual()};
  if(!(p>0)){R.combo=0;R.ultFx=null;return f}
  R.combo=(R.combo||0)+1;f.combo=R.combo;
  var q=p*(1+Math.min(SF_COMBO_MAX,SF_COMBO*(R.combo-1)));
  if(R.matCheio){q*=2;f.dobro=true;R.matCheio=false;R.mat=0}
  else{R.mat=(R.mat||0)+(p/f.mult)/SF_MAT_BASE;if(R.mat>=1){R.mat=1;R.matCheio=true;f.encheu=true}}
  f.p=Math.round(q);f.base=Math.max(1,Math.round(p/f.mult));f.cru=Math.min(f.base,cru==null?f.base:cru);f.benc=f.base-f.cru;R.ultFx=f;return f;
}
function sfConta(o,f,cb){   // "12 × 4" e depois conta até o total, com o tom subindo
  if(!fxOk()){cb&&cb();return}
  var e=document.createElement("div"),tam=Math.min(64,24+8*Math.log10(Math.max(10,f.p)));
  e.className="sf-conta";e.setAttribute("aria-hidden","true");e.style.left=Math.max(70,Math.min(innerWidth-70,o.x))+"px";e.style.top=Math.max(50,o.y-10)+"px";e.style.fontSize=tam+"px";
  e.innerHTML=sfNum(f.base)+sfNum("×"+String(f.mult).replace(".",","),true);document.body.appendChild(e);
  var a=audio(),t0=performance.now()+380,dur=Math.min(900,350+f.p*2),ult=-1,passos=12;
  (function q(now){
    var u=(now-t0)/dur;
    if(u<0){requestAnimationFrame(q);return}
    u=Math.min(1,u);var k=Math.floor(u*passos);
    if(k!==ult){ult=k;if(a)nota(a,a.currentTime+.005,330*Math.pow(2,k/passos*1.5),.06,.05)}
    e.innerHTML=sfNum(Math.round(f.base+(f.p-f.base)*(1-Math.pow(1-u,2))),f.p>=100&&u>.5);
    if(u<1)requestAnimationFrame(q);
    else{e.classList.add("fim");if(a)toca([784,1047],.07,.14);setTimeout(function(){e.remove()},700);cb&&cb()}
  })(performance.now());
}
function sfEfeito(cat,o,f){
  fxEv("pontua",{o:o,f:f,cat:cat});sfAnima("sf-brilho",o.x,o.y,6,420,f.p>=100?2:1.4);
  if(f.combo>=2)setTimeout(function(){sfCombo(o,f.combo);if(f.combo>=4)tremer(2)},300);
  if(f.dobro)setTimeout(function(){sfAnima("sf-matra",innerWidth/2,innerHeight*.42,8,1100,Math.min(3,innerWidth/170));clarao("#ff252d");tremer(3);chuva(["#ff252d","#e3b341","#fff6dc"],120);somGeneral()},150);
  if(f.encheu)setTimeout(function(){if(FXP)return;faixa("MEDIDOR CHEIO!","a próxima jogada vale o dobro","m");somGeneral()},1300);
  if(cat.id==="general")sfLento();
}
function sfLento(){   // General: a tela desacelera, aproxima e treme
  if(!fxOk())return;var b=document.body;b.classList.remove("sf-lento");void b.offsetWidth;b.classList.add("sf-lento");
  setTimeout(function(){tremer(3)},500);setTimeout(function(){tremer(3);clarao("#fff6dc")},1100);setTimeout(function(){b.classList.remove("sf-lento")},1700);
}
/* medidor no canto da cena da mesa */
function sfHud(){
  fxAura();var c=$("cena-n");if(!c)return;var pai=c.parentNode,el=pai.querySelector(":scope>.sf-mat");
  if(!R||!R.semfim||R.duelo||c.offsetParent===null||c.hidden){if(el)el.hidden=true;var b0=pai.querySelector(":scope>.sf-encerra");if(b0)b0.hidden=true;return}
  if(!el){el=document.createElement("div");el.className="sf-mat";el.innerHTML='<i><b></b></i><em></em>';pai.appendChild(el)}
  var cr=c.getBoundingClientRect(),pr=pai.getBoundingClientRect(),w=Math.min(cr.width,cr.height*2.075),dir=cr.left+(cr.width+w)/2;
  el.hidden=false;el.style.top=Math.round(cr.top-pr.top+6)+"px";el.style.left=Math.round(dir-pr.left-el.offsetWidth-6)+"px";
  el.querySelector("b").style.width=Math.round((R.mat||0)*100)+"%";el.classList.toggle("cheio",!!R.matCheio);
  el.querySelector("em").textContent="Mult ×"+String(multAtual()).replace(".",",")+(R.combo>1?" · combo "+R.combo:"");
  var bt=pai.querySelector(":scope>.sf-encerra");
  if(!bt){bt=document.createElement("button");bt.type="button";bt.className="sf-encerra rolar px";bt.textContent="SAIR DA MESA";bt.addEventListener("click",sfEncerra);pai.appendChild(bt)}
  var pode=sfPodeEncerrar();bt.hidden=!pode;
  if(pode){bt.style.top=Math.round(cr.top-pr.top+cr.height*.5-bt.offsetHeight/2)+"px";bt.style.left=Math.round(cr.left-pr.left+(cr.width-bt.offsetWidth)/2)+"px"}
}

/* ---------- sprites da Noitada sem fim (assets/semfim) ---------- */
var SF_DIG="0123456789×+!,",SF_DIG_L=[30,23,30,30,31,31,29,29,31,32,31,31,19,17];   // larguras de cada glifo (célula de 32 px, altura 44)
function sfNum(txt,fogo){   // número desenhado com a fonte de arcade (tamanho = font-size do pai)
  return '<span class="sf-num'+(fogo?' fogo':'')+'">'+String(txt).split("").map(function(c){var i=SF_DIG.indexOf(c===","||c==="."?",":c);if(i<0)return "";var w=SF_DIG_L[i];
    return '<i style="width:'+(w/44).toFixed(3)+'em;background-position:-'+((i*32+(32-w)/2)/44).toFixed(3)+'em 0"></i>'}).join("")+'</span>'}
function sfIc(k){return '<i class="sf-st" style="--k:'+k+'"></i>'}   // 0 coração, 1 vazio, 5 moeda, 7 Mult, 8 noite, 9 sala
function sfAnima(cls,x,y,quadros,ms,esc){   // anima uma folha de sprites num ponto da tela
  if(!fxOk())return;var e=document.createElement("div");e.className="sf-anim "+cls;e.style.left=x+"px";e.style.top=y+"px";if(esc)e.style.transform="translate(-50%,-50%) scale("+esc+")";
  document.body.appendChild(e);var k=0,t=setInterval(function(){k++;if(k>=quadros){clearInterval(t);e.remove();return}e.style.setProperty("--f",k)},ms/quadros);
}
function sfCombo(o,n){   // selo COMBO (pequeno, médio, em chamas) com o número
  if(!fxOk())return;var e=document.createElement("div"),k=n>=6?2:n>=4?1:0;e.className="sf-combo c"+k;e.style.left=Math.max(90,Math.min(innerWidth-90,o.x))+"px";e.style.top=Math.max(60,o.y-70)+"px";
  e.innerHTML='<i></i>'+sfNum("×"+n,true);document.body.appendChild(e);setTimeout(function(){e.remove()},1100)}
