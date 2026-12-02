

/* ---------- turno do adversário ---------- */
function guardaIngenuo(d){   // guarda a face mais repetida (ou os 5 e 6 se não tiver par)
  var c={},best=0,bv=0,v;d.forEach(function(x){c[x]=(c[x]||0)+1});
  for(v in c)if(c[v]>bv||(c[v]===bv&&+v>best)){bv=c[v];best=+v}
  return d.map(function(x){return bv>=2?x===best:x>=5});
}
async function vezDele(){
  var f=ficha;
  var alpha=CFG.pensa*0.6*(RODADAS-1-J.rod)/9,rest=2,r,i;
  vendo="ele";J.guard=[false,false,false,false,false];
  for(;;){
    somRola();
    var todos=J.guard.every(function(g){return !g});
    for(var k=0;k<5;k++){for(i=0;i<5;i++)if(!J.guard[i])J.dados[i]=sorteia();CENA.dadosDele=J.dados.slice();desenha(true);await espera(rapido()?60:90);if(f!==ficha)return}
    J.boca=todos;desenha();falaJogada(J.dados,J.boca);
    await espera(rapido()?560:850);if(f!==ficha)return;
    r=X1.decide(mask(J.ele),J.dados,J.boca,rest,alpha);
    if(r.fica&&CFG.erro&&Math.random()<CFG.erro)r={fica:guardaIngenuo(J.dados)};   // erro de iniciante
    if(!r.fica)break;
    J.guard=r.fica;desenha();somTique();
    await espera(rapido()?480:750);if(f!==ficha)return;
    rest--;
  }
  if(!(r.casa>=0&&CATS[r.casa])){aviso("passou a vez","p")}   // proteção: cartela do rival sem casa livre (antes travava o duelo)
  else{var p=anota("ele",r.casa);aviso((p?"+"+p+" ":"riscou ")+CATS[r.casa].nome+(J.velha?" +"+J.velha+" velha!":""),"p")}
  desenha();
  await espera(rapido()?800:1100);if(f!==ficha)return;
  J.dados=[0,0,0,0,0];J.guard=[false,false,false,false,false];CENA.dadosDele=null;
  if(J.primeiro==="ele"){J.vez="eu";vendo="eu";giraBomba();J.nova=null;ocupado=false;poderInicioRodada();desenha();return}
  confere();
}
