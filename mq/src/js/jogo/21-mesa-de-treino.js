
/* mesa de treino */
var TREINO_K="matraq-treino-v1";
var TREINO={   // dez/2026: 1º nível mais barato (fisga), os seguintes mais caros (~100 fichas numa boa run do sem fim)
  purim:{precos:[12,30],efeito:function(n){return "Prata e ouro "+(25+10*n)+"% mais perto"}},
  capivara:{precos:[10,20,35],efeito:function(n){return "Garrafa aguenta +"+(10+5*n)+" pontos"}},
  tamandua:{precos:[18,40],efeito:function(n){return "Língua "+(1+n)+"× por mesa"}},
  arara:{precos:[30],efeito:function(n){return "Caça-níquel com +"+(1+n)+" opç"+(n?"ões":"ão")}},
  lobo:{precos:[12,30],efeito:function(n){return "Desconto da maldição "+(2+.5*n).toString().replace(".",",")+"×"}},
  onca:{precos:[35],efeito:function(n){return n?"Bênção rara + item incomum":"Começa com 1 bênção rara"}}
};
function lerTreino(){try{return JSON.parse(localStorage.getItem(TREINO_K))||{}}catch(e){return {}}}
function nivHab(id){if(R&&!R.semfim)return 0;return lerTreino()[id]|0}   // treino só vale na Noitada sem fim
function abreTreino(){pintaTreino();$("treino").hidden=false;$("treino").scrollTop=0}
function pintaTreino(ok){
  var d=lerSave(),t=lerTreino();$("tr-fichas").innerHTML=fichasTxt(d.fichas);
  $("tr-lista").innerHTML=PERSOS.map(function(p){
    var T=TREINO[p.id],n=t[p.id]|0,max=T.precos.length,pr=T.precos[n],lib=persoLiberado(p.id),pips="";
    for(var k=0;k<max;k++)pips+='<b class="'+(k<n?"on":"")+'"></b>';
    var bt=!lib?'<button type="button" class="rolar px" disabled>🔒</button>':
      n>=max?'<button type="button" class="rolar px" disabled>MÁX</button>':
      '<button type="button" class="rolar px" data-tr="'+p.id+'"'+(d.fichas<pr||SO_VER?" disabled":"")+'><i style="font-style:normal">'+pr+'</i> fichas</button>';
    return '<div class="bc-item tr-item'+(lib?"":" trava")+(ok===p.id?" ok":"")+'"><i class="tr-ic" data-p="'+p.id+'"></i>'+
      '<div class="bc-nome px">'+(lib?p.nome+" · "+p.poder:"Bloqueado")+'</div>'+
      '<div class="bc-desc">'+(lib?T.efeito(n)+(n<max?' <span class="tr-prox">→ '+T.efeito(n+1)+'</span>':""):"Libere o personagem para treinar.")+'</div>'+
      '<div class="bc-nv">'+pips+'</div>'+bt+'</div>'}).join("");
  $("tr-lista").insertAdjacentHTML("afterbegin",avisoVer());
  [].forEach.call($("tr-lista").querySelectorAll(".tr-ic"),function(el){var a=PERSO_ARTE&&PERSO_ARTE[el.dataset.p];if(a&&a.b){el.style.backgroundImage="url("+a.b.src+")";el.style.backgroundSize="400% 100%"}});
}
$("tr-lista").addEventListener("click",function(e){
  var b=e.target.closest("[data-tr]");if(!b||b.disabled||SO_VER)return;
  var id=b.dataset.tr,T=TREINO[id],t=lerTreino(),n=t[id]|0,pr=T.precos[n],d=lerSave();if(pr==null||d.fichas<pr)return;
  d.fichas-=pr;gravaSave(d);t[id]=n+1;try{localStorage.setItem(TREINO_K,JSON.stringify(t))}catch(x){}
  somFica(true);pintaTreino(id);psPerfil();
});
$("tr-voltar").addEventListener("click",function(){$("treino").hidden=true;SO_VER=false;psPerfil();this.textContent="VOLTAR";
  if(R&&R.semfim&&R.estado==="treino"&&R.salas[R.fase]&&R.salas[R.fase].tipo==="treino")sfSegue()});   // porta da Mesa de treino na Noitada sem fim
$("ps-treino").addEventListener("click",function(){SO_VER=true;abreTreino()});
