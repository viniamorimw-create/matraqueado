
// MALDIÇÕES: da fase 3 em diante, cada fase sorteia uma. custo = fração dos pontos que ela tira de um bom jogador, por nº de rodadas
// (k=1..10), estimada por simulação. A meta cai COMP x custo: a maldição ainda aperta, e vencer dá 1 opção a mais na caça-níquel.
var COMP=0.6,FASE_MALD=3;
var MALD={
  imposto:{nome:"Imposto",curto:"IMPOSTO",desc:"Os pontos desta mesa valem 15% a menos.",custo:.15},
  mao3:{nome:"Mão curta",curto:"MÃO CURTA",desc:'Só dá para marcar "fica" em 3 dados por vez.',custo:[.03,.03,.03,.03,.03,.04,.05,.06,.065,.07]},
  casa:{nome:"Casa trancada",curto:"TRANCA",desc:"Uma casa da cartela fica trancada até a rodada 8.",custo:[.075,.075,.075,.08,.085,.09,.095,.105,.11,.11]},
  pedagio:{nome:"Pedágio",curto:"PEDÁGIO",desc:"Cada casa riscada tira 10 pontos.",custo:[0,0,0,0,0,.005,.015,.035,.07,.13]},
  seca:{nome:"Boca seca",curto:"BOCA SECA",desc:"Jogadas de boca não valem bônus nesta mesa.",custo:.015},
  neblina:{nome:"Neblina",curto:"NEBLINA",desc:"A cartela não mostra quanto cada casa vale. Faça a conta antes de tocar.",custo:0}
};
var CASAS_TRANCA=["u6","u5","quadra","seq","full"];
function trancaveis(){return CASAS_TRANCA.filter(function(id){return !S||S.scores[0][id]==null})}
function sorteiaMald(){
  if(R.fase<FASE_MALD)return null;
  if(R.semfim){var sm=R.salas&&R.salas[R.fase];if(!sm||sm.risco!=="maldicao")return null}   // sem fim: maldição só quando o jogador escolheu esse risco
  var ids=Object.keys(MALD).filter(function(id){
    return (R.semfim||id==="neblina"||id==="casa")&&id!==R.maldUlt&&!(id==="casa"&&!trancaveis().length);   // Noitada curta: só maldições simples   // uma por mesa; não repete a da mesa anterior
  });
  return ids[Math.floor(Math.random()*ids.length)];
}
function custoMald(){if(R.mald==="casa"&&!R.maldCasa)return 0;var c=R.mald&&MALD[R.mald]?MALD[R.mald].custo:0;return typeof c==="number"?c:c[Math.max(0,R.k-kAnt()-1)]}
function painelMald(){
  var m=MALD[R.mald];if(!m)return;
  var l=[m.desc];
  if(R.mald==="casa")l.push("Casa trancada: <b>"+CATS.filter(function(c){return c.id===R.maldCasa})[0].nome+"</b>.");
  if(R.semfim)l.push("Vencer a mesa turbina o próximo caça-níquel.");
  abrePainel("Maldição: "+m.nome,l,[{txt:"OK"}]);
}

var MALD_CURTO={imposto:"−15% nos pontos",mao3:"“fica” em só 3 dados",casa:"casa trancada até a rodada 8",pedagio:"casa riscada: −10",seca:"boca sem bônus",neblina:"cartela sem os valores"};
function linhaMald(m,id){var t=MALD_CURTO[id]||m.desc;if(id==="casa"&&R.maldCasa)t=CATS.filter(function(c){return c.id===R.maldCasa})[0].nome+" trancada até a rodada 8";return '<span class="pn-mald">'+m.curto+'</span> '+t}
