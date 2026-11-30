// Núcleo do modo X1: regras de pontuação e o cérebro do adversário (joga cada rodada da melhor forma possível).
var X1=(function(){
  var CATS=[{id:"u1",nome:"Ás"},{id:"u2",nome:"Duque"},{id:"u3",nome:"Terno"},{id:"u4",nome:"Quadra"},{id:"u5",nome:"Quina"},{id:"u6",nome:"Sena"},
            {id:"full",nome:"Full"},{id:"seq",nome:"Seguida"},{id:"quadra",nome:"Quadrada"},{id:"general",nome:"General"}];
  var BASE=[2,5,8,11,13.5,16.5,12,9,7.5,4];
  function conta(d){var c=[0,0,0,0,0,0],i;for(i=0;i<5;i++)c[d[i]-1]++;return c}
  function pontosC(ci,c,boca){
    var max=Math.max.apply(null,c),b5=boca?5:0;
    if(ci<6)return (ci+1)*c[ci];
    if(ci===6)return (c.indexOf(3)>=0&&c.indexOf(2)>=0)?15+b5:0;
    if(ci===7)return (max===1&&(c[0]===0||c[5]===0))?20+b5:0;
    if(ci===8)return max>=4?25+b5:0;
    return max>=5?(boca?100:50):0;
  }
  function pontos(ci,d,boca){return pontosC(ci,conta(d),boca)}
  function multis(n){var out=[];(function rec(f,left,c){if(f===6){c[5]=left;out.push(c.slice());return}for(var i=0;i<=left;i++){c[f-1]=i;rec(f+1,left-i,c)}})(1,n,[0,0,0,0,0,0]);return out}
  function key(c){return c.join("")}
  function fact(n){return n<2?1:n*fact(n-1)}
  var all5=multis(5),idx5={},keeps=[],idxK={},T,subK,n,pronto=false;
  function prepara(){
    if(pronto)return;pronto=true;
    all5.forEach(function(c,i){idx5[key(c)]=i});
    for(n=0;n<=5;n++)multis(n).forEach(function(c){idxK[key(c)]=keeps.length;keeps.push({c:c,n:n})});
    T=keeps.map(function(k){var m=5-k.n;return multis(m).map(function(r){var p=fact(m)/Math.pow(6,m),f;for(f=0;f<6;f++)p/=fact(r[f]);return [idx5[key(k.c.map(function(v,f){return v+r[f]}))],p]})});
    subK=all5.map(function(c){var out=[];(function rec(f,cur){if(f===6){out.push(idxK[key(cur)]);return}for(var i=0;i<=c[f];i++){cur[f]=i;rec(f+1,cur)}})(0,[0,0,0,0,0,0]);return out});
  }
  // mask: bit ligado = casa ainda livre. alpha: quanto guardar as casas boas para depois (0 = só pensa nesta rodada)
  function tabela(mask,alpha){
    prepara();
    var stop=[new Float64Array(252),new Float64Array(252)],b,d,ci,best,p,v,r,ki,j,e,tr;
    for(b=0;b<2;b++)for(d=0;d<252;d++){best=-1e9;for(ci=0;ci<10;ci++){if(!(mask>>ci&1))continue;p=pontosC(ci,all5[d],!!b);v=p-alpha*BASE[ci];if(v>best)best=v}stop[b][d]=best}
    var V=[stop],ACT=[null];
    for(r=1;r<3;r++){
      var prev=V[r-1],EV=new Float64Array(keeps.length);
      for(ki=0;ki<keeps.length;ki++){var nb=keeps[ki].n===0?1:0;e=0;tr=T[ki];for(j=0;j<tr.length;j++)e+=tr[j][1]*prev[nb][tr[j][0]];EV[ki]=e}   // rolar os 5 juntos: a jogada que sair é de boca
      var cur=new Float64Array(252),act=new Int32Array(252),ks;
      for(b=0;b<2;b++){cur=new Float64Array(252);act=new Int32Array(252);
        for(d=0;d<252;d++){best=stop[b][d];var ba=-1;ks=subK[d];for(j=0;j<ks.length;j++){ki=ks[j];if(keeps[ki].n===5)continue;if(EV[ki]>best){best=EV[ki];ba=ki}}cur[d]=best;act[d]=ba}
        if(b===0){var c0=cur,a0=act}else{var c1=cur,a1=act}}
      V.push([c0,c1]);ACT.push([a0,a1]);
    }
    return {ACT:ACT};
  }
  // decide o que fazer com os dados na mesa. rest = lances que ainda sobram. Devolve {fica:[bool x5]} ou {casa:índice}
  function decide(mask,dados,boca,rest,alpha){
    var c=conta(dados),t,a,K,fica,i,best=-1e9,bc=-1,ci,v;
    if(rest>0){t=tabela(mask,alpha);a=t.ACT[rest][boca?1:0][idx5[key(c)]];
      if(a>=0){K=keeps[a].c.slice();fica=[false,false,false,false,false];for(i=0;i<5;i++)if(K[dados[i]-1]>0){K[dados[i]-1]--;fica[i]=true}return {fica:fica}}}
    for(ci=0;ci<10;ci++){if(!(mask>>ci&1))continue;v=pontosC(ci,c,boca)-alpha*BASE[ci];if(v>best){best=v;bc=ci}}
    return {casa:bc};
  }
  return {CATS:CATS,pontos:pontos,decide:decide,prepara:prepara};
})();
if(typeof module!=="undefined")module.exports=X1;
