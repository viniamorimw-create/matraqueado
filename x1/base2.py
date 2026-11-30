import re
s = open('base_v1.html', encoding='utf-8').read()

def r1(a, c):
    global s
    assert s.count(a) == 1, (s.count(a), a[:70])
    s = s.replace(a, c)

def bloco(a, b, novo):
    global s
    i = s.index(a); j = s.index(b, i + len(a))
    s = s[:i] + novo + s[j:]

# ---------------- CSS: o mesmo padrão visual do jogo ----------------
bloco(':root{', '</style>', r''':root{--preto:#09090d;--neon:#ff252d;--vermelho:#a81720;--vinho:#580f18;--creme:#f1d9a8;--ouro:#d49a48;--marinho:#101827;
  --f-display:"Cinco","Jersey 10","Courier New",monospace;--f-corpo:"CincoCorpo","Digitos","Pixelify Sans","Courier New",monospace}
*{box-sizing:border-box}
html,body{height:100%;margin:0}
body{background:#050507;color:var(--creme);font-family:var(--f-corpo);font-size:14px;-webkit-tap-highlight-color:transparent;overflow:hidden}
button{font:inherit;color:inherit;cursor:pointer}
/* cantos em degrau, iguais aos do jogo */
.px{clip-path:polygon(4px 0,calc(100% - 4px) 0,calc(100% - 4px) 4px,100% 4px,100% calc(100% - 4px),calc(100% - 4px) calc(100% - 4px),calc(100% - 4px) 100%,4px 100%,4px calc(100% - 4px),0 calc(100% - 4px),0 4px,4px 4px)}
.app{height:100%;min-height:520px;max-width:430px;margin:0 auto;display:flex;flex-direction:column;gap:6px;position:relative;padding-bottom:6px;font-size:16px;
  background:#5d161d center/cover;image-rendering:pixelated}
#cena{flex:1 1 0;min-height:96px;max-height:300px;display:block;width:100%;height:0;object-fit:cover;object-position:50% 62%;image-rendering:pixelated;background:#050507;border-bottom:3px solid var(--preto)}
/* barra creme com Sair e Regras, como no jogo */
.topo{flex:none;display:flex;align-items:center;justify-content:space-between;gap:6px;margin:0 12px;padding:3px 5px;background:var(--creme);border:4px solid var(--vinho);box-shadow:inset 0 0 0 2px #c9a970}
.mini-btn{flex:none;background:var(--marinho);color:var(--creme);border:3px solid var(--preto);min-height:36px;padding:4px 8px;font-family:var(--f-corpo);font-size:15px;font-weight:700;line-height:1.3}
.tit{flex:1;min-width:0;margin:0;display:flex;align-items:center;justify-content:center;gap:4px;font-family:var(--f-display);font-weight:400;font-size:28px;line-height:1;color:var(--vermelho)}
.tit .placa-m{flex:1;min-width:0;height:36px;background:var(--placa,none) center/contain no-repeat}
.tit b{flex:none;font-weight:400;letter-spacing:1px}
.mesa{flex:none;display:flex;flex-direction:column;gap:6px;padding:2px 12px 4px}
/* placas */
.placas{display:flex;gap:8px}
.placa{flex:1;min-width:0;position:relative;text-align:center;background:var(--marinho);color:var(--creme);border:3px solid #7a5a2c;padding:4px 6px 2px}
.placa span{display:block;font-size:13px;line-height:1.3;color:#b9975c;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.placa b{display:block;font-family:var(--f-display);font-weight:400;font-size:26px;line-height:.9}
.placa.vez{border-color:var(--ouro)}
.placa.vez span{color:#f0b64a}
.placa.vendo{background:#1b2740}
button.placa:active{background:#22304e}
.placa.rodada{flex:none;border-color:var(--creme);padding-left:8px;padding-right:8px}
.placa.rodada span{color:var(--creme)}
.placa.bomba{flex:1.25;border-color:var(--neon);padding-bottom:7px}
.placa.bomba span{color:#ff8a7a}
.placa .barra{position:absolute;left:0;right:0;bottom:0;height:5px;background:#0c1222;display:block}
.placa .barra i{display:block;height:100%;background:var(--ouro)}
.placa.bomba.perigo b{color:#ff8a7a}
.placa.bomba.perigo .barra i{background:var(--neon);animation:pisca .4s steps(1) infinite}
@keyframes pisca{50%{background:#fff6dc}}
/* dados, iguais aos do jogo */
.dados,.etiquetas{display:grid;grid-template-columns:repeat(5,1fr);gap:8px;width:100%;max-width:366px;margin:0 auto}
.dados{padding-top:8px}
.dado{position:relative;aspect-ratio:1;padding:10%;background:#f3dcb4;border:3px solid #3a0d12;box-shadow:inset -3px -3px 0 #d9bb8a,inset 2px 2px 0 #fff3d6,0 4px 0 #1a0508;display:grid;grid-template:repeat(3,1fr)/repeat(3,1fr)}
.dado i{margin:17%}
.dado i.on{background:var(--preto)}
.dado.guardado{background:#fff3d6;border-color:var(--preto);box-shadow:inset -3px -3px 0 #d9bb8a,inset 2px 2px 0 #fff,0 0 0 3px var(--neon),0 0 12px rgba(255,37,45,.6)}
.dado.vazio{background:rgba(9,9,13,.4);border-color:rgba(9,9,13,.7);box-shadow:none}
.dado.rola{animation:rola .12s steps(2) infinite}
@keyframes rola{50%{transform:translateY(-4px) rotate(8deg)}}
.etiquetas{margin-top:6px;height:13px;font-family:var(--f-display);font-size:16px;line-height:13px;letter-spacing:1px;text-transform:uppercase;text-align:center;color:#ff6a70;text-shadow:2px 2px 0 var(--preto)}
/* copo, botão de rolar e tentativas */
.acao{display:flex;align-items:stretch;gap:10px;height:60px}
.copo-btn{flex:none;width:56px;padding:0;border:0;background:none;display:flex;align-items:center;justify-content:center}
.copo-btn canvas{width:52px;height:56px;image-rendering:pixelated}
.rolar{flex:1;min-width:0;background:var(--creme);color:var(--preto);border:4px solid #3a0d12;box-shadow:inset 0 0 0 3px #e48a70,inset 0 0 8px rgba(255,37,45,.18);font-family:var(--f-display);font-size:30px;line-height:1;letter-spacing:2px;padding:4px 8px 6px}
.rolar::after{content:"";display:inline-block;width:27px;height:24px;margin-left:10px;vertical-align:-3px;background:var(--pata,none) center/contain no-repeat;image-rendering:pixelated}
.rolar:disabled{opacity:.5}
.rolar:not(:disabled):active{transform:translateY(2px)}
.tent{flex:none;width:98px;text-align:center;background:var(--marinho);color:var(--creme);border:3px solid var(--creme);padding:4px 6px 2px}
.tent span{display:block;font-size:13px;line-height:1.3}
.tent b{display:block;font-family:var(--f-display);font-weight:400;font-size:26px;line-height:.9}
.dica{margin:0;min-height:30px;display:flex;align-items:center;justify-content:center;background:var(--marinho);color:var(--creme);border:3px solid #2a3550;padding:4px 8px;font-size:13px;line-height:1.3;text-align:center}
.dica span{display:block}
.dica b{color:#ff8a7a}
/* cartela creme, igual à do jogo */
.cartela{flex:none;margin:0 12px;display:flex;flex-direction:column;background:var(--creme);color:var(--preto);border:4px solid #3a0d12}
.cartela.dele{background:#ebcf9c}
.bozo{display:grid;grid-template-columns:1fr 1.15fr 1fr;padding:6px 8px 0}
.casa{display:flex;flex-direction:column;align-items:center;justify-content:center;min-width:0;min-height:50px;padding:1px 2px 7px;background:none;border:0 solid #2a0a0e;color:var(--preto)}
.casa.linha,.casa.fundo{border-bottom-width:3px}
.casa.meio{border-left-width:3px;border-right-width:3px}
.casa.general{grid-column:1/4;min-height:44px}
.casa strong{font-family:var(--f-display);font-weight:400;font-size:22px;line-height:.95;letter-spacing:.5px}
.casa b{display:flex;align-items:center;font-family:var(--f-display);font-weight:400;font-size:29px;line-height:.9;min-height:26px}
.casa.feita{background:#e3c688}
.cartela.dele .casa.feita{background:#d9b877}
.casa.riscada strong{text-decoration:line-through 3px var(--vinho);color:#8a7350}
.casa.riscada b{color:var(--vinho)}
.casa.pode b{color:var(--vermelho)}
.casa.pode b.x{font-size:16px;letter-spacing:1px;text-transform:uppercase;color:#a8895c}
button.casa.pode:active{background:#fff3d6}
.casa.nova b{animation:carimbo .35s steps(4) 1}
@keyframes carimbo{0%{transform:scale(2.2)}100%{transform:none}}
.total{display:flex;align-items:center;justify-content:space-between;margin-top:4px;padding:0 14px;background:var(--vermelho);color:var(--creme)}
.total span{font-family:var(--f-display);font-size:24px;line-height:1.3}
.total b{font-family:var(--f-display);font-weight:400;font-size:30px;line-height:1.05}
/* avisos, tremor e telas */
.aviso{position:absolute;left:50%;top:38%;transform:translate(-50%,-50%);z-index:20;pointer-events:none;white-space:nowrap;font-family:var(--f-display);font-size:44px;letter-spacing:2px;line-height:1;color:var(--creme);
  text-shadow:3px 3px 0 #000,0 0 14px var(--neon);animation:aviso .9s steps(12) 1 forwards}
.aviso.p{font-size:26px;color:#ffb347;text-shadow:2px 2px 0 #000}
@keyframes aviso{0%{transform:translate(-50%,-50%) scale(.3);opacity:1}15%{transform:translate(-50%,-55%) scale(1.25)}30%{transform:translate(-50%,-60%) scale(1)}80%{opacity:1}100%{transform:translate(-50%,-110%);opacity:0}}
#flash{position:fixed;inset:0;z-index:40;pointer-events:none;opacity:0;background:#fff}
#flash.on{animation:flash .7s steps(8) 1}
@keyframes flash{0%{opacity:1}100%{opacity:0}}
.app.treme{animation:treme .5s steps(1) 1}
.app.tapa{animation:tapa .16s steps(1) 1}
@keyframes treme{0%{transform:translate(-7px,5px)}14%{transform:translate(7px,-6px)}28%{transform:translate(-6px,-4px)}42%{transform:translate(6px,5px)}56%{transform:translate(-4px,4px)}70%{transform:translate(4px,-3px)}84%{transform:translate(-2px,2px)}100%{transform:none}}
@keyframes tapa{0%{transform:translate(4px,0)}50%{transform:translate(-3px,0)}100%{transform:none}}
.tela{position:fixed;inset:0;z-index:30;display:flex;align-items:center;justify-content:center;padding:16px;background:rgba(5,5,7,.86)}
.tela[hidden]{display:none}
.cx{width:100%;max-width:360px;background:#0c0c12;border:3px solid var(--neon);padding:14px;text-align:center}
.cx h2{margin:0 0 6px;font-family:var(--f-display);font-weight:400;font-size:44px;line-height:.95;letter-spacing:2px;color:var(--neon);text-shadow:0 0 10px rgba(255,37,45,.8)}
.cx h2.bom{color:var(--ouro);text-shadow:0 0 10px rgba(212,154,72,.7)}
.cx p{margin:6px 0;font-size:14px;line-height:1.35}
.cx ul{margin:6px 0;padding-left:18px;text-align:left;font-size:13px;line-height:1.35}
.cx .placar{font-family:var(--f-display);font-size:30px;letter-spacing:2px;color:var(--creme)}
.cx button{margin-top:10px;width:100%;min-height:46px;background:var(--creme);color:var(--preto);border:4px solid #3a0d12;box-shadow:inset 0 0 0 3px #e48a70;font-family:var(--f-display);font-size:28px;letter-spacing:2px}
@media (max-height:620px){
  .app{gap:4px;padding-bottom:4px}
  .topo{padding:1px 5px}.mini-btn{min-height:30px;padding:2px 8px}.tit .placa-m{height:30px}.tit{font-size:24px}
  .mesa{gap:4px;padding-top:0;padding-bottom:2px}
  .placa b,.tent b{font-size:22px}
  .dados,.etiquetas{max-width:290px}.dados{padding-top:4px}.etiquetas{margin-top:3px}
  .acao{height:46px}.rolar{font-size:26px}.copo-btn{width:46px}.copo-btn canvas{width:39px;height:42px}
  .dica{min-height:24px;padding:2px 8px}
  .casa{min-height:34px;padding-bottom:4px}.casa.general{min-height:30px}.casa strong{font-size:17px}.casa b{font-size:20px;min-height:16px}.casa.pode b.x{font-size:12px}
  .total span{font-size:20px}.total b{font-size:24px}
}
@media (prefers-reduced-motion:reduce){.dado.rola,.app.treme,.app.tapa,.placa.bomba.perigo .barra i{animation:none}}
''')

# ---------------- marcação ----------------
bloco('<div class="app" id="app">', '<div id="flash"', '''<div class="app" id="app">
  <canvas id="cena" width="195" height="92" role="img" aria-label="Mesa de bar escura, com os olhos do adversário e a bomba no meio"></canvas>
  <header class="topo px">
    <span class="neon">KAT4</span>
    <h1 class="tit"><span class="placa-m" role="img" aria-label="Matraqueado"></span><b>X1</b></h1>
    <button class="mini-btn px" id="btn-regras" type="button">Regras</button>
  </header>
  <section class="mesa" aria-label="Mesa de dados">
    <div class="placas" id="placas"></div>
    <div class="dados" id="dados" aria-live="polite"></div>
    <div class="etiquetas" id="etiquetas" aria-hidden="true"></div>
    <div class="acao">
      <button type="button" class="copo-btn" id="btn-copo" aria-label="Rolar os dados"><canvas id="copo" width="26" height="28" aria-hidden="true"></canvas></button>
      <button class="rolar px" id="btn-rolar" type="button">JOGAR</button>
      <div class="tent px"><span>Tentativas</span><b id="tent">3</b></div>
    </div>
    <p class="dica px" id="dica" aria-live="polite"></p>
  </section>
  <section class="cartela px" id="cartela" aria-label="Cartela de pontos"></section>
</div>
''')

# ---------------- desenho da interface ----------------
bloco('var PIPS=', 'function aviso(', r'''var PIPS={1:[4],2:[0,8],3:[0,4,8],4:[0,2,6,8],5:[0,2,4,6,8],6:[0,2,3,5,6,8]};
function htmlDado(v,i,fica,rolando,meu){
  var h="",k;
  if(!v)return '<div class="dado vazio"></div>';
  for(k=0;k<9;k++)h+='<i'+(PIPS[v].indexOf(k)>=0?' class="on"':'')+'></i>';
  var cl="dado"+(fica?" guardado":"")+(rolando?" rola":"");
  return meu?'<button type="button" class="'+cl+'" data-i="'+i+'" aria-pressed="'+!!fica+'" aria-label="Dado '+(i+1)+', valor '+v+(fica?", guardado":"")+'">'+h+'</button>':'<div class="'+cl+'">'+h+'</div>';
}
function desenhaDados(rolando){
  var h="",e="",i,meu=J.vez==="eu";
  for(i=0;i<5;i++){h+=htmlDado(J.dados[i],i,J.guard[i],rolando&&!J.guard[i],meu&&!rolando&&J.lances>0&&J.lances<3);e+="<span>"+(J.guard[i]&&J.dados[i]?"fica":"")+"</span>"}
  $("dados").innerHTML=h;$("etiquetas").innerHTML=e;
}
// a cartela segue o desenho da cartela do jogo: 3 x 3, General embaixo e a faixa do Total
function desenhaCartela(){
  var q=J[vendo],meu=vendo==="eu",pode=meu&&J.vez==="eu"&&J.lances>0&&!ocupado&&!J.fim,h='<div class="bozo">',k,ci,c,v,p,cl;
  for(k=0;k<10;k++){
    ci=ORDEM[k];c=CATS[ci];v=q.sc[c.id];
    cl="casa"+(k<6?" linha":"")+(k<9&&k%3===1?" meio":"")+(k===7?" fundo":"")+(k===9?" general":"");
    if(v!=null)h+='<div class="'+cl+(v===0?' riscada':' feita')+(J.nova===vendo+c.id?' nova':'')+'"><strong>'+c.nome+'</strong><b>'+(v===0?"X":v)+'</b></div>';
    else if(pode){p=X1.pontos(ci,J.dados,J.boca);h+='<button type="button" class="'+cl+' pode" data-c="'+ci+'" aria-label="'+(p?"Anotar "+p+" em ":"Riscar ")+c.nome+'"><strong>'+c.nome+'</strong><b'+(p?'':' class="x"')+'>'+(p||"riscar")+'</b></button>'}
    else h+='<div class="'+cl+'"><strong>'+c.nome+'</strong><b></b></div>';
  }
  $("cartela").innerHTML=h+'</div><div class="total"><span>'+(meu?"Total":"Total dele")+'</span><b>'+q.tot+'</b></div>';
  $("cartela").className="cartela px"+(meu?"":" dele");
}
// placas: você, a bomba (diferença / limite, com a barra enchendo), ele e a rodada. Tocar em "Você" ou "Ele" troca a cartela à mostra
function desenhaPlacas(){
  var d=dif(),L=limite(),joga=!J.fim;
  $("placas").innerHTML=
    '<button type="button" class="placa px'+(joga&&J.vez==="eu"?' vez':'')+(vendo==="eu"?' vendo':'')+'" data-v="eu" aria-label="Você, '+J.eu.tot+' pontos. Ver a sua cartela"><span>Você</span><b>'+J.eu.tot+'</b></button>'+
    '<div class="placa px bomba'+(d>=.8*L?' perigo':'')+'" aria-label="Diferença de '+d+' pontos. A bomba estoura acima de '+L+'"><span>Bomba</span><b>'+d+'/'+L+'</b><i class="barra"><i style="width:'+Math.min(100,100*d/L)+'%"></i></i></div>'+
    '<button type="button" class="placa px'+(joga&&J.vez==="ele"?' vez':'')+(vendo==="ele"?' vendo':'')+'" data-v="ele" aria-label="Ele, '+J.ele.tot+' pontos. Ver a cartela dele"><span>Ele</span><b>'+J.ele.tot+'</b></button>'+
    '<div class="placa rodada px"><span>Rodada</span><b>'+Math.min(J.rod+1,RODADAS)+'/'+RODADAS+'</b></div>';
}
function desenha(rolando){
  var meu=J.vez==="eu",b=$("btn-rolar");
  desenhaPlacas();desenhaDados(rolando);desenhaCartela();
  $("tent").textContent=meu&&!J.fim?3-J.lances:"-";
  b.disabled=!meu||ocupado||J.lances>=3||!!J.fim;b.textContent=J.lances===0?"JOGAR":"ROLAR";
  if(J.fim){$("dica").innerHTML="<span>Fim do duelo.</span>";return}
  var d=dif(),L=limite(),t;
  if(!meu)t="Vez dele. A bomba está do lado dele.";
  else if(J.lances===0)t=J.eu.tot<J.ele.tot?"Você está <b>"+d+"</b> atrás. Se passar de <b>"+L+"</b>, a bomba estoura em você.":J.eu.tot>J.ele.tot?"Você está <b>"+d+"</b> na frente. Abra mais de <b>"+L+"</b> e a bomba estoura nele.":"Empatados. Quem abrir mais de <b>"+L+"</b> estoura o outro.";
  else if(J.lances<3)t="Toque nos dados para manter, ou anote uma casa.";
  else t="Acabaram as tentativas: anote ou risque uma casa.";
  $("dica").innerHTML="<span>"+t+"</span>";
}
// pega do jogo o fundo manchado e o desenho do copo, para a tela do X1 ficar com a mesma cara
function tema(){
  try{var ini=document.getElementById("inicio");if(ini&&ini.style.backgroundImage)$("app").style.backgroundImage=ini.style.backgroundImage}catch(e){}
  try{var cp=document.getElementById("copo");if(cp)$("copo").getContext("2d").drawImage(cp,0,0)}catch(e){}
}
''')

# eventos
r1('''$("btn-ver").addEventListener("click",function(){vendo=vendo==="eu"?"ele":"eu";desenhaCartela()});''',
   '''$("placas").addEventListener("click",function(e){var b=e.target.closest("[data-v]");if(!b||J.vez!=="eu")return;vendo=b.getAttribute("data-v");desenhaPlacas();desenhaCartela()});
$("btn-copo").addEventListener("click",rolar);''')
r1('X1.prepara();novo();requestAnimationFrame(desenhaCena);', 'X1.prepara();tema();novo();requestAnimationFrame(desenhaCena);')
assert 'btn-ver' not in s and '"vez"' not in s and 'pt-eu' not in s and 'desenhaHud' not in s, [x for x in ('btn-ver','"vez"','pt-eu','desenhaHud') if x in s]
open('base.html', 'w', encoding='utf-8').write(s)
print('ok', len(s))
