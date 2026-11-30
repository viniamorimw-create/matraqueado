// Simulação da noitada em 7 etapas (23/11/2026): 3 mesas (cartela inteira, 1 meta) + 4 duelos. Antes: simrun4 (15 fases).
// Simulação da noitada inteira (nov/2026): blocos, metas com maldições, jogo da velha, caça-níquel com bênçãos e pontos,
// gorjeta, duelos com último tapa e os poderes (coruja: previsão; guaxinim: mão leve; Black Cat: previsão, mão leve e casa trancada).
// Perfis de jogador: forte (pensa nas próximas rodadas e não erra), medio (só pensa na rodada e erra 25% das decisões de guardar), fraco (erra 50%).
// Uso: node simrun4.js N perfil   (perfil = forte | medio | fraco)
const X1=require("./x1core_novo.js"),D=require("./dados_sim.json");const rnd=()=>1+Math.floor(Math.random()*6);
const PRECO=D.PRECO,E3=D.E3,LE=[0,0,0,.001,.003,.008,.022,.047,.091,.144];
const CFG=eval("("+(process.env.CFG||"{}")+")");
const META=CFG.meta||[.62,.80,.95],BOMBA_X=CFG.bx||0;   // fração do esperado (jogador perfeito) por mesa; folga extra na bomba
const DU=CFG.du||{2:{R:6,l0:60,fo:0,pod:0},4:{R:8,l0:60,fo:.15,pod:2},6:{R:8,l0:55,fo:.25,pod:1},7:{R:10,l0:50,fo:.35,pod:4}};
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
 for(;;){r=X1.decide(mk,d,b,rest,alpha);if(r.fica&&Math.random()<(op.ia?(op.erro||0):ERRO))r={fica:ingenuo(d)};
  if(!r.fica||rest===0)break;let f=r.fica.slice();
  if(op.mao3){let n=0;f=f.map((x,j)=>x&&++n<=3)}
  if(olho&&f.some(x=>x)){let bj=-1;for(let j=0;j<5;j++)if(f[j]&&(bj<0||d[j]>d[bj]))bj=j;f[bj]=false;olho=false}
  for(let j=0;j<5;j++)if(!f[j])d[j]=rnd();b=false;rest--}
 if(r.fica)r=X1.decide(mk,d,b,0,alpha);
 let casa=r.casa;if(op.escolhe)casa=op.escolhe(mk,d,b,casa);
 return {casa:casa,p:pontos(casa,d,b,m,op.seca),d:d}}
function marca(ch,c,p,d){if(p>0&&(c>5||d.every(v=>v===c+1)))ch[c]=1;const k=ORDEM.indexOf(c);if(!ch[c])return 0;return 10*LINHAS.filter(l=>l.includes(k)&&l.every(j=>ch[ORDEM[j]])).length}
const esp=n=>n>0?E3[n-1]+10*LE[n-1]:0;
function slot(niv,rel){const w=PESOS[niv],ofs=[],pool={c:[],i:[],r:[],l:[]};for(const id in BEN)if(!rel.includes(id))pool[BEN[id]].push(id);for(const id in PTS)pool[PTS[id][0]].push(id);
 for(let k=0;k<3;k++){let x=Math.random(),r="c";for(const q of ["c","i","r","l"]){if(x<w[q]){r=q;break}x-=w[q]}const o=pool[r].filter(id=>!ofs.includes(id));if(o.length)ofs.push(o[Math.floor(Math.random()*o.length)])}
 let best=null,bv=-1;ofs.forEach(id=>{const v=BEN[id]?PRECO[id][9]:-1;if(v>bv){bv=v;best=id}});if(best&&BEN[best])return {rel:best};const pt=ofs.filter(id=>PTS[id]).sort((a,b)=>PTS[b][1]-PTS[a][1])[0];return pt?{pts:PTS[pt][1]}:{}}
const ST={mald:{},duelo:{},venceBomba:0,ultTapa:0};
const CASA=process.env.CASA==="1",MORTAL=process.env.MORTAL==="1",EST={j:0,tomadas:0,riscos:0,bomba:0,dif:0,ko:0,koRod:0,koEle:0};
// pontos "vivos" de cada lado no casa a casa: casa decidida (os dois anotaram) vai inteira para o maior; empate cada um com o seu; só um anotou: provisório
function vivosCasa(A,B){let a=0,b=0;for(let c=0;c<10;c++){const x=A[c],y=B[c];if(x==null&&y==null)continue;if(y==null){a+=x;continue}if(x==null){b+=y;continue}
 if(x>y)a+=x+y;else if(y>x)b+=x+y;else{a+=x;b+=y}}return [a,b]}
function velhaCasa(A,B){let v=0;const ganhou=c=>A[c]!=null&&B[c]!=null&&A[c]>B[c];LINHAS.forEach(l=>{if(l.every(j=>ganhou(ORDEM[j])))v+=10});return v}
// escolha da casa pensando na disputa: troca a casa sugerida por uma que toma (ou protege) se render mais na diferença
function escolheCasa(meu,dele,m,erro){return function(mk,d,b,c0){
  const sw=c=>{const v=pontos(c,d,b,m,false),o=dele[c];if(o==null)return v*.9;if(v>o)return v+2*o;if(v===o)return v;return -v};
  if(Math.random()<erro)return c0;let best=c0,bv=sw(c0);for(let c=0;c<10;c++)if(mk&(1<<c)){const x=sw(c);if(x>bv+2){bv=x;best=c}}return best}}
function dueloCasa(u,rel,f){const mm=mods(rel);let me=1023,mr=1023,A={},B={},res=null,bomba=false;
  for(let r=0;r<u.R&&!res;r++){
   let op={forte:PENSA===1,escolhe:escolheCasa(A,B,mm,ERRO)};
   if(u.pod===1||u.pod===2){const pr=r>0&&r<u.R-1&&(r===1||r===Math.round(u.R/2)||r===u.R-2);if(pr){if(u.pod===1)op.prev=true;else op.olho=true}}
   if(u.pod===4){const g={1:"prev",3:"olho",5:"tranca",7:"prev",8:"olho"}[r];if(g==="prev")op.prev=true;if(g==="olho")op.olho=true;
    if(g==="tranca"){const liv=ORDEM.filter(c=>me&(1<<c));if(liv.length>=3){const bons=liv.filter(c=>c>=5);const e=bons.length?bons:liv;op.bloq=[e[Math.floor(Math.random()*e.length)]]}}}
   const a=rodada(me,r,mm,op);A[a.casa]=Math.round(a.p*(1+mm.gor));me&=~(1<<a.casa);if(!a.p)EST.riscos++;
   const b=rodada(mr,r,mods([]),{forte:u.pensa!==0,ia:true,erro:u.erro||0,escolhe:escolheCasa(B,A,mods([]),u.erro||0)});B[b.casa]=b.p;mr&=~(1<<b.casa);
   const L=Math.round((u.l0-(u.l0-25)*Math.min(r,u.R-1)/(u.R-1))/5)*5+BOMBA_X;
   const [ta,tb]=vivosCasa(A,B);const te=ta+velhaCasa(A,B),tr=tb+velhaCasa(B,A);
   if(MORTAL){const ka=velhaCasa(A,B)>0,kb=velhaCasa(B,A)>0;if(ka||kb){res=ka&&!kb?"eu":kb&&!ka?"ele":(te>tr?"eu":"ele");bomba=true;EST.ko++;EST.koRod+=r+1;if(res==="ele")EST.koEle++}}
   else if(Math.abs(te-tr)>L){res=te>tr?"eu":"ele";bomba=true}}
  const [ta,tb]=vivosCasa(A,B);const te=ta+velhaCasa(A,B),tr=tb+velhaCasa(B,A);
  for(let c=0;c<10;c++)if(A[c]!=null&&B[c]!=null&&A[c]!==B[c])EST.tomadas++;
  if(!res)res=te>tr?"eu":"ele";EST.j++;if(bomba)EST.bomba++;EST.dif+=Math.abs(te-tr);
  return {res:res,bomba:bomba,dif:te-tr}}

// ---- Linha mortal v2: rivais que caçam/bloqueiam linhas + poderes de casa ----
// tat: 0 ignora linhas · 1 bloqueia · 2 bloqueia e caça. Poderes (PODER=1): empate (empates são dele), escudo (2 casas dele não podem ser tomadas), furto (rouba 1 casa ganha pelo jogador)
const PODER=process.env.PODER==="1",EST2={ko:0,koEle:0,j:0,furto:0,escudo:0};
function dono(c,A,B,x){const a=A[c],b=B[c];if(x.forca[c])return x.forca[c];if(a==null||b==null)return null;
 if(a===b)return x.empEle?"ele":"empate";if(a>b)return x.escudo[c]?"empate":"eu";return "ele"}
function linhas(quem,A,B,x){let n=0,amea=[];LINHAS.forEach(l=>{const cs=l.map(j=>ORDEM[j]);const d=cs.map(c=>dono(c,A,B,x));
 if(d.every(v=>v===quem))n++;else{const meus=d.filter(v=>v===quem).length,abertas=cs.filter((c,i)=>d[i]===null);if(meus===cs.length-1&&abertas.length===1)amea.push(abertas[0])}});return {n:n,amea:amea}}
function pts2(A,B,x){let a=0,b=0;for(let c=0;c<10;c++){const d=dono(c,A,B,x),va=A[c]||0,vb=B[c]||0;
 if(d==="eu")a+=va+vb;else if(d==="ele")b+=va+vb;else{a+=va;b+=vb}}return [a,b]}
// escolhe a casa para "quem" (lado X contra Y); tat define o quanto olha as linhas
function escolhe2(quem,X,Y,m,erro,tat,x){return function(mk,d,b,c0){
  if(Math.random()<erro)return c0;const outro=quem==="eu"?"ele":"eu";
  const amOutro=linhas(outro,quem==="eu"?X:Y,quem==="eu"?Y:X,x).amea;
  let best=c0,bv=-1e9;
  for(let c=0;c<10;c++)if(mk&(1<<c)){const v=pontos(c,d,b,m,false),o=Y[c];
   let sc=o==null?v*.9:(v>o?v+2*o:v===o?v:-v);
   if(tat>0){const X2=Object.assign({},X);X2[c]=v;const A=quem==="eu"?X2:Y,B=quem==="eu"?Y:X2;
    const L=linhas(quem,A,B,x);if(L.n>0)sc+=1000;if(tat>=2)sc+=10*L.amea.length;
    if(amOutro.includes(c))sc+=o==null?Math.min(30,v*1.2):(v>o?60:0);   // bloqueia a linha do outro
    const L2=linhas(outro,A,B,x);if(L2.n>0)sc-=500}
   if(c===c0)sc+=1;if(sc>bv){bv=sc;best=c}}
  return best}}
function dueloCasa2(u,rel,f){const mm=mods(rel);let me=1023,mr=1023,A={},B={},res=null;
  const x={forca:{},escudo:{},empEle:PODER&&(u.pod===2||u.pod===4||(u.pod===1&&process.env.CEMP==="1")),nEsc:0,furtou:0};
  for(let r=0;r<u.R&&!res;r++){
   let op={forte:PENSA===1,escolhe:escolhe2("eu",A,B,mm,ERRO,2,x)};
   if(u.pod===1||u.pod===2){const pr=r>0&&r<u.R-1&&(r===1||r===Math.round(u.R/2)||r===u.R-2);if(pr){if(u.pod===1)op.prev=true;else op.olho=true}}
   if(u.pod===4){const g={1:"prev",3:"olho",5:"tranca",7:"prev",8:"olho"}[r];if(g==="prev")op.prev=true;if(g==="olho")op.olho=true;
    if(g==="tranca"){const liv=ORDEM.filter(c=>me&(1<<c));if(liv.length>=3){const bons=liv.filter(c=>c>=5);const e=bons.length?bons:liv;op.bloq=[e[Math.floor(Math.random()*e.length)]]}}}
   const a=rodada(me,r,mm,op);A[a.casa]=Math.round(a.p*(1+mm.gor));me&=~(1<<a.casa);
   const b=rodada(mr,r,mods([]),{forte:u.pensa!==0,ia:true,erro:u.erro||0,escolhe:escolhe2("ele",B,A,mods([]),u.erro||0,u.tat||0,x)});B[b.casa]=b.p;mr&=~(1<<b.casa);
   if(PODER&&u.pod===1&&b.p>=20&&x.nEsc<(+process.env.NESC||2)){x.escudo[b.casa]=1;x.nEsc++;EST2.escudo++}   // coruja: escudo nas 2 primeiras casas boas
   if(PODER&&((u.pod===1&&process.env.CFURTO==="1"&&x.furtou<1&&r>=5)||(u.pod===4&&x.furtou<1&&r>=4)||(u.pod===4&&x.furtou<(+process.env.NFURTO||1)&&r>=7))){   // Black Cat: "fecha a conta", rouba a melhor casa que o jogador ganhou
    let bc=-1,bvv=-1;for(let c=0;c<10;c++)if(dono(c,A,B,x)==="eu"&&A[c]>bvv){bvv=A[c];bc=c}if(bc>=0){x.forca[bc]="ele";x.furtou++;EST2.furto++}}
   const ka=linhas("eu",A,B,x).n>0,kb=linhas("ele",A,B,x).n>0;
   if(ka||kb){const [ta,tb]=pts2(A,B,x);res=ka&&!kb?"eu":kb&&!ka?"ele":(ta>tb?"eu":"ele");EST2.ko++;if(res==="ele")EST2.koEle++}}
  const [ta,tb]=pts2(A,B,x);if(!res)res=ta>tb?"eu":"ele";EST2.j++;
  return {res:res,bomba:false,dif:ta-tb}}
function run(){let rel=[],credProx=0,maldAnt=null;
 for(let f=1;f<=7;f++){
  if(DU[f]&&CASA){const u=DU[f],o=process.env.V2==="1"?dueloCasa2(u,rel,f):dueloCasa(u,rel,f);const sd=ST.duelo[f]||(ST.duelo[f]={j:0,v:0,bomba:0,dif:0});sd.j++;sd.dif+=o.dif;if(o.res==="eu"){sd.v++;if(o.bomba)sd.bomba++}
   if(o.res!=="eu")return f;if(f<7){const s=slot(o.bomba?1:0,rel);if(s.rel)rel.push(s.rel);if(s.pts)credProx+=s.pts}continue}
  if(DU[f]){const u=DU[f],mm=mods(rel);let me=1023,mr=1023,te=0,tr=0,res=null,bomba=false,che={},chr={};
   for(let r=0;r<u.R&&!res;r++){
    let op={forte:PENSA===1};
    if(u.pod===1||u.pod===2){const pr=r>0&&r<u.R-1&&(r===1||r===Math.round(u.R/2)||r===u.R-2);if(pr){if(u.pod===1)op.prev=true;else op.olho=true}}
    if(u.pod===4){const g={1:"prev",3:"olho",5:"tranca",7:"prev",8:"olho"}[r];if(g==="prev")op.prev=true;if(g==="olho")op.olho=true;
     if(g==="tranca"){const liv=ORDEM.filter(c=>me&(1<<c));if(liv.length>=3){const bons=liv.filter(c=>c>=5);const e=bons.length?bons:liv;op.bloq=[e[Math.floor(Math.random()*e.length)]]}}}
    const a=rodada(me,r,mm,op);te+=Math.round(a.p*(1+mm.gor))+marca(che,a.casa,a.p,a.d);me&=~(1<<a.casa);
    const b=rodada(mr,r,mods([]),{forte:u.pensa!==0,ia:true,erro:u.erro||0});tr+=Math.round(b.p*(1+(u.fo||0)))+marca(chr,b.casa,b.p,b.d);mr&=~(1<<b.casa);
    const L=Math.round((u.l0-(u.l0-25)*Math.min(r,u.R-1)/(u.R-1))/5)*5+BOMBA_X;if(Math.abs(te-tr)>L){res=te>tr?"eu":"ele";bomba=true}}
   if(!res){res=te>tr?"eu":"ele"}
   const sd=ST.duelo[f]||(ST.duelo[f]={j:0,v:0,bomba:0,dif:0});sd.j++;sd.dif+=te-tr;if(res==="eu"){sd.v++;if(bomba)sd.bomba++}
   if(res!=="eu")return f;
   if(f<7){const s=slot(bomba?1:0,rel);if(s.rel)rel.push(s.rel);if(s.pts)credProx+=s.pts}continue}
  // mesa: cartela inteira, uma meta no fim
  let mask=1023,t=0,ch={};const cred=credProx;credProx=0;const m=mods(rel),k=10;
  let mald=null;if(f>=3){const ids=Object.keys(MALD).filter(id=>id!==maldAnt);mald=ids[Math.floor(Math.random()*ids.length)]}maldAnt=mald;
  const custo=mald?(typeof MALD[mald]==="number"?MALD[mald]:MALD[mald][9]):0;
  let bloq=[];if(mald==="casa"){const tr=[5,4,8,7,6];bloq=[tr[Math.floor(Math.random()*tr.length)]]}
  let ganho=0,ped=0;
  for(let rd=0;rd<k;rd++){const r=rodada(mask,rd,m,{forte:PENSA===1,bloq:rd<8?bloq:[],mao3:mald==="mao3",seca:mald==="seca"});let g=r.p+marca(ch,r.casa,r.p,r.d);if(r.p===0&&mald==="pedagio")ped+=10;ganho+=g;mask&=~(1<<r.casa)}
  if(mald==="imposto")ganho=Math.round(ganho*.85);t=ganho-ped;
  const fa=META[(f-1)/2];let pw=0;rel.forEach(id=>{if(PRECO[id])pw+=PRECO[id][9]});
  let al=fa*esp(10)+TAXA*pw;al-=COMP*custo*fa*esp(10);al=Math.max(5,Math.round(al/5)*5);
  const pts=Math.round(t*(1+m.gor))+cred;const sm=ST.mald[mald||"-"]||(ST.mald[mald||"-"]={j:0,p:0});sm.j++;
  ST.pts[f]=(ST.pts[f]||0)+pts;ST.al[f]=(ST.al[f]||0)+al;ST.n[f]=(ST.n[f]||0)+1;
  if(pts<al)return f;sm.p++;
  const g=pts-cred,precisa=Math.max(1,al-cred),niv=g>=1.4*precisa?2:g>=1.2*precisa?1:0;
  const s=slot(niv,rel);if(s.rel)rel.push(s.rel);if(s.pts)credProx+=s.pts;
 }return 8}
ST.pts={};ST.al={};ST.n={};
const N=+process.argv[2]||3000,morre=new Array(9).fill(0);for(let i=0;i<N;i++)morre[run()]++;
console.log("perfil: "+PERFIL+" ("+N+" noitadas)");let vivos=N;
const NOME={1:"Mesa 1",2:"Rival 1",3:"Mesa 2",4:"Rival 2",5:"Mesa 3",6:"Chefe 1",7:"Black Cat"};
for(let f=1;f<=7;f++){const p=vivos?100*(1-morre[f]/vivos):0;const s=ST.duelo[f];console.log(NOME[f].padEnd(9)+": passa "+p.toFixed(0).padStart(3)+"% | chegam "+(100*vivos/N).toFixed(1)+"%"+(ST.n[f]?" | pts médios "+(ST.pts[f]/ST.n[f]).toFixed(0)+" meta média "+(ST.al[f]/ST.n[f]).toFixed(0):"")+(s?" | bomba "+(100*s.bomba/Math.max(1,s.v)).toFixed(0)+"% dif "+(s.dif/s.j).toFixed(0):""));vivos-=morre[f]}
if(process.env.V2==="1")console.log("linha mortal v2: nocaute em "+(100*EST2.ko/EST2.j).toFixed(0)+"% dos duelos | nocautes sofridos pelo jogador "+(100*EST2.koEle/Math.max(1,EST2.ko)).toFixed(0)+"% | furtos "+EST2.furto+" escudos "+EST2.escudo);
else if(MORTAL)console.log("linha mortal: duelos com nocaute "+(100*EST.ko/EST.j).toFixed(0)+"% | nocaute na rodada média "+(EST.koRod/Math.max(1,EST.ko)).toFixed(1)+" | nocautes sofridos pelo jogador "+(100*EST.koEle/Math.max(1,EST.ko)).toFixed(0)+"%");
if(CASA)console.log("casa a casa: casas tomadas por duelo "+(EST.tomadas/EST.j).toFixed(1)+" | duelos que acabam na bomba "+(100*EST.bomba/EST.j).toFixed(0)+"% | diferença final média "+(EST.dif/EST.j).toFixed(0));
console.log("vence a noitada: "+(100*morre[8]/N).toFixed(1)+"%");
console.log("passa com maldição: "+Object.entries(ST.mald).map(([k,v])=>k+" "+(100*v.p/v.j).toFixed(0)+"%").join(" | "));
