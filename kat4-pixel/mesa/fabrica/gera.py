import time
# gera kat4-pixel/mesa/index.html: o Matraqueado (modo clássico, visual da Noitada) aberto como janela de partida da Bancada
# copia o jogo da raiz do repositório, acerta os caminhos, isola o localStorage (não mexe nos saves do jogo de verdade) e liga a ponte com a Bancada
import os, re
R='/home/claude/matraqueado/'; s=open(R+'index.html',encoding='utf-8').read()
s=s.replace('"assets/','"../../assets/').replace('(assets/','(../../assets/')
s=s.replace('"cutscene','"../../cutscene').replace('(cutscene','(../../cutscene')
s=s.replace('"serviceWorker"in navigator&&','false&&').replace('href="manifest.webmanifest"','href="../../manifest.webmanifest"')
shim='''<script>/* janela de mesa da Bancada: memória própria, sem tocar nos saves do jogo */(function(){var m={"matraqueado-tutorial-v1":"1","matraq-abertura-v1":"1","matraq-classico-ok":"85","matraq-tuto-noite-v1":"1"};
var st={getItem:function(k){return Object.prototype.hasOwnProperty.call(m,k)?m[k]:null},setItem:function(k,v){m[k]=String(v)},removeItem:function(k){delete m[k]},clear:function(){m={}},key:function(i){return Object.keys(m)[i]||null},get length(){return Object.keys(m).length}};
try{Object.defineProperty(window,"localStorage",{value:st,configurable:true})}catch(e){}})();</script>'''
s=s.replace('<head>','<head>'+shim,1)
ponte='''<style>
#mqBarra{position:relative;z-index:5;display:none;margin:2px 8px 4px;padding:3px 6px;border:2px solid #d0a040;background:#1a0508ee;font:700 13px/1.25 system-ui,sans-serif;color:#ffe7b0;text-align:center}
#mqBarra b{color:#ffd36b} #mqBarra.minha{background:#6a1410f2} #mqBarra .ord{display:inline-flex;flex-wrap:wrap;gap:4px;justify-content:center;margin-left:6px;vertical-align:middle;font-weight:600;font-size:11px}
#mqBarra .ord span{padding:1px 6px;border:1px solid #6b4a36;background:#2a0d10} #mqBarra .ord span.vez{border-color:#ffd36b;color:#ffd36b} #mqBarra .ord span.eu{text-decoration:underline}
html.mqMesa,html.mqMesa *{touch-action:manipulation}
html.mqMesa,html.mqMesa body{height:auto!important;min-height:100%;overflow-y:auto!important;-webkit-overflow-scrolling:touch}
html.mqMesa .pagina{height:auto!important;min-height:100vh}
html.mqMesa .app,html.mqMesa .pagina{overflow:visible!important}
html.mqMesa .cartela{flex:1 0 auto!important;min-height:300px!important}
html.mqMesa .cartela .bozo{min-height:230px!important}
html.mqMesa .cartela .casa{min-height:52px!important}
html.mqMesa .cartela .casa strong{font-size:13px!important} html.mqMesa .cartela .casa b{font-size:20px!important}
body.mqEspera #btn-rolar,body.mqEspera #btn-copo{filter:grayscale(.7) brightness(.65)} body.mqEspera #dados,body.mqEspera #tabela{pointer-events:none}
#mqIni{position:fixed;inset:0;z-index:9100;display:none;align-items:center;justify-content:center;background:#0a0304e0;font:700 15px/1.3 system-ui,sans-serif;color:#ffe7b0}
#mqIni .mqcx{width:min(86%,330px);padding:16px;background:#2a0d10;border:3px solid #d0a040;box-shadow:0 0 0 3px #120709}
#mqIni h2{margin:0 0 4px;font-size:19px;color:#ffd36b;text-align:center;letter-spacing:1px} #mqIni p{margin:0 0 10px;text-align:center;color:#d9b98a;font-weight:500;font-size:13px}
#mqIni .mqlin{display:flex;min-height:36px;align-items:center;gap:10px;padding:5px 6px;margin:4px 0;background:#1a0709} #mqIni .mqlin.top{outline:2px solid #ffd36b} #mqIni .mqlin .mqn{flex:1}
#mqIni .mqdd{display:inline-grid;flex:none;grid-template:repeat(3,1fr)/repeat(3,1fr);width:30px;height:30px;padding:3px;box-sizing:border-box;background:#fff3d6;border:2px solid #7a4a2a;border-radius:5px}
#mqIni .mqdd .mqp{display:block;width:6px;height:6px;margin:auto;border-radius:50%;background:transparent} #mqIni .mqdd .mqp.on{background:#3a0a10} #mqIni .mqfim{margin-top:10px;text-align:center;color:#ffd36b;font-size:17px;min-height:22px}
</style><div id="mqBarra"></div><div id="mqIni"><div class="mqcx"><h2>QUEM COMEÇA?</h2><p>Cada um tira um dado. O maior começa.</p><div id="mqIniL"></div><div class="mqfim" id="mqIniF"></div></div></div>
<script>/* ponte com a Bancada (KAT4 pixel) */(function(){var q=new URLSearchParams(location.search);if(!q.has("mesa"))return;document.documentElement.classList.add("mqMesa");
var multi=q.has("multi");
function env(m){try{m.mq="mesa";parent.postMessage(m,"*")}catch(e){}}
var EU=0,ORD=[],seq=0,base=null,fila={},avisouFim=false,iniciado=false;
function X(){return window.MQX}
function pts(){try{return X().total(X().estado().scores[multi?EU:0])}catch(e){return 0}}
addEventListener("load",function(){setTimeout(function(){
  if(!multi){var n=document.getElementById("ini-nome1");if(n)n.value=(q.get("nome")||"Purim").slice(0,12);var b=document.getElementById("ini-comecar");if(b)b.click()}
  else{var ini=document.getElementById("inicio");if(ini)ini.hidden=true;var tp=document.querySelector("header.topo"),br=document.getElementById("mqBarra");if(tp&&br)tp.parentNode.insertBefore(br,tp.nextSibling)}
  var mn=document.getElementById("btn-novo");if(mn)mn.style.visibility="hidden";
  env({tipo:"pronto"})},300)});
/* ---- modo mesa online ---- */
var PIN={1:[4],2:[0,8],3:[0,4,8],4:[0,2,6,8],5:[0,2,4,6,8],6:[0,2,3,5,6,8]};
function dado(v){var h='<span class="mqdd">';for(var i=0;i<9;i++)h+='<span class="mqp'+(PIN[v].indexOf(i)>=0?" on":"")+'"></span>';return h+"</span>"}
function esc(t){return String(t).replace(/[<>&]/g,"")}
function quemComeca(jog,cb){ /* jog: [{nome, dados:[1º, desempates...]}] já na ordem final; o primeiro começa */
  var el=document.getElementById("mqIni"),L=document.getElementById("mqIniL"),F=document.getElementById("mqIniF");el.style.display="flex";F.textContent="";
  var t=0,giro=setInterval(function(){t++;L.innerHTML=jog.map(function(j){return '<div class="mqlin"><span class="mqn">'+esc(j.nome)+'</span>'+dado(1+Math.floor(Math.random()*6))+'</div>'}).join("");if(t>12){clearInterval(giro);mostra()}},90);
  function mostra(){var top=jog[0].dados,emp=jog.filter(function(j){return j.dados[0]===top[0]}).length>1;
    L.innerHTML=jog.map(function(j,i){var extra=emp&&j.dados[0]===top[0]?j.dados.slice(1,1+desempate(jog)).map(dado).join(""):"";return '<div class="mqlin'+(i===0?" top":"")+'"><span class="mqn">'+esc(j.nome)+'</span>'+dado(j.dados[0])+extra+'</div>'}).join("");
    F.textContent=(emp?"Empate! Desempate: ":"")+jog[0].nome+" começa!";setTimeout(function(){el.style.display="none";cb()},emp?3200:2400)}
}
function desempate(jog){var a=jog[0].dados,b=jog[1]?jog[1].dados:null,k=0;if(!b)return 0;while(k<a.length&&a[k]===b[k])k++;return k}
var LOOKS=[5];   /* cara de cada jogador na cena do duelo: os rivais do jogo, pela ordem da mesa */
function D(){return window.X1UI}
function meusPts(){try{var e=D().estado();return e?e.P[e.eu].tot:0}catch(x){return 0}}
if(multi)setInterval(function(){if(iniciado)env({tipo:"pontos",pts:meusPts()})},500);
else{setInterval(function(){if(!X())return;var S=X().estado();if(!S)return;env({tipo:"pontos",pts:pts()});if(S.fim&&!avisouFim){avisouFim=true;setTimeout(function(){env({tipo:"fim",pts:pts()})},2600)}},400)}
addEventListener("message",function(ev){var d=ev.data;if(!d||d.mq!=="bancada")return;
  if(d.tipo==="iniciar"&&!iniciado){EU=d.eu;ORD=d.jog.map(function(j){return j.nome});iniciado=true;
    quemComeca(d.jog,function(){D().abrirOnline({nomes:ORD,looks:ORD.map(function(n,i){return LOOKS[i%LOOKS.length]}),eu:EU,
      env:function(a){if(a.t==="fim"){if(!avisouFim){avisouFim=true;env({tipo:"pontos",pts:a.pts})}return}env({tipo:"acao",n:seq++,a:a})},
      aoFim:function(r){env({tipo:"fim",pts:r.pts})},aoSair:function(){env({tipo:"sair",pts:meusPts()})}});
      var f=fila;fila={};Object.keys(f).forEach(function(k){var b=k[0]==="b",i=+(b?k.slice(1):k);f[k].forEach(function(a){D().acao(i,a,b)})})})}
  else if(d.tipo==="acao"){if(D()&&D().estado())D().acao(d.de,d.a,!!d.bot);else (fila[(d.bot?"b":"")+d.de]=fila[(d.bot?"b":"")+d.de]||[]).push(d.a)}
  else if(d.tipo==="presenca"){if(D()&&D().estado())D().presenca(d.fora,d.host)}
  else if(d.tipo==="pular"){if(D()&&D().estado())D().pular(d.de)}});
/* fora da vez: copo, dados e cartela não respondem; menu do jogo fica fechado na mesa */
document.addEventListener("click",function(e){var t=e.target.closest&&e.target;if(!t)return;
  if(t.closest("#btn-sair")){e.stopImmediatePropagation();e.preventDefault();env({tipo:"sair",pts:pts()});return}
  if(t.closest("#btn-novo,#btn-bonus,#btn-mald")){e.stopImmediatePropagation();e.preventDefault();return}
  if(false&&multi&&t.closest("#btn-copo,#btn-rolar,#dados,#tabela")){var S=X()&&X().estado();if(!iniciado||!S||S.vez!==EU||S.fim){e.stopImmediatePropagation();e.preventDefault()}}},true);
})();</script>'''

gancho='/*[mesa]*/ try{Object.defineProperty(window,"X1UI",{get:function(){return X1UI},configurable:true})}catch(e){} window.MQX={estado:function(){return S},rolando:function(){return rolando},total:function(sc){return total(sc)},completo:function(sc){return completo(sc)},cats:function(){return CATS.map(function(c){return c.id})},'+\
 'iniciar:function(nomes){cancelaCena();R=null;recalcMods();modoItem=-1;S=novoEstado(nomes.length,nomes);vendo=0;fecharInicio();desenha();window.scrollTo(0,0)},'+\
 'rolar:function(d,g){S.guardado=g.slice();window.TESTE_PROX=d.slice();rolar()},guardar:function(g){S.guardado=g.slice();desenhaDados()},anotar:function(id){anotar(id)},'+\
 'pular:function(i){var sc=S.scores[i];CATS.forEach(function(c){if(sc[c.id]==null)sc[c.id]=0});MQX.ajusta();desenha()},'+\
 'ajusta:function(){if(S.fim)return;if(S.scores.every(completo)){S.fim=true;S.vez=0;var mx=Math.max.apply(null,S.scores.map(total));vendo=S.scores.map(total).indexOf(mx);desenha();return}'+\
 'var k=0;while(completo(S.scores[S.vez])&&k++<S.jogadores){S.vez=(S.vez+1)%S.jogadores;S.guardado=[false,false,false,false,false];S.jogadas=0;S.boca=false;vendo=S.vez}if(k)desenha()}};\n'
k=s.index('/*[save]*/ window.MQ={arte:')
s=s[:k]+gancho+s[k:]

s=s.replace('<meta name="viewport" content="width=device-width, initial-scale=1">','<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no">')

# --- duelo online: remendos no motor do X1 ---
X1P=[('function dif(){return Math.abs(J.eu.tot-J.ele.tot)}','function dif(){if(ONL)return onlDif();return Math.abs(J.eu.tot-J.ele.tot)}'),
 ('J.boca=todos;J.lances++;ocupado=false;desenha();','J.boca=todos;J.lances++;ocupado=false;desenha();if(ONL)ONL.env({t:"r",d:J.dados.slice(),g:J.guard.slice()});'),
 ('J.guard[i]=!J.guard[i];somTique();desenhaDados()});','J.guard[i]=!J.guard[i];somTique();desenhaDados();if(ONL)ONL.env({t:"g",g:J.guard.slice()})});'),
 ('var p=anota("eu",ci),x=','if(ONL)ONL.env({t:"a",c:ci});var p=anota("eu",ci),x='),
 ('await espera(650);if(f!==ficha)return;','await espera(650);if(f!==ficha)return;if(ONL){onlFimVez();return}'),
 ('$("placas").addEventListener("click",function(e){var b=e.target.closest("[data-v]");if(!b||J.vez!=="eu")return;','$("placas").addEventListener("click",function(e){var b=e.target.closest("[data-v]");if(!b)return;if(ONL){onlPlaca(b.getAttribute("data-v"));return}if(J.vez!=="eu")return;'),
 ('$("dica").innerHTML="<span>"+t+"</span>";','$("dica").innerHTML="<span>"+t+"</span>";if(ONL)onlDica();'),
 ('function desenhaPlacas(){','function desenhaPlacas(){if(ONL){onlPlacas();return}'),
 ('function desenhaItens(){','function desenhaItens(){if(ONL){$("itens").style.display="none";return}'),
 ('/*[eventos]*/ return {abrir:abrir,fechar:fechar,pintaVazia:pintaVazia};',open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'x1_online.js'),encoding='utf-8').read().replace('__BUILD__',time.strftime('%Y%m%d%H%M%S')))]
for a,b in X1P:
    assert s.count(a)==1, a[:60]
    s=s.replace(a,b)
i=s.rindex('</body>'); s=s[:i]+ponte+s[i:]
os.makedirs(R+'kat4-pixel/mesa',exist_ok=True); open(R+'kat4-pixel/mesa/index.html','w',encoding='utf-8').write(s); print(len(s))
