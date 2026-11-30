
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
