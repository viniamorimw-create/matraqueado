const X1=require("./x1core.js");
const rnd=()=>1+Math.floor(Math.random()*6);
const ORD=[0,6,3,1,7,4,2,8,5]; // ci por posição na grade
const LIN=[[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7],[2,5,8],[0,4,8],[2,4,6]];
function linhas(sc){return LIN.filter(l=>l.every(p=>sc[ORD[p]]>0)).length}
function bloco(K){ // joga 10 rodadas, registra linhas e pontos acumulados nos marcos K
  let mask=1023,tot=0,sc={},out={};
  for(let rd=0;rd<10;rd++){
    const alpha=0.6*(9-rd)/9;let d=[rnd(),rnd(),rnd(),rnd(),rnd()],boca=true,rest=2,r;
    for(;;){r=X1.decide(mask,d,boca,rest,alpha);if(r.fica){for(let i=0;i<5;i++)if(!r.fica[i])d[i]=rnd();boca=false;rest--}else break}
    const p=X1.pontos(r.casa,d,boca);tot+=p;sc[r.casa]=p;mask&=~(1<<r.casa);
    if(K.includes(rd+1))out[rd+1]={tot,lin:linhas(sc)};
  }
  return out;
}
const N=5000,K=[1,2,3,4,5,6,7,8,9,10],acc={};K.forEach(k=>acc[k]={t:0,l:0});
for(let i=0;i<N;i++){const o=bloco(K);K.forEach(k=>{acc[k].t+=o[k].tot;acc[k].l+=o[k].lin})}
console.log(K.map(k=>k+": pts "+(acc[k].t/N).toFixed(1)+" linhas "+(acc[k].l/N).toFixed(2)).join("\n"));
