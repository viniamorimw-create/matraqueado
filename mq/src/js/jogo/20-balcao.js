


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
function nivel(id){if(R&&!R.semfim)return 0;return (lerSave().nv[id]|0)}   // Balcão só vale na Noitada sem fim
function ganhaFichas(n,motivo){   // credita na hora (sair no meio da noitada não perde o que já ganhou)
  if(!n||(R&&!R.semfim))return;   // fichas (Balcão e Mesa de treino) só existem na Noitada sem fim
  if(n>0)n=Math.round(n*(1+.1*nivel("gorjeta")));var d=lerSave();d.fichas+=n;d.st.ganhas+=n;gravaSave(d);if(R)R.fichas=(R.fichas||0)+n;
}
function contaSt(k,n){var d=lerSave();d.st[k]=(d.st[k]|0)+(n||1);gravaSave(d)}
function fichasTxt(n){return '<i></i>'+n}
$("ps-nomej").addEventListener("change",function(){var d=lerSave();d.nome=this.value.trim().slice(0,14);gravaSave(d)});
var SO_VER=false;   // seleção de personagem: Balcão e Mesa de treino só mostram; comprar, só nas portas da Noitada sem fim
function avisoVer(){return SO_VER?'<div class="bc-ver px">Só dá para comprar durante a Noitada sem fim, quando aparecer a mesa dele.</div>':""}
$("ps-balcao").addEventListener("click",function(){SO_VER=true;abreBalcao()});
function abreBalcao(){pintaBalcao();$("balcao").hidden=false;$("balcao").scrollTop=0}
function pintaBalcao(ok){
  var d=lerSave();$("bc-fichas").innerHTML=fichasTxt(d.fichas);
  $("bc-lista").innerHTML=UPG.slice().sort(function(a,b){var pa=a.preco[d.nv[a.id]|0],pb=b.preco[d.nv[b.id]|0];return (pa==null?1e9:pa)-(pb==null?1e9:pb)}).map(function(u){
    var n=d.nv[u.id]|0,max=u.preco.length,pr=u.preco[n],pips="";
    for(var k=0;k<max;k++)pips+='<b'+(k<n?' class="on"':'')+'></b>';
    return '<div class="bc-item'+(n>=max?' max':'')+(ok===u.id?' comprou':'')+'"><i class="bc-ic" style="background-image:var(--vt-'+u.id+')"></i><div class="bc-nome px">'+u.nome+'</div><div class="bc-desc">'+u.desc(n)+'</div><div class="bc-nv">'+pips+'</div>'+
      (n>=max?'<button type="button" class="rolar px opc" disabled>MÁX.</button>':'<button type="button" class="rolar px" data-upg="'+u.id+'"'+(d.fichas<pr||SO_VER?' disabled':'')+'><i style="font-style:normal">'+pr+'</i> fichas</button>')+'</div>';
  }).join("");
  $("bc-lista").insertAdjacentHTML("afterbegin",avisoVer());
}
$("bc-lista").addEventListener("click",function(e){
  var b=e.target.closest("[data-upg]");if(!b||b.disabled||SO_VER)return;
  var id=b.getAttribute("data-upg"),u=UPG.filter(function(x){return x.id===id})[0],d=lerSave(),n=d.nv[id]|0,pr=u.preco[n];
  if(pr==null||d.fichas<pr)return;
  d.fichas-=pr;d.nv[id]=n+1;gravaSave(d);somAnota(1);
  var o=centro(b);particulas(o.x,o.y,22,["#e3b341","#fff6dc"],{v:220});pintaBalcao(id);psPerfil();
});
$("bc-voltar").addEventListener("click",function(){$("balcao").hidden=true;SO_VER=false;psPerfil();this.textContent="VOLTAR";
  if(R&&R.semfim&&R.estado==="blackcat"&&R.salas[R.fase]&&R.salas[R.fase].tipo==="blackcat"){recalcMods();sfSegue()}});   // porta do Black Cat na Noitada sem fim
