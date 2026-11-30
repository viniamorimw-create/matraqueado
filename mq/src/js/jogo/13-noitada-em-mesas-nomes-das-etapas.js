// ---------- noitada em mesas: nomes das etapas ----------
var DU_ORD=[2,4,6,7];
function etapa(f){
  if(DUELOS[f]){var j=DU_ORD.indexOf(f);return {duelo:true,j:j+1,nome:DUELOS[f].nome,curto:DUELOS[f].nome}}
  var m=(f+1)>>1;return {duelo:false,mesa:m,conf:1,n:1,curto:"Mesa "+m};
}
function etapaTxt(f){var e=etapa(f);return e.duelo?"Duelo com "+e.nome:"Mesa "+e.mesa}
function melhorTxt(feitas){if(feitas>=FASES)return "noitada vencida";var e=etapa(feitas+1);return e.duelo?"duelo com "+e.nome:"Mesa "+e.mesa}
function mapaNoite(f){   // as 7 paradas com ícones (arte em ui_arte.json, CSS do patch_ui)
  var paradas=[{f:[1],t:"Mesa 1",ic:"mesa1"},{f:[2],t:DUELOS[2].nome,ic:"duelo1"},{f:[3],t:"Mesa 2",ic:"mesa2"},{f:[4],t:DUELOS[4].nome,ic:"duelo2"},{f:[5],t:"Mesa 3",ic:"mesa3"},{f:[6],t:DUELOS[6].nome,ic:"chefe"},{f:[7],t:DUELOS[7].nome,ic:"gato"}];
  return '<span class="mapa" role="img" aria-label="Mapa da noitada">'+paradas.map(function(p,k){var ag=p.f.indexOf(f)>=0,ok=p.f[p.f.length-1]<f;
    return (k?'<b class="mp-seta"></b>':'')+'<i class="mp'+(ag?' ag':ok?' ok':'')+'" title="'+p.t+'" style="background-image:var(--mp-'+p.ic+')"></i>'}).join("")+'</span>';
}

var MALD_CURTO={imposto:"−15% nos pontos",mao3:"“fica” em só 3 dados",casa:"casa trancada até a rodada 8",pedagio:"casa riscada: −10",seca:"boca sem bônus",neblina:"cartela sem os valores"};
function linhaMald(m,id){var t=MALD_CURTO[id]||m.desc;if(id==="casa"&&R.maldCasa)t=CATS.filter(function(c){return c.id===R.maldCasa})[0].nome+" trancada até a rodada 8";return '<span class="pn-mald">'+m.curto+'</span> '+t}

