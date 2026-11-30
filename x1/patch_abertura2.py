# abertura (HQ) dentro do jogo: aparece no primeiro acesso, antes do tutorial; "VAMOS JOGAR?" abre o tutorial
p='/home/claude/bozo/Matraqueado.html';s=open(p,encoding='utf-8').read()
a='abrirTuto()}   // primeiro acesso'
assert s.count(a)==1
s=s.replace(a,'setTimeout(function(){var v;try{v=localStorage.getItem("matraq-abertura-v1")}catch(e){v=1}(window.MQAbertura&&!v)?MQAbertura(abrirTuto):abrirTuto()},0)}   // primeiro acesso: abertura e depois tutorial')
css='#abertura-hq{position:fixed;inset:0;z-index:9500;border:0;width:100%;height:100%;background:#0b0507}'
i=s.index('</style>');s=s[:i]+css+s[i:]
js='''<script>
/* abertura em HQ (cutscene.html num quadro por cima do jogo) */
(function(){
  var cb=null,fr=null;
  window.MQAbertura=function(fim){
    cb=fim||null;if(fr)fr.remove();
    fr=document.createElement("iframe");fr.id="abertura-hq";fr.title="Abertura";fr.src="cutscene.html?embed";
    document.body.appendChild(fr);
  };
  addEventListener("message",function(e){
    if(e.data!=="abertura-fim"||!fr)return;
    fr.remove();fr=null;try{localStorage.setItem("matraq-abertura-v1","1")}catch(x){}var f=cb;cb=null;if(f)f();
  });
  addEventListener("DOMContentLoaded",function(){
    var tst=document.getElementById("tst");if(!tst)return;
    var bt=document.createElement("button");bt.type="button";bt.textContent="Ver abertura";
    bt.onclick=function(){tst.hidden=true;MQAbertura(function(){var t=document.getElementById("ini-tuto");if(t)t.click()})};
    (tst.querySelector("section,div")||tst).appendChild(bt);
  });
})();
</script>'''
k=s.index('</head>');s=s[:k]+js+s[k:]
a='<button class="opc px cf" id="ini-regras" type="button"><span>Regras</span><b>?</b></button>'
assert s.count(a)==1
s=s.replace(a,a+'\n    <button class="opc px cf" id="ini-abertura" type="button"><span>Ver abertura</span><b>▶</b></button>')
s=s.replace('addEventListener("DOMContentLoaded",function(){\n    var tst','addEventListener("DOMContentLoaded",function(){\n    var ab=document.getElementById("ini-abertura");if(ab)ab.onclick=function(){MQAbertura()};\n    var tst',1)
open(p,'w',encoding='utf-8').write(s);print('ok abertura hq')
