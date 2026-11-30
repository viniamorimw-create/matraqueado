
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
  /* outras cenas em HQ (ex.: cutscene-gato.html, depois do Black Cat) */
  var cbC=null,frC=null;
  window.MQCena=function(arq,fim){cbC=fim||null;if(frC)frC.remove();
    frC=document.createElement("iframe");frC.id="abertura-hq";frC.title="Cena";frC.src=arq+"?embed";document.body.appendChild(frC)};
  addEventListener("message",function(e){if(e.data!=="cena-fim"||!frC)return;frC.remove();frC=null;var f=cbC;cbC=null;if(f)f()});
  addEventListener("DOMContentLoaded",function(){
    var ab=document.getElementById("ini-abertura");if(ab)ab.onclick=function(){MQAbertura()};
    var tst=document.getElementById("tst");if(!tst)return;
    var bt=document.createElement("button");bt.type="button";bt.textContent="Ver abertura";
    bt.onclick=function(){tst.hidden=true;MQAbertura(function(){var t=document.getElementById("ini-tuto");if(t)t.click()})};
    (tst.querySelector("section,div")||tst).appendChild(bt);
    var bt2=document.createElement("button");bt2.type="button";bt2.textContent="Ver cena do Black Cat";
    bt2.onclick=function(){tst.hidden=true;MQCena("cutscene-gato.html")};
    (tst.querySelector("section,div")||tst).appendChild(bt2);
  });
})();
