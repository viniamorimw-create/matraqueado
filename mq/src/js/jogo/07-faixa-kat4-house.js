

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
