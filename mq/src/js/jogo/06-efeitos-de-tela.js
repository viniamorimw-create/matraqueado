

/* ---------- efeitos de tela ---------- */
// Tudo aqui é enfeite: nenhum efeito muda regra ou pontuação. fxOk() desliga tudo (menu "Efeitos" ou "reduzir movimento").
var fxOff=false,fxNv=2;   // intensidade: 0 desligados, 1 leves, 2 normais, 3 intensos (menu "Efeitos")
var FX_NOMES=["desligados","leves","normais","intensos"];
function fxN(){return semMovimento()?Math.min(fxNv,1):fxNv}   // "reduzir movimento" do aparelho: no máximo leve, sem tremor nem clarão
function fxOk(){return !fxOff&&fxNv>0}
function fxK(){return ([0,.35,1,1.6][fxN()]||1)*(typeof fxPoder==="function"?fxPoder():1)}   // quantidade de partículas: intensidade × poder acumulado
function FX_MAX(){return [0,150,600,900][fxN()]||600}   // limite de partículas simultâneas
var FX_FICHAS="assets/semfim/fx/fichas.png?00000000";
var OURO=["#e3b341","#f6d77a","#fff6dc","#a87a1f"],VERM=["#d63a2a","#8f1b14","#ff8a7a"],OSSO=["#f3e8cf","#cbb994"];
var FX={p:[],raf:0,ult:0,fogo:0};
function fxPasso(now){
  var c=$("fx"),g=c.getContext("2d"),dt=Math.min(50,now-FX.ult)/1000,i,p,vivos=[];FX.ult=now;
  g.clearRect(0,0,c.width,c.height);
  for(i=0;i<FX.p.length;i++){
    p=FX.p[i];p.t+=dt;if(p.t>=p.vida)continue;
    if(p.t<0){vivos.push(p);continue}
    if(p.tx!=null){var u=p.t/p.vida,e2=u*u,sn=Math.sin(Math.PI*u);p.x=p.x0+(p.tx-p.x0)*e2+p.ox*sn;p.y=p.y0+(p.ty-p.y0)*e2+p.oy*sn}   // moeda voando até o total
    else{p.vy+=p.g*dt;p.x+=p.vx*dt;p.y+=p.vy*dt}
    if(p.img){if(p.img.complete&&p.img.naturalWidth)g.drawImage(p.img,((p.fr+Math.floor(p.t*14))%6)*32,p.row*32,32,32,Math.round(p.x),Math.round(p.y),p.s,p.s)}   // ficha de pôquer girando
    else{g.fillStyle=p.cor;g.fillRect(Math.round(p.x/4)*4,Math.round(p.y/4)*4,p.s,p.s)}   // preso numa grade de 4 px, para combinar com a pixel art
    vivos.push(p);
  }
  FX.p=vivos;FX.raf=vivos.length?requestAnimationFrame(fxPasso):0;
}
// n quadradinhos saindo de (x,y). o: v = velocidade, g = gravidade, vida = segundos, cone/abre = direção e abertura, lx = espalha na largura
function particulas(x,y,n,cores,o){
  if(!fxOk())return;o=o||{};n=Math.round(n*fxK());if(n<1)return;
  var c=$("fx"),i,a,v;
  if(c.width!==innerWidth||c.height!==innerHeight){c.width=innerWidth;c.height=innerHeight}
  for(i=0;i<n;i++){
    a=o.cone!=null?o.cone+(Math.random()-.5)*(o.abre||1):Math.random()*Math.PI*2;v=(o.v||240)*(.4+Math.random()*.8);
    FX.p.push({x:x+(o.lx?(Math.random()-.5)*o.lx:0),y:y,vx:Math.cos(a)*v,vy:Math.sin(a)*v,g:o.g==null?700:o.g,t:0,vida:(o.vida||.7)*(.6+Math.random()*.6),s:Math.random()<.3?8:4,cor:cores[Math.floor(Math.random()*cores.length)]});
  }
  if(FX.p.length>FX_MAX())FX.p.splice(0,FX.p.length-FX_MAX());
  if(!FX.raf){FX.ult=performance.now();FX.raf=requestAnimationFrame(fxPasso)}
}
// moedas saem da casa anotada e voam até o total, que dá um pulo quando elas chegam
function moedas(o,n){
  if(!fxOk()||!o)return;
  var al=$(R?"fase-b":"tot-b"),c=$("fx"),a,i;if(!al)return;a=centro(al);
  if(c.width!==innerWidth||c.height!==innerHeight){c.width=innerWidth;c.height=innerHeight}
  for(i=0;i<n;i++)FX.p.push({x:o.x,y:o.y,x0:o.x+(Math.random()-.5)*30,y0:o.y+(Math.random()-.5)*20,tx:a.x,ty:a.y,ox:(Math.random()-.5)*130,oy:(Math.random()-.5)*60,t:-i*.03,vida:.45+Math.random()*.2,s:Math.random()<.4?8:4,cor:OURO[Math.floor(Math.random()*OURO.length)]});
  if(!FX.raf){FX.ult=performance.now();FX.raf=requestAnimationFrame(fxPasso)}
  setTimeout(function(){var e=$(R?"fase-b":"tot-b");if(e&&e.parentNode){e=e.parentNode;e.classList.remove("bate");void e.offsetWidth;e.classList.add("bate")}},540);
}
function soco(){if(!fxOk())return;var c=document.querySelector(".cartela");c.classList.remove("soco");void c.offsetWidth;c.classList.add("soco")}
function chuva(cores,n){particulas(innerWidth/2,-8,n||90,cores,{cone:Math.PI/2,abre:1.2,v:280,g:500,vida:1.8,lx:innerWidth})}
function centro(el){var r=el.getBoundingClientRect();return {x:r.left+r.width/2,y:r.top+r.height/2}}
function tremer(n,el){   // 1 = toque leve, 2 = médio, 3 = forte; el = o que treme (padrão: a tela do jogo)
  if(!fxOk()||semMovimento())return;if(fxN()===1){if(n<3)return;n=1}else if(fxN()===3&&fxPoder()>1.4)n=Math.min(3,n+1);   // leve: só os tremores fortes, e fracos
  var p=el||document.querySelector(".pagina");p.classList.remove("tr1","tr2","tr3");void p.offsetWidth;p.classList.add("tr"+n);
}
function clarao(cor){if(!fxOk()||fxN()<2)return;var f=$("flash");f.style.background=cor;f.classList.remove("on");void f.offsetWidth;f.classList.add("on")}
function pop(x,y,txt,cls){   // número ou palavra que salta e sobe. cls: g = grande, r = vermelho, f = fogo
  if(!fxOk())return;
  var e=document.createElement("div");e.className="pop"+(cls?" "+cls:"");e.setAttribute("aria-hidden","true");e.textContent=txt;
  e.style.left=Math.max(50,Math.min(innerWidth-50,x))+"px";e.style.top=Math.max(40,y)+"px";
  document.body.appendChild(e);setTimeout(function(){e.remove()},1000);
}
function faixa(txt,sub,cls,ms){   // faixa que atravessa a tela. cls: o = ouro, m = maldição · ms: fica mais tempo (desbloqueios)
  if(!fxOk())return;
  var v=document.querySelectorAll(".faixa"),i,e,s;for(i=0;i<v.length;i++)v[i].remove();
  e=document.createElement("div");e.className="faixa"+(cls?" "+cls:"");e.setAttribute("aria-hidden","true");e.textContent=txt;
  if(sub){s=document.createElement("small");s.textContent=sub;e.appendChild(s)}
  if(ms)e.style.animation="faixaL "+ms+"ms linear 1 forwards";
  document.body.appendChild(e);setTimeout(function(){e.remove()},(ms||1150)+50);
}
// o total conta até o valor novo em vez de trocar de uma vez (e a barra da meta enche junto)
var vis={v:0,alvo:0,t:0,chave:""};
function pintaTotal(){
  var v=Math.round(vis.v),e=$("tot-b");
  if(e){e.textContent=v;e.className=vis.t?"sobe":""}
  if(!R)return;
  e=$("fase-b");if(e){var mv=metaVis(v);e.textContent=v+"/"+mv.a;var lb=e.previousElementSibling;if(lb&&lb.tagName==="SPAN")lb.textContent=mv.t}
  e=$("fase-bat");if(e){e.innerHTML=blocosMaq(v);e=$("fase-br");if(e)e.innerHTML=rotMaq(v)}else{e=$("fase-bar");if(e){e.style.width=Math.max(0,Math.min(100,100*v/R.alvo))+"%";e.className=v>=R.alvo?"ok":v>=.8*R.alvo?"perto":""}}
}
function passoTotal(){
  var d=vis.alvo-vis.v,a;vis.t=0;
  if(d>0){
    vis.v=Math.min(vis.alvo,vis.v+Math.max(1,Math.ceil(d/6)));
    a=audio();if(a)nota(a,a.currentTime+.005,600+Math.min(900,vis.v*6),.03,.03);
  }
  if(vis.v<vis.alvo)vis.t=setTimeout(passoTotal,45);
  pintaTotal();
}
function sincTotal(){
  var alvo=R?pontosFase():total(S.scores[vendo]),chave=(R?"r"+R.fase:"c")+vendo;
  if(chave!==vis.chave||alvo<vis.v||!fxOk()){vis.chave=chave;vis.v=alvo}
  vis.alvo=alvo;
  if(vis.v<alvo&&!vis.t)vis.t=setTimeout(passoTotal,45);
  pintaTotal();
}
// o que tocar quando uma casa é anotada (o = centro da casa na tela, medido antes de a cartela ser redesenhada)
function efeitoAnotar(cat,p,boca,o,emb,antes){
  if(!o)return;
  var forte=p>=50?3:p>=20?2:1;
  if(p===0){
    pop(o.x,o.y,"X","r");clarao("#7a1418");tremer(1);
    if(R&&R.mald==="pedagio")setTimeout(function(){pop(o.x,o.y-30,"-10 pedágio","f")},220);
  }else{
    if(R&&R.semfim&&R.ultFx){sfEfeito(cat,o,R.ultFx);R.ultFx=null}else pop(o.x,o.y,"+"+p,p>=30?"g":"");
    particulas(o.x,o.y,forte===3?70:forte===2?30:12,OURO,{v:forte===3?420:260});
    tremer(forte);moedas(o,Math.min(16,4+Math.floor(p/4)));if(forte>=2)soco();
    if(cat.id==="general")festa();
    else if(!cat.n)faixa(cat.nome.toUpperCase()+"!",boca?"de boca":"");
    if(forte===3){clarao("#e3b341");chuva(OURO,80)}
    if(emb)setTimeout(function(){pop(o.x,o.y-34,"+"+emb+" VELHA!","g");faixa("VELHA!","+"+emb+" pela linha","o");clarao("#a81720");chuva(["#a81720","#ff252d","#fff6dc"],50)},420);
  }
  if(R&&antes<R.alvo&&pontosFase()>=R.alvo)setTimeout(metaBatida,forte>1?750:300);
  if(R&&SLOT_FASES[R.fase]){var n0=nivelMaq(antes),n1=nivelMaq(pontosFase());
    if(n1>0&&n1>n0)setTimeout(function(){faixa(n1===2?"MÁQUINA DE OURO!":"MÁQUINA DE PRATA!","",n1===2?"o":"");clarao(n1===2?"#f1c84b":"#c9d1db")},antes<R.alvo?(forte>1?1900:1450):(forte>1?750:300));}
}
function festa(){var f=$("festa");f.hidden=true;void f.offsetWidth;f.hidden=false;setTimeout(function(){f.hidden=true},1900)}   // "GENERAL!" em neon
function metaBatida(){if(!R)return;if(typeof FXP!=="undefined"&&FXP){setTimeout(metaBatida,700);return}   // espera a contagem em etapas sair da frente
  somGeneral();faixa("META BATIDA!","","o");clarao("#e3b341");chuva(OURO,110);tremer(2)}
// destaque quando a rolagem já mostra uma jogada forte na mesa
function efeitoRolagem(){
  if(!fxOk())return;
  var c=[0,0,0,0,0,0,0],i,mx,o=centro($("dados")),b=S.boca?" DE BOCA!":"!";
  for(i=0;i<5;i++)c[S.dados[i]]++;mx=Math.max.apply(null,c);
  function vale(id){return pontos(CATS.filter(function(x){return x.id===id})[0],S.dados,S.boca)>0}
  if(mx>=5){clarao("#e3b341");tremer(3);particulas(o.x,o.y,80,OURO,{v:420});pop(o.x,o.y-12,"GENERAL"+b,"g")}
  else if(mx===4){tremer(2);particulas(o.x,o.y,24,OURO);pop(o.x,o.y-12,"QUADRADA"+b)}
  else if(vale("seq"))pop(o.x,o.y-12,"SEGUIDA"+b);
  else if(vale("full"))pop(o.x,o.y-12,"FULL"+b);
}
