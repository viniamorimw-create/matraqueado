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
ponte='''<script>/* ponte com a Bancada (KAT4 pixel): começa direto a partida e avisa os pontos e o fim */(function(){var q=new URLSearchParams(location.search);if(!q.has("mesa"))return;
function env(m){try{m.mq="mesa";parent.postMessage(m,"*")}catch(e){}}
function pts(){try{return total(S.scores[0])}catch(e){return 0}}
addEventListener("load",function(){setTimeout(function(){var n=document.getElementById("ini-nome1");if(n)n.value=(q.get("nome")||"Purim").slice(0,12);var b=document.getElementById("ini-comecar");if(b)b.click();env({tipo:"pronto"})},300)});
var avisouFim=false;setInterval(function(){if(typeof S==="undefined"||!S||(typeof R!=="undefined"&&R))return;env({tipo:"pontos",pts:pts()});if(S.fim&&!avisouFim){avisouFim=true;setTimeout(function(){env({tipo:"fim",pts:pts()})},2600)}},400);
document.addEventListener("click",function(e){if(e.target.closest&&e.target.closest("#btn-sair")){e.stopImmediatePropagation();e.preventDefault();env({tipo:"sair",pts:pts()})}},true);
})();</script>'''
i=s.rindex('</body>'); s=s[:i]+ponte+s[i:]
os.makedirs(R+'kat4-pixel/mesa',exist_ok=True); open(R+'kat4-pixel/mesa/index.html','w',encoding='utf-8').write(s); print(len(s))
