
/* ===== perfis (3 slots) ===== */
(function(){
  var SK="matraq-slots-v1",OK="mq-slot-ok";
  var CH=["matraq-save-v1","matraq-perso-v1","matraq-perso-ult","matraq-treino-v1","matraq-melhor-v7","matraq-recorde-v1",
          "general5-run-v2","general5-classico-v1","general5-recorde-v4","general5-nomes","general5-ultimo","matraq-tuto-noite-v1","matraq-semfim-v1","matraq-classico-ok","matraq-top5-v1"];
  var PER=["capivara","tamandua","arara","lobo","onca"];
  function $(i){return document.getElementById(i)}
  function lj(t){try{return JSON.parse(t)}catch(e){return null}}
  function ler(){var o=lj(localStorage.getItem(SK));if(!o||!o.s){o={ativo:null,s:[null,null,null]};
      var tem=CH.some(function(k){return localStorage.getItem(k)!=null&&k!=="general5-nomes"});
      if(tem){var n=(lj(localStorage.getItem("general5-nomes"))||[])[0]||((lj(localStorage.getItem("matraq-save-v1"))||{}).nome)||"Jogador 1";
        o.s[0]={nome:n,d:{}};o.ativo=0;grava(o)}}
    return o}
  function grava(o){try{localStorage.setItem(SK,JSON.stringify(o))}catch(e){}}
  function vivo(){var d={};CH.forEach(function(k){var v=localStorage.getItem(k);if(v!=null)d[k]=v});return d}
  function carrega(d){CH.forEach(function(k){if(d&&d[k]!=null)localStorage.setItem(k,d[k]);else localStorage.removeItem(k)})}
  function poeNome(n){localStorage.setItem("general5-nomes",JSON.stringify([n]));var sv=lj(localStorage.getItem("matraq-save-v1"))||{};sv.nome=n;localStorage.setItem("matraq-save-v1",JSON.stringify(sv));
    var i=$("ini-nome1");if(i)i.value=n}
  function dados(o,k){return k===o.ativo?vivo():(o.s[k]&&o.s[k].d)||{}}
  function esc(t){return String(t).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}
  var cbFim=null,modo=null;
  function rosto(id){try{var A=MQ.arte()[id]||MQ.arte().purim,b=A.b,k=64/b.h;
    return 'background-image:url('+b.src+');background-size:'+(b.w*4*k)+'px 64px;background-position:'+((64-b.w*k)/2)+'px 0'}catch(e){return ""}}
  function card(o,k){
    var sl=o.s[k],at=k===o.ativo;
    if(modo&&modo.k===k&&modo.t==="novo")return '<div class="sl-card"><span class="sl-num">SLOT '+(k+1)+'</span><form class="sl-form" data-f="novo"><div class="sl-msg">Nome do jogador</div><input maxlength="12" autocomplete="off" placeholder="Seu nome" required><div class="sl-bts"><button type="button" class="nao" data-a="cancela">VOLTAR</button><button type="submit">CRIAR</button></div></form></div>';
    if(modo&&modo.k===k&&modo.t==="del")return '<div class="sl-card"><span class="sl-num">SLOT '+(k+1)+'</span><div class="sl-form"><div class="sl-msg">Apagar <b>'+esc(sl.nome)+'</b>? Todo o progresso deste slot some.</div><div class="sl-bts"><button type="button" class="nao" data-a="cancela">VOLTAR</button><button type="button" data-a="apaga" data-k="'+k+'">APAGAR</button></div></div></div>';
    if(!sl)return '<button type="button" class="sl-card" data-a="novo" data-k="'+k+'"><span class="sl-num">SLOT '+(k+1)+'</span><span class="sl-vazio">— NOVO SAVE —</span></button>';
    var d=dados(o,k),sv=lj(d["matraq-save-v1"])||{},st=sv.st||{},pl=lj(d["matraq-perso-v1"])||{},lib=1+PER.filter(function(p){return pl[p]}).length,
        ult=d["matraq-perso-ult"]||"purim",rec=parseInt(d["matraq-recorde-v1"],10)||0,run=lj(d["general5-run-v2"]);
    return '<div role="button" tabindex="0" class="sl-card'+(at?' ativo':'')+'" data-a="usa" data-k="'+k+'"><span class="sl-num">SLOT '+(k+1)+'</span>'+
      '<span class="sl-rosto" style="'+rosto(ult)+'"></span><span class="sl-info"><div class="sl-nome">'+esc(sl.nome)+'</div>'+
      '<div class="sl-lin">Fichas <b>'+(sv.fichas|0)+'</b> · Personagens <b>'+lib+'/6</b></div>'+
      '<div class="sl-lin">Recorde <b>'+rec+'</b> · Noitadas <b>'+(st.noitadas|0)+'</b> · Vitórias <b>'+(st.vitorias|0)+'</b></div>'+
      (run&&run.R&&run.R.estado!=="fim"?'<div class="sl-run">Noitada em andamento</div>':'')+'</span>'+
      '<button type="button" class="sl-del" data-a="del" data-k="'+k+'" aria-label="Apagar slot">✕</button></div>';
  }
  function pinta(){var o=ler();$("mqperfis").innerHTML='<div class="sl-col"><h2 class="sl-tit">MATRAQUEADO</h2><div class="sl-sub px">Escolha seu jogo</div>'+[0,1,2].map(function(k){return card(o,k)}).join("")+'</div>';
    var f=$("mqperfis").querySelector("form input");if(f)f.focus()}
  function fecha(){$("mqperfis").hidden=true;modo=null;try{sessionStorage.setItem(OK,"1");sessionStorage.setItem("mq-titulo-ok","1")}catch(e){}var f=cbFim;cbFim=null;if(f)f()}
  function troca(o,k,novo){   // salva o slot ativo e carrega o k
    if(o.ativo!=null&&o.s[o.ativo]){o.s[o.ativo].d=vivo()}
    var precisa=o.ativo!=null&&o.ativo!==k;
    if(novo){o.s[k]={nome:novo,d:{}};if(precisa)carrega({});}
    else if(precisa)carrega(o.s[k].d);
    o.ativo=k;if(o.s[k])o.s[k].d={};grava(o);if(novo)poeNome(novo);else{var n=o.s[k].nome;poeNome(n)}
    return precisa;
  }
  function acao(e){
    var el=e.target.closest("[data-a]");if(!el)return;var a=el.getAttribute("data-a"),k=+el.getAttribute("data-k"),o=ler();
    if(a==="del"){e.stopPropagation();modo={t:"del",k:k};pinta();return}
    if(a==="cancela"){modo=null;pinta();return}
    if(a==="novo"){modo={t:"novo",k:k};pinta();return}
    if(a==="apaga"){if(k===o.ativo){carrega({});o.ativo=null}o.s[k]=null;grava(o);modo=null;
      if(!o.s.some(Boolean)){pinta();return}pinta();return}
    if(a==="usa"){var rl=troca(o,k);try{sessionStorage.setItem(OK,"1");sessionStorage.setItem("mq-titulo-ok","1")}catch(x){}if(rl){location.reload();return}fecha()}
  }
  function cria(e){e.preventDefault();var n=e.target.querySelector("input").value.trim().slice(0,12);if(!n)return;
    var o=ler(),k=modo.k,rl=troca(o,k,n);try{sessionStorage.setItem(OK,"1");sessionStorage.setItem("mq-titulo-ok","1")}catch(x){}if(rl){try{sessionStorage.setItem("mq-abre-abertura","1")}catch(x){}location.reload();return}fecha();abertura()}
  window.MQSlots={abrir:function(cb,forca){
      var o=ler();
      if(cb&&!forca&&o.ativo!=null){var ok=null;try{ok=sessionStorage.getItem(OK)}catch(e){}if(ok){cb();return}}
      cbFim=cb||null;modo=null;pinta();$("mqperfis").hidden=false}};
  var d=document.createElement("div");d.id="mqperfis";d.hidden=true;d.className="px";document.body.appendChild(d);
  d.addEventListener("click",acao);d.addEventListener("submit",cria);
  function abertura(){var dep=function(){if(window.MQ)MQ.abrirTuto()};if(window.MQAbertura)MQAbertura(dep);else dep()}
  function titulo(on){var i=$("inicio");if(i)i.classList.toggle("titulo",!!on)}
  var sair=$("ini-sair");if(sair)sair.addEventListener("click",function(){titulo(true)});
  var veio=false;
  $("tt-novo").addEventListener("click",function(){MQSlots.abrir(function(){titulo(false)},true)});
  $("tt-opc").addEventListener("click",function(){veio=true;titulo(false);var c=$("ini-cfg");if(c)c.click()});
  $("ini-voltar").addEventListener("click",function(){if(veio){veio=false;setTimeout(function(){titulo(true)},0)}});
  $("tt-sair").addEventListener("click",function(){var b=this;try{window.close()}catch(e){}setTimeout(function(){b.textContent="FECHE A ABA PARA SAIR"},350)});
  // botão Regras (antigo Tutorial) abre as regras; o tutorial vai para Opções
  document.addEventListener("click",function(e){if(!e.isTrusted)return;var t=e.target.closest&&e.target.closest("#ini-tuto");if(!t)return;
    e.stopPropagation();e.preventDefault();var r=$("ini-regras");if(r)r.click()},true);
  var t2=$("ini-tuto2");if(t2)t2.addEventListener("click",function(){var c=$("ini-voltar");if(c)c.click();setTimeout(function(){var t=$("ini-tuto");if(t)t.click()},50)});
  // ao abrir o app (fora do primeiro acesso): escolhe o slot
  var tuto=null,ok=null;try{tuto=localStorage.getItem("matraqueado-tutorial-v1");ok=sessionStorage.getItem(OK)}catch(e){}
  var tok=null,pend=null;try{tok=sessionStorage.getItem("mq-titulo-ok");pend=sessionStorage.getItem("mq-abre-abertura");sessionStorage.removeItem("mq-abre-abertura")}catch(e){}var o=ler();if(pend)setTimeout(abertura,0);else if(!tok)titulo(true);else if(o.ativo==null)MQSlots.abrir(null)
})();

/* ===== password estilo SNES: 16 caracteres ===== */
(function(){
  var AL="23456789ABCDEFGHJKLMNPQRSTUVWXYZ@#$%",B=36n,LEN=16;
  var UP=[["meta",5],["pavio",3],["gorj",3],["benc",2],["item",1],["chance",1],["sorte",2],["mao",3],["bocab",2],["sena",2],["risco",1],["fregues",2],["tampa",1],["gelo",2],["saca",2],["bolso",1],["ficha",1],["garcom",1],["frio",1],["gorjeta",2]];
  var TR=[["purim",2],["capivara",3],["tamandua",2],["arara",1],["lobo",2],["onca",1]];
  var PER=["capivara","tamandua","arara","lobo","onca"];
  var RAD=[1000,32,8,2001,201].concat(UP.map(function(u){return u[1]+1}),TR.map(function(t){return t[1]+1}));
  var T=RAD.reduce(function(a,r){return a*BigInt(r)},1n),M=B**BigInt(LEN),K=M/T,A=25214903917n,C=987654321987n;
  function inv(a,m){var t=0n,nt=1n,r=m,nr=a%m;while(nr){var q=r/nr;var x=t-q*nt;t=nt;nt=x;x=r-q*nr;r=nr;nr=x}return (t%m+m)%m}
  var AI=inv(A,M);
  function chk(n){return ((n^(n>>17n))*2654435761n+40503n)%K}
  function lj(t){try{return JSON.parse(t)}catch(e){return null}}
  function li(k){return parseInt(localStorage.getItem(k),10)||0}
  function valores(){var sv=lj(localStorage.getItem("matraq-save-v1"))||{},nv=sv.nv||{},pl=lj(localStorage.getItem("matraq-perso-v1"))||{},tr=lj(localStorage.getItem("matraq-treino-v1"))||{},bits=0;
    PER.forEach(function(p,i){if(pl[p])bits|=1<<i});
    var v=[Math.min(999,sv.fichas|0),bits,Math.min(7,li("matraq-melhor-v7")),Math.min(2000,Math.floor(li("matraq-recorde-v1")/5)),Math.min(200,Math.floor(li("general5-recorde-v4")/5))];
    UP.forEach(function(u){v.push(Math.min(u[1],nv[u[0]]|0))});TR.forEach(function(t){v.push(Math.min(t[1],tr[t[0]]|0))});return v}
  function gera(){var v=valores(),n=0n;for(var i=v.length-1;i>=0;i--)n=n*BigInt(RAD[i])+BigInt(v[i]);
    var x=((n*K+chk(n))*A+C)%M,out="";for(var j=0;j<LEN;j++){out=AL[Number(x%B)]+out;x/=B}return out}
  function le(cod){if(cod.length!==LEN)return null;var x=0n;for(var j=0;j<LEN;j++){var c=AL.indexOf(cod[j]);if(c<0)return null;x=x*B+BigInt(c)}
    var y=(((x-C)%M+M)*AI)%M,n=y/K;if(n>=T||y%K!==chk(n))return null;
    var v=[];for(var i=0;i<RAD.length;i++){v.push(Number(n%BigInt(RAD[i])));n/=BigInt(RAD[i])}return v}
  function aplica(v){var sv=lj(localStorage.getItem("matraq-save-v1"))||{};sv.fichas=v[0];sv.nv=sv.nv||{};
    UP.forEach(function(u,i){sv.nv[u[0]]=v[5+i]});localStorage.setItem("matraq-save-v1",JSON.stringify(sv));
    var pl={};PER.forEach(function(p,i){if(v[1]&(1<<i))pl[p]=1});localStorage.setItem("matraq-perso-v1",JSON.stringify(pl));
    var tr={};TR.forEach(function(t,i){tr[t[0]]=v[5+UP.length+i]});localStorage.setItem("matraq-treino-v1",JSON.stringify(tr));
    localStorage.setItem("matraq-melhor-v7",String(Math.max(v[2],li("matraq-melhor-v7"))));
    localStorage.setItem("matraq-recorde-v1",String(Math.max(v[3]*5,li("matraq-recorde-v1"))));
    localStorage.setItem("general5-recorde-v4",String(Math.max(v[4]*5,li("general5-recorde-v4"))))}
  function $(i){return document.getElementById(i)}
  var ab="gera",dig="",conf=false;
  function blocos(t,cur){var h="";for(var g=0;g<4;g++){h+="<span>";for(var j=0;j<4;j++){var i=g*4+j,c=t[i];h+='<i class="'+(c?"":"vaz")+(cur&&i===t.length?" cur":"")+'">'+(c?c.replace("<","&lt;"):"·")+'</i>'}h+="</span>"}return '<div class="se-cod">'+h+'</div>'}
  function pinta(msg){
    var h='<div class="sl-col"><h2 class="sl-tit">PASSWORD</h2><div class="se-abas px"><button type="button" data-ab="gera" class="'+(ab==="gera"?"on":"")+'">VER MEU</button><button type="button" data-ab="usa" class="'+(ab==="usa"?"on":"")+'">INSERIR</button></div>';
    if(ab==="gera")h+='<div class="se-caixa">'+blocos(gera())+'<div class="se-dica">Anote este código. Ele guarda fichas, Balcão, Mesa de treino, personagens liberados e recordes. A noitada em andamento não vai junto.</div></div>';
    else if(conf)h+='<div class="se-caixa">'+blocos(dig)+'<div class="sl-msg" style="margin-top:10px">Trocar o progresso deste slot pelo do password?</div></div><div class="sl-bts"><button type="button" class="nao" data-x="nao">NÃO</button><button type="button" data-x="sim">SIM</button></div>';
    else{h+='<div class="se-caixa">'+blocos(dig,1)+'</div><div class="se-erro">'+(msg||"")+'</div><div class="se-tec px">';
      for(var i=0;i<AL.length;i++)h+='<button type="button" data-c="'+i+'">'+AL[i]+'</button>';
      h+='<button type="button" class="apaga" data-x="apaga">←</button><button type="button" class="ok" data-x="ok">OK</button></div>'}
    h+='<button type="button" class="se-bt nao" data-x="fecha">VOLTAR</button></div>';$("mqsenha").innerHTML=h}
  var d=document.createElement("div");d.id="mqsenha";d.hidden=true;d.className="px";document.body.appendChild(d);
  d.addEventListener("click",function(e){var el=e.target.closest("button");if(!el)return;
    var a=el.getAttribute("data-ab"),c=el.getAttribute("data-c"),x=el.getAttribute("data-x");
    if(a){ab=a;conf=false;pinta();return}
    if(c!=null){if(dig.length<LEN)dig+=AL[+c];pinta();return}
    if(x==="apaga"){dig=dig.slice(0,-1);pinta();return}
    if(x==="ok"){if(dig.length<LEN){pinta("Faltam "+(LEN-dig.length)+" caracteres.");return}if(!le(dig)){pinta("Password inválido. Confira os caracteres.");return}conf=true;pinta();return}
    if(x==="nao"){conf=false;pinta();return}
    if(x==="sim"){aplica(le(dig));try{sessionStorage.setItem("mq-slot-ok","1")}catch(e){}location.reload();return}
    if(x==="fecha"){d.hidden=true}});
  var bt=$("ini-senha");if(bt)bt.addEventListener("click",function(){ab="gera";dig="";conf=false;pinta();d.hidden=false});
  window.MQSenha={gera:gera,le:le,T:T,K:K};
})();
