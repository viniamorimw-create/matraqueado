// ---------- save da Noitada: perfil, fichas e Balcão do Black Cat ----------
var SAVE_K="matraq-save-v1";
var UPG=[
  {id:"meta",nome:"Meta mais leve",preco:[6,10,15,20,25],desc:function(n){return n?"Metas "+(2*n)+"% menores.":"Metas 2% menores por nível."}},
  {id:"pavio",nome:"Tampa firme",preco:[8,14,20],desc:function(n){return n?"Nos duelos, a garrafa aguenta +"+(5*n)+" pontos.":"Nos duelos, a garrafa aguenta +5 pontos por nível."}},
  {id:"gorj",nome:"Couvert da casa",preco:[4,8,12],desc:function(n){return n?"Cada mesa começa com +"+(3*n)+" pontos.":"Cada mesa começa com +3 pontos por nível."}},
  {id:"benc",nome:"Bênção de entrada",preco:[10,20],desc:function(n){return n===2?"Começa com 2 bênçãos comuns.":n?"Começa com 1 bênção comum (próximo nível: 2).":"Começa a noitada com 1 bênção comum (depois 2)."}},
  {id:"item",nome:"Item no bolso",preco:[12],desc:function(){return "Começa a noitada com 1 item comum ou incomum."}},
  {id:"chance",nome:"Segunda chance",preco:[30],desc:function(){return "Uma vez por noitada, perdeu uma mesa ou duelo? Joga de novo do começo dela."}},
  {id:"sorte",nome:"Copo da sorte",preco:[15,30],desc:function(n){return "+"+Math.max(1,n)+" lance na 1ª rodada de cada mesa."}},
  {id:"mao",nome:"Mão quente",preco:[8,14,22],desc:function(n){return "+"+(2*Math.max(1,n))+" pontos em Full, Seguida e Quadrada."}},
  {id:"bocab",nome:"Boca boa",preco:[10,18],desc:function(n){return "Bônus de boca: +"+(5+3*Math.max(1,n))+" (era +5)."}},
  {id:"sena",nome:"Sena caprichada",preco:[6,12],desc:function(n){return "+"+(3*Math.max(1,n))+" pontos ao anotar a Sena."}},
  {id:"risco",nome:"Risco calculado",preco:[7],desc:function(){return "Riscar uma casa vale 2 pontos em vez de zero."}},
  {id:"fregues",nome:"Freguês da casa",preco:[9,16],desc:function(n){return "Prata e ouro "+(5*Math.max(1,n))+"% mais fáceis nas mesas."}},
  {id:"tampa",nome:"Tampa reforçada",preco:[22],desc:function(){return "Uma vez por duelo, a garrafa não estoura em você."}},
  {id:"gelo",nome:"Gelo no balde",preco:[10,18],desc:function(n){return "Nos duelos, a garrafa aguenta "+(10*Math.max(1,n))+"% a mais."}},
  {id:"saca",nome:"Saca-rolhas",preco:[12,20],desc:function(n){return "Cada duelo começa com você +"+(5*Math.max(1,n))+" pontos."}},
  {id:"bolso",nome:"Bolso fundo",preco:[20],desc:function(){return "+1 espaço para itens (4 no total)."}},
  {id:"ficha",nome:"Ficha extra na máquina",preco:[25],desc:function(){return "O caça-níquel mostra +1 opção."}},
  {id:"garcom",nome:"Garçom amigo",preco:[24],desc:function(){return "Cada duelo vencido rende 1 item comum."}},
  {id:"frio",nome:"Sangue frio",preco:[15],desc:function(){return "Contra os chefes, a garrafa aguenta +8 pontos."}},
  {id:"gorjeta",nome:"Gorjeta generosa",preco:[15,25],desc:function(n){return "+"+(10*Math.max(1,n))+"% de fichas ganhas."}}];
function lerSave(){var d=null;try{d=JSON.parse(localStorage.getItem(SAVE_K))}catch(e){}
  d=d&&typeof d==="object"?d:{};d.v=1;d.fichas=d.fichas|0;d.nv=d.nv||{};d.st=d.st||{};
  ["noitadas","vitorias","duelos","fases","ganhas"].forEach(function(k){d.st[k]=d.st[k]|0});
  if(typeof d.nome!=="string")d.nome=(lerNomes()[0]||"");return d}
function gravaSave(d){try{localStorage.setItem(SAVE_K,JSON.stringify(d))}catch(e){}}
function nivel(id){return (lerSave().nv[id]|0)}
function ganhaFichas(n,motivo){   // credita na hora (sair no meio da noitada não perde o que já ganhou)
  if(!n)return;if(n>0)n=Math.round(n*(1+.1*nivel("gorjeta")));var d=lerSave();d.fichas+=n;d.st.ganhas+=n;gravaSave(d);if(R)R.fichas=(R.fichas||0)+n;
}
function contaSt(k,n){var d=lerSave();d.st[k]=(d.st[k]|0)+(n||1);gravaSave(d)}
function fichasTxt(n){return '<i></i>'+n}
function psPerfil(){var d=lerSave();$("ps-nomej").value=d.nome;$("ps-fichas").innerHTML=fichasTxt(d.fichas)}
$("ps-nomej").addEventListener("change",function(){var d=lerSave();d.nome=this.value.trim().slice(0,14);gravaSave(d)});
$("ps-balcao").addEventListener("click",function(){$("balcao").classList.remove("stats");abreBalcao()});
function abreBalcao(){$("bc-colar").hidden=true;$("bc-msg").textContent="";pintaBalcao();$("balcao").hidden=false;$("balcao").scrollTop=0}
function pintaBalcao(ok){
  var d=lerSave();$("bc-fichas").innerHTML=fichasTxt(d.fichas);
  $("bc-lista").innerHTML=UPG.slice().sort(function(a,b){var pa=a.preco[d.nv[a.id]|0],pb=b.preco[d.nv[b.id]|0];return (pa==null?1e9:pa)-(pb==null?1e9:pb)}).map(function(u){
    var n=d.nv[u.id]|0,max=u.preco.length,pr=u.preco[n],pips="";
    for(var k=0;k<max;k++)pips+='<b'+(k<n?' class="on"':'')+'></b>';
    return '<div class="bc-item'+(n>=max?' max':'')+(ok===u.id?' comprou':'')+'"><i class="bc-ic" style="background-image:var(--vt-'+u.id+')"></i><div class="bc-nome px">'+u.nome+'</div><div class="bc-desc">'+u.desc(n)+'</div><div class="bc-nv">'+pips+'</div>'+
      (n>=max?'<button type="button" class="rolar px opc" disabled>MÁX.</button>':'<button type="button" class="rolar px" data-upg="'+u.id+'"'+(d.fichas<pr?' disabled':'')+'><i style="font-style:normal">'+pr+'</i> fichas</button>')+'</div>';
  }).join("");
  $("bc-nome").textContent=(d.nome||"Jogador")+": suas noitadas";
  var st=d.st;
  $("bc-stats").innerHTML='<span>Noitadas: <b>'+st.noitadas+'</b></span><span>Vitórias: <b>'+st.vitorias+'</b></span>'+
    '<span>Melhor: <b>'+melhorTxt(melhor())+'</b></span><span>Duelos vencidos: <b>'+st.duelos+'</b></span>'+
    '<span>Mesas e duelos: <b>'+st.fases+'</b></span><span>Fichas ganhas: <b>'+st.ganhas+'</b></span>';
}
$("bc-lista").addEventListener("click",function(e){
  var b=e.target.closest("[data-upg]");if(!b||b.disabled)return;
  var id=b.getAttribute("data-upg"),u=UPG.filter(function(x){return x.id===id})[0],d=lerSave(),n=d.nv[id]|0,pr=u.preco[n];
  if(pr==null||d.fichas<pr)return;
  d.fichas-=pr;d.nv[id]=n+1;gravaSave(d);somAnota(1);
  var o=centro(b);particulas(o.x,o.y,22,["#e3b341","#fff6dc"],{v:220});pintaBalcao(id);psPerfil();
});
$("bc-voltar").addEventListener("click",function(){$("balcao").hidden=true;psPerfil()});
$("ps-stats").addEventListener("click",function(){$("balcao").classList.add("stats");abreBalcao()});
/* mesa de treino */
var TREINO_K="matraq-treino-v1";
var TREINO={
  purim:{precos:[15,25],efeito:function(n){return "Prata e ouro "+(25+10*n)+"% mais perto"}},
  capivara:{precos:[10,18,28],efeito:function(n){return "Garrafa aguenta +"+(10+5*n)+" pontos"}},
  tamandua:{precos:[20,35],efeito:function(n){return "Língua "+(1+n)+"× por mesa"}},
  arara:{precos:[25],efeito:function(n){return "Caça-níquel com +"+(1+n)+" opç"+(n?"ões":"ão")}},
  lobo:{precos:[15,25],efeito:function(n){return "Desconto da maldição "+(2+.5*n).toString().replace(".",",")+"×"}},
  onca:{precos:[30],efeito:function(n){return n?"Bênção rara + item incomum":"Começa com 1 bênção rara"}}
};
function lerTreino(){try{return JSON.parse(localStorage.getItem(TREINO_K))||{}}catch(e){return {}}}
function nivHab(id){return lerTreino()[id]|0}
function abreTreino(){pintaTreino();$("treino").hidden=false;$("treino").scrollTop=0}
function pintaTreino(ok){
  var d=lerSave(),t=lerTreino();$("tr-fichas").innerHTML=fichasTxt(d.fichas);
  $("tr-lista").innerHTML=PERSOS.map(function(p){
    var T=TREINO[p.id],n=t[p.id]|0,max=T.precos.length,pr=T.precos[n],lib=persoLiberado(p.id),pips="";
    for(var k=0;k<max;k++)pips+='<b class="'+(k<n?"on":"")+'"></b>';
    var bt=!lib?'<button type="button" class="rolar px" disabled>🔒</button>':
      n>=max?'<button type="button" class="rolar px" disabled>MÁX</button>':
      '<button type="button" class="rolar px" data-tr="'+p.id+'"'+(d.fichas<pr?" disabled":"")+'><i style="font-style:normal">'+pr+'</i> fichas</button>';
    return '<div class="bc-item tr-item'+(lib?"":" trava")+(ok===p.id?" ok":"")+'"><i class="tr-ic" data-p="'+p.id+'"></i>'+
      '<div class="bc-nome px">'+(lib?p.nome+" · "+p.poder:"Bloqueado")+'</div>'+
      '<div class="bc-desc">'+(lib?T.efeito(n)+(n<max?' <span class="tr-prox">→ '+T.efeito(n+1)+'</span>':""):"Libere o personagem para treinar.")+'</div>'+
      '<div class="bc-nv">'+pips+'</div>'+bt+'</div>'}).join("");
  [].forEach.call($("tr-lista").querySelectorAll(".tr-ic"),function(el){var a=PERSO_ARTE&&PERSO_ARTE[el.dataset.p];if(a&&a.b){el.style.backgroundImage="url("+a.b.src+")";el.style.backgroundSize="400% 100%"}});
}
$("tr-lista").addEventListener("click",function(e){
  var b=e.target.closest("[data-tr]");if(!b||b.disabled)return;
  var id=b.dataset.tr,T=TREINO[id],t=lerTreino(),n=t[id]|0,pr=T.precos[n],d=lerSave();if(pr==null||d.fichas<pr)return;
  d.fichas-=pr;gravaSave(d);t[id]=n+1;try{localStorage.setItem(TREINO_K,JSON.stringify(t))}catch(x){}
  somFica(true);pintaTreino(id);psPerfil();
});
$("tr-voltar").addEventListener("click",function(){$("treino").hidden=true;psPerfil()});
$("ps-treino").addEventListener("click",abreTreino);
// código de backup: save + personagens liberados + melhor noitada
function codigoSave(){
  var o={s:lerSave(),p:null,m:melhor()};try{o.p=JSON.parse(localStorage.getItem("matraq-perso-v1"))}catch(e){}
  o.rc=recorde();return "MTQ1-"+btoa(unescape(encodeURIComponent(JSON.stringify(o))));
}
$("bc-copia").addEventListener("click",function(){
  var c=codigoSave(),msg=$("bc-msg");
  function mostra(){$("bc-colar").hidden=false;$("bc-cod").value=c;$("bc-cod").select();msg.textContent="Copie o código acima."}
  mostra();
  if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(c).then(function(){msg.textContent="Código copiado. No outro aparelho, toque em COLAR CÓDIGO."},function(){});
});
$("bc-cola").addEventListener("click",function(){$("bc-colar").hidden=false;$("bc-cod").value="";$("bc-cod").focus();$("bc-msg").textContent=""});
$("bc-importa").addEventListener("click",function(){
  var t=$("bc-cod").value.trim().replace(/\s+/g,""),msg=$("bc-msg");
  try{
    if(t.indexOf("MTQ1-")!==0)throw 0;
    var o=JSON.parse(decodeURIComponent(escape(atob(t.slice(5)))));if(!o||!o.s||typeof o.s!=="object")throw 0;
    gravaSave(o.s);if(o.p)localStorage.setItem("matraq-perso-v1",JSON.stringify(o.p));
    if(o.m>melhor())localStorage.setItem("matraq-melhor-v7",String(o.m));if(o.rc>recorde())localStorage.setItem(RECORDE_K,String(o.rc));
    msg.textContent="Progresso carregado!";somFim();pintaBalcao();psPerfil();
  }catch(e){msg.textContent="Código inválido. Confira se copiou inteiro.";somAnota(0)}
});

