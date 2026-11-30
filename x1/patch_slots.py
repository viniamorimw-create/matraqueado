# Perfis (3 slots estilo SNES), menu principal novo e password de 16 caracteres
p='/home/claude/bozo/Matraqueado.html';s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s;assert s.count(a)==n,(a[:70],s.count(a));s=s.replace(a,b)

# ---- ganchos no script principal ----
rep('$("ini-cont").addEventListener("click",continuar);',
    '$("ini-cont").addEventListener("click",continuar);\nwindow.MQ={arte:function(){return PERSO_ARTE},abrirTuto:function(){abrirTuto()}};')
rep('var u=ultima(),b=$("ini-cont"),t,r,d,n=0;\n  b.hidden=!u;if(!u)return;',
    'var u=ultima(),b=$("ini-cont"),t,r,d,n=0;\n  b.hidden=!u;if(!u)return;b.querySelector(".ini-txt>span").textContent=u.m==="s"?"Continuar noitada":"Continuar clássico";')
rep('(window.MQAbertura&&!v)?MQAbertura(abrirTuto):abrirTuto()','void v')
# placar do clássico: não pede mais nome
rep("""(temNome?'<div class="pl-nome">'+esc(nomeJog(0))+'</div>':'<form class="pl-nomeform"><input id="pl-nome-in" maxlength="12" placeholder="Seu nome" autocomplete="off"><button type="submit">OK</button></form>')""",
    """'<div class="pl-nome">'+esc(nomeJog(0))+'</div>'""")

# ---- textos e botões do menu ----
rep('<span class="nt-tit"><i></i>MODO NOITADA<i></i></span>','<span class="nt-tit"><i></i>NOITADA<i></i></span>')
rep('if(!l1)return;','if(!l1)return;l1.textContent="Encare a noite na KAT4 House";l2.textContent="";return;')
rep('<span>Continuar partida</span>','<span>Continuar noitada</span>')
rep('<div id="ini-logo" role="img" aria-label="KAT4 House — Matraqueado"></div>','<div id="ini-logo" role="img" aria-label="KAT4 House — Matraqueado"></div>\n    <div id="ini-titulo"><button class="rolar px" id="tt-novo" type="button">NOVO JOGO</button><button class="px tt-bt" id="tt-opc" type="button">OPÇÕES</button><button class="px tt-bt" id="tt-sair" type="button">SAIR</button></div>')
rep('<h2 class="cfg-tit">Configurações</h2>','<h2 class="cfg-tit">Opções</h2>')
rep('<span>Configurações</span></button>\n    </div>','<span>Opções</span></button>\n    </div>\n    <button class="px" id="ini-sair" type="button">VOLTAR</button>')
rep('<i class="ini-ico" aria-hidden="true"></i><span>Tutorial</span>','<i class="ini-ico" aria-hidden="true"></i><span>Regras</span>')
rep('<button class="opc px cf" id="ini-abertura" type="button"><span>Ver abertura</span><b>▶</b></button>',
    '<button class="opc px cf" id="ini-abertura" type="button"><span>Ver abertura</span><b>▶</b></button>\n    <button class="opc px cf" id="ini-tuto2" type="button"><span>Tutorial</span><b>▶</b></button>\n    <button class="opc px cf" id="ini-senha" type="button"><span>Password</span><b>#</b></button>')

css = r'''
#inicio label[for="ini-nome1"]{display:none!important}
@media not all and (min-width:960px) and (min-aspect-ratio:4/3){#inicio{inset:0!important;left:0!important;right:0!important;top:0!important;bottom:0!important;width:auto!important;max-width:none!important;margin:0!important;border:0!important;border-radius:0!important;box-shadow:none!important}}
#inicio.cfg #ini-survival,#inicio.cfg #ini-cont{display:none!important}
#perso .ps-extras{display:none!important}
#perso .ps-card.trava,#perso .ps-card.trava.bt-aperta,#perso .ps-card.trava.bt-solta{filter:brightness(0) drop-shadow(0 0 0 #000)!important}
#inicio #ini-survival{min-height:84px!important;height:84px!important}
#inicio #ini-survival .nt-tit{font-size:28px!important}
#inicio #ini-survival .ini-txt small{font-size:16px!important}
#inicio #ini-survival #nt-l2{display:none!important}
#inicio #ini-cont{min-height:50px!important;height:50px!important}
#inicio #ini-cont .ini-txt>span{font-size:21px!important}
#inicio #ini-cont .ini-txt small{font-size:12px!important}
#inicio #ini-comecar{min-height:46px!important;height:46px!important}
#inicio #ini-comecar .ini-txt{font-size:22px!important}
#inicio #ini-tuto,#inicio #ini-cfg{min-height:40px!important;height:40px!important}
#inicio:not(.cfg):not(.so-menu) .col{gap:12px!important}
#inicio .sep{display:none!important}
#inicio .ini-dupla{gap:12px!important;--gapb:12px}
#inicio .ini-dupla #ini-comecar{width:100%!important}
#ini-sair{display:block;width:100%;margin:0;padding:5px 0;font-size:16px;letter-spacing:2px;color:#e8d3a8;background:rgba(20,6,8,.78);border:2px solid #7a5a2e;border-radius:4px;cursor:pointer}
#ini-sair:active{transform:translateY(2px)}
#inicio.titulo .col>*:not(#ini-logo):not(#ini-titulo):not(.capa){display:none!important}
#inicio:not(.titulo) #ini-titulo{display:none!important}
#ini-titulo{display:flex;flex-direction:column;gap:12px;margin-top:6px}
#inicio #tt-novo{background:linear-gradient(#a8262f,#6a1016)!important;color:#ffe7a8!important;border:3px solid #e3b341!important;box-shadow:inset 0 0 0 2px #000,0 0 12px rgba(227,179,65,.35),0 4px 0 #000!important;text-shadow:2px 2px 0 #000;width:100%!important;height:62px!important;min-height:62px!important;margin:0!important;font-size:30px!important;letter-spacing:2px;display:flex!important;align-items:center;justify-content:center}
#inicio #tt-novo::after{display:none!important}
.tt-bt{width:100%;height:46px;font-size:21px;letter-spacing:2px;color:#f3e3c3;background:rgba(20,6,8,.82);border:3px solid #a8782e;border-radius:4px;box-shadow:inset 0 0 0 2px #000,0 3px 0 #000;cursor:pointer}
.tt-bt:active{transform:translateY(2px)}
.inicio.cfg #ini-sair,.inicio.so-menu #ini-sair{display:none}
/* slots */
#mqperfis,#mqsenha{position:fixed;inset:0;z-index:9000;display:flex;align-items:center;justify-content:center;background:rgba(10,3,5,.95);overflow:auto;padding:14px}
#mqperfis[hidden],#mqsenha[hidden]{display:none}
.sl-col{width:min(100%,420px);display:flex;flex-direction:column;gap:12px}
.sl-tit{margin:0;text-align:center;font-family:var(--f-display);font-weight:400;font-size:34px;line-height:1;color:#fff2c8;text-shadow:3px 3px 0 #000;letter-spacing:1px}
.sl-sub{margin:-6px 0 4px;text-align:center;font-size:16px;color:#e3b341}
.sl-card{position:relative;display:flex;align-items:center;gap:12px;min-height:92px;padding:10px 12px;text-align:left;color:#f1d9a8;background:#1d0b0c;border:3px solid #6b4220;box-shadow:inset 0 0 0 2px #000,0 3px 0 #000;cursor:pointer;font:inherit}
.sl-card:active{transform:translateY(2px)}
.sl-card.ativo{border-color:#e3b341;box-shadow:inset 0 0 0 2px #000,0 0 10px rgba(227,179,65,.45),0 3px 0 #000}
.sl-num{position:absolute;left:-3px;top:-12px;padding:1px 7px;font-size:13px;color:#2a1208;background:#e3b341;border:2px solid #000}
.sl-rosto{flex:none;width:64px;height:64px;background-color:#2c1410;background-repeat:no-repeat;image-rendering:pixelated;border:2px solid #000}
.sl-info{flex:1;min-width:0}
.sl-nome{font-size:24px;line-height:1;color:#fff2c8;text-shadow:2px 2px 0 #000;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.sl-lin{margin-top:5px;font-size:15px;line-height:1.2;color:#e8d6b0}
.sl-lin b{color:#ffd75a;font-weight:400}
.sl-run{margin-top:3px;font-size:13px;color:#ff9a7a}
.sl-vazio{flex:1;text-align:center;font-size:24px;letter-spacing:2px;color:#a88a5c}
.sl-del{position:absolute;right:6px;top:6px;width:28px;height:28px;padding:0;font-size:16px;line-height:1;color:#e8a090;background:#2a0e0e;border:2px solid #6b2a20;cursor:pointer}
.sl-form{display:flex;flex-direction:column;gap:8px;width:100%}
.sl-form input{font:inherit;font-size:22px;padding:6px 8px;color:#2a1208;background:#f4e3bd;border:3px solid #000;width:100%;box-sizing:border-box}
.sl-bts{display:flex;gap:8px}
.sl-bts button,.se-bt{flex:1;font:inherit;font-size:18px;letter-spacing:1px;padding:7px 0;color:#2a1208;background:#e3b341;border:3px solid #000;box-shadow:0 3px 0 #000;cursor:pointer}
.sl-bts button.nao,.se-bt.nao{color:#f1d9a8;background:#3a1a12}
.sl-msg{font-size:17px;line-height:1.2;color:#f1d9a8;text-align:center}
/* password */
.se-abas{display:flex;gap:8px}
.se-abas button{flex:1;font:inherit;font-size:17px;padding:6px 0;color:#e8d3a8;background:#1d0b0c;border:2px solid #6b4220;cursor:pointer}
.se-abas button.on{color:#2a1208;background:#e3b341;border-color:#000}
.se-caixa{padding:14px 10px;background:#0d0607;border:3px solid #6b4220;box-shadow:inset 0 0 0 2px #000;text-align:center}
.se-cod{display:flex;justify-content:center;gap:8px;flex-wrap:nowrap}
.se-cod span{display:flex;gap:2px}
.se-cod i{display:inline-block;width:17px;height:30px;text-align:center;font-style:normal;font-size:23px;line-height:30px;color:#7dff8a;text-shadow:0 0 6px rgba(80,255,120,.6);border-bottom:2px solid #2f5a33}
.se-cod i.vaz{color:transparent}
.se-cod i.cur{border-bottom-color:#7dff8a;animation:sePisca .6s steps(1) infinite}
@keyframes sePisca{50%{border-bottom-color:transparent}}
.se-dica{margin-top:10px;font-size:14px;line-height:1.25;color:#c9b48a}
.se-tec{display:grid;grid-template-columns:repeat(9,1fr);gap:4px}
.se-tec button{font:inherit;font-size:19px;padding:6px 0;color:#f1d9a8;background:#2a1410;border:2px solid #000;box-shadow:inset 0 -2px 0 rgba(0,0,0,.4);cursor:pointer}
.se-tec button:active{background:#e3b341;color:#2a1208}
.se-tec button.apaga{grid-column:span 2;background:#4a1a12}
.se-tec button.ok{grid-column:span 2;background:#1f4a22;color:#c8ffcc}
.se-erro{min-height:18px;font-size:15px;color:#ff8a7a;text-align:center}
'''
i=s.index('</style>');s=s[:i]+css+s[i:]

js = r'''<script>
/* ===== perfis (3 slots) ===== */
(function(){
  var SK="matraq-slots-v1",OK="mq-slot-ok";
  var CH=["matraq-save-v1","matraq-perso-v1","matraq-perso-ult","matraq-treino-v1","matraq-melhor-v7","matraq-recorde-v1",
          "general5-run-v2","general5-classico-v1","general5-recorde-v4","general5-nomes","general5-ultimo","matraq-tuto-noite-v1"];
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
</script>'''
k=s.rindex('</body>');s=s[:k]+js+s[k:]
open(p,'w',encoding='utf-8').write(s);print('ok slots')
