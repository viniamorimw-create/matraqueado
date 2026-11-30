const X1=require("./x1core.js");
const rnd=()=>1+Math.floor(Math.random()*6);
function partida(){ // devolve o acumulado por rodada de um jogador (8 rodadas)
  let mask=1023,tot=0,out=[];
  for(let rd=0;rd<8;rd++){
    const alpha=0.6*(7-rd)/9;let d=[rnd(),rnd(),rnd(),rnd(),rnd()],boca=true,rest=2,r;
    for(;;){r=X1.decide(mask,d,boca,rest,alpha);if(r.fica){for(let i=0;i<5;i++)if(!r.fica[i])d[i]=rnd();boca=false;rest--}else break}
    tot+=X1.pontos(r.casa,d,boca);mask&=~(1<<r.casa);out.push(tot);
  }
  return out;
}
const N=6000,A=[],B=[];for(let i=0;i<N;i++){A.push(partida());B.push(partida())}
console.log("média por rodada acumulada:",A[0].map((_,r)=>(A.reduce((s,x)=>s+x[r],0)/N).toFixed(0)).join(" "));
console.log("diferença absoluta média por rodada:",A[0].map((_,r)=>(A.reduce((s,x,i)=>s+Math.abs(x[r]-B[i][r]),0)/N).toFixed(0)).join(" "));
const curvas={"60 fixo":[60,60,60,60,60,60,60,60],"60→25 (−5)":[60,55,50,45,40,35,30,25],"60→18 (−6)":[60,54,48,42,36,30,24,18],"60→11 (−7)":[60,53,46,39,32,25,18,11],"60,50,42,35,29,24,20,16":[60,50,42,35,29,24,20,16]};
for(const nome in curvas){const L=curvas[nome],por=[0,0,0,0,0,0,0,0];let ex=0;
  for(let i=0;i<N;i++){for(let r=0;r<8;r++){if(Math.abs(A[i][r]-B[i][r])>L[r]){ex++;por[r]++;break}}}
  console.log(nome.padEnd(26),"estoura em",(100*ex/N).toFixed(0)+"% | por rodada:",por.map(x=>(100*x/N).toFixed(0)+"%").join(" "));
}
