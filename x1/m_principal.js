
(function(){
"use strict";
var CATS=[
  {id:"u1",nome:"Ás",desc:"soma dos 1",n:1},
  {id:"u2",nome:"Duque",desc:"soma dos 2",n:2},
  {id:"u3",nome:"Terno",desc:"soma dos 3",n:3},
  {id:"u4",nome:"Quadra",desc:"soma dos 4",n:4},
  {id:"u5",nome:"Quina",desc:"soma dos 5",n:5},
  {id:"u6",nome:"Sena",desc:"soma dos 6",n:6},
  {id:"full",nome:"Full",desc:"3 + 2 iguais · 10 (15 de boca)"},
  {id:"seq",nome:"Seguida",desc:"1–5 ou 2–6 · 20 (25 de boca)"},
  {id:"quadra",nome:"Quadrada",desc:"4 iguais · 30 (35 de boca)"},
  {id:"general",nome:"General",desc:"5 iguais · 50 (100 de boca)"}
];
var ORDEM=["u1","full","u4","u2","seq","u5","u3","quadra","u6","general"];
var vendo=0,ultCasa=null;   // ultCasa: casa recém-anotada (ganha o carimbo)
var PINGOS={1:[4],2:[0,8],3:[0,4,8],4:[0,2,6,8],5:[0,2,4,6,8],6:[0,2,3,5,6,8]};
var MAX_JOGADAS=3;
var S, rolando=false;
var $=function(id){return document.getElementById(id)};

/* ---------- animação da jogada (copo, mão e dados) ---------- */
// Tudo aqui é função do tempo t (ms desde o início da animação): poseAtor(t) e estadoDado(t) dizem onde cada
// coisa está naquele instante, e rodaCena() só redesenha a cada "quadro" (T.quadro ms), no ritmo da pixel art.
var T={quadro:60,                    // ms por quadro (~16 quadros/s)
  volta:300,voltaEsc:50,             // dado voltando ao copo / atraso entre um dado e o seguinte
  entra:240,chac:480,incl:180,       // mão entra, chacoalha, tomba o copo
  saida:80,voo:440,                  // atraso entre dados saindo (cascata) / duração do voo de cada dado
  desinc:220,maoSai:240,             // copo volta a ficar em pé / mão sai
  voltaTodos:240,voltaTodosEsc:40};  // ao anotar: todos os dados voltam ao copo
var LENTO=parseFloat((location.search.match(/[?&]lento=([\d.]+)/)||[])[1])||1;
var AW=72,AH=72;                     // tamanho do quadro do ator (copo + mão), em pixels da pixel art
var AO={x:23,y:18};                  // onde o copo (26x28) é colado dentro desse quadro
var PIV={x:36,y:36};                 // pivô da rotação (centro do quadro, na altura do punho)
var BOCA={x:36,y:22};                // boca do copo dentro do quadro
var INCL=82,INCL_EXTRA=10;           // graus: copo tombado, e inclinação extra enquanto os dados saem
var LEVANTA=26,AVANCA=10;            // px: quanto o copo sobe e avança ao tombar
var ARCO=36;                         // px: altura do arco do voo dos dados
var SAC=[-9,10,-11,9,-8,11,-10,8];   // graus do chacoalhar, um por quadro
var PAL={o:"#10182c",p:"#e0a574",l:"#f4c99a",s:"#b4764a",m:"#2d4070",n:"#1b2a4a",h:"#4a63a0",c:"#ecd9ae",k:"#c9b98a"};
var cenaAtiva=false,cena={raf:0},copoBase=null,srcAtor=null;

function semMovimento(){return !!(window.matchMedia&&window.matchMedia("(prefers-reduced-motion: reduce)").matches)}
function lim(u){return u<0?0:u>1?1:u}
function suave(u){u=lim(u);return 1-(1-u)*(1-u)}                    // começa rápido, freia no fim
function acelera(u){u=lim(u);return u*u}                            // começa devagar, acelera
function vaiVolta(u){u=lim(u);return u<.5?2*u*u:1-2*(1-u)*(1-u)}   // devagar nas pontas
function degrau(v,n){return Math.round(v*n)/n}                      // v arredondado em passos de 1/n

// mão em pixel art (punho fechado + braço de manga azul). d = quanto ela está afastada, na diagonal do braço.
function pintaMao(c,d){
  var X=-d,Y=d,y,n,xl,fx=27,fy=34;
  function r(x,y,w,h,col){c.fillStyle=PAL[col];c.fillRect(x+X,y+Y,w,h)}
  for(y=46;y<=75;y++){                       // braço: faixa diagonal (1 px por linha)
    n=y-46;xl=26-n;
    r(xl,y,10,1,"o");
    r(xl+1,y,8,1,n<3?"p":n<6?"c":"m");
    if(n<3)r(xl+7,y,2,1,"s");
    else if(n<6)r(xl+7,y,2,1,"k");
    else{r(xl+1,y,2,1,"h");r(xl+7,y,2,1,"n")}
  }
  r(fx+2,fy,14,13,"o");r(fx,fy+2,18,9,"o");   // punho: contorno arredondado
  r(fx+3,fy+1,12,11,"p");r(fx+1,fy+3,16,7,"p");
  r(fx+1,fy+2,5,8,"l");                        // dorso da mão (mais claro)
  r(fx+6,fy+1,1,11,"s");                       // linha dos nós dos dedos
  [3,6,9].forEach(function(k){r(fx+7,fy+k,9,1,"s")});     // separação dos 4 dedos
  [1,4,7,10].forEach(function(k){r(fx+8,fy+k,6,1,"l")});  // brilho de cada dedo
  [3,6,9].forEach(function(k){r(fx+16,fy+k,1,1,"o")});    // pontas dos dedos
}

// gira o quadro em torno do pivô, pixel a pixel (vizinho mais próximo), para não borrar a pixel art
function giraQuadro(src,dst,deg){
  var W=src.width,H=src.height,cx=PIV.x,cy=PIV.y,a=deg*Math.PI/180,cs=Math.cos(a),sn=Math.sin(a);
  var si=src.getContext("2d").getImageData(0,0,W,H),dc=dst.getContext("2d"),di=dc.createImageData(W,H),sd=si.data,dd=di.data,x,y,dx,dy,sx,sy,o,q;
  for(y=0;y<H;y++)for(x=0;x<W;x++){
    dx=x+.5-cx;dy=y+.5-cy;
    sx=Math.floor(cx+dx*cs+dy*sn);sy=Math.floor(cy-dx*sn+dy*cs);
    if(sx<0||sy<0||sx>=W||sy>=H)continue;
    o=(sy*W+sx)*4;q=(y*W+x)*4;
    dd[q]=sd[o];dd[q+1]=sd[o+1];dd[q+2]=sd[o+2];dd[q+3]=sd[o+3];
  }
  dc.putImageData(di,0,0);
}

// medidas da tela neste momento (px relativos à mesa): posição do copo, centro de cada casa de dado, etc.
function geoCena(){
  var m=$("mesa"),mr=m.getBoundingClientRect(),ox=mr.left+m.clientLeft,oy=mr.top+m.clientTop;
  var br=$("btn-copo").getBoundingClientRect(),kx=br.width/26,ky=br.height/28;
  var g={kx:kx,ky:ky,ax:br.left-ox-AO.x*kx,ay:br.top-oy-AO.y*ky,slots:[],lift:[]};
  var el=$("dados").children,i,e,r1,r2;
  for(i=0;i<5;i++){
    e=el[i];r1=e.getBoundingClientRect();e.style.transform="none";r2=e.getBoundingClientRect();e.style.transform="";
    g.lift.push(r1.top-r2.top);                // quanto o dado "fica" está levantado
    g.slots.push({x:r2.left-ox+r2.width/2,y:r2.top-oy+r2.height/2});
  }
  g.m0=pontoAtor(g,BOCA,{th:0,x:0,y:0});       // boca do copo em pé
  return g;
}
// ponto do quadro do ator -> px na mesa, para uma pose P (ângulo e deslocamento)
function pontoAtor(g,pt,P){
  var a=P.th*Math.PI/180,c=Math.cos(a),s=Math.sin(a),dx=pt.x-PIV.x,dy=pt.y-PIV.y;
  return {x:g.ax+g.kx*(PIV.x+dx*c-dy*s)+P.x,y:g.ay+g.ky*(PIV.y+dx*s+dy*c)+P.y};
}

// linha do tempo de uma rolagem. Os dados da mesa (que não estão "fica") voltam ao copo, a mão entra e
// chacoalha, o copo tomba, os dados saem em cascata, o copo desce e a mão sai.
function planoRolagem(antigos,novos,guard,haDados){
  var p={dados:[]},ids=[],i,t,n,j;
  for(i=0;i<5;i++)if(!guard[i])ids.push(i);
  n=ids.length;
  t=haDados?T.volta+(n-1)*T.voltaEsc:0;
  p.ent=t;t+=T.entra;
  p.chac=t;t+=T.chac;
  p.incl=t;t+=T.incl;
  p.sai=t;
  for(i=0;i<5;i++){
    j=ids.indexOf(i);
    p.dados[i]=j<0?null:{volta:haDados?j*T.voltaEsc:-1,vd:T.volta,sai:p.sai+j*T.saida,v0:antigos[i],v1:novos[i],lift:0};
  }
  p.casc=(n-1)*T.saida;
  p.desinc=p.sai+p.casc+120;
  p.maoSai=p.desinc+T.desinc;
  p.dur=Math.max(p.maoSai+T.maoSai,p.sai+p.casc+T.voo);
  return p;
}
// linha do tempo curta de quando se anota na cartela: todos os dados voltam ao copo
function planoRetorno(antigos,g){
  var p={dados:[]},i;
  for(i=0;i<5;i++)p.dados[i]={volta:i*T.voltaTodosEsc,vd:T.voltaTodos,sai:Infinity,v0:antigos[i],v1:antigos[i],lift:g.lift[i]};
  p.dur=T.voltaTodos+4*T.voltaTodosEsc;
  return p;
}

// onde está o copo (e a mão) no instante t
function poseAtor(t,p){
  var P={th:0,x:0,y:0,mao:1},u,f;                // mao: 1 = fora da tela, 0 = segurando o copo
  if(t<p.ent)return P;
  if(t<p.chac){P.mao=1-suave((t-p.ent)/T.entra);return P}
  P.mao=0;
  if(t<p.incl){f=Math.floor((t-p.chac)/T.quadro);P.th=SAC[f%SAC.length];P.y=(f%2)?-4:0;return P}
  if(t<p.sai){u=suave((t-p.incl)/T.incl);P.th=INCL*u;P.y=-LEVANTA*u;P.x=AVANCA*u;return P}
  if(t<p.desinc){P.th=INCL+INCL_EXTRA*lim((t-p.sai)/Math.max(p.casc,1));P.y=-LEVANTA;P.x=AVANCA;return P}
  if(t<p.maoSai){u=1-vaiVolta((t-p.desinc)/T.desinc);P.th=(INCL+INCL_EXTRA)*u;P.y=-LEVANTA*u;P.x=AVANCA*u;return P}
  P.mao=acelera((t-p.maoSai)/T.maoSai);
  return P;
}

// onde está o dado i no instante t: voltando ao copo, escondido dentro dele, voando para a casa ou já parado
function estadoDado(i,t,p,g){
  var d=p.dados[i],s0=g.slots[i],m0=g.m0,r={vis:true,tf:"",v:d.v1,pouso:false,entrou:false},u,e,x,y,s,rot,M;
  if(d.volta>=0&&t<d.volta+d.vd){
    u=lim((t-d.volta)/d.vd);e=acelera(u);
    x=s0.x+(m0.x-s0.x)*e;y=(s0.y+d.lift)+(m0.y-(s0.y+d.lift))*e;
    s=degrau(1-.7*e,10);
    r.v=d.v0;r.tf="translate("+(x-s0.x)+"px,"+(y-s0.y)+"px) scale("+s+")";
    return r;
  }
  if(t<d.sai){r.vis=false;r.entrou=d.volta>=0;return r}
  u=(t-d.sai)/T.voo;
  if(u>=1){r.pouso=true;return r}
  M=pontoAtor(g,BOCA,poseAtor(d.sai,p));         // a boca do copo na hora em que esse dado sai
  x=M.x+(s0.x-M.x)*u;y=M.y+(s0.y-M.y)*u-4*ARCO*u*(1-u);
  s=degrau(.3+.7*Math.pow(u,1.2),10);            // cresce em degraus até o tamanho final, ao chegar
  rot=Math.round(28*(1-u)*(i%2?1:-1)/6)*6;
  r.v=1+Math.floor(Math.random()*6);             // enquanto voa, as faces trocam
  r.tf="translate("+(x-s0.x)+"px,"+(y-s0.y)+"px) rotate("+rot+"deg) scale("+s+")";
  return r;
}

function mostraAtor(g){
  var a=$("ator");a.style.width=AW*g.kx+"px";a.style.height=AH*g.ky+"px";a.style.display="block";
  if(!copoBase){copoBase=document.createElement("canvas");copoBase.width=26;copoBase.height=28;copoBase.getContext("2d").drawImage($("copo"),0,0)}
  if(!srcAtor){srcAtor=document.createElement("canvas");srcAtor.width=AW;srcAtor.height=AH}
  $("copo").style.visibility="hidden";           // o copo parado dá lugar ao copo animado
}
function escondeAtor(){$("ator").style.display="none";$("copo").style.visibility=""}
function desenhaAtor(P,g){
  var c=srcAtor.getContext("2d",{willReadFrequently:true});
  c.clearRect(0,0,AW,AH);
  c.drawImage(copoBase,AO.x,AO.y);
  if(P.mao<1)pintaMao(c,Math.round(P.mao*44));
  giraQuadro(srcAtor,$("ator"),P.th);
  $("ator").style.transform="translate("+(g.ax+Math.round(P.x/g.kx)*g.kx)+"px,"+(g.ay+Math.round(P.y/g.ky)*g.ky)+"px)";
}
// aplica nos 5 dados da mesa o estado do instante t (e toca os sons de cada chegada)
function aplicaDados(t,p,g){
  var el=$("dados").children,i,d,st,e;
  for(i=0;i<5;i++){
    d=p.dados[i];if(!d)continue;               // dado "fica": não se mexe
    st=estadoDado(i,t,p,g);e=el[i];
    e.style.visibility=st.vis?"visible":"hidden";
    e.style.transform=st.tf;
    setFace(e,st.v);
    if(st.pouso&&!d.pousou){d.pousou=true;somPouso();tremer(1);var cp=centro(e);particulas(cp.x,cp.y+e.offsetHeight/2,5,OSSO,{v:130,vida:.35,cone:-Math.PI/2,abre:2.6})}
    if(st.entrou&&!d.entrou){d.entrou=true;somEntra()}
  }
}
// toca a animação: chama quadro(t) a cada T.quadro ms e fim() quando acaba
function rodaCena(dur,quadro,fim,q){
  q=q||T.quadro;
  var t0=performance.now(),ult=-1;
  function passo(now){
    var t=Math.max(0,(now-t0)/LENTO),tq=Math.floor(t/q)*q;
    if(t>=dur){cena.raf=0;quadro(dur);fim();return}
    if(tq!==ult){ult=tq;quadro(tq)}
    cena.raf=requestAnimationFrame(passo);
  }
  quadro(0);
  cena.raf=requestAnimationFrame(passo);
}
function cancelaCena(){
  if(cena.raf){cancelAnimationFrame(cena.raf);cena.raf=0}
  if(cenaAtiva){cenaAtiva=false;rolando=false;escondeAtor()}
}

/* ---------- pixel art ---------- */
function pintaPano(){
  var c=$("pano"),g=c.getContext("2d"),W=c.width,H=c.height;
  var cores=["#3b1320","#4a141f","#5d161d","#6e181e","#7d1b20","#8a1f23"];
  for(var y=0;y<H;y++)for(var x=0;x<W;x++){
    var u=x/W,v=y/H*1.8;
    var a=Math.sin(u*6+2*Math.sin(v*5+1))+Math.sin(v*7+2.5*Math.sin(u*4-.5))+.6*Math.sin((u+v)*9+Math.sin(u*8));
    var r=Math.sin(x*12.9898+y*78.233)*43758.5453;r=(r-Math.floor(r)-.5)*.3;
    a+=r;
    var k=a<-1.5?0:a<-.9?1:a<-.3?2:a<.5?3:a<1.4?4:5;
    g.fillStyle=cores[k];g.fillRect(x,y,1,1);
  }
  try{
    var m=document.createElement("canvas");m.width=96;m.height=60;
    m.getContext("2d").drawImage(c,0,40,96,60,0,0,96,60);
    var mg=m.getContext("2d");mg.fillStyle="rgba(120,16,20,.45)";mg.fillRect(0,0,96,60);
    $("mesa").style.backgroundImage="url("+m.toDataURL()+")";
    var u="url("+c.toDataURL()+")";$("inicio").style.backgroundImage=u;$("regras").style.backgroundImage=u;$("painel").style.backgroundImage=u;$("slot").style.backgroundImage=u;
  }catch(e){}
}
function mapa(cv,linhas,pal){
  var g=cv.getContext("2d");
  linhas.forEach(function(l,y){for(var x=0;x<l.length;x++){var p=pal[l[x]];if(p){g.fillStyle=p;g.fillRect(x,y,1,1)}}});
}
function pintaGatos(){
  var gato=[
    "..k..........k..",
    ".kkk........kkk.",
    ".kkkk......kkkk.",
    ".kkkkkkkkkkkkkk.",
    "kkkkkkkwwkkkkkkk",
    "kwwkkkkwwkkkkwwk",
    "kkwwwkwwwwkwwwkk",
    "kkkkkkwwwwkkkkkk",
    ".kkkkwwwwwwkkkk.",
    ".kkkwwwrrwwwkkk.",
    "..kwwwwrrwwwwk..",
    "...kwwkwwkwwk...",
    "....kkkkkkkk...."];
  var cs=document.querySelectorAll(".gato");
  for(var i=0;i<cs.length;i++){var g=cs[i].getContext("2d");g.save();g.translate(1,1);mapa(cs[i],[],{});
    gato.forEach(function(l,y){for(var x=0;x<l.length;x++){var p={k:"#09090d",w:"#ffffff",r:"#ff252d"}[l[x]];if(p){g.fillStyle=p;g.fillRect(x,y,1,1)}}});g.restore()}
}
function mapa(cv,linhas,pal){
  var g=cv.getContext("2d");
  linhas.forEach(function(l,y){for(var x=0;x<l.length;x++){var p=pal[l[x]];if(p){g.fillStyle=p;g.fillRect(x,y,1,1)}}});
}
function pintaPata(){
  var c=document.createElement("canvas");c.width=11;c.height=8;
  mapa(c,["...##.##...","...##.##...","##.......##","##..###..##","...#####...","..#######..","..#######..","...#####..."],{"#":"#d3212c"});
  try{document.documentElement.style.setProperty("--pata","url("+c.toDataURL()+")")}catch(e){}
}
function pintaFeltro(){
  var c=document.createElement("canvas"),g=c.getContext("2d"),cores=["#8f131a","#941520","#8a1118","#99161f","#8f131a"],x,y;c.width=48;c.height=48;
  for(y=0;y<48;y++)for(x=0;x<48;x++){g.fillStyle=cores[Math.floor(Math.random()*cores.length)];g.fillRect(x,y,1,1)}
  try{document.documentElement.style.setProperty("--fundo","url("+c.toDataURL()+")")}catch(e){}
}
function pintaEnfeites(){pintaGatos();pintaCopo();pintaPata();pintaFeltro()}
function pintaCopo(){
  var W=26,H=28,G=[],x,y,w,r,c,cx=13;
  for(y=0;y<H;y++)G.push([]);
  function set(x,y,c){if(x>=0&&x<W&&y>=0&&y<H)G[y][x]=c}
  function larg(y){return Math.round(10-(y-4)*0.11)-(y===25?1:0)}
  for(y=4;y<=25;y++){
    w=larg(y);
    for(x=cx-w;x<cx+w;x++){
      r=(x-(cx-w))/(2*w-1);
      c=r<.1?"#6b3416":r<.28?"#bd6e31":r<.4?"#a35c29":r<.74?"#8a4a22":r<.9?"#71391a":"#552810";
      if(c==="#8a4a22"&&(x*7+y*13)%11===0)c="#7c411d";
      if(c==="#bd6e31"&&(x+y)%5===0)c="#d08442";
      set(x,y,c);
    }
  }
  for(y=5;y<=7;y++)for(x=cx-10;x<cx+10;x++){r=(x-(cx-10))/19;set(x,y,r<.1?"#8a4a22":r<.35?"#e3a765":r<.8?"#c98442":"#9a5f2c")}
  for(x=cx-9;x<cx+9;x+=2)set(x,9,"#ecd29a");
  for(y=22;y<=23;y++){w=larg(y);for(x=cx-w;x<cx+w;x++){r=(x-(cx-w))/(2*w-1);set(x,y,r<.3?"#7a3f1c":r<.8?"#5f2f14":"#43200c")}}
  for(x=cx-7;x<cx+7;x+=2)set(x,20,"#ecd29a");
  for(y=1;y<=6;y++)for(x=cx-10;x<cx+10;x++){
    var dx=(x+.5-cx)/10,dy=(y+.5-4)/3,d=dx*dx+dy*dy;
    if(d<=1)set(x,y,d>.6?(x<cx-3?"#e3a765":"#c98442"):(dy<-.1?"#1f0e07":"#3d1c0e"));
  }
  ["#.......#","##.....##","#########","#.##.##.#","#########",".###.###."].forEach(function(l,j){
    for(var i=0;i<l.length;i++)if(l[i]==="#")set(cx-5+i+1,11+j,j===5?"#d9bb8a":"#f1d9a8");
  });
  var g=$("copo").getContext("2d");
  for(y=0;y<H;y++)for(x=0;x<W;x++){
    c=G[y][x];
    if(!c){var viz=(G[y][x-1]||G[y][x+1]||(G[y-1]&&G[y-1][x])||(G[y+1]&&G[y+1][x]));if(viz)c="#1a0d06"}
    if(c){g.fillStyle=c;g.fillRect(x,y,1,1)}
  }
}

/* ---------- som ---------- */
var AC=null,mudo=false,chiado=null;
try{mudo=localStorage.getItem("general5-mudo")==="1"}catch(e){}
function audio(){
  if(mudo)return null;
  try{
    if(!AC){var K=window.AudioContext||window.webkitAudioContext;if(!K)return null;AC=new K()}
    if(AC.state==="suspended")AC.resume();
    return AC;
  }catch(e){return null}
}
function clac(a,t,freq,vol,dur){
  try{
    if(!chiado){chiado=a.createBuffer(1,a.sampleRate*.2,a.sampleRate);var d=chiado.getChannelData(0);for(var i=0;i<d.length;i++)d[i]=Math.random()*2-1}
    var s=a.createBufferSource(),f=a.createBiquadFilter(),g=a.createGain();
    s.buffer=chiado;f.type="bandpass";f.frequency.value=freq;f.Q.value=1.2;
    g.gain.setValueAtTime(vol,t);g.gain.exponentialRampToValueAtTime(.001,t+dur);
    s.connect(f);f.connect(g);g.connect(a.destination);s.start(t);s.stop(t+dur);
  }catch(e){}
}
function nota(a,t,freq,dur,vol){
  try{
    var o=a.createOscillator(),g=a.createGain();
    o.type="square";o.frequency.value=freq;
    g.gain.setValueAtTime(vol,t);g.gain.exponentialRampToValueAtTime(.001,t+dur);
    o.connect(g);g.connect(a.destination);o.start(t);o.stop(t+dur);
  }catch(e){}
}
function toca(freqs,passo,dur){var a=audio();if(!a)return;var t=a.currentTime+.01;freqs.forEach(function(f,i){nota(a,t+i*passo,f,dur,.07)})}
function somPouso(){var a=audio();if(!a)return;var t=a.currentTime+.01;clac(a,t,800+Math.random()*700,.4,.07);clac(a,t+.05,1300,.22,.05)}
function somEntra(){var a=audio();if(!a)return;clac(a,a.currentTime+.01,600+Math.random()*500,.16,.04)}
function somCopo(){
  var a=audio();if(!a)return;var t=a.currentTime+.01;
  for(var i=0;i<9;i++)clac(a,t+i*.05+Math.random()*.015,600+Math.random()*1100,.3,.05);
}
function somFica(on){toca([on?740:494],0,.06)}
function somAnota(p){toca(p>0?[523,784]:[220,165],.09,.12)}
function somGeneral(){toca([523,659,784,1047,784,1047],.1,.16)}
function somFim(){toca([392,523,659,784,659,784,1047],.13,.2)}

/* ---------- efeitos de tela ---------- */
// Tudo aqui é enfeite: nenhum efeito muda regra ou pontuação. fxOk() desliga tudo (menu "Efeitos" ou "reduzir movimento").
var fxOff=false;try{fxOff=localStorage.getItem("general5-fx")==="0"}catch(e){}
function fxOk(){return !fxOff&&!semMovimento()}
var OURO=["#e3b341","#f6d77a","#fff6dc","#a87a1f"],VERM=["#d63a2a","#8f1b14","#ff8a7a"],OSSO=["#f3e8cf","#cbb994"],FOGO=["#ff9a2e","#ffd23e","#d63a2a"];
var FX={p:[],raf:0,ult:0,fogo:0};
function fxPasso(now){
  var c=$("fx"),g=c.getContext("2d"),dt=Math.min(50,now-FX.ult)/1000,i,p,vivos=[];FX.ult=now;
  g.clearRect(0,0,c.width,c.height);
  for(i=0;i<FX.p.length;i++){
    p=FX.p[i];p.t+=dt;if(p.t>=p.vida)continue;
    if(p.t<0){vivos.push(p);continue}
    if(p.tx!=null){var u=p.t/p.vida,e2=u*u,sn=Math.sin(Math.PI*u);p.x=p.x0+(p.tx-p.x0)*e2+p.ox*sn;p.y=p.y0+(p.ty-p.y0)*e2+p.oy*sn}   // moeda voando até o total
    else{p.vy+=p.g*dt;p.x+=p.vx*dt;p.y+=p.vy*dt}
    g.fillStyle=p.cor;g.fillRect(Math.round(p.x/4)*4,Math.round(p.y/4)*4,p.s,p.s);   // preso numa grade de 4 px, para combinar com a pixel art
    vivos.push(p);
  }
  FX.p=vivos;FX.raf=vivos.length?requestAnimationFrame(fxPasso):0;
}
// n quadradinhos saindo de (x,y). o: v = velocidade, g = gravidade, vida = segundos, cone/abre = direção e abertura, lx = espalha na largura
function particulas(x,y,n,cores,o){
  if(!fxOk())return;o=o||{};
  var c=$("fx"),i,a,v;
  if(c.width!==innerWidth||c.height!==innerHeight){c.width=innerWidth;c.height=innerHeight}
  for(i=0;i<n;i++){
    a=o.cone!=null?o.cone+(Math.random()-.5)*(o.abre||1):Math.random()*Math.PI*2;v=(o.v||240)*(.4+Math.random()*.8);
    FX.p.push({x:x+(o.lx?(Math.random()-.5)*o.lx:0),y:y,vx:Math.cos(a)*v,vy:Math.sin(a)*v,g:o.g==null?700:o.g,t:0,vida:(o.vida||.7)*(.6+Math.random()*.6),s:Math.random()<.3?8:4,cor:cores[Math.floor(Math.random()*cores.length)]});
  }
  if(FX.p.length>600)FX.p.splice(0,FX.p.length-600);
  if(!FX.raf){FX.ult=performance.now();FX.raf=requestAnimationFrame(fxPasso)}
}
// moedas saem da casa anotada e voam até o total, que dá um pulo quando elas chegam
function moedas(o,n){
  if(!fxOk()||!o)return;
  var al=$(R?"fase-b":"tot-b"),c=$("fx"),a,i;if(!al)return;a=centro(al);
  if(c.width!==innerWidth||c.height!==innerHeight){c.width=innerWidth;c.height=innerHeight}
  for(i=0;i<n;i++)FX.p.push({x:o.x,y:o.y,x0:o.x+(Math.random()-.5)*30,y0:o.y+(Math.random()-.5)*20,tx:a.x,ty:a.y,ox:(Math.random()-.5)*130,oy:(Math.random()-.5)*60,t:-i*.03,vida:.45+Math.random()*.2,s:Math.random()<.4?8:4,cor:OURO[Math.floor(Math.random()*OURO.length)]});
  if(!FX.raf){FX.ult=performance.now();FX.raf=requestAnimationFrame(fxPasso)}
  setTimeout(function(){var e=$(R?"fase-b":"tot-b");if(e&&e.parentNode){e=e.parentNode;e.classList.remove("bate");void e.offsetWidth;e.classList.add("bate")}},540);
}
function soco(){if(!fxOk())return;var c=document.querySelector(".cartela");c.classList.remove("soco");void c.offsetWidth;c.classList.add("soco")}
function chuva(cores,n){particulas(innerWidth/2,-8,n||90,cores,{cone:Math.PI/2,abre:1.2,v:280,g:500,vida:1.8,lx:innerWidth})}
function centro(el){var r=el.getBoundingClientRect();return {x:r.left+r.width/2,y:r.top+r.height/2}}
function tremer(n,el){   // 1 = toque leve, 2 = médio, 3 = forte; el = o que treme (padrão: a tela do jogo)
  if(!fxOk())return;
  var p=el||document.querySelector(".pagina");p.classList.remove("tr1","tr2","tr3");void p.offsetWidth;p.classList.add("tr"+n);
}
function clarao(cor){if(!fxOk())return;var f=$("flash");f.style.background=cor;f.classList.remove("on");void f.offsetWidth;f.classList.add("on")}
function pop(x,y,txt,cls){   // número ou palavra que salta e sobe. cls: g = grande, r = vermelho, f = fogo
  if(!fxOk())return;
  var e=document.createElement("div");e.className="pop"+(cls?" "+cls:"");e.setAttribute("aria-hidden","true");e.textContent=txt;
  e.style.left=Math.max(50,Math.min(innerWidth-50,x))+"px";e.style.top=Math.max(40,y)+"px";
  document.body.appendChild(e);setTimeout(function(){e.remove()},1000);
}
function faixa(txt,sub,cls){   // faixa que atravessa a tela. cls: o = ouro, m = maldição
  if(!fxOk())return;
  var v=document.querySelectorAll(".faixa"),i,e,s;for(i=0;i<v.length;i++)v[i].remove();
  e=document.createElement("div");e.className="faixa"+(cls?" "+cls:"");e.setAttribute("aria-hidden","true");e.textContent=txt;
  if(sub){s=document.createElement("small");s.textContent=sub;e.appendChild(s)}
  document.body.appendChild(e);setTimeout(function(){e.remove()},1200);
}
function fogoLiga(on){   // embalo aceso: brasas subindo do pé da mesa
  if(on&&fxOk()){
    if(!FX.fogo)FX.fogo=setInterval(function(){
      if(document.querySelector(".inicio:not([hidden])"))return;
      var r=$("mesa").getBoundingClientRect();particulas(r.left+Math.random()*r.width,r.bottom,2,FOGO,{cone:-Math.PI/2,abre:.5,v:130,g:-60,vida:.9});
    },110);
  }else if(FX.fogo){clearInterval(FX.fogo);FX.fogo=0}
}
// o total conta até o valor novo em vez de trocar de uma vez (e a barra da meta enche junto)
var vis={v:0,alvo:0,t:0,chave:""};
function pintaTotal(){
  var v=Math.round(vis.v),e=$("tot-b");
  if(e){e.textContent=v;e.className=vis.t?"sobe":""}
  if(!R)return;
  e=$("fase-b");if(e)e.textContent=v+"/"+R.alvo;
  e=$("fase-bar");if(e){e.style.width=Math.max(0,Math.min(100,100*v/R.alvo))+"%";e.className=v>=R.alvo?"ok":v>=.8*R.alvo?"perto":""}
}
function passoTotal(){
  var d=vis.alvo-vis.v,a;vis.t=0;
  if(d>0){
    vis.v=Math.min(vis.alvo,vis.v+Math.max(1,Math.ceil(d/6)));
    a=audio();if(a)nota(a,a.currentTime+.005,600+Math.min(900,vis.v*6),.03,.03);
  }
  if(vis.v<vis.alvo)vis.t=setTimeout(passoTotal,45);
  pintaTotal();
}
function sincTotal(){
  var alvo=R?pontosFase():total(S.scores[vendo]),chave=(R?"r"+R.fase:"c")+vendo;
  if(chave!==vis.chave||alvo<vis.v||!fxOk()){vis.chave=chave;vis.v=alvo}
  vis.alvo=alvo;
  if(vis.v<alvo&&!vis.t)vis.t=setTimeout(passoTotal,45);
  pintaTotal();
}
// o que tocar quando uma casa é anotada (o = centro da casa na tela, medido antes de a cartela ser redesenhada)
function efeitoAnotar(cat,p,boca,o,emb,antes){
  if(!o)return;
  var forte=p>=50?3:p>=20?2:1;
  if(p===0){
    pop(o.x,o.y,"X","r");clarao("#7a1418");tremer(1);
    if(R&&R.mald==="pedagio")setTimeout(function(){pop(o.x,o.y-30,"-10 pedágio","f")},220);
  }else{
    pop(o.x,o.y,"+"+p,p>=30?"g":"");
    particulas(o.x,o.y,forte===3?70:forte===2?30:12,OURO,{v:forte===3?420:260});
    tremer(forte);moedas(o,Math.min(16,4+Math.floor(p/4)));if(forte>=2)soco();
    if(cat.id==="general")festa();
    else if(!cat.n)faixa(cat.nome.toUpperCase()+"!",boca?"de boca":"");
    else if(R&&S.emb===3)faixa("EMBALO!","+"+EMB_PTS+" por anotação");
    if(forte===3){clarao("#e3b341");chuva(OURO,80)}
    if(emb)setTimeout(function(){pop(o.x,o.y-30,"+"+emb+" embalo","f")},220);
  }
  if(R&&antes<R.alvo&&pontosFase()>=R.alvo)setTimeout(metaBatida,forte>1?750:300);
}
function festa(){var f=$("festa");f.hidden=true;void f.offsetWidth;f.hidden=false;setTimeout(function(){f.hidden=true},1900)}   // "GENERAL!" em neon
function metaBatida(){if(!R)return;somGeneral();faixa("META BATIDA!",S.fim?"":"pode avançar","o");clarao("#e3b341");chuva(OURO,110);tremer(2)}
// destaque quando a rolagem já mostra uma jogada forte na mesa
function efeitoRolagem(){
  if(!fxOk())return;
  var c=[0,0,0,0,0,0,0],i,mx,o=centro($("dados")),b=S.boca?" DE BOCA!":"!";
  for(i=0;i<5;i++)c[S.dados[i]]++;mx=Math.max.apply(null,c);
  function vale(id){return pontos(CATS.filter(function(x){return x.id===id})[0],S.dados,S.boca)>0}
  if(mx>=5){clarao("#e3b341");tremer(3);particulas(o.x,o.y,80,OURO,{v:420});pop(o.x,o.y-12,"GENERAL"+b,"g")}
  else if(mx===4){tremer(2);particulas(o.x,o.y,24,OURO);pop(o.x,o.y-12,"QUADRADA"+b)}
  else if(vale("seq"))pop(o.x,o.y-12,"SEGUIDA"+b);
  else if(vale("full"))pop(o.x,o.y-12,"FULL"+b);
}

/* ---------- faixa animada (KAT4 House) ---------- */
// A faixa do topo é uma foto só (841x250). Ela é copiada para um canvas e, de vez em quando, um evento curto é pintado por cima,
// em coordenadas da foto: o gato pisca, o gato mexe a cabeça, o neon do gato falha, um mosquito ronda a lâmpada.
// FA_EV: dur = duração em ms; cada = intervalo sorteado entre as aparições, em segundos [mín, máx]. Só um evento por vez.
// Desliga junto com os efeitos (menu "Efeitos" ou "reduzir movimento").
var OLHOS=[[141,78,86,142,78,86,143,77,87,144,76,87,145,76,87,146,76,87,147,76,87,148,76,87,149,76,87,149,104,105,150,76,87,150,103,107,151,76,87,151,103,107,152,76,87,152,103,108,153,76,87,153,103,108,154,77,87,154,103,110,155,78,87,155,103,110,156,77,87,156,103,110,157,78,89,157,101,110,158,79,89,158,101,110,159,79,89,159,101,110,160,81,92,160,98,110,161,81,92,161,97,108,162,82,108,163,84,106,164,84,105,165,87,103,166,91,99,167,91,99],[134,186,192,135,186,193,136,185,193,137,182,194,138,182,195,139,182,194,140,182,194,141,182,195,142,182,195,143,182,195,144,183,195,145,164,166,145,183,194,146,164,166,146,183,194,147,162,166,147,183,193,148,162,166,148,183,193,149,161,166,149,183,193,150,160,166,150,182,192,151,160,166,151,181,192,152,159,167,152,181,192,153,158,167,153,181,191,154,158,168,154,180,190,155,159,170,155,179,190,156,159,171,156,178,189,157,159,188,158,160,187,159,162,186,160,162,184,161,166,182,162,167,179]];   // parte clara de cada olho, em faixas [y, x inicial, x final, ...]
var FA={img:null,ev:null,t0:0,raf:0,timer:0,prox:{},n:0};
function tampaOlhos(g,f,dy){   // f = quanto a pálpebra desceu (0 a 1)
  var e,i,o,ya,yb,lim;g.fillStyle="#160a10";
  for(e=0;e<OLHOS.length;e++){
    o=OLHOS[e];ya=o[0];yb=o[o.length-3];lim=ya+f*(yb-ya+1);
    for(i=0;i<o.length;i+=3)if(o[i]<lim)g.fillRect(o[i+1],o[i]+(dy||0),o[i+2]-o[i+1]+1,1);
  }
}
var FA_EV={
  piscar:{dur:320,cada:[7,16],pinta:function(g,t){tampaOlhos(g,t<.35?t/.35:t<.6?1:(1-t)/.4)}},
  mexer:{dur:1900,cada:[25,50],pinta:function(g,t){   // a cabeça desce uns pixels e volta, piscando no meio
    var dy=Math.round(3*Math.sin(Math.PI*t));
    if(dy)g.drawImage(FA.img,22,8,232,210,22,8+dy,232,210);
    if(t>.42&&t<.58)tampaOlhos(g,1,dy);
  }},
  neon:{dur:1400,cada:[30,70],pinta:function(g,t){     // o gato de neon apaga e acende aos trancos
    var d=t<.07?1:t<.15?0:t<.3?1:t<.38?0:t<.43?1:t<.62?0:t<.9?.55:0;if(!d)return;
    var gr=g.createRadialGradient(752,186,0,752,186,100);
    gr.addColorStop(0,"rgba(8,2,5,"+.9*d+")");gr.addColorStop(.72,"rgba(8,2,5,"+.86*d+")");gr.addColorStop(1,"rgba(8,2,5,0)");
    g.fillStyle=gr;g.fillRect(652,86,189,164);
  }},
  mosquito:{dur:5200,cada:[90,200],pinta:function(g,t){   // chega de longe, dá umas voltas na lâmpada e vai embora
    var r=40+140*Math.pow(1-Math.sin(Math.PI*t),2),a=-.6+t*Math.PI*4.4;
    var x=Math.round(700+r*1.3*Math.cos(a)),y=Math.round(80+r*.5*Math.sin(a)+4*Math.sin(t*90));
    g.fillStyle="#12060a";g.fillRect(x,y,5,5);
    if((FA.n&1)===0){g.fillStyle="rgba(255,225,205,.8)";g.fillRect(x-4,y-3,4,3);g.fillRect(x+5,y-3,4,3)}
  }}
};
function faixaPinta(t){
  var cs=document.querySelectorAll("canvas.banner"),i,g;FA.n++;
  for(i=0;i<cs.length;i++){g=cs[i].getContext("2d");g.drawImage(FA.img,0,0);if(FA.ev)FA.ev.pinta(g,t)}
}
function faixaPasso(now){
  var t=(now-FA.t0)/FA.ev.dur;
  if(t>=1){FA.ev=null;FA.raf=0;faixaPinta(0);faixaAgenda();return}
  faixaPinta(t);FA.raf=requestAnimationFrame(faixaPasso);
}
function faixaProx(k){var c=FA_EV[k].cada;FA.prox[k]=performance.now()+1000*(c[0]+Math.random()*(c[1]-c[0]))}
function faixaAgenda(){
  var k,m=null;for(k in FA_EV)if(!m||FA.prox[k]<FA.prox[m])m=k;
  clearTimeout(FA.timer);
  FA.timer=setTimeout(function(){
    faixaProx(m);
    if(!fxOk()||document.hidden){faixaAgenda();return}
    FA.ev=FA_EV[m];FA.t0=performance.now();FA.raf=requestAnimationFrame(faixaPasso);
  },Math.max(50,FA.prox[m]-performance.now()));
}
function faixaInicia(){
  var im=$("banner-src");if(!im)return;
  function pronto(){
    var cs=document.querySelectorAll("canvas.banner"),i,k;FA.img=im;
    for(i=0;i<cs.length;i++){cs[i].width=im.naturalWidth;cs[i].height=im.naturalHeight}
    faixaPinta(0);for(k in FA_EV)faixaProx(k);faixaAgenda();
  }
  if(im.complete&&im.naturalWidth)pronto();else im.addEventListener("load",pronto);
}

/* ---------- regras ---------- */
function esc(t){return String(t).replace(/[&<>"']/g,function(c){return "&#"+c.charCodeAt(0)+";"})}
function novoEstado(n,nomes){
  var scores=[],db=[];for(var i=0;i<n;i++){scores.push({});db.push({})}
  return {jogadores:n,nomes:nomes||[],scores:scores,db:db,boca:false,vez:0,dados:[1,2,3,4,5],guardado:[false,false,false,false,false],jogadas:0,fim:false,extra:0,carta:null,rod:0,extraPts:0};
}
function valido(d){
  return d&&Array.isArray(d.scores)&&d.scores.length===d.jogadores&&Array.isArray(d.dados)&&d.dados.length===5&&Array.isArray(d.guardado);
}
function seqOk(c,m){
  var mx=Math.max.apply(null,c);
  return (mx===1&&(c[1]===0||c[6]===0))||!!(m&&m.seqc&&((c[1]&&c[2]&&c[3]&&c[4])||(c[2]&&c[3]&&c[4]&&c[5])||(c[3]&&c[4]&&c[5]&&c[6])));
}
function temSeq(c,d,m){
  if(seqOk(c,m))return true;
  if(!m||m.azul==null)return false;
  for(var f=1;f<=6;f++){var c2=c.slice();c2[d[m.azul]]--;c2[f]++;if(seqOk(c2,m))return true}   // dado azul: serve de coringa na Seguida
  return false;
}
// COMBO DE CORES: dois ou mais dados coloridos mostrando a mesma face, numa anotação que pontua, rendem +5 por dado
function comboCores(d){
  if(!M||M.cores.length<2)return 0;
  var n={},best=0;M.cores.forEach(function(i){n[d[i]]=(n[d[i]]||0)+1;if(n[d[i]]>best)best=n[d[i]]});
  return best>=2?5*best:0;
}
// dado vermelho: quando cai 1, vale 1 ou 6, o que render mais naquela casa
function pontos(cat,d,boca){
  var v=pontosBase(cat,d,boca),d2;
  if(M&&M.verm!=null&&d[M.verm]===1){d2=d.slice();d2[M.verm]=6;v=Math.max(v,pontosBase(cat,d2,boca))}
  return v;
}
function pontosBase(cat,d,boca){
  var c=[0,0,0,0,0,0,0],i,m=M,v=0;
  for(i=0;i<5;i++)c[d[i]]++;
  var max=Math.max.apply(null,c),b5=boca?5:0,cc=c,mc=max;
  if(m&&m.gem.length){                          // dado gêmeo: se cai a face dele, ganha uma cópia (casas de número, Quadrada e General)
    cc=c.slice();m.gem.forEach(function(g){if(d[g.i]===g.f)cc[g.f]++});
    mc=Math.max.apply(null,cc);
  }
  if(cat.n)v=cat.n*cc[cat.n]*(m&&cat.n===1?m.as:1);
  else switch(cat.id){
    case "quadra":v=mc>=4?30+b5:0;break;
    case "full":v=(c.indexOf(3)>0&&c.indexOf(2)>0)?(m?m.full:10)+b5:0;break;
    case "seq":v=temSeq(c,d,m)?20+b5:0;break;
    case "general":v=mc>=5?(boca?(m?m.genB:100):(m?m.gen:50)):0;break;
  }
  if(m&&m.dobra[cat.id])v*=2;
  if(boca&&m&&m.bocaPct)v=Math.round(v*(1+m.bocaPct));
  return v;
}
function total(sc){var t=0;CATS.forEach(function(c){if(sc[c.id]!=null)t+=sc[c.id]});return t}
function completo(sc){return CATS.every(function(c){return sc[c.id]!=null})}
function nomeJog(i){return (S.nomes&&S.nomes[i])||(S.jogadores===1?"Você":"Jogador "+(i+1))}
function rodada(){
  var feitas=0;CATS.forEach(function(c){if(S.scores[S.vez][c.id]!=null)feitas++});
  return Math.min(feitas+1,CATS.length);
}
function lerRecorde(){try{return parseInt(localStorage.getItem("general5-recorde-v4"),10)||0}catch(e){return 0}}
function gravarRecorde(v){try{localStorage.setItem("general5-recorde-v4",String(v))}catch(e){}}

/* ---------- desenho ---------- */
function setFace(el,v){
  if(el._v===v)return;el._v=v;
  var ii=el.children,on=PINGOS[v];
  for(var p=0;p<9;p++)ii[p].className=on.indexOf(p)>=0?"on":"";
}
function htmlDado(i,v,g,oculto){
  var cl="dado"+(g?" guardado":"");
  if(M&&M.gem)M.gem.forEach(function(x){if(x.i===i){cl+=" m-gem";if(!oculto&&S.jogadas>0&&v===x.f)cl+=" dup"}});
  if(M){if(M.verm===i){cl+=" m-verm";if(!oculto&&S.jogadas>0&&v===1)cl+=" vale6"}if(M.azul===i)cl+=" m-azul"}
  if(S.carta)cl+=" carta-"+S.carta;
  if(!oculto&&S.jogadas>0&&v===6&&tem666(S.dados))cl+=" v666";
  var h='<button type="button" class="'+cl+'" data-i="'+i+'" aria-pressed="'+g+'" aria-label="Dado '+(i+1)+', valor '+v+(g?", guardado":"")+'"'+(oculto?' style="visibility:hidden"':'')+'>';
  for(var p=0;p<9;p++)h+='<i'+(PINGOS[v].indexOf(p)>=0?' class="on"':'')+'></i>';
  return h+'</button>';
}
// no início da rodada (S.jogadas===0) o campo fica vazio; os espaços continuam lá para a tela não pular
function desenhaDados(){
  if(cenaAtiva)return;                           // durante a animação quem mexe nos dados é a animação
  var h="",e="",cheio=S.jogadas>0;
  for(var i=0;i<5;i++){
    h+=cheio?htmlDado(i,S.dados[i],S.guardado[i],false):'<div class="dado vazio" aria-hidden="true"></div>';
    e+='<span>'+(cheio&&S.guardado[i]?"fica":"")+'</span>';
  }
  $("dados").innerHTML=h;$("etiquetas").innerHTML=e;
}
function desenhaMesa(){
  desenhaDados();
  var resta=maxJog()-S.jogadas,b=$("btn-rolar"),p="",av=$("btn-avancar");
  if(R){                                        // survival: uma placa com fase, meta e pontos
    var pf=pontosFase();
    p+='<div class="placa fase px'+(pf>=R.alvo?' vez':'')+'" aria-label="Pontos '+pf+', meta '+R.alvo+'"><span>'+(R.chefe?"Chefe ":"Fase ")+R.fase+'/'+FASES+'</span><b id="fase-b">'+pf+'/'+R.alvo+'</b><i class="barra"><i id="fase-bar"></i></i></div>';
    p+='<div class="placa rodada px"><span>Rodada</span><b>'+Math.min((S.rod||0)+1,R.k)+'/'+R.k+'</b></div>';
    if(R.mald&&MALD[R.mald])p+='<button type="button" class="placa mald px" id="btn-mald" aria-label="Maldição: '+MALD[R.mald].nome+'"><span>Maldição</span><b>'+MALD[R.mald].curto+'</b></button>';
    if((S.emb||0)>=2)p+='<div class="placa emb px'+(S.emb>=3?' fogo':'')+'"><span>Embalo</span><b>×'+S.emb+'</b></div>';
  }else{
    for(var i=0;i<S.jogadores;i++)p+='<button type="button" data-j="'+i+'" class="placa px'+(i===S.vez&&!S.fim?' vez':'')+(S.jogadores>1&&i===vendo?' vendo':'')+'" aria-label="Ver cartela de '+esc(nomeJog(i))+'"><span>'+esc(nomeJog(i))+'</span><b>'+total(S.scores[i])+'</b></button>';
    p+='<div class="placa rodada px"><span>Rodada</span><b>'+(S.fim?CATS.length:rodada())+'/'+CATS.length+'</b></div>';
  }
  $("placas").innerHTML=p;
  $("tent").textContent=S.fim?0:resta;
  av.hidden=!(R&&!S.fim&&!rolando&&pontosFase()>=R.alvo);   // meta batida: libera o AVANÇAR
  if(S.fim){
    if(R){
      b.textContent="FASE "+R.fase;b.disabled=true;
      $("dica-t").textContent=(pontosFase()>=R.alvo?"Meta batida! ":"Fim da fase: ")+pontosFase()+" de "+R.alvo+" pontos.";
      return;
    }
    b.textContent="DE NOVO";b.disabled=false;
    $("dica-t").textContent=textoFim();
    return;
  }
  b.disabled=rolando||resta===0;
  b.textContent=S.jogadas===0?"JOGAR":"ROLAR";
  var quem=S.jogadores===1?"":nomeJog(S.vez)+": ";
  $("dica-t").textContent=modoItem>=0?"Ajuste: toque no dado que quer mudar (toque no item de novo para cancelar).":S.carta&&S.jogadas===0?"Carta ativa: os dados desta rodada saem viciados.":quem+(S.jogadas===0?"Lance os dados. São "+maxJog()+" tentativas por rodada."
    :resta>0?"Toque nos dados para manter, ou anote na cartela."
    :"Sem tentativas. Anote ou risque uma casa.");
}

function desenhaTabela(){
  if(vendo>=S.jogadores)vendo=0;
  var sc=S.scores[vendo],joga=vendo===S.vez&&!S.fim&&S.jogadas>0&&!rolando,h="";
  var neb=!!R&&R.mald==="neblina",tranca=R&&R.mald==="casa"?R.maldCasa:null,nv=ultCasa;ultCasa=null;
  if(S.jogadores>1)h+='<div class="cab">Cartela: '+esc(nomeJog(vendo))+(vendo!==S.vez&&!S.fim?" · só olhando":"")+'</div>';
  h+='<div class="bozo">';
  ORDEM.forEach(function(id,k){
    var c=CATS.filter(function(x){return x.id===id})[0],v=sc[id];
    var cls="casa"+(k<6?" linha":"")+(k<9&&k%3===1?" meio":"")+(k===7?" fundo":"")+(k===9?" general":"");
    var miolo='<strong>'+nomeCasa(c)+'</strong>';
    var tag='<small>de boca</small>';
    if(tranca===id&&v==null){h+='<div class="'+cls+' tranc" aria-label="'+c.nome+', trancada">'+miolo+'<b>TRANCA</b></div>';return}
    if(v===0)h+='<div class="'+cls+' riscada" aria-label="'+c.nome+', riscada">'+miolo+'<b>X</b></div>';
    else if(v!=null)h+='<div class="'+cls+' feita'+(id===nv?' nova':'')+'">'+miolo+'<b>'+v+'</b>'+(S.db[vendo][id]?tag:'')+'</div>';
    else if(joga&&neb)h+='<button type="button" class="'+cls+' pode" data-cat="'+id+'" aria-label="Anotar ou riscar '+c.nome+' (neblina)">'+miolo+'<b>?</b></button>';
    else if(joga){
      var p=pontos(c,S.dados,S.boca);
      h+='<button type="button" class="'+cls+' pode'+(p>0?' bom':'')+'" data-cat="'+id+'" aria-label="'+(p>0?'Anotar '+p+' em ':'Riscar ')+c.nome+'">'+miolo+(p>0?'<b>'+p+'</b>'+(S.boca&&!c.n?tag:''):'<b class="x">riscar</b>')+'</button>';
    }
    else h+='<div class="'+cls+'">'+miolo+'<b>&nbsp;</b></div>';
  });
  h+='</div><div class="total"><span>Total</span><b id="tot-b">'+(R&&vendo===0?pontosFase():total(sc))+'</b></div>';
  $("tabela").innerHTML=h;
  sincTotal();
}
function textoFim(){
  var tot=S.scores.map(total),max=Math.max.apply(null,tot),venc=[];
  tot.forEach(function(t,i){if(t===max)venc.push(nomeJog(i))});
  if(S.jogadores===1)return "Fim de jogo: "+(S.nomes[0]?S.nomes[0]:"você")+" fez "+max+" pontos."+(max>=lerRecorde()&&max>0?" É o seu recorde.":" Seu recorde é "+lerRecorde()+".");
  if(venc.length>1)return "Fim de jogo: empate com "+max+" pontos entre "+venc.join(" e ")+".";
  return "Fim de jogo: "+venc[0]+" venceu com "+max+" pontos.";
}
function desenha(){
  document.body.classList.toggle("surv",!!R);cenaNoite();
  document.body.classList.toggle("mald",!!(R&&R.mald));
  document.querySelector(".cartela").classList.toggle("neb",!!(R&&R.mald==="neblina"&&!S.fim));
  desenhaMesa();desenhaTabela();desenhaBonus();
  fogoLiga(!!R&&!S.fim&&(S.emb||0)>=3);
}

/* ---------- modo survival ---------- */
// Uma run são FASES fases. Cada fase é uma cartela com RODADAS[n] rodadas e uma meta mínima: bateu, pode avançar na hora (ou seguir
// jogando para sobrar pontos) e escolhe 1 de 3 bônus sorteados numa caça-níquel; errou, a run acaba.
// Os números abaixo (rodadas, metas, taxa, raridades) foram calibrados por simulação com o cálculo exato das regras do jogo.
var FASES=10,TAXA=0.7,F1=0.5,F10=1.0,MARGEM_TURBO=0.6,MAX_ITENS=3;
var RODADAS=[3,4,4,5,6,7,8,9,10,10];          // rodadas de cada fase: começa curto e cresce com a dificuldade
var CHEFES={5:1,10:1};
// Modo Noitada: fases de duelo, com a bomba do X1, no lugar da meta. rod = rodadas; l0 = limite inicial da bomba (cai até 25);
// pensa = quanto o adversário guarda casas boas para depois (0 = só pensa na rodada); forca = bônus nos pontos dele.
// Nomes genéricos e números provisórios (a simulação de balanceamento ainda vai ajustar). O visual de cada um: rivalPinta(), no bloco do X1.
var DUELOS={4:{look:0,nome:"Rival 1",rod:6,l0:60,pensa:0,forca:0},
            5:{look:1,nome:"Chefe 1",rod:6,l0:60,pensa:1,forca:.1},
            8:{look:2,nome:"Rival 2",rod:8,l0:60,pensa:1,forca:.2},
            9:{look:3,nome:"Rival 3",rod:8,l0:60,pensa:.5,forca:.3},
            10:{look:4,nome:"Chefe final",rod:10,l0:50,pensa:1,forca:.45}};
function limitesDuelo(D){var out=[],i;for(i=0;i<D.rod;i++)out.push(Math.round((D.l0-(D.l0-25)*i/(D.rod-1))/5)*5);return out}                          // chefe: 1 lance a menos; a meta cai na proporção do valor esperado desse lance
var SLOT_PESOS={n:{c:.50,i:.30,r:.15,l:.05},t:{c:.25,i:.35,r:.28,l:.12}};   // raridade de cada rolo: normal / turbinada (folga >= MARGEM_TURBO)
var RAR_COR={c:"#cfc8b2",i:"#5fb36a",r:"#4aa3e0",l:"#e3b341"},RAR_NOME={c:"Comum",i:"Incomum",r:"Rara",l:"Lendária"},RAR_ORDEM=["c","i","r","l"],PROX={c:"i",i:"r",r:"l",l:"l"};
var E3=[18.5,35.7,51.5,66,79,90.5,100.7,109.4,116.6,121.7];
var EL={2:[14.3,27.5,39.7,50.7,60.5,69.1,76.5,82.8,87.8,91.4],3:E3,4:[22.5,43.3,62.3,79.5,95,108.9,121.2,132,141,147.7]};   // pontos esperados (jogador perfeito) em k rodadas, por número de lances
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
  {id:"nb1",t:"rel",r:"c",nome:"Na boquinha I",desc:"Pontuações de boca valem +25%.",nb:.25},
  {id:"gor5",t:"rel",r:"c",nome:"Gorjeta 5%",desc:"+5% nos pontos da fase.",gor:.05},
  {id:"rolext",t:"rel",r:"c",nome:"Rolamento extra",desc:"Uma vez por fase, ganha +1 lance numa rodada (botão +1/F).",rolext:1},
  {id:"gen75",t:"rel",r:"i",nome:"General 75",desc:"O General vale 75, e 150 de boca.",gen75:1},
  {id:"x2_u3",t:"rel",r:"i",nome:"Terno ×2",desc:"O Terno vale o dobro.",x2:"u3"},
  {id:"gem6",t:"rel",r:"i",nome:"Dado gêmeo 6",desc:"Um dado verde: se cair 6, ganha uma cópia (conta a mais nas casas de número, na Quadrada e no General).",gem:6},
  {id:"gem4",t:"rel",r:"i",nome:"Dado gêmeo 4",desc:"Um dado verde: se cair 4, ganha uma cópia (conta a mais nas casas de número, na Quadrada e no General).",gem:4},
  {id:"verm",t:"rel",r:"i",nome:"Dado vermelho",desc:"Um dado vermelho: se cair 1, vale 1 ou 6, o que render mais.",verm:1},
  {id:"azul",t:"rel",r:"r",nome:"Dado azul",desc:"Um dado azul: na Seguida ele vale como a face que faltar.",azul:1},
  {id:"x2_full",t:"rel",r:"i",nome:"Full ×2",desc:"O Full vale o dobro.",x2:"full"},
  {id:"seqc",t:"rel",r:"i",nome:"Seguida curta",desc:"Quatro dados em sequência já valem a Seguida.",seqc:1},
  {id:"x2_u4",t:"rel",r:"i",nome:"Quadra ×2",desc:"A Quadra vale o dobro.",x2:"u4"},
  {id:"consol",t:"rel",r:"i",nome:"Consolação",desc:"Cada casa riscada (0 pontos) dá +5 pontos na fase.",consol:1},
  {id:"gor10",t:"rel",r:"i",nome:"Gorjeta 10%",desc:"+10% nos pontos da fase.",gor:.10},
  {id:"nb2",t:"rel",r:"i",nome:"Na boquinha II",desc:"Pontuações de boca valem +40%.",nb:.40},
  {id:"full25",t:"rel",r:"r",nome:"Full 25",desc:"O Full vale 25 (+5 de boca).",full25:1},
  {id:"x2_u5",t:"rel",r:"r",nome:"Quina ×2",desc:"A Quina vale o dobro.",x2:"u5"},
  {id:"x2_general",t:"rel",r:"r",nome:"General ×2",desc:"O General vale o dobro.",x2:"general"},
  {id:"x2_seq",t:"rel",r:"r",nome:"Seguida ×2",desc:"A Seguida vale o dobro.",x2:"seq"},
  {id:"x2_u6",t:"rel",r:"r",nome:"Sena ×2",desc:"A Sena vale o dobro.",x2:"u6"},
  {id:"gor15",t:"rel",r:"r",nome:"Gorjeta 15%",desc:"+15% nos pontos da fase.",gor:.15},
  {id:"lance",t:"rel",r:"l",nome:"Quarto lance",desc:"Um lance a mais por rodada: 4 em vez de 3.",lance:1},
  {id:"x2_quadra",t:"rel",r:"l",nome:"Quadrada ×2",desc:"A Quadrada vale o dobro.",x2:"quadra"},
  {id:"nb3",t:"rel",r:"l",nome:"Na boquinha III",desc:"Pontuações de boca valem +60%.",nb:.60},
  {id:"i_extra",t:"item",r:"c",nome:"Lance extra",curto:"+1",desc:"Uso único: ganha mais 1 lance na rodada atual."},
  {id:"i_par",t:"item",r:"i",nome:"Dados pares",curto:"Par",desc:"Carta de uso único: use antes de rolar. Nesta rodada, 9 em cada 10 dados saem pares (2, 4 ou 6).",carta:"par"},
  {id:"i_alto",t:"item",r:"i",nome:"Dados altos",curto:"Alto",desc:"Carta de uso único: use antes de rolar. Nesta rodada, 9 em cada 10 dados saem altos (4, 5 ou 6).",carta:"alto"},
  {id:"i_vira",t:"item",r:"r",nome:"Virar dado",curto:"Vira",desc:"Uso único: vira um dado para a face oposta (7 menos o valor)."},
  {id:"i_aj1",t:"item",r:"l",nome:"Ajuste ±1",curto:"±1",desc:"Uso único: soma ou tira 1 do valor de um dado (um 3 vira 2 ou 4). Não é virar o dado."},
  {id:"i_ajx",t:"item",r:"l",nome:"Ajuste livre",curto:"Livre",desc:"Uso único: muda um dado para qualquer face."},
  {id:"i_clone",t:"item",r:"l",nome:"Clone",curto:"Clone",desc:"Uso único: um dado vira cópia da face de outro dado."},
  {id:"i_ouro",t:"item",r:"l",nome:"Dados de ouro",curto:"Ouro",desc:"Carta de uso único: use antes de rolar. Nesta rodada os dados só saem 5 ou 6.",carta:"ouro"},
  {id:"pt10",t:"pts",r:"c",v:10,nome:"+10 pontos",desc:"Soma 10 pontos na próxima fase."},
  {id:"pt20",t:"pts",r:"i",v:20,nome:"+20 pontos",desc:"Soma 20 pontos na próxima fase."},
  {id:"pt35",t:"pts",r:"r",v:35,nome:"+35 pontos",desc:"Soma 35 pontos na próxima fase."}
];
var R=null,M=null,modoItem=-1,painelCb=[];   // R: a run (null = modo clássico) · M: efeitos das relíquias · modoItem: item esperando o dado a ser mudado
// MALDIÇÕES: da fase 3 em diante, cada fase sorteia uma. custo = fração dos pontos que ela tira de um bom jogador, por nº de rodadas
// (k=1..10), estimada por simulação. A meta cai COMP x custo: a maldição ainda aperta, e vencer dá 1 opção a mais na caça-níquel.
var COMP=0.6,EMB_PTS=2,FASE_MALD=3;
var MALD={
  imposto:{nome:"Imposto",curto:"IMPOSTO",desc:"Os pontos da fase valem 15% a menos.",custo:.15},
  mao3:{nome:"Mão curta",curto:"MÃO CURTA",desc:'Só dá para marcar "fica" em 3 dados por vez.',custo:[.03,.03,.03,.03,.03,.04,.05,.06,.065,.07]},
  casa:{nome:"Casa trancada",curto:"TRANCA",desc:"Uma casa da cartela fica trancada nesta fase.",custo:[.075,.075,.075,.08,.085,.09,.095,.105,.11,.11]},
  pedagio:{nome:"Pedágio",curto:"PEDÁGIO",desc:"Cada casa riscada tira 10 pontos da fase.",custo:[0,0,0,0,0,.005,.015,.035,.07,.13]},
  seca:{nome:"Boca seca",curto:"BOCA SECA",desc:"Jogadas de boca não valem bônus nesta fase.",custo:.015},
  neblina:{nome:"Neblina",curto:"NEBLINA",desc:"A cartela não mostra quanto cada casa vale. Faça a conta antes de tocar.",custo:0}
};
var CASAS_TRANCA=["u6","u5","quadra","seq","full"];
function sorteiaMald(){
  if(R.fase<FASE_MALD)return null;
  var ids=Object.keys(MALD).filter(function(id){
    return id!==R.maldAnt&&!(id==="casa"&&R.k>9)&&!(id==="pedagio"&&R.k<7);   // tranca precisa sobrar casa; pedágio só pesa em fase longa
  });
  return ids[Math.floor(Math.random()*ids.length)];
}
function custoMald(){var c=R.mald&&MALD[R.mald]?MALD[R.mald].custo:0;return typeof c==="number"?c:c[R.k-1]}
function painelMald(){
  var m=MALD[R.mald];if(!m)return;
  var l=[m.desc];
  if(R.mald==="casa")l.push("Casa trancada: <b>"+CATS.filter(function(c){return c.id===R.maldCasa})[0].nome+"</b>.");
  l.push("Vencer a fase dá uma opção a mais na caça-níquel.");
  abrePainel("Maldição: "+m.nome,l,[{txt:"OK"}]);
}
function bonusPor(id){for(var i=0;i<BONUS.length;i++)if(BONUS[i].id===id)return BONUS[i];return null}
function mistura(a){for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1)),t=a[i];a[i]=a[j];a[j]=t}return a}
function recalcMods(){
  if(!R){M=null;return}
  var m={dobra:{},bocaPct:0,gor:0,genB:100,gen:50,full:10,as:1,seqc:false,lance:false,consol:false,rolext:false,gem:[],verm:null,azul:null,cores:[]},ng=0;   // cores: índices dos dados coloridos, na ordem em que as relíquias chegaram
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
  M=m;
}
function maxJog(){var n=MAX_JOGADAS;if(R){if(M&&M.lance)n++;if(R.chefe)n--}return n+((S&&S.extra)||0)}
function poder(){var t=0,k=R.k-1;R.relics.concat(R.itens).forEach(function(id){if(PRECO[id])t+=PRECO[id][k]});return t}
// ajuste fino da meta por fase, vindo do teste de balanceamento: o começo era fácil demais e o chefe final era mais fácil que a fase 9
var AJ_META=[1.2, 1.14, 1, 1, 1, 1, 1, 1, 1, 1.08];
function calcMeta(){
  var k=R.k-1,f=F1+(F10-F1)*(R.fase-1)/(FASES-1),m=f*E3[k]+TAXA*poder();
  if(R.chefe){var l=3+(M&&M.lance?1:0);m*=EL[l-1][k]/EL[l][k]}
  m*=1-COMP*custoMald();
  m*=AJ_META[R.fase-1]||1;
  return Math.max(5,Math.round(m/5)*5);
}
function pontosFase(){
  var t=total(S.scores[0])+(S.extraPts||0);
  var f=1+((M&&M.gor)||0);
  if(R&&R.mald==="imposto")f*=.85;               // maldição Imposto
  if(f!==1)t=Math.round(t*f);
  return t+(R?R.cred:0);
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
function novaRun(){
  R={v:2,fase:1,k:0,relics:[],itens:[],cred:0,credProx:0,alvo:0,chefe:false,rext:false,cedo:false,estado:"jogando",slot:null,hist:[],mald:null,maldAnt:null,maldCasa:null};
  recalcMods();comecaFase(true);
}
function comecaFase(mostra){
  R.chefe=!!CHEFES[R.fase];R.k=RODADAS[R.fase-1];R.duelo=DUELOS[R.fase]?{res:null}:null;
  R.maldAnt=R.mald||null;R.mald=R.duelo?null:sorteiaMald();R.maldCasa=R.mald==="casa"?CASAS_TRANCA[Math.floor(Math.random()*CASAS_TRANCA.length)]:null;
  R.alvo=calcMeta();R.cred=R.credProx;R.credProx=0;R.rext=false;R.cedo=false;R.estado=R.duelo?"duelo":"jogando";R.slot=null;
  S=novoEstado(1,[]);vendo=0;modoItem=-1;
  desenha();salvaRun();
  if(mostra)abrePainelFase();
}
function abrePainelFase(){
  if(R.duelo){abrePainelDuelo();return}
  var l=["Meta: <b>"+R.alvo+" pontos</b> em <b>"+R.k+" rodadas</b>."];
  if(R.chefe)l.push("<b>Chefe:</b> 1 lance a menos por rodada, com a meta reduzida na proporção.");
  if(R.cred>0)l.push("Você começa com <b>+"+R.cred+" pontos</b> da caça-níquel.");
  if(R.fase===1){
    l.push("Bateu a meta, o botão AVANÇAR libera: avance na hora ou siga jogando. Passar com folga turbina a caça-níquel. Errou a meta, a noitada acaba. São "+FASES+" fases: metas e duelos.");
    l.push("<b>Embalo:</b> da 3ª casa pontuada seguida em diante, cada anotação rende +"+EMB_PTS+" pontos. Riscar apaga o embalo.");
  }
  var m=R.mald&&MALD[R.mald];
  if(m){
    l.push('<b style="color:#a81c1f">Maldição: '+m.nome+'.</b> '+m.desc+(R.mald==="casa"?" Desta vez: <b>"+CATS.filter(function(c){return c.id===R.maldCasa})[0].nome+"</b>.":""));
    if(R.fase===FASE_MALD)l.push("Daqui em diante toda fase traz uma maldição. A meta já vem um pouco menor por causa dela, e vencer dá uma opção a mais na caça-níquel.");
  }
  abrePainel((R.chefe?"Chefe ":"Fase ")+R.fase+" / "+FASES,l,[{txt:"COMEÇAR",cb:function(){
    faixa(R.chefe?"CHEFE":"FASE "+R.fase,"meta "+R.alvo+" em "+R.k+" rodadas");tremer(1);
    if(m)setTimeout(function(){if(!R)return;faixa(m.nome.toUpperCase(),"maldição da fase","m");clarao("#4a0c0c");tremer(2);somDiabo()},1250);
  }}]);
}
var cenaN=false;
function cenaNoite(){   // anima a mesa vazia (X1UI.pintaVazia, no bloco do X1) enquanto a noitada está na tela
  var c=$("cena-n");c.hidden=!R;
  if(R&&!cenaN&&typeof X1UI!=="undefined"&&X1UI&&X1UI.pintaVazia){
    cenaN=true;
    (function quadro(now){if(!R||c.hidden){cenaN=false;return}X1UI.pintaVazia(c,now/1000);requestAnimationFrame(quadro)})(performance.now());
  }
}
function abrePainelDuelo(){
  var D=DUELOS[R.fase],L=limitesDuelo(D),l=[];
  l.push("Duelo contra <b>"+D.nome+"</b>: <b>"+D.rod+" rodadas</b>, cada um com a sua cartela.");
  l.push("Depois que os dois jogam a rodada, a bomba confere a diferença de pontos. Passou do limite, estoura em quem está atrás. O limite começa em <b>"+L[0]+"</b> e cai até <b>"+L[L.length-1]+"</b>.");
  if(D.forca)l.push(D.nome+" joga com <b>+"+Math.round(D.forca*100)+"%</b> nos pontos. As suas relíquias também valem no duelo.");
  else if(R.relics.length)l.push("As suas relíquias valem no duelo.");
  l.push("Se a bomba não estourar, vence quem estiver na frente no fim; empate não salva. Perder o duelo encerra a noitada.");
  abrePainel("Fase "+R.fase+" / "+FASES+(R.fase>=FASES?": chefe final":R.chefe?": chefe":": duelo"),l,[{txt:"COMEÇAR DUELO",cb:abrirDuelo}]);
}
function abrirDuelo(){
  var D=DUELOS[R.fase];
  X1UI.abrir({tag:"F"+R.fase,rodadas:D.rod,limites:limitesDuelo(D),look:D.look,nome:D.nome,pensa:D.pensa,forca:D.forca,
    pontosEu:function(id,d,boca){return pontos(CATS.filter(function(c){return c.id===id})[0],d,boca)},   // as relíquias valem no duelo
    aoFim:fimDuelo,aoSair:function(){abrirInicio(false)}});
}
function fimDuelo(res){
  if(!R)return;
  R.duelo={res:res};R.hist.push({f:R.fase,pts:res.eu,alvo:res.ele,duelo:1});salvaRun();
  if(!res.vence)encerraRun(false,res.eu);
  else if(R.fase>=FASES)encerraRun(true,res.eu);
  else abrirSlot(false);
}
function fimDeFase(){
  var pts=pontosFase();
  if(!R.hist.length||R.hist[R.hist.length-1].f!==R.fase)R.hist.push({f:R.fase,pts:pts,alvo:R.alvo});
  setTimeout(function(){
    if(!R)return;
    if(pts<R.alvo)encerraRun(false,pts);
    else if(R.fase>=FASES)encerraRun(true,pts);
    else abrirSlot(false);
  },600);
}
function melhor(){try{return parseInt(localStorage.getItem("general5-surv-melhor"),10)||0}catch(e){return 0}}
function encerraRun(venceu,pts){
  var feitas=venceu?FASES:R.fase-1;
  R.estado="fim";
  try{if(feitas>melhor())localStorage.setItem("general5-surv-melhor",String(feitas))}catch(e){}
  limpaRun();
  if(venceu){somFim();clarao("#e3b341");chuva(OURO,160);setTimeout(function(){chuva(OURO,120)},500)}
  else{somAnota(0);clarao("#4a0c0c");tremer(3)}
  fogoLiga(false);
  var du=R.duelo&&R.duelo.res,D=DUELOS[R.fase];
  abrePainel(venceu?"Noitada completa!":"Noitada encerrada",[
    venceu?"Você venceu as "+FASES+" fases e o chefe final.":
      du?"Duelo da fase "+R.fase+": você <b>"+du.eu+" × "+du.ele+"</b> "+D.nome+"."+(du.bomba?" A bomba estourou na sua mão.":" "+D.nome+" terminou na frente."):
      "Fase "+R.fase+": "+pts+" pontos, faltaram "+(R.alvo-pts)+" para a meta de "+R.alvo+".",
    "Fases vencidas: <b>"+feitas+" de "+FASES+"</b>. Melhor noitada: "+melhor()+".",
    "Bônus: "+listaBonus()+"."],
    [{txt:"NOVA NOITADA",cb:novaRun},{txt:"MENU",cls:"opc",cb:function(){abrirInicio(false)}}]);
}
// meta batida: libera o botão AVANÇAR (encerra a fase na hora; as rodadas que sobram não contam)
$("btn-avancar").addEventListener("click",function(){
  if(!R||S.fim||rolando)return;
  var pts=pontosFase();
  abrePainel("Avançar agora?",["Você fez <b>"+pts+"</b> de "+R.alvo+" (+"+Math.round((pts/R.alvo-1)*100)+"%).",
    "Seguir jogando não tira pontos, e uma folga de +"+Math.round(MARGEM_TURBO*100)+"% turbina a caça-níquel."],
    [{txt:"AVANÇAR",cb:encerraCedo},{txt:"CONTINUAR JOGANDO",cls:"opc"}]);
});
function encerraCedo(){
  if(!R||S.fim||rolando)return;
  var antigos=S.dados.slice(),tinha=S.jogadas>0;
  R.cedo=true;S.guardado=[false,false,false,false,false];S.jogadas=0;S.extra=0;S.carta=null;modoItem=-1;S.fim=true;
  if(semMovimento()||!tinha){desenha();posAnotar();return}
  rolando=true;cenaAtiva=true;
  desenha();
  var g=geoCena(),p=planoRetorno(antigos,g);
  $("etiquetas").innerHTML="<span></span><span></span><span></span><span></span><span></span>";
  rodaCena(p.dur,function(t){aplicaDados(t,p,g)},function(){cenaAtiva=false;rolando=false;desenha();posAnotar()});
}

/* salvar e retomar a run (localStorage) */
function salvaRun(){if(!R)return;try{localStorage.setItem("general5-run-v2",JSON.stringify({R:R,S:S}))}catch(e){}marca("s")}
function lerRun(){try{var d=JSON.parse(localStorage.getItem("general5-run-v2"));return d&&d.R&&d.R.v===2&&d.R.fase&&valido(d.S)?d:null}catch(e){return null}}
function limpaRun(){try{localStorage.removeItem("general5-run-v2")}catch(e){}}
function retomarRun(){
  var d=lerRun();if(!d)return;
  cancelaCena();R=d.R;S=d.S;recalcMods();modoItem=-1;vendo=0;fecharInicio();desenha();marca("s");
  if(R.estado==="slot"&&R.slot)abrirSlot(true);
  else if(R.estado==="duelo")abrePainelDuelo();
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
  b.hidden=!u;if(!u)return;
  if(u.m==="s"){r=u.m===naMemoria()?R:u.d.R;t="Noitada · "+(DUELOS[r.fase]?"duelo, fase ":"fase ")+r.fase+" de "+FASES}
  else{
    d=u.m===naMemoria()?S:u.d;
    CATS.forEach(function(c){if(d.scores[d.vez][c.id]!=null)n++});
    t="Clássico · rodada "+Math.min(n+1,CATS.length)+" de "+CATS.length+(d.jogadores>1?" · 2 jogadores":"");
  }
  $("ini-cont-d").textContent=t;
}

/* painel genérico (avisos, escolhas) */
function abrePainel(titulo,linhas,botoes,grade){
  var h='<div class="regras px pn"><h2>'+titulo+'</h2>';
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
    h+=b?'<button type="button" class="slot px'+(modoItem===i?' ativo':'')+'" data-it="'+i+'" aria-label="Item: '+b.nome+'" style="border-color:'+RAR_COR[b.r]+'">'+b.curto+'</button>':'<span class="slot vazio px">–</span>';
  }
  if(M&&M.rolext)h+='<button type="button" class="slot px rext'+(R.rext?' vazio':'')+'" data-rext="1" aria-label="Rolamento extra da fase">+1/F</button>';
  $("slots").innerHTML=h;
}
$("btn-bonus").addEventListener("click",function(){
  var l=R.relics.map(function(id){var b=bonusPor(id);return '<b style="color:'+(b.r==="c"?"#7a6a40":RAR_COR[b.r])+'">'+b.nome+'</b>: '+b.desc});
  if(!l.length)l=["Nenhum bônus ainda. A caça-níquel oferece três a cada fase vencida e você escolhe um."];
  abrePainel("Seus bônus",l,[{txt:"FECHAR"}]);
});
$("slots").addEventListener("click",function(e){
  var b=e.target.closest("[data-it],[data-rext]");if(!b)return;
  if(b.hasAttribute("data-rext"))usaRext();else usaItem(+b.getAttribute("data-it"));
});
function usaRext(){
  if(!R||S.fim||rolando)return;
  if(R.rext){abrePainel("Rolamento extra",["Já usado nesta fase. Recarrega na próxima."],[{txt:"OK"}]);return}
  if(S.jogadas===0){abrePainel("Rolamento extra",["Role os dados antes de usar o rolamento extra."],[{txt:"OK"}]);return}
  abrePainel("Rolamento extra",["Ganha mais 1 lance na rodada atual (uma vez por fase)."],[{txt:"USAR",cb:function(){R.rext=true;S.extra=(S.extra||0)+1;somFica(true);desenha();salvaRun()}},{txt:"CANCELAR",cls:"opc"}]);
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
function maqCarrega(a,b,c){var n=0,fim=function(){if(++n===3)MAQ.ok=true};
  [["gab",a],["alav",b],["sim",c]].forEach(function(x){var im=new Image();im.onload=fim;im.src=x[1];MAQ[x[0]]=im})}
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
  var quase=SL.esc.length>2&&SL.esc[0].r===SL.esc[1].r&&SL.esc[0].r!=="c",fase=Math.floor(t/110),turbo=!!(s&&s.turbo),txt,cor,G=MAQ_GEO;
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
  g.drawImage(MAQ.gab,0,0);
  if(flash){g.save();g.globalCompositeOperation="source-atop";g.fillStyle="rgba(255,246,220,.28)";g.fillRect(0,0,SL_W,SL_H);g.restore()}
  for(i=0;i<3;i++){                                         // lâmpada de cada rolo acende na cor da raridade
    var lx=G.lampadas[i][0],ly=G.lampadas[i][1];u=lim(t/SL.stop[i]);
    if(u>=1&&SL.esc[i]){var c=RAR_COR[SL.esc[i].r],gl=g.createRadialGradient(lx,ly,1,lx,ly,9);
      gl.addColorStop(0,c);gl.addColorStop(1,"rgba(0,0,0,0)");g.globalAlpha=.55;g.fillStyle=gl;g.fillRect(lx-9,ly-9,18,18);g.globalAlpha=1;
      g.fillStyle=c;g.beginPath();g.arc(lx,ly,3.2,0,7);g.fill();g.fillStyle="#fff6dc";g.fillRect(lx-2,ly-2,1,1)}
  }
  // letreiro na testa do gato
  txt=fim?(s&&s.jack?"JACKPOT":turbo?"TURBO":"KAT4 SLOT"):(quase&&t>=SL.stop[1]?"QUASE":turbo?"TURBO":"KAT4 SLOT");
  cor=((fim&&s&&s.jack)||turbo)?"#f6d77a":"#f1d9a8";if(txt==="QUASE"&&fase%2)cor="#ff252d";if(flash)cor="#fff6dc";
  var lw=0;for(i=0;i<txt.length;i++)lw+=txt[i]===" "?4:8;lw-=2;
  txtPx2(g,txt,G.letreiro[0]-Math.floor(lw/2),G.letreiro[1]-5,cor);
  // linha de pagamento
  var ym=REEL_Y+Math.floor(REEL_H/2);
  g.fillStyle="#ff252d";g.fillRect(REEL_X[0]-4,ym-1,3,3);g.fillRect(REEL_X[2]+REEL_W+1,ym-1,3,3);
  if(fim){g.fillStyle=flash?"rgba(255,246,220,.9)":"rgba(255,37,45,.55)";for(i=0;i<3;i++)g.fillRect(REEL_X[i],ym,REEL_W,1)}
  // alavanca: desce rápido (o quadro do meio só de passagem) e volta
  var q=t>0&&t<420?(t<50?0:t<100?1:t<300?2:t<350?1:0):0,A=G.alavanca;
  g.drawImage(MAQ.alav,q*A.w,0,A.w,A.h,A.x,A.y,A.w,A.h);
}
// peças da caça-níquel (arte do ChatGPT reduzida; gerado em /home/claude/arte com maquina.py)
var MAQ_GEO={"gab": [141, 174], "janelas": [[21, 53, 28, 54], [57, 53, 28, 54], [93, 53, 28, 54]], "lampadas": [[35, 117], [71, 117], [107, 117]], "letreiro": [71, 28], "alavanca": {"w": 26, "h": 58, "x": 134, "y": 59}, "canvas": [161, 175], "simbolos": ["dado", "amuleto", "carta", "saco", "ficha", "gato", "chope"], "S": 22};
maqCarrega("data:image/png;base64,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","data:image/png;base64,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","data:image/png;base64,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");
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
    var du=R.duelo&&R.duelo.res,pts=du?du.eu:pontosFase(),turbo=du?du.bomba:pts/R.alvo-1>=MARGEM_TURBO,w=turbo?SLOT_PESOS.t:SLOT_PESOS.n,esc=[],rs=[],i;
    for(i=0;i<3;i++){var r=sorteiaRar(w);rs.push(r);esc.push(pegaBonus(r,esc))}
    var jack=rs[0]===rs[1]&&rs[1]===rs[2]&&rs[0]!=="c";
    if(jack)esc.push(pegaBonus(PROX[rs[0]],esc));
    var cx=-1;if(R.mald){cx=esc.length;esc.push(pegaBonus(sorteiaRar(w),esc))}   // maldição vencida: uma opção a mais
    R.estado="slot";
    R.slot={ids:esc.map(function(b){return b.id}),jack:jack,cx:cx,turbo:turbo,pts:pts,alvo:du?du.ele:R.alvo,duelo:!!du,pick:null};
    salvaRun();
  }
  var s=R.slot;
  preparaSlot();
  $("sl-tit").textContent=(R.chefe?"Chefe ":"Fase ")+R.fase+" superada";
  $("sl-sub").innerHTML=subSlot();
  $("sl-res").hidden=true;$("sl-res").innerHTML="";$("slot").classList.remove("com-res");$("sl-ok").hidden=true;$("sl-girar").hidden=false;$("sl-girar").disabled=false;
  pintaSlot(0,false);
  $("slot").hidden=false;$("slot").scrollTop=0;requestAnimationFrame(setaSlot);
  if(s.pick){pintaSlot(99999,false);mostraSlot(false)}
}
function setaSlot(){var sl=$("slot"),b=$("sl-seta");b.hidden=sl.hidden||sl.scrollHeight-sl.clientHeight-sl.scrollTop<12}
$("slot").addEventListener("scroll",setaSlot);window.addEventListener("resize",setaSlot);
$("sl-seta").addEventListener("click",function(){$("slot").scrollTo({top:$("slot").scrollHeight,behavior:"smooth"})});
function subSlot(){var s=R.slot;
  if(s.duelo)return "Duelo vencido: <b>"+s.pts+" × "+s.alvo+"</b>."+(s.turbo?" A bomba estourou do outro lado: <b>máquina turbinada, mais raros e lendários!</b>":"");
  return "Você fez <b>"+s.pts+"</b> de "+s.alvo+" (+"+Math.round((s.pts/s.alvo-1)*100)+"%)."+(s.turbo?" <b>Máquina turbinada: mais raros e lendários!</b>":"")}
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
    var tipo=b.t==="rel"?"Relíquia":b.t==="item"?"Item de uso único":"Pontos";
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
    abrePainel("Noitada em aberto",["Já existe uma noitada salva (fase "+d.R.fase+"). Começar outra apaga a anterior."],
      [{txt:"CONTINUAR NOITADA",cb:retomarRun},
       {txt:"APAGAR E COMEÇAR",cls:"opc",cb:function(){cancelaCena();fecharInicio();novaRun()}},{txt:"VOLTAR",cls:"opc"}]);
    return;
  }
  cancelaCena();fecharInicio();novaRun();
});
$("ini-cont").addEventListener("click",continuar);

/* ---------- ações ---------- */
function sorteia(){   // carta de dados viciados (uma rodada): 9 em 10 saem do grupo da carta (ouro: sempre)
  var c=S&&S.carta,g=c==="par"?[2,4,6]:c==="alto"?[4,5,6]:c==="ouro"?[5,6]:null;
  if(g){
    if(Math.random()<(c==="ouro"?1:0.9))return g[Math.floor(Math.random()*g.length)];
    var fora=[1,2,3,4,5,6].filter(function(x){return g.indexOf(x)<0});
    return fora[Math.floor(Math.random()*fora.length)];
  }
  return 1+Math.floor(Math.random()*6);
}
function rolar(){
  if(S.fim){abrirInicio(true);return}
  if(rolando||S.jogadas>=maxJog())return;
  modoItem=-1;
  var todos=S.guardado.every(function(g){return !g}),haDados=S.jogadas>0;
  var antigos=S.dados.slice(),novos=S.dados.slice(),guard=S.guardado.slice(),i;
  for(i=0;i<5;i++)if(!guard[i])novos[i]=sorteia();   // o sorteio sai antes; a animação só revela o resultado
  function conclui(){var ant=haDados?antigos:[0,0,0,0,0];S.dados=novos;S.jogadas++;S.boca=todos&&!(R&&R.mald==="seca");desenha();if(R)salvaRun();else salvaClassico();efeitoRolagem();checa666(ant)}
  if(semMovimento()||guard.every(function(g){return g})){conclui();return}   // sem movimento, ou nada para rolar: sem animação
  rolando=true;cenaAtiva=true;
  $("btn-copo").classList.remove("balanco");
  if(!haDados){var h="";for(i=0;i<5;i++)h+=htmlDado(i,1,false,true);$("dados").innerHTML=h}   // dados escondidos, prontos para sair do copo
  desenhaMesa();desenhaTabela();
  var g=geoCena(),p=planoRolagem(antigos,novos,guard,haDados);
  mostraAtor(g);
  rodaCena(p.dur,function(t){
    aplicaDados(t,p,g);
    if(!p.sc&&t>=p.chac){p.sc=true;somCopo()}
    desenhaAtor(poseAtor(t,p),g);
  },function(){rolando=false;cenaAtiva=false;escondeAtor();conclui()});
}
function guardar(i){
  if(S.fim||rolando||S.jogadas===0||S.jogadas>=maxJog())return;
  if(R&&R.mald==="mao3"&&!S.guardado[i]&&S.guardado.filter(Boolean).length>=3){   // maldição Mão curta
    somAnota(0);tremer(1);$("dica-t").textContent='Mão curta: só 3 dados no "fica". Solte um para trocar.';return;
  }
  S.guardado[i]=!S.guardado[i];somFica(S.guardado[i]);desenhaDados();
  if(S.guardado[i]){var cg=centro($("dados").children[i]);particulas(cg.x,cg.y,8,["#ff252d","#ff8a8f","#fff6dc"],{v:150,vida:.35})}
}
function anotar(id){
  if(S.fim||rolando||S.jogadas===0)return;
  var cat=CATS.filter(function(c){return c.id===id})[0],sc=S.scores[S.vez];
  if(!cat||sc[id]!=null)return;
  if(R&&R.mald==="casa"&&id===R.maldCasa)return;                // maldição Casa trancada
  var antigos=S.dados.slice();
  var elCasa=$("tabela").querySelector('[data-cat="'+id+'"]'),ori=elCasa?centro(elCasa):null,antesPts=R?pontosFase():0,eraBoca=S.boca&&!cat.n,embGanho=0;
  sc[id]=pontos(cat,S.dados,S.boca);
  if(R&&M&&M.consol&&sc[id]===0)S.extraPts=(S.extraPts||0)+5;   // Consolação: riscar dá +5
  if(R){
    if(sc[id]>0){S.emb=(S.emb||0)+1;if(S.emb>=3){embGanho=EMB_PTS;S.extraPts=(S.extraPts||0)+EMB_PTS}}   // Embalo
    else{S.emb=0;if(R.mald==="pedagio")S.extraPts=(S.extraPts||0)-10}                                    // maldição Pedágio
  }
  var combo=R&&sc[id]>0?comboCores(antigos):0;if(combo)S.extraPts=(S.extraPts||0)+combo;   // combo de cores
  if(S.boca&&!cat.n&&sc[id]>0)S.db[S.vez][id]=true;
  S.boca=false;
  if(id==="general"&&sc[id]>0)somGeneral();else somAnota(sc[id]);
  S.guardado=[false,false,false,false,false];S.jogadas=0;S.extra=0;S.carta=null;modoItem=-1;if(R)S.rod=(S.rod||0)+1;
  S.vez=(S.vez+1)%S.jogadores;
  if(R?S.rod>=R.k:S.scores.every(completo)){
    S.fim=true;S.vez=0;
    var max=Math.max.apply(null,S.scores.map(total));
    if(!R&&max>lerRecorde())gravarRecorde(max);
    vendo=S.scores.map(total).indexOf(max);
    if(!R)setTimeout(somFim,700);
  }
  else vendo=S.vez;
  ultCasa=id;
  efeitoAnotar(cat,sc[id],eraBoca&&sc[id]>0,ori,embGanho,antesPts);
  if(combo&&ori)setTimeout(function(){pop(ori.x,ori.y-58,"+"+combo+" combo de cores","f");particulas(ori.x,ori.y,26,["#5fb36a","#e8685a","#4aa3e0","#fff6dc"],{v:300})},420);
  if(semMovimento()){desenha();posAnotar();return}
  rolando=true;cenaAtiva=true;           // os dados voltam ao copo enquanto o resto da tela já mostra a nova rodada
  desenha();
  var g=geoCena(),p=planoRetorno(antigos,g);
  $("etiquetas").innerHTML="<span></span><span></span><span></span><span></span><span></span>";
  rodaCena(p.dur,function(t){aplicaDados(t,p,g)},function(){cenaAtiva=false;rolando=false;desenha();posAnotar()});
}
function posAnotar(){
  if(!R){salvaClassico();return}
  salvaRun();
  if(S.fim)fimDeFase();
  else if(S.rod===R.k-1&&pontosFase()<R.alvo){          // última rodada com a meta em aberto: avisa
    var falta=R.alvo-pontosFase();
    setTimeout(function(){if(R&&!S.fim&&S.jogadas===0){faixa("ÚLTIMA RODADA","faltam "+falta+" pontos","m");tremer(1);somDiabo()}},900);
  }
}
var nIni=1,podeFechar=false;
function pintaInicio(){
  $("ini-n").textContent=nIni;$("ini-linha2").hidden=nIni<2;$("ini-rot1").textContent=nIni<2?"Nome":"Nome 1";$("ini-nome1").placeholder=nIni<2?"Você":"Jogador 1";$("ini-menos").disabled=nIni<=1;$("ini-mais").disabled=nIni>=2;
  $("ini-som-v").textContent=mudo?"desligado":"ligado";
  $("ini-fx-v").textContent=fxOff?"desligados":"ligados";
}
function abrirInicio(cont,soMenu){   // soMenu: só Som, Efeitos, Regras e Voltar ao jogo (botão Menu); sem ele, a tela inicial completa (botão Sair)
  nIni=1;$("inicio").classList.toggle("so-menu",!!soMenu);$("inicio").classList.remove("cfg");$("ini-voltar").textContent=soMenu?"VOLTAR AO JOGO":"VOLTAR";
  var nm=(S&&S.nomes&&S.nomes.length)?S.nomes:lerNomes();
  $("ini-nome1").value=nm[0]||"";$("ini-nome2").value=nm[1]||"";podeFechar=!!cont;pintaInicio();pintaCont();
  $("inicio").hidden=false;$(soMenu?"ini-voltar":"ini-comecar").focus();
}
function fecharInicio(){$("inicio").hidden=true;$("regras").hidden=true}
function alternaSom(){mudo=!mudo;try{localStorage.setItem("general5-mudo",mudo?"1":"0")}catch(e){}pintaInicio();if(!mudo)somFica(true)}
function lerNomes(){try{return JSON.parse(localStorage.getItem("general5-nomes"))||[]}catch(e){return []}}
$("ini-comecar").addEventListener("click",function(){
  var nomes=[$("ini-nome1").value.trim().slice(0,12)];if(nIni>1)nomes.push($("ini-nome2").value.trim().slice(0,12));
  try{localStorage.setItem("general5-nomes",JSON.stringify(nomes))}catch(e){}
  cancelaCena();R=null;recalcMods();modoItem=-1;S=novoEstado(nIni,nomes);vendo=0;fecharInicio();desenha();window.scrollTo(0,0);somFica(true)});
$("ini-menos").addEventListener("click",function(){if(nIni>1)nIni--;pintaInicio()});
$("ini-mais").addEventListener("click",function(){if(nIni<2)nIni++;pintaInicio()});
$("ini-som").addEventListener("click",alternaSom);
$("ini-fx").addEventListener("click",function(){
  fxOff=!fxOff;try{localStorage.setItem("general5-fx",fxOff?"0":"1")}catch(e){}
  pintaInicio();if(S)desenha();
  if(!fxOff){var o=centro(this);particulas(o.x,o.y,30,OURO);tremer(1)}
});
$("ini-regras").addEventListener("click",function(){$("regras").hidden=false;$("regras").scrollTop=0;$("regras-voltar").focus({preventScroll:true})});
$("regras-voltar").addEventListener("click",function(){$("regras").hidden=true;$("ini-regras").focus()});

$("btn-rolar").addEventListener("click",rolar);
$("btn-copo").addEventListener("click",function(){
  if(rolando)return;
  var b=this;somCopo();b.classList.remove("balanco");void b.offsetWidth;b.classList.add("balanco");
  setTimeout(function(){b.classList.remove("balanco")},520);
});
$("placas").addEventListener("click",function(e){if(e.target.closest("#btn-mald")&&R&&!rolando){painelMald();return}var b=e.target.closest("[data-j]");if(b&&!rolando){vendo=+b.getAttribute("data-j");desenha()}});
$("btn-novo").addEventListener("click",function(){abrirInicio(true,true)});
$("btn-sair").addEventListener("click",function(){abrirInicio(true,false)});
$("ini-voltar").addEventListener("click",function(){
  var ini=$("inicio");
  if(ini.classList.contains("cfg")){ini.classList.remove("cfg");$("ini-cfg").focus()}   // veio da tela inicial: volta para ela
  else fecharInicio();                                                                  // veio do botão Menu: volta ao jogo
});
$("ini-cfg").addEventListener("click",function(){$("inicio").classList.add("cfg");$("ini-voltar").textContent="VOLTAR";somFica(true);$("ini-voltar").focus()});
$("dados").addEventListener("click",function(e){var b=e.target.closest("[data-i]");if(!b)return;if(modoItem>=0&&R&&!rolando){escolheDado(+b.getAttribute("data-i"));return}guardar(+b.getAttribute("data-i"))});
$("tabela").addEventListener("click",function(e){var b=e.target.closest("[data-cat]");if(b)anotar(b.getAttribute("data-cat"))});
document.addEventListener("keydown",function(e){
  if(e.key!=="Escape")return;
  if(!$("tuto").hidden){fecharTuto();return}
  if(!$("regras").hidden)$("regras").hidden=true;
  else if(podeFechar)fecharInicio();
});

/* ---------- tutorial ----------
   Abre sozinho no primeiro acesso (marca "matraqueado-tutorial-v1" no localStorage ao fechar)
   e pelo botão "Tutorial" da tela inicial. É só explicação: não mexe na partida em andamento. */
var TUTO_CHAVE="matraqueado-tutorial-v1",tutoPasso=0,tutoDemo=null;
function tutoVisto(){try{return localStorage.getItem(TUTO_CHAVE)==="1"}catch(e){return true}}
function tutoDado(v,g,i){
  var h='<'+(i!=null?'button type="button" data-t="'+i+'" aria-pressed="'+!!g+'" aria-label="Dado '+(i+1)+', valor '+v+(g?', guardado':'')+'"':'div aria-hidden="true"')+' class="dado'+(g?' guardado':'')+'">';
  for(var p=0;p<9;p++)h+='<i'+(PINGOS[v].indexOf(p)>=0?' class="on"':'')+'></i>';
  return h+(i!=null?'</button>':'</div>');
}
function tutoMini(ds){return '<span class="tuto-mini" aria-hidden="true">'+ds.map(function(v){return tutoDado(v)}).join("")+'</span>'}
function tutoMesa(ds,g,pode){
  var h='<div class="tuto-mesa'+(pode?' pode':'')+'"><div class="dados">',e='<div class="etiquetas">';
  for(var i=0;i<5;i++){h+=pode?tutoDado(ds[i],g&&g[i],i):tutoDado(ds[i],g&&g[i]);e+='<span>'+(g&&g[i]?'fica':'')+'</span>'}
  return h+'</div>'+e+'</div></div>';
}
// nome da melhor jogada especial na mão de exemplo (só para o texto do tutorial)
function tutoJogada(d){
  var c=[0,0,0,0,0,0,0],i,mx=0,fc=0;for(i=0;i<5;i++)c[d[i]]++;
  for(i=1;i<=6;i++)if(c[i]>mx||(c[i]===mx&&i>fc)){mx=c[i];fc=i}
  var tem=function(a){return a.every(function(f){return c[f]===1})};
  if(mx===5)return "General! 5 dados iguais.";
  if(mx===4)return "Quadrada! 4 dados iguais.";
  if(mx===3&&c.indexOf(2)>0)return "Full! 3 iguais e 2 iguais.";
  if(tem([1,2,3,4,5])||tem([2,3,4,5,6]))return "Seguida!";
  return "Você tem "+mx+(mx>1?" dados ":" dado ")+fc+".";
}
function tutoDemoNovo(){tutoDemo={d:[6,3,6,1,6],g:[false,false,false,false,false],lance:1}}
function tutoDemoPinta(){
  var D=tutoDemo,resta=3-D.lance,msg;
  if(D.lance===1&&!D.g.some(Boolean))msg="Experimente: toque nos três 6 para guardar e role o resto.";
  else msg=tutoJogada(D.d)+(resta?"":" Acabaram os lances: agora você anotaria numa casa.");
  $("tuto-demo").innerHTML=tutoMesa(D.d,D.g,resta>0)+
    '<div class="tuto-acao"><button type="button" class="rolar px" id="tuto-rola">'+(resta?"ROLAR":"DE NOVO")+'</button>'+
    '<div class="tuto-lances px"><span>Lance</span><b>'+D.lance+'/3</b></div></div>'+
    '<p class="tuto-msg" aria-live="polite">'+msg+'</p>';
}
var TUTO=[
  {t:"Bem-vindo ao Matraqueado",h:function(){return tutoMesa([5,5,5,2,2])+
    '<p>Um jogo de dados de bar: cinco dados, uma cartela com 10 casas e uma jogada por rodada.</p>'+
    '<p>Em cada rodada você tenta formar a melhor combinação e anota os pontos numa casa. Em um minuto dá para aprender.</p>'}},
  {t:"Até 3 lances",h:function(){return '<p>Toque em JOGAR para lançar os dados. Depois, toque nos que quer <b>guardar</b>: eles ficam marcados com "fica" e não rolam de novo.</p><div id="tuto-demo"></div>'},
   depois:function(){tutoDemoNovo();tutoDemoPinta()}},
  {t:"Anote numa casa",h:function(){
    var L=[[[6,6,6,2,4],"Ás a Sena","soma dos dados do número","18"],[[3,3,3,5,5],"Full","3 iguais + 2 iguais","10"],
           [[2,3,4,5,6],"Seguida","1 a 5 ou 2 a 6","20"],[[4,4,4,4,1],"Quadrada","4 iguais","30"],[[1,1,1,1,1],"General","5 iguais","50"]];
    return '<p>Quando terminar os lances, toque numa casa livre da cartela. Exemplos:</p><div class="tuto-lista">'+
      L.map(function(x){return '<div class="tuto-linha">'+tutoMini(x[0])+'<strong>'+x[1]+'<small>'+x[2]+'</small></strong><em>'+x[3]+'</em></div>'}).join("")+
      '</div><p>No primeiro exemplo, três 6 na Sena valem 18.</p>'}},
  {t:"Cada casa, uma vez",h:function(){
    var C=[["Ás","3"],["Duque","6"],["Terno","—"],["Quadra","12"],["Quina","X"],["Sena","18"],["Full","10"],["Seguida","—"],["Quadrada","30"],["General","—"]];
    return '<div class="tuto-cartela" aria-hidden="true">'+C.map(function(x){return '<span class="'+(x[1]==="X"?"risc":x[1]==="—"?"livre":"")+'">'+x[0]+'<b>'+x[1]+'</b></span>'}).join("")+'</div>'+
      '<p>São 10 rodadas para 10 casas, e cada casa só pode ser usada uma vez.</p>'+
      '<p>Se nada servir, <b>risque</b> uma casa: ela vale zero e fica fechada até o fim. Vale mais riscar uma casa difícil, como o General, do que gastar a Sena com pouco.</p>'}},
  {t:"De boca vale mais",h:function(){
    return '<div class="tuto-boca"><span class="tuto-selo">5 dados<br>no copo</span>'+tutoMini([2,3,4,5,6])+'</div>'+
      '<p>Se Full, Seguida ou Quadrada sair num lance em que você rolou os <b>5 dados juntos</b>, sem guardar nenhum, vale 5 pontos a mais. O General de boca vale 100.</p><p>Vale no primeiro lance e também no segundo ou no terceiro, se você rolar os 5 de novo.</p>'+
      '<div class="tuto-lista">'+[["Full","15"],["Seguida","25"],["Quadrada","35"],["General","100"]].map(function(x){return '<div class="tuto-linha" style="grid-template-columns:1fr auto"><strong>'+x[0]+' de boca</strong><em>'+x[1]+'</em></div>'}).join("")+'</div>'}},
  {t:"Dois modos",h:function(){
    return '<div class="tuto-modos">'+
      '<div class="tuto-modo px"><b>MODO CLÁSSICO</b>Uma cartela, 10 rodadas. Faça o máximo de pontos e tente bater seu recorde.</div>'+
      '<div class="tuto-modo px"><b>MODO NOITADA</b>Uma noite no bar em 10 fases. Algumas pedem uma meta de pontos; outras são duelos contra os frequentadores, com uma bomba que explode em quem fica muito para trás. Cada fase vencida dá um bônus na caça-níquel.</div>'+
      '</div>'}},
  {t:"Pronto!",h:function(){return tutoMesa([6,6,6,6,6])+
    '<p>É isso. Comece pelo Modo clássico para pegar o jeito.</p>'+
    '<p>Para ver este tutorial de novo, toque em <b>Tutorial</b> na tela inicial. As regras completas ficam em <b>Configurações</b>, no botão Regras.</p>'}}
];
function tutoPinta(){
  var P=TUTO[tutoPasso],ult=tutoPasso===TUTO.length-1,i,pt="";
  $("tuto-n").textContent=(tutoPasso+1)+" de "+TUTO.length;
  $("tuto-tit").textContent=P.t;$("tuto-corpo").innerHTML=P.h();if(P.depois)P.depois();
  for(i=0;i<TUTO.length;i++)pt+='<i'+(i===tutoPasso?' class="on"':'')+'></i>';
  $("tuto-pontos").innerHTML=pt;
  $("tuto-volta").hidden=tutoPasso===0;$("tuto-prox").textContent=ult?"JOGAR":"PRÓXIMO";$("tuto-pular").hidden=ult;
  $("tuto").scrollTop=0;
}
function abrirTuto(){tutoPasso=0;tutoPinta();$("tuto").hidden=false;$("tuto-prox").focus({preventScroll:true})}
function fecharTuto(){
  $("tuto").hidden=true;try{localStorage.setItem(TUTO_CHAVE,"1")}catch(e){}
  if(!$("inicio").hidden)$("ini-tuto").focus({preventScroll:true});
}
$("ini-tuto").addEventListener("click",function(){somFica(true);abrirTuto()});
$("tuto-pular").addEventListener("click",fecharTuto);
$("tuto-volta").addEventListener("click",function(){if(tutoPasso>0){tutoPasso--;tutoPinta();somFica(false)}});
$("tuto-prox").addEventListener("click",function(){
  if(tutoPasso>=TUTO.length-1){fecharTuto();if(!$("inicio").hidden&&!$("inicio").classList.contains("so-menu"))$("ini-comecar").focus({preventScroll:true});return}
  tutoPasso++;tutoPinta();somFica(true);
});
$("tuto-corpo").addEventListener("click",function(e){
  if(!tutoDemo||!$("tuto-demo"))return;
  var D=tutoDemo,b=e.target.closest("[data-t]");
  if(b&&D.lance<3){var i=+b.getAttribute("data-t");D.g[i]=!D.g[i];somFica(D.g[i]);tutoDemoPinta();return}
  if(e.target.closest("#tuto-rola")){
    if(D.lance>=3){tutoDemoNovo();tutoDemoPinta();return}
    for(var j=0;j<5;j++)if(!D.g[j])D.d[j]=1+Math.floor(Math.random()*6);
    D.lance++;somPouso();
    tutoDemoPinta();$("tuto-rola").focus({preventScroll:true});
  }
});

function start(d){
  var salvo=valido(d);
  S=salvo?d:novoEstado(1);
  R=salvo&&d.run&&d.run.fase?d.run:null;recalcMods();
  if(!Array.isArray(S.nomes))S.nomes=[];
  if(!R&&S.fim&&!S.scores.every(completo))S.fim=false;
  if(!R&&!S.fim&&S.scores.every(completo))S=novoEstado(S.jogadores);
  if(!Array.isArray(S.db)||S.db.length!==S.jogadores){S.db=S.scores.map(function(){return {}});S.boca=false}
  if(!R)S.scores.forEach(function(sc){        // migração de partidas antigas (não vale para o survival: lá Full 25, Quadrada x2 etc. são válidos)
    if(sc.quadra>0&&sc.quadra!==30&&sc.quadra!==35)sc.quadra=30;
    if(sc.full===25)sc.full=10;else if(sc.full===30)sc.full=15;
    if(sc.general===55)sc.general=100;
    if(sc.seq===30)sc.seq=20;else if(sc.seq===35)sc.seq=25;
  });
  vendo=S.fim?0:S.vez;
  desenha();pintaInicio();
  if(R&&R.estado==="slot"&&R.slot)abrirSlot(true);
  else if(!salvo)abrirInicio(false);
  if(!tutoVisto()){if($("inicio").hidden&&!(R&&R.estado==="slot"))abrirInicio(false);abrirTuto()}   // primeiro acesso
}
/* ---------- MODO X1 (duelo com bomba) ----------
   Vive numa tela própria, isolada do resto do jogo (shadow DOM): o visual e os nomes daqui não se misturam com os do jogo.
   Regras: cada um com a sua cartela; um joga, dá o tapa e a bomba gira para o outro. Depois que os dois jogam, a bomba confere
   a diferença de pontos: passou do limite (LIMITES: começa em 60 e cai 5 por rodada), estoura em quem está atrás. 8 rodadas.
   O cérebro do adversário e a pontuação estão no objeto X1 (script anterior). Ainda sem relíquias, maldições ou itens. */
var X1UI=(function(audioDoJogo,efeitosOk){
var host=document.getElementById("x1"),raiz=host.attachShadow({mode:"open"}),ficha=0,rodando=false;
raiz.innerHTML="<style>:host{--preto:#09090d;--neon:#ff252d;--vermelho:#a81720;--vinho:#580f18;--creme:#f1d9a8;--ouro:#d49a48;--marinho:#101827;\n  --f-display:\"Cinco\",\"Jersey 10\",\"Courier New\",monospace;--f-corpo:\"CincoCorpo\",\"Digitos\",\"Pixelify Sans\",\"Courier New\",monospace}\n*{box-sizing:border-box}\n:host{position:fixed;inset:0;z-index:60;display:block;background:#050507;color:var(--creme);font-family:var(--f-corpo);font-size:14px;-webkit-tap-highlight-color:transparent;overflow:hidden}\n:host([hidden]){display:none}\nbutton{font:inherit;color:inherit;cursor:pointer}\n/* cantos em degrau, iguais aos do jogo */\n.px{clip-path:polygon(4px 0,calc(100% - 4px) 0,calc(100% - 4px) 4px,100% 4px,100% calc(100% - 4px),calc(100% - 4px) calc(100% - 4px),calc(100% - 4px) 100%,4px 100%,4px calc(100% - 4px),0 calc(100% - 4px),0 4px,4px 4px)}\n.app{height:100%;min-height:520px;max-width:430px;margin:0 auto;display:flex;flex-direction:column;gap:6px;position:relative;padding-bottom:6px;font-size:16px;\n  background:#5d161d center/cover;image-rendering:pixelated}\n#cena{flex:none;min-height:96px;height:min(calc(min(100vw,430px)*.472),22vh);display:block;width:100%;object-fit:contain;object-position:50% 100%;image-rendering:pixelated;background:#050507;border-bottom:3px solid var(--preto)}\n/* barra creme com Sair e Regras, como no jogo */\n.topo{flex:none;display:flex;align-items:center;justify-content:space-between;gap:6px;margin:0 12px;padding:3px 5px;background:var(--preto);border:4px solid var(--vinho);box-shadow:inset 0 0 0 2px #3a0d12}\n.mini-btn{flex:none;background:var(--marinho);color:var(--creme);border:3px solid var(--ouro);min-height:36px;padding:4px 8px;font-family:var(--f-corpo);font-size:15px;font-weight:700;line-height:1.3}\n.tit{flex:1;min-width:0;margin:0;display:flex;align-items:center;justify-content:center;gap:4px;font-family:var(--f-display);font-weight:400;font-size:28px;line-height:1;color:var(--vermelho)}\n.tit .placa-m{flex:1;min-width:0;height:36px;background:var(--placa,none) center/contain no-repeat}\n.tit b{flex:none;font-weight:400;letter-spacing:1px}\n.mesa{flex:none;display:flex;flex-direction:column;gap:6px;padding:2px 12px 4px}\n/* placas */\n.placas{display:flex;gap:8px}\n.placa{flex:1;min-width:0;position:relative;text-align:center;background:var(--marinho);color:var(--creme);border:3px solid #7a5a2c;padding:4px 6px 2px}\n.placa span{display:block;font-size:13px;line-height:1.3;color:#b9975c;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}\n.placa b{display:block;font-family:var(--f-display);font-weight:400;font-size:26px;line-height:.9}\n.placa.vez{border-color:var(--ouro)}\n.placa.vez span{color:#f0b64a}\n.placa.vendo{background:#1b2740}\nbutton.placa:active{background:#22304e}\n.placa.rodada{flex:none;border-color:var(--creme);padding-left:8px;padding-right:8px}\n.placa.rodada span{color:var(--creme)}\n.placa.bomba{flex:1.25;border-color:var(--neon);padding-bottom:7px}\n.placa.bomba span{color:#ff8a7a}\n.placa .barra{position:absolute;left:0;right:0;bottom:0;height:5px;background:#0c1222;display:block}\n.placa .barra i{display:block;height:100%;background:var(--ouro)}\n.placa.bomba.perigo b{color:#ff8a7a}\n.placa.bomba.perigo .barra i{background:var(--neon);animation:pisca .4s steps(1) infinite}\n@keyframes pisca{50%{background:#fff6dc}}\n/* dados, iguais aos do jogo */\n.dados,.etiquetas{display:grid;grid-template-columns:repeat(5,1fr);gap:8px;width:100%;max-width:310px;margin:0 auto}\n.dados{padding-top:8px}\n.dado{position:relative;aspect-ratio:1;padding:10%;background:#f3dcb4;border:3px solid #3a0d12;box-shadow:inset -3px -3px 0 #d9bb8a,inset 2px 2px 0 #fff3d6,0 4px 0 #1a0508;display:grid;grid-template:repeat(3,1fr)/repeat(3,1fr)}\n.dado i{margin:17%}\n.dado i.on{background:var(--preto)}\n.dado.guardado{background:#fff3d6;border-color:var(--preto);box-shadow:inset -3px -3px 0 #d9bb8a,inset 2px 2px 0 #fff,0 0 0 3px var(--neon),0 0 12px rgba(255,37,45,.6)}\n.dado.vazio{background:rgba(9,9,13,.4);border-color:rgba(9,9,13,.7);box-shadow:none}\n.dado.rola{animation:rola .12s steps(2) infinite}\n@keyframes rola{50%{transform:translateY(-4px) rotate(8deg)}}\n.etiquetas{margin-top:6px;height:13px;font-family:var(--f-display);font-size:16px;line-height:13px;letter-spacing:1px;text-transform:uppercase;text-align:center;color:#ff6a70;text-shadow:2px 2px 0 var(--preto)}\n/* copo, botão de rolar e tentativas */\n.acao{display:flex;align-items:stretch;gap:10px;height:50px}\n.copo-btn{flex:none;width:56px;padding:0;border:0;background:none;display:flex;align-items:center;justify-content:center}\n.copo-btn canvas{width:52px;height:56px;image-rendering:pixelated}\n.rolar{flex:1;min-width:0;background:var(--creme);color:var(--preto);border:4px solid #3a0d12;box-shadow:inset 0 0 0 3px #e48a70,inset 0 0 8px rgba(255,37,45,.18);font-family:var(--f-display);font-size:30px;line-height:1;letter-spacing:2px;padding:4px 8px 6px}\n.rolar::after{content:\"\";display:inline-block;width:27px;height:24px;margin-left:10px;vertical-align:-3px;background:var(--pata,none) center/contain no-repeat;image-rendering:pixelated}\n.rolar:disabled{opacity:.5}\n.rolar:not(:disabled):active{transform:translateY(2px)}\n.tent{flex:none;width:98px;text-align:center;background:var(--marinho);color:var(--creme);border:3px solid var(--creme);padding:4px 6px 2px}\n.tent span{display:block;font-size:13px;line-height:1.3}\n.tent b{display:block;font-family:var(--f-display);font-weight:400;font-size:26px;line-height:.9}\n.dica{margin:0;min-height:30px;display:flex;align-items:center;justify-content:center;background:var(--marinho);color:var(--creme);border:3px solid #2a3550;padding:4px 8px;font-size:13px;line-height:1.3;text-align:center}\n.dica span{display:block;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}\n.dica b{color:#ff8a7a}\n/* cartela creme, igual à do jogo */\n.cartela{flex:1 0 auto;margin:0 12px;display:flex;flex-direction:column;background:var(--creme);color:var(--preto);border:4px solid #3a0d12}\n.cartela.dele{background:#ebcf9c}\n.bozo{flex:1;display:grid;grid-template-columns:1fr 1.15fr 1fr;grid-template-rows:1fr 1fr 1fr auto;padding:6px 8px 0}\n.casa{display:flex;flex-direction:column;align-items:center;justify-content:center;min-width:0;min-height:40px;padding:2px 2px 5px;background:none;border:0 solid #2a0a0e;color:var(--preto)}\n.casa.linha,.casa.fundo{border-bottom-width:3px}\n.casa.meio{border-left-width:3px;border-right-width:3px}\n.casa.general{grid-column:1/4;min-height:38px}\n.casa strong{font-family:var(--f-display);font-weight:400;font-size:20px;line-height:.95;letter-spacing:.5px}\n.casa b{display:flex;align-items:center;font-family:var(--f-display);font-weight:400;font-size:26px;line-height:.9;min-height:22px}\n.casa.feita{background:#e3c688}\n.cartela.dele .casa.feita{background:#d9b877}\n.casa.riscada strong{text-decoration:line-through 3px var(--vinho);color:#8a7350}\n.casa.riscada b{color:var(--vinho)}\n.casa.pode b{color:var(--vermelho)}\n.casa.pode b.x{font-size:14px;letter-spacing:1px;text-transform:uppercase;color:#a8895c}\nbutton.casa.pode:active{background:#fff3d6}\n.casa.nova b{animation:carimbo .35s steps(4) 1}\n@keyframes carimbo{0%{transform:scale(2.2)}100%{transform:none}}\n.total{flex:none;display:flex;align-items:center;justify-content:space-between;margin-top:4px;padding:0 14px;background:var(--vermelho);color:var(--creme)}\n.total span{font-family:var(--f-display);font-size:24px;line-height:1.3}\n.total b{font-family:var(--f-display);font-weight:400;font-size:30px;line-height:1.05}\n/* avisos, tremor e telas */\n.aviso{position:absolute;left:50%;top:38%;transform:translate(-50%,-50%);z-index:20;pointer-events:none;white-space:nowrap;font-family:var(--f-display);font-size:44px;letter-spacing:2px;line-height:1;color:var(--creme);\n  text-shadow:3px 3px 0 #000,0 0 14px var(--neon);animation:aviso .9s steps(12) 1 forwards}\n.aviso.p{font-size:26px;color:#ffb347;text-shadow:2px 2px 0 #000}\n@keyframes aviso{0%{transform:translate(-50%,-50%) scale(.3);opacity:1}15%{transform:translate(-50%,-55%) scale(1.25)}30%{transform:translate(-50%,-60%) scale(1)}80%{opacity:1}100%{transform:translate(-50%,-110%);opacity:0}}\n#flash{position:fixed;inset:0;z-index:40;pointer-events:none;opacity:0;background:#fff}\n#flash.on{animation:flash .7s steps(8) 1}\n@keyframes flash{0%{opacity:1}100%{opacity:0}}\n.app.treme{animation:treme .5s steps(1) 1}\n.app.tapa{animation:tapa .16s steps(1) 1}\n@keyframes treme{0%{transform:translate(-7px,5px)}14%{transform:translate(7px,-6px)}28%{transform:translate(-6px,-4px)}42%{transform:translate(6px,5px)}56%{transform:translate(-4px,4px)}70%{transform:translate(4px,-3px)}84%{transform:translate(-2px,2px)}100%{transform:none}}\n@keyframes tapa{0%{transform:translate(4px,0)}50%{transform:translate(-3px,0)}100%{transform:none}}\n.tela{position:fixed;inset:0;z-index:30;display:flex;align-items:center;justify-content:center;padding:16px;background:rgba(5,5,7,.86)}\n.tela[hidden]{display:none}\n.cx{width:100%;max-width:360px;background:#0c0c12;border:3px solid var(--neon);padding:14px;text-align:center}\n.cx h2{margin:0 0 6px;font-family:var(--f-display);font-weight:400;font-size:44px;line-height:.95;letter-spacing:2px;color:var(--neon);text-shadow:0 0 10px rgba(255,37,45,.8)}\n.cx h2.bom{color:var(--ouro);text-shadow:0 0 10px rgba(212,154,72,.7)}\n.cx p{margin:6px 0;font-size:14px;line-height:1.35}\n.cx ul{margin:6px 0;padding-left:18px;text-align:left;font-size:13px;line-height:1.35}\n.cx .placar{font-family:var(--f-display);font-size:30px;letter-spacing:2px;color:var(--creme)}\n.cx button{margin-top:10px;width:100%;min-height:46px;background:var(--creme);color:var(--preto);border:4px solid #3a0d12;box-shadow:inset 0 0 0 3px #e48a70;font-family:var(--f-display);font-size:28px;letter-spacing:2px}\n@media (max-height:650px){#cena{height:min(calc(min(100vw,430px)*.472),14vh);min-height:72px}}\n@media (max-height:620px){\n  .app{gap:4px;padding-bottom:4px}\n  #cena{min-height:72px}\n  .topo{padding:1px 5px}.mini-btn{min-height:30px;padding:2px 8px}.tit .placa-m{height:30px}.tit{font-size:24px}\n  .mesa{gap:4px;padding-top:0;padding-bottom:2px}\n  .placa b,.tent b{font-size:22px}\n  .dados,.etiquetas{max-width:265px}.dados{padding-top:4px}.etiquetas{margin-top:3px}\n  .acao{height:46px}.rolar{font-size:26px}.copo-btn{width:46px}.copo-btn canvas{width:39px;height:42px}\n  .dica{min-height:24px;padding:2px 8px}\n  .casa{min-height:34px;padding-bottom:4px}.casa.general{min-height:30px}.casa strong{font-size:17px}.casa b{font-size:20px;min-height:16px}.casa.pode b.x{font-size:12px}\n  .total span{font-size:20px}.total b{font-size:24px}\n}\n@media (prefers-reduced-motion:reduce){.dado.rola,.app.treme,.app.tapa,.placa.bomba.perigo .barra i{animation:none}}\n</style><div class=\"app\" id=\"app\">\n  <canvas id=\"cena\" width=\"195\" height=\"92\" role=\"img\" aria-label=\"Mesa de bar escura, com o adversário do outro lado e a bomba no meio\"></canvas>\n  <header class=\"topo px\">\n    <button class=\"mini-btn px\" id=\"btn-sair\" type=\"button\">Sair</button>\n    <h1 class=\"tit\"><span class=\"placa-m\" role=\"img\" aria-label=\"Matraqueado\"></span><b id=\"tag-fase\">X1</b></h1>\n    <button class=\"mini-btn px\" id=\"btn-regras\" type=\"button\">Regras</button>\n  </header>\n  <section class=\"mesa\" aria-label=\"Mesa de dados\">\n    <div class=\"placas\" id=\"placas\"></div>\n    <div class=\"dados\" id=\"dados\" aria-live=\"polite\"></div>\n    <div class=\"etiquetas\" id=\"etiquetas\" aria-hidden=\"true\"></div>\n    <div class=\"acao\">\n      <button type=\"button\" class=\"copo-btn\" id=\"btn-copo\" aria-label=\"Rolar os dados\"><canvas id=\"copo\" width=\"26\" height=\"28\" aria-hidden=\"true\"></canvas></button>\n      <button class=\"rolar px\" id=\"btn-rolar\" type=\"button\">JOGAR</button>\n      <div class=\"tent px\"><span>Tentativas</span><b id=\"tent\">3</b></div>\n    </div>\n    <p class=\"dica px\" id=\"dica\" aria-live=\"polite\"></p>\n  </section>\n  <section class=\"cartela px\" id=\"cartela\" aria-label=\"Cartela de pontos\"></section>\n</div>\n<div id=\"flash\" aria-hidden=\"true\"></div>\n<div class=\"tela\" id=\"tela\" hidden><div class=\"cx\" id=\"cx\"></div></div>\n";
function $(id){return raiz.getElementById(id)}
var CATS=X1.CATS,RODADAS=8,LIMITES=[60,55,50,45,40,35,30,25];   // limite da diferença em cada rodada
// CFG: o duelo da vez. No Modo Noitada cada fase de duelo passa o seu (rodadas, limites, adversário, força, relíquias do jogador)
var CFG={look:0,nome:"Rival",pensa:1,forca:0,pontosEu:null,aoFim:null,aoSair:null};
function nomeR(){return CFG.nome}
var ORDEM=[0,6,3, 1,7,4, 2,8,5, 9];                              // posição das casas na grade (igual à cartela do jogo)
var J,vendo="eu",ocupado=false;

/* ---------- som (usa o áudio do jogo, então respeita o botão Som) ---------- */
function audio(){return audioDoJogo()}
function bip(f,d,v,tipo,quando){var a=audio();if(!a)return;var o=a.createOscillator(),g=a.createGain(),t=a.currentTime+(quando||0);o.type=tipo||"square";o.frequency.setValueAtTime(f,t);g.gain.setValueAtTime(v||.05,t);g.gain.exponentialRampToValueAtTime(.0001,t+d);o.connect(g);g.connect(a.destination);o.start(t);o.stop(t+d+.02)}
function ruido(d,v){var a=audio();if(!a)return;var n=Math.floor(a.sampleRate*d),b=a.createBuffer(1,n,a.sampleRate),x=b.getChannelData(0),i;for(i=0;i<n;i++)x[i]=(Math.random()*2-1)*Math.pow(1-i/n,2);var s=a.createBufferSource(),g=a.createGain();s.buffer=b;g.gain.value=v;s.connect(g);g.connect(a.destination);s.start()}
function somRola(){for(var i=0;i<5;i++)bip(300+Math.random()*500,.03,.03,"square",i*.07)}
function somTapa(){ruido(.12,.5);bip(90,.12,.2,"sine")}
function somAnota(ok){if(ok){bip(520,.07,.05);bip(780,.1,.05,"square",.07)}else bip(160,.15,.06,"sawtooth")}
function somBoom(){ruido(1.1,.9);bip(60,.8,.4,"sine")}
function somTique(){bip(1400,.02,.03)}

/* ---------- estado ---------- */
function novo(){
  ficha++;                                     // invalida qualquer jogada antiga que ainda esteja em andamento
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
  for(k=0;k<9;k++)h+='<i'+(PIPS[v].indexOf(k)>=0?' class="on"':'')+'></i>';
  var cl="dado"+(fica?" guardado":"")+(rolando?" rola":"");
  return meu?'<button type="button" class="'+cl+'" data-i="'+i+'" aria-pressed="'+!!fica+'" aria-label="Dado '+(i+1)+', valor '+v+(fica?", guardado":"")+'">'+h+'</button>':'<div class="'+cl+'">'+h+'</div>';
}
function desenhaDados(rolando){
  var h="",e="",i,meu=J.vez==="eu";
  for(i=0;i<5;i++){h+=htmlDado(J.dados[i],i,J.guard[i],rolando&&!J.guard[i],meu&&!rolando&&J.lances>0&&J.lances<3);e+="<span>"+(J.guard[i]&&J.dados[i]?"fica":"")+"</span>"}
  $("dados").innerHTML=h;$("etiquetas").innerHTML=e;
}
// a cartela segue o desenho da cartela do jogo: 3 x 3, General embaixo e a faixa do Total
function desenhaCartela(){
  var q=J[vendo],meu=vendo==="eu",pode=meu&&J.vez==="eu"&&J.lances>0&&!ocupado&&!J.fim,h='<div class="bozo">',k,ci,c,v,p,cl;
  for(k=0;k<10;k++){
    ci=ORDEM[k];c=CATS[ci];v=q.sc[c.id];
    cl="casa"+(k<6?" linha":"")+(k<9&&k%3===1?" meio":"")+(k===7?" fundo":"")+(k===9?" general":"");
    if(v!=null)h+='<div class="'+cl+(v===0?' riscada':' feita')+(J.nova===vendo+c.id?' nova':'')+'"><strong>'+c.nome+'</strong><b>'+(v===0?"X":v)+'</b></div>';
    else if(pode){p=valor("eu",ci);h+='<button type="button" class="'+cl+' pode" data-c="'+ci+'" aria-label="'+(p?"Anotar "+p+" em ":"Riscar ")+c.nome+'"><strong>'+c.nome+'</strong><b'+(p?'':' class="x"')+'>'+(p||"riscar")+'</b></button>'}
    else h+='<div class="'+cl+'"><strong>'+c.nome+'</strong><b></b></div>';
  }
  $("cartela").innerHTML=h+'</div><div class="total"><span>'+(meu?"Total":"Total de "+nomeR())+'</span><b>'+q.tot+'</b></div>';
  $("cartela").className="cartela px"+(meu?"":" dele");
}
// placas: você, a bomba (diferença / limite, com a barra enchendo), ele e a rodada. Tocar em "Você" ou "Ele" troca a cartela à mostra
function desenhaPlacas(){
  var d=dif(),L=limite(),joga=!J.fim;
  $("placas").innerHTML=
    '<button type="button" class="placa px'+(joga&&J.vez==="eu"?' vez':'')+(vendo==="eu"?' vendo':'')+'" data-v="eu" aria-label="Você, '+J.eu.tot+' pontos. Ver a sua cartela"><span>Você</span><b>'+J.eu.tot+'</b></button>'+
    '<div class="placa px bomba'+(d>=.8*L?' perigo':'')+'" aria-label="Diferença de '+d+' pontos. A bomba estoura acima de '+L+'"><span>Bomba</span><b>'+d+'/'+L+'</b><i class="barra"><i style="width:'+Math.min(100,100*d/L)+'%"></i></i></div>'+
    '<button type="button" class="placa px'+(joga&&J.vez==="ele"?' vez':'')+(vendo==="ele"?' vendo':'')+'" data-v="ele" aria-label="'+nomeR()+', '+J.ele.tot+' pontos. Ver a cartela de '+nomeR()+'"><span>'+nomeR()+'</span><b>'+J.ele.tot+'</b></button>'+
    '<div class="placa rodada px"><span>Rodada</span><b>'+Math.min(J.rod+1,RODADAS)+'/'+RODADAS+'</b></div>';
}
function desenha(rolando){
  var meu=J.vez==="eu",b=$("btn-rolar");
  desenhaPlacas();desenhaDados(rolando);desenhaCartela();
  $("tent").textContent=meu&&!J.fim?3-J.lances:"-";
  b.disabled=!meu||ocupado||J.lances>=3||!!J.fim;b.textContent=J.lances===0?"JOGAR":"ROLAR";
  if(J.fim){$("dica").innerHTML="<span>Fim do duelo.</span>";return}
  var d=dif(),L=limite(),t;
  if(!meu)t="Vez de "+nomeR()+". A bomba está do outro lado.";
  else if(J.lances===0)t=J.eu.tot<J.ele.tot?"<b>"+d+"</b> atrás. Passou de <b>"+L+"</b>, estoura em você.":J.eu.tot>J.ele.tot?"<b>"+d+"</b> na frente. Abra mais de <b>"+L+"</b> e estoura do outro lado.":"Empatados. Abrir mais de <b>"+L+"</b> estoura o outro.";
  else if(J.lances<3)t="Toque nos dados para manter, ou anote.";
  else t="Sem tentativas: anote ou risque uma casa.";
  $("dica").innerHTML="<span>"+t+"</span>";
}
// pega do jogo o fundo manchado e o desenho do copo, para a tela do X1 ficar com a mesma cara
function tema(){
  try{var ini=document.getElementById("inicio");if(ini&&ini.style.backgroundImage)$("app").style.backgroundImage=ini.style.backgroundImage}catch(e){}
  try{var cp=document.getElementById("copo");if(cp)$("copo").getContext("2d").drawImage(cp,0,0)}catch(e){}
}
function aviso(txt,cls){var e=document.createElement("div");e.className="aviso"+(cls?" "+cls:"");e.textContent=txt;$("app").appendChild(e);setTimeout(function(){e.remove()},950)}
function treme(c){if(!efeitosOk())return;var a=$("app");a.classList.remove("treme","tapa");void a.offsetWidth;a.classList.add(c)}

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
/* ---------- adversários: um personagem desenhado inteiro para cada duelo ----------
   Cena de 195×92: a mesa começa em y=52, a luminária fica no alto do centro (x 84–110, y 0–13).
   rivalPinta(look, est): look 0..4; est = {abre (0..1, piscada), humor ("normal"|"bravo"|"calmo"|"tenso"), ox (para onde olha), morto, t}.
   Os nomes são provisórios (genéricos); o visual também é um ponto de partida para o Ariel redesenhar. */
var RIVAIS=[
  {nome:"Rival 1",pele:"#b5805a",sombra:"#7c5138"},        // fase 4: boné virado, bigode, regata
  {nome:"Chefe 1",pele:"#c99272",sombra:"#8a5e46"},        // fase 5: lenço, brincos de argola, xale
  {nome:"Rival 2",pele:"#a8775a",sombra:"#6e4b38"},        // fase 8: gorro, máscara, camisa listrada
  {nome:"Rival 3",pele:"#c97c5e",sombra:"#8a4f3a"},        // fase 9: careca, nariz vermelho, camisa florida
  {nome:"Chefe final",pele:"#3a3540",sombra:"#24212a"}     // fase 10: o gato dono do bar, de gravata, corrente de ouro e charuto
];
function linhaC(y,w,c){px(97-w/2,y,w,1,c)}                  // uma linha horizontal centrada
function cabeca(p,y0,larg){                                  // cabeça redonda de humano
  var L=larg||[10,14,16,18,18,18,18,18,18,18,18,18,18,18,17,16,15,13,11,8],i;
  for(i=0;i<L.length;i++){linhaC(y0+i,L[i],p.pele);px(97+L[i]/2-2,y0+i,2,1,p.sombra)}   // sombra do lado direito
  px(88,y0+9,1,4,p.sombra);px(105,y0+9,2,4,p.sombra);       // orelhas
  return y0;
}
function ombros(cor,escura,y0){                              // tronco até a mesa
  for(var y=y0;y<64;y++){var w=34+Math.min(22,(y-y0)*2.2);linhaC(y,w,cor);px(97-w/2,y,2,1,escura);px(97+w/2-2,y,2,1,escura)}
}
function olhos(e,y,cor){                                     // olhos de gente: 3×2, pupila acompanha a bomba
  var c=cor||"#f3e6cc",ox=Math.max(-1,Math.min(1,e.ox));
  if(e.morto){px(91,y,1,1,"#555");px(93,y,1,1,"#555");px(92,y+1,1,1,"#555");px(91,y+2,1,1,"#555");px(93,y+2,1,1,"#555");
             px(101,y,1,1,"#555");px(103,y,1,1,"#555");px(102,y+1,1,1,"#555");px(101,y+2,1,1,"#555");px(103,y+2,1,1,"#555");return}
  if(e.abre<.5){px(91,y+1,3,1,"#2a1612");px(101,y+1,3,1,"#2a1612");return}
  var meio=e.humor==="calmo"||e.sono;                        // olhos meio fechados
  px(91,y+(meio?1:0),3,meio?1:2,c);px(101,y+(meio?1:0),3,meio?1:2,c);
  px(92+ox,y+(meio?1:0),1,meio?1:2,"#120808");px(102+ox,y+(meio?1:0),1,meio?1:2,"#120808");
}
function sobrancelhas(e,y,cor){
  var c=cor||"#2a1612";
  if(e.humor==="bravo"){px(90,y,1,1,c);px(91,y+1,3,1,c);px(104,y,1,1,c);px(101,y+1,3,1,c)}
  else if(e.humor==="tenso"){px(91,y-1,3,1,c);px(101,y-1,3,1,c);px(90,y,1,1,c);px(104,y,1,1,c)}
  else px(91,y,3,1,c),px(101,y,3,1,c);
}
function boca(e,y,cor){
  var c=cor||"#4a1c18";
  if(e.morto){px(95,y,5,1,"#555");return}
  if(e.humor==="calmo"){px(94,y,1,1,c);px(95,y+1,5,1,c);px(100,y,1,1,c)}           // sorriso
  else if(e.humor==="bravo"){px(94,y+1,1,1,c);px(95,y,5,1,c);px(100,y+1,1,1,c)}    // cara fechada
  else if(e.humor==="tenso"){px(95,y,5,1,c);px(96,y+1,1,1,c);px(98,y+1,1,1,c)}     // boca tremida
  else px(95,y,5,1,c);
}
function suor(e,x,y){if(e.humor==="tenso"&&!e.morto){var k=Math.floor(e.t*3)%3;px(x,y+k,1,2,"#9fd4ff")}}

function rival0(e){   // boné virado pra frente, bigode, regata branca
  var p=RIVAIS[0];
  ombros(p.pele,p.sombra,39);
  for(var y=41;y<53;y++){var w=18+Math.min(8,(y-41));linhaC(y,w,"#cfc4ae");px(97-w/2,y,1,1,"#9a8f7a")}   // regata
  px(87,39,3,3,"#cfc4ae");px(105,39,3,3,"#cfc4ae");                    // alças
  px(93,35,9,5,p.sombra);                                              // pescoço
  cabeca(p,16);
  for(var i=0;i<6;i++)linhaC(14+i,[12,16,18,20,20,20].at(i),"#a81c22");   // boné
  px(86,20,24,2,"#7a1418");px(84,21,8,1,"#5a0f12");                    // aba
  px(96,15,3,2,"#e3b341");                                             // botão do boné
  olhos(e,25);sobrancelhas(e,23);
  px(93,30,9,2,"#2a1810");px(92,31,2,1,"#2a1810");px(101,31,2,1,"#2a1810");   // bigode
  boca(e,33);suor(e,106,22);
}
function rival1(e){   // cartomante: cabelo comprido, lenço roxo, argolas douradas, xale
  var p=RIVAIS[1],y;
  for(y=18;y<46;y++)linhaC(y,26-Math.max(0,(y-38)),"#1a0f14");         // cabelo atrás
  ombros("#3c1a4a","#24102e",40);
  for(y=44;y<53;y+=2)for(var x=72;x<124;x+=4)px(x,y,1,1,"#e3b341");   // franja do xale
  px(93,35,9,5,p.sombra);
  cabeca(p,16);
  for(var i=0;i<7;i++)linhaC(13+i,[14,18,20,22,22,22,22].at(i),"#6a2a8a");   // lenço
  px(85,18,26,2,"#4a1a62");px(108,19,4,6,"#6a2a8a");px(110,24,3,4,"#4a1a62");   // nó do lenço
  for(i=0;i<5;i++)px(89+i*4,15+(i%2)*2,1,1,"#e3b341");
  px(86,30,2,4,"#e3b341");px(86,33,3,1,"#e3b341");px(107,30,2,4,"#e3b341");px(106,33,3,1,"#e3b341");   // argolas
  olhos(e,25);px(90,24,5,1,"#120808");px(100,24,5,1,"#120808");      // delineado
  if(e.humor==="bravo"){px(90,22,1,1,"#2a1612");px(91,23,3,1,"#2a1612");px(104,22,1,1,"#2a1612");px(101,23,3,1,"#2a1612")}
  boca(e,32,"#a81c22");suor(e,105,21);
}
function rival2(e){   // ladrão: gorro, máscara nos olhos, barba por fazer, camisa listrada
  var p=RIVAIS[2],y;
  ombros("#1e1e26","#121218",39);
  for(y=41;y<53;y+=3){var w=34+Math.min(22,(y-39)*2.2);linhaC(y,w-4,"#d9d2c2")}   // listras
  px(93,35,9,5,p.sombra);
  cabeca(p,16);
  for(var i=0;i<7;i++)linhaC(12+i,[10,14,16,18,20,20,20].at(i),"#1b1b22");   // gorro
  linhaC(18,22,"#2c2c36");linhaC(19,22,"#2c2c36");px(95,11,5,2,"#2c2c36");
  px(86,23,24,5,"#0c0c10");px(84,24,3,2,"#0c0c10");px(109,24,3,2,"#0c0c10");   // máscara
  for(i=0;i<9;i++)px(90+((i*5)%15),31+(i%3)*2,1,1,"#5a4234");        // barba por fazer
  olhos(e,24);
  if(e.humor==="bravo"){px(90,22,4,1,"#0c0c10");px(101,22,4,1,"#0c0c10")}
  boca(e,32);suor(e,106,20);
}
function rival3(e){   // bêbado: careca com tufos, nariz vermelho, olho caído, camisa florida aberta
  var p=RIVAIS[3],y,i;
  ombros("#c8641c","#8a4212",39);
  for(i=0;i<14;i++)px(72+((i*11)%50),41+((i*7)%11),2,2,i%2?"#f2c94c":"#e86a8a");   // flores
  for(y=39;y<53;y++)linhaC(y,Math.max(2,10-(y-39)),p.pele);            // peito na gola aberta
  px(93,35,9,5,p.sombra);
  cabeca(p,17,[12,15,17,18,18,18,18,18,18,18,18,18,18,18,17,16,15,13,11,8]);
  px(87,22,3,6,"#9a958a");px(105,22,3,6,"#9a958a");px(88,20,2,2,"#9a958a");px(105,20,2,2,"#9a958a");   // tufos
  px(91,18,4,1,"#e8a184");                                             // brilho da careca
  px(90,30,4,2,"#d9606a");px(101,30,4,2,"#d9606a");                    // bochecha corada
  e.sono=true;olhos(e,26);e.sono=false;
  if(e.humor!=="bravo")px(91,25,3,1,p.sombra),px(101,25,3,1,p.sombra);else sobrancelhas(e,24,"#6a5a4a");
  px(96,28,3,3,"#d8323a");px(96,28,1,1,"#ff8a8a");                     // nariz vermelho
  boca(e,33);suor(e,107,22);
}
function rival4(e){   // o gato, dono do bar: gravata borboleta, terno, corrente de ouro, charuto
  var p=RIVAIS[4],y,i;
  ombros("#141218","#0a090c",42);
  for(y=44;y<53;y++)linhaC(y,Math.max(2,(y-43)*1.6),"#d9d2c2");        // camisa
  px(92,43,11,4,"#a81c22");px(96,44,3,2,"#e04048");                    // gravata borboleta
  g.fillStyle=p.pele;g.beginPath();g.ellipse(97,32,23,13,0,0,7);g.fill();   // cabeça
  g.beginPath();g.moveTo(76,28);g.lineTo(78,10);g.lineTo(90,22);g.fill();g.beginPath();g.moveTo(118,28);g.lineTo(116,10);g.lineTo(104,22);g.fill();
  px(79,15,3,6,"#6a3a4a");px(113,15,3,6,"#6a3a4a");                    // dentro das orelhas
  g.fillStyle="#57505e";g.beginPath();g.ellipse(97,38,9,5,0,0,7);g.fill();   // focinho
  px(95,35,5,2,"#d98aa0");                                             // nariz
  for(i=0;i<3;i++){px(74,35+i*2,10,1,"#8a8494");px(111,35+i*2,10,1,"#8a8494")}   // bigodes
  for(i=0;i<9;i++)px(86+i*3,48+Math.abs(i-4)*.6,2,1,"#e3b341");px(96,50,3,3,"#e3b341");   // corrente de ouro
  if(!e.morto){px(103,40,9,2,"#8a5a3a");px(112,40,2,2,Math.floor(e.t*4)%2?"#ff7a1e":"#ffd23e");   // charuto aceso
    for(i=0;i<3;i++){var fu=(e.t*6+i*5)%15;px(113+Math.sin(e.t*2+i)*2,38-fu,2,2,"rgba(150,150,160,"+(.35*(1-fu/15))+")")}}
  if(e.morto){px(84,29,6,1,"#555");px(86,27,2,5,"#555");px(104,29,6,1,"#555");px(106,27,2,5,"#555");return}
  if(e.abre>.2){olho(86,29,-1,e.abre*.8,e.humor,e.ox,0);olho(108,29,1,e.abre*.8,e.humor,e.ox,0)}
  else{px(80,29,12,1,"#c9781f");px(102,29,12,1,"#c9781f")}
  if(e.humor==="calmo"){px(93,42,2,1,"#0a0608");px(95,43,5,1,"#0a0608");px(100,42,2,1,"#0a0608")}
  suor(e,118,24);
}
/* arte pronta (folha de 6 expressões feita a partir da arte do ChatGPT): quando existe, entra no lugar do desenho por código.
   Quadros: 0 neutro · 1 olhos fechados · 2 bravo · 3 sorrindo · 4 tenso · 5 chamuscado. sprCarrega() fica em rivais_arte.js */
var SPR={},SPR_Y=1;
function sprCarrega(look,src,w,h){var im=new Image();SPR[look]={img:im,w:w,h:h||w,ok:false};im.onload=function(){SPR[look].ok=true};im.src=src}
function rivalArte(look,e){
  var s=SPR[look];if(!s||!s.ok)return false;
  var q=e.morto?5:e.abre<.5?1:e.humor==="bravo"?2:e.humor==="calmo"?3:e.humor==="tenso"?4:0,
      dy=e.morto?2:(Math.sin(e.t*1.8)>.2?1:0);                 // respira: sobe e desce 1 pixel
  var gl=g.createRadialGradient(97,26,4,97,26,38);gl.addColorStop(0,"rgba(255,96,60,.22)");gl.addColorStop(1,"rgba(255,96,60,0)");
  g.fillStyle=gl;g.fillRect(55,0,85,53);                        // brilho da luminária atrás dele: separa a silhueta do fundo escuro
  g.imageSmoothingEnabled=false;
  g.drawImage(s.img,q*s.w,0,s.w,s.h,Math.round(97-s.w/2),SPR_Y+dy,s.w,s.h);
  if(e.humor==="tenso"&&!e.morto){var k=Math.floor(e.t*3)%4;px(112,22+k*2,1,2,"#9fd4ff")}   // gota de suor escorrendo
  return true;
}
function rivalPinta(look,e){
  var arte=rivalArte(look,e);
  if(!arte){g.save();g.translate(0,-6);[rival0,rival1,rival2,rival3,rival4].at(look)(e);g.restore()}
  if(e.morto&&!arte){g.fillStyle="rgba(8,6,8,.62)";g.fillRect(64,0,68,57)}   // chamuscado pela bomba (a arte já vem chamuscada)
  else if(!arte){var gr=g.createLinearGradient(0,10,0,53);gr.addColorStop(0,"rgba(5,5,7,0)");gr.addColorStop(1,"rgba(5,5,7,.45)");g.fillStyle=gr;g.fillRect(64,10,68,47)}   // a luz da luminária cai de cima
}
function rivalNaMesa(look,e){   // o que fica na frente da mesa
  if(look===3){px(122,42,4,15,"#1f5a2a");px(123,38,2,5,"#1f5a2a");px(122,37,4,1,"#c9a24a");px(123,46,2,6,"#e3d9b0")}   // garrafa do bêbado
}

// folhas de expressões dos adversários (PNG embutido; gerado em /home/claude/arte com corta.py)
// sprCarrega(look, png, largura, altura do quadro)
sprCarrega(0,"data:image/png;base64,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",56,56);
sprCarrega(4,"data:image/png;base64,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",60,57);

/* ---------- cena do bar em peças: o duelo e as fases de meta do Modo Noitada usam o mesmo cenário ---------- */
function neonGato(t){   // letreiro neon de gato na parede da esquerda; falha de vez em quando
  var falha=Math.floor(t*8)%53===0||Math.floor(t*8)%53===2,c=falha?"#3a1018":"#ff4d6a",x=18,y=3;
  if(!falha){g.fillStyle="rgba(255,77,106,.07)";g.fillRect(x-4,y-2,30,22)}
  px(x+1,y+8,1,8,c);px(x+21,y+8,1,8,c);px(x+3,y+17,17,1,c);px(x+2,y+16,1,1,c);px(x+20,y+16,1,1,c);   // cabeça
  px(x+1,y+2,1,6,c);px(x+2,y+3,1,1,c);px(x+3,y+4,1,1,c);px(x+4,y+5,1,1,c);px(x+5,y+6,13,1,c);           // orelha esquerda e testa
  px(x+21,y+2,1,6,c);px(x+20,y+3,1,1,c);px(x+19,y+4,1,1,c);px(x+18,y+5,1,1,c);                         // orelha direita
  px(x+6,y+10,3,2,c);px(x+14,y+10,3,2,c);px(x+11,y+13,1,1,c);px(x+10,y+14,1,1,c);px(x+12,y+14,1,1,c);  // olhos e focinho
  px(x-2,y+12,5,1,c);px(x+19,y+12,5,1,c);                                                               // bigodes
}
function fundoDetalhes(t){   // parede do bar: o centro (x 64–130) fica livre para quem senta
  var x,y,i,k;
  for(y=0;y<58;y+=5){px(0,y,195,1,"#150a0b");for(x=(y/5)%2?6:0;x<195;x+=12)px(x,y,1,5,"#150a0b")}   // tijolos
  // quadro torto na esquerda
  px(48,5,14,12,"#4a3418");px(49,6,12,10,"#1c1012");px(50,8,10,6,"#3a1c22");px(52,10,4,3,"#6a3030");px(56,9,3,2,"#2a3a2a");px(47,16,2,1,"#4a3418");
  // prateleira da esquerda com garrafas
  var cores=["#1f4a2a","#5a1c16","#6a4416","#2a2a48","#4a1c3a"];
  px(32,41,32,2,"#3a1c12");px(32,43,32,1,"#1a0a08");
  for(i=0;i<5;i++){k=i%5;x=34+i*6;y=31+(i%2)*2;px(x,y,4,10-(i%2)*2,cores[k]);px(x+1,y-3,2,3,cores[k]);px(x+1,y-4,2,1,"#c9a24a");px(x+1,y+2,1,4,"rgba(255,220,200,.25)")}
  // quadro-negro com riscos de giz na direita
  px(136,4,36,20,"#4a2a16");px(137,5,34,18,"#18221e");
  for(i=0;i<3;i++){for(k=0;k<4;k++)px(140+i*10+k*2,8,1,5,"#8a958c");px(139+i*10,11,9,1,"#8a958c")}
  for(k=0;k<3;k++)px(140+k*2,16,1,5,"#8a958c");px(160,18,6,1,"#6a756c");
  // relógio
  px(176,2,10,10,"#3a2a18");px(177,3,8,8,"#d9c9a0");px(181,4,1,4,"#1a0a0a");px(181,7,3,1,"#1a0a0a");
  var a=t*.5;px(181+Math.round(Math.cos(a)*3),7+Math.round(Math.sin(a)*3),1,1,"#a81720");   // o ponteiro dos segundos anda
  // prateleira da direita com garrafas
  px(134,41,42,2,"#3a1c12");px(134,43,42,1,"#1a0a08");
  for(i=0;i<6;i++){k=(i+2)%5;x=136+i*7;y=30+(i%3);px(x,y,4,11-(i%3),cores[k]);px(x+1,y-3,2,3,cores[k]);px(x+1,y-4,2,1,"#c9a24a");px(x+1,y+2,1,4,"rgba(255,220,200,.25)")}
}
var FUNDO_ARTE=null;   // arte da parede (fundo_arte.js); sem ela, a parede desenhada por código
function fundoCarrega(src){var im=new Image();im.onload=function(){FUNDO_ARTE=im};im.src=src}
function cenaFundo(t,pisc){
  var i;
  if(FUNDO_ARTE){
    g.imageSmoothingEnabled=false;g.drawImage(FUNDO_ARTE,0,-8);   // os quadros-negros ficam inteiros acima do tampo
    for(i=0;i<4;i++){g.fillStyle="rgba(255,70,40,"+(.03*pisc)+")";g.beginPath();g.moveTo(97-14,-4);g.lineTo(97+14,-4);g.lineTo(97+44+i*9,92);g.lineTo(97-44-i*9,92);g.fill()}   // luz de cima no centro
    return;
  }
  g.fillStyle="#0a0607";g.fillRect(0,0,195,92);
  fundoDetalhes(t);neonGato(t);
  // cone de luz
  for(i=0;i<5;i++){g.fillStyle="rgba(255,70,40,"+(.035*pisc)+")";g.beginPath();g.moveTo(97-14,-4);g.lineTo(97+14,-4);g.lineTo(97+48+i*9,92);g.lineTo(97-48-i*9,92);g.fill()}
}
var MESA_ARTE=null;   // arte da mesa (mesa_arte.js); sem ela, a mesa desenhada por código
function mesaCarrega(src){var im=new Image();im.onload=function(){MESA_ARTE=im};im.src=src}
function cenaMesa(pisc){
  var x,y;
  if(MESA_ARTE){
    g.fillStyle="#120806";g.fillRect(0,56,195,36);g.imageSmoothingEnabled=false;g.drawImage(MESA_ARTE,0,-34);   // tampo em y≈57
    if(pisc<1){g.fillStyle="rgba(0,0,0,.16)";g.fillRect(0,56,195,36)}   // a luminária falhando escurece a mesa
    return;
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
}
function fumaca(t){   // fumaça do cigarro no cinzeiro (a ponta acesa fica em x 166, y 56)
  if(!MESA_ARTE)return;
  for(var i=0;i<6;i++){var f=(t*.45+i/6)%1,x=166+Math.sin(t*1.3+i*1.7)*2*f+f*4,y=55-f*22;
    g.fillStyle="rgba(170,160,170,"+(.32*(1-f))+")";g.fillRect(Math.round(x),Math.round(y),f>.5?2:1,f>.5?2:1)}
  if(Math.floor(t*3)%2)px(166,56,1,1,"#ffb347");                     // a brasa respira
}
function cenaLuz(pisc){}   // a luminária saiu da cena: a luz vem de cima, de fora do quadro
function cadeiraVazia(){   // a cadeira do adversário, esperando o próximo duelo
  var c="#4a2414",e="#2c140c";
  px(83,12,29,4,c);px(83,12,29,1,"#6a3a22");px(83,12,3,46,c);px(109,12,3,46,c);px(86,15,1,43,e);px(108,15,1,43,e);
  px(91,18,3,39,c);px(101,18,3,39,c);px(83,32,29,2,e);
}
// mesa vazia: o topo das fases de meta (canvas de 195×92 do jogo; t em segundos)
function pintaVazia(cvx,t){
  var g0=g,pisc=Math.sin(t*23)>.86?0.82:1;g=cvx.getContext("2d");
  cenaFundo(t,pisc);cadeiraVazia();
  var gr=g.createLinearGradient(0,20,0,57);gr.addColorStop(0,"rgba(5,5,7,0)");gr.addColorStop(1,"rgba(5,5,7,.4)");g.fillStyle=gr;g.fillRect(70,20,56,37);
  cenaMesa(pisc);fumaca(t);
  px(140,72,13,14,"#1a0c08");px(139,71,15,3,"#3a1a10");px(142,77,9,2,"#a81720");                       // o copo de couro do jogador
  cenaLuz(pisc);
  g=g0;
}
// mesa em primeiro plano (arte do ChatGPT, 195×130, tampo em y≈91); gerado em /home/claude/arte
mesaCarrega("data:image/png;base64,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");
// parede do bar (arte do ChatGPT, 195×130, já escurecida); gerado em /home/claude/arte
fundoCarrega("data:image/png;base64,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");
function desenhaCena(now){
  var dt=Math.min(.05,(now-(CENA.ult||now))/1000);CENA.ult=now;CENA.t+=dt;
  // mola do braço
  CENA.vel+=(CENA.alvo-CENA.ang)*60*dt;CENA.vel*=Math.pow(.02,dt);CENA.ang+=CENA.vel*dt;
  var x,y,i,t=CENA.t,pisc=Math.sin(t*23)>.86?0.82:1;      // a luminária falha de leve
  cenaFundo(t,pisc);
  // o adversário da vez, desenhado inteiro (rivalPinta: logo acima de desenhaCena)
  CENA.proxPisca-=dt;if(CENA.proxPisca<=0){CENA.pisca=.16;CENA.proxPisca=2+Math.random()*4}
  if(CENA.pisca>0)CENA.pisca-=dt;
  var dd=J.ele.tot-J.eu.tot,L2=limite(),est={abre:CENA.pisca>0?Math.abs(CENA.pisca-.08)/.08:1,
      humor:J.fim?(J.fim==="ele"?"calmo":"bravo"):(J.vez==="ele"&&dd<-.6*L2)?"tenso":dd<-.4*L2?"bravo":dd>.4*L2?"calmo":"normal",
      ox:Math.round(Math.sin(CENA.ang)*2),morto:CENA.morto==="ele",t:t};
  rivalPinta(CFG.look,est);
  cenaMesa(pisc);fumaca(t);
  rivalNaMesa(CFG.look,est);
  // dados dele do outro lado da mesa (pequenos; os que valem aparecem grandes embaixo da cena)
  g.save();g.translate(0,4);if(CENA.dadosDele)for(i=0;i<5;i++){px(70+i*12,55,7,6,"#d9bb86");px(70+i*12,60,7,1,"#8a6a40");var v=CENA.dadosDele[i];if(v%2)px(73+i*12,57,1,1,"#1a0a0e");if(v>1){px(71+i*12,56,1,1,"#1a0a0e");px(75+i*12,59,1,1,"#1a0a0e")}if(v>3){px(75+i*12,56,1,1,"#1a0a0e");px(71+i*12,59,1,1,"#1a0a0e")}if(v===6){px(71+i*12,57,1,1,"#1a0a0e");px(75+i*12,58,1,1,"#1a0a0e")}}g.restore();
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
  cenaLuz(pisc);
  // explosão
  if(CENA.boom){
    var b=CENA.boom,e=(now-b.t0)/900;
    if(e<1){for(i=0;i<70;i++){var an=i*2.4,rr=(8+70*e)*(.4+((i*37)%10)/10);px(b.x+Math.cos(an)*rr,b.y+Math.sin(an)*rr*.7,3+((i*13)%4),3+((i*7)%4),["#fff6dc","#ffd23e","#ff7a1e","#a81720"][Math.min(3,Math.floor(e*4+((i*5)%2)))])}
      g.fillStyle="rgba(255,240,200,"+(1-e)*.8+")";g.beginPath();g.arc(b.x,b.y,10+50*e,0,7);g.fill()}
    else{for(i=0;i<16;i++)px(b.x-20+((i*29)%40)+Math.sin(t+i)*2,b.y-6-((t*8+i*9)%34),4,4,"rgba(60,60,70,.5)")}
  }
  if(CENA.morto==="eu"){g.fillStyle="rgba(168,23,32,.35)";g.fillRect(0,0,195,92)}
  if(rodando)requestAnimationFrame(desenhaCena);
}
function giraBomba(para){   // dá o tapa: a bomba roda meio giro até o lado de quem vai jogar
  CENA.alvo+=Math.PI;somTapa();treme("tapa");aviso("TAPA!","p");
}
function posBomba(){var a=CENA.alvo,prof=(1-Math.cos(a))/2;return {x:97+40*Math.sin(a),y:60-8*Math.cos(a)+8*prof+6}}

/* ---------- turno do jogador ---------- */
function espera(ms){return new Promise(function(r){setTimeout(r,ms)})}
function sorteia(){return 1+Math.floor(Math.random()*6)}
async function rolar(){
  var f=ficha;
  if(J.vez!=="eu"||ocupado||J.lances>=3||J.fim)return;
  ocupado=true;somRola();
  var todos=J.lances===0||J.guard.every(function(g){return !g});   // de boca: os 5 dados rolados juntos
  for(var k=0;k<5;k++){for(var i=0;i<5;i++)if(!J.guard[i])J.dados[i]=sorteia();desenha(true);await espera(90);if(f!==ficha)return}
  J.boca=todos;J.lances++;ocupado=false;desenha();
  falaJogada(J.dados,J.boca);
}
function falaJogada(d,boca){
  var s=boca?" DE BOCA!":"!";
  if(X1.pontos(9,d,boca))aviso("GENERAL"+s);else if(X1.pontos(8,d,boca))aviso("QUADRADA"+s,"p");else if(X1.pontos(7,d,boca))aviso("SEGUIDA"+s,"p");else if(X1.pontos(6,d,boca))aviso("FULL"+s,"p");
}
function valor(q,ci){                          // pontos de uma casa para quem está jogando
  var p=q==="eu"&&CFG.pontosEu?CFG.pontosEu(CATS[ci].id,J.dados,J.boca):X1.pontos(ci,J.dados,J.boca);
  if(q==="ele"&&CFG.forca&&p>0)p=Math.round(p*(1+CFG.forca));
  return p;
}
function anota(q,ci){var p=valor(q,ci);J[q].sc[CATS[ci].id]=p;J[q].tot+=p;J.nova=q+CATS[ci].id;somAnota(p>0);return p}
async function anotar(ci){
  var f=ficha;
  if(J.vez!=="eu"||ocupado||J.lances===0||J.fim||J.eu.sc[CATS[ci].id]!=null)return;
  ocupado=true;
  var p=anota("eu",ci);aviso(p?"+"+p:"X",p?"":"p");
  J.dados=[0,0,0,0,0];J.guard=[false,false,false,false,false];J.lances=0;desenha();
  await espera(650);if(f!==ficha)return;
  J.vez="ele";giraBomba();desenha();
  await espera(900);if(f!==ficha)return;
  vezDele();
}

/* ---------- turno do adversário ---------- */
async function vezDele(){
  var f=ficha;
  var alpha=CFG.pensa*0.6*(RODADAS-1-J.rod)/9,rest=2,r,i;
  vendo="ele";J.guard=[false,false,false,false,false];
  for(;;){
    somRola();
    var todos=J.guard.every(function(g){return !g});
    for(var k=0;k<5;k++){for(i=0;i<5;i++)if(!J.guard[i])J.dados[i]=sorteia();CENA.dadosDele=J.dados.slice();desenha(true);await espera(90);if(f!==ficha)return}
    J.boca=todos;desenha();falaJogada(J.dados,J.boca);
    await espera(850);if(f!==ficha)return;
    r=X1.decide(mask(J.ele),J.dados,J.boca,rest,alpha);
    if(!r.fica)break;
    J.guard=r.fica;desenha();somTique();
    await espera(750);if(f!==ficha)return;
    rest--;
  }
  var p=anota("ele",r.casa);aviso((p?"+"+p+" ":"riscou ")+CATS[r.casa].nome,"p");
  desenha();
  await espera(1100);if(f!==ficha)return;
  J.dados=[0,0,0,0,0];J.guard=[false,false,false,false,false];CENA.dadosDele=null;
  confere();
}

/* ---------- a conta da bomba ---------- */
async function confere(){
  var f=ficha;
  var d=dif(),L=limite(),perde=J.eu.tot<J.ele.tot?"eu":"ele";
  if(d>L){                                       // estourou em quem está atrás
    if(perde==="eu"){giraBomba();await espera(800);if(f!==ficha)return}
    explode(perde);return;
  }
  J.rod++;
  if(J.rod>=RODADAS){fim(J.eu.tot===J.ele.tot?"empate":(J.eu.tot>J.ele.tot?"eu":"ele"),false);return}
  J.vez="eu";vendo="eu";giraBomba();J.nova=null;ocupado=false;desenha();
}
function explode(quem){
  var p=posBomba();CENA.boom={x:p.x,y:p.y,t0:performance.now()};CENA.morto=quem;
  somBoom();treme("treme");if(efeitosOk()){var fl=$("flash");fl.classList.remove("on");void fl.offsetWidth;fl.classList.add("on")}
  var f=ficha;setTimeout(function(){if(f===ficha)fim(quem==="eu"?"ele":"eu",true)},1500);
}
function fim(vence,bomba){
  J.fim=vence;ocupado=true;vendo="eu";desenha();
  var t=vence==="eu"?(bomba?"BUM!":"ESCAPOU"):vence==="ele"?(bomba?"BUM!":"NÃO DEU"):"EMPATE",
      s=vence==="eu"?(bomba?"A bomba estourou do lado de "+nomeR()+". Você abriu mais de "+limite()+" pontos de diferença.":"As "+RODADAS+" rodadas acabaram e você estava na frente."):
        vence==="ele"?(bomba?"A bomba estourou na sua mão. "+nomeR()+" abriu mais de "+limite()+" pontos de diferença.":"As "+RODADAS+" rodadas acabaram e "+nomeR()+" estava na frente."):"As "+RODADAS+" rodadas acabaram empatadas. A bomba falhou.";
  $("cx").innerHTML='<h2'+(vence==="eu"?' class="bom"':'')+'>'+t+'</h2><p>'+s+'</p><p class="placar">VOCÊ '+J.eu.tot+' × '+J.ele.tot+' '+nomeR().toUpperCase()+'</p><p>Rodada '+Math.min(J.rod+1,RODADAS)+' de '+RODADAS+'.</p><button type="button" id="de-novo">'+(CFG.aoFim?"CONTINUAR":"DE NOVO")+'</button>';
  $("tela").hidden=false;
  $("de-novo").onclick=CFG.aoFim?function(){var cb=CFG.aoFim,res={vence:vence==="eu",bomba:bomba,eu:J.eu.tot,ele:J.ele.tot,rod:Math.min(J.rod+1,RODADAS)};fechar();cb(res)}:novo;
}
function regras(){
  $("cx").innerHTML='<h2 class="bom">'+(CFG.aoFim?"DUELO":"MODO X1")+'</h2><ul><li>Cada um tem a sua cartela. Você joga, dá o tapa e a bomba gira para ele.</li><li>Depois que os dois jogam, a bomba confere a <b>diferença de pontos</b>. Passou do limite, estoura em quem está atrás.</li><li>O limite começa em <b>'+LIMITES[0]+'</b> e cai a cada rodada, até <b>'+LIMITES[RODADAS-1]+'</b>. O pavio encurta junto.</li><li>São <b>'+RODADAS+' rodadas</b>. Se a bomba não estourar, escapa quem estiver na frente; empate não salva ninguém.</li>'+(CFG.forca?'<li>'+nomeR()+' joga com <b>+'+Math.round(CFG.forca*100)+'%</b> nos pontos.</li>':'')+(CFG.pontosEu?'<li>As suas relíquias da noitada valem no duelo.</li>':'')+'<li>Jogada especial num lance com os 5 dados rolados juntos é de boca: +5 (General vale 100).</li></ul><button type="button" id="ok">VOLTAR</button>';
  $("tela").hidden=false;$("ok").onclick=function(){$("tela").hidden=true};
}

/* ---------- eventos ---------- */
$("btn-rolar").addEventListener("click",rolar);
$("dados").addEventListener("click",function(e){var b=e.target.closest("[data-i]");if(!b||J.vez!=="eu"||ocupado)return;var i=+b.getAttribute("data-i");J.guard[i]=!J.guard[i];somTique();desenhaDados()});
$("cartela").addEventListener("click",function(e){var b=e.target.closest("[data-c]");if(b)anotar(+b.getAttribute("data-c"))});
$("placas").addEventListener("click",function(e){var b=e.target.closest("[data-v]");if(!b||J.vez!=="eu")return;vendo=b.getAttribute("data-v");desenhaPlacas();desenhaCartela()});
$("btn-copo").addEventListener("click",rolar);
$("btn-regras").addEventListener("click",regras);
$("btn-sair").addEventListener("click",function(){var cb=CFG.aoSair;fechar();if(cb)cb()});
// abrir(cfg): cfg = {tag (texto ao lado da placa), rodadas, limites, look, nome, pensa, forca, pontosEu(id,dados,boca), aoFim(res), aoSair()}; sem cfg = duelo avulso padrão
function abrir(cfg){
  cfg=cfg||{};CFG={look:cfg.look||0,nome:cfg.nome||"Rival",pensa:cfg.pensa==null?1:cfg.pensa,forca:cfg.forca||0,pontosEu:cfg.pontosEu||null,aoFim:cfg.aoFim||null,aoSair:cfg.aoSair||null};
  RODADAS=cfg.rodadas||8;LIMITES=cfg.limites||[60,55,50,45,40,35,30,25];
  $("tag-fase").textContent=cfg.tag||"X1";
  host.hidden=false;X1.prepara();tema();novo();if(!rodando){rodando=true;CENA.ult=0;requestAnimationFrame(desenhaCena)}}
function fechar(){ficha++;rodando=false;host.hidden=true}
return {abrir:abrir,fechar:fechar,pintaVazia:pintaVazia};
})(audio,fxOk);

pintaPano();pintaEnfeites();faixaInicia();
var hot=window.claude&&window.claude.hot;
if(hot&&hot.snapshot)hot.snapshot(function(){if(R)S.run=R;else delete S.run;return S});
if(hot&&hot.ready)hot.ready(start);else start((hot&&hot.data)||{});
})();
