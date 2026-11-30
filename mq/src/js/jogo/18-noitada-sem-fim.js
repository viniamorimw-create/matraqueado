/* ---------- Noitada sem fim (esqueleto) ----------
   Noites de SF_SALAS salas. Depois de cada sala o jogador escolhe a próxima porta (mesa, duelo, balcão, evento); a cada 4 salas, chefe.
   Pontos × multiplicador: cada jogada vale a base × multAtual(). A meta e os rivais crescem com sfEscala().
   Vidas: perder uma mesa ou um duelo gasta 1 vida e repete a sala. Caixa (💰): moedas da run, gastas no Balcão do Jasper.
   As salas usam o motor da Noitada: cada sala ganha um índice próprio (a partir de SF_OFF) nas tabelas RODADAS/DUELOS/CHEFES. */
var SF_OFF=100,SF_SALAS=12,SF_VIDAS=3,SF_CRESCE=1.16,SF_META=.6,SF_RIVAL=.85;   // calibrado por simulação: jogador médio cai na noite 2-3, bom chega à 3-4
var SF_RIVAL_CH=[0,.2,.45,.8,1];   // chance de um rival sentar na mesa: 0 logo depois de um duelo, sobe a cada mesa jogada
var SF_PRECO={c:4,i:6,r:9,l:14},SF_VIDA_PRECO=8;
var SF_NOMES={0:["Caco","Toco","Bolinha","Rex","Tico","Pipoca"],2:["Lalau","Ligeiro","Dedé","Gatuno"]};
var SF_CHEFES={4:{look:1,nome:"Madame Oracular",curto:"Sra.Oracular",pod:"Previsão · Neblina"},8:{look:2,nome:"Lalau, o Ligeiro",curto:"Lalau",pod:"Mão leve"},12:{look:4,nome:"Black Cat",pod:"Previsão · Mão leve · Tranca"}};
var SF_PORTA={mesa:{t:"MESA",d:""},duelo:{t:"DUELO",d:""},balcao:{t:"BALCÃO DO JASPER",d:"gastar o caixa"},blackcat:{t:"BALCÃO DO BLACK CAT",d:"melhorias fixas com fichas"},slot:{t:"CAÇA-NÍQUEL",d:""},treino:{t:"MESA DE TREINO",d:"o Jasper ensina macetes (fichas)"},evento:{t:"EVENTO DO BAR",d:"escolha com risco"},chefe:{t:"CHEFE",d:""}};

function multAtual(){return R&&R.semfim?Math.round((1+(R.multAdd||0))*(R.multX||1)*10)/10:1}
function sfG(){return (R.noite-1)*SF_SALAS+Math.max(1,R.sala)}               // salas jogadas desde o começo da run
function sfEscala(){return Math.pow(SF_CRESCE,sfG()-1)}   // quanto a meta e os rivais cresceram: +16% por sala (simulação dez/2026)
function sfVidas(){var h="";for(var i=0;i<Math.max(R.vidas,SF_VIDAS);i++)h+=i<R.vidas?"♥":"♡";return h}
function sfLinha(){return '<span class="sf-info">Noite <b>'+R.noite+'</b> · Sala <b>'+Math.max(1,R.sala)+'</b>/'+SF_SALAS+' · <b class="sf-vid">'+sfVidas()+'</b><br>Caixa <b>'+(R.caixa||0)+'</b> · Mult <b>×'+multAtual()+'</b></span>'}

function sfInicia(){   // chamado por novaRunCom quando sf
  R.fase=SF_OFF+1;R.noite=1;R.sala=1;R.vidas=SF_VIDAS;R.caixa=0;R.multAdd=0;R.multX=1;R.salas={};R.semDuelo=1;
  R.salas[R.fase]={tipo:"mesa",sala:1,noite:1};sfAplicaTudo();
}
function sfAplica(f){
  var s=R.salas[f];if(!s)return;
  if(s.tipo==="mesa"){RODADAS[f-1]=10;INI_BLOCO[f]=1;delete SLOT_FASES[f];delete DUELOS[f];delete CHEFES[f]}
  else if(s.rival){DUELOS[f]=s.rival;RODADAS[f-1]=0;delete INI_BLOCO[f];delete SLOT_FASES[f];if(s.tipo==="chefe")CHEFES[f]=1;else delete CHEFES[f]}
}
function sfAplicaTudo(){FASES=R&&R.semfim?99999:5;if(R&&R.semfim)Object.keys(R.salas||{}).forEach(function(f){sfAplica(+f)})}
function sfRival(chefe){
  var g=sfG(),esc=sfEscala(),b;
  if(chefe)b=SF_CHEFES[R.sala]||SF_CHEFES[12];
  else{var look=g>8&&Math.random()<.4?2:0,nm=SF_NOMES[look];b={look:look,nome:nm[Math.floor(Math.random()*nm.length)],pod:look===2?"Mão leve":""}}
  return {look:b.look,nome:b.nome,curto:b.curto,pod:b.pod,rod:10,
    l0:Math.max(45,(chefe?62:75)-2*g),pensa:chefe||g>5?1:0,erro:chefe?0:Math.max(0,.7-.06*g),
    forca:Math.round((esc*(chefe?1.05:.9)*SF_RIVAL-1)*100)/100,escL:esc};
}

/* portas: depois de cada sala */
function sfPortas(){
  var ns=R.sala+1;
  if(ns>SF_SALAS){   // noite vencida
    R.noite++;R.sala=0;R.caixa=(R.caixa||0)+5;salvaRun();somFim();clarao("#e3b341");chuva(OURO,140);
    abrePainel("Noite "+(R.noite-1)+" vencida!",["A KAT4 House não fecha. A próxima noite é mais difícil e paga mais.","Bônus: <b>+5</b> no caixa.",sfLinha()],[{txt:"PRÓXIMA NOITE",cb:sfPortas}]);
    return;
  }
  var ops;
  if(ns%4===0)ops=["chefe"];
  else{var ant=R.salas[R.fase-1],pool=["mesa","slot","balcao","evento","blackcat","treino"].filter(function(t){return !ant||ant.tipo!==t||t==="mesa"||t==="duelo"});mistura(pool);ops=pool.slice(0,3);
    if(ops.indexOf("mesa")<0)ops[0]="mesa"}
  R.estado="portas";salvaRun();
  PAINEL_TEMA="sf-portas";
  abrePainel(ns%4===0?"Sala "+ns+": o chefe":"Escolha a mesa",[sfLinha()],ops.map(function(t){
    var p=SF_PORTA[t],d=t==="chefe"?(SF_CHEFES[ns]||SF_CHEFES[12]).nome:t==="mesa"?"chance de rival: "+Math.round(sfChanceRival()*100)+"%":t==="slot"?"máquina de "+MAQ_NOME[Math.min(2,R.maqNiv||0)]:p.d;
    return {txt:p.t+"<small>"+d+"</small>",cls:"rolar sf-porta sf-"+t,cb:function(){sfEntra(t)}}}));
}
function sfChanceRival(){return SF_RIVAL_CH[Math.min(R.semDuelo||0,SF_RIVAL_CH.length-1)]}
function sfEntra(tipo){
  var emboscada=false;
  if(tipo==="mesa"){if(Math.random()<sfChanceRival()){tipo="duelo";emboscada=true}else R.semDuelo=(R.semDuelo||0)+1}
  if(tipo==="duelo"||tipo==="chefe")R.semDuelo=0;
  R.sala++;var s={tipo:tipo,sala:R.sala,noite:R.noite};
  if(tipo==="duelo"||tipo==="chefe")s.rival=sfRival(tipo==="chefe");
  R.salas[R.fase]=s;sfAplica(R.fase);
  if(tipo==="balcao"){R.estado="balcao";salvaRun();sfBalcao();return}
  if(tipo==="evento"){R.estado="evento";salvaRun();sfEvento();return}
  if(tipo==="slot"){R.duelo=null;R.mald=null;R.slotPorta=1;abrirSlot(false);return}
  if(tipo==="treino"){R.estado="treino";salvaRun();SO_VER=false;$("tr-voltar").textContent="SAIR";abreTreino();return}
  if(tipo==="blackcat"){R.estado="blackcat";salvaRun();SO_VER=false;$("bc-voltar").textContent="SAIR";abreBalcao();return}
  comecaFase(true);
  if(emboscada)setTimeout(function(){faixa("UM RIVAL SENTOU NA MESA!",s.rival.nome,"m");tremer(2);somDiabo()},250);
}
function sfSegue(){R.loja=null;R.ev=null;R.slotPorta=0;R.fase++;comecaFase(true)}   // sala sem jogo (balcão, evento) terminada
function sfPremio(chefe,duelo,nv){var v=chefe?10:duelo?5:4+2*(nv||0);v=Math.round(v*Math.pow(1.15,R.noite-1));R.caixa=(R.caixa||0)+v;return v}

/* perder: gasta uma vida e repete a sala */
function sfPerdeVida(){
  R.vidas--;if(R.hist.length&&R.hist[R.hist.length-1].f===R.fase)R.hist.pop();salvaRun();
  somAnota(0);clarao("#4a0c0c");tremer(3);
  abrePainel("Perdeu uma vida",['<b class="sf-vid">'+sfVidas()+'</b>',(R.duelo?"O duelo":"A mesa")+" recomeça do zero."],[{txt:"TENTAR DE NOVO",cb:function(){if(R)comecaFase(true)}}]);
}

/* Balcão do Jasper: loja da run (mesmo visual da Mesa de treino) */
function sfBalcao(ok){
  if(!R.loja||R.loja.f!==R.fase){var esc=[];for(var i=0;i<4;i++)esc.push(pegaBonus(sorteiaRar(MAQ_PESOS[1]),esc));R.loja={f:R.fase,ids:esc.map(function(b){return b.id}),feito:[],vida:false};salvaRun()}
  var L=R.loja,cx=R.caixa||0,h="";
  L.ids.forEach(function(id,k){var b=bonusPor(id),p=SF_PRECO[b.r],feito=L.feito.indexOf(k)>=0,cheio=b.t==="item"&&R.itens.length>=MAX_ITENS,
      tipo=b.t==="mult"?"Multiplicador":b.t==="rel"?"Bênção":b.t==="item"?"Item":"Pontos";
    h+='<div class="bc-item lj-item'+(feito?' feito':'')+(ok===k?' comprou':'')+'"><i class="lj-ic" style="--k:'+simbolo(b)+';--rc:'+RAR_COR[b.r]+'"></i>'+
      '<div class="bc-nome px">'+b.nome+'</div><div class="bc-desc">'+b.desc+' <span class="lj-rar" style="color:'+RAR_COR[b.r]+'">'+RAR_NOME[b.r]+' · '+tipo+'</span></div><div class="bc-nv"></div>'+
      (feito?'<button type="button" class="rolar px" disabled>LEVOU</button>':'<button type="button" class="rolar px" data-lj="'+k+'"'+(cx<p||cheio?' disabled':'')+'>'+(cheio?'BOLSO CHEIO':'<i style="font-style:normal">'+p+'</i> caixa')+'</button>')+'</div>'});
  h+='<div class="bc-item lj-item'+(L.vida?' feito':'')+(ok==="v"?' comprou':'')+'"><i class="lj-ic vida">♥</i><div class="bc-nome px">Uma vida</div><div class="bc-desc">Recupera 1 vida.</div><div class="bc-nv"></div>'+
    (L.vida?'<button type="button" class="rolar px" disabled>LEVOU</button>':'<button type="button" class="rolar px" data-lj="v"'+(cx<SF_VIDA_PRECO?' disabled':'')+'><i style="font-style:normal">'+SF_VIDA_PRECO+'</i> caixa</button>')+'</div>';
  $("lj-lista").innerHTML=h;$("lj-caixa").innerHTML='<i></i>'+cx;
  $("lj-info").innerHTML='Noite <b>'+R.noite+'</b> · Sala <b>'+R.sala+'</b>/'+SF_SALAS+' · <b class="sf-vid">'+sfVidas()+'</b> · Mult <b>×'+multAtual()+'</b>';
  var lj=$("loja");if(lj.hidden){lj.hidden=false;lj.scrollTop=0}
}
$("lj-lista").addEventListener("click",function(e){
  var bt=e.target.closest("[data-lj]");if(!bt||bt.disabled||!R||!R.loja)return;
  var L=R.loja,k=bt.getAttribute("data-lj"),o=centro(bt);
  if(k==="v"){if(L.vida||R.caixa<SF_VIDA_PRECO)return;R.caixa-=SF_VIDA_PRECO;R.vidas++;L.vida=true}
  else{k=+k;var b=bonusPor(L.ids[k]),p=SF_PRECO[b.r];if(L.feito.indexOf(k)>=0||R.caixa<p)return;R.caixa-=p;aplicaBonus(b);L.feito.push(k)}
  salvaRun();somAnota(1);particulas(o.x,o.y,22,["#e3b341","#fff6dc"],{v:220});sfBalcao(k);
});
$("lj-sair").addEventListener("click",function(){$("loja").hidden=true;if(R&&R.semfim)sfSegue()});

/* evento do bar: uma escolha com risco */
var SF_EVENTOS=[
  {id:"aposta",tit:"Aposta com o sapo",txt:"Um sapo te desafia: aposte <b>3</b> do caixa num dado. Deu 4 ou mais, você leva <b>8</b>.",
   ops:[{txt:"APOSTAR",pode:function(){return (R.caixa||0)>=3},faz:function(){var d=1+Math.floor(Math.random()*6);R.caixa-=3;if(d>=4){R.caixa+=8;return "O dado deu <b>"+d+"</b>. Você levou <b>8</b>!"}return "O dado deu <b>"+d+"</b>. O sapo ri e embolsa as moedas."}},
        {txt:"RECUSAR",faz:function(){return "O sapo dá de ombros e procura outro trouxa."}}]},
  {id:"briga",tit:"Briga no balcão",txt:"Começou uma briga perto do balcão. Entrar nela custa <b>1 vida</b>, mas quem sai de pé leva uma <b>bênção rara</b>.",
   ops:[{txt:"ENTRAR NA BRIGA",pode:function(){return R.vidas>1},faz:function(){R.vidas--;var b=pegaBonus("r",[]);aplicaBonus(b);return "Saiu no braço e ganhou <b>"+b.nome+"</b>."}},
        {txt:"SAIR DE FININHO",faz:function(){return "Melhor não. Você assiste de longe."}}]},
  {id:"dose",tit:"Dose da casa",txt:"O garçom oferece uma dose especial: <b>+2 no multiplicador</b>, mas a próxima mesa tem <b>meta 30% maior</b>.",
   ops:[{txt:"VIRAR A DOSE",faz:function(){R.multAdd=(R.multAdd||0)+2;R.metaProx=1.3;return "Desceu queimando. Mult <b>×"+multAtual()+"</b>."}},
        {txt:"RECUSAR",faz:function(){return "Hoje não. O garçom guarda a garrafa."}}]},
  {id:"carteira",tit:"Carteira no chão",txt:"Um cliente bêbado deixou a carteira cair.",
   ops:[{txt:"DEVOLVER",faz:function(){R.vidas++;return "Ele te abraça, agradecido. A sorte gosta de gente honesta: <b>+1 vida</b>."}},
        {txt:"FICAR COM ELA",faz:function(){R.caixa=(R.caixa||0)+6;return "Ninguém viu. <b>+6</b> no caixa."}}]}
];
function sfEvento(){
  if(!R.ev||R.ev.f!==R.fase){R.ev={f:R.fase,id:SF_EVENTOS[Math.floor(Math.random()*SF_EVENTOS.length)].id};salvaRun()}
  var E=SF_EVENTOS.filter(function(e){return e.id===R.ev.id})[0];
  abrePainel(E.tit,[E.txt,sfLinha()],E.ops.map(function(o){return {txt:o.txt,cls:o===E.ops[0]?"rolar":"opc",dis:o.pode&&!o.pode(),cb:function(){
    var res=o.faz();salvaRun();somAnota(1);abrePainel(E.tit,[res,sfLinha()],[{txt:"CONTINUAR",cb:sfSegue}])}}}));
}
function sfRetoma(){   // continuar uma run salva no meio de portas, balcão ou evento
  var s=R.salas[R.fase];
  if(!s){sfPortas();return true}
  if(s.tipo==="balcao"){sfBalcao();return true}
  if(s.tipo==="evento"){sfEvento();return true}
  if(s.tipo==="treino"){SO_VER=false;$("tr-voltar").textContent="SAIR";abreTreino();return true}
  if(s.tipo==="blackcat"){SO_VER=false;$("bc-voltar").textContent="SAIR";abreBalcao();return true}
  return false;
}
