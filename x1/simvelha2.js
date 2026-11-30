const X1=require("./x1core.js");
const rnd=()=>1+Math.floor(Math.random()*6);
const ORD=[0,6,3,1,7,4,2,8,5];
const LIN=[[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7],[2,5,8],[0,4,8],[2,4,6]];
function vale(ci,p,regra){if(!(p>0))return false;if(regra==="tres"&&ci<6)return p>=3*(ci+1);return true}
function bloco(regra){let mask=1023,sc={};
  for(let rd=0;rd<10;rd++){const alpha=0.6*(9-rd)/9;let d=[rnd(),rnd(),rnd(),rnd(),rnd()],boca=true,rest=2,r;
    for(;;){r=X1.decide(mask,d,boca,rest,alpha);if(r.fica){for(let i=0;i<5;i++)if(!r.fica[i])d[i]=rnd();boca=false;rest--}else break}
    sc[r.casa]=X1.pontos(r.casa,d,boca);mask&=~(1<<r.casa)}
  return LIN.filter(l=>l.every(p=>vale(ORD[p],sc[ORD[p]],regra))).length}
for(const regra of ["qualquer","tres"]){let t=0;const N=4000;for(let i=0;i<N;i++)t+=bloco(regra);console.log(regra,(t/N).toFixed(2),"linhas/bloco")}
