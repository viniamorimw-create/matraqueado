/* ---------- eventos visuais reutilizáveis ----------
   O jogo só ANUNCIA o que aconteceu: fxEv("nome",dados). Os efeitos se penduram com fxNo("nome",fn).
   Nada aqui muda regra, pontuação ou balanceamento; tudo respeita a intensidade (fxK) e "reduzir movimento".
   Eventos: pontua {o,f,cat} · medalha {niv} · bencao {b} · encontro {tipo} · fichas {n} · estouro {x,y,n,esc}.
   Para ligar um sprite novo a um acontecimento: fxNo("evento",function(d){fxAnim("classe",x,y,{...})}). */
var FX_EV={};
function fxNo(n,fn){(FX_EV[n]=FX_EV[n]||[]).push(fn)}
function fxEv(n,d){if(!fxOk())return;d=d||{};(FX_EV[n]||[]).forEach(function(fn){try{fn(d)}catch(e){}})}
function fxPoder(){   // cresce com o poder acumulado na Noitada sem fim (Mult e mesa): 1 → 1,8
  if(!R||!R.semfim)return 1;return 1+Math.min(.8,Math.log(Math.max(1,multAtual()))/Math.LN2/6+sfM()/120)}

// ===== AJUSTES DA PONTUAÇÃO EM ETAPAS =====
var FX_ETAPA={passo:300,fim:650,leve:.55,intenso:1.15};   // ms entre etapas e no resultado final (leve: mais rápido; intenso: um pouco mais lento)

/* animador genérico de folha de sprites (a classe CSS define imagem, colunas e linhas) */
function fxAnim(cls,x,y,o){
  if(!fxOk())return null;o=o||{};
  var e=document.createElement("div"),q=o.q||6,ms=o.ms||600,k=0;
  e.className="fx-anim "+cls;e.style.left=x+"px";e.style.top=y+"px";e.style.setProperty("--r",o.r||0);
  if(o.esc)e.style.setProperty("--esc",o.esc);if(o.z)e.style.zIndex=o.z;
  document.body.appendChild(e);
  var t=setInterval(function(){k++;if(k>=q){clearInterval(t);if(o.fica){e.classList.add("sai");setTimeout(function(){e.remove()},o.fica)}else e.remove();return}e.style.setProperty("--f",k)},ms/q);
  return e;
}
function fxRar(r){return Math.max(0,RAR_ORDEM.indexOf(r))}

/* ---------- 1. pontuação em etapas: dados → bênçãos → × Mult → combo/medidor → total ---------- */
var FXP=null;   // a contagem que está na tela (só uma por vez; a próxima jogada encerra a anterior na hora)
function fxPulaEtapas(){if(FXP)FXP.pula()}
function fxEtapas(o,f){
  if(FXP)FXP.acaba(true);
  var vel=fxN()===1?FX_ETAPA.leve:fxN()===3?FX_ETAPA.intenso:1,P=FX_ETAPA.passo*vel,a=audio();
  var w=document.createElement("div");w.className="fx-etapas";w.setAttribute("aria-hidden","true");
  var cx=innerWidth/2,cy=Math.max(120,Math.min(innerHeight*.42,o.y-90));w.style.left=cx+"px";w.style.top=cy+"px";
  w.innerHTML='<div class="fe-lin"><div class="fe-pl pts"><b></b><small>DADOS</small></div><i class="fe-x"></i><div class="fe-pl mult"><b></b><small>MULT</small></div></div><div class="fe-ex"></div><div class="fe-tot"></div>';
  document.body.appendChild(w);
  var bP=w.querySelector(".pts b"),lP=w.querySelector(".pts small"),bM=w.querySelector(".mult b"),ex=w.querySelector(".fe-ex"),tot=w.querySelector(".fe-tot");
  var tm=[],fim=false,nota0=330,n=0;
  function toca(){if(a)nota(a,a.currentTime+.005,nota0*Math.pow(2,(n++)/7),.07,.06)}
  function bate(el){el.classList.remove("bate");void el.offsetWidth;el.classList.add("bate")}
  var etapas=[
    function(){bP.innerHTML=sfNum(f.cru);w.classList.add("e1");bate(bP.parentNode);toca()},
    f.benc>0&&function(){bP.innerHTML=sfNum(f.base);lP.textContent="+"+f.benc+" BÊNÇÃOS";bate(bP.parentNode);toca();var r=bP.parentNode.getBoundingClientRect();fxEv("bencaoAtiva",{x:r.left+r.width/2,y:r.top+r.height/2})},
    function(){bM.innerHTML=sfNum("×"+String(f.mult).replace(".",","),true);w.classList.add("e2");bate(bM.parentNode);toca()},
    (f.combo>1||f.dobro)&&function(){ex.innerHTML=(f.combo>1?'<span>COMBO +'+Math.round(Math.min(SF_COMBO_MAX,SF_COMBO*(f.combo-1))*100)+'%</span>':'')+(f.dobro?'<span class="dobro">MEDIDOR ×2</span>':'');bate(ex);toca()},
    function(){w.classList.add("e3");tot.innerHTML=sfNum(f.p,f.p>=100);bate(tot);if(a)toca2();
      var r=tot.getBoundingClientRect();fxEv("estouro",{x:r.left+r.width/2,y:r.top+r.height/2,n:f.p>=200?3:f.p>=80?2:f.p>=30?1:0,esc:1+Math.min(1,f.p/300)})}
  ].filter(Boolean);
  function toca2(){var b=a.currentTime+.01;[523,659,784].forEach(function(fr,i){nota(a,b+i*.04,fr*(f.p>=100?1.5:1),.12,.06)})}
  function acaba(ja){if(fim)return;fim=true;tm.forEach(clearTimeout);if(FXP===api)FXP=null;if(ja){w.remove();return}w.classList.add("sai");setTimeout(function(){w.remove()},350)}
  function pula(){if(fim)return;tm.forEach(clearTimeout);tm=[];etapas.forEach(function(fn){var aa=a;a=null;fn();a=aa});tm.push(setTimeout(function(){acaba()},Math.min(250,FX_ETAPA.fim*vel)))}
  var api={acaba:acaba,pula:pula};FXP=api;
  etapas.forEach(function(fn,i){tm.push(setTimeout(fn,i*P))});
  tm.push(setTimeout(acaba,(etapas.length-1)*P+FX_ETAPA.fim*vel));
}
fxNo("pontua",function(d){fxEtapas(d.o,d.f)});
document.addEventListener("pointerdown",function(){if(FXP)FXP.pula()},true);   // tocar em qualquer lugar pula a contagem (e não bloqueia a jogada)

/* ---------- 2. estouros, bênçãos, medalhas, fichas, faixas de encontro ---------- */
fxNo("estouro",function(d){if(fxN()<2&&d.n<2)return;fxAnim("fx-estouro",d.x,d.y,{q:8,ms:480,r:d.n||0,esc:(d.esc||1)*(fxN()===3?1.2:1)})});
fxNo("bencaoAtiva",function(d){if(fxN()<2)return;fxAnim("fx-anel",d.x,d.y,{q:8,ms:640,esc:.9})});
fxNo("bencao",function(d){var b=d.b;if(!b)return;var x=innerWidth/2,y=innerHeight*.4;
  fxAnim("fx-anel",x,y,{q:8,ms:800,esc:1.4,z:61});setTimeout(function(){fxAnim("fx-estouro",x,y,{q:8,ms:480,r:fxRar(b.r),esc:1.3,z:61})},280);
  pop(x,y+70,b.nome,fxRar(b.r)>=2?"g":"")});
fxNo("fichas",function(d){chuvaFichas(d.n||20,d.cor)});
fxNo("medalha",function(d){
  var n=d.niv||0,x=innerWidth/2,y=Math.max(90,innerHeight*.16);
  fxAnim("fx-medalha",x,y,{q:6,ms:700,r:n,esc:n===2?1.9:n===1?1.6:1.4,z:62,fica:900});
  if(n>=1)setTimeout(function(){fxEv("estouro",{x:x,y:y,n:n===2?3:2,esc:1.6})},420);
  chuvaFichas([12,28,55][n],n===2?3:n===1?1:0);
  if(n===2){clarao("#e3b341");tremer(2);somGeneral()}else if(n===1)tremer(1);
});
var FX_ENC={duelo:"duelo",chefe:"chefe",slot:"slot",evento:"evento",balcao:"balcao",treino:"treino",blackcat:"blackcat"};
fxNo("encontro",function(d){var k=d.final?"blackcat":FX_ENC[d.tipo];if(!k)return;
  var e=document.createElement("div");e.className="fx-enc fx-enc-"+k;e.setAttribute("aria-hidden","true");document.body.appendChild(e);setTimeout(function(){e.remove()},1500)});

/* fichas de pôquer caindo (sprite no mesmo canvas das partículas). cor: 0 vermelha, 1 azul, 2 verde, 3 dourada (padrão: misturadas) */
var FX_IMG={};function fxImg(src){if(!FX_IMG[src]){var i=new Image();i.src=src;FX_IMG[src]=i}return FX_IMG[src]}
function chuvaFichas(n,cor){
  if(!fxOk())return;n=Math.round(n*fxK());if(n<1)return;
  var img=fxImg(FX_FICHAS),c=$("fx");if(c.width!==innerWidth||c.height!==innerHeight){c.width=innerWidth;c.height=innerHeight}
  for(var i=0;i<n;i++)FX.p.push({x:Math.random()*innerWidth,y:-20-Math.random()*60,vx:(Math.random()-.5)*60,vy:120+Math.random()*160,g:420,t:-Math.random()*.5,vida:2.2,img:img,row:cor==null?Math.floor(Math.random()*4):cor,fr:Math.floor(Math.random()*6),s:20+Math.floor(Math.random()*3)*4});
  if(FX.p.length>FX_MAX())FX.p.splice(0,FX.p.length-FX_MAX());
  if(!FX.raf){FX.ult=performance.now();FX.raf=requestAnimationFrame(fxPasso)}
}

/* ---------- 3. aura de poder atrás do copo (cresce com o Mult) ---------- */
function fxAura(){
  var cp=$("copo"),el=document.getElementById("fx-aura"),m=R&&R.semfim&&!R.duelo?multAtual():1,nv=m>=16?3:m>=8?2:m>=4?1:m>=2?0:-1;
  var vis=nv>=0&&fxOk()&&fxN()>=2&&cp&&cp.offsetParent!==null&&$("painel").hidden;
  if(!vis){if(el)el.hidden=true;return}
  if(!el){el=document.createElement("div");el.id="fx-aura";el.setAttribute("aria-hidden","true");document.body.appendChild(el)}
  var r=cp.getBoundingClientRect(),t=Math.max(r.width,r.height)*1.9;
  el.hidden=false;el.style.width=el.style.height=t+"px";el.style.left=(r.left+r.width/2)+"px";el.style.top=(r.top+r.height/2-t*.12)+"px";el.style.setProperty("--r",nv);
}
