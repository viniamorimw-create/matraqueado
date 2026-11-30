const X1=require("./x1core_novo.js");const rnd=()=>1+Math.floor(Math.random()*6);
function rodada(mask,rd){const alpha=0.6*(9-rd)/9;let d=[rnd(),rnd(),rnd(),rnd(),rnd()],b=true,rest=2,r;
  for(;;){r=X1.decide(mask,d,b,rest,alpha);if(r.fica){for(let j=0;j<5;j++)if(!r.fica[j])d[j]=rnd();b=false;rest--}else break}
  return {casa:r.casa,p:X1.pontos(r.casa,d,b)}}
const E3=[17.6,34.3,49.8,64.4,77.6,89.5,100.2,109.5,117.0,122.0],LE=[0,0,0,.001,.003,.008,.022,.047,.091,.144];
const RODADAS=[3,6,8,10,0,3,6,8,10,0,4,7,10,0,0],AJ=[1.15,1.1,1.1,1.1,1,1,1,1,1,1,1,1,.95,1,1];
const esp=n=>n>0?E3[n-1]+10*LE[n-1]:0,meta=f=>Math.max(5,Math.round(((.5+.5*(f-1)/14)*esp(RODADAS[f-1])*AJ[f-1])/5)*5);
const N=6000,cort=[0,.1,.2,.3,.4,.5,.6];
for(const bl of [[1,2,3,4],[6,7,8,9],[11,12,13]]){const res={};bl.forEach(f=>res[f]=cort.map(()=>0));
 for(let i=0;i<N;i++){let mask=1023,t=0,rd=0;for(const f of bl){for(;rd<RODADAS[f-1];rd++){const r=rodada(mask,rd);t+=r.p;mask&=~(1<<r.casa)}const q=t/meta(f)-1;cort.forEach((c,k)=>{if(q>=c)res[f][k]++})}}
 for(const f of bl)if([2,4,7,9,12,13].includes(f))console.log("fase",f,"meta",meta(f),cort.map((c,k)=>"+"+Math.round(c*100)+"%: "+Math.round(100*res[f][k]/N)+"%").join("  "))}
