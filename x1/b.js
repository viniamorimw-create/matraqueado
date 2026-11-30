
(function(){
"use strict";
function $(id){return document.getElementById(id)}
var CATS=X1.CATS,RODADAS=8,LIMITES=[60,55,50,45,40,35,30,25];   // limite da diferença em cada rodada
var ORDEM=[0,6,3, 1,7,4, 2,8,5, 9];                              // posição das casas na grade (igual à cartela do jogo)
var J,vendo="eu",ocupado=false;

/* ---------- som ---------- */
var AC=null;
function audio(){try{AC=AC||new (window.AudioContext||window.webkitAudioContext)();if(AC.state==="suspended")AC.resume();return AC}catch(e){return null}}
function bip(f,d,v,tipo,quando){var a=audio();if(!a)return;var o=a.createOscillator(),g=a.createGain(),t=a.currentTime+(quando||0);o.type=tipo||"square";o.frequency.setValueAtTime(f,t);g.gain.setValueAtTime(v||.05,t);g.gain.exponentialRampToValueAtTime(.0001,t+d);o.connect(g);g.connect(a.destination);o.start(t);o.stop(t+d+.02)}
function ruido(d,v){var a=audio();if(!a)return;var n=Math.floor(a.sampleRate*d),b=a.createBuffer(1,n,a.sampleRate),x=b.getChannelData(0),i;for(i=0;i<n;i++)x[i]=(Math.random()*2-1)*Math.pow(1-i/n,2);var s=a.createBufferSource(),g=a.createGain();s.buffer=b;g.gain.value=v;s.connect(g);g.connect(a.destination);s.start()}
function somRola(){for(var i=0;i<5;i++)bip(300+Math.random()*500,.03,.03,"square",i*.07)}
function somTapa(){ruido(.12,.5);bip(90,.12,.2,"sine")}
function somAnota(ok){if(ok){bip(520,.07,.05);bip(780,.1,.05,"square",.07)}else bip(160,.15,.06,"sawtooth")}
function somBoom(){ruido(1.1,.9);bip(60,.8,.4,"sine")}
function somTique(){bip(1400,.02,.03)}

/* ---------- estado ---------- */
function novo(){
  J={rod:0,vez:"eu",eu:{sc:{},tot:0},ele:{sc:{},tot:0},dados:[0,0,0,0,0],guard:[false,false,false,false,false],lances:0,boca:false,fim:null,nova:null};
  vendo="eu";ocupado=false;
  CENA.alvo=Math.PI;CENA.ang=Math.PI;CENA.vel=0;CENA.boom=null;CENA.morto=null;CENA.dadosDele=null;
  $("tela").hidden=true;desenha();
}
function mask(q){var m=0,i;for(i=0;i<10;i++)if(q.sc[CATS[i].id]==null)m|=1<<i;return m}
function dif(){return Math.abs(J.eu.tot-J.ele.tot)}
function limite(){return LIMITES[Math.min(J.rod,RODADAS-1)]}

/* ---------- desenho da interface ---------- */
var PIPS={1:[4],2:[0,8],3:[0,4,8],4:[0,2,6,8],5:[0,2,4,6,8],6:[0,2,3,5,6,8]};
function htmlDado(v,i,fica,rolando,meu){
  var h="",k;
  if(!v)return '<div class="dado vazio"></div>';
  for(k=0;k<9;k++)h+='<i'+(PIPS[v].indexOf(k)>=0?' class="p"':'')+'></i>';
  var cl="dado"+(fica?" fica":"")+(rolando?" rola":"");
  return meu?'<button type="button" class="'+cl+'" data-i="'+i+'" aria-label="Dado '+(i+1)+', valor '+v+(fica?", fica":"")+'">'+h+'</button>':'<div class="'+cl+'">'+h+'</div>';
}
function desenhaDados(rolando){
  var h="",i,meu=J.vez==="eu";
  for(i=0;i<5;i++)h+=htmlDado(J.dados[i],i,J.guard[i],rolando&&!J.guard[i],meu&&!rolando&&J.lances>0&&J.lances<3);
  $("dados").innerHTML=h;$("dados").className="dados"+(meu?"":" dele");
}
function desenhaCartela(){
  var q=J[vendo],meu=vendo==="eu",pode=meu&&J.vez==="eu"&&J.lances>0&&!ocupado&&!J.fim,h="",k,ci,c,v,p;
  h+='<div class="cart-t"><span>'+(meu?"SUA CARTELA":"CARTELA DELE")+'</span><span>'+q.tot+'</span></div><div class="grade">';
  for(k=0;k<10;k++){
    ci=ORDEM[k];c=CATS[ci];v=q.sc[c.id];
    var cl="casa"+(ci===9?" g":"");
    if(v!=null)h+='<div class="'+cl+' feita'+(v===0?' zero':'')+(J.nova===vendo+c.id?' nova':'')+'"><strong>'+c.nome+'</strong><b>'+(v===0?"X":v)+'</b></div>';
    else if(pode){p=X1.pontos(ci,J.dados,J.boca);h+='<button type="button" class="'+cl+' pode'+(p?'':' x')+'" data-c="'+ci+'" aria-label="'+(p?"Anotar "+p+" em ":"Riscar ")+c.nome+'"><strong>'+c.nome+'</strong><b>'+(p||"×")+'</b></button>'}
    else h+='<div class="'+cl+'"><strong>'+c.nome+'</strong><b></b></div>';
  }
  $("cartela").innerHTML=h+"</div>";$("cartela").className="cartela"+(meu?"":" dele");
  $("btn-ver").textContent=meu?"Ver cartela dele":"Ver a minha";
}
function desenhaHud(){
  var d=dif(),L=limite(),frente=J.eu.tot===J.ele.tot?null:(J.eu.tot>J.ele.tot?"eu":"ele");
  $("pt-eu").textContent=J.eu.tot;$("pt-ele").textContent=J.ele.tot;
  $("l-eu").classList.toggle("frente",frente==="eu");$("l-ele").classList.toggle("frente",frente==="ele");
  $("rod").textContent="RODADA "+Math.min(J.rod+1,RODADAS)+" DE "+RODADAS;
  $("med").style.width=Math.min(100,100*d/70)+"%";$("marca").style.left="calc("+Math.min(100,100*L/70)+"% - 1px)";
  $("medidor").classList.toggle("perigo",d>=.8*L);
  $("bh-txt").innerHTML="diferença <b>"+d+"</b> · estoura acima de <b>"+L+"</b>";
}
function desenha(rolando){
  var meu=J.vez==="eu",b=$("btn-rolar");
  desenhaHud();desenhaDados(rolando);desenhaCartela();
  $("vez").textContent=J.fim?"FIM":(meu?"SUA VEZ":"VEZ DELE");$("vez").className="vez"+(meu?"":" ele");
  $("tent").textContent=meu?3-J.lances:"-";
  b.disabled=!meu||ocupado||J.lances>=3||!!J.fim;b.textContent=J.lances===0?"JOGAR":"ROLAR";
  if(J.fim)return;
  var d=dif(),L=limite(),t;
  if(!meu)t="Ele está jogando...";
  else if(J.lances===0)t=J.eu.tot<J.ele.tot?"Você está <b>"+d+"</b> atrás. Se a diferença passar de <b>"+L+"</b>, a bomba é sua.":J.eu.tot>J.ele.tot?"Você está <b>"+d+"</b> na frente. Abra mais de <b>"+L+"</b> e a bomba é dele.":"Empatados. Quem abrir mais de <b>"+L+"</b> estoura o outro.";
  else if(J.lances<3)t="Toque nos dados para o \"fica\", ou anote uma casa.";
  else t="Acabaram os lances: anote ou risque uma casa.";
  $("dica").innerHTML=t;
}
function aviso(txt,cls){var e=document.createElement("div");e.className="aviso"+(cls?" "+cls:"");e.textContent=txt;$("app").appendChild(e);setTimeout(function(){e.remove()},950)}
function treme(c){var a=$("app");a.classList.remove("treme","tapa");void a.offsetWidth;a.classList.add(c)}

/* ---------- a cena (pixel art, 195 x 92) ---------- */
var CENA={ang:Math.PI,alvo:Math.PI,vel:0,t:0,pisca:0,proxPisca:2,boom:null,morto:null,dadosDele:null,olha:0,fag:[]};
var cv=$("cena"),g=cv.getContext("2d");
function px(x,y,w,h,c){g.fillStyle=c;g.fillRect(Math.round(x),Math.round(y),w,h)}
function olho(cx,cy,lado,abre,humor,ox,oy){   // lado: -1 = olho da esquerda, 1 = da direita
  var meia=[3,5,6,7,7,7,6,5,3],r,x,w,corta;
  for(r=-4;r<=4;r++){
    if(Math.abs(r)>4*abre)continue;
    w=meia[r+4];
    for(x=-w;x<=w;x++){
      corta=false;
      if(humor==="bravo"&&r<-3+5*((x*-lado+7)/14))corta=true;          // pálpebra inclinada para dentro
      if(humor==="calmo"&&r<-1)corta=true;                              // meio fechado, tranquilo
      if(corta)continue;
      px(cx+x,cy+r,1,1,Math.abs(x)>w-1||Math.abs(r)===4?"#c9781f":"#ffb347");
    }
  }
  if(abre>.5){var pw=humor==="tenso"?1:2;px(cx+ox-(pw>>1),cy-3+oy+(humor==="calmo"?2:0),pw,humor==="calmo"?5:7,"#0a0608");px(cx+ox+1,cy-2+oy+(humor==="calmo"?2:0),1,1,"#fff3d6")}
}
function desenhaCena(now){
  var dt=Math.min(.05,(now-(CENA.ult||now))/1000);CENA.ult=now;CENA.t+=dt;
  // mola do braço
  CENA.vel+=(CENA.alvo-CENA.ang)*60*dt;CENA.vel*=Math.pow(.02,dt);CENA.ang+=CENA.vel*dt;
  var x,y,i,t=CENA.t,pisc=Math.sin(t*23)>.86?0.82:1;      // a luminária falha de leve
  g.fillStyle="#050507";g.fillRect(0,0,195,92);
  // parede: prateleiras e garrafas quase invisíveis
  for(i=0;i<7;i++){px(8+i*9,30-(i%3)*3,4,10+(i%3)*3,"#0d0709");px(9+i*9,27-(i%3)*3,2,3,"#0d0709");px(128+i*9,31-(i%2)*4,4,9+(i%2)*4,"#0d0709");px(129+i*9,28-(i%2)*4,2,3,"#0d0709")}
  px(4,40,66,2,"#120a0c");px(124,40,66,2,"#120a0c");
  // cone de luz
  for(i=0;i<5;i++){g.fillStyle="rgba(255,70,40,"+(.035*pisc)+")";g.beginPath();g.moveTo(97-10,8);g.lineTo(97+10,8);g.lineTo(97+48+i*9,92);g.lineTo(97-48-i*9,92);g.fill()}
  // vulto do gato: só um pouco mais claro que o escuro
  if(!CENA.morto||CENA.morto!=="ele"){
    g.fillStyle="#0e080b";g.beginPath();g.ellipse(97,36,25,17,0,0,7);g.fill();
    g.beginPath();g.moveTo(74,30);g.lineTo(77,12);g.lineTo(90,24);g.fill();g.beginPath();g.moveTo(120,30);g.lineTo(117,12);g.lineTo(104,24);g.fill();
    g.fillStyle="#0b0608";g.fillRect(70,48,54,8);
  }
  // mesa em perspectiva
  for(y=52;y<92;y++){
    var k=(y-52)/40,xl=38-52*k,xr=157+52*k;
    for(x=Math.max(0,Math.floor(xl));x<Math.min(195,xr);x+=1){
      var dx=(x-97)/90,dy=(y-64)/34,luz=Math.max(0,1-(dx*dx+dy*dy))*pisc,
          veio=((x-97)*72/(y-18)+400)%26<1.2?0.72:1,c=Math.floor(22+58*luz)*veio;
      g.fillStyle="rgb("+Math.floor(c*1.25)+","+Math.floor(c*.5)+","+Math.floor(c*.38)+")";g.fillRect(x,y,1,1);
    }
  }
  px(38,52,119,1,"#6a2a1c");
  // dados dele do outro lado da mesa (pequenos; os que valem aparecem grandes embaixo da cena)
  if(CENA.dadosDele)for(i=0;i<5;i++){px(70+i*12,55,7,6,"#d9bb86");px(70+i*12,60,7,1,"#8a6a40");var v=CENA.dadosDele[i];if(v%2)px(73+i*12,57,1,1,"#1a0a0e");if(v>1){px(71+i*12,56,1,1,"#1a0a0e");px(75+i*12,59,1,1,"#1a0a0e")}if(v>3){px(75+i*12,56,1,1,"#1a0a0e");px(71+i*12,59,1,1,"#1a0a0e")}if(v===6){px(71+i*12,57,1,1,"#1a0a0e");px(75+i*12,58,1,1,"#1a0a0e")}}
  // copo de couro: fica do lado de quem joga
  if(!J.fim){if(J.vez==="eu"){px(140,72,13,14,"#1a0c08");px(139,71,15,3,"#3a1a10");px(142,77,9,2,"#a81720")}else{px(128,55,7,7,"#1a0c08");px(127,54,9,2,"#3a1a10")}}
  // mecanismo: base, haste, braço e bomba. ang = 0 aponta para ele (longe), PI aponta para você (perto)
  var a=CENA.ang,prof=(1-Math.cos(a))/2,tx=97+40*Math.sin(a),ty=60-8*Math.cos(a)+8*prof,rb=4+6*prof,frente=prof>.5;
  function bomba(){
    if(CENA.boom)return;
    var bx=tx,by=ty+rb*.4,L=limite(),pav=2+Math.round(L/12),s;
    // corrente
    px(tx,ty-2,1,3,"#8a8a96");
    g.fillStyle="#08080b";g.beginPath();g.arc(bx,by,rb,0,7);g.fill();
    g.fillStyle="#2c2c36";g.beginPath();g.arc(bx-rb*.3,by-rb*.3,rb*.45,0,7);g.fill();
    g.fillStyle="#08080b";g.beginPath();g.arc(bx-rb*.2,by-rb*.2,rb*.42,0,7);g.fill();
    px(bx-1,by-rb-1,3,2,"#55555f");
    for(s=0;s<pav;s++)px(bx+1+s*.7,by-rb-2-s,1,1,"#b08a50");                    // pavio: encurta conforme o limite cai
    var fx=bx+1+pav*.7,fy=by-rb-2-pav,quente=dif()>=.8*L;
    px(fx-1,fy-1,3,3,Math.floor(t*(quente?24:10))%2?"#ffd23e":"#ff7a1e");px(fx,fy,1,1,"#fff6dc");
    if(Math.random()<(quente?.9:.35))CENA.fag.push({x:fx,y:fy,vx:(Math.random()-.5)*30,vy:-10-Math.random()*25,v:.35});
  }
  function braco(){
    var n=24,j;for(j=0;j<=n;j++)px(97+(tx-97)*j/n,58+(ty-2-58)*j/n,2,2,j%6<1?"#44444e":"#7a7a86");
    px(97-(tx-97)*.22,58-(ty-2-58)*.22-1,4,4,"#3a3a44");                        // contrapeso
  }
  if(!frente){braco();bomba()}
  g.fillStyle="#1c1c22";g.beginPath();g.ellipse(97,70,11,3.5,0,0,7);g.fill();g.fillStyle="#32323c";g.beginPath();g.ellipse(97,69,9,2.5,0,0,7);g.fill();
  px(96,58,3,11,"#55555f");px(95,56,5,3,"#9a9aa6");
  if(frente){braco();bomba()}
  // faíscas do pavio
  for(i=CENA.fag.length-1;i>=0;i--){var f=CENA.fag[i];f.v-=dt;f.x+=f.vx*dt;f.y+=f.vy*dt;f.vy+=60*dt;if(f.v<=0){CENA.fag.splice(i,1);continue}px(f.x,f.y,1,1,f.v>.2?"#ffd23e":"#ff7a1e")}
  // olhos
  if(CENA.morto!=="ele"){
    CENA.proxPisca-=dt;if(CENA.proxPisca<=0){CENA.pisca=.16;CENA.proxPisca=2+Math.random()*4}
    if(CENA.pisca>0)CENA.pisca-=dt;
    var abre=CENA.pisca>0?Math.abs(CENA.pisca-.08)/.08:1,d=J.ele.tot-J.eu.tot,L2=limite(),
        humor=J.fim?"calmo":(J.vez==="ele"&&d<-.6*L2)?"tenso":d<-.4*L2?"bravo":d>.4*L2?"calmo":"normal",
        ox=Math.round(Math.sin(a)*2),oy=J.vez==="ele"?1:0;
    g.fillStyle="rgba(255,170,60,.07)";g.fillRect(74,28,46,13);
    olho(85,34,-1,abre,humor,ox,oy);olho(109,34,1,abre,humor,ox,oy);
  }
  // luminária
  px(96,0,2,5,"#2a1a1a");g.fillStyle="#5a0f14";g.beginPath();g.moveTo(84,10);g.lineTo(110,10);g.lineTo(104,4);g.lineTo(90,4);g.fill();px(84,10,27,1,"#a81720");
  px(94,11,7,2,pisc<1?"#c9781f":"#ffd23e");g.fillStyle="rgba(255,120,60,"+(.18*pisc)+")";g.beginPath();g.arc(97,12,9,0,7);g.fill();
  // explosão
  if(CENA.boom){
    var b=CENA.boom,e=(now-b.t0)/900;
    if(e<1){for(i=0;i<70;i++){var an=i*2.4,rr=(8+70*e)*(.4+((i*37)%10)/10);px(b.x+Math.cos(an)*rr,b.y+Math.sin(an)*rr*.7,3+((i*13)%4),3+((i*7)%4),["#fff6dc","#ffd23e","#ff7a1e","#a81720"][Math.min(3,Math.floor(e*4+((i*5)%2)))])}
      g.fillStyle="rgba(255,240,200,"+(1-e)*.8+")";g.beginPath();g.arc(b.x,b.y,10+50*e,0,7);g.fill()}
    else{for(i=0;i<16;i++)px(b.x-20+((i*29)%40)+Math.sin(t+i)*2,b.y-6-((t*8+i*9)%34),4,4,"rgba(60,60,70,.5)")}
  }
  if(CENA.morto==="eu"){g.fillStyle="rgba(168,23,32,.35)";g.fillRect(0,0,195,92)}
  requestAnimationFrame(desenhaCena);
}
function giraBomba(para){   // dá o tapa: a bomba roda meio giro até o lado de quem vai jogar
  CENA.alvo+=Math.PI;somTapa();treme("tapa");aviso("TAPA!","p");
}
function posBomba(){var a=CENA.alvo,prof=(1-Math.cos(a))/2;return {x:97+40*Math.sin(a),y:60-8*Math.cos(a)+8*prof+6}}

/* ---------- turno do jogador ---------- */
function espera(ms){return new Promise(function(r){setTimeout(r,ms)})}
function sorteia(){return 1+Math.floor(Math.random()*6)}
async function rolar(){
  if(J.vez!=="eu"||ocupado||J.lances>=3||J.fim)return;
  ocupado=true;somRola();
  for(var k=0;k<5;k++){for(var i=0;i<5;i++)if(!J.guard[i])J.dados[i]=sorteia();desenha(true);await espera(90)}
  J.boca=J.lances===0;J.lances++;ocupado=false;desenha();
  falaJogada(J.dados,J.boca);
}
function falaJogada(d,boca){
  var s=boca?" DE BOCA!":"!";
  if(X1.pontos(9,d,boca))aviso("GENERAL"+s);else if(X1.pontos(8,d,boca))aviso("QUADRADA"+s,"p");else if(X1.pontos(7,d,boca))aviso("SEGUIDA"+s,"p");else if(X1.pontos(6,d,boca))aviso("FULL"+s,"p");
}
function anota(q,ci){var p=X1.pontos(ci,J.dados,J.boca);J[q].sc[CATS[ci].id]=p;J[q].tot+=p;J.nova=q+CATS[ci].id;somAnota(p>0);return p}
async function anotar(ci){
  if(J.vez!=="eu"||ocupado||J.lances===0||J.fim||J.eu.sc[CATS[ci].id]!=null)return;
  ocupado=true;
  var p=anota("eu",ci);aviso(p?"+"+p:"X",p?"":"p");
  J.dados=[0,0,0,0,0];J.guard=[false,false,false,false,false];J.lances=0;desenha();
  await espera(650);
  J.vez="ele";giraBomba();desenha();
  await espera(900);
  vezDele();
}

/* ---------- turno do adversário ---------- */
async function vezDele(){
  var alpha=0.6*(RODADAS-1-J.rod)/9,rest=2,r,i;
  vendo="ele";J.guard=[false,false,false,false,false];
  for(;;){
    somRola();
    for(var k=0;k<5;k++){for(i=0;i<5;i++)if(!J.guard[i])J.dados[i]=sorteia();CENA.dadosDele=J.dados.slice();desenha(true);await espera(90)}
    J.boca=rest===2;desenha();falaJogada(J.dados,J.boca);
    await espera(850);
    r=X1.decide(mask(J.ele),J.dados,J.boca,rest,alpha);
    if(!r.fica)break;
    J.guard=r.fica;desenha();somTique();
    await espera(750);
    rest--;
  }
  var p=anota("ele",r.casa);aviso((p?"+"+p+" ":"riscou ")+CATS[r.casa].nome,"p");
  desenha();
  await espera(1100);
  J.dados=[0,0,0,0,0];J.guard=[false,false,false,false,false];CENA.dadosDele=null;
  confere();
}

/* ---------- a conta da bomba ---------- */
async function confere(){
  var d=dif(),L=limite(),perde=J.eu.tot<J.ele.tot?"eu":"ele";
  if(d>L){                                       // estourou em quem está atrás
    if(perde==="eu"){giraBomba();await espera(800)}
    explode(perde);return;
  }
  J.rod++;
  if(J.rod>=RODADAS){fim(J.eu.tot===J.ele.tot?"empate":(J.eu.tot>J.ele.tot?"eu":"ele"),false);return}
  J.vez="eu";vendo="eu";giraBomba();J.nova=null;ocupado=false;desenha();
}
function explode(quem){
  var p=posBomba();CENA.boom={x:p.x,y:p.y,t0:performance.now()};CENA.morto=quem;
  somBoom();treme("treme");var f=$("flash");f.classList.remove("on");void f.offsetWidth;f.classList.add("on");
  setTimeout(function(){fim(quem==="eu"?"ele":"eu",true)},1500);
}
function fim(vence,bomba){
  J.fim=vence;ocupado=true;vendo="eu";desenha();
  var t=vence==="eu"?(bomba?"BUM!":"ESCAPOU"):vence==="ele"?(bomba?"BUM!":"NÃO DEU"):"EMPATE",
      s=vence==="eu"?(bomba?"A bomba estourou do lado dele. Você abriu mais de "+limite()+" pontos de diferença.":"As 8 rodadas acabaram e você estava na frente."):
        vence==="ele"?(bomba?"A bomba estourou na sua mão. Ele abriu mais de "+limite()+" pontos de diferença.":"As 8 rodadas acabaram e ele estava na frente."):"As 8 rodadas acabaram empatadas. A bomba falhou.";
  $("cx").innerHTML='<h2'+(vence==="eu"?' class="bom"':'')+'>'+t+'</h2><p>'+s+'</p><p class="placar">VOCÊ '+J.eu.tot+' × '+J.ele.tot+' ELE</p><p>Rodada '+Math.min(J.rod+1,RODADAS)+' de '+RODADAS+'.</p><button type="button" id="de-novo">DE NOVO</button>';
  $("tela").hidden=false;$("de-novo").onclick=novo;
}
function regras(){
  $("cx").innerHTML='<h2 class="bom">MODO X1</h2><ul><li>Cada um tem a sua cartela. Você joga, dá o tapa e a bomba gira para ele.</li><li>Depois que os dois jogam, a bomba confere a <b>diferença de pontos</b>. Passou do limite, estoura em quem está atrás.</li><li>O limite começa em <b>60</b> e cai 5 por rodada. O pavio encurta junto.</li><li>São <b>8 rodadas</b>. Se a bomba não estourar, escapa quem estiver na frente.</li><li>Jogada especial no primeiro lance é de boca: +5 (General vale 100).</li></ul><button type="button" id="ok">VOLTAR</button>';
  $("tela").hidden=false;$("ok").onclick=function(){$("tela").hidden=true};
}

/* ---------- eventos ---------- */
$("btn-rolar").addEventListener("click",rolar);
$("dados").addEventListener("click",function(e){var b=e.target.closest("[data-i]");if(!b||J.vez!=="eu"||ocupado)return;var i=+b.getAttribute("data-i");J.guard[i]=!J.guard[i];somTique();desenhaDados()});
$("cartela").addEventListener("click",function(e){var b=e.target.closest("[data-c]");if(b)anotar(+b.getAttribute("data-c"))});
$("btn-ver").addEventListener("click",function(){vendo=vendo==="eu"?"ele":"eu";desenhaCartela()});
$("btn-regras").addEventListener("click",regras);
X1.prepara();novo();requestAnimationFrame(desenhaCena);
window.X1J={estado:function(){return J},cena:CENA,desenha:desenha,confere:confere,explode:explode,gira:giraBomba};   // só para testes
})();
