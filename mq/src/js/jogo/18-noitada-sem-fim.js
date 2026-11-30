/* ---------- Noitada sem fim (esqueleto) ----------
   Noites de SF_SALAS salas. Depois de cada sala o jogador escolhe a próxima porta (mesa, duelo, balcão, evento); a cada 4 salas, chefe.
   Pontos × multiplicador: cada jogada vale a base × multAtual(). A meta e os rivais crescem com sfEscala().
   Vidas: perder uma mesa ou um duelo gasta 1 vida e repete a sala. Caixa (💰): moedas da run, gastas no Balcão do Jasper.
   As salas usam o motor da Noitada: cada sala ganha um índice próprio (a partir de SF_OFF) nas tabelas RODADAS/DUELOS/CHEFES. */
var SF_OFF=100,SF_SALAS=12,SF_VIDAS=3,SF_CRESCE=1.06,SF_CRESCE_AC=.008,SF_CRESCE_MAX=1.26,SF_META=.6,SF_RIVAL=.85;   // calibrado por simulação: jogador médio cai na noite 2-3, bom chega à 3-4
var SF_RIVAL_CH=[0,.2,.45,.8,1];   // chance de um rival sentar na mesa: 0 logo depois de um duelo, sobe a cada mesa jogada
var SF_ICONE={mesa:0,duelo:0,slot:1,balcao:2,blackcat:3,treino:4,evento:5,chefe:6};
var SF_PRECO={c:7,i:12,r:18,l:28},SF_PRECO_MULT={c:10,i:18,r:26,l:40},SF_VIDA_PRECO=20;   // dez/2026: ~3-4 compras por noite (o caixa rende ~85 na noite 1)
function sfPreco(b){return Math.round((b.t==="mult"?SF_PRECO_MULT:SF_PRECO)[b.r]*Math.pow(1.15,R.noite-1))}   // sobe junto com o que as mesas pagam
function sfPrecoVida(){return Math.round(SF_VIDA_PRECO*Math.pow(1.15,R.noite-1))}
var SF_NOMES={0:["Caco","Toco","Bolinha","Rex","Tico","Pipoca"],2:["Lalau","Ligeiro","Dedé","Gatuno"]};
var SF_CHEFES={4:{look:1,nome:"Madame Oracular",curto:"Sra.Oracular",pod:"Previsão · Neblina"},8:{look:2,nome:"Lalau, o Ligeiro",curto:"Lalau",pod:"Mão leve"},12:{look:4,nome:"Black Cat",pod:"Previsão · Mão leve · Tranca"}};
var SF_PORTA={mesa:{t:"MESA",d:""},duelo:{t:"DUELO",d:""},balcao:{t:"BALCÃO DO JASPER",d:"gastar o caixa"},blackcat:{t:"BALCÃO DO BLACK CAT",d:"melhorias fixas com fichas"},slot:{t:"CAÇA-NÍQUEL",d:""},treino:{t:"MESA DE TREINO",d:"o Jasper ensina macetes (fichas)"},evento:{t:"EVENTO DO BAR",d:"escolha com risco"},chefe:{t:"CHEFE",d:""}};

function multAtual(){return R&&R.semfim?Math.round((1+(R.multAdd||0))*(R.multX||1)*10)/10:1}
function sfG(){return (R.noite-1)*SF_SALAS+Math.max(1,R.sala)}               // salas jogadas desde o começo da run
function sfEscala(){var e=1,g=sfG();for(var k=1;k<g;k++)e*=Math.min(SF_CRESCE_MAX,SF_CRESCE+SF_CRESCE_AC*(k-1));return e}   // meta e rivais: +6% na 1ª sala, +0,8 ponto a cada sala, até +26% (começo leve, depois acelera)
function sfVidas(){var h="";for(var i=0;i<Math.max(R.vidas,SF_VIDAS);i++)h+=sfIc(i<R.vidas?0:1);return '<span class="sf-vids">'+h+'</span>'}
function sfLinha(){return '<span class="sf-info"><span>'+sfIc(8)+'Noite <b>'+R.noite+'</b></span><span>'+sfIc(9)+'Sala <b>'+Math.max(1,R.sala)+'</b>/'+SF_SALAS+'</span>'+sfVidas()+'<br><span>'+sfIc(5)+'<b>'+(R.caixa||0)+'</b></span><span>'+sfIc(7)+'<b>×'+String(multAtual()).replace(".",",")+'</b></span></span>'}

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
    abrePainel("Noite "+(R.noite-1)+" vencida!",['<span class="sf-faixa noite"><b>'+sfNum(R.noite,true)+'</b></span>',"A KAT4 House não fecha. A próxima noite é mais difícil e paga mais.","Bônus: <b>+5</b> no caixa.",sfLinha()],[{txt:"PRÓXIMA NOITE",cb:sfPortas}]);
    return;
  }
  var ops;
  if(ns%4===0){var vs=R.visit||[],ext=["slot","balcao","evento","blackcat","treino"].filter(function(t){return vs.indexOf(t)<0});mistura(ext);ops=["chefe"].concat(ext.slice(0,2))}   // antes do chefe dá para passar na loja
  else{var vis=R.visit||[],pool=["mesa","slot","balcao","evento","blackcat","treino"].filter(function(t){return t==="mesa"||vis.indexOf(t)<0});mistura(pool);ops=pool.slice(0,3);
    if(ops.indexOf("mesa")<0)ops[0]="mesa"}
  R.estado="portas";salvaRun();
  PAINEL_TEMA="sf-portas";
  abrePainel(ns%4===0?"Sala "+ns+": o chefe":"Escolha a mesa",[sfLinha()],ops.map(function(t){
    var p=SF_PORTA[t],d=t==="chefe"?(SF_CHEFES[ns]||SF_CHEFES[12]).nome:t==="mesa"?"chance de rival: "+Math.round(sfChanceRival()*100)+"%":t==="slot"?"máquina de "+MAQ_NOME[Math.min(2,R.maqNiv||0)]:p.d;
    return {txt:'<i class="sf-mic" style="--k:'+SF_ICONE[t]+'"></i><span>'+p.t+"<small>"+d+"</small></span>",cls:"rolar sf-porta sf-"+t+(t==="chefe"?" placa2":/slot|balcao|blackcat/.test(t)?" placa1":" placa0"),cb:function(){sfEntra(t)}}}));
}
function sfChanceRival(){return SF_RIVAL_CH[Math.min(R.semDuelo||0,SF_RIVAL_CH.length-1)]}
function sfEntra(tipo){
  var emboscada=false;
  if(tipo==="mesa"){if(Math.random()<sfChanceRival()){tipo="duelo";emboscada=true}else R.semDuelo=(R.semDuelo||0)+1}
  if(tipo==="duelo"||tipo==="chefe")R.semDuelo=0;
  var jogo=tipo==="mesa"||tipo==="duelo"||tipo==="chefe";   // só mesa, duelo e chefe contam como sala; loja, treino, evento e caça-níquel não
  if(jogo){R.sala++;R.visit=[]}else{R.visit=(R.visit||[]).concat(tipo)}
  var s={tipo:tipo,sala:Math.max(1,R.sala),noite:R.noite};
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
  abrePainel("Perdeu uma vida",['<span class="sf-faixa vida"></span>',sfVidas()+'<i class="sf-st sf-quebra"></i>',(R.duelo?"O duelo":"A mesa")+" recomeça do zero."],[{txt:"TENTAR DE NOVO",cb:function(){if(R)comecaFase(true)}}]);
}

/* Balcão do Jasper: loja da run (mesmo visual da Mesa de treino) */
function sfBalcao(ok){
  if(!R.loja||R.loja.f!==R.fase){var esc=[];for(var i=0;i<4;i++)esc.push(pegaBonus(sorteiaRar(MAQ_PESOS[1]),esc));R.loja={f:R.fase,ids:esc.map(function(b){return b.id}),feito:[],vida:false};salvaRun()}
  var L=R.loja,cx=R.caixa||0,h="";
  L.ids.forEach(function(id,k){var b=bonusPor(id),p=sfPreco(b),feito=L.feito.indexOf(k)>=0,cheio=b.t==="item"&&R.itens.length>=MAX_ITENS,
      tipo=b.t==="mult"?"Multiplicador":b.t==="rel"?"Bênção":b.t==="item"?"Item":"Pontos";
    h+='<div class="bc-item lj-item'+(feito?' feito':'')+(ok===k?' comprou':'')+'"><i class="lj-ic" style="--k:'+simbolo(b)+';--rc:'+RAR_COR[b.r]+'"></i>'+
      '<div class="bc-nome px">'+b.nome+'</div><div class="bc-desc">'+b.desc+' <span class="lj-rar" style="color:'+RAR_COR[b.r]+'">'+RAR_NOME[b.r]+' · '+tipo+'</span></div><div class="bc-nv"></div>'+
      (feito?'<button type="button" class="rolar px" disabled>LEVOU</button>':'<button type="button" class="rolar px" data-lj="'+k+'"'+(cx<p||cheio?' disabled':'')+'>'+(cheio?'BOLSO CHEIO':'<i style="font-style:normal">'+p+'</i> caixa')+'</button>')+'</div>'});
  h+='<div class="bc-item lj-item'+(L.vida?' feito':'')+(ok==="v"?' comprou':'')+'"><i class="lj-ic vida">♥</i><div class="bc-nome px">Uma vida</div><div class="bc-desc">Recupera 1 vida.</div><div class="bc-nv"></div>'+
    (L.vida?'<button type="button" class="rolar px" disabled>LEVOU</button>':'<button type="button" class="rolar px" data-lj="v"'+(cx<sfPrecoVida()?' disabled':'')+'><i style="font-style:normal">'+sfPrecoVida()+'</i> caixa</button>')+'</div>';
  $("lj-lista").innerHTML=h;$("lj-caixa").innerHTML='<i></i>'+cx;
  $("lj-info").innerHTML=sfLinha();
  var lj=$("loja");if(lj.hidden){lj.hidden=false;lj.scrollTop=0}
}
$("lj-lista").addEventListener("click",function(e){
  var bt=e.target.closest("[data-lj]");if(!bt||bt.disabled||!R||!R.loja)return;
  var L=R.loja,k=bt.getAttribute("data-lj"),o=centro(bt);
  if(k==="v"){if(L.vida||R.caixa<sfPrecoVida())return;R.caixa-=sfPrecoVida();R.vidas++;L.vida=true}
  else{k=+k;var b=bonusPor(L.ids[k]),p=sfPreco(b);if(L.feito.indexOf(k)>=0||R.caixa<p)return;R.caixa-=p;aplicaBonus(b);L.feito.push(k)}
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

/* ---------- suco: contagem com Mult, combo, medidor MATRAQUEADO e General em câmera lenta (só na Noitada sem fim) ---------- */
var SF_COMBO=.05,SF_COMBO_MAX=.5,SF_MAT=.6;   // combo: +5% por jogada seguida que pontua (até +50%) · medidor: enche com 60% da meta
function sfAnota(p){   // chamado em anotar(): devolve os pontos já com combo e dobro
  var f={p:p,base:p,combo:0,dobro:false,encheu:false,mult:multAtual()};
  if(!(p>0)){R.combo=0;R.ultFx=null;return f}
  R.combo=(R.combo||0)+1;f.combo=R.combo;
  var q=p*(1+Math.min(SF_COMBO_MAX,SF_COMBO*(R.combo-1)));
  if(R.matCheio){q*=2;f.dobro=true;R.matCheio=false;R.mat=0}
  else{R.mat=(R.mat||0)+p/Math.max(10,R.alvo*SF_MAT);if(R.mat>=1){R.mat=1;R.matCheio=true;f.encheu=true}}
  f.p=Math.round(q);f.base=Math.max(1,Math.round(p/f.mult));R.ultFx=f;return f;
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
  sfConta(o,f);sfAnima("sf-brilho",o.x,o.y,6,420,f.p>=100?2:1.4);
  if(f.combo>=2)setTimeout(function(){sfCombo(o,f.combo);if(f.combo>=4)tremer(2)},300);
  if(f.dobro)setTimeout(function(){sfAnima("sf-matra",innerWidth/2,innerHeight*.42,8,1100,Math.min(3,innerWidth/170));clarao("#ff252d");tremer(3);chuva(["#ff252d","#e3b341","#fff6dc"],120);somGeneral()},150);
  if(f.encheu)setTimeout(function(){faixa("MEDIDOR CHEIO!","a próxima jogada vale o dobro","m");somGeneral()},1300);
  if(cat.id==="general")sfLento();
}
function sfLento(){   // General: a tela desacelera, aproxima e treme
  if(!fxOk())return;var b=document.body;b.classList.remove("sf-lento");void b.offsetWidth;b.classList.add("sf-lento");
  setTimeout(function(){tremer(3)},500);setTimeout(function(){tremer(3);clarao("#fff6dc")},1100);setTimeout(function(){b.classList.remove("sf-lento")},1700);
}
/* medidor no canto da cena da mesa */
function sfAgua(c,pai){   // luz de aquário por cima da cena do bar
  var a=pai.querySelector(":scope>.sf-agua");if(!a){a=document.createElement("div");a.className="sf-agua";a.setAttribute("aria-hidden","true");pai.insertBefore(a,c.nextSibling)}
  var on=false;   // a cena agora tem a arte do salão com aquários; a luz por cima não é mais necessáriaa.hidden=!on;if(!on)return;
  var cr=c.getBoundingClientRect(),pr=pai.getBoundingClientRect();a.style.top=(cr.top-pr.top)+"px";a.style.left=(cr.left-pr.left)+"px";a.style.width=cr.width+"px";a.style.height=cr.height+"px";
}
function sfHud(){
  var c=$("cena-n");if(!c)return;var pai=c.parentNode,el=pai.querySelector(":scope>.sf-mat");sfAgua(c,pai);
  if(!R||!R.semfim||R.duelo||c.offsetParent===null||c.hidden){if(el)el.hidden=true;return}
  if(!el){el=document.createElement("div");el.className="sf-mat";el.innerHTML='<i><b></b></i><em></em>';pai.appendChild(el)}
  var cr=c.getBoundingClientRect(),pr=pai.getBoundingClientRect(),w=Math.min(cr.width,cr.height*2.075),dir=cr.left+(cr.width+w)/2;
  el.hidden=false;el.style.top=Math.round(cr.top-pr.top+6)+"px";el.style.left=Math.round(dir-pr.left-el.offsetWidth-6)+"px";
  el.querySelector("b").style.width=Math.round((R.mat||0)*100)+"%";el.classList.toggle("cheio",!!R.matCheio);
  el.querySelector("em").textContent="Mult ×"+String(multAtual()).replace(".",",")+(R.combo>1?" · combo "+R.combo:"");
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
