const X1=require("./x1core_novo.js"),D=require("./dados_sim.json");const rnd=()=>1+Math.floor(Math.random()*6);
const PRECO=D.PRECO,E3=D.E3,LE=[0,0,0,.001,.003,.008,.022,.047,.091,.144];
const RODADAS=[3,6,8,10,0,3,6,8,10,0,4,7,10,0,0],INI={1:1,6:1,11:1},SLOT={2:1,4:1,7:1,9:1,12:1,13:1},AJ=[1,1.1,1.1,1.1,1,.85,1,1,1.1,1,.85,1,1.05,1,1];
const DU={5:[6,60,0],10:[8,60,.3],14:[8,55,.35],15:[10,50,.5]};
// bênçãos que a simulação sabe aplicar (as outras ficam fora da caça-níquel aqui)
const BEN={as3:"c",x2_u2:"c",nb1:"c",gor5:"c",x2_u3:"i",x2_full:"i",x2_u4:"i",consol:"i",gor10:"i",nb2:"i",gen75:"i",full25:"r",x2_u5:"r",x2_general:"r",x2_seq:"r",x2_u6:"r",gor15:"r",x2_quadra:"l",nb3:"l"};
const PTS={pt10:["c",10],pt20:["i",20],pt35:["r",35]};
const PESOS=process.env.NOVO?[{c:.60,i:.30,r:.09,l:.01},{c:.35,i:.40,r:.20,l:.05},{c:.15,i:.40,r:.33,l:.12}]:[{c:.55,i:.30,r:.12,l:.03},{c:.25,i:.40,r:.27,l:.08},{c:.05,i:.30,r:.40,l:.25}];
const TAXA=+(process.env.TAXA||.7),GJ=process.env.NOVO?[3,5,10]:[5,10,20],GANHO=!!process.env.GANHO,DUN=process.env.NOVO?[1,0]:[2,1];
function mods(rel){const m={mult:{},boca:0,gor:0,gen:50,genB:100,full:15,cons:false};
 const x2={x2_u2:1,x2_u3:2,x2_u4:3,x2_u5:4,x2_u6:5,x2_full:6,x2_seq:7,x2_quadra:8,x2_general:9};
 rel.forEach(id=>{if(id in x2)m.mult[x2[id]]=2;if(id==="as3")m.mult[0]=3;if(id==="nb1")m.boca+=.25;if(id==="nb2")m.boca+=.4;if(id==="nb3")m.boca+=.6;
  if(id==="gor5")m.gor+=.05;if(id==="gor10")m.gor+=.1;if(id==="gor15")m.gor+=.15;if(id==="gen75"){m.gen=75;m.genB=150}if(id==="full25")m.full=25;if(id==="consol")m.cons=true});return m}
function pontos(c,d,b,m){let p=X1.pontos(c,d,b);if(!p)return m.cons?5:0;
 if(c===6)p=m.full+(b?5:0);if(c===9)p=b?m.genB:m.gen;p*=(m.mult[c]||1);if(b&&c>5)p=Math.round(p*(1+m.boca));return p}
function rodada(mask,rd,m){const alpha=0.6*(9-rd)/9;let d=[rnd(),rnd(),rnd(),rnd(),rnd()],b=true,rest=2,r;
 for(;;){r=X1.decide(mask,d,b,rest,alpha);if(r.fica){for(let j=0;j<5;j++)if(!r.fica[j])d[j]=rnd();b=false;rest--}else break}
 return {casa:r.casa,p:pontos(r.casa,d,b,m)}}
const esp=n=>n>0?E3[n-1]+10*LE[n-1]:0;
function meta(f,rel){const k=RODADAS[f-1];let pw=0;rel.forEach(id=>{if(PRECO[id])pw+=PRECO[id][k-1]});
 return Math.max(5,Math.round((((.5+.5*(f-1)/14)*esp(k)+TAXA*pw)*AJ[f-1])/5)*5)}
function slot(niv,rel){const w=PESOS[niv],ofs=[];const pool={c:[],i:[],r:[],l:[]};
 for(const id in BEN)if(!rel.includes(id))pool[BEN[id]].push(id);for(const id in PTS)pool[PTS[id][0]].push(id);
 for(let k=0;k<3;k++){let x=Math.random(),r="c";for(const q of ["c","i","r","l"]){if(x<w[q]){r=q;break}x-=w[q]}
  const op=pool[r].filter(id=>!ofs.includes(id));if(op.length)ofs.push(op[Math.floor(Math.random()*op.length)])}
 // escolhe a bênção de maior valor (PRECO no fim do bloco); sem bênção, pega os pontos
 let best=null,bv=-1;ofs.forEach(id=>{const v=BEN[id]?PRECO[id][9]:-1;if(v>bv){bv=v;best=id}});
 if(best&&BEN[best])return {rel:best};const pt=ofs.filter(id=>PTS[id]).sort((a,b)=>PTS[b][1]-PTS[a][1])[0];return pt?{pts:PTS[pt][1]}:{}}
let prevAl=0,prevPts=0;function run(){let rel=[],mask=1023,t=0,rd=0,cred=0,credProx=0,m=mods(rel);
 for(let f=1;f<=15;f++){
  if(DU[f]){const [R,l0,fo]=DU[f];let me=1023,mr=1023,te=0,tr=0,res=null,bomba=false;const mm=mods(rel);
   for(let r=0;r<R&&!res;r++){const a=rodada(me,r,mm);te+=Math.round(a.p*(1+mm.gor));me&=~(1<<a.casa);const b=rodada(mr,r,mods([]));tr+=Math.round(b.p*(1+fo));mr&=~(1<<b.casa);
    const L=l0+(25-l0)*Math.min(r,R-1)/(R-1);if(Math.abs(te-tr)>L){res=te>tr?"eu":"ele";bomba=true}}
   if(!res)res=te>tr?"eu":"ele";if(res!=="eu")return f;
   if(f<15){const s=slot(bomba?DUN[0]+1:DUN[1]+1>2?2:DUN[1]+1,rel);if(s.rel)rel.push(s.rel);if(s.pts)credProx+=s.pts}continue}
  let alAnt=0,ptsAnt=0;if(INI[f]){mask=1023;t=0;rd=0;cred=credProx;prevAl=0;prevPts=0}else cred+=credProx;credProx=0;m=mods(rel);alAnt=prevAl;ptsAnt=Math.round(t*(1+m.gor))+cred;
  for(;rd<RODADAS[f-1];rd++){const r=rodada(mask,rd,m);t+=r.p;mask&=~(1<<r.casa)}
  const pts=Math.round(t*(1+m.gor))+cred,al=meta(f,rel);if(pts<al)return f;
  let niv;if(GANHO){const g=pts-ptsAnt,need=Math.max(1,al-Math.max(alAnt,ptsAnt));niv=pts<al?0:(g>=1.4*(al-alAnt)?2:g>=1.2*(al-alAnt)?1:0)}else niv=pts>=Math.ceil(al*1.4)?2:pts>=Math.ceil(al*1.2)?1:0;prevAl=al;
  if(SLOT[f]){const s=slot(niv,rel);if(s.rel)rel.push(s.rel);if(s.pts)credProx+=s.pts}else credProx+=GJ[niv];
 }return 16}
const N=+process.argv[2]||3000,morre=new Array(17).fill(0);for(let i=0;i<N;i++)morre[run()]++;
let vivos=N;for(let f=1;f<=15;f++){const p=vivos?100*(1-morre[f]/vivos):0;console.log("fase "+f+(DU[f]?" (duelo)":"")+": passa "+p.toFixed(0)+"% | chegam "+(100*vivos/N).toFixed(1)+"%");vivos-=morre[f]}
console.log("vence a noitada: "+(100*morre[16]/N).toFixed(1)+"%");
