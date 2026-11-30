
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
    var ab=document.getElementById("ini-abertura");if(ab)ab.onclick=function(){MQAbertura()};
    var tst=document.getElementById("tst");if(!tst)return;
    var bt=document.createElement("button");bt.type="button";bt.textContent="Ver abertura";
    bt.onclick=function(){tst.hidden=true;MQAbertura(function(){var t=document.getElementById("ini-tuto");if(t)t.click()})};
    (tst.querySelector("section,div")||tst).appendChild(bt);
  });
})();
