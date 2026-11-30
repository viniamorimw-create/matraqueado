/* ---------- modo de teste (?teste no endereço) ---------- */
var TESTE=/[?&#]teste/.test(location.search+location.hash);
function testeFase(f){
  try{X1UI.fechar()}catch(e){}
  cancelaCena();fecharInicio();$("painel").hidden=true;$("slot").hidden=true;$("tst").hidden=true;
  var rel=R?R.relics:[],it=R?R.itens:[],pr=R&&R.perso||"capivara";
  R={v:4,perso:pr,fase:f,k:0,relics:rel,itens:it,cred:0,credProx:0,alvo:0,chefe:false,rext:false,cedo:false,estado:"jogando",slot:null,hist:[],mald:null,maldAnt:null,maldCasa:null};
  recalcMods();S=null;comecaFase(false);
  var ka=R.duelo?0:kAnt();
  if(ka){   // a cartela do bloco já vem andada até esta fase, com jogadas sorteadas
    var livres=ORDEM.filter(function(id){return id!==R.maldCasa});
    for(var n=0;n<ka;n++){
      var id=livres.splice(Math.floor(Math.random()*livres.length),1)[0],c=CATS.filter(function(x){return x.id===id})[0],d=[0,0,0,0,0].map(function(){return 1+Math.floor(Math.random()*6)});
      S.scores[0][id]=pontos(c,d,false);
    }
    S.rod=ka;R.base=brutoFase();R.alvo=calcMeta();R.alvoAnt=Math.round(R.alvo*ka/R.k);R.inicio=pontosFase();   // aproxima a meta anterior do bloco
  }
  desenha();salvaRun();abrePainelFase();
}
function testeAbre(){
  var h='<button type="button" id="tst-x" style="float:right">FECHAR</button><b>MODO DE TESTE</b><br><small>'+(R?"Fase "+R.fase+" · "+(R.relics.length+R.itens.length)+" bônus":"Fora da noitada")+'</small>';
  h+='<h3>Ir para a fase</h3><div class="gr">';
  for(var f=1;f<=FASES;f++)h+='<button type="button" data-fase="'+f+'">'+f+(DUELOS[f]?"⚔":"")+'</button>';
  h+='</div><small>⚔ = duelo. Nas fases do meio do bloco a cartela já vem com casas sorteadas.</small>';
  h+='<h3>Dados do próximo lance</h3><div class="gr"><input id="tst-d" inputmode="numeric" maxlength="5" placeholder="66666"><button type="button" id="tst-dok">USAR</button>'+
     [["66666","General 6"],["11111","General 1"],["33322","Full"],["12345","Seguida"],["44441","Quadrada"],["66612","Terno 6"]].map(function(x){return '<button type="button" data-dd="'+x[0]+'">'+x[1]+'</button>'}).join("")+'</div>'+
     '<small>Vale só para o próximo lance (na meta ou no duelo). Dados com "fica" não mudam.</small>';
  h+='<h3>Ações</h3><div class="gr"><button type="button" data-ac="pts">+50 pontos</button><button type="button" data-ac="slot">Caça-níquel agora</button><button type="button" data-ac="vence">Vencer duelo</button><button type="button" data-ac="perde">Perder duelo</button><button type="button" data-ac="limpa">Tirar bônus</button></div>';
  h+='<h3>Ganhar bônus</h3><div class="gr">';
  BONUS.forEach(function(b){var tem=R&&(R.relics.indexOf(b.id)>=0);h+='<button type="button" data-bn="'+b.id+'" class="'+(tem?"on":"")+'" style="border-color:'+RAR_COR[b.r]+'">'+b.nome+'</button>'});
  h+='</div><small>Bênçãos ficam acesas quando já estão com você. Itens vão para a barra de itens. Precisa estar numa noitada.</small>';
  $("tst").innerHTML=h;$("tst").hidden=false;
}
if(TESTE){
  document.body.insertAdjacentHTML("beforeend",'<button type="button" id="tst-bt">TESTE</button><div id="tst" hidden></div>');
  $("tst-bt").onclick=testeAbre;
  $("tst").addEventListener("click",function(e){
    var b=e.target.closest("button");if(!b)return;
    if(b.id==="tst-x"){$("tst").hidden=true;return}
    if(b.dataset.fase){testeFase(+b.dataset.fase);return}
    if(b.dataset.dd||b.id==="tst-dok"){
      var v=(b.dataset.dd||$("tst-d").value).replace(/[^1-6]/g,"").slice(0,5);if(v.length<5)return;
      window.TESTE_PROX=v.split("").map(Number);$("tst").hidden=true;return;
    }
    var ac=b.dataset.ac;
    if(ac==="vence"||ac==="perde"){if(window.X1TESTE){X1TESTE[ac]();$("tst").hidden=true}return}
    if(!R)return;
    if(ac==="pts"){S.extraPts=(S.extraPts||0)+50;desenha();salvaRun();$("tst").hidden=true;return}
    if(ac==="slot"){$("tst").hidden=true;$("painel").hidden=true;abrirSlot(false);return}
    if(ac==="limpa"){R.relics=[];R.itens=[];recalcMods();desenha();salvaRun();testeAbre();return}
    if(b.dataset.bn){var bn=bonusPor(b.dataset.bn);if(bn.t==="pts"){S.extraPts=(S.extraPts||0)+bn.v}else aplicaBonus(bn);desenha();salvaRun();testeAbre()}
  });
}

