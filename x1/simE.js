function sim(mod,lances,N){const X1=require(mod);const rnd=()=>1+Math.floor(Math.random()*6);const acc=new Array(10).fill(0);
 for(let i=0;i<N;i++){let mask=1023,t=0;for(let rd=0;rd<10;rd++){const alpha=0.6*(9-rd)/9;let d=[rnd(),rnd(),rnd(),rnd(),rnd()],b=true,rest=lances-1,r;
  for(;;){r=X1.decide(mask,d,b,rest,alpha);if(r.fica){for(let j=0;j<5;j++)if(!r.fica[j])d[j]=rnd();b=false;rest--}else break}
  t+=X1.pontos(r.casa,d,b);mask&=~(1<<r.casa);acc[rd]+=t}}
 return acc.map(x=>x/N)}
const N=20000,out={};
for(const L of [3]){const a=sim("./x1core.js",L,N),b=sim("./x1core_novo.js",L,N);out[L]=a.map((x,k)=>b[k]/x)}
console.log(JSON.stringify(Object.fromEntries(Object.entries(out).map(([k,v])=>[k,v.map(x=>+x.toFixed(4))]))));
