const X1=require("./x1core.js");
const rnd=()=>1+Math.floor(Math.random()*6);
const ORD=[0,6,3,1,7,4,2,8,5];
const LIN=[[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7],[2,5,8],[0,4,8],[2,4,6]];
const N=20000,acc=new Array(10).fill(0),porLinha=new Array(8).fill(0);
for(let i=0;i<N;i++){let mask=1023,ch={};
  for(let rd=0;rd<10;rd++){const alpha=0.6*(9-rd)/9;let d=[rnd(),rnd(),rnd(),rnd(),rnd()],boca=true,rest=2,r;
    for(;;){r=X1.decide(mask,d,boca,rest,alpha);if(r.fica){for(let j=0;j<5;j++)if(!r.fica[j])d[j]=rnd();boca=false;rest--}else break}
    const p=X1.pontos(r.casa,d,boca);ch[r.casa]=r.casa<6?d.filter(v=>v===r.casa+1).length===5:(r.casa<9&&p>0);mask&=~(1<<r.casa);
    acc[rd]+=LIN.filter(l=>l.every(q=>ch[ORD[q]])).length}
  LIN.forEach((l,k)=>{if(l.every(q=>ch[ORD[q]]))porLinha[k]++})}
console.log("linhas por k:",acc.map(x=>(x/N).toFixed(3)).join(","));
console.log("por linha (% dos blocos):",porLinha.map(x=>(100*x/N).toFixed(2)).join(" "));
