// Simulação da noitada inteira (nov/2026): blocos, metas com maldições, jogo da velha, caça-níquel com bênçãos e pontos,
// gorjeta, duelos com último tapa e os poderes (coruja: previsão; guaxinim: mão leve; Black Cat: previsão, mão leve e casa trancada).
// Perfis de jogador: forte (pensa nas próximas rodadas e não erra), medio (só pensa na rodada e erra 25% das decisões de guardar), fraco (erra 50%).
// Uso: node simrun4.js N perfil   (perfil = forte | medio | fraco)
const X1=require("./x1core_novo.js"),D=require("./dados_sim.json");const rnd=()=>1+Math.floor(Math.random()*6);
const PRECO=D.PRECO,E3=D.E3,LE=[0,0,0,.001,.003,.008,.022,.047,.091,.144];
const RODADAS=[3,6,8,10,0,3,6,8,10,0,4,7,10,0,0],INI={1:1,6:1,11:1},SLOT={2:1,4:1,7:1,9:1,12:1,13:1},AJ=[1,1.1,1.1,1.1,1,.85,1,1,1.1,1,.85,1,1.05,1,1];
const DU={5:{R:6,l0:60,fo:0,pod:0},10:{R:8,l0:60,fo:.3,pod:2},14:{R:8,l0:55,fo:.35,pod:1},15:{R:10,l0:50,fo:.5,pod:4}};
const BEN={as3:"c",x2_u2:"c",nb1:"c",gor5:"c",x2_u3:"i",x2_full:"i",x2_u4:"i",consol:"i",gor10:"i",nb2:"i",gen75:"i",full25:"r",x2_u5:"r",x2_general:"r",x2_seq:"r",x2_u6:"r",gor15:"r",x2_quadra:"l",nb3:"l"};
const PTS={pt10:["c",10],pt20:["i",20],pt35:["r",35]},PESOS=[{c:.60,i:.30,r:.09,l:.01},{c:.35,i:.40,r:.20,l:.05},{c:.15,i:.40,r:.33,l:.12}];
const TAXA=1,GJ=[3,5,10],COMP=.6,ORDEM=[0,6,3,1,7,4,2,8,5,9],LINHAS=[[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7,9],[2,5,8],[0,4,8],[2,4,6]];
const MALD={imposto:.15,mao3:[.03,.03,.03,.03,.03,.04,.05,.06,.065,.07],casa:[.075,.075,.075,.08,.085,.09,.095,.105,.11,.11],pedagio:[0,0,0,0,0,.005,.015,.035,.07,.13],seca:.015,neblina:0};
const PERFIL=process.argv[3]||"medio",ERRO={forte:0,medio:.25,fraco:.5}[PERFIL],PENSA=PERFIL==="forte"?1:0;
function mods(rel){const m={mult:{},boca:0,gor:0,gen:50,genB:100,full:15,cons:false};const x2={x2_u2:1,x2_u3:2,x2_u4:3,x2_u5:4,x2_u6:5,x2_full:6,x2_seq:7,x2_quadra:8,x2_general:9};
 rel.forEach(id=>{if(id in x2)m.mult[x2[id]]=2;if(id==="as3")m.mult[0]=3;if(id==="nb1")m.boca+=.25;if(id==="nb2")m.boca+=.4;if(id==="nb3")m.boca+=.6;
  if(id==="gor5")m.gor+=.05;if(id==="gor10")m.gor+=.1;if(id==="gor15")m.gor+=.15;if(id==="gen75"){m.gen=75;m.genB=150}if(id==="full25")m.full=25;if(id==="consol")m.cons=true});return m}
function pontos(c,d,b,m,seca){let p=X1.pontos(c,d,seca?false:b);if(!p)return m.cons?5:0;if(c===6)p=m.full+(b&&!seca?5:0);if(c===9)p=b&&!seca?m.genB:m.gen;p*=(m.mult[c]||1);if(b&&!seca&&c>5)p=Math.round(p*(1+m.boca));return p}
function maoRuim(){for(let t=0;t<200;t++){const d=[0,0,0,0,0].map(()=>1+Math.floor(Math.random()*(t<100?4:6)));const c={};d.forEach(v=>c[v]=(c[v]||0)+1);
 if(Math.max(...Object.values(c))<=2&&d.reduce((a,b)=>a+b)<=14&&![6,7,8,9].some(k=>X1.pontos(k,d,true)))return d}return [1,1,2,3,6]}
function ingenuo(d){const c={};d.forEach(v=>c[v]=(c[v]||0)+1);let best=0,bv=0;for(const v in c)if(c[v]>bv||(c[v]===bv&&+v>best)){bv=c[v];best=+v}return d.map(v=>bv>=2?v===best:v>=5)}   // guarda a face mais repetida
// uma rodada: op = {forte, prev, olho, bloq (casas bloqueadas), mao3, seca}
function rodada(mask,rd,m,op){op=op||{};const forte=op.forte!==undefined?op.forte:false;const alpha=(forte?.6:0)*(9-rd)/9;let mk=mask;(op.bloq||[]).forEach(c=>{if(mk&~(1<<c))mk&=~(1<<c)});
 let d=op.prev?maoRuim():[rnd(),rnd(),rnd(),rnd(),rnd()],b=true,rest=2,r,olho=op.olho;
 for(;;){r=X1.decide(mk,d,b,rest,alpha);if(r.fica&&!op.ia&&Math.random()<ERRO)r={fica:ingenuo(d)};
  if(!r.fica||rest===0)break;let f=r.fica.slice();
  if(op.mao3){let n=0;f=f.map((x,j)=>x&&++n<=3)}
  if(olho&&f.some(x=>x)){let bj=-1;for(let j=0;j<5;j++)if(f[j]&&(bj<0||d[j]>d[bj]))bj=j;f[bj]=false;olho=false}
  for(let j=0;j<5;j++)if(!f[j])d[j]=rnd();b=false;rest--}
 if(r.fica)r=X1.decide(mk,d,b,0,alpha);
 return {casa:r.casa,p:pontos(r.casa,d,b,m,op.seca),d:d}}
function marca(ch,c,p,d){if(p>0&&(c>5||d.every(v=>v===c+1)))ch[c]=1;const k=ORDEM.indexOf(c);if(!ch[c])return 0;return 10*LINHAS.filter(l=>l.includes(k)&&l.every(j=>ch[ORDEM[j]])).length}
const esp=n=>n>0?E3[n-1]+10*LE[n-1]:0;
function slot(niv,rel){const w=PESOS[niv],ofs=[],pool={c:[],i:[],r:[],l:[]};for(const id in BEN)if(!rel.includes(id))pool[BEN[id]].push(id);for(const id in PTS)pool[PTS[id][0]].push(id);
 for(let k=0;k<3;k++){let x=Math.random(),r="c";for(const q of ["c","i","r","l"]){if(x<w[q]){r=q;break}x-=w[q]}const o=pool[r].filter(id=>!ofs.includes(id));if(o.length)ofs.push(o[Math.floor(Math.random()*o.length)])}
 let best=null,bv=-1;ofs.forEach(id=>{const v=BEN[id]?PRECO[id][9]:-1;if(v>bv){bv=v;best=id}});if(best&&BEN[best])return {rel:best};const pt=ofs.filter(id=>PTS[id]).sort((a,b)=>PTS[b][1]-PTS[a][1])[0];return pt?{pts:PTS[pt][1]}:{}}
const ST={mald:{},duelo:{},venceBomba:0,ultTapa:0};
function run(){let rel=[],mask=1023,t=0,rd=0,cred=0,credProx=0,ch={},maldAnt=null,alAnt=0,ptsAnt=0;
 for(let f=1;f<=15;f++){
  if(DU[f]){const u=DU[f],mm=mods(rel);let me=1023,mr=1023,te=0,tr=0,res=null,bomba=false,che={},chr={};
   for(let r=0;r<u.R&&!res;r++){
    let op={forte:PENSA===1};
    if(u.pod===1||u.pod===2){const pr=r>0&&r<u.R-1&&(r===1||r===Math.round(u.R/2)||r===u.R-2);if(pr){if(u.pod===1)op.prev=true;else op.olho=true}}
    if(u.pod===4){const g={1:"prev",3:"olho",5:"tranca",7:"prev",8:"olho"}[r];if(g==="prev")op.prev=true;if(g==="olho")op.olho=true;
     if(g==="tranca"){const liv=ORDEM.filter(c=>me&(1<<c));if(liv.length>=3){const bons=liv.filter(c=>c>=5);const e=bons.length?bons:liv;op.bloq=[e[Math.floor(Math.random()*e.length)]]}}}
    const a=rodada(me,r,mm,op);te+=Math.round(a.p*(1+mm.gor))+marca(che,a.casa,a.p,a.d);me&=~(1<<a.casa);
    const b=rodada(mr,r,mods([]),{forte:true,ia:true});tr+=Math.round(b.p*(1+u.fo))+marca(chr,b.casa,b.p,b.d);mr&=~(1<<b.casa);
    const L=u.l0+(25-u.l0)*Math.min(r,u.R-1)/(u.R-1);if(Math.abs(te-tr)>L){res=te>tr?"eu":"ele";bomba=true}}
   if(!res){res=te>tr?"eu":"ele"}
   const sd=ST.duelo[f]||(ST.duelo[f]={j:0,v:0,bomba:0,dif:0});sd.j++;sd.dif+=te-tr;if(res==="eu"){sd.v++;if(bomba)sd.bomba++}
   if(res!=="eu")return f;
   if(f<15){const s=slot(bomba?1:0,rel);if(s.rel)rel.push(s.rel);if(s.pts)credProx+=s.pts}continue}
  if(INI[f]){mask=1023;t=0;rd=0;cred=credProx;ch={};alAnt=0;ptsAnt=0}else cred+=credProx;credProx=0;const m=mods(rel);
  const kAnt=rd,k=RODADAS[f-1],ptsIni=Math.round(t*(1+m.gor))+cred;
  // maldição
  let mald=null;if(f>=3){const ids=Object.keys(MALD).filter(id=>id!==maldAnt&&!(id==="casa"&&k>9)&&!(id==="pedagio"&&k<7));mald=ids[Math.floor(Math.random()*ids.length)]}maldAnt=mald;
  const custo=mald?(typeof MALD[mald]==="number"?MALD[mald]:MALD[mald][Math.max(0,k-kAnt-1)]):0;
  let bloq=[];if(mald==="casa"){const tr=[5,4,8,7,6].filter(c=>mask&(1<<c));if(tr.length)bloq=[tr[Math.floor(Math.random()*tr.length)]]}
  let ganho=0,ped=0;
  for(;rd<k;rd++){const r=rodada(mask,rd,m,{forte:PENSA===1,bloq:bloq,mao3:mald==="mao3",seca:mald==="seca"});let g=r.p+marca(ch,r.casa,r.p,r.d);if(r.p===0&&mald==="pedagio")ped+=10;ganho+=g;mask&=~(1<<r.casa)}
  if(mald==="imposto")ganho=Math.round(ganho*.85);t+=ganho-ped;
  const fa=.5+.5*(f-1)/14;let pw=0;rel.forEach(id=>{if(PRECO[id])pw+=PRECO[id][k-1]});
  let al=fa*esp(k)+TAXA*pw;al-=COMP*custo*fa*(esp(k)-esp(kAnt));al=Math.max(5,Math.round(al*AJ[f-1]/5)*5);
  const pts=Math.round(t*(1+m.gor))+cred;const sm=ST.mald[mald||"-"]||(ST.mald[mald||"-"]={j:0,p:0});sm.j++;
  if(pts<al)return f;sm.p++;
  const g=pts-ptsIni,precisa=Math.max(1,al-alAnt),niv=g>=1.4*precisa?2:g>=1.2*precisa?1:0;alAnt=al;
  if(SLOT[f]){const s=slot(niv,rel);if(s.rel)rel.push(s.rel);if(s.pts)credProx+=s.pts}else credProx+=GJ[niv];
 }return 16}
const N=+process.argv[2]||3000,morre=new Array(17).fill(0);for(let i=0;i<N;i++)morre[run()]++;
console.log("perfil: "+PERFIL+" ("+N+" noitadas)");let vivos=N;
for(let f=1;f<=15;f++){const p=vivos?100*(1-morre[f]/vivos):0;const s=ST.duelo[f];console.log("fase "+String(f).padStart(2)+(DU[f]?" duelo":" meta ")+": passa "+p.toFixed(0).padStart(3)+"% | chegam "+(100*vivos/N).toFixed(1)+"%"+(s?" | vitória por bomba "+(100*s.bomba/Math.max(1,s.v)).toFixed(0)+"% | dif média "+(s.dif/s.j).toFixed(0):""));vivos-=morre[f]}
console.log("vence a noitada: "+(100*morre[16]/N).toFixed(1)+"%");
console.log("passa com maldição: "+Object.entries(ST.mald).map(([k,v])=>k+" "+(100*v.p/v.j).toFixed(0)+"%").join(" | "));
