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

var PATAS_ARTE={"capivara": [{"src": "assets/patas/capivara_fechada.png?f9521e95", "w": 197, "h": 68}, {"src": "assets/patas/capivara_aberta.png?1dc0ac62", "w": 211, "h": 75}], "tamandua": [{"src": "assets/patas/tamandua_fechada.png?3152cc6b", "w": 189, "h": 68}, {"src": "assets/patas/tamandua_aberta.png?55968ed4", "w": 201, "h": 74}], "arara": [{"src": "assets/patas/arara_fechada.png?2d3c7a11", "w": 177, "h": 68}, {"src": "assets/patas/arara_aberta.png?d1f6a055", "w": 191, "h": 72}], "lobo": [{"src": "assets/patas/lobo_fechada.png?372a344a", "w": 175, "h": 68}, {"src": "assets/patas/lobo_aberta.png?9bc39bb8", "w": 188, "h": 73}], "onca": [{"src": "assets/patas/onca_fechada.png?c378cc48", "w": 175, "h": 68}, {"src": "assets/patas/onca_aberta.png?b06556a9", "w": 190, "h": 73}], "purim": [{"src": "assets/patas/purim_fechada.png?4c659b36", "w": 159, "h": 68}, {"src": "assets/patas/purim_aberta.png?5835b592", "w": 166, "h": 81}]},PATAS_IMG={};
Object.keys(PATAS_ARTE).forEach(function(k){PATAS_IMG[k]=PATAS_ARTE[k].map(function(a){var im=new Image();im.src=a.src;return im})});
function pintaPataPerso(c,d,aberta){
  var id=(typeof R!=="undefined"&&R&&R.perso)||(function(){try{return localStorage.getItem("matraq-perso-ult")}catch(e){return null}})()||"purim";
  var q=PATAS_IMG[id]||PATAS_IMG.capivara,a=PATAS_ARTE[id]||PATAS_ARTE.capivara,k=aberta?1:0,im=q[k],m=a[k];
  if(!im||!im.complete||!im.naturalWidth)return false;
  var w=m.w/4,h=m.h/4,fx=w-h*.55,fy=h*.5;     // centro do punho dentro do sprite
  c.save();c.imageSmoothingEnabled=false;c.translate(39-d,40+d);c.rotate(-.72);c.drawImage(im,-fx,-fy,w,h);c.restore();
  return true}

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
  var W=src.width,H=src.height,cx=PIV.x*W/AW,cy=PIV.y*H/AH,a=deg*Math.PI/180,cs=Math.cos(a),sn=Math.sin(a);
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
  var br=$("copo").getBoundingClientRect(),kx=br.width/26,ky=br.height/28;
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
  P.mao=acelera((t-p.maoSai)/T.maoSai);P.aberta=1;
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
  if(!copoBase){copoBase=document.createElement("canvas");copoBase.width=104;copoBase.height=112;copoBase.getContext("2d").drawImage($("copo"),0,0)}
  if(!srcAtor){srcAtor=document.createElement("canvas");srcAtor.width=AW*4;srcAtor.height=AH*4}
  $("copo").style.visibility="hidden";           // o copo parado dá lugar ao copo animado
}
function escondeAtor(){$("ator").style.display="none";$("copo").style.visibility=""}
function desenhaAtor(P,g){
  var c=srcAtor.getContext("2d",{willReadFrequently:true});
  c.clearRect(0,0,AW*4,AH*4);
  c.drawImage(copoBase,AO.x*4,AO.y*4);
  if(P.mao<1){c.save();c.scale(4,4);if(!pintaPataPerso(c,Math.round(P.mao*44),P.aberta))pintaMao(c,Math.round(P.mao*44));c.restore()}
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

