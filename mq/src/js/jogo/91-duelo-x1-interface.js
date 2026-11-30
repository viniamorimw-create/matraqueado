
/* ---------- MODO X1 (duelo com bomba) ----------
   Vive numa tela própria, isolada do resto do jogo (shadow DOM): o visual e os nomes daqui não se misturam com os do jogo.
   Regras: cada um com a sua cartela; um joga, dá o tapa e a bomba gira para o outro. Depois que os dois jogam, a bomba confere
   a diferença de pontos: passou do limite (LIMITES: começa em 60 e cai 5 por rodada), estoura em quem está atrás. 8 rodadas.
   O cérebro do adversário e a pontuação estão no objeto X1 (script anterior). Ainda sem relíquias, maldições ou itens. */
var X1UI=(function(audioDoJogo,efeitosOk){
var host=document.getElementById("x1"),raiz=host.attachShadow({mode:"open"}),ficha=0,rodando=false;
raiz.innerHTML="<style>:host{--preto:#09090d;--neon:#ff252d;--vermelho:#a81720;--vinho:#580f18;--creme:#f1d9a8;--ouro:#d49a48;--marinho:#101827;\n  --f-display:\"JerseyG\",\"Jersey 10\",\"Courier New\",monospace;--f-corpo:\"JerseyG\",\"Pixelify Sans\",\"Courier New\",monospace}\n*{box-sizing:border-box}\n:host{position:fixed;inset:0;z-index:60;display:block;background:#050507;color:var(--creme);font-family:var(--f-corpo);font-size:14px;-webkit-tap-highlight-color:transparent;overflow:hidden}\n:host([hidden]){display:none}\nbutton{font:inherit;color:inherit;cursor:pointer}\n/* cantos em degrau, iguais aos do jogo */\n.px{clip-path:polygon(4px 0,calc(100% - 4px) 0,calc(100% - 4px) 4px,100% 4px,100% calc(100% - 4px),calc(100% - 4px) calc(100% - 4px),calc(100% - 4px) 100%,4px 100%,4px calc(100% - 4px),0 calc(100% - 4px),0 4px,4px 4px)}\n.app{height:100%;min-height:520px;max-width:430px;margin:0 auto;display:flex;flex-direction:column;gap:6px;position:relative;padding-bottom:6px;font-size:16px;\n  background:#5d161d center/cover;image-rendering:pixelated}\n#cena{flex:none;min-height:96px;height:min(calc(min(100vw,430px)*.472),22vh);display:block;width:100%;object-fit:contain;object-position:50% 100%;image-rendering:pixelated;background:#050507;border-bottom:3px solid var(--preto)}\n/* barra creme com Sair e Regras, como no jogo */\n.topo{flex:none;display:flex;align-items:center;justify-content:space-between;gap:6px;margin:0 12px;padding:3px 5px;background:var(--preto);border:4px solid var(--vinho);box-shadow:inset 0 0 0 2px #3a0d12}\n.mini-btn{flex:none;background:var(--marinho);color:var(--creme);border:3px solid var(--ouro);min-height:36px;padding:4px 8px;font-family:var(--f-corpo);font-size:15px;font-weight:700;line-height:1.3}\n.tit{flex:1;min-width:0;margin:0;display:flex;align-items:center;justify-content:center;gap:4px;font-family:var(--f-display);font-weight:400;font-size:28px;line-height:1;color:var(--vermelho)}\n.tit .placa-m{flex:1;min-width:0;height:36px;background:var(--placa,none) center/contain no-repeat}\n.tit b{flex:none;font-weight:400;letter-spacing:1px}\n.mesa{flex:none;display:flex;flex-direction:column;gap:6px;padding:2px 12px 4px}\n/* placas */\n.placas{display:flex;gap:8px}\n.placa{flex:1;min-width:0;position:relative;text-align:center;background:var(--marinho);color:var(--creme);border:3px solid #7a5a2c;padding:4px 6px 2px}\n.placa span{display:block;font-size:13px;line-height:1.3;color:#b9975c;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}\n.placa b{display:block;font-family:var(--f-display);font-weight:400;font-size:26px;line-height:.9}\n.placa.vez{border-color:var(--ouro)}\n.placa.vez span{color:#f0b64a}\n.placa.vendo{background:#1b2740}\nbutton.placa:active{background:#22304e}\n.placa.rodada{flex:none;border-color:var(--creme);padding-left:8px;padding-right:8px}\n.placa.rodada span{color:var(--creme)}\n.placa.bomba{flex:1.25;border-color:var(--neon);padding-bottom:7px}\n.placa.bomba span{color:#ff8a7a}\n.placa .barra{position:absolute;left:0;right:0;bottom:0;height:5px;background:#0c1222;display:block}\n.placa .barra i{display:block;height:100%;background:var(--ouro)}\n.placa.bomba.perigo b{color:#ff8a7a}\n.placa.bomba.perigo .barra i{background:var(--neon);animation:pisca .4s steps(1) infinite}\n@keyframes pisca{50%{background:#fff6dc}}\n/* dados, iguais aos do jogo */\n.dados,.etiquetas{display:grid;grid-template-columns:repeat(5,1fr);gap:8px;width:100%;max-width:310px;margin:0 auto}\n.dados{padding-top:8px}\n.dado{position:relative;aspect-ratio:1;padding:10%;background:#f3dcb4;border:3px solid #3a0d12;box-shadow:inset -3px -3px 0 #d9bb8a,inset 2px 2px 0 #fff3d6,0 4px 0 #1a0508;display:grid;grid-template:repeat(3,1fr)/repeat(3,1fr)}\n.dado i{margin:17%}\n.dado i.on{background:var(--preto)}\n.dado.guardado{background:#fff3d6;border-color:var(--preto);box-shadow:inset -3px -3px 0 #d9bb8a,inset 2px 2px 0 #fff,0 0 0 3px var(--neon),0 0 12px rgba(255,37,45,.6)}\n.dado.m-gem{background:#c6f0d6;border-color:#14502c;box-shadow:inset -5px -5px 0 #7cc79a}\n.dado.m-verm{background:#f6b9b0;border-color:#5e0f0c;box-shadow:inset -4px -4px 0 #d77a6e,inset 2px 2px 0 #ffe1dc,0 4px 0 #1a0508}\n.dado.m-azul{background:#b9d8f6;border-color:#12305a;box-shadow:inset -4px -4px 0 #7aa9d8,inset 2px 2px 0 #e3f1ff,0 4px 0 #1a0508}\n.dado.carta-par{background:#e2d4f7;border-color:#3b1f6b;box-shadow:inset -5px -5px 0 #a98ad8}\n.dado.carta-alto{background:#cfe3f8;border-color:#1f3f6b;box-shadow:inset -5px -5px 0 #8ab4d8}\n.dado.carta-ouro{background:#f7e3a1;border-color:#6b4a0f;box-shadow:inset -5px -5px 0 #d8b24a}\n.dado.guardado.m-gem,.dado.guardado.m-verm,.dado.guardado.m-azul,.dado.guardado.carta-par,.dado.guardado.carta-alto,.dado.guardado.carta-ouro{box-shadow:0 0 0 3px var(--neon),0 0 12px rgba(255,37,45,.6)}\n.dado.dup::after,.dado.vale6::after{position:absolute;right:1px;top:-1px;font-family:var(--f-display);font-size:16px;line-height:1;background:#fff6dc;padding:0 3px}\n.dado.dup::after{content:\"×2\";color:#14502c}\n.dado.vale6::after{content:\"ou 6\";color:#5e0f0c}\n.dado.alvo{outline:3px dashed var(--ouro);outline-offset:2px}\n.itens{display:flex;gap:6px;justify-content:center;margin-top:4px}\n.itens:empty{display:none}\n.item{min-width:48px;min-height:28px;padding:0 6px;background:var(--marinho);color:var(--creme);border:3px solid var(--ouro);font-family:var(--f-display);font-size:18px;line-height:1}\n.item.ativo{background:var(--ouro);color:var(--preto)}\n.item.usado{opacity:.4;border-style:dashed}\n.item.benc{background:#2a1418;font-size:16px;padding:0 8px}\n.cx .ops{display:flex;flex-wrap:wrap;gap:6px}\n.cx .ops button{flex:1 0 54px;width:auto}\n.dado.vazio{background:rgba(9,9,13,.4);border-color:rgba(9,9,13,.7);box-shadow:none}\n.dado.rola{animation:rola .12s steps(2) infinite}\n@keyframes rola{50%{transform:translateY(-4px) rotate(8deg)}}\n.etiquetas{margin-top:6px;height:13px;font-family:var(--f-display);font-size:16px;line-height:13px;letter-spacing:1px;text-transform:uppercase;text-align:center;color:#ff6a70;text-shadow:2px 2px 0 var(--preto)}\n/* copo, botão de rolar e tentativas */\n.acao{display:flex;align-items:stretch;gap:10px;height:50px}\n.copo-btn{flex:none;width:56px;padding:0;border:0;background:none;display:flex;align-items:center;justify-content:center}\n.copo-btn canvas{width:52px;height:56px;image-rendering:pixelated}\n.rolar{flex:1;min-width:0;background:var(--creme);color:var(--preto);border:4px solid #3a0d12;box-shadow:inset 0 0 0 3px #e48a70,inset 0 0 8px rgba(255,37,45,.18);font-family:var(--f-display);font-size:30px;line-height:1;letter-spacing:2px;padding:4px 8px 6px}\n.rolar::after{content:\"\";display:inline-block;width:27px;height:24px;margin-left:10px;vertical-align:-3px;background:var(--pata,none) center/contain no-repeat;image-rendering:pixelated}\n.rolar:disabled{opacity:.5}\n.rolar:not(:disabled):active{transform:translateY(2px)}\n.tent{flex:none;width:98px;text-align:center;background:var(--marinho);color:var(--creme);border:3px solid var(--creme);padding:4px 6px 2px}\n.tent span{display:block;font-size:13px;line-height:1.3}\n.tent b{display:block;font-family:var(--f-display);font-weight:400;font-size:26px;line-height:.9}\n.dica{margin:0;min-height:30px;display:flex;align-items:center;justify-content:center;background:var(--marinho);color:var(--creme);border:3px solid #2a3550;padding:4px 8px;font-size:13px;line-height:1.3;text-align:center}\n.dica span{display:block;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}\n.dica b{color:#ff8a7a}\n/* cartela creme, igual à do jogo */\n.cartela{flex:1 0 auto;margin:0 12px;display:flex;flex-direction:column;background:var(--creme);color:var(--preto);border:4px solid #3a0d12}\n.cartela.dele{background:#ebcf9c}\n.velha{position:absolute;left:0;top:0;pointer-events:none;overflow:visible}\n.velha line{stroke:rgba(168,23,32,.8);stroke-width:9;stroke-linecap:round}\n.casa.cheia{box-shadow:inset 0 0 0 3px rgba(168,23,32,.55)}\n.bozo{position:relative;flex:1;display:grid;grid-template-columns:1fr 1.15fr 1fr;grid-template-rows:1fr 1fr 1fr auto;padding:6px 8px 0}\n.casa{display:flex;flex-direction:column;align-items:center;justify-content:center;min-width:0;min-height:40px;padding:2px 2px 5px;background:none;border:0 solid #2a0a0e;color:var(--preto)}\n.casa.linha,.casa.fundo{border-bottom-width:3px}\n.casa.meio{border-left-width:3px;border-right-width:3px}\n.casa.general{grid-column:1/4;min-height:38px}\n.casa strong{font-family:var(--f-display);font-weight:400;font-size:20px;line-height:.95;letter-spacing:.5px}\n.casa b{display:flex;align-items:center;font-family:var(--f-display);font-weight:400;font-size:26px;line-height:.9;min-height:22px}\n.casa.feita{background:#e3c688}\n.cartela.dele .casa.feita{background:#d9b877}\n.casa.riscada strong{text-decoration:line-through 3px var(--vinho);color:#8a7350}\n.casa.riscada b{color:var(--vinho)}\n.casa.pode b{color:var(--vermelho)}\n.casa.pode b.x{font-size:14px;letter-spacing:1px;text-transform:uppercase;color:#a8895c}\nbutton.casa.pode:active{background:#fff3d6}\n.casa.nova b{animation:carimbo .35s steps(4) 1}\n@keyframes carimbo{0%{transform:scale(2.2)}100%{transform:none}}\n.total{flex:none;display:flex;align-items:center;justify-content:space-between;margin-top:4px;padding:0 14px;background:var(--vermelho);color:var(--creme)}\n.total span{font-family:var(--f-display);font-size:24px;line-height:1.3}\n.total b{font-family:var(--f-display);font-weight:400;font-size:30px;line-height:1.05}\n/* avisos, tremor e telas */\n.aviso{position:absolute;left:50%;top:38%;transform:translate(-50%,-50%);z-index:20;pointer-events:none;white-space:nowrap;font-family:var(--f-display);font-size:44px;letter-spacing:2px;line-height:1;color:var(--creme);\n  text-shadow:3px 3px 0 #000,0 0 14px var(--neon);animation:aviso .9s steps(12) 1 forwards}\n.aviso.p{font-size:26px;color:#ffb347;text-shadow:2px 2px 0 #000}\n@keyframes aviso{0%{transform:translate(-50%,-50%) scale(.3);opacity:1}15%{transform:translate(-50%,-55%) scale(1.25)}30%{transform:translate(-50%,-60%) scale(1)}80%{opacity:1}100%{transform:translate(-50%,-110%);opacity:0}}\n#flash{position:fixed;inset:0;z-index:40;pointer-events:none;opacity:0;background:#fff}\n#flash.on{animation:flash .7s steps(8) 1}\n@keyframes flash{0%{opacity:1}100%{opacity:0}}\n.app.treme{animation:treme .5s steps(1) 1}\n.app.tapa{animation:tapa .16s steps(1) 1}\n@keyframes treme{0%{transform:translate(-7px,5px)}14%{transform:translate(7px,-6px)}28%{transform:translate(-6px,-4px)}42%{transform:translate(6px,5px)}56%{transform:translate(-4px,4px)}70%{transform:translate(4px,-3px)}84%{transform:translate(-2px,2px)}100%{transform:none}}\n@keyframes tapa{0%{transform:translate(4px,0)}50%{transform:translate(-3px,0)}100%{transform:none}}\n.tela{position:fixed;inset:0;z-index:30;display:flex;align-items:center;justify-content:center;padding:16px;background:rgba(5,5,7,.86)}\n.tela[hidden]{display:none}\n.cx{width:100%;max-width:360px;background:#0c0c12;border:3px solid var(--neon);padding:14px;text-align:center}\n.cx h2{margin:0 0 6px;font-family:var(--f-display);font-weight:400;font-size:44px;line-height:.95;letter-spacing:2px;color:var(--neon);text-shadow:0 0 10px rgba(255,37,45,.8)}\n.cx h2.bom{color:var(--ouro);text-shadow:0 0 10px rgba(212,154,72,.7)}\n.cx p{margin:6px 0;font-size:14px;line-height:1.35}\n.cx ul{margin:6px 0;padding-left:18px;text-align:left;font-size:13px;line-height:1.35}\n.cx .placar{font-family:var(--f-display);font-size:30px;letter-spacing:2px;color:var(--creme)}\n.cx button{margin-top:10px;width:100%;min-height:46px;background:var(--creme);color:var(--preto);border:4px solid #3a0d12;box-shadow:inset 0 0 0 3px #e48a70;font-family:var(--f-display);font-size:28px;letter-spacing:2px}\n@media (max-height:800px){\n  .app{gap:4px}.mesa{gap:4px}\n  #cena{height:min(calc(min(100vw,430px)*.472),18vh)}\n  .itens{margin-top:2px}.item{min-height:24px;font-size:16px;border-width:2px}\n  .dica{min-height:26px;padding:2px 8px}\n  .casa{min-height:36px;padding-bottom:4px}.casa.general{min-height:32px}.casa strong{font-size:17px}.casa b{font-size:21px;min-height:17px}\n}\n@media (max-height:650px){#cena{height:min(calc(min(100vw,430px)*.472),14vh);min-height:72px}}\n@media (max-height:620px){\n  .app{gap:4px;padding-bottom:4px}\n  #cena{min-height:72px}\n  .topo{padding:1px 5px}.mini-btn{min-height:30px;padding:2px 8px}.tit .placa-m{height:30px}.tit{font-size:24px}\n  .mesa{gap:4px;padding-top:0;padding-bottom:2px}\n  .placa b,.tent b{font-size:22px}\n  .dados,.etiquetas{max-width:265px}.dados{padding-top:4px}.etiquetas{margin-top:3px}\n  .acao{height:46px}.rolar{font-size:26px}.copo-btn{width:46px}.copo-btn canvas{width:39px;height:42px}\n  .dica{min-height:24px;padding:2px 8px}\n  .casa{min-height:34px;padding-bottom:4px}.casa.general{min-height:30px}.casa strong{font-size:17px}.casa b{font-size:20px;min-height:16px}.casa.pode b.x{font-size:12px}\n  .total span{font-size:20px}.total b{font-size:24px}\n}\n@media (prefers-reduced-motion:reduce){.dado.rola,.app.treme,.app.tapa,.placa.bomba.perigo .barra i{animation:none}}\n.dica.fora{margin:0 12px}\n\n/* ---------- dados em pixel art (folha de faces: linhas = cor, colunas = valor) ---------- */\n.dado[data-v]{background:var(--dados) 0 0/600% 600% no-repeat border-box!important;border-color:transparent!important;box-shadow:none!important;image-rendering:auto;filter:drop-shadow(0 3px 0 rgba(0,0,0,.45))}\n.dado[data-v] i{visibility:hidden}\n.dado[data-v=\"2\"]{background-position-x:20%!important}.dado[data-v=\"3\"]{background-position-x:40%!important}.dado[data-v=\"4\"]{background-position-x:60%!important}.dado[data-v=\"5\"]{background-position-x:80%!important}.dado[data-v=\"6\"]{background-position-x:100%!important}\n.dado.carta-alto[data-v]{background-position-y:40%!important}.dado.carta-par[data-v]{background-position-y:80%!important}.dado.carta-ouro[data-v]{background-position-y:100%!important}\n.dado.v666[data-v]{background-position-y:20%!important}\n.dado.m-verm[data-v]{background-position-y:20%!important}.dado.m-azul[data-v]{background-position-y:40%!important}.dado.m-gem[data-v]{background-position-y:60%!important}\n.dado.guardado[data-v]{filter:drop-shadow(0 0 2px #ff252d) drop-shadow(0 0 6px rgba(255,37,45,.9))}\n.rolar::after{width:28px;height:26px;image-rendering:auto}\n.copo-btn canvas,#copo{image-rendering:auto}\n.rolar:active::after{background-image:var(--pata2,var(--pata))}\n.copo-btn canvas{scale:1.25}\n.total{display:grid;grid-template-columns:auto 1fr auto;gap:8px;padding:3px 12px}\n.total span{justify-self:start;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0;max-width:100%}\n.total b{justify-self:end;grid-column:3}\n.ver-cart{grid-column:2;justify-self:center;display:inline-flex;align-items:center;justify-content:center;gap:6px;min-width:118px;height:28px;padding:0 10px;background:var(--marinho);color:var(--creme);border:2px solid var(--ouro);box-shadow:0 3px 0 #3a0d12;font-family:var(--f-corpo);font-size:13px;font-weight:700;letter-spacing:.5px;line-height:1;white-space:nowrap;cursor:pointer}\n.ver-cart i{font-style:normal;color:var(--ouro);font-size:11px}\n.ver-cart:active{transform:translateY(2px);box-shadow:none}\n.cartela.dele .total{background:#1b2740}\n\n/* ---------- clique nos botões ---------- */\nbutton.bt-aperta:not(.dado):not(:disabled){transform:translateY(2px) scale(.96)!important;filter:brightness(.9)!important;transition:transform .05s,filter .05s}\nbutton.bt-solta:not(.dado){animation:bt-pop .2s ease-out!important}\n@keyframes bt-pop{0%{transform:translateY(2px) scale(.96)}55%{transform:translateY(-1px) scale(1.04)}100%{transform:none}}\n@media (prefers-reduced-motion:reduce){button.bt-aperta,button.bt-solta{animation:none!important;transform:none!important}}\n.casa.trancada{background:repeating-linear-gradient(45deg,#3a0d12 0 6px,#5a1418 6px 12px)!important;color:#ffb0a0!important}.casa.trancada b{color:#ff6b6b!important;font-size:11px}\n\n.tela.quem{align-items:center;background:rgba(5,5,7,.5);padding-bottom:16px}\n.tela.quem .cx{position:relative;background:#141b2b;border:3px solid #d49a48;border-radius:6px;padding:14px 14px 12px;\n  box-shadow:inset 0 0 0 3px #2a1408,inset 0 0 0 5px #8a5a24,0 0 0 3px #2a1408,0 0 0 6px #6b3a1a,0 6px 0 6px #000}\n.tela.quem .cx::before{content:\"\";position:absolute;inset:7px;pointer-events:none;\n  background:url(assets/ui/quem_comeca_icone.svg?8acda5a3) 0 0 no-repeat,url(assets/ui/quem_comeca_icone_2.svg?8639c040) 100% 0 no-repeat,url(assets/ui/quem_comeca_icone_3.svg?916c1ba8) 100% 100% no-repeat,url(assets/ui/quem_comeca_icone_4.svg?bc793874) 0 100% no-repeat}\n.tela.quem .cx h2.qm-tit{position:relative;margin:0 0 2px;font-family:var(--f-display);font-weight:400;font-size:40px;line-height:.88;letter-spacing:1px;color:#f0a83a;\n  text-shadow:2px 0 #3a1a08,-2px 0 #3a1a08,0 2px #3a1a08,0 -2px #3a1a08,2px 2px #3a1a08,-2px 2px #3a1a08,2px -2px #3a1a08,-2px -2px #3a1a08,0 5px 0 #1a0c04}\n.qm-tit::before,.qm-tit::after{content:\"\";position:absolute;top:10px;width:44px;height:16px;background:url(assets/ui/quem_comeca_icone_5.svg?3d653817) no-repeat}\n.qm-tit::before{left:2px;transform:scaleX(-1)}.qm-tit::after{right:2px}\n.tela.quem .cx p.qm-sub{font-size:15px;color:var(--creme);margin:6px 0 4px}\n.qm{display:flex;justify-content:space-around;align-items:flex-start;margin:8px 0 2px}\n.qm>div{display:flex;flex-direction:column;align-items:center;gap:10px;min-width:130px}\n.qm span{position:relative;isolation:isolate;font-family:var(--f-display);font-size:24px;letter-spacing:1px;color:var(--creme);padding:3px 26px 4px;\n  background:#d49a48;clip-path:polygon(0 50%,14px 0,calc(100% - 14px) 0,100% 50%,calc(100% - 14px) 100%,14px 100%)}\n.qm span::before{content:\"\";position:absolute;inset:2px;z-index:-1;background:#4a2414;\n  clip-path:polygon(0 50%,13px 0,calc(100% - 13px) 0,100% 50%,calc(100% - 13px) 100%,13px 100%)}\n.qm .dado,.qm .qm-vazio{width:62px;height:62px;flex:none}\n.qm .qm-vazio{border:3px dashed rgba(241,217,168,.3);border-radius:10px}\n.qm .ganha{filter:drop-shadow(0 0 3px #ffd23e) drop-shadow(0 0 9px #e3a33a)}\n.qm-div{display:flex;align-items:center;justify-content:center;gap:8px;margin:8px auto 4px;width:64%;color:#e3a33a;font-size:18px;line-height:1}\n.qm-div::before,.qm-div::after{content:\"\";flex:1;height:2px;background:#b07a34}\n.qm-msg{min-height:44px;display:flex;align-items:center;justify-content:center;font-family:var(--f-display);font-size:24px;color:var(--creme);letter-spacing:1px}\n.qm-faixa{display:inline-block;white-space:nowrap;margin:2px -6px 0;padding:6px 30px 8px;font-family:var(--f-display);font-size:30px;letter-spacing:1px;color:#2a1208;\n  background:linear-gradient(#f6c860,#d8932e);filter:drop-shadow(0 3px 0 #3a1a08);\n  clip-path:polygon(0 0,100% 0,calc(100% - 16px) 50%,100% 100%,0 100%,16px 50%)}\n.cx button#qm-rolar{margin-top:6px}.cx button#qm-rolar[disabled]{opacity:.5}\n\n#lado{display:none}\n@media (min-width:960px) and (min-aspect-ratio:4/3){\n  .app{max-width:1180px;height:100%;min-height:0;display:grid;grid-template-columns:minmax(0,1.3fr) minmax(400px,1fr);grid-template-rows:auto auto auto minmax(0,1fr);column-gap:16px;row-gap:6px;padding:8px 16px}\n  .app>.topo{grid-column:1/3;grid-row:1}\n  .app>#cena{grid-column:1;grid-row:2/4;width:100%!important;height:auto!important;aspect-ratio:390/184;align-self:start}\n  .app>.dica{grid-column:2;grid-row:2;margin:0}\n  .app>.mesa{grid-column:2;grid-row:3}\n  .app>.cartela{grid-column:2;grid-row:4;margin:0;min-height:0}\n  #lado{display:flex;flex-direction:column;gap:8px;grid-column:1;grid-row:4;min-height:0;overflow:auto;background:#141b2b;border:3px solid #d49a48;box-shadow:inset 0 0 0 2px #2a1408;padding:12px 14px;color:#f1d9a8;font-size:16px;line-height:1.3}\n  #lado h3{margin:0;font-family:var(--f-display);font-weight:400;font-size:28px;color:#e3a33a;letter-spacing:1px}\n  #lado .ld-pod{display:flex;flex-wrap:wrap;gap:6px}\n  #lado .ld-pod i{font-style:normal;background:#2a1a24;border:2px solid #6b3a42;padding:2px 8px;font-size:15px}\n  #lado .ld-casas{font-family:var(--f-display);font-size:24px}\n  #lado .ld-casas b{color:#ff8a8a}#lado .ld-casas em{font-style:normal;color:#9bb6ff}\n  #lado small{opacity:.75}\n}\n\n/* ===== duelo com o visual novo da mesa ===== */\n.app{--fx:\"PixB\",\"JerseyG\",sans-serif}\n.app :is(.topo,.dica,.placas,.acao,.itens,.cartela) *{font-family:var(--fx)!important;font-weight:400!important}\n.topo{background:none!important;box-shadow:none!important;border:0!important;padding:6px 0 2px!important;margin-left:-2px!important;margin-right:-2px!important;align-items:center!important}\n.topo::before,.topo::after{display:none!important}\n.topo .placa-m{background-image:url(assets/ui/placa_matraqueado_2.png?0edcd259)!important;height:64px!important;background-size:contain!important;background-position:center!important}\n.topo .tit{flex:1 1 auto!important;margin:0 4px!important}.topo .tit b{display:none!important}\n#btn-sair,#btn-regras{border-style:solid!important;border-width:10px!important;border-image:url(assets/home/bt_classico_2.png?7142d25d) 13 fill/10px stretch!important;background:none!important;box-shadow:none!important;height:36px;padding:0 4px!important;font-size:17px!important;color:#fff2d6!important;min-width:70px;display:inline-flex!important;align-items:center;justify-content:center;gap:5px}\n#btn-sair::before{content:\"\";width:20px;height:18px;background:url(assets/ui/bt_menu_icone.png?d63a6b64) center/contain no-repeat}\n#btn-sair::after,#btn-regras::after{display:none!important}\n.dica{border-style:solid!important;border-width:9px!important;border-image:url(assets/ui/barra_dica_2.png?b7192079) 12 fill/9px stretch!important;background:none!important;box-shadow:none!important;min-height:34px;display:flex!important;align-items:center;justify-content:center;padding:1px 14px!important;position:relative;margin:4px 6px!important}\n.dica span{font-size:16px!important;color:#fff2d6!important;line-height:1.05;text-align:center}\n.dica::before,.dica::after{content:\"\";position:absolute;top:50%;width:9px;height:9px;margin-top:-4.5px;background:url(assets/home/bt_noitada_icone_2.png?3db06c06) center/contain no-repeat}\n.dica::before{left:0}.dica::after{right:0}\n.placas{border-style:solid!important;border-width:17px!important;border-image:url(assets/home/bt_continuar_4.png?939f8034) 23 fill/17px stretch!important;background:none!important;box-shadow:none!important;display:grid!important;grid-template-columns:1fr 1.3fr 1fr auto;gap:0!important;padding:0!important;border-width:14px!important;border-image-width:14px!important}\n.placa{border:0!important;border-image:none!important;background:none!important;box-shadow:none!important;min-height:0!important;padding:0 4px 4px!important;display:flex!important;flex-direction:column;align-items:center;justify-content:center;gap:2px;position:relative;color:#fff2d6!important}\n.placa::before,.placa::after{display:none!important}\n.placa+.placa{border-left:2px solid #c9952f!important}\n.placa>span{border-style:solid!important;border-width:0 14px!important;border-image:url(assets/ui/fita.png?415b26bc) 0 23 fill/0 14px stretch!important;background:none!important;box-shadow:none!important;height:20px;display:inline-flex!important;align-items:center;justify-content:center;padding:0 3px!important;font-size:14px!important;line-height:1!important;color:#3a1406!important;text-transform:uppercase;letter-spacing:1px;white-space:nowrap;opacity:1!important}\n.placa b{font-size:26px!important;color:#fff2d6!important;text-shadow:2px 2px 0 #000;line-height:.9!important}\n.placa.vendo{outline:0!important}.placa.vez b{color:#ffd75a!important}\n.placa.bomba .barra{position:static!important;display:block;width:90%;height:7px!important;border:1px solid #c9952f!important;background:#120a0c!important;margin-top:1px}\n.placa.bomba .barra i{background:linear-gradient(90deg,#ffd75a,#ff7a1e)!important}\n.placa.bomba.perigo .barra i{background:#ff3a2a!important}\n.acao{align-items:center!important;gap:8px!important}\n#btn-rolar{border-style:solid!important;border-width:18px 20px!important;border-image:url(assets/home/bt_noitada_3.png?482c80d1) 26 fill/18px 20px stretch!important;background:none!important;box-shadow:none!important;min-height:54px;padding:0!important;font-size:34px!important;color:#fff2d6!important;text-shadow:2px 2px 0 #4a0606;letter-spacing:2px;line-height:1;white-space:nowrap;display:flex!important;align-items:center;justify-content:center;gap:8px}\n#btn-rolar:active{border-image-source:url(assets/home/bt_noitada_apertado.png?7923a5e4)!important}\n#btn-rolar:disabled{filter:grayscale(.45) brightness(.75)}\n.tent{border-style:solid!important;border-width:11px!important;border-image:url(assets/ui/caixa_tentativas_2.png?fddff0a8) 14 fill/11px stretch!important;background:none!important;box-shadow:none!important;flex:none!important;width:98px!important;height:54px!important;padding:0 2px!important;display:grid!important;grid-template-columns:24px 1fr;align-content:center;align-items:center;column-gap:4px}\n.tent::before{content:\"\";grid-row:1/3;width:24px;height:24px;background:url(assets/ui/caixa_tentativas_icone.png?1152f59c) center/contain no-repeat}\n.tent span{font-size:12px!important;color:#fff2d6!important;line-height:1;text-align:center}\n.tent b{font-size:28px!important;color:#fff2d6!important;text-shadow:2px 2px 0 #000;line-height:.85!important;text-align:center}\n.itens{display:grid!important;grid-template-columns:repeat(4,1fr);gap:6px!important;margin:8px 0 2px!important}\n.itens:empty{display:grid!important}\n.item{border-style:solid!important;border-width:10px!important;border-image:url(assets/home/bt_classico_2.png?7142d25d) 13 fill/10px stretch!important;background:none!important;box-shadow:none!important;height:36px!important;min-height:0!important;min-width:0!important;padding:0 2px!important;display:flex!important;align-items:center;justify-content:center;font-size:16px!important;letter-spacing:.5px;color:#fff2d6!important;text-transform:uppercase;white-space:nowrap;overflow:hidden;opacity:1!important}\n.item[data-it]{color:var(--rar,#fff2d6)!important}\n.item.vazio{color:#7d6a52!important;filter:brightness(.8)}\n.item.hab{color:#ffe08a!important;border-image-source:url(assets/ui/body_surv_slots_slot_b4_hab.png?5ea317b9)!important;filter:none;box-shadow:0 0 10px 2px rgba(255,207,74,.55)!important;border-radius:7px!important}.item.hab.usado{filter:grayscale(.7) brightness(.7)}\n.item.usado{filter:grayscale(.7) brightness(.7)}\n.item.ativo{filter:brightness(1.3) drop-shadow(0 0 4px #ffd75a)}\n.cartela{border-style:solid!important;border-width:16px 18px!important;border-image:url(assets/ui/cartela.png?635814aa) 32 fill/16px 18px stretch!important;background:none!important;box-shadow:none!important;padding:0!important}\n@media not all and (min-width:960px) and (min-aspect-ratio:4/3){\n .app{height:100dvh;min-height:0;overflow:hidden}\n #cena{height:min(calc(min(100vw,430px)*.472),27vh)!important;min-height:0!important;flex:none}\n .cartela{flex:1 1 0!important;min-height:0!important}\n .cartela .bozo{grid-template-rows:repeat(3,minmax(0,1fr)) auto!important;min-height:0}\n .cartela .casa{min-height:0!important;overflow:hidden;padding:1px 2px!important;gap:0!important}\n .cartela .bozo{flex:1 1 0!important;height:auto!important;padding:0 4px 0!important;margin-top:-4px!important}\n .cartela .casa b:empty{display:none!important}\n .cartela .casa b{min-height:0!important;line-height:1!important}\n .cartela .casa strong{line-height:1!important}\n .cartela .casa.general{padding:2px!important}\n}\n@media (max-height:800px) and (max-width:959px){#cena{height:min(calc(min(100vw,430px)*.472),22vh)!important}.item{height:30px!important}}\n@media (max-height:700px) and (max-width:959px){#cena{height:min(calc(min(100vw,430px)*.472),21vh)!important}.dados{margin:0!important}.dado{width:min(14vw,46px)!important;height:min(14vw,46px)!important}}\n.cartela .bozo{background:transparent!important}\n.cartela .casa{background:transparent!important;border-color:#3a1c0c!important}\n.cartela .casa strong{text-transform:uppercase;font-size:clamp(12px,2.1vh,18px)!important;color:#2a1306!important;letter-spacing:1px}\n.cartela .casa b{font-size:clamp(14px,2.6vh,26px)!important}\n.cartela .total{border-style:solid!important;border-width:12px!important;border-image:url(assets/ui/cartela_3.png?c74fc763) 15 fill/12px stretch!important;background:none!important;box-shadow:none!important;margin:4px -18px -16px!important;min-height:40px;padding:0 6px!important;display:flex!important;align-items:center;gap:6px}\n.cartela .total::before,.cartela .total::after{content:\"\";flex:none;width:20px;height:24px;background:url(assets/ui/cartela_icone.png?4b2ec72e) center/contain no-repeat}\n.cartela .total::after{background-image:url(assets/ui/cartela_icone_2.png?c36c0a85)}\n.cartela .total span{font-size:24px!important;color:#fff2d6!important;text-transform:uppercase;letter-spacing:2px;text-shadow:2px 2px 0 #3a0404}\n.cartela .total b{margin-left:auto!important;font-size:32px!important;color:#fff2d6!important;text-shadow:2px 2px 0 #3a0404}\n.cartela .total{position:relative}.cartela .total .ver-cart{position:absolute!important;left:50%;top:50%;transform:translate(-50%,-50%);margin:0!important}\n.ver-cart{border-style:solid!important;border-width:10px!important;border-image:url(assets/home/bt_classico_2.png?7142d25d) 13 fill/10px stretch!important;background:none!important;box-shadow:none!important;height:28px;padding:0 6px!important;font-size:14px!important;color:#fff2d6!important}\n@media (max-height:760px){\n .dica{min-height:28px;margin:2px 6px!important}.dica span{font-size:14px!important}\n .placas{border-width:11px!important;border-image-width:11px!important}.placa>span{height:17px;font-size:12px!important}.placa b{font-size:21px!important}\n .placa.bomba .barra{height:5px!important}\n #btn-rolar{min-height:44px;font-size:28px!important}.tent{height:44px!important}.tent b{font-size:22px!important}.tent span{font-size:10px!important}\n .itens{margin:4px 0 0!important}.item{height:30px!important;font-size:14px!important}\n .cartela{border-width:11px 13px!important;border-image-width:11px 13px!important}\n .cartela .total{margin:3px -13px -11px!important;min-height:32px}.cartela .total span{font-size:19px!important}.cartela .total b{font-size:24px!important}\n .cartela .casa strong{font-size:12px!important}.cartela .casa b{font-size:14px!important}\n}\n/* placar compacto */\n.placas{border-width:10px!important;border-image-width:10px!important}\n.placa{flex-direction:column!important;flex-wrap:nowrap;gap:1px!important;padding:0 2px 2px!important}\n.placa>span{height:15px!important;font-size:11px!important;padding:0 1px!important;letter-spacing:.3px!important}\n.placa b{font-size:19px!important;line-height:1!important}\n.placa.bomba .barra{width:86%!important;height:5px!important;margin-top:1px}\n@media (min-width:381px){.placa>span{font-size:13px!important;height:17px!important}.placa b{font-size:23px!important}}\n.placas{grid-template-columns:1fr 1fr 1fr!important;grid-template-rows:auto auto!important;border-width:10px!important;border-image-width:10px!important;padding:0!important}\n.placa{flex-direction:row!important;flex-wrap:nowrap!important;justify-content:center!important;align-items:center!important;column-gap:4px!important;row-gap:1px!important;padding:1px 2px 2px!important}\n.placa>span{height:16px!important;font-size:11px!important;padding:0 1px!important;letter-spacing:0!important}\n.placa b{font-size:19px!important}\n.placa.bomba{grid-column:1/-1!important;grid-row:1!important;flex-wrap:wrap!important;border-left:0!important;border-bottom:2px solid #c9952f!important;padding-bottom:4px!important;margin-bottom:2px}\n.placa.bomba .barra{flex-basis:100%;width:96%!important;height:6px!important;margin:1px 0 3px!important;order:-1}\n.placa[data-v=\"ele\"]{grid-column:2;grid-row:2}.placa.rodada{grid-column:3;grid-row:2}.placa[data-v=\"eu\"]{grid-column:1;grid-row:2;border-left:0!important}\n.placa{padding:1px 5px 2px!important}\n@media (min-width:400px){.placa>span{font-size:13px!important;height:18px!important}.placa b{font-size:23px!important}}\n.etiquetas{height:14px!important;line-height:14px!important;margin:1px auto 2px!important;font-size:14px!important}\n.cartela .casa{display:flex!important;flex-direction:column;align-items:center;justify-content:center;gap:1px!important;padding:2px!important}\n.cartela .casa>*{position:static!important;margin:0!important}\n.cartela .casa strong{line-height:1!important}\n.cartela .casa b{line-height:1!important;min-height:0!important}\n.cartela .casa.pode b.x{font-size:clamp(9px,1.6vh,13px)!important;color:#b0895a!important;letter-spacing:2px!important;line-height:1!important}\n.cartela .casa b:empty{display:none!important}\n@media (max-width:380px){.placa>span{font-size:11px!important;letter-spacing:0}.placa b{font-size:21px!important}.item{font-size:13px!important;height:32px!important}}\n.cartela .casa{justify-content:flex-start!important;padding-top:3px!important}\n.cartela .casa.general{justify-content:center!important}\n</style><div class=\"app\" id=\"app\">\n  <header class=\"topo px\">\n    <button class=\"mini-btn px\" id=\"btn-sair\" type=\"button\">Sair</button>\n    <h1 class=\"tit\"><span class=\"placa-m\" role=\"img\" aria-label=\"Matraqueado\"></span><b id=\"tag-fase\">X1</b></h1>\n    <button class=\"mini-btn px\" id=\"btn-regras\" type=\"button\">Regras</button>\n  </header>\n  <canvas id=\"cena\" width=\"390\" height=\"184\" role=\"img\" aria-label=\"Mesa de bar escura, com o adversário do outro lado e a garrafa no meio\"></canvas>\n  <p class=\"dica px fora\" id=\"dica\" aria-live=\"polite\"></p>\n  <section class=\"mesa\" aria-label=\"Mesa de dados\">\n    <div class=\"placas\" id=\"placas\"></div>\n    <div class=\"dados\" id=\"dados\" aria-live=\"polite\"></div>\n    <div class=\"etiquetas\" id=\"etiquetas\" aria-hidden=\"true\"></div>\n    <div class=\"acao\">\n      <button type=\"button\" class=\"copo-btn\" id=\"btn-copo\" aria-label=\"Rolar os dados\"><canvas id=\"copo\" width=\"104\" height=\"112\" aria-hidden=\"true\"></canvas></button>\n      <button class=\"rolar px\" id=\"btn-rolar\" type=\"button\">JOGAR</button>\n      <div class=\"tent px\"><span>Tentativas</span><b id=\"tent\">3</b></div>\n    </div>\n    <div class=\"itens px\" id=\"itens\"></div>\n  </section>\n  <section class=\"cartela px\" id=\"cartela\" aria-label=\"Cartela de pontos\"></section>\n  <aside id=\"lado\" aria-label=\"Sobre o adversário\"></aside>\n</div>\n<div id=\"flash\" aria-hidden=\"true\"></div>\n<div class=\"tela\" id=\"tela\" hidden><div class=\"cx\" id=\"cx\"></div></div>\n";
function $(id){return raiz.getElementById(id)}
var CATS=X1.CATS,RODADAS=8,LIMITES=[60,55,50,45,40,35,30,25];   // limite da diferença em cada rodada
// CFG: o duelo da vez. No Modo Noitada cada fase de duelo passa o seu (rodadas, limites, adversário, força, relíquias do jogador)
var CFG={look:0,nome:"Rival",pensa:1,forca:0,pontosEu:null,aoFim:null,aoSair:null,ext:null};
function E(){return CFG.ext||{}}
function maxL(){return (E().lances||3)+(J.extra||0)}          // lances do jogador na rodada (quarto lance, itens e rolamento extra somam)
function nomeR(){return CFG.nome}
var ORDEM=[0,6,3, 1,7,4, 2,8,5, 9];                              // posição das casas na grade (igual à cartela do jogo)
var J,vendo="eu",ocupado=false;

/* ---------- som (usa o áudio do jogo, então respeita o botão Som) ---------- */
function audio(){return audioDoJogo()}
function bip(f,d,v,tipo,quando){var a=audio();if(!a)return;var o=a.createOscillator(),g=a.createGain(),t=a.currentTime+(quando||0);o.type=tipo||"square";o.frequency.setValueAtTime(f,t);g.gain.setValueAtTime(v||.05,t);g.gain.exponentialRampToValueAtTime(.0001,t+d);o.connect(g);g.connect(a.destination);o.start(t);o.stop(t+d+.02)}
function ruido(d,v){var a=audio();if(!a)return;var n=Math.floor(a.sampleRate*d),b=a.createBuffer(1,n,a.sampleRate),x=b.getChannelData(0),i;for(i=0;i<n;i++)x[i]=(Math.random()*2-1)*Math.pow(1-i/n,2);var s=a.createBufferSource(),g=a.createGain();s.buffer=b;g.gain.value=v;s.connect(g);g.connect(a.destination);s.start()}
function somRola(){for(var i=0;i<5;i++)bip(300+Math.random()*500,.03,.03,"square",i*.07)}
function somTapa(){ruido(.12,.5);bip(90,.12,.2,"sine")}
function somAnota(ok){if(ok){bip(520,.07,.05);bip(780,.1,.05,"square",.07)}else bip(160,.15,.06,"sawtooth")}
function somBoom(){ruido(1.1,.9);bip(60,.8,.4,"sine")}
function somTique(){bip(1400,.02,.03)}


/* ---------- abertura do chefe final ---------- */
var INTRO=null,INTRO_FALAS=["Então é você que anda limpando as mesas da minha casa...","Senta. A última rodada é por conta da casa."];
var IT={escuro:.7,aviso:3.4,chega:3.4,impacto:6.5,placa:6.7,sai:9.1,fala:9.5};   // tempos (s) de cada parte
function introInicia(){INTRO={t:0,fala:-1,car:0,espera:0,som:{},fim:-1};ocupado=true;if(CENA.chega)CENA.chega.t0=CENA.t+IT.chega}
function introSom(k,f){if(INTRO.som[k])return;INTRO.som[k]=1;f()}
function introPula(){   // toque na cena: pula a parte animada, completa o texto ou passa para a próxima fala
  if(!INTRO||INTRO.fim>=0)return;
  if(INTRO.t<IT.fala){INTRO.t=IT.fala;if(CENA.chega)CENA.chega.t0=CENA.t-20;INTRO.som={a:1,i:1,j:1}}
  else if(INTRO.car<INTRO_FALAS[INTRO.fala].length)INTRO.car=INTRO_FALAS[INTRO.fala].length;
  else introProxima();
}
function introProxima(){INTRO.fala++;INTRO.car=0;INTRO.espera=0;if(INTRO.fala>=INTRO_FALAS.length){INTRO.fala=INTRO_FALAS.length-1;INTRO.fim=0}}
function introTexto(txt,x,y,tam,cor,alinha){g.font=tam+'px "Jersey 10","Cinco",monospace';g.textAlign=alinha||"left";g.textBaseline="top";var mw=186;g.fillStyle="#08060a";g.fillText(txt,x+1,y+1,mw);g.fillStyle=cor;g.fillText(txt,x,y,mw)}   // maxWidth: nunca sai da cena
function introQuebra(txt,larg){var l=[],a="";txt.split(" ").forEach(function(p){var t=a?a+" "+p:p;g.font='8px "Jersey 10","Cinco",monospace';if(g.measureText(t).width>larg&&a){l.push(a);a=p}else a=t});return l.concat([a])}
function introCena(dt){
  if(!INTRO)return;
  var I=INTRO,t=(I.t+=dt),k,e,cv=$("cena");
  // escuridão: cai no começo; no holofote abre um círculo de luz no meio; volta no impacto
  var esc=t<IT.escuro?t/IT.escuro*.88:t<IT.impacto?.88:Math.max(0,.88-(t-IT.impacto)/.4*.88);
  if(esc>0){
    if(t>=IT.chega&&t<IT.impacto+.4){var gr=g.createRadialGradient(97,34,6,97,34,40);gr.addColorStop(0,"rgba(5,3,6,"+esc*.15+")");gr.addColorStop(1,"rgba(5,3,6,"+esc+")");g.fillStyle=gr}
    else g.fillStyle="rgba(5,3,6,"+esc+")";
    g.fillRect(0,0,195,92);
  }
  introSom("a",function(){[400,300,220,150,100].forEach(function(f,i){bip(f,.12,.05,"square",i*.09)});ruido(.25,.15)});
  // aviso piscando com sirene
  if(t>=IT.escuro&&t<IT.aviso){
    var on=(t*4)%1<.65,dx=(t*40)%16;
    [[18,8],[66,8]].forEach(function(b){g.fillStyle="#7a0c14";g.fillRect(0,b[0],195,b[1]);g.fillStyle="#ff2a3a";for(k=-16;k<210;k+=16){g.beginPath();g.moveTo(k+dx,b[0]);g.lineTo(k+dx+8,b[0]);g.lineTo(k+dx+4,b[0]+b[1]);g.lineTo(k+dx-4,b[0]+b[1]);g.fill()}});
    if(on){introTexto("!! CHEFE FINAL !!",97,34,20,"#ff3b3b","center");introTexto("O DONO DA CASA CHEGOU",97,53,8,"#ffd23e","center")}
    var n=Math.floor((t-IT.escuro)/.4);introSom("s"+n,function(){bip(n%2?660:880,.22,.05,"square")});
  }
  // passos pesados enquanto ele atravessa o salão
  if(t>=IT.chega&&t<IT.chega+2.6){var pn=Math.floor((t-IT.chega)/.42);introSom("p"+pn,function(){bip(70,.14,.18,"sine");ruido(.05,.08)})}
  // impacto: clarão, tremida e baixo
  if(t>=IT.impacto&&t<IT.impacto+.3){g.fillStyle="rgba(255,246,220,"+(1-(t-IT.impacto)/.3)+")";g.fillRect(0,0,195,92)}
  introSom("i",function(){bip(55,.7,.35,"sine");ruido(.35,.45)});
  if(t>=IT.impacto&&t<IT.impacto+.45&&cv){var a=(1-(t-IT.impacto)/.45)*4;cv.style.transform="translate("+((Math.random()-.5)*a).toFixed(1)+"px,"+((Math.random()-.5)*a).toFixed(1)+"px)"}else if(cv&&cv.style.transform)cv.style.transform="";
  // faixas de cinema (entram com a placa, saem no fim)
  var fx=t<IT.placa?0:Math.min(1,(t-IT.placa)/.25);if(I.fim>=0)fx=Math.max(0,1-I.fim/.3);
  if(fx>0){g.fillStyle="#050307";g.fillRect(0,0,195,Math.round(10*fx));g.fillRect(0,92-Math.round(10*fx),195,Math.round(10*fx))}
  // placa com o nome: entra pela esquerda, sai pela direita
  if(t>=IT.placa&&t<IT.sai+.3){
    introSom("j",function(){[262,311,392,523,622].forEach(function(f,i){bip(f,.16,.05,"square",i*.07)});bip(131,.8,.08,"triangle",.35);bip(196,.8,.06,"triangle",.35)});
    e=t<IT.placa+.3?1-Math.pow(1-(t-IT.placa)/.3,3):t<IT.sai?1:1+Math.pow((t-IT.sai)/.3,2);
    var px0=Math.round(-200+200*e);
    g.fillStyle="rgba(8,5,10,.92)";g.fillRect(px0,30,195,30);g.fillStyle="#e3b341";g.fillRect(px0,30,195,1);g.fillRect(px0,59,195,1);g.fillStyle="#a87a1f";g.fillRect(px0,32,195,1);g.fillRect(px0,57,195,1);
    introTexto("BLACK CAT",px0+97,32,22,"#ffd23e","center");introTexto("DONO DO KAT4 HOUSE",px0+97,50,8,"#fff6dc","center");
  }
  // fala em caixa de diálogo, letra a letra, com retrato
  if(t>=IT.fala){
    if(I.fala<0)introProxima();
    var txt=INTRO_FALAS[I.fala];
    if(I.fim<0){
      if(I.car<txt.length){var c0=Math.floor(I.car);I.car=Math.min(txt.length,I.car+dt*32);if(Math.floor(I.car)>c0&&txt[c0]!==" ")bip(520+Math.random()*80,.025,.025,"square")}
      else if((I.espera+=dt)>3)introProxima();
    }
    var bx=4,by=58,bw=187,bh=30,sp=SPR[4];
    g.fillStyle="rgba(8,5,10,.95)";g.fillRect(bx,by,bw,bh);g.strokeStyle="#fff6dc";g.lineWidth=1;g.strokeRect(bx+1.5,by+1.5,bw-3,bh-3);
    if(sp&&sp.ok){g.save();g.beginPath();g.rect(bx+4,by+4,22,22);g.clip();g.fillStyle="#2a1612";g.fillRect(bx+4,by+4,22,22);g.drawImage(sp.img,0,0,sp.w,sp.h,bx+4-17,by+4-4,sp.w,sp.h);g.restore();g.strokeStyle="#e3b341";g.strokeRect(bx+3.5,by+3.5,23,23)}
    introTexto("BLACK CAT",bx+31,by+3,8,"#ffd23e");
    introQuebra(txt.slice(0,Math.floor(I.car)),bw-38).forEach(function(l,j){introTexto(l,bx+31,by+11+j*8,8,"#fff6dc")});
    if(I.car>=txt.length&&I.fim<0&&(t*2)%1<.6)introTexto("▼",bx+bw-9,by+bh-10,8,"#ffd23e");
    if(I.fim>=0){I.fim+=dt;if(I.fim>.3){INTRO=null;ocupado=false;if(cv)cv.style.transform="";desenha()}}
  }
}

/* ---------- poderes dos adversários ---------- */
var PODERES={
  1:{nome:"Previsão",desc:"Em algumas rodadas a coruja prevê uma mão ruim, e o seu primeiro lance da rodada cai exatamente nela. Use os outros lances para escapar."},
  2:{nome:"Mão leve",desc:"Em algumas rodadas o guaxinim fica de olho: no primeiro lance com 2 ou mais dados guardados, ele rouba um deles ao acaso e o dado volta a rolar."},
  4:{nome:"Dono da casa",desc:"O Black Cat usa a previsão da coruja e a mão leve do guaxinim, alternando nas rodadas, e uma vez por duelo fecha a conta: tranca uma casa da sua cartela naquela rodada."}
};
// o que o Black Cat faz em cada rodada (10 rodadas): previsão, mão leve, fecha a conta, previsão, mão leve; nunca na 1ª nem na última
var GATO_ROD={1:"prev",3:"olho",5:"tranca",7:"prev",8:"olho"};
function poder(){return PODERES[CFG.look]?CFG.look:0}
function rodadaPoder(){var n=RODADAS,r=J.rod;return r>0&&r<n-1&&(r===1||r===Math.round(n/2)||r===n-2)}   // 3 vezes por duelo, nunca na 1ª nem na última rodada
function maoRuim(){   // sem Full, Seguida, Quadrada ou General, sem trinca, soma baixa
  for(var t=0;t<200;t++){
    var d=[0,0,0,0,0].map(function(){return 1+Math.floor(Math.random()*(t<100?4:6))});
    var c={};d.forEach(function(v){c[v]=(c[v]||0)+1});var mx=Math.max.apply(null,Object.keys(c).map(function(k){return c[k]}));
    var soma=d.reduce(function(a,b){return a+b},0);
    if(mx<=2&&soma<=14&&!X1.pontos(6,d,true)&&!X1.pontos(7,d,true)&&!X1.pontos(8,d,true)&&!X1.pontos(9,d,true))return d.sort();
  }
  return [1,1,2,3,6];
}
function balao(txt,dados,dur){CENA.balao={txt:txt,dados:dados||null,t0:CENA.t,dur:dur||0}}   // dur 0 = fica até sumir de propósito
function poderInicioRodada(){   // chamado quando volta a vez do jogador
  J.prev=null;J.olho=false;J.tranca=-1;
  if(CFG.look===4){var o=GATO_ROD[J.rod];if(!o||J.rod>=RODADAS-1)return;
    if(o==="prev"){J.prev=maoRuim();balao("Conheço esse jogo. Vai cair:",J.prev);aviso("PREVISÃO: "+J.prev.join(" "),"p");bip(990,.3,.04,"triangle");bip(1320,.4,.03,"triangle",.15)}
    if(o==="olho"){J.olho=true;balao("Esses dados são do bar, né?",null,3);aviso("O BLACK CAT ESTÁ DE OLHO NOS SEUS DADOS","p");bip(300,.08,.05,"square");bip(240,.12,.05,"square",.1)}
    if(o==="tranca"){var livres=ORDEM.filter(function(ci){return J.eu.sc[CATS[ci].id]==null});
      if(livres.length>=3){var bons=livres.filter(function(ci){return ci>=5});var esc=(bons.length?bons:livres);J.tranca=esc[Math.floor(Math.random()*esc.length)];
        balao("Regra nova do bar: essa fechou.",null,2.6);aviso("FECHOU A CONTA: "+CATS[J.tranca].nome.toUpperCase()+" TRANCADA NESTA RODADA","p");somTapa();treme("tapa")}}
    return;}
  if(!poder()||!rodadaPoder())return;
  if(CFG.look===1){J.prev=maoRuim();balao(["As estrelas me dizem que...","Vejo nas cartas: seus dados serão","Os astros não mentem..."][Math.floor(Math.random()*3)],J.prev);aviso("PREVISÃO: "+J.prev.join(" "),"p");bip(990,.3,.04,"triangle");bip(1320,.4,.03,"triangle",.15)}
  if(CFG.look===2){J.olho=true;balao("Que dados bonitos...",null,3);aviso("O GUAXINIM ESTÁ DE OLHO NOS SEUS DADOS","p");bip(300,.08,.05,"square");bip(240,.12,.05,"square",.1)}
}
function poderRouba(){   // antes de rolar: rouba o melhor dado guardado
  if(!J.olho||J.lances===0)return;
  var gs=[];for(var i=0;i<5;i++)if(J.guard[i])gs.push(i);
  if(gs.length<2)return;   // isca de 1 dado não gasta o poder: ele espera
  var melhor=gs[Math.floor(Math.random()*gs.length)];
  J.olho=false;J.guard[melhor]=false;
  balao(CFG.look===4?"Quero de volta!":"Esse aqui é meu!",null,2.2);aviso("MÃO LEVE! ROUBOU SEU "+J.dados[melhor],"p");ruido(.08,.2);bip(700,.05,.05,"square");bip(1050,.07,.05,"square",.06);treme("tapa");
}
var MINI=null;
function dadoMini(v){   // dadinho de 20 px (10 na cena 2x) desenhado na paleta dos dados do jogo, com pintas redondas e iguais
  if(!MINI){MINI={};var P={1:[[1,1]],2:[[0,0],[2,2]],3:[[0,0],[1,1],[2,2]],4:[[0,0],[2,0],[0,2],[2,2]],5:[[0,0],[2,0],[1,1],[0,2],[2,2]],6:[[0,0],[2,0],[0,1],[2,1],[0,2],[2,2]]};
    for(var k=1;k<=6;k++){var c=document.createElement("canvas");c.width=c.height=20;var x=c.getContext("2d");
      x.fillStyle="#1a0a0e";x.beginPath();x.roundRect?x.roundRect(0,0,20,20,4):x.rect(0,0,20,20);x.fill();
      x.fillStyle="#c9a26e";x.beginPath();x.roundRect?x.roundRect(1,1,18,18,3):x.rect(1,1,18,18);x.fill();
      x.fillStyle="#f6dfb2";x.beginPath();x.roundRect?x.roundRect(1,1,18,16,3):x.rect(1,1,18,16);x.fill();
      x.fillStyle="#fff3d6";x.fillRect(4,2,12,1);
      x.fillStyle="#1a0a0e";P[k].forEach(function(q){x.beginPath();x.arc(5.5+q[0]*4.5,5+q[1]*4.5,1.9,0,7);x.fill()});
      MINI[k]=c}}
  return MINI[v];
}
function poderCena(){   // fala do adversário na mesma caixa de diálogo da abertura do chefe: retrato, nome e texto letra a letra
  var b=CENA.balao;if(!b)return;
  if((b.dur&&CENA.t-b.t0>b.dur)||J.fim||INTRO){CENA.balao=null;return}
  var c0=Math.floor(b.car||0);b.car=Math.min(b.txt.length,(CENA.t-b.t0)*34);if(Math.floor(b.car)>c0&&b.txt[c0]&&b.txt[c0]!==" ")bip(520+Math.random()*80,.025,.022,"square");
  var bx=4,by=58,bw=187,bh=30,sp=SPR[CFG.look],a=Math.min(1,(CENA.t-b.t0)/.12);
  g.save();g.globalAlpha=a;
  g.fillStyle="rgba(8,5,10,.95)";g.fillRect(bx,by,bw,bh);g.strokeStyle="#fff6dc";g.lineWidth=1;g.strokeRect(bx+1.5,by+1.5,bw-3,bh-3);
  if(sp&&sp.ok){   // retrato sem zoom: o busto inteiro cabe no quadrinho
    var k=Math.min(22/sp.w,22/sp.h),dw=sp.w*k,dh=sp.h*k;g.fillStyle="#2a1612";g.fillRect(bx+4,by+4,22,22);
    g.imageSmoothingEnabled=true;g.drawImage(sp.img,0,0,sp.w,sp.h,bx+4+(22-dw)/2,by+4+(22-dh),dw,dh);g.imageSmoothingEnabled=false;
    g.strokeStyle="#e3b341";g.strokeRect(bx+3.5,by+3.5,23,23)}
  introTexto(nomeR().toUpperCase(),bx+31,by+3,8,"#ffd23e");
  var txt=b.txt.slice(0,Math.floor(b.car));
  if(b.dados){
    introTexto(txt,bx+31,by+10,8,"#fff6dc");
    if(b.car>=b.txt.length)b.dados.forEach(function(v,i){var f=dadoMini(v);if(f)g.drawImage(f,bx+31+i*13,by+17,10,10)});   // os mesmos dados do jogo
  }else introQuebra(txt,bw-38).forEach(function(l,j){introTexto(l,bx+31,by+11+j*8,8,"#fff6dc")});
  g.restore();
}
/* ---------- estado ---------- */
function novo(){
  ficha++;                                     // invalida qualquer jogada antiga que ainda esteja em andamento
  J={rod:0,vez:"eu",eu:{sc:{},tot:(E().ptsIni|0)},ele:{sc:{},tot:0},dados:[0,0,0,0,0],guard:[false,false,false,false,false],lances:0,boca:false,fim:null,nova:null,extra:0,carta:null,modo:-1};
  vendo="eu";ocupado=false;
  CENA.alvo=Math.PI;CENA.ang=Math.PI;CENA.vel=0;CENA.boom=null;CENA.morto=null;CENA.dadosDele=null;CENA.balao=null;CENA.chega=CHG[CFG.look]?{t0:CENA.t}:null;INTRO=null;if(CFG.look===4&&CHG[4])introInicia();   // o chefe final tem abertura
  $("tela").hidden=true;$("tela").classList.remove("quem");J.primeiro="eu";ocupado=true;desenha();quemComeca();
}
function mask(q){var m=0,i;for(i=0;i<10;i++)if(q.sc[CATS[i].id]==null)m|=1<<i;return m}
function dif(){return Math.abs(J.eu.tot-J.ele.tot)}
function limite(){return LIMITES[Math.min(J.rod,RODADAS-1)]}

/* ---------- desenho da interface ---------- */
var PIPS={1:[4],2:[0,8],3:[0,4,8],4:[0,2,6,8],5:[0,2,4,6,8],6:[0,2,3,5,6,8]};
function htmlDado(v,i,fica,rolando,meu,cx){
  var h="",k;
  if(!v)return '<div class="dado vazio"></div>';
  for(k=0;k<9;k++)h+='<i'+(PIPS[v].indexOf(k)>=0?' class="on"':'')+'></i>';
  var cl="dado"+(fica?" guardado":"")+(rolando?" rola":"")+(cx||"");
  cl+='" data-v="'+v;
  return meu?'<button type="button" class="'+cl+'" data-i="'+i+'" aria-pressed="'+!!fica+'" aria-label="Dado '+(i+1)+', valor '+v+(fica?", guardado":"")+'">'+h+'</button>':'<div class="'+cl+'">'+h+'</div>';
}
function desenhaDados(rolando){
  var h="",e="",i,meu=J.vez==="eu";
  var cor=meu&&E().classeDado;
  for(i=0;i<5;i++){h+=htmlDado(J.dados[i],i,J.guard[i],rolando&&!J.guard[i],meu&&!rolando&&J.lances>0&&(J.lances<maxL()||J.modo>=0),(cor?E().classeDado(i,J.dados[i],J.lances>0&&!rolando,J.dados):"")+(meu&&J.carta?" carta-"+J.carta:"")+(meu&&J.modo>=0?" alvo":""));e+="<span>"+(J.guard[i]&&J.dados[i]?"fica":"")+"</span>"}
  $("dados").innerHTML=h;$("etiquetas").innerHTML=e;
}
// a cartela segue o desenho da cartela do jogo: 3 x 3, General embaixo e a faixa do Total
function riscaVelha(bz,sc){   // traço vermelho por cima das linhas feitas
  if(bz)Array.prototype.forEach.call(bz.children,function(el,k){if(k<10&&feitaPos(sc,k))el.classList.add("cheia")});
  var ls=linhasDe(sc);if(!bz||!ls.length)return;
  var r=bz.getBoundingClientRect(),cs=bz.children,h='';if(!r.width)return;
  ls.forEach(function(l){
    var a=cs[l[0]].getBoundingClientRect(),b=cs[l[l.length-1]].getBoundingClientRect();
    var x1=a.left+a.width/2-r.left,y1=a.top+a.height/2-r.top,x2=b.left+b.width/2-r.left,y2=b.top+b.height/2-r.top,dx=(x2-x1)*.12,dy=(y2-y1)*.12;
    h+='<line x1="'+(x1-dx)+'" y1="'+(y1-dy)+'" x2="'+(x2+dx)+'" y2="'+(y2+dy)+'"/>';
  });
  bz.insertAdjacentHTML("beforeend",'<svg class="velha" width="'+r.width+'" height="'+r.height+'" aria-hidden="true">'+h+'</svg>');
}
function desenhaCartela(){
  var q=J[vendo],meu=vendo==="eu",pode=meu&&J.vez==="eu"&&J.lances>0&&!ocupado&&!J.fim,h='<div class="bozo">',k,ci,c,v,p,cl;
  for(k=0;k<10;k++){
    ci=ORDEM[k];c=CATS[ci];v=q.sc[c.id];
    cl="casa"+(k<6?" linha":"")+(k<9&&k%3===1?" meio":"")+(k===7?" fundo":"")+(k===9?" general":"");
    if(v!=null)h+='<div class="'+cl+(v===0?' riscada':' feita')+(J.nova===vendo+c.id?' nova':'')+'"><strong>'+c.nome+'</strong><b>'+(v===0?"X":v)+'</b></div>';
    else if(pode&&ci===J.tranca)h+='<div class="'+cl+' trancada"><strong>'+c.nome+'</strong><b>fechada</b></div>';
    else if(pode){p=valor("eu",ci);h+='<button type="button" class="'+cl+' pode" data-c="'+ci+'" aria-label="'+(p?"Anotar "+p+" em ":"Riscar ")+c.nome+'"><strong>'+c.nome+'</strong><b'+(p?'':' class="x"')+'>'+(p||"riscar")+'</b></button>'}
    else h+='<div class="'+cl+'"><strong>'+c.nome+'</strong><b></b></div>';
  }
  var vc='<button type="button" class="ver-cart" id="btn-vercart">'+(meu?"Ver "+nomeR()+"<i>▶</i>":"<i>◀</i>Minha cartela")+'</button>';
  $("cartela").innerHTML=h+'</div><div class="total"><span>'+"Total"+'</span>'+(J.fim?'':vc)+'<b>'+q.tot+'</b></div>';
  if(E().velha)riscaVelha($("cartela").querySelector(".bozo"),q.ch||{});
  $("cartela").className="cartela px"+(meu?"":" dele");
}
// placas: você, a bomba (diferença / limite, com a barra enchendo), ele e a rodada. Tocar em "Você" ou "Ele" troca a cartela à mostra
function desenhaPlacas(){
  var d=dif(),L=limite(),joga=!J.fim;
  $("placas").innerHTML=
    '<button type="button" class="placa px'+(joga&&J.vez==="eu"?' vez':'')+(vendo==="eu"?' vendo':'')+'" data-v="eu" aria-label="Você, '+J.eu.tot+' pontos. Ver a sua cartela"><span>Você</span><b>'+J.eu.tot+'</b></button>'+
    '<div class="placa px bomba'+(d>=.8*L?' perigo':'')+'" aria-label="Diferença de '+d+' pontos. A garrafa estoura acima de '+L+'"><span>Pressão</span><b>'+d+'/'+L+'</b><i class="barra"><i style="width:'+Math.min(100,100*d/L)+'%"></i></i></div>'+
    '<button type="button" class="placa px'+(joga&&J.vez==="ele"?' vez':'')+(vendo==="ele"?' vendo':'')+'" data-v="ele" aria-label="'+nomeR()+', '+J.ele.tot+' pontos. Ver a cartela de '+nomeR()+'"><span>'+nomeR()+'</span><b>'+J.ele.tot+'</b></button>'+
    '<div class="placa rodada px"><span>Rodada</span><b>'+Math.min(J.rod+1,RODADAS)+'/'+RODADAS+'</b></div>';
}
function desenha(rolando){if(typeof desenhaLado==="function")setTimeout(desenhaLado,0);
  var meu=J.vez==="eu",b=$("btn-rolar");
  desenhaPlacas();desenhaDados(rolando);desenhaCartela();
  $("tent").textContent=meu&&!J.fim?maxL()-J.lances:"-";
  b.disabled=!meu||ocupado||J.lances>=maxL()||!!J.fim;desenhaItens();b.textContent=J.lances===0?"JOGAR":"ROLAR";
  if(J.fim){$("dica").innerHTML="<span>Fim do duelo.</span>";return}
  var d=dif(),L=limite(),t;
  if(!meu)t="Vez de "+nomeR()+".";
  else if(J.lances===0&&J.carta)t="Carta ativa: os dados desta rodada saem viciados.";
  else if(J.lances===0)t=J.eu.tot<J.ele.tot?"<b>"+d+"</b> atrás. Passou de <b>"+L+"</b>, estoura em você.":J.eu.tot>J.ele.tot?"<b>"+d+"</b> na frente. Abra mais de <b>"+L+"</b> e estoura do outro lado.":"Empatados. Abrir mais de <b>"+L+"</b> estoura o outro.";
  else if(J.modo>=0)t="Toque no dado que quer mudar (toque no item de novo para cancelar).";
  else if(J.lances<maxL())t="Toque nos dados para manter, ou anote.";
  else t="Sem tentativas: anote ou risque uma casa.";
  $("dica").innerHTML="<span>"+t+"</span>";
}
// pega do jogo o fundo manchado e o desenho do copo, para a tela do X1 ficar com a mesma cara
function tema(){
  try{var ini=document.getElementById("inicio");if(ini&&ini.style.backgroundImage)$("app").style.backgroundImage=ini.style.backgroundImage}catch(e){}
  try{var cp=document.getElementById("copo");if(cp)$("copo").getContext("2d").drawImage(cp,0,0)}catch(e){}
}
function aviso(txt,cls){var e=document.createElement("div");e.className="aviso"+(cls?" "+cls:"");e.textContent=txt;$("app").appendChild(e);setTimeout(function(){e.remove()},950)}
function treme(c){if(!efeitosOk())return;var a=$("app");a.classList.remove("treme","tapa");void a.offsetWidth;a.classList.add(c)}

/* ---------- a cena (pixel art, 195 x 92) ---------- */
var CENA={ang:Math.PI,alvo:Math.PI,vel:0,t:0,pisca:0,proxPisca:2,boom:null,morto:null,dadosDele:null,olha:0};
var cv=$("cena"),g=cv.getContext("2d");g.setTransform(2,0,0,2,0,0);   // cena em 2x: coordenadas continuam 195x92

/* ---------- garrafa no lugar da bomba ---------- */
var GAR={cx:97,cy:64,L:44,k:.42,img:["assets/garrafa/pressao_1.png?9ff53959", "assets/garrafa/pressao_2.png?9b1ccc23", "assets/garrafa/pressao_3.png?5ae1c8f5", "assets/garrafa/pressao_4.png?814638f5", "assets/garrafa/pressao_5.png?a973acca", "assets/garrafa/pressao_6.png?f6b21ba3"].map(function(s){var i=new Image();i.src=s;return i}),lado:null,spray:[],v3:[{"th": 0, "src": "assets/garrafa/giro_fechada/000.png?33a3711c", "open": "assets/garrafa/giro_aberta/000.png?5dc11825", "w": 45, "h": 18, "cx": 22.44, "cy": 8.67, "cap": [[38, 6], [38, 7], [39, 5], [39, 8], [40, 5], [40, 7], [41, 4], [41, 8], [41, 10], [42, 4], [42, 9], [42, 11], [43, 4], [43, 5], [43, 6], [43, 7], [43, 8], [43, 9], [43, 10], [43, 11]], "ccx": 41.225806451612904, "ccy": 7.0}, {"th": 25, "src": "assets/garrafa/giro_fechada/025.png?831c61ed", "open": "assets/garrafa/giro_aberta/025.png?af9351f8", "w": 37, "h": 28, "cx": 18.53, "cy": 13.515, "cap": [[29, 3], [30, 2], [30, 4], [30, 5], [31, 1], [31, 4], [31, 5], [32, 0], [32, 3], [33, 1], [33, 2], [33, 4], [34, 1], [34, 3], [35, 2], [35, 3], [35, 4], [35, 5], [35, 6]], "ccx": 32.32, "ccy": 2.84}, {"th": 50, "src": "assets/garrafa/giro_fechada/050.png?305690e1", "open": "assets/garrafa/giro_aberta/050.png?85da6647", "w": 31, "h": 30, "cx": 15.385000000000002, "cy": 14.705000000000002, "cap": [[23, 3], [23, 4], [24, 1], [24, 3], [24, 4], [24, 5], [25, 1], [25, 2], [25, 3], [25, 5], [26, 0], [26, 3], [27, 1], [27, 2], [28, 1], [28, 3], [29, 2], [29, 3], [29, 4], [29, 5]], "ccx": 26.08695652173913, "ccy": 2.608695652173913}, {"th": 70, "src": "assets/garrafa/giro_fechada/070.png?2c774543", "open": "assets/garrafa/giro_aberta/070.png?5bac531d", "w": 23, "h": 31, "cx": 11.39, "cy": 15.13, "cap": [[12, 4], [13, 4], [14, 2], [14, 4], [15, 1], [15, 3], [15, 4], [15, 5], [16, 0], [16, 3], [16, 5], [17, 0], [17, 2], [17, 3], [17, 5], [17, 6], [18, 0], [18, 1], [18, 6], [19, 1], [19, 2], [20, 2], [20, 3], [21, 3], [21, 4]], "ccx": 16.689655172413794, "ccy": 2.7241379310344827}, {"th": 90, "src": "assets/garrafa/giro_fechada/090.png?1a63d8e8", "open": "assets/garrafa/giro_aberta/090.png?a2b4d410", "w": 19, "h": 31, "cx": 9.520000000000001, "cy": 15.13, "cap": [[5, 5], [6, 2], [6, 5], [7, 1], [7, 2], [7, 4], [7, 5], [8, 0], [8, 3], [8, 5], [9, 0], [9, 2], [9, 3], [9, 5], [10, 0], [10, 1], [10, 4], [10, 5], [11, 1], [11, 4], [11, 5], [12, 2], [12, 5], [13, 5]], "ccx": 8.862068965517242, "ccy": 2.9655172413793105}, {"th": 110, "src": "assets/garrafa/giro_fechada/110.png?a9e1f76d", "open": "assets/garrafa/giro_aberta/110.png?8ee6567b", "w": 23, "h": 31, "cx": 11.56, "cy": 15.13, "cap": [[1, 3], [1, 4], [2, 2], [2, 3], [3, 1], [3, 2], [4, 0], [4, 1], [4, 6], [5, 0], [5, 2], [5, 3], [5, 5], [5, 6], [6, 0], [6, 3], [6, 5], [7, 1], [7, 3], [7, 4], [7, 5], [8, 2], [8, 4], [9, 4], [10, 4]], "ccx": 5.310344827586207, "ccy": 2.7241379310344827}, {"th": 130, "src": "assets/garrafa/giro_fechada/130.png?583fe2db", "open": "assets/garrafa/giro_aberta/130.png?67e87404", "w": 31, "h": 30, "cx": 15.555000000000001, "cy": 14.705000000000002, "cap": [[1, 2], [1, 3], [1, 4], [1, 5], [2, 1], [2, 3], [3, 1], [3, 2], [4, 0], [4, 3], [5, 1], [5, 2], [5, 3], [5, 5], [6, 1], [6, 3], [6, 4], [6, 5], [7, 3], [7, 4]], "ccx": 3.9130434782608696, "ccy": 2.608695652173913}, {"th": 155, "src": "assets/garrafa/giro_fechada/155.png?c8f8c0bd", "open": "assets/garrafa/giro_aberta/155.png?cf0317a9", "w": 37, "h": 28, "cx": 18.700000000000003, "cy": 13.515, "cap": [[1, 2], [1, 3], [1, 4], [1, 5], [1, 6], [2, 1], [2, 3], [3, 1], [3, 2], [3, 4], [4, 0], [4, 3], [5, 1], [5, 4], [5, 5], [6, 2], [6, 4], [6, 5], [7, 3]], "ccx": 3.68, "ccy": 2.84}, {"th": 180, "src": "assets/garrafa/giro_fechada/180.png?346fa986", "open": "assets/garrafa/giro_aberta/180.png?c5fdd8a6", "w": 45, "h": 19, "cx": 22.185000000000002, "cy": 9.01, "cap": [[1, 5], [1, 6], [1, 7], [1, 8], [1, 9], [1, 10], [1, 11], [1, 12], [2, 5], [2, 12], [3, 5], [3, 12], [4, 6], [4, 9], [4, 10], [4, 11], [5, 6], [5, 8], [6, 6], [6, 7], [6, 8], [6, 9]], "ccx": 3.0, "ccy": 8.27027027027027}, {"th": 195, "src": "assets/garrafa/giro_fechada/195.png?5c64e7b2", "open": "assets/garrafa/giro_aberta/195.png?846f8f12", "w": 44, "h": 22, "cx": 22.1, "cy": 10.030000000000001, "cap": [[1, 10], [1, 11], [1, 12], [1, 13], [1, 14], [1, 15], [2, 9], [2, 16], [3, 9], [3, 17], [4, 9], [4, 16], [5, 10], [5, 11], [5, 12], [5, 13], [5, 14], [5, 15], [5, 16]], "ccx": 3.0526315789473686, "ccy": 12.710526315789474}, {"th": 215, "src": "assets/garrafa/giro_fechada/215.png?36217f68", "open": "assets/garrafa/giro_aberta/215.png?9da02250", "w": 40, "h": 26, "cx": 20.060000000000002, "cy": 12.155000000000001, "cap": [[1, 15], [1, 16], [1, 17], [1, 18], [1, 19], [1, 20], [2, 14], [2, 21], [3, 14], [3, 21], [4, 14], [4, 15], [4, 22], [5, 16], [5, 21], [6, 17], [6, 18], [6, 21], [7, 19], [7, 20]], "ccx": 3.5454545454545454, "ccy": 18.0}, {"th": 235, "src": "assets/garrafa/giro_fechada/235.png?efd6dbf8", "open": "assets/garrafa/giro_aberta/235.png?9f6e9d2e", "w": 32, "h": 29, "cx": 15.895000000000001, "cy": 13.600000000000001, "cap": [[0, 20], [1, 18], [1, 19], [1, 21], [1, 22], [1, 23], [2, 17], [2, 24], [3, 18], [3, 24], [4, 19], [4, 25], [5, 19], [5, 25], [6, 20], [6, 24], [7, 21], [7, 24], [8, 21], [8, 22], [8, 23], [8, 26], [10, 25]], "ccx": 4.12, "ccy": 21.58}, {"th": 240, "src": "assets/garrafa/giro_fechada/240.png?89a09a82", "open": "assets/garrafa/giro_aberta/240.png?10683f87", "w": 31, "h": 31, "cx": 15.47, "cy": 14.96, "cap": [[1, 21], [1, 22], [1, 23], [1, 24], [2, 19], [2, 20], [2, 25], [3, 20], [3, 26], [4, 20], [4, 26], [5, 21], [5, 27], [6, 21], [6, 27], [7, 22], [7, 26], [8, 22], [8, 26], [9, 23], [9, 24], [9, 25], [9, 28], [10, 27]], "ccx": 4.907407407407407, "ccy": 23.5}, {"th": 260, "src": "assets/garrafa/giro_fechada/260.png?25365041", "open": "assets/garrafa/giro_aberta/260.png?e1a4d886", "w": 22, "h": 33, "cx": 11.305000000000001, "cy": 15.64, "cap": [[1, 23], [1, 24], [1, 25], [1, 26], [2, 23], [2, 27], [2, 28], [3, 23], [3, 28], [4, 23], [4, 29], [5, 24], [5, 29], [6, 24], [6, 29], [7, 24], [7, 28], [8, 24], [8, 28], [9, 24], [9, 25], [9, 26], [9, 27], [11, 27]], "ccx": 5.0, "ccy": 25.86}, {"th": 270, "src": "assets/garrafa/giro_fechada/270.png?f357d77a", "open": "assets/garrafa/giro_aberta/270.png?32df75ac", "w": 20, "h": 33, "cx": 9.860000000000001, "cy": 16.150000000000002, "cap": [[5, 25], [5, 26], [6, 25], [6, 27], [6, 28], [6, 30], [7, 25], [7, 28], [8, 25], [8, 29], [9, 25], [9, 29], [10, 25], [10, 29], [11, 25], [11, 29], [12, 25], [12, 29], [13, 25], [13, 28], [14, 25], [14, 26], [14, 27]], "ccx": 9.581395348837209, "ccy": 26.790697674418606}, {"th": 280, "src": "assets/garrafa/giro_fechada/280.png?a2e8ccf0", "open": "assets/garrafa/giro_aberta/280.png?8bfb031c", "w": 22, "h": 33, "cx": 11.135000000000002, "cy": 15.64, "cap": [[10, 27], [12, 24], [12, 25], [12, 26], [12, 27], [13, 24], [13, 28], [14, 24], [14, 28], [15, 24], [15, 29], [16, 24], [16, 29], [17, 23], [17, 29], [18, 23], [18, 28], [19, 23], [19, 27], [19, 28], [20, 23], [20, 24], [20, 25], [20, 26]], "ccx": 16.0, "ccy": 25.86}, {"th": 300, "src": "assets/garrafa/giro_fechada/300.png?4c6176c8", "open": "assets/garrafa/giro_aberta/300.png?1d00085a", "w": 31, "h": 31, "cx": 15.3, "cy": 14.96, "cap": [[20, 27], [21, 23], [21, 24], [21, 25], [21, 28], [22, 22], [22, 26], [23, 22], [23, 26], [24, 21], [24, 27], [25, 21], [25, 27], [26, 20], [26, 26], [27, 20], [27, 26], [28, 19], [28, 20], [28, 25], [29, 21], [29, 22], [29, 23], [29, 24]], "ccx": 25.09259259259259, "ccy": 23.5}, {"th": 305, "src": "assets/garrafa/giro_fechada/305.png?a0a5d648", "open": "assets/garrafa/giro_aberta/305.png?36a6bdab", "w": 26, "h": 28, "cx": 13.005, "cy": 13.345, "cap": [[17, 21], [17, 22], [18, 20], [18, 23], [19, 19], [19, 23], [20, 19], [20, 24], [21, 18], [21, 24], [22, 17], [22, 24], [23, 17], [23, 23], [24, 18], [24, 19], [24, 20], [24, 21], [24, 22]], "ccx": 21.022727272727273, "ccy": 20.772727272727273}, {"th": 320, "src": "assets/garrafa/giro_fechada/320.png?b9428853", "open": "assets/garrafa/giro_aberta/320.png?b24ed65d", "w": 37, "h": 29, "cx": 18.615000000000002, "cy": 13.600000000000001, "cap": [[28, 22], [29, 21], [29, 23], [29, 24], [30, 20], [30, 24], [31, 19], [31, 25], [32, 18], [32, 25], [33, 17], [33, 25], [34, 17], [34, 23], [34, 24], [35, 18], [35, 19], [35, 20], [35, 21], [35, 22]], "ccx": 32.148936170212764, "ccy": 21.29787234042553}, {"th": 325, "src": "assets/garrafa/giro_fechada/325.png?2bfbc34e", "open": "assets/garrafa/giro_aberta/325.png?20a009c5", "w": 36, "h": 24, "cx": 17.935000000000002, "cy": 11.39, "cap": [[28, 17], [28, 18], [29, 15], [29, 16], [29, 19], [30, 14], [30, 19], [31, 13], [31, 20], [32, 13], [32, 20], [33, 13], [33, 19], [34, 14], [34, 15], [34, 16], [34, 17], [34, 18]], "ccx": 31.365853658536587, "ccy": 16.463414634146343}, {"th": 345, "src": "assets/garrafa/giro_fechada/345.png?c0dc807f", "open": "assets/garrafa/giro_aberta/345.png?6ff2c54d", "w": 43, "h": 20, "cx": 21.675, "cy": 9.520000000000001, "cap": [[36, 9], [36, 10], [37, 9], [37, 11], [37, 12], [37, 13], [37, 14], [38, 8], [38, 15], [39, 8], [39, 15], [40, 8], [40, 14], [40, 15], [41, 8], [41, 9], [41, 10], [41, 11], [41, 12], [41, 13]], "ccx": 38.8421052631579, "ccy": 11.236842105263158}].map(function(o){var i=new Image();i.src=o.src;o.img=i;var j=new Image();j.src=o.open;o.imgA=j;return o})};
var QUEDA=Object.assign({0:{"w": 69, "h": 77, "fr": ["assets/rivais/queda_rival1_vira-lata/01.png?955f35ab", "assets/rivais/queda_rival1_vira-lata/02.png?6e40e229", "assets/rivais/queda_rival1_vira-lata/03.png?e988405b", "assets/rivais/queda_rival1_vira-lata/04.png?22b15d15", "assets/rivais/queda_rival1_vira-lata/05.png?c7d22c73", "assets/rivais/queda_rival1_vira-lata/06.png?225728fb", "assets/rivais/queda_rival1_vira-lata/07.png?0d195571", "assets/rivais/queda_rival1_vira-lata/08.png?d4aedde5"]}},{"4": {"w": 81, "h": 80, "fr": ["assets/rivais/queda_chefe_final_black-cat/01.png?4a328867", "assets/rivais/queda_chefe_final_black-cat/02.png?641b9518", "assets/rivais/queda_chefe_final_black-cat/03.png?070e8e8c", "assets/rivais/queda_chefe_final_black-cat/04.png?55bbf372", "assets/rivais/queda_chefe_final_black-cat/05.png?7de70421", "assets/rivais/queda_chefe_final_black-cat/06.png?14178a45", "assets/rivais/queda_chefe_final_black-cat/07.png?798edfc0"]}, "1": {"w": 79, "h": 84, "fr": ["assets/rivais/queda_chefe1_coruja/01.png?d2e401aa", "assets/rivais/queda_chefe1_coruja/02.png?5ef2c8fc", "assets/rivais/queda_chefe1_coruja/03.png?e6277995", "assets/rivais/queda_chefe1_coruja/04.png?14ddcae5", "assets/rivais/queda_chefe1_coruja/05.png?d1002db6", "assets/rivais/queda_chefe1_coruja/06.png?4294f19a", "assets/rivais/queda_chefe1_coruja/07.png?e3f4fc86"]}, "2": {"w": 78, "h": 82, "fr": ["assets/rivais/queda_rival2_guaxinim/01.png?9f056cd0", "assets/rivais/queda_rival2_guaxinim/02.png?1364b64f", "assets/rivais/queda_rival2_guaxinim/03.png?b5b08c22", "assets/rivais/queda_rival2_guaxinim/04.png?9c9504e6", "assets/rivais/queda_rival2_guaxinim/05.png?3a8ad941", "assets/rivais/queda_rival2_guaxinim/06.png?ae8f6039", "assets/rivais/queda_rival2_guaxinim/07.png?237fe26b"]}});Object.keys(QUEDA).forEach(function(k){QUEDA[k].img=QUEDA[k].fr.map(function(x){var i=new Image();i.src=x;return i})});
window.X1DBG={pts:function(a,b){J.eu.tot=a;J.ele.tot=b;desenha()},boom:function(q){explode(q)},
  eu:function(n){J.eu.tot=Math.max(0,J.eu.tot+n);desenha()},ele:function(n){J.ele.tot=Math.max(0,J.ele.tot+n);desenha()},
  pressao:function(n){if(J.eu.tot>=J.ele.tot)J.eu.tot+=n;else J.ele.tot+=n;desenha()},
  quase:function(q){var L=limite();if(q==="ele"){J.eu.tot=J.ele.tot+L-2}else{J.ele.tot=J.eu.tot+L-2}desenha()},
  zera:function(){J.eu.tot=0;J.ele.tot=0;J.eu.sc={};J.ele.sc={};desenha()},
  rodada:function(r){J.rod=Math.max(0,Math.min(RODADAS-1,r));desenha()},
  ultima:function(){J.rod=RODADAS-1;desenha()},
  giro:function(){GAR.lado=GAR.lado==="eu"?"ele":"eu";var t=J.eu.tot;J.eu.tot=J.ele.tot;J.ele.tot=t;desenha()},
  tentativas:function(){J.lances=0;desenha()},
  queda:function(){CENA.boom={x:GAR.cx,y:GAR.cy,t0:performance.now(),feito:1};CENA.morto="ele";setTimeout(function(){if(!J.fim){CENA.boom=null;CENA.morto=null}},3600)},
  plateia:function(){var st=PASS_ST[1];st.prox=0;st.l.forEach(function(p){p.fica=12})},
  info:function(){return {rod:J.rod+1,eu:J.eu.tot,ele:J.ele.tot,lim:limite(),vez:J.vez}}};
function garrafaQuadro(){var r=dif()/Math.max(1,limite());return r<.25?0:r<.5?1:r<.8?2:3}
function garrafaAlvo(now){
  if(CENA.boom)return;
  var perde=J.eu.tot<J.ele.tot?"eu":J.ele.tot<J.eu.tot?"ele":GAR.lado;
  if(!perde)perde="eu";
  if(GAR.ang==null){GAR.ang=GAR.fim=perde==="eu"?Math.PI:0;GAR.lado=perde;return}
  if(perde===GAR.lado)return;
  var d=perde==="eu"?Math.PI:0,dd=((d-GAR.ang)%(2*Math.PI)+2*Math.PI)%(2*Math.PI);
  GAR.ini=GAR.ang;GAR.fim=GAR.ang+dd+2*Math.PI*2;GAR.t0=now;GAR.dur=2600;GAR.lado=perde;somTapa()}
function garrafaGiro(now){   // gira só num sentido: sai embalada e perde velocidade (atrito constante)
  if(GAR.t0==null)return;var u=Math.min(1,(now-GAR.t0)/GAR.dur);
  GAR.ang=GAR.ini+(GAR.fim-GAR.ini)*(1-(1-u)*(1-u));if(u>=1)GAR.t0=null}
function garrafaCena(t,now){
  garrafaAlvo(now);garrafaGiro(now);
  var q=CENA.boom?4:garrafaQuadro();
  var a=GAR.ang==null?0:GAR.ang,th=((90-a*180/Math.PI)%360+360)%360,best=GAR.v3[0],bd=999;
  GAR.v3.forEach(function(o){var d=Math.abs(o.th-th);d=Math.min(d,360-d);if(d<bd){bd=d;best=o}});
  var bi=CENA.boom?best.imgA:best.img;if(!bi.complete||!bi.naturalWidth)return;
  var tre=0;
  if(!CENA.boom&&q>=3)tre=Math.sin(now/30)*.9;
  if(!CENA.boom){var fimK=Math.pow(Math.min(1,J.rod/Math.max(1,RODADAS-1)),2);tre+=Math.sin(now/26)*fimK*1.3*(.4+.6*dif()/Math.max(1,limite()))}   // treme mais perto do fim da partida
  if(CENA.tremeG&&now-CENA.tremeG<350)tre+=Math.sin((now-CENA.tremeG)/25)*1.2;
  g.save();g.imageSmoothingEnabled=false;g.drawImage(bi,Math.round(GAR.cx+tre-best.cx),Math.round(GAR.cy-best.cy),best.w,best.h);g.restore();
  if(!CENA.boom&&q>=2&&best.cap&&best.cap.length){   // vaza pela borda da tampinha, em vários pontos
    var ox=Math.round(GAR.cx+tre-best.cx),oy=Math.round(GAR.cy-best.cy),n=q===3?(Math.random()<.6?1+(Math.random()*3|0):0):(Math.random()<.2?1:0);
    for(var k=0;k<n;k++){var c=best.cap[Math.random()*best.cap.length|0],ux=c[0]-best.ccx,uy=c[1]-best.ccy,l=Math.hypot(ux,uy)||1,sp=6+Math.random()*10;
      GAR.spray.push({x:ox+c[0],y:oy+c[1],vx:ux/l*sp+(Math.random()-.5)*4,vy:uy/l*sp-4-Math.random()*6,v:.25+Math.random()*.3,s:Math.random()<.5?1:2})}}
}
function espumaCena(now,dt){
  if(CENA.boom&&!CENA.boom.feito){CENA.boom.feito=1;var p=posBomba(),alvoY=CENA.morto==="eu"?1:-1;
    for(var i=0;i<90;i++){var ang=(CENA.morto==="eu"?Math.PI/2:-Math.PI/2)+(Math.random()-.5)*1.3,v=40+Math.random()*90;
      GAR.spray.push({x:p.x,y:p.y,vx:Math.cos(ang)*v*.8,vy:Math.sin(ang)*v,v:.6+Math.random()*.8,big:Math.random()<.4})}
    if(!(CENA.morto==="ele"&&QUEDA[CFG.look]))CENA.tampa={x:p.x,y:p.y,vx:(Math.random()-.5)*40,vy:-70,t:0}}
  for(var i=GAR.spray.length-1;i>=0;i--){var f=GAR.spray[i];f.v-=dt;f.x+=f.vx*dt;f.y+=f.vy*dt;f.vy+=50*dt;if(f.v<=0){GAR.spray.splice(i,1);continue}
    var z=f.s||(f.big?3:2);px(f.x,f.y,z,z,f.v>.3?"#fff6e0":"#f0d898")}
  var tp=CENA.tampa;if(tp&&tp.t<1.6){tp.t+=dt;tp.x+=tp.vx*dt;tp.y+=tp.vy*dt;tp.vy+=120*dt;px(tp.x-2,tp.y-1,5,2,"#c98a30");px(tp.x-2,tp.y+1,5,1,"#7a4a10")}
  if(CENA.boom&&CENA.morto){var e=(now-CENA.boom.t0)/1400;if(e<1){g.fillStyle="rgba(255,246,224,"+(1-e)*.35+")";
    g.beginPath();if(CENA.morto==="eu")g.ellipse(97,80,90*(.5+e),30,0,0,7);else g.ellipse(97,24,34*(.6+e*.6),26*(.6+e*.6),0,0,7);g.fill()}}
}
function px(x,y,w,h,c){g.fillStyle=c;g.fillRect(Math.round(x),Math.round(y),w,h)}
function olho(cx,cy,lado,abre,humor,ox,oy){   // lado: -1 = olho da esquerda, 1 = da direita
  var meia=[3,5,6,7,7,7,6,5,3],r,x,w,corta;
  for(r=-4;r<=4;r++){
    if(Math.abs(r)>4*abre)continue;
    w=meia[r+4];
    for(x=-w;x<=w;x++){
      corta=false;
      if(humor==="bravo"&&r<-3+5*((x*-lado+7)/14))corta=true;          // pálpebra inclinada para dentro
      if(humor==="calmo"&&r<-1)corta=true;                              // meio fechado, tranquilo
      if(corta)continue;
      px(cx+x,cy+r,1,1,Math.abs(x)>w-1||Math.abs(r)===4?"#c9781f":"#ffb347");
    }
  }
  if(abre>.5){var pw=humor==="tenso"?1:2;px(cx+ox-(pw>>1),cy-3+oy+(humor==="calmo"?2:0),pw,humor==="calmo"?5:7,"#0a0608");px(cx+ox+1,cy-2+oy+(humor==="calmo"?2:0),1,1,"#fff3d6")}
}
/* ---------- adversários: um personagem desenhado inteiro para cada duelo ----------
   Cena de 195×92: a mesa começa em y=52, a luminária fica no alto do centro (x 84–110, y 0–13).
   rivalPinta(look, est): look 0..4; est = {abre (0..1, piscada), humor ("normal"|"bravo"|"calmo"|"tenso"), ox (para onde olha), morto, t}.
   Os nomes são provisórios (genéricos); o visual também é um ponto de partida para o Ariel redesenhar. */
var RIVAIS=[
  {nome:"Rival 1",pele:"#b5805a",sombra:"#7c5138"},        // fase 4: boné virado, bigode, regata
  {nome:"Chefe 1",pele:"#c99272",sombra:"#8a5e46"},        // fase 5: lenço, brincos de argola, xale
  {nome:"Rival 2",pele:"#a8775a",sombra:"#6e4b38"},        // fase 8: gorro, máscara, camisa listrada
  {nome:"Rival 3",pele:"#c97c5e",sombra:"#8a4f3a"},        // fase 9: careca, nariz vermelho, camisa florida
  {nome:"Chefe final",pele:"#3a3540",sombra:"#24212a"}     // fase 10: o gato dono do bar, de gravata, corrente de ouro e charuto
];
function linhaC(y,w,c){px(97-w/2,y,w,1,c)}                  // uma linha horizontal centrada
function cabeca(p,y0,larg){                                  // cabeça redonda de humano
  var L=larg||[10,14,16,18,18,18,18,18,18,18,18,18,18,18,17,16,15,13,11,8],i;
  for(i=0;i<L.length;i++){linhaC(y0+i,L[i],p.pele);px(97+L[i]/2-2,y0+i,2,1,p.sombra)}   // sombra do lado direito
  px(88,y0+9,1,4,p.sombra);px(105,y0+9,2,4,p.sombra);       // orelhas
  return y0;
}
function ombros(cor,escura,y0){                              // tronco até a mesa
  for(var y=y0;y<64;y++){var w=34+Math.min(22,(y-y0)*2.2);linhaC(y,w,cor);px(97-w/2,y,2,1,escura);px(97+w/2-2,y,2,1,escura)}
}
function olhos(e,y,cor){                                     // olhos de gente: 3×2, pupila acompanha a bomba
  var c=cor||"#f3e6cc",ox=Math.max(-1,Math.min(1,e.ox));
  if(e.morto){px(91,y,1,1,"#555");px(93,y,1,1,"#555");px(92,y+1,1,1,"#555");px(91,y+2,1,1,"#555");px(93,y+2,1,1,"#555");
             px(101,y,1,1,"#555");px(103,y,1,1,"#555");px(102,y+1,1,1,"#555");px(101,y+2,1,1,"#555");px(103,y+2,1,1,"#555");return}
  if(e.abre<.5){px(91,y+1,3,1,"#2a1612");px(101,y+1,3,1,"#2a1612");return}
  var meio=e.humor==="calmo"||e.sono;                        // olhos meio fechados
  px(91,y+(meio?1:0),3,meio?1:2,c);px(101,y+(meio?1:0),3,meio?1:2,c);
  px(92+ox,y+(meio?1:0),1,meio?1:2,"#120808");px(102+ox,y+(meio?1:0),1,meio?1:2,"#120808");
}
function sobrancelhas(e,y,cor){
  var c=cor||"#2a1612";
  if(e.humor==="bravo"){px(90,y,1,1,c);px(91,y+1,3,1,c);px(104,y,1,1,c);px(101,y+1,3,1,c)}
  else if(e.humor==="tenso"){px(91,y-1,3,1,c);px(101,y-1,3,1,c);px(90,y,1,1,c);px(104,y,1,1,c)}
  else px(91,y,3,1,c),px(101,y,3,1,c);
}
function boca(e,y,cor){
  var c=cor||"#4a1c18";
  if(e.morto){px(95,y,5,1,"#555");return}
  if(e.humor==="calmo"){px(94,y,1,1,c);px(95,y+1,5,1,c);px(100,y,1,1,c)}           // sorriso
  else if(e.humor==="bravo"){px(94,y+1,1,1,c);px(95,y,5,1,c);px(100,y+1,1,1,c)}    // cara fechada
  else if(e.humor==="tenso"){px(95,y,5,1,c);px(96,y+1,1,1,c);px(98,y+1,1,1,c)}     // boca tremida
  else px(95,y,5,1,c);
}
function suor(e,x,y){if(e.humor==="tenso"&&!e.morto){var k=Math.floor(e.t*3)%3;px(x,y+k,1,2,"#9fd4ff")}}

function rival0(e){   // boné virado pra frente, bigode, regata branca
  var p=RIVAIS[0];
  ombros(p.pele,p.sombra,39);
  for(var y=41;y<53;y++){var w=18+Math.min(8,(y-41));linhaC(y,w,"#cfc4ae");px(97-w/2,y,1,1,"#9a8f7a")}   // regata
  px(87,39,3,3,"#cfc4ae");px(105,39,3,3,"#cfc4ae");                    // alças
  px(93,35,9,5,p.sombra);                                              // pescoço
  cabeca(p,16);
  for(var i=0;i<6;i++)linhaC(14+i,[12,16,18,20,20,20].at(i),"#a81c22");   // boné
  px(86,20,24,2,"#7a1418");px(84,21,8,1,"#5a0f12");                    // aba
  px(96,15,3,2,"#e3b341");                                             // botão do boné
  olhos(e,25);sobrancelhas(e,23);
  px(93,30,9,2,"#2a1810");px(92,31,2,1,"#2a1810");px(101,31,2,1,"#2a1810");   // bigode
  boca(e,33);suor(e,106,22);
}
function rival1(e){   // cartomante: cabelo comprido, lenço roxo, argolas douradas, xale
  var p=RIVAIS[1],y;
  for(y=18;y<46;y++)linhaC(y,26-Math.max(0,(y-38)),"#1a0f14");         // cabelo atrás
  ombros("#3c1a4a","#24102e",40);
  for(y=44;y<53;y+=2)for(var x=72;x<124;x+=4)px(x,y,1,1,"#e3b341");   // franja do xale
  px(93,35,9,5,p.sombra);
  cabeca(p,16);
  for(var i=0;i<7;i++)linhaC(13+i,[14,18,20,22,22,22,22].at(i),"#6a2a8a");   // lenço
  px(85,18,26,2,"#4a1a62");px(108,19,4,6,"#6a2a8a");px(110,24,3,4,"#4a1a62");   // nó do lenço
  for(i=0;i<5;i++)px(89+i*4,15+(i%2)*2,1,1,"#e3b341");
  px(86,30,2,4,"#e3b341");px(86,33,3,1,"#e3b341");px(107,30,2,4,"#e3b341");px(106,33,3,1,"#e3b341");   // argolas
  olhos(e,25);px(90,24,5,1,"#120808");px(100,24,5,1,"#120808");      // delineado
  if(e.humor==="bravo"){px(90,22,1,1,"#2a1612");px(91,23,3,1,"#2a1612");px(104,22,1,1,"#2a1612");px(101,23,3,1,"#2a1612")}
  boca(e,32,"#a81c22");suor(e,105,21);
}
function rival2(e){   // ladrão: gorro, máscara nos olhos, barba por fazer, camisa listrada
  var p=RIVAIS[2],y;
  ombros("#1e1e26","#121218",39);
  for(y=41;y<53;y+=3){var w=34+Math.min(22,(y-39)*2.2);linhaC(y,w-4,"#d9d2c2")}   // listras
  px(93,35,9,5,p.sombra);
  cabeca(p,16);
  for(var i=0;i<7;i++)linhaC(12+i,[10,14,16,18,20,20,20].at(i),"#1b1b22");   // gorro
  linhaC(18,22,"#2c2c36");linhaC(19,22,"#2c2c36");px(95,11,5,2,"#2c2c36");
  px(86,23,24,5,"#0c0c10");px(84,24,3,2,"#0c0c10");px(109,24,3,2,"#0c0c10");   // máscara
  for(i=0;i<9;i++)px(90+((i*5)%15),31+(i%3)*2,1,1,"#5a4234");        // barba por fazer
  olhos(e,24);
  if(e.humor==="bravo"){px(90,22,4,1,"#0c0c10");px(101,22,4,1,"#0c0c10")}
  boca(e,32);suor(e,106,20);
}
function rival3(e){   // bêbado: careca com tufos, nariz vermelho, olho caído, camisa florida aberta
  var p=RIVAIS[3],y,i;
  ombros("#c8641c","#8a4212",39);
  for(i=0;i<14;i++)px(72+((i*11)%50),41+((i*7)%11),2,2,i%2?"#f2c94c":"#e86a8a");   // flores
  for(y=39;y<53;y++)linhaC(y,Math.max(2,10-(y-39)),p.pele);            // peito na gola aberta
  px(93,35,9,5,p.sombra);
  cabeca(p,17,[12,15,17,18,18,18,18,18,18,18,18,18,18,18,17,16,15,13,11,8]);
  px(87,22,3,6,"#9a958a");px(105,22,3,6,"#9a958a");px(88,20,2,2,"#9a958a");px(105,20,2,2,"#9a958a");   // tufos
  px(91,18,4,1,"#e8a184");                                             // brilho da careca
  px(90,30,4,2,"#d9606a");px(101,30,4,2,"#d9606a");                    // bochecha corada
  e.sono=true;olhos(e,26);e.sono=false;
  if(e.humor!=="bravo")px(91,25,3,1,p.sombra),px(101,25,3,1,p.sombra);else sobrancelhas(e,24,"#6a5a4a");
  px(96,28,3,3,"#d8323a");px(96,28,1,1,"#ff8a8a");                     // nariz vermelho
  boca(e,33);suor(e,107,22);
}
function rival4(e){   // o gato, dono do bar: gravata borboleta, terno, corrente de ouro, charuto
  var p=RIVAIS[4],y,i;
  ombros("#141218","#0a090c",42);
  for(y=44;y<53;y++)linhaC(y,Math.max(2,(y-43)*1.6),"#d9d2c2");        // camisa
  px(92,43,11,4,"#a81c22");px(96,44,3,2,"#e04048");                    // gravata borboleta
  g.fillStyle=p.pele;g.beginPath();g.ellipse(97,32,23,13,0,0,7);g.fill();   // cabeça
  g.beginPath();g.moveTo(76,28);g.lineTo(78,10);g.lineTo(90,22);g.fill();g.beginPath();g.moveTo(118,28);g.lineTo(116,10);g.lineTo(104,22);g.fill();
  px(79,15,3,6,"#6a3a4a");px(113,15,3,6,"#6a3a4a");                    // dentro das orelhas
  g.fillStyle="#57505e";g.beginPath();g.ellipse(97,38,9,5,0,0,7);g.fill();   // focinho
  px(95,35,5,2,"#d98aa0");                                             // nariz
  for(i=0;i<3;i++){px(74,35+i*2,10,1,"#8a8494");px(111,35+i*2,10,1,"#8a8494")}   // bigodes
  for(i=0;i<9;i++)px(86+i*3,48+Math.abs(i-4)*.6,2,1,"#e3b341");px(96,50,3,3,"#e3b341");   // corrente de ouro
  if(!e.morto){px(103,40,9,2,"#8a5a3a");px(112,40,2,2,Math.floor(e.t*4)%2?"#ff7a1e":"#ffd23e");   // charuto aceso
    for(i=0;i<3;i++){var fu=(e.t*6+i*5)%15;px(113+Math.sin(e.t*2+i)*2,38-fu,2,2,"rgba(150,150,160,"+(.35*(1-fu/15))+")")}}
  if(e.morto){px(84,29,6,1,"#555");px(86,27,2,5,"#555");px(104,29,6,1,"#555");px(106,27,2,5,"#555");return}
  if(e.abre>.2){olho(86,29,-1,e.abre*.8,e.humor,e.ox,0);olho(108,29,1,e.abre*.8,e.humor,e.ox,0)}
  else{px(80,29,12,1,"#c9781f");px(102,29,12,1,"#c9781f")}
  if(e.humor==="calmo"){px(93,42,2,1,"#0a0608");px(95,43,5,1,"#0a0608");px(100,42,2,1,"#0a0608")}
  suor(e,118,24);
}
/* arte pronta (folha de 6 expressões feita a partir da arte do ChatGPT): quando existe, entra no lugar do desenho por código.
   Quadros: 0 neutro · 1 olhos fechados · 2 bravo · 3 sorrindo · 4 tenso · 5 chamuscado. sprCarrega() fica em rivais_arte.js */
var SPR={},SPR_Y=1;
function sprCarrega(look,src,w,h){var im=new Image();SPR[look]={img:im,w:w,h:h||w,ok:false};im.onload=function(){SPR[look].ok=true};im.src=src}
function rivalArte(look,e){
  var s=SPR[look];if(!s||!s.ok)return false;
  if(e.morto&&QUEDA[look]&&CENA.boom){var Qd=QUEDA[look],el=performance.now()-CENA.boom.t0,T=Qd.img.length===7?[0,150,330,520,700,950,1300]:[0,150,330,520,700,880,1060,1300],TL=2900,TU=600;
    if(el<TL){var f=0;for(var i=0;i<T.length;i++)if(el>=T[i])f=i;var im=Qd.img[f];
      if(im.complete&&im.naturalWidth){g.save();g.beginPath();g.rect(0,0,195,58);g.clip();g.imageSmoothingEnabled=false;g.drawImage(im,Math.round(99-Qd.w/2),58-Qd.h+3-(f>=Qd.img.length-2?2:0),Qd.w,Qd.h);g.restore()}
      return true}
    var u=Math.min(1,(el-TL)/TU),dy=Math.round((1-u)*s.h);
    g.save();g.beginPath();g.rect(0,0,195,58);g.clip();g.imageSmoothingEnabled=false;g.drawImage(s.img,0,0,s.w,s.h,Math.round(97-s.w/2),SPR_Y+dy,s.w,s.h);g.restore();
    return true}
  var q=e.morto?(QUEDA[look]?0:2):(e.vence&&s.img.naturalWidth>=7*s.w)?6:e.abre<.5?1:e.humor==="bravo"?2:e.humor==="calmo"?3:e.humor==="tenso"?4:0,
      dy=e.morto?0:(Math.sin(e.t*1.8)>.2?1:0);                 // respira: sobe e desce 1 pixel
  var gl=g.createRadialGradient(97,26,4,97,26,38);gl.addColorStop(0,"rgba(255,96,60,.22)");gl.addColorStop(1,"rgba(255,96,60,0)");
  g.fillStyle=gl;g.fillRect(55,0,85,53);                        // brilho da luminária atrás dele: separa a silhueta do fundo escuro
  g.imageSmoothingEnabled=false;
  g.drawImage(s.img,q*s.w,0,s.w,s.h,Math.round(97-s.w/2),SPR_Y+dy,s.w,s.h);
  if(e.humor==="tenso"&&!e.morto){var k=Math.floor(e.t*3)%4;px(112,22+k*2,1,2,"#9fd4ff")}   // gota de suor escorrendo
  return true;
}
function rivalPinta(look,e){
  var arte=rivalArte(look,e);
  if(!arte){g.save();g.translate(0,-6);[rival0,rival1,rival2,rival3,rival4].at(look)(e);g.restore()}
   // chamuscado pela bomba (a arte já vem chamuscada)
  else if(!arte){var gr=g.createLinearGradient(0,10,0,53);gr.addColorStop(0,"rgba(5,5,7,0)");gr.addColorStop(1,"rgba(5,5,7,.45)");g.fillStyle=gr;g.fillRect(64,10,68,47)}   // a luz da luminária cai de cima
}
function rivalNaMesa(look,e){   // o que fica na frente da mesa
  if(look===3){px(122,42,4,15,"#1f5a2a");px(123,38,2,5,"#1f5a2a");px(122,37,4,1,"#c9a24a");px(123,46,2,6,"#e3d9b0")}   // garrafa do bêbado
}

// folhas de expressões dos adversários (PNG embutido; gerado em /home/claude/arte com corta.py)
// sprCarrega(look, png, largura, altura do quadro)
sprCarrega(0,"assets/rivais/expressoes_rival1_vira-lata.png?9a1dc129",56,57);
sprCarrega(4,"assets/rivais/expressoes_chefe_final_black-cat.png?b75fa6e0",56,59);
sprCarrega(2,"assets/rivais/expressoes_rival2_guaxinim.png?7e752556",56,60);
sprCarrega(1,"assets/rivais/expressoes_chefe1_coruja.png?5f9e3dd3",56,62);

/* ---------- cena do bar em peças: o duelo e as fases de meta do Modo Noitada usam o mesmo cenário ---------- */
function neonGato(t){   // letreiro neon de gato na parede da esquerda; falha de vez em quando
  var falha=Math.floor(t*8)%53===0||Math.floor(t*8)%53===2,c=falha?"#3a1018":"#ff4d6a",x=18,y=3;
  if(!falha){g.fillStyle="rgba(255,77,106,.07)";g.fillRect(x-4,y-2,30,22)}
  px(x+1,y+8,1,8,c);px(x+21,y+8,1,8,c);px(x+3,y+17,17,1,c);px(x+2,y+16,1,1,c);px(x+20,y+16,1,1,c);   // cabeça
  px(x+1,y+2,1,6,c);px(x+2,y+3,1,1,c);px(x+3,y+4,1,1,c);px(x+4,y+5,1,1,c);px(x+5,y+6,13,1,c);           // orelha esquerda e testa
  px(x+21,y+2,1,6,c);px(x+20,y+3,1,1,c);px(x+19,y+4,1,1,c);px(x+18,y+5,1,1,c);                         // orelha direita
  px(x+6,y+10,3,2,c);px(x+14,y+10,3,2,c);px(x+11,y+13,1,1,c);px(x+10,y+14,1,1,c);px(x+12,y+14,1,1,c);  // olhos e focinho
  px(x-2,y+12,5,1,c);px(x+19,y+12,5,1,c);                                                               // bigodes
}
function fundoDetalhes(t){   // parede do bar: o centro (x 64–130) fica livre para quem senta
  var x,y,i,k;
  for(y=0;y<58;y+=5){px(0,y,195,1,"#150a0b");for(x=(y/5)%2?6:0;x<195;x+=12)px(x,y,1,5,"#150a0b")}   // tijolos
  // quadro torto na esquerda
  px(48,5,14,12,"#4a3418");px(49,6,12,10,"#1c1012");px(50,8,10,6,"#3a1c22");px(52,10,4,3,"#6a3030");px(56,9,3,2,"#2a3a2a");px(47,16,2,1,"#4a3418");
  // prateleira da esquerda com garrafas
  var cores=["#1f4a2a","#5a1c16","#6a4416","#2a2a48","#4a1c3a"];
  px(32,41,32,2,"#3a1c12");px(32,43,32,1,"#1a0a08");
  for(i=0;i<5;i++){k=i%5;x=34+i*6;y=31+(i%2)*2;px(x,y,4,10-(i%2)*2,cores[k]);px(x+1,y-3,2,3,cores[k]);px(x+1,y-4,2,1,"#c9a24a");px(x+1,y+2,1,4,"rgba(255,220,200,.25)")}
  // quadro-negro com riscos de giz na direita
  px(136,4,36,20,"#4a2a16");px(137,5,34,18,"#18221e");
  for(i=0;i<3;i++){for(k=0;k<4;k++)px(140+i*10+k*2,8,1,5,"#8a958c");px(139+i*10,11,9,1,"#8a958c")}
  for(k=0;k<3;k++)px(140+k*2,16,1,5,"#8a958c");px(160,18,6,1,"#6a756c");
  // relógio
  px(176,2,10,10,"#3a2a18");px(177,3,8,8,"#d9c9a0");px(181,4,1,4,"#1a0a0a");px(181,7,3,1,"#1a0a0a");
  var a=t*.5;px(181+Math.round(Math.cos(a)*3),7+Math.round(Math.sin(a)*3),1,1,"#a81720");   // o ponteiro dos segundos anda
  // prateleira da direita com garrafas
  px(134,41,42,2,"#3a1c12");px(134,43,42,1,"#1a0a08");
  for(i=0;i<6;i++){k=(i+2)%5;x=136+i*7;y=30+(i%3);px(x,y,4,11-(i%3),cores[k]);px(x+1,y-3,2,3,cores[k]);px(x+1,y-4,2,1,"#c9a24a");px(x+1,y+2,1,4,"rgba(255,220,200,.25)")}
}
var FUNDO_ARTE=null;   // arte da parede (fundo_arte.js); sem ela, a parede desenhada por código
function fundoCarrega(src){var im=new Image();im.onload=function(){FUNDO_ARTE=im};im.src=src}
function cenaFundo(t,pisc){
  var i;
  if(FUNDO_ARTE){
    g.imageSmoothingEnabled=false;g.drawImage(FUNDO_ARTE,0,-8,195,Math.round(FUNDO_ARTE.height*195/FUNDO_ARTE.width));   // os quadros-negros ficam inteiros acima do tampo
    for(i=0;i<4;i++){g.fillStyle="rgba(255,70,40,"+(.03*pisc)+")";g.beginPath();g.moveTo(97-14,-4);g.lineTo(97+14,-4);g.lineTo(97+44+i*9,92);g.lineTo(97-44-i*9,92);g.fill()}   // luz de cima no centro
    return;
  }
  g.fillStyle="#0a0607";g.fillRect(0,0,195,92);
  fundoDetalhes(t);neonGato(t);
  // cone de luz
  for(i=0;i<5;i++){g.fillStyle="rgba(255,70,40,"+(.035*pisc)+")";g.beginPath();g.moveTo(97-14,-4);g.lineTo(97+14,-4);g.lineTo(97+48+i*9,92);g.lineTo(97-48-i*9,92);g.fill()}
}
var MESA_ARTE=null;   // arte da mesa (mesa_arte.js); sem ela, a mesa desenhada por código
function mesaCarrega(src){var im=new Image();im.onload=function(){MESA_ARTE=im};im.src=src}
function cenaMesa(pisc){
  var x,y;
  if(MESA_ARTE){
    g.fillStyle="#120806";g.fillRect(0,56,195,36);g.imageSmoothingEnabled=false;g.drawImage(MESA_ARTE,0,-34);   // tampo em y≈57
    if(pisc<1){g.fillStyle="rgba(0,0,0,.16)";g.fillRect(0,56,195,36)}   // a luminária falhando escurece a mesa
    return;
  }
  // mesa em perspectiva
  for(y=52;y<92;y++){
    var k=(y-52)/40,xl=38-52*k,xr=157+52*k;
    for(x=Math.max(0,Math.floor(xl));x<Math.min(195,xr);x+=1){
      var dx=(x-97)/90,dy=(y-64)/34,luz=Math.max(0,1-(dx*dx+dy*dy))*pisc,
          veio=((x-97)*72/(y-18)+400)%26<1.2?0.72:1,c=Math.floor(22+58*luz)*veio;
      g.fillStyle="rgb("+Math.floor(c*1.25)+","+Math.floor(c*.5)+","+Math.floor(c*.38)+")";g.fillRect(x,y,1,1);
    }
  }
  px(38,52,119,1,"#6a2a1c");
}
function fumaca(t){   // fumaça do cigarro no cinzeiro (a ponta acesa fica em x 166, y 56)
  if(!MESA_ARTE)return;
  for(var i=0;i<6;i++){var f=(t*.45+i/6)%1,x=166+Math.sin(t*1.3+i*1.7)*2*f+f*4,y=55-f*22;
    g.fillStyle="rgba(170,160,170,"+(.32*(1-f))+")";g.fillRect(Math.round(x),Math.round(y),f>.5?2:1,f>.5?2:1)}
  if(Math.floor(t*3)%2)px(166,56,1,1,"#ffb347");                     // a brasa respira
}
function cenaLuz(pisc){}   // a luminária saiu da cena: a luz vem de cima, de fora do quadro
// mesa vazia: o topo das fases de meta (canvas de 195×92 do jogo; t em segundos)
var AND=null;   // folha dos figurantes: 6 linhas (0 Rival 1, 1 cartomante, 2 ladrão, 3 garçom, 4 frequentadora, 5 senhor) x 6 quadros, andando para a direita
function andCarrega(src,fw,fh,k){var im=new Image();im.onload=function(){AND={img:im,fw:fw,fh:fh,k:k||1}};im.src=src}   // k = densidade da folha (2 = o dobro de pixels, desenhada no mesmo tamanho)
var PASS_ST=[{l:[],t:0,prox:1.5},{l:[],t:0,prox:1.5}],PASS_PE=62;   // um estado para a mesa vazia (jogo) e outro para o duelo: cada cena tem o seu relógio   // pés escondidos atrás do tampo (y 57)
function andaQuadro(tp,q,x,dir,esc){   // desenha o quadro q da linha tp com o canto esquerdo em x (dir -1 = espelhado; esc = escala, para quem vem chegando perto)
  var fw=AND.fw,fh=AND.fh,d=AND.k,k=esc||1,W=Math.round(fw*k),H=Math.round(fh*k);x=Math.round(x);g.imageSmoothingEnabled=false;
  if(dir<0){g.save();g.translate(x+W,0);g.scale(-1,1);g.drawImage(AND.img,q*fw*d,tp*fh*d,fw*d,fh*d,0,PASS_PE-H,W,H);g.restore()}
  else g.drawImage(AND.img,q*fw*d,tp*fh*d,fw*d,fh*d,x,PASS_PE-H,W,H);
}
// duelo = true: alguns param para assistir (de 2 a 4 s ou de 8 a 15 s), de frente para a mesa, nas laterais (o meio fica atrás do adversário).
// Se a folha tiver 8 colunas, as colunas 6 e 7 são "olhando" (parado de frente) e "reagindo"; senão, usa o 1º quadro da caminhada.
function passantes(t,fora,duelo){   // gente passando no salão, atrás da mesa. fora = linha que não pode aparecer (o rival que está sentado)
  if(!AND)return;
  var st=PASS_ST[duelo?1:0],PASS=st.l,dt=t-st.t;st.t=t;if(!(dt>0)||dt>.1)dt=0;
  st.prox-=dt;
  if(st.prox<=0){
    st.prox=duelo?1.2+Math.random()*3:3+Math.random()*7;
    if(PASS.length<(duelo?4:2)){
      var tipos=[0,1,2,3,4,5].filter(function(x){return x!==fora&&!PASS.some(function(p){return p.tp===x})});
      var dir=Math.random()<.5?1:-1,np={tp:tipos[Math.floor(Math.random()*tipos.length)],dir:dir,x:dir>0?-AND.fw:195,v:8+Math.random()*6,d:Math.random()*20};
      if(duelo&&Math.random()<.9){   // vai parar para assistir num ponto livre de uma das laterais
        var lado=Math.random()<.5?0:1,alvo=lado?120+Math.random()*14:26+Math.random()*12;   // entre o chope (esquerda), o adversário (meio) e a garrafa (direita)
        if(!PASS.some(function(q){return q.para!=null&&Math.abs(q.para-alvo)<16})){np.para=alvo;np.fica=Math.random()<.35?3+Math.random()*3:9+Math.random()*9}
      }
      PASS.push(np);
    }
  }
  var cols=Math.round(AND.img.width/(AND.fw*AND.k));
  st.l=PASS.filter(function(p){
    if(p.tp===fora)return false;
    if(p.para!=null&&p.fica>0&&(p.dir>0?p.x>=p.para:p.x<=p.para)){   // chegou no lugar: fica olhando o duelo
      p.x=p.para;p.fica-=dt;p.olha=(p.olha||0)+dt;
      var vira=p.x+AND.fw/2<97?1:-1,q=cols>=8?(Math.floor(p.olha/1.6)%5===4?7:6):0;
      andaQuadro(p.tp,q,p.x,cols>=8?1:vira);
      if(p.fica<=0)p.para=null;   // segue o caminho
      return true;
    }
    p.x+=p.dir*p.v*dt;p.d+=p.v*dt;
    andaQuadro(p.tp,Math.floor(p.d/3.2)%6,p.x,p.dir);
    return p.dir>0?p.x<196:p.x>-AND.fw-1;
  });
}
// figurantes (arte do ChatGPT): 6 linhas x 8 quadros de 25x37; colunas 0-5 andando para a direita, 6 olhando de frente, 7 reagindo.
// linhas: 0 vira-lata (Rival 1), 1 coruja (Chefe 1), 2 guaxinim (Rival 2), 3 lontra garçom, 4 raposa, 5 jabuti; gerado em /home/claude/arte/anda2.py
andCarrega("assets/cenario/figurantes.png?dd3787a5",25,37,2);
var CAD=null;
function cadeira(){if(CAD){g.imageSmoothingEnabled=false;g.drawImage(CAD,97-CAD.width/2,36)}}   // a cadeira do outro lado do balcão: encosto baixo, na altura dos ombros
var CHG={};   // chegada de cada rival ao duelo: caminhada (linha 0) e quadros da sentada (cfg.senta: sx,sy,w,h,x,y na cena)
function chegaCarrega(look,src,cfg){var im=new Image();im.onload=function(){CHG[look]={img:im,c:cfg}};im.src=src}
// chegada do Rival 1 (vira-lata, arte do ChatGPT): caminhada para a esquerda e sentada; gerado em /home/claude/arte/rival1_cao.py
chegaCarrega(0,"assets/rivais/chegada_rival1_vira-lata.png?e30907b8",{"aw": 56, "ah": 103, "senta": [[0, 103, 50, 105, 72, -20], [69, 103, 51, 105, 72, -20], [138, 103, 69, 106, 62, -20]]});
// chegada de Rival 2 (guaxinim)
chegaCarrega(2,"assets/rivais/chegada_rival2_guaxinim.png?e10f8273",{"aw": 60, "ah": 93, "senta": [[0, 93, 66, 116, 64, -32], [79, 93, 70, 117, 62, -32], [158, 93, 79, 117, 58, -32]]});
// chegada de Chefe 1 (coruja)
chegaCarrega(1,"assets/rivais/chegada_chefe1_coruja.png?f960168b",{"aw": 61, "ah": 95, "senta": [[0, 95, 56, 117, 69, -25], [85, 95, 67, 116, 64, -25], [170, 95, 85, 117, 54, -25]]});
// chegada de Chefe final (gato)
chegaCarrega(4,"assets/rivais/chegada_chefe_final_black-cat.png?c1d059c2",{"aw": 80, "ah": 119, "senta": [[0, 119, 84, 146, 55, -22], [120, 119, 104, 145, 45, -22], [240, 119, 120, 145, 37, -22]]});
function pintaVazia(cvx,t){
  var g0=g,pisc=1;g=cvx.getContext("2d");if(cvx.width>195)g.setTransform(cvx.width/195,0,0,cvx.width/195,0,0);
  g.save();g.translate(97,62);g.scale(1.2,1.2);g.translate(-97,-62);cenaFundo(t,pisc);passantes(t,-1);g.restore();cadeira();
  cenaMesa(pisc);fumaca(t);
  // o copo saiu da mesa
  cenaLuz(pisc);
  g=g0;
}
// mesa em primeiro plano (arte do ChatGPT, 195×130, tampo em y≈91); gerado em /home/claude/arte
mesaCarrega("assets/cenario/mesa.png?636b7461");
// salão do bar ao fundo (arte do ChatGPT, 390x195 = 2x da cena, escurecida); gerado em /home/claude/arte/salao2.py
fundoCarrega("assets/cenario/salao.png?fce9cc22");
function desenhaCena(now){
  var dt=Math.min(.05,(now-(CENA.ult||now))/1000);CENA.ult=now;CENA.t+=dt;
  // mola do braço
  CENA.vel+=(CENA.alvo-CENA.ang)*60*dt;CENA.vel*=Math.pow(.02,dt);CENA.ang+=CENA.vel*dt;
  var x,y,i,t=CENA.t,pisc=1;      // sem luminária: luz constante
  g.save();g.translate(97,62);g.scale(1.2,1.2);g.translate(-97,-62);cenaFundo(t,pisc);g.restore();
  // o adversário da vez, desenhado inteiro (rivalPinta: logo acima de desenhaCena)
  CENA.proxPisca-=dt;if(CENA.proxPisca<=0){CENA.pisca=.16;CENA.proxPisca=2+Math.random()*4}
  if(CENA.pisca>0)CENA.pisca-=dt;
  var dd=J.ele.tot-J.eu.tot,L2=limite(),est={abre:CENA.pisca>0?Math.abs(CENA.pisca-.08)/.08:1,
      humor:J.fim?(J.fim==="ele"?"calmo":"bravo"):(J.vez==="ele"&&dd<-.6*L2)?"tenso":dd<-.4*L2?"bravo":dd>.4*L2?"calmo":"normal",
      ox:Math.round(Math.sin(CENA.ang)*2),morto:CENA.morto==="ele",vence:J.fim==="ele",t:t};
  g.save();g.translate(97,62);g.scale(1.2,1.2);g.translate(-97,-62);passantes(t,CFG.look<3?CFG.look:-1,true);g.restore();   // o adversário sentado não passa no salão (linhas 0, 1 e 2 dos figurantes)
  var C=CHG[CFG.look],ch=CENA.chega,ec=ch&&C?t-ch.t0:9,CH_A=2.6,CH_S=.5,CH_F=CH_A+CH_S;   // chegada: anda CH_A s pelo salão e se funde no busto em CH_S s
  g.imageSmoothingEnabled=false;
  if(ec<0){}   // ainda não entrou (abertura do chefe)
  else if(ec<CH_A){   // vem do fundo do salão até a mesa, crescendo com a perspectiva
    // cresce pouco (de 60% a 100% de uma altura de 66 px) e fica sempre atrás do balcão: os pés somem atrás do tampo, a cabeça não sai da cena
    var u=Math.min(1,ec/CH_A),e=u*u*(3-2*u),kf=74/C.c.ah,k=40/C.c.ah+(kf-40/C.c.ah)*e,W=Math.round(C.c.aw*k),H=Math.round(C.c.ah*k),q=Math.floor(ec*30/3.4)%6,
        x=Math.round(-10-W/2+(84+10)*e),pe=Math.round(52+22*e);   // termina perto do balcão: pés em 74, cabeça no alto da cena   // entra pela esquerda, de frente para onde anda (as folhas olham para a direita)
    g.save();g.beginPath();g.rect(0,0,195,58);g.clip();g.drawImage(C.img,q*C.c.aw,0,C.c.aw,C.c.ah,x,pe-H,W,H);g.restore();
  }else if(ec<CH_F){   // senta: abaixa e chega mais perto do balcão (cresce da escala da caminhada até a do busto), sem transparência
    var v=(ec-CH_A)/CH_S,e2=v*v*(3-2*v),kf2=74/C.c.ah,sc=kf2+(1-kf2)*e2,f=C.c.senta[v<.45?1:2]||C.c.senta[C.c.senta.length-1],
        W2=f[2]*sc,H2=f[3]*sc,x2=Math.round(84+13*e2-W2/2),y2=Math.round((1-e2)*(74-H2)+e2*(f[5]+3));
    g.save();g.beginPath();g.rect(0,0,195,58);g.clip();g.drawImage(C.img,f[0],f[1],f[2],f[3],x2,y2,Math.round(W2),Math.round(H2));g.restore();
  }
  else{cadeira();rivalPinta(CFG.look,est)}
  cenaMesa(pisc);fumaca(t);
  if(ec>=CH_F)rivalNaMesa(CFG.look,est);
  // dados dele do outro lado da mesa (pequenos; os que valem aparecem grandes embaixo da cena)
  g.save();g.translate(0,4);if(false&&CENA.dadosDele)for(i=0;i<5;i++){px(70+i*12,55,7,6,"#d9bb86");px(70+i*12,60,7,1,"#8a6a40");var v=CENA.dadosDele[i];if(v%2)px(73+i*12,57,1,1,"#1a0a0e");if(v>1){px(71+i*12,56,1,1,"#1a0a0e");px(75+i*12,59,1,1,"#1a0a0e")}if(v>3){px(75+i*12,56,1,1,"#1a0a0e");px(71+i*12,59,1,1,"#1a0a0e")}if(v===6){px(71+i*12,57,1,1,"#1a0a0e");px(75+i*12,58,1,1,"#1a0a0e")}}g.restore();
  // copo de couro: fica do lado de quem joga
  // mecanismo: base, haste, braço e bomba. ang = 0 aponta para ele (longe), PI aponta para você (perto)
  var a=CENA.ang,prof=(1-Math.cos(a))/2,tx=97+40*Math.sin(a),ty=60-8*Math.cos(a)+8*prof,rb=4+6*prof,frente=prof>.5;
  garrafaCena(t,now);
  cenaLuz(pisc);
  espumaCena(now,dt);
  if(CENA.morto==="eu"){g.fillStyle="rgba(168,23,32,.35)";g.fillRect(0,0,195,92)}
  poderCena();introCena(dt);
  if(rodando)requestAnimationFrame(desenhaCena);
}
function giraBomba(para){   // tapa na mesa: a garrafa só balança (quem ela aponta é quem está perdendo)
  CENA.tremeG=performance.now();somTapa();
}
function posBomba(){var a=GAR.fim==null?0:GAR.fim;return {x:GAR.cx+Math.sin(a)*GAR.L*.5,y:GAR.cy-Math.cos(a)*GAR.L*.5*GAR.k}}

/* ---------- turno do jogador ---------- */
function espera(ms){return new Promise(function(r){setTimeout(r,ms)})}
function sorteia(){return 1+Math.floor(Math.random()*6)}
function sorteiaEu(){   // carta de dados viciados (uma rodada): 9 em 10 saem do grupo da carta (ouro: sempre)
  var c=J.carta,g=c==="par"?[2,4,6]:c==="alto"?[4,5,6]:c==="ouro"?[5,6]:null;
  if(!g)return sorteia();
  if(Math.random()<(c==="ouro"?1:0.9))return g[Math.floor(Math.random()*g.length)];
  var fora=[1,2,3,4,5,6].filter(function(x){return g.indexOf(x)<0});
  return fora[Math.floor(Math.random()*fora.length)];
}
async function rolar(){
  var f=ficha;
  if(J.vez!=="eu"||ocupado||J.lances>=maxL()||J.fim)return;
  ocupado=true;somRola();J.modo=-1;poderRouba();
  var todos=J.lances===0||J.guard.every(function(g){return !g});   // de boca: os 5 dados rolados juntos
  for(var k=0;k<5;k++){for(var i=0;i<5;i++)if(!J.guard[i])J.dados[i]=sorteiaEu();desenha(true);await espera(90);if(f!==ficha)return}
  if(J.prev&&J.lances===0){J.dados=J.prev.slice();J.prev=null;balao(CFG.look===4?"Eu avisei.":"Eu disse.",null,1.6)}   // a previsão da coruja se cumpre
  if(window.TESTE_PROX){for(i=0;i<5;i++)if(!J.guard[i])J.dados[i]=window.TESTE_PROX[i]||J.dados[i];window.TESTE_PROX=null}   // modo de teste
  J.boca=todos;J.lances++;ocupado=false;desenha();
  falaJogada(J.dados,J.boca);
}
function falaJogada(d,boca){
  var s=boca?" DE BOCA!":"!";
  if(X1.pontos(9,d,boca))aviso("GENERAL"+s);else if(X1.pontos(8,d,boca))aviso("QUADRADA"+s,"p");else if(X1.pontos(7,d,boca))aviso("SEGUIDA"+s,"p");else if(X1.pontos(6,d,boca))aviso("FULL"+s,"p");
}
function valor(q,ci){                          // pontos de uma casa para quem está jogando
  var p=q==="eu"&&CFG.pontosEu?CFG.pontosEu(CATS[ci].id,J.dados,J.boca):X1.pontos(ci,J.dados,J.boca);
  if(q==="ele"&&CFG.forca&&p>0)p=Math.round(p*(1+CFG.forca));
  return p;
}
var LINHAS=[[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7,9],[2,5,8],[0,4,8],[2,4,6]];   // coluna do meio exige o General
function feitaPos(ch,k){return !!ch[CATS[ORDEM[k]].id]}
function linhasDe(sc){return LINHAS.filter(function(l){return l.every(function(k){return feitaPos(sc,k)})})}
function anota(q,ci){
  var p=valor(q,ci),k=ORDEM.indexOf(ci),v=E().velha||0,ch=J[q].ch||(J[q].ch={});J[q].sc[CATS[ci].id]=p;J[q].tot+=p;J.nova=q+CATS[ci].id;somAnota(p>0);
  if(p>0&&(ci>5||J.dados.filter(function(x){return x===ci+1}).length===5))ch[CATS[ci].id]=true;   // valor máximo: 5 dados na face (ou combinação que pontuou)
  J.velha=v&&ch[CATS[ci].id]?v*LINHAS.filter(function(l){return l.indexOf(k)>=0&&l.every(function(j){return feitaPos(ch,j)})}).length:0;   // jogo da velha
  J[q].tot+=J.velha;
  return p;
}
async function anotar(ci){
  var f=ficha;
  if(J.vez!=="eu"||ocupado||J.lances===0||J.fim||J.eu.sc[CATS[ci].id]!=null)return;
  if(ci===J.tranca){aviso("CASA TRANCADA NESTA RODADA","p");somAnota(false);return}
  ocupado=true;
  var p=anota("eu",ci),x=E().extraAoAnotar?E().extraAoAnotar(CATS[ci].id,p,J.dados.slice()):null;
  var tx=(p?"+"+p:"X")+(J.velha?" +"+J.velha+" velha!":"");
  if(x&&x.pts){J.eu.tot+=x.pts;aviso(tx+" +"+x.pts+" "+x.txt,"")}else aviso(tx,p?"":"p");
  J.dados=[0,0,0,0,0];J.guard=[false,false,false,false,false];J.lances=0;J.extra=0;J.carta=null;J.modo=-1;desenha();
  await espera(650);if(f!==ficha)return;
  if(J.primeiro==="ele"){confere();return}   // o adversário já jogou nesta rodada
  J.vez="ele";giraBomba();desenha();
  await espera(900);if(f!==ficha)return;
  vezDele();
}

/* ---------- turno do adversário ---------- */
function guardaIngenuo(d){   // guarda a face mais repetida (ou os 5 e 6 se não tiver par)
  var c={},best=0,bv=0,v;d.forEach(function(x){c[x]=(c[x]||0)+1});
  for(v in c)if(c[v]>bv||(c[v]===bv&&+v>best)){bv=c[v];best=+v}
  return d.map(function(x){return bv>=2?x===best:x>=5});
}
async function vezDele(){
  var f=ficha;
  var alpha=CFG.pensa*0.6*(RODADAS-1-J.rod)/9,rest=2,r,i;
  vendo="ele";J.guard=[false,false,false,false,false];
  for(;;){
    somRola();
    var todos=J.guard.every(function(g){return !g});
    for(var k=0;k<5;k++){for(i=0;i<5;i++)if(!J.guard[i])J.dados[i]=sorteia();CENA.dadosDele=J.dados.slice();desenha(true);await espera(90);if(f!==ficha)return}
    J.boca=todos;desenha();falaJogada(J.dados,J.boca);
    await espera(850);if(f!==ficha)return;
    r=X1.decide(mask(J.ele),J.dados,J.boca,rest,alpha);
    if(r.fica&&CFG.erro&&Math.random()<CFG.erro)r={fica:guardaIngenuo(J.dados)};   // erro de iniciante
    if(!r.fica)break;
    J.guard=r.fica;desenha();somTique();
    await espera(750);if(f!==ficha)return;
    rest--;
  }
  var p=anota("ele",r.casa);aviso((p?"+"+p+" ":"riscou ")+CATS[r.casa].nome+(J.velha?" +"+J.velha+" velha!":""),"p");
  desenha();
  await espera(1100);if(f!==ficha)return;
  J.dados=[0,0,0,0,0];J.guard=[false,false,false,false,false];CENA.dadosDele=null;
  if(J.primeiro==="ele"){J.vez="eu";vendo="eu";giraBomba();J.nova=null;ocupado=false;poderInicioRodada();desenha();return}
  confere();
}


/* ---------- quem começa: dado mais alto ---------- */
async function quemComeca(){
  var f=ficha;
  for(;;){   // espera o adversário sentar (e a abertura do chefe acabar)
    var ch=CENA.chega,C=CHG[CFG.look];
    if(!INTRO&&!(ch&&C&&CENA.t-ch.t0<3.3))break;
    await espera(150);if(f!==ficha)return;if(f!==ficha)return;
  }
  await espera(350);if(f!==ficha)return;if(f!==ficha)return;
  var nm=nomeR(),v1=0,v2=0,tela=$("tela"),cx=$("cx");
  function pinta(a,b,rolA,rolB,msg,bt,gan){
    var fim=gan?'<span class="qm-faixa">'+msg+'</span>':msg||"";
    cx.innerHTML='<h2 class="qm-tit">QUEM<br>COMEÇA?</h2>'+
      '<div class="qm"><div><span>'+nm+'</span>'+(a?htmlDado(a,0,false,rolA,false,gan==="ele"?" ganha":""):'<i class="qm-vazio"></i>')+'</div>'+
      '<div><span>Você</span>'+(b?htmlDado(b,1,false,rolB,false,gan==="eu"?" ganha":""):'<i class="qm-vazio"></i>')+'</div></div>'+
      '<div class="qm-div">★</div><div class="qm-msg">'+fim+'</div>'+(bt?'<button type="button" id="qm-rolar"'+(bt==="esp"?' disabled':'')+'>'+(bt==="esp"?"AGUARDE":"ROLAR")+'</button>':'');
  }
  async function rola(quem){   // anima o dado e devolve o valor
    var v=0;somRola();
    for(var k=0;k<9;k++){v=sorteia();if(quem==="ele")pinta(v,v2,true,false,"","esp");else pinta(v1,v,false,true,"","esp");await espera(70+k*12);if(f!==ficha)return 0}
    somTique();return v;
  }
  tela.classList.add("quem");tela.hidden=false;
  for(;;){
    v1=0;v2=0;pinta(0,0,false,false,nm+" rola primeiro...","esp");
    await espera(700);if(f!==ficha)return;if(f!==ficha)return;
    v1=await rola("ele");if(f!==ficha)return;
    pinta(v1,0,false,false,nm+" tirou "+v1+".","rolar");
    await new Promise(function(ok){$("qm-rolar").onclick=ok});if(f!==ficha)return;
    v2=await rola("eu");if(f!==ficha)return;
    if(v1!==v2)break;
    pinta(v1,v2,false,false,"Empate! De novo.",null);
    await espera(1300);if(f!==ficha)return;if(f!==ficha)return;
  }
  var eu=v2>v1;J.primeiro=eu?"eu":"ele";
  pinta(v1,v2,false,false,eu?"VOCÊ COMEÇA!":nm.toUpperCase()+" COMEÇA!",null,J.primeiro);
  if(eu)somTique();
  await espera(1600);if(f!==ficha)return;if(f!==ficha)return;
  tela.hidden=true;tela.classList.remove("quem");
  if(eu){ocupado=false;poderInicioRodada();desenha()}
  else{J.vez="ele";vendo="ele";giraBomba();desenha();await espera(900);if(f!==ficha)return;if(f!==ficha)return;vezDele()}
}
/* ---------- a conta da bomba ---------- */
function tampaSegura(perde){if(perde!=="eu"||!E().tampa)return false;if(J.tampaAgora)return true;if(J.tampaUsada)return false;J.tampaUsada=J.tampaAgora=true;aviso("A TAMPA SEGUROU!","");return true}
async function confere(){
  var f=ficha;
  J.tampaAgora=false;var d=dif(),L=limite(),perde=J.eu.tot<J.ele.tot?"eu":"ele";
  if(d>L&&!tampaSegura(perde)){                                       // estourou em quem está atrás
    if(perde!==J.vez){giraBomba();await espera(800);if(f!==ficha)return}
    explode(perde);return;
  }
  J.rod++;
  if(J.rod>=RODADAS){
    if(J.eu.tot===J.ele.tot&&!CFG.aoFim){fim("empate",false);return}
    var per=J.eu.tot>J.ele.tot?"ele":"eu";J.ultimo=true;
    await espera(500);if(f!==ficha)return;
    CENA.alvo+=per!==J.vez?Math.PI:2*Math.PI;somTapa();treme("tapa");aviso("ÚLTIMO TAPA!","p");   // a bomba vai para quem ficou atrás
    await espera(1100);if(f!==ficha)return;explode(per);return;
  }
  if(dif()>limite()&&!tampaSegura(perde)){if(perde!==J.vez){giraBomba();await espera(800);if(f!==ficha)return}explode(perde);return;}
  if(J.primeiro==="ele"){J.vez="ele";vendo="ele";giraBomba();J.nova=null;desenha();await espera(900);if(f!==ficha)return;vezDele();return}
  J.vez="eu";vendo="eu";giraBomba();J.nova=null;ocupado=false;poderInicioRodada();desenha();
}
function explode(quem){
  var p=posBomba();CENA.boom={x:p.x,y:p.y,t0:performance.now()};CENA.morto=quem;
  somBoom();treme("treme");if(efeitosOk()){var fl=$("flash");fl.classList.remove("on");void fl.offsetWidth;fl.classList.add("on")}
  var f=ficha;setTimeout(function(){if(f===ficha)fim(quem==="eu"?"ele":"eu",true)},quem==="ele"&&QUEDA[CFG.look]?3800:1500);
}
function fim(vence,bomba){
  J.fim=vence;ocupado=true;vendo="eu";desenha();
  var t=vence==="eu"?(bomba?"ESTOUROU!":"ESCAPOU"):vence==="ele"?(bomba?"ESTOUROU!":"NÃO DEU"):"EMPATE",
      s=J.ultimo?(vence==="eu"?"Último tapa: as rodadas acabaram com você na frente e a garrafa estourou na cara de "+nomeR()+".":"Último tapa: as rodadas acabaram com "+nomeR()+(J.eu.tot===J.ele.tot?" empatado (empate não salva)":" na frente")+" e a garrafa estourou na sua cara."):
      vence==="eu"?(bomba?"A garrafa estourou na cara de "+nomeR()+". Você abriu mais de "+limite()+" pontos de diferença.":"As "+RODADAS+" rodadas acabaram e você estava na frente."):
        vence==="ele"?(bomba?"A garrafa estourou na sua cara. "+nomeR()+" abriu mais de "+limite()+" pontos de diferença.":"As "+RODADAS+" rodadas acabaram e "+nomeR()+" estava na frente."):"As "+RODADAS+" rodadas acabaram empatadas. A garrafa não estourou.";
  $("cx").innerHTML='<h2'+(vence==="eu"?' class="bom"':'')+'>'+t+'</h2><p>'+s+'</p><p class="placar">VOCÊ '+J.eu.tot+' × '+J.ele.tot+' '+nomeR().toUpperCase()+'</p><p>Rodada '+Math.min(J.rod+1,RODADAS)+' de '+RODADAS+'.</p><button type="button" id="de-novo">'+(CFG.aoFim?"CONTINUAR":"DE NOVO")+'</button>';
  $("tela").classList.remove("quem");$("tela").hidden=false;
  $("de-novo").onclick=CFG.aoFim?function(){var cb=CFG.aoFim,res={vence:vence==="eu",bomba:bomba&&!J.ultimo,eu:J.eu.tot,ele:J.ele.tot,rod:Math.min(J.rod+1,RODADAS)};fechar();cb(res)}:novo;
}
function regras(){
  $("cx").innerHTML='<h2 class="bom">'+(CFG.aoFim?"DUELO":"MODO X1")+'</h2><ul><li>Cada um tem a sua cartela. Você joga, dá o tapa e a garrafa aponta pra ele.</li><li>Depois que os dois jogam, a garrafa confere a <b>diferença de pontos</b>. Passou do limite, estoura em quem está atrás.</li><li>O limite começa em <b>'+LIMITES[0]+'</b> e cai a cada rodada, até <b>'+LIMITES[RODADAS-1]+'</b>. A garrafa fica mais agitada.</li><li>São <b>'+RODADAS+' rodadas</b>. No fim vem o <b>último tapa</b>: a garrafa estoura em quem terminou atrás'+(CFG.aoFim?' (empate não salva)':'')+'.</li>'+(CFG.forca>0?'<li>'+nomeR()+' joga com <b>+'+Math.round(CFG.forca*100)+'%</b> nos pontos.</li>':'')+(CFG.pontosEu?'<li>Seus bônus e itens da noitada valem no duelo.</li>':'')+(E().velha?'<li><b>Jogo da velha:</b> três casas em linha com o valor máximo valem +'+E().velha+', para os dois (número: 5 dados iguais; Full, Seguida e Quadrada: pontuou; a coluna do meio também exige o General).</li>':'')+'<li>Jogada especial num lance com os 5 dados rolados juntos é de boca: +5 (General vale 100).</li>'+(poder()?'<li><b>Poder de '+nomeR()+': '+PODERES[CFG.look].nome+'.</b> '+PODERES[CFG.look].desc+'</li>':'')+'</ul><button type="button" id="ok">VOLTAR</button>';
  $("tela").hidden=false;$("ok").onclick=function(){$("tela").hidden=true};
}

window.X1TESTE={vence:function(){if(!J.fim)explode("ele")},perde:function(){if(!J.fim)explode("eu")}};   // modo de teste
/* ---------- itens da noitada ---------- */
function listaItens(){return E().itens?E().itens():[]}
function desenhaItens(){
  var l=listaItens(),rx=E().rolext?E().rolext():null,bn=E().bencaos?E().bencaos():[],h="";
  var n=0;l.slice(0,3).forEach(function(b,i){n++;h+='<button type="button" class="item'+(J.modo===i?' ativo':'')+'" data-it="'+i+'" style="--rar:'+b.cor+'" aria-label="Item: '+b.nome+'">'+b.curto+'</button>'});
  if(rx&&n<3){n++;h+='<button type="button" class="item'+(rx.usado?' usado':'')+'" data-rext="1" aria-label="Rolamento extra da mesa">+1/F</button>'}
  for(;n<3;n++)h+='<span class="item vazio">Vazio</span>';
  var pp=E().perso?E().perso():null;
  h+='<button type="button" class="item hab" data-benc="1" aria-label="Habilidade e bênçãos">'+(pp?pp.curto:"Bênçãos")+'</button>';
  $("itens").innerHTML=h;
}
function painel(tit,linhas,bts,ops){
  var h='<h2 class="bom">'+tit+'</h2>'+linhas.map(function(t){return "<p>"+t+"</p>"}).join("")+'<div class="'+(ops?"ops":"")+'">';
  bts.forEach(function(b,i){h+='<button type="button" data-b="'+i+'">'+b.txt+'</button>'});
  $("cx").innerHTML=h+'</div>';$("tela").hidden=false;
  Array.prototype.forEach.call($("cx").querySelectorAll("[data-b]"),function(el){el.onclick=function(){$("tela").hidden=true;var cb=bts[+el.getAttribute("data-b")].cb;if(cb)cb()}});
}
function podeItem(){return J.vez==="eu"&&!ocupado&&!J.fim}
function usaRext(){
  if(!podeItem())return;
  var rx=E().rolext&&E().rolext();if(!rx)return;
  if(rx.usado){painel("Rolamento extra",["Já usado nesta mesa."],[{txt:"OK"}]);return}
  if(J.lances===0){painel("Rolamento extra",["Role os dados antes de usar o rolamento extra."],[{txt:"OK"}]);return}
  painel("Rolamento extra",["Ganha mais 1 lance na rodada atual (uma vez por mesa)."],[{txt:"USAR",cb:function(){E().usaRext();J.extra++;somTique();desenha()}},{txt:"CANCELAR"}]);
}
function usaItem(i){
  if(!podeItem())return;
  if(J.modo===i){J.modo=-1;desenha();return}
  var b=listaItens()[i];if(!b)return;
  if(b.carta){
    if(J.lances>0){painel(b.nome,[b.desc,"Use no início da rodada, antes de rolar."],[{txt:"OK"}]);return}
    if(J.carta){painel(b.nome,["Já há uma carta valendo nesta rodada."],[{txt:"OK"}]);return}
    painel(b.nome,[b.desc],[{txt:"USAR",cb:function(){J.carta=b.carta;E().gastaItem(i);somTique();desenha()}},{txt:"CANCELAR"}]);
    return;
  }
  if(J.lances===0){painel(b.nome,[b.desc,"Role os dados antes de usar um item."],[{txt:"OK"}]);return}
  painel(b.nome,[b.desc],[{txt:"USAR",cb:function(){
    if(b.id==="i_extra"){E().gastaItem(i);J.extra++;somTique();desenha()}
    else{J.modo=i;desenha()}
  }},{txt:"CANCELAR"}]);
}
function mudaDado(i,val){J.dados[i]=val;J.boca=false;E().gastaItem(J.modo);J.modo=-1;somTique();desenha()}
function escolheDado(i){
  var b=listaItens()[J.modo],v=J.dados[i],ops=[],f,cancela={txt:"X",cb:function(){J.modo=-1;desenha()}};
  if(!b){J.modo=-1;desenha();return}
  if(b.id==="i_vira"){mudaDado(i,7-v);return}
  if(b.id==="i_clone"){
    var vistos={};for(f=0;f<5;f++)if(f!==i&&J.dados[f]!==v)vistos[J.dados[f]]=1;
    Object.keys(vistos).sort().forEach(function(k){ops.push(+k)});
    if(!ops.length){painel("Clone",["Os outros dados já mostram a mesma face deste."],[{txt:"OK",cb:cancela.cb}]);return}
  }else for(f=1;f<=6;f++){if(f===v)continue;if(b.id==="i_aj1"&&Math.abs(f-v)!==1)continue;ops.push(f)}
  painel("Dado "+(i+1)+" vale "+v,[b.id==="i_clone"?"Copiar qual face?":b.id==="i_aj1"?"Somar ou tirar 1: qual face?":"Mudar para qual face?"],
    ops.map(function(o){return {txt:String(o),cb:function(){mudaDado(i,o)}}}).concat([cancela]),true);
}
function verBencaos(){   // lista das bênçãos da noitada que valem neste duelo
  var bn=E().bencaos?E().bencaos():[];
  painel("Bênçãos",bn.map(function(b){return '<b style="color:'+b.cor+'">'+b.nome+'</b>: '+b.desc}).concat(["Todas valem neste duelo."]),[{txt:"OK"}]);
}
$("itens").addEventListener("click",function(e){var b=e.target.closest("[data-it],[data-rext],[data-benc]");if(!b)return;if(b.hasAttribute("data-benc"))verBencaos();else if(b.hasAttribute("data-rext"))usaRext();else usaItem(+b.getAttribute("data-it"))});

/* ---------- eventos ---------- */
$("btn-rolar").addEventListener("click",rolar);
$("dados").addEventListener("click",function(e){var b=e.target.closest("[data-i]");if(!b||J.vez!=="eu"||ocupado)return;var i=+b.getAttribute("data-i");if(J.modo>=0){escolheDado(i);return}if(J.lances>=maxL())return;J.guard[i]=!J.guard[i];somTique();desenhaDados()});
$("cena").addEventListener("click",function(){introPula()});

(function(raiz){   // clique nos botões: afunda no toque e dá um pulinho ao soltar
  var atual=null;
  function bt(e){var b=e.target&&e.target.closest?e.target.closest("button"):null;return b&&!b.disabled&&!b.classList.contains("dado")?b:null}
  raiz.addEventListener("pointerdown",function(e){var b=bt(e);if(!b)return;atual=b;b.classList.remove("bt-solta");b.classList.add("bt-aperta")},true);
  function solta(){if(!atual)return;var b=atual;atual=null;b.classList.remove("bt-aperta");void b.offsetWidth;b.classList.add("bt-solta");setTimeout(function(){b.classList.remove("bt-solta")},220)}
  raiz.addEventListener("pointerup",solta,true);raiz.addEventListener("pointercancel",solta,true);
  window.addEventListener("blur",solta);
})($("cartela").getRootNode());
$("cartela").addEventListener("click",function(e){
  if(e.target.closest("#btn-vercart")){vendo=vendo==="eu"?"ele":"eu";desenhaPlacas();desenhaCartela();return}
  var b=e.target.closest("[data-c]");if(b)anotar(+b.getAttribute("data-c"))});
$("placas").addEventListener("click",function(e){var b=e.target.closest("[data-v]");if(!b||J.vez!=="eu")return;vendo=b.getAttribute("data-v");desenhaPlacas();desenhaCartela()});
$("btn-copo").addEventListener("click",rolar);
$("btn-regras").addEventListener("click",regras);
$("btn-sair").addEventListener("click",function(){var cb=CFG.aoSair;fechar();if(cb)cb()});
// abrir(cfg): cfg = {tag (texto ao lado da placa), rodadas, limites, look, nome, pensa, forca, pontosEu(id,dados,boca), aoFim(res), aoSair()}; sem cfg = duelo avulso padrão
function abrir(cfg){
  cfg=cfg||{};CFG={look:cfg.look||0,nome:cfg.nome||"Rival",pensa:cfg.pensa==null?1:cfg.pensa,forca:cfg.forca||0,erro:cfg.erro||0,podTxt:cfg.podTxt||"",pontosEu:cfg.pontosEu||null,aoFim:cfg.aoFim||null,aoSair:cfg.aoSair||null,ext:cfg.ext||null};
  RODADAS=cfg.rodadas||8;LIMITES=cfg.limites||[60,55,50,45,40,35,30,25];
  $("tag-fase").textContent=cfg.tag||"X1";
  host.hidden=false;X1.prepara();tema();novo();if(!rodando){rodando=true;CENA.ult=0;requestAnimationFrame(desenhaCena)}}
function fechar(){ficha++;rodando=false;host.hidden=true}
return {abrir:abrir,fechar:fechar,pintaVazia:pintaVazia};

/* ---------- versão de PC ---------- */
function desenhaLado(){
  var el=$("lado");if(!el||!J)return;
  var txt="A garrafa confere a diferença depois de cada rodada: passou de "+limite()+", estoura em quem está atrás. No fim, vence quem tiver mais pontos.";
  el.innerHTML='<h3>'+nomeR()+'</h3>'+(CFG.podTxt?'<div class="ld-pod">'+CFG.podTxt.split(" · ").map(function(x){return '<i>'+x+'</i>'}).join("")+'</div>':'<small>Sem poderes.</small>')+
    '<div class="ld-casas">Você <b>'+J.eu.tot+'</b> × <em>'+J.ele.tot+'</em></div><div>'+txt+'</div><small>Atalhos: Espaço joga · 1 a 5 guardam os dados.</small>';
}
document.addEventListener("keydown",function(e){
  if(host.hidden||!J||e.ctrlKey||e.metaKey||e.altKey)return;var t=e.target;if(t&&(t.tagName==="INPUT"||t.tagName==="TEXTAREA"))return;
  var tela=$("tela");if(tela&&!tela.hidden){if(e.key===" "||e.key==="Enter"){var b=tela.querySelector("button:not([disabled])");if(b){e.preventDefault();b.click()}}return}
  if(e.key===" "||e.key==="Enter"){var r=$("btn-rolar");if(r&&!r.disabled){e.preventDefault();r.click()}return}
  var n="12345".indexOf(e.key);if(n>=0){var dd=$("dados").children[n];if(dd){e.preventDefault();dd.click()}}
});
})(audio,fxOk);
