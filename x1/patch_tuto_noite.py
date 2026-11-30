# Tutorial curto da Noitada (só o que muda em relação ao clássico), no mesmo visual do tutorial
p='/home/claude/bozo/Matraqueado.html';s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s;assert s.count(a)==n,(a[:60],s.count(a));s=s.replace(a,b)
js=r'''
/* ---- tutorial da Noitada ---- */
var TN_K="matraq-tuto-noite-v1",tnOn=false,tnCb=null,tnSalvo=null,tnPassa=false;
function tnCarta(b,sel){if(!b)return "";var tipo=b.t==="rel"?"Bênção":b.t==="item"?"Item de uso único":"Pontos";
  return '<div class="res" style="--rc:'+RAR_COR[b.r]+'"><small><b>'+RAR_NOME[b.r].toUpperCase()+'</b> · '+tipo+'</small><strong>'+b.nome+'</strong><span>'+b.desc+'</span></div>'}
function tnMapa(f){return '<div class="tn-mapa">'+mapaNoite(f)+'</div>'}
var TUTO_N=[
  {t:"Modo Noitada",h:function(){return tnMapa(1)+
    '<p>Uma noite inteira na KAT4 House: <b>3 mesas</b> e <b>4 duelos</b>, até o <b>Black Cat</b>.</p>'+
    '<p>As jogadas e a cartela são as mesmas do clássico. Aqui vão só as novidades.</p>'}},
  {t:"Mesas: bata a meta",h:function(){return tnMapa(1)+
    '<div class="tn-metas"><span class="br"><small>Meta</small>90</span><span class="pr"><small>Prata</small>104</span><span class="ou"><small>Ouro</small>117</span></div>'+
    '<p>Nas mesas você joga sozinho e precisa <b>passar da meta</b> nas 10 rodadas.</p>'+
    '<p>Foi mais longe? <b>Prata</b> e <b>ouro</b> dão prêmios melhores.</p>'}},
  {t:"Duelos: olho na garrafa",h:function(){return tnMapa(2)+
    '<div class="tn-garrafa" aria-hidden="true"></div>'+
    '<p>Nos duelos, você e o rival jogam rodada a rodada. A garrafa confere a <b>diferença de pontos</b>.</p>'+
    '<p>Passou do limite, ela <b>estoura em quem está atrás</b>. Cada rival ainda tem um poder próprio.</p>'}},
  {t:"Caça-níquel",h:function(){return '<div class="tn-cartas">'+tnCarta(bonusPor("as3"))+tnCarta(bonusPor("i_extra"))+tnCarta(bonusPor("full25"))+'</div>'+
    '<p>Venceu uma mesa ou um duelo? Gire o caça-níquel e <b>escolha 1 bônus</b>.</p>'+
    '<p><b>Bênçãos</b> valem até o fim da noite. <b>Itens</b> você usa uma vez, na hora certa.</p>'}},
  {t:"Maldições",h:function(){var m=MALD.imposto;return '<div class="tn-cartas"><div class="res" style="--rc:#d94a5a"><small><b>MALDIÇÃO</b></small><strong>'+m.nome+'</strong><span>'+m.desc+'</span></div></div>'+
    '<p>Algumas mesas chegam com uma <b>maldição</b> que atrapalha.</p>'+
    '<p>Vença mesmo assim e o caça-níquel dá <b>uma opção extra</b>.</p>'}},
  {t:"Fichas e personagens",h:function(){return tnMapa(7)+
    '<p>Cada etapa vencida rende <b>fichas</b>. Gaste no <b>Balcão</b> e na <b>Mesa de treino</b> para ficar mais forte.</p>'+
    '<p>Cumprindo metas, você libera <b>novos personagens</b>, cada um com sua habilidade.</p>'}},
  {t:"Boa noitada!",h:function(){return tnMapa(1)+
    '<p>Escolha seu personagem e sente na <b>Mesa 1</b>.</p><p>Para rever, toque em <b>Tutorial da Noitada</b> em Opções.</p>'}}
];
function abrirTutoNoite(cb){tnCb=cb||null;tnOn=true;tnSalvo=TUTO;TUTO=TUTO_N;$("tuto").classList.add("noite");abrirTuto()}
function fimTutoNoite(seguir){$("tuto").hidden=true;$("tuto").classList.remove("noite");TUTO=tnSalvo||TUTO;tnOn=false;try{localStorage.setItem(TN_K,"1")}catch(e){}
  var f=tnCb;tnCb=null;if(f&&seguir)f()}
addEventListener("click",function(e){
  var t=e.target;if(!t.closest)return;
  if(tnOn){if(t.closest("#tuto-pular")){e.stopPropagation();e.preventDefault();fimTutoNoite(true);return}
    if(t.closest("#tuto-prox")&&tutoPasso>=TUTO.length-1){e.stopPropagation();e.preventDefault();fimTutoNoite(true);return}return}
  if(t.closest("#ini-survival")&&!tnPassa){var v=null;try{v=localStorage.getItem(TN_K)}catch(x){}
    if(!v){e.stopPropagation();e.preventDefault();abrirTutoNoite(function(){tnPassa=true;$("ini-survival").click();tnPassa=false})}}
},true);
'''
rep('window.MQ={arte:function(){return PERSO_ARTE},abrirTuto:function(){abrirTuto()}};','window.MQ={arte:function(){return PERSO_ARTE},abrirTuto:function(){abrirTuto()}};'+js)
rep('<button class="opc px cf" id="ini-tuto2" type="button"><span>Tutorial</span><b>▶</b></button>',
    '<button class="opc px cf" id="ini-tuto2" type="button"><span>Tutorial</span><b>▶</b></button>\n    <button class="opc px cf" id="ini-tuton" type="button"><span>Tutorial da Noitada</span><b>▶</b></button>')
rep('window.MQ={arte:function(){return PERSO_ARTE},abrirTuto:function(){abrirTuto()}};','window.MQ={arte:function(){return PERSO_ARTE},abrirTuto:function(){abrirTuto()}};$("ini-tuton").addEventListener("click",function(){abrirTutoNoite(null)});')
css='''
#tuto .tn-mapa{display:flex;justify-content:center;margin:6px 0 4px;padding:8px 4px;background:#2a0c10;border:3px solid #c9952e;border-radius:4px}
#tuto .tn-mapa .mapa{display:flex;align-items:center;gap:3px;flex-wrap:nowrap}
#tuto .tn-mapa .mapa .mp{width:32px;height:32px}
#tuto .tn-mapa .mapa .mp.ag{width:40px;height:40px}
#tuto .tn-metas{display:flex;gap:6px;justify-content:center;margin:6px 0}
#tuto .tn-metas span{flex:1;text-align:center;padding:4px 2px 5px;font-size:24px;line-height:1;color:#fff2d6;background:#3a0c10;border:3px solid #8a5a2e;border-radius:3px}
#tuto .tn-metas span small{display:block;font-size:13px;letter-spacing:1px;margin-bottom:2px}
#tuto .tn-metas .br{border-color:#b07a48}#tuto .tn-metas .br small{color:#e0a878}
#tuto .tn-metas .pr{border-color:#c8d0dc}#tuto .tn-metas .pr small{color:#dfe6ee}
#tuto .tn-metas .ou{border-color:#e3b341}#tuto .tn-metas .ou small{color:#ffd75a}
#tuto .tn-garrafa{height:78px;margin:4px 0;background:var(--mp-duelo1) center/contain no-repeat;image-rendering:pixelated;filter:drop-shadow(0 0 6px rgba(255,200,90,.5))}
#tuto .tn-cartas{display:flex;flex-direction:column;gap:5px;margin:6px 0}
#tuto .tn-cartas .res{padding:5px 10px 6px 12px}
html body #tuto .tn-cartas .res strong{font-size:22px!important;color:#fff6dc!important}
html body #tuto .tn-cartas .res span{font-size:13px!important;color:#d9ccac!important;line-height:1.2}
html body #tuto .tn-cartas .res small{font-size:11px!important;color:#b9ad92!important}
html body #tuto .tn-cartas .res small b{color:var(--rc)!important}
'''
i=s.index('</style>');s=s[:i]+css+s[i:]
open(p,'w',encoding='utf-8').write(s);print('ok tuto noite')
