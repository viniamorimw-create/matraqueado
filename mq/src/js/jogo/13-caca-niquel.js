
var MAQ_PESOS=[{c:.60,i:.30,r:.09,l:.01},{c:.35,i:.40,r:.20,l:.05},{c:.15,i:.40,r:.33,l:.12}];   // bronze, prata, ouro (nov/2026: menos raras, a noitada estava fácil)
var MAQ_NOME=["BRONZE","PRATA","OURO"],MAQ_PRATA=1.25,MAQ_OURO=1.5;   // dez/2026: prata e ouro um pouco mais longe da meta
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

/* caça-níquel: 3 rolos, cada um para num bônus; você escolhe 1. 3 da mesma raridade (menos comum) dão uma 4ª opção, de raridade acima */
// geometria da máquina nova (MAQ_GEO, em maq_arte.js): janelas de 28×54 px, um símbolo inteiro no centro e meio em cima e embaixo
var SL_W=161,SL_H=175,TH=27,REEL_X=[21,57,93],REEL_W=28,REEL_Y=53,REEL_H=54;
var SL={tiles:[[],[],[]],ini:[0,0,0],F:[18,26,36],stop:[1500,2300,3200],esc:[]};   // tiles: o cilindro de cada rolo · ini: casa em que ele começa · F: quantas casas ele gira
function sorteiaRar(w){var x=Math.random(),acc=0;for(var i=0;i<4;i++){acc+=w[RAR_ORDEM[i]];if(x<acc)return RAR_ORDEM[i]}return "l"}
function pegaBonus(r,esc){
  var ordem=[r].concat(RAR_ORDEM.slice(0,RAR_ORDEM.indexOf(r)).reverse(),RAR_ORDEM.slice(RAR_ORDEM.indexOf(r)+1)),k,pool;
  var itensJa=R.itens.length+esc.filter(function(x){return x.t==="item"}).length;
  if(R&&R.semfim&&Math.random()<.35){var mm=BONUS.filter(function(b){return b.t==="mult"&&b.r===r&&esc.indexOf(b)<0});if(mm.length)return mm[0]}   // sem fim: o multiplicador aparece bastante
  for(k=0;k<ordem.length;k++){
    pool=BONUS.filter(function(b){return b.r===ordem[k]&&esc.indexOf(b)<0&&(b.t!=="mult"||(R&&R.semfim))&&!(b.t==="pts"&&R&&R.semfim)&&!(b.t==="rel"&&R.relics.indexOf(b.id)>=0)&&!(b.t==="item"&&itensJa>=MAX_ITENS)});
    if(pool.length)return pool[Math.floor(Math.random()*pool.length)];
  }
  return bonusPor("pt10");
}
// letrinhas 3x5 para o letreiro da máquina
var F35={A:"010101111101101",B:"110101110101110",C:"011100100100011",E:"111100110100111",J:"001001001101010",K:"101101110101101",L:"100100100100111",O:"111101101101111",P:"110101110100100",Q:"111101101111001",R:"110101110101101",S:"011100010001110",T:"111010010010010",U:"101101101101111","4":"101101111001001"};
// peças da máquina (imagens em maq_arte.js)
var MAQ={gab:null,alav:null,sim:null,ok:false};
function maqMetais(){var a=arguments;MAQ.met={g:[],a:[]};for(var i=0;i<3;i++){var g=new Image();g.src=a[i];MAQ.met.g.push(g);var v=new Image();v.src=a[3+i];MAQ.met.a.push(v)}}
function maqImg(tipo){var n=nivelSlot(R&&R.slot),im=MAQ.met&&MAQ.met[tipo][n];return im&&im.complete&&im.naturalWidth?im:(tipo==="g"?MAQ.gab:MAQ.alav)}
function maqCarrega(a,b,c){var n=0,fim=function(){if(++n===3)MAQ.ok=true};
  [["gab",a],["alav",b],["sim",c]].forEach(function(x){var im=new Image();im.onload=fim;im.src=x[1];MAQ[x[0]]=im})}
// figura de cada prêmio: lendária = cabeça do gato de ouro; dado colorido = dado; relíquia = amuleto; item = carta; pontos = saco de moedas
var SIMB={dado:0,amuleto:1,carta:2,saco:3,ficha:4,gato:5,chope:6};
function simbolo(b){return b.t==="mult"?SIMB.chope:b.r==="l"?SIMB.gato:b.t==="rel"?((b.gem||b.verm||b.azul)?SIMB.dado:SIMB.amuleto):b.t==="item"?SIMB.carta:SIMB.saco}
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
    SL.tiles[i]=rars.map(function(r){var pool=BONUS.filter(function(b){return b.r===r&&(b.t!=="mult"||R.semfim)});return pool[Math.floor(Math.random()*pool.length)]});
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
    if(R.slotPorta){du=null;niv=Math.min(2,R.maqNiv||0);turbo=niv>0;w=MAQ_PESOS[niv];R.maqNiv=0}   // sem fim: a máquina é uma das mesas; prata/ouro vêm da última mesa
    for(i=0;i<3;i++){var r=sorteiaRar(w);rs.push(r);esc.push(pegaBonus(r,esc))}
    var jack=rs[0]===rs[1]&&rs[1]===rs[2]&&rs[0]!=="c";
    if(jack)esc.push(pegaBonus(PROX[rs[0]],esc));
    var cx=-1;if(R.mald){cx=esc.length;esc.push(pegaBonus(sorteiaRar(w),esc))}
    if(temPerso("arara"))for(var ka=0;ka<1+nivHab("arara");ka++)esc.push(pegaBonus(sorteiaRar(w),esc));   // arara: olho vivo   // maldição vencida: uma opção a mais
    for(var kf=0;kf<nivel("ficha");kf++)esc.push(pegaBonus(sorteiaRar(w),esc));   // balcão: ficha extra
    R.estado="slot";
    R.slot={ids:esc.map(function(b){return b.id}),jack:jack,cx:cx,turbo:turbo,nivel:niv,pts:pts,alvo:du?du.ele:R.alvo,duelo:!!du,porta:!!R.slotPorta,pick:null};
    salvaRun();
  }
  var s=R.slot;
  preparaSlot();
  $("sl-tit").textContent=s.porta?"Caça-níquel":(function(){var e=etapa(R.fase);return e.duelo?"Venceu "+e.nome+"!":e.conf>=e.n?"Mesa "+e.mesa+" fechada":"Conferência "+e.conf+" superada"})();
  $("sl-sub").innerHTML=subSlot()+(function(){var h=R.hist[R.hist.length-1];return h&&R.semfim&&!s.porta?'<br><span class="sl-noite">+'+pontosEtapa(h)+' · Noite: <b>'+pontosNoite().toLocaleString("pt-BR")+'</b> pts</span>':""})();
  $("sl-res").hidden=true;$("sl-res").innerHTML="";$("slot").classList.remove("com-res");$("sl-ok").hidden=true;$("sl-girar").hidden=false;$("sl-girar").disabled=false;
  pintaSlot(0,false);
  $("slot").hidden=false;$("slot").scrollTop=0;requestAnimationFrame(setaSlot);
  if(s.pick){pintaSlot(99999,false);mostraSlot(false)}
}
function setaSlot(){var sl=$("slot"),b=$("sl-seta");b.hidden=sl.hidden||sl.scrollHeight-sl.clientHeight-sl.scrollTop<12}
$("sl-seta").addEventListener("click",function(){$("slot").scrollTo({top:$("slot").scrollHeight,behavior:"smooth"})});
function subSlot(){var s=R.slot;
  if(s.porta)return "<b>Máquina de "+MAQ_NOME[nivelSlot(s)]+(nivelSlot(s)?"!":".")+"</b>"+(nivelSlot(s)?"":" Bata prata ou ouro numa mesa para turbinar a próxima.");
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
  else if(b.t==="mult"){if(b.x)R.multX=(R.multX||1)*b.x;else R.multAdd=(R.multAdd||0)+b.v}
  else R.credProx+=b.v;
}
function mostraSlot(som){
  var h="",s=R.slot,n=SL.esc.length;
  SL.esc.forEach(function(b,k){
    var tipo=b.t==="mult"?"Multiplicador":b.t==="rel"?"Bênção":b.t==="item"?"Item de uso único":"Pontos";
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
$("sl-ok").addEventListener("click",function(){$("slot").hidden=true;R.slotPorta=0;R.fase++;comecaFase(true)});
function somTick(){toca([1900],0,.02)}
