/* ---------- Noitada sem fim: jornada de 50 mesas ----------
   Laço: ESCOLHER (3 opções com tipo, recompensa e risco) → JOGAR → VENCER (Bronze/Prata/Ouro) → RECOMPENSA → AVANÇAR.
   Toda opção escolhida conta como uma mesa da jornada (R.mesa, 1..50), seja jogo ou não. A mesa 50 é o Black Cat.
   Duelos e chefes aparecem por sorte, com chance que cresce a cada mesa e zera quando acontecem (SF_CHANCE).
   Vidas: começa com 1, máximo 3, muito difíceis de ganhar. Perder com vida extra repete a mesa do zero (snapshot do começo da mesa).
   Estado da jornada (fica em R): mesa, vidas, caixa, multAdd/multX, multN, pD/pC (passos desde o último duelo/chefe), ult, ops.
   As mesas usam o motor da Noitada: cada uma ganha um índice próprio (a partir de SF_OFF) nas tabelas RODADAS/DUELOS/CHEFES. */
var SF_OFF=100,SF_MESAS=50,SF_VIDA_INI=1,SF_VIDA_MAX=3,SF_META=.6,SF_RIVAL=.85,SF_JORNADA=2;
// ===== AJUSTES (tudo num lugar só; calibrado no sim9: jogador bom chega em média à mesa ~17, ~9% vencem as 50) =====
var SF_CURVA={ini:.75,rampa:8,lin:.06,pot:1.4,quad:.006};          // meta e rivais: 1 + lin·(m-1)^pot + quad·(m-1)²; nas 8 primeiras mesas começa em 75%
var SF_CHANCE={duelo:{base:.07,fim:.25},chefe:{min:6,passo:.03},max:.9};   // duelo: (base+(fim-base)·(m/50)²)·passos · chefe: passo·(passos-min+1)·(1+m/50)
var SF_VIDA_CH={chefe:.35,mesa:.03,mesaMin:10};                     // vida: 35% como prêmio de chefe; 3% como recompensa de mesa (só a partir da 10, só com Ouro)
var SF_PRECO={c:7,i:12,r:18,l:28},SF_PRECO_MULT={c:20,i:30,r:42,l:60},SF_MULT_SOBE=1.35;   // o Mult encarece 35% a cada compra
var SF_MAT_BASE=120;                                                // medidor: enche a cada ~120 pontos BASE (sem Mult)
var SF_MEDALHA=["Bronze","Prata","Ouro"];
var SF_REC={caixa:"Caixa",bencao:"Bênção",item:"Item",maquina:"Caça-níquel",mult:"Mult",fichas:"Fichas",vida:"Vida"};
var SF_REC_PESO={caixa:3,bencao:2,item:2,maquina:2,mult:1,fichas:1};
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
/* ---------- cards da escolha: cada encontro com identidade própria, recompensa e risco em destaque (só visual; a lógica é a de sfGeraOps) ---------- */
var SF_CARD_ICO={   // ícone da recompensa: [folha, índice]
  caixa:["st",6],fichas:["fi",0],bencao:["sm",1],item:["sm",2],mult:["st",7],maquina:["mi",1],vida:["st",0],
  balcao:["st",6],blackcat:["fi",0],treino:["fi",0],evento:["mi",5],slot:["mi",1]};
var SF_CARD_REC={balcao:"Compras com o caixa",blackcat:"Melhorias com fichas",treino:"Macetes com fichas",evento:"Uma escolha do bar",slot:"Máquina Bronze"};
function sfIcoHtml(k){var c=SF_CARD_ICO[k]||SF_CARD_ICO.caixa;return '<i class="cd-ico '+c[0]+'" style="--k:'+c[1]+'"></i>'}
function sfCardTier(o){   // só para a apresentação: 0 comum · 1 incomum · 2 rara · 3 lendária
  if(o.final||o.rec==="vida")return 3;if(o.tipo==="chefe")return 2;
  var t=o.tipo==="duelo"?o.niv:o.risco?1:0;if(o.rec==="mult"||o.rec==="maquina")t++;return Math.min(3,t)}
function sfCard(o,m){
  var tipo=o.final?"blackcat":o.tipo,t=sfCardTier(o),fora=SF_FORA.indexOf(o.tipo)>=0;
  var rk=o.rec||o.tipo,rn=o.rec?SF_REC[o.rec]:SF_CARD_REC[o.tipo]||SF_PORTA[o.tipo].d;
  var rs=o.rec==="vida"?"só com Ouro":o.tipo==="duelo"?"nível "+SF_MEDALHA[o.niv]:o.tipo==="chefe"?"nível Ouro":fora?"não é jogo":o.risco?"+1 nível":"pela medalha";
  var risco,rc;
  if(o.tipo==="chefe"){risco=o.final?"Chefe final":"Chefe";rc="chefe"}
  else if(o.tipo==="duelo"){risco="Rival "+["fraco","médio","forte"][o.niv]+' <span class="cd-pip">'+"●●●".slice(0,o.niv+1)+'<em>'+"●●●".slice(o.niv+1)+'</em></span>';rc="duelo"}
  else if(o.risco==="maldicao"){risco="Maldição";rc="mald"}
  else if(o.risco==="meta"){risco="Meta +20%";rc="meta"}
  else{risco="Sem risco";rc="nada"}
  var cab=tipo==="mesa"?'<span class="cd-cab mesa">MESA</span>':'<span class="cd-cab ban fx-enc-'+tipo+'"></span>';
  return cab+'<span class="cd-corpo"><i class="sf-mic cd-mic" style="--k:'+SF_ICONE[o.final?"blackcat":o.tipo]+'"></i><span class="cd-info">'+
    '<span class="cd-rec t'+t+'">'+sfIcoHtml(rk)+'<span><small>RECOMPENSA</small><b>'+rn+'</b><em>'+rs+'</em></span></span>'+
    '<span class="cd-risco r-'+rc+'"><i class="cd-rico"></i><span><small>RISCO</small><b>'+risco+'</b></span></span></span></span>';
}
function sfPortas(){
  if(R.premioSlot!=null){var n=R.premioSlot;R.premioSlot=null;R.slotPorta=1;R.maqNiv=n;R.duelo=null;R.mald=null;salvaRun();abrirSlot(false);return}   // recompensa "caça-níquel" da mesa anterior
  var m=sfM()+1;
  if(!R.ops||R.ops.f!==R.fase){R.ops={f:R.fase,l:sfGeraOps(m)};salvaRun()}   // sorteio fica salvo: recarregar não muda as opções
  var ops=R.ops.l,tit=ops[0].final?"Mesa 50: Black Cat":ops[0].tipo==="chefe"?"Mesa "+m+": um chefe!":ops[0].tipo==="duelo"?"Mesa "+m+": duelo":"Mesa "+m+": escolha";
  R.estado="portas";salvaRun();PAINEL_TEMA="sf-portas";
  abrePainel(tit,[sfLinha()],ops.map(function(o,i){
    return {txt:sfCard(o,m),cls:"sf-card cd-"+(o.final?"blackcat":o.tipo)+(fxOk()&&fxN()>=2?"":" calmo"),cb:function(){sfEntra(i)}}}));
  [].forEach.call(document.querySelectorAll("#painel .sf-card"),function(b){   // ao escolher: destaque curto antes de seguir (não passa de 220 ms)
    b.addEventListener("click",function(e){
      if(b.dataset.ok||!fxOk())return;e.stopPropagation();b.dataset.ok=1;b.classList.add("esc");
      [].forEach.call(document.querySelectorAll("#painel .sf-card"),function(x){if(x!==b)x.classList.add("nao")});
      var r=b.getBoundingClientRect();fxEv("estouro",{x:r.left+r.width/2,y:r.top+r.height/2,n:sfCardTier(R.ops.l[+b.dataset.k]),esc:1.3});somAnota(1);
      setTimeout(function(){b.click()},220);
    });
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
  else if(rec==="mult"){var v=[.5,1,1.5,2][n];R.multAdd=(R.multAdd||0)+v;t="<b>+"+String(v).replace(".",",")+" Mult</b>"}
  else if(rec==="fichas"){var f=[2,4,6,8][n];ganhaFichas(f);fxEv("fichas",{n:12+4*f,cor:3});t="<b>+"+f+" fichas</b>"}
  else if(rec==="maquina"){R.premioSlot=Math.min(2,n);t="Caça-níquel de <b>"+MAQ_NOME[R.premioSlot]+"</b> a seguir"}
  R.recTxt='<span class="sf-medalha m'+niv+'"><i class="fx-med" style="--r:'+niv+'"></i>'+SF_MEDALHA[niv]+'</span> '+t;salvaRun();fxEv("medalha",{niv:niv});return R.recTxt;
}

/* ---------- ENCERRAR NOITE: só depois do Ouro, termina a mesa pelo fluxo normal ---------- */
function sfPodeEncerrar(){return !!(R&&R.semfim&&!R.duelo&&S&&!S.fim&&R.estado==="jogando"&&R.alvo&&pontosFase()>=alvoOuro())}
function sfEncerra(){
  if(!sfPodeEncerrar())return;
  abrePainel("Encerrar a mesa?",["Você já garantiu o <b>Ouro</b>. Encerrar agora leva a recompensa e segue para a próxima escolha."],
    [{txt:"ENCERRAR NOITE",cb:function(){if(!sfPodeEncerrar())return;S.fim=true;desenha();salvaRun();fimDeFase()}},{txt:"CONTINUAR JOGANDO",cls:"opc",cb:function(){}}]);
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
  {id:"dose",tit:"Dose da casa",txt:"O garçom oferece uma dose especial: <b>+1 no multiplicador</b>, mas a próxima mesa tem <b>meta 30% maior</b>.",
   ops:[{txt:"VIRAR A DOSE",faz:function(){R.multAdd=(R.multAdd||0)+1;R.metaProx=1.3;return "Desceu queimando. Mult <b>×"+multAtual()+"</b>."}},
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
  if(!bt){bt=document.createElement("button");bt.type="button";bt.className="sf-encerra rolar px";bt.textContent="ENCERRAR NOITE";bt.addEventListener("click",sfEncerra);pai.appendChild(bt)}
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
