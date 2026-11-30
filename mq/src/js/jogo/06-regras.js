/* ---------- regras ---------- */
function esc(t){return String(t).replace(/[&<>"']/g,function(c){return "&#"+c.charCodeAt(0)+";"})}
function novoEstado(n,nomes){
  var scores=[],db=[];for(var i=0;i<n;i++){scores.push({});db.push({})}
  return {jogadores:n,nomes:nomes||[],scores:scores,db:db,boca:false,vez:0,dados:[1,2,3,4,5],guardado:[false,false,false,false,false],jogadas:0,fim:false,extra:0,carta:null,rod:0,extraPts:0};
}
function valido(d){
  return d&&Array.isArray(d.scores)&&d.scores.length===d.jogadores&&Array.isArray(d.dados)&&d.dados.length===5&&Array.isArray(d.guardado);
}
function seqOk(c,m){
  var mx=Math.max.apply(null,c);
  return (mx===1&&(c[1]===0||c[6]===0))||!!(m&&m.seqc&&((c[1]&&c[2]&&c[3]&&c[4])||(c[2]&&c[3]&&c[4]&&c[5])||(c[3]&&c[4]&&c[5]&&c[6])));
}
function temSeq(c,d,m){
  if(seqOk(c,m))return true;
  if(!m||m.azul==null)return false;
  for(var f=1;f<=6;f++){var c2=c.slice();c2[d[m.azul]]--;c2[f]++;if(seqOk(c2,m))return true}   // dado azul: serve de coringa na Seguida
  return false;
}
// COMBO DE CORES: dois ou mais dados coloridos mostrando a mesma face, numa anotação que pontua, rendem +5 por dado
function comboCores(d){
  if(!M||M.cores.length<2)return 0;
  var n={},best=0;M.cores.forEach(function(i){n[d[i]]=(n[d[i]]||0)+1;if(n[d[i]]>best)best=n[d[i]]});
  return best>=2?5*best:0;
}
// dado vermelho: quando cai 1, vale 1 ou 6, o que render mais naquela casa
function pontos(cat,d,boca){
  var v=pontosBase(cat,d,boca),d2;
  if(M&&M.verm!=null&&d[M.verm]===1){d2=d.slice();d2[M.verm]=6;v=Math.max(v,pontosBase(cat,d2,boca))}
  return v;
}
function temFull(cc){for(var a=1;a<=6;a++)if(cc[a]>=3)for(var b=1;b<=6;b++)if(b!==a&&cc[b]>=2)return true;return false}   // trinca + par (com 5 dados: exatamente 3+2)
function pontosBase(cat,d,boca){
  var c=[0,0,0,0,0,0,0],i,m=M,v=0;
  for(i=0;i<5;i++)c[d[i]]++;
  var max=Math.max.apply(null,c),b5=boca?5+3*((m&&m.up&&m.up.bocab)||0):0,cc=c,mc=max;
  if(m&&m.gem.length){                          // dado gêmeo: se cai a face dele, ganha uma cópia (casas de número, Full, Quadrada e General)
    cc=c.slice();m.gem.forEach(function(g){if(d[g.i]===g.f)cc[g.f]++});
    mc=Math.max.apply(null,cc);
  }
  if(cat.n)v=cat.n*cc[cat.n]*(m&&cat.n===1?m.as:1);
  else switch(cat.id){
    case "quadra":v=mc>=4?25+b5:0;break;
    case "full":v=temFull(cc)?(m?m.full:15)+b5:0;break;   // com o dado gêmeo, a cópia conta
    case "seq":v=temSeq(c,d,m)?20+b5:0;break;
    case "general":v=mc>=5?(boca?(m?m.genB:100):(m?m.gen:50)):0;break;
  }
  if(m&&m.up&&v>0){if(/^(full|seq|quadra)$/.test(cat.id))v+=2*m.up.mao;if(cat.n===6)v+=3*m.up.sena}
  if(m&&m.up&&m.up.risco&&v===0)v=2;
  if(m&&m.dobra[cat.id])v*=2;
  if(boca&&m&&m.bocaPct&&/^(full|seq|quadra|general)$/.test(cat.id))v=Math.round(v*(1+m.bocaPct));
  return v;
}
function total(sc){var t=0;CATS.forEach(function(c){if(sc[c.id]!=null)t+=sc[c.id]});return t}
function completo(sc){return CATS.every(function(c){return sc[c.id]!=null})}
function nomeJog(i){return (S.nomes&&S.nomes[i])||(S.jogadores===1?"Você":"Jogador "+(i+1))}
function rodada(){
  var feitas=0;CATS.forEach(function(c){if(S.scores[S.vez][c.id]!=null)feitas++});
  return Math.min(feitas+1,CATS.length);
}
function lerRecorde(){try{return parseInt(localStorage.getItem("general5-recorde-v4"),10)||0}catch(e){return 0}}
function gravarRecorde(v){try{localStorage.setItem("general5-recorde-v4",String(v))}catch(e){}}

