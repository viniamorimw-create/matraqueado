/* Trava de acesso restrito do Matraqueado / KAT4verso.
   A senha não fica no código: só o hash SHA-256 dela. */
(function(){
  var H="8ff6212674bacd6314ecb21702fc92fc9374fc725de83e413d83b7f9e7214722",K="kat4-trava";
  try{ if(localStorage.getItem(K)===H) return; }catch(e){}
  var st=document.createElement("style");
  st.id="trava-css";
  st.textContent="html,body{overflow:hidden!important}body>*:not(#trava){visibility:hidden!important}"+
  "#trava{position:fixed;inset:0;z-index:2147483647;display:flex;align-items:center;justify-content:center;background:#120c10;color:#f3e3c3;font-family:'Courier New',monospace;visibility:visible!important;padding:20px;box-sizing:border-box}"+
  "#trava .cx{width:min(360px,100%);text-align:center;background:#24161c;border:4px solid #000;box-shadow:0 0 0 4px #6b3a2a,0 8px 0 4px #000;padding:26px 20px}"+
  "#trava h1{font-size:20px;margin:0 0 14px;line-height:1.3;color:#ffd36b;text-shadow:2px 2px 0 #000}"+
  "#trava p{margin:0 0 18px;font-size:14px;letter-spacing:2px;color:#c9a98a}"+
  "#trava input{width:100%;box-sizing:border-box;font:16px 'Courier New',monospace;padding:10px;border:3px solid #000;background:#f3e3c3;color:#120c10;text-align:center;margin-bottom:12px}"+
  "#trava button{width:100%;font:bold 16px 'Courier New',monospace;padding:10px;border:3px solid #000;background:#b8452f;color:#fff;cursor:pointer;box-shadow:0 4px 0 #000}"+
  "#trava button:active{transform:translateY(3px);box-shadow:0 1px 0 #000}"+
  "#trava .err{min-height:18px;margin-top:10px;font-size:13px;color:#ff7a6b}";
  (document.head||document.documentElement).appendChild(st);
  function hex(b){return Array.prototype.map.call(new Uint8Array(b),function(x){return("0"+x.toString(16)).slice(-2)}).join("")}
  function monta(){
    if(document.getElementById("trava"))return;
    var d=document.createElement("div");d.id="trava";
    d.innerHTML='<form class="cx" autocomplete="off"><h1>Estamos trabalhando em novas atualizações</h1><p>ACESSO RESTRITO</p><input type="password" placeholder="Senha" aria-label="Senha"><button type="submit">ENTRAR</button><div class="err"></div></form>';
    document.body.appendChild(d);
    var f=d.querySelector("form"),i=d.querySelector("input"),er=d.querySelector(".err");
    setTimeout(function(){i.focus()},50);
    f.addEventListener("submit",function(ev){
      ev.preventDefault();
      crypto.subtle.digest("SHA-256",new TextEncoder().encode(i.value.trim())).then(function(b){
        if(hex(b)===H){
          try{localStorage.setItem(K,H)}catch(e){}
          d.remove();st.remove();
        }else{er.textContent="Senha incorreta";i.value="";i.focus()}
      });
    });
  }
  if(document.body)monta();else document.addEventListener("DOMContentLoaded",monta);
})();
