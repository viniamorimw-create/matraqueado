const X1=require("./x1core_novo.js");const rnd=()=>1+Math.floor(Math.random()*6);
const N=20000,soma=new Array(10).fill(0),zero=new Array(10).fill(0),boca=new Array(10).fill(0);let tot=0;
for(let i=0;i<N;i++){let mask=1023;
  for(let rd=0;rd<10;rd++){const alpha=0.6*(9-rd)/9;let d=[rnd(),rnd(),rnd(),rnd(),rnd()],b=true,rest=2,r;
    for(;;){r=X1.decide(mask,d,b,rest,alpha);if(r.fica){for(let j=0;j<5;j++)if(!r.fica[j])d[j]=rnd();b=false;rest--}else break}
    const p=X1.pontos(r.casa,d,b);soma[r.casa]+=p;tot+=p;if(!p)zero[r.casa]++;if(b&&p&&r.casa>5)boca[r.casa]++;mask&=~(1<<r.casa)}}
const nomes=["Ás","Duque","Terno","Quadra","Quina","Sena","Full","Seguida","Quadrada","General"];
nomes.forEach((n,k)=>console.log(n.padEnd(9),"média",(soma[k]/N).toFixed(1).padStart(5),"| riscada",(100*zero[k]/N).toFixed(0).padStart(3)+"%","| de boca",(100*boca[k]/N).toFixed(1)+"%"));
console.log("total médio",(tot/N).toFixed(1));
