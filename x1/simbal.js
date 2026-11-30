const X1=require("./x1core_novo.js");const rnd=()=>1+Math.floor(Math.random()*6);
function rodada(mask,rd,ch){const alpha=0.6*(9-rd)/9;let d=[rnd(),rnd(),rnd(),rnd(),rnd()],b=true,rest=2,r;
  for(;;){r=X1.decide(mask,d,b,rest,alpha);if(r.fica){for(let j=0;j<5;j++)if(!r.fica[j])d[j]=rnd();b=false;rest--}else break}
  const p=X1.pontos(r.casa,d,b);if(ch)ch[r.casa]=r.casa<6?d.filter(v=>v===r.casa+1).length===5:p>0;return {casa:r.casa,p}}
const ORD=[0,6,3,1,7,4,2,8,5,9],LIN=[[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7,9],[2,5,8],[0,4,8],[2,4,6]];
function vel(ch){return 10*LIN.filter(l=>l.every(q=>ch[ORD[q]])).length}
// metas (sem relíquias e sem maldição), igual ao jogo
const E3=[17.6,34.3,49.8,64.4,77.6,89.5,100.2,109.5,117.0,122.0],LE=[0,0,0,.001,.003,.008,.022,.047,.091,.144];
const RODADAS=[3,6,8,10,0,3,6,8,10,0,4,7,10,0,0],AJ=[1.15,1.1,1.1,1.1,1,1,1,1,1,1,1,1,.95,1,1],F1=.5,F10=1;
const esp=n=>n>0?E3[n-1]+10*LE[n-1]:0;
const meta=f=>Math.max(5,Math.round(((F1+(F10-F1)*(f-1)/14)*esp(RODADAS[f-1])*AJ[f-1])/5)*5);
const N=6000,blocos=[[1,2,3,4],[6,7,8,9],[11,12,13]];
for(const bl of blocos){const passa=bl.map(()=>0),pts=bl.map(()=>0);let viva=bl.map(()=>0);
  for(let i=0;i<N;i++){let mask=1023,t=0,ch={},rd=0,vivo=true;
    bl.forEach((f,j)=>{for(;rd<RODADAS[f-1];rd++){const r=rodada(mask,rd,ch);t+=r.p;mask&=~(1<<r.casa)}const tt=t+vel(ch);pts[j]+=tt;if(vivo&&tt>=meta(f)){passa[j]++}else vivo=false})}
  console.log(bl.map((f,j)=>"fase "+f+": meta "+meta(f)+", média "+(pts[j]/N).toFixed(0)+", chega viva "+(100*passa[j]/N).toFixed(0)+"%").join("\n"))}
// duelos: mesmo cérebro dos dois lados; rival ganha ×(1+forca); bomba com limite caindo até 25 e último tapa
const DU={5:[6,60,0],10:[8,60,.2],14:[8,55,.2],15:[10,50,.35]};
for(const f in DU){const [R,l0,fo]=DU[f];let ganha=0;
  for(let i=0;i<N;i++){let me=1023,mr=1023,te=0,tr=0,res=null;
    for(let rd=0;rd<R&&!res;rd++){let a=rodada(me,rd);te+=a.p;me&=~(1<<a.casa);let b=rodada(mr,rd);tr+=Math.round(b.p*(1+fo));mr&=~(1<<b.casa);
      const L=l0+(25-l0)*Math.min(rd,R-1)/(R-1);if(Math.abs(te-tr)>L)res=te>tr?"eu":"ele"}
    if(!res)res=te>tr?"eu":"ele";if(res==="eu")ganha++}
  console.log("duelo fase "+f+": você vence "+(100*ganha/N).toFixed(0)+"%")}
