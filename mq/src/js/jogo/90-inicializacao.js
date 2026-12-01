
/*[anim]*/ var LENTO=parseFloat((location.search.match(/[?&]lento=([\d.]+)/)||[])[1])||1;
/*[anim]*/ Object.keys(PATAS_ARTE).forEach(function(k){PATAS_IMG[k]=PATAS_ARTE[k].map(function(a){var im=new Image();im.src=a.src;return im})});
/*[arte]*/ try{document.documentElement.style.setProperty("--dados","url("+DADOS_ARTE.faces+")")}catch(e){}
/*[arte]*/ window.DADOS_ARTE=DADOS_ARTE;   // o duelo usa as faces na previsão da coruja
/*[som]*/ try{mudo=localStorage.getItem("general5-mudo")==="1"}catch(e){}/*[efeitos]*/ try{var fxs=localStorage.getItem("general5-fx");fxNv=fxs==="0"?0:fxs==="L"?1:fxs==="I"?3:2;fxOff=fxNv===0}catch(e){}
/*[mesa]*/ window.addEventListener("resize",function(){if(R&&S&&!$("tabela").hidden)desenhaTabela()});
/*[mesa]*/ document.addEventListener("click",function(e){var pl=$("placar");if(pl.classList.contains("on")&&!e.target.closest("#placar")&&S&&!S.fim)pl.classList.remove("on")},true);


/*[teste]*/ /* ---------- modo de teste (?teste no endereço) ---------- */
var TESTE=/[?&#]teste/.test(location.search+location.hash);
/*[teste]*/ if(TESTE){
  document.body.insertAdjacentHTML("beforeend",'<button type="button" id="tst-bt">TESTE</button><div id="tst" hidden></div>');
  $("tst-bt").onclick=testeAbre;
  $("tst").addEventListener("click",function(e){
    var b=e.target.closest("button");if(!b)return;
    if(b.id==="tst-x"){$("tst").hidden=true;return}
    if(b.dataset.fase){testeFase(+b.dataset.fase);return}
    if(b.dataset.dd||b.id==="tst-dok"){
      var v=(b.dataset.dd||$("tst-d").value).replace(/[^1-6]/g,"").slice(0,5);if(v.length<5)return;
      window.TESTE_PROX=v.split("").map(Number);$("tst").hidden=true;return;
    }
    var ac=b.dataset.ac;
    if(ac==="vence"||ac==="perde"){if(window.X1TESTE){X1TESTE[ac]();$("tst").hidden=true}return}
    if(!R)return;
    if(ac==="pts"){S.extraPts=(S.extraPts||0)+50;desenha();salvaRun();$("tst").hidden=true;return}
    if(ac==="slot"){$("tst").hidden=true;$("painel").hidden=true;abrirSlot(false);return}
    if(ac==="limpa"){R.relics=[];R.itens=[];recalcMods();desenha();salvaRun();testeAbre();return}
    if(b.dataset.bn){var bn=bonusPor(b.dataset.bn);if(bn.t==="pts"){S.extraPts=(S.extraPts||0)+bn.v}else aplicaBonus(bn);desenha();salvaRun();testeAbre()}
  });
}

/*[save]*/ /* ---------- modo teste: opções extras ---------- */
if(typeof TESTE!=="undefined"&&TESTE){
  var _tAbre=testeAbre;
  testeAbre=function(){_tAbre();
    var sec=function(t,itens,nota){return '<h3>'+t+'</h3><div class="gr">'+itens.map(function(x){return '<button type="button" data-t2="'+x[0]+'">'+x[1]+'</button>'}).join("")+'</div>'+(nota?'<small>'+nota+'</small>':'')};
    var h=sec("Duelo (use durante um duelo)",[["d_quaseele","Rival quase estourando"],["d_quaseeu","Eu quase estourando"],["d_press10","+10 pressão"],["d_press30","+30 pressão"],
      ["d_eu20","Eu +20"],["d_ele20","Rival +20"],["d_eu-20","Eu −20"],["d_ele-20","Rival −20"],["d_zera","Zerar placar"],["d_inv","Inverter placar (gira)"],
      ["d_rod1","Rodada 1"],["d_rod5","Rodada 5"],["d_ult","Última rodada"],["d_tent","Repor tentativas"],["d_queda","Ver queda do rival"],["d_plat","Plateia toda assistindo"],
      ["d_estele","Estourar no rival"],["d_esteu","Estourar em mim"]],"Ganhar/perder agora também estão em Ações.");
    h+=sec("Mesa",[["m_reset","Resetar mesa"],["m_p10","+10 pontos"],["m_p100","+100 pontos"],["m_m50","−50 pontos"],["m_meta","Bater a meta agora"],["m_ouro","Ir para o ouro"],
      ["m_rod9","Ir para a rodada 10"],["m_fim","Encerrar a mesa"],["m_tent","Repor tentativas"],["m_quina","Preencher quase tudo"]]);
    h+=sec("Maldição",[["x_nenhuma","Sem maldição"]].concat(Object.keys(MALD).map(function(k){return ["x_"+k,MALD[k].nome]})),"Aplica na mesa atual.");
    h+=sec("Run e personagem",[["r_nova","Nova noitada"],["r_vencer","Vencer a noitada"],["r_perder","Perder a noitada"],["r_noite500","Pontos da noite +500"],["r_rec0","Zerar recorde"],["r_rec9","Recorde 9.999"],
      ["r_itens","Encher itens"],["r_semitens","Limpar itens"],["r_capi","Virar capivara"],["r_tama","Virar tamanduá"],["r_arara","Virar arara"],["r_lobo","Virar lobo"],["r_onca","Virar onça"]]);
    h+=sec("Perfil e Balcão",[["s_f100","+100 fichas"],["s_f0","Zerar fichas"],["s_lib","Liberar todos personagens"],["s_trava","Travar lobo e onça"],["s_max","Balcão no máximo"],["s_zera","Balcão do zero"],["s_balcao","Abrir Balcão"]]);
    h+=sec("Visual e som",[["v_faixa","Faixa de teste"],["v_diabo","Efeito 666"],["v_mus","Ligar/desligar música"],["v_amb","Ligar/desligar ambiente"],["v_lento","Recarregar em câmera lenta"],["v_tudo","Apagar todo o save"]]);
    document.getElementById("tst").insertAdjacentHTML("beforeend",h);
  };
  document.getElementById("tst-bt").onclick=testeAbre;
  var _x1=function(){return window.X1DBG};
  document.addEventListener("click",function(e){
    var b=e.target.closest&&e.target.closest("[data-t2]");if(!b)return;
    var a=b.getAttribute("data-t2"),X=_x1(),fecha=true,msg="";
    try{
    if(a.indexOf("d_")===0){if(!X||!document.getElementById("x1")||document.getElementById("x1").hidden){msg="Abra um duelo primeiro.";fecha=false}else{
      ({d_quaseele:function(){X.quase("ele")},d_quaseeu:function(){X.quase("eu")},d_press10:function(){X.pressao(10)},d_press30:function(){X.pressao(30)},
        d_eu20:function(){X.eu(20)},d_ele20:function(){X.ele(20)},"d_eu-20":function(){X.eu(-20)},"d_ele-20":function(){X.ele(-20)},d_zera:X.zera,d_inv:X.giro,
        d_rod1:function(){X.rodada(0)},d_rod5:function(){X.rodada(4)},d_ult:X.ultima,d_tent:X.tentativas,d_queda:X.queda,d_plat:X.plateia,
        d_estele:function(){X.boom("ele")},d_esteu:function(){X.boom("eu")}})[a]()}}
    else if(a.indexOf("m_")===0){if(!R||!S||R.duelo){msg="Abra uma mesa primeiro.";fecha=false}else{
      if(a==="m_reset"){testeFase(R.fase);return}
      if(a==="m_p10")S.extraPts=(S.extraPts||0)+10;
      if(a==="m_p100")S.extraPts=(S.extraPts||0)+100;
      if(a==="m_m50")S.extraPts=(S.extraPts||0)-50;
      if(a==="m_meta")S.extraPts=(S.extraPts||0)+Math.max(0,R.alvo-pontosFase());
      if(a==="m_ouro")S.extraPts=(S.extraPts||0)+Math.max(0,Math.ceil(R.alvo*1.6)-pontosFase());
      if(a==="m_tent"){S.jogadas=0;}
      if(a==="m_rod9"||a==="m_quina"){var livres=ORDEM.filter(function(id){return S.scores[0][id]==null&&id!==R.maldCasa});var deixa=a==="m_rod9"?1:2;
        while(livres.length>deixa){var id=livres.shift(),c=CATS.filter(function(x){return x.id===id})[0],d=[0,0,0,0,0].map(function(){return 1+Math.floor(Math.random()*6)});S.scores[0][id]=pontos(c,d,false);S.rod=(S.rod||0)+1}}
      if(a==="m_fim"){fimDeFase();document.getElementById("tst").hidden=true;return}
      desenha();salvaRun()}}
    else if(a.indexOf("x_")===0){if(!R||R.duelo){msg="Abra uma mesa primeiro.";fecha=false}else{var k=a.slice(2);R.mald=k==="nenhuma"?null:k;R.maldCasa=k==="casa"?trancaveis()[0]:null;recalcMods&&recalcMods();desenha();salvaRun()}}
    else if(a.indexOf("r_")===0){
      if(a==="r_nova"){novaRunCom(R&&R.perso||"capivara");document.getElementById("tst").hidden=true;return}
      if(!R){msg="Comece uma noitada primeiro.";fecha=false}
      else if(a==="r_vencer")encerraRun(true,0);
      else if(a==="r_perder"){R.segunda=1;encerraRun(false,0)}
      else if(a==="r_noite500"){R.hist.push({f:R.fase,pts:500,alvo:500});desenha()}
      else if(a==="r_itens"){var its=BONUS.filter(function(x){return x.t==="item"});R.itens=its.slice(0,3).map(function(x){return x.id});desenha();salvaRun()}
      else if(a==="r_semitens"){R.itens=[];desenha();salvaRun()}
      else {var pid={r_capi:"capivara",r_tama:"tamandua",r_arara:"arara",r_lobo:"lobo",r_onca:"onca"}[a];if(pid){R.perso=pid;recalcMods&&recalcMods();desenha();salvaRun()}}
      if(a==="r_rec0"||a==="r_rec9"){localStorage.setItem(RECORDE_K,a==="r_rec0"?"0":"9999");msg="Recorde alterado.";fecha=false}}
    else if(a.indexOf("s_")===0){var d=lerSave();
      if(a==="s_f100")d.fichas=(d.fichas||0)+100;if(a==="s_f0")d.fichas=0;
      if(a==="s_max"){d.nv=d.nv||{};Object.keys(UPG).forEach(function(k){d.nv[k]=(UPG[k].max||UPG[k].preco&&UPG[k].preco.length)||5})}
      if(a==="s_zera")d.nv={};
      gravaSave(d);
      if(a==="s_lib")localStorage.setItem("matraq-perso-v1",JSON.stringify({capivara:1,tamandua:1,arara:1,lobo:1,onca:1}));
      if(a==="s_trava")localStorage.setItem("matraq-perso-v1",JSON.stringify({capivara:1,tamandua:1,arara:1}));
      if(a==="s_balcao"){document.getElementById("tst").hidden=true;abreBalcao();return}
      try{pintaPerfilInicio()}catch(_){}msg="Feito.";fecha=false}
    else if(a.indexOf("v_")===0){
      if(a==="v_faixa")faixa("TESTE","faixa de teste","o");
      if(a==="v_diabo")diabo();
      if(a==="v_mus"){var bm=document.getElementById("ini-mus");bm&&bm.click()}
      if(a==="v_amb"){var ba=document.getElementById("ini-amb");ba&&ba.click()}
      if(a==="v_lento"){location.href=location.pathname+"?teste&lento=3";return}
      if(a==="v_tudo"){if(confirm("Apagar todo o save?")){Object.keys(localStorage).filter(function(k){return /^(matraq|general5)/.test(k)}).forEach(function(k){localStorage.removeItem(k)});location.reload()}return}}
    }catch(err){msg="Erro: "+err.message;fecha=false}
    if(msg){b.textContent=msg;setTimeout(function(){testeAbre()},1200)}
    if(fecha)document.getElementById("tst").hidden=true;
  },true);
}
/*[save]*/ // caça-níquel em bronze, prata e ouro (gabinete e placa da alavanca recoloridos de maq_gabinete/maq_alavanca); gerado em /home/claude/arte
maqMetais("assets/caca_niquel/metais_0.png?75847cfa","assets/caca_niquel/metais_1.png?3568c8e4","assets/caca_niquel/metais_2.png?241b47a8","assets/caca_niquel/metais_3.png?fe33927c","assets/caca_niquel/metais_4.png?7ce027ef","assets/caca_niquel/metais_5.png?7e5ca7d7");
/*[save]*/ maqCarrega("assets/caca_niquel/maquina.png?5d911ef3","assets/caca_niquel/carrega_1.png?c87a5c29","assets/caca_niquel/carrega_2.png?cd78a070");/*[save]*/ window.addEventListener("resize",setaSlot);
/*[save]*/ window.MQ={arte:function(){return PERSO_ARTE},abrirTuto:function(){abrirTuto()}};
/*[tutoN]*/ addEventListener("click",function(e){
  var t=e.target;if(!t.closest)return;
  if(tnOn){if(t.closest("#tuto-pular")){e.stopPropagation();e.preventDefault();fimTutoNoite(true);return}
    if(t.closest("#tuto-prox")&&tutoPasso>=TUTO.length-1){e.stopPropagation();e.preventDefault();fimTutoNoite(true);return}return}
  if(t.closest("#ini-survival")&&!tnPassa){var v=null;try{v=localStorage.getItem(TN_K)}catch(x){}
    if(!v){e.stopPropagation();e.preventDefault();abrirTutoNoite(function(){tnPassa=true;$("ini-survival").click();tnPassa=false})}}
},true);
/*[hud]*/ (function(){var d0=desenha;desenha=function(){var r=d0.apply(this,arguments);try{pintaLadoPC()}catch(e){}return r}})();
/*[hud]*/ window.addEventListener("resize",function(){try{pintaLadoPC()}catch(e){}});
/*[hud]*/ var HUDN={els:[],mostra:0,alvo:0,anim:0,run:undefined};
/*[hud]*/ setInterval(function(){try{hudNoite()}catch(e){}},250);

/*[hud]*/ document.addEventListener("keydown",function(e){
  if(e.ctrlKey||e.metaKey||e.altKey)return;var t=e.target;if(t&&(t.tagName==="INPUT"||t.tagName==="TEXTAREA"))return;
  var x1=document.getElementById("x1");if(x1&&!x1.hidden)return;   // o duelo tem os atalhos dele
  var pn=$("painel");if(pn&&!pn.hidden){if(e.key===" "||e.key==="Enter"){var b=pn.querySelector("button[data-k='0']");if(b){e.preventDefault();b.click()}}return}
  if(!$("inicio").hidden||!$("perso").hidden||!$("balcao").hidden)return;
  if(e.key===" "||e.key==="Enter"){var r=$("btn-rolar");if(r&&!r.disabled){e.preventDefault();r.click()}return}
  var n="12345".indexOf(e.key);if(n>=0){var dd=$("dados").children[n];if(dd){e.preventDefault();dd.click()}}
});
/*[musica]*/ try{MUS.on=localStorage.getItem("matraq-musica")!=="0"}catch(e){}
/*[musica]*/ // o navegador só deixa tocar som depois de um toque
document.addEventListener("pointerdown",function(){if(MUS.on&&!mudo)musicaToca()},true);
/*[musica]*/ document.addEventListener("keydown",function(){if(MUS.on&&!mudo)musicaToca()},true);
/*[musica]*/ document.addEventListener("visibilitychange",function(){if(document.hidden)musicaPara();else if(MUS.on&&!mudo)musicaToca()});
/*[musica]*/ (function(){var a0=alternaSom;alternaSom=function(){a0.apply(this,arguments);if(mudo)musicaPara();else musicaToca();pintaMusica()}})();
/*[musica]*/ pintaMusica();
/*[musica]*/ window.MUST={MUS:MUS,musMonta:musMonta,musCompasso:musCompasso,TEMAS:TEMAS};   // para gravar amostras nos testes
/*[musica]*/ try{AMB.on=localStorage.getItem("matraq-ambiente")!=="0"}catch(e){}
/*[musica]*/ document.addEventListener("pointerdown",function(){if(AMB.on&&!mudo)ambToca()},true);
/*[musica]*/ document.addEventListener("keydown",function(){if(AMB.on&&!mudo)ambToca()},true);
/*[musica]*/ document.addEventListener("visibilitychange",function(){if(document.hidden)ambPara();else if(AMB.on&&!mudo)ambToca()});
/*[musica]*/ (function(){var a0=alternaSom;alternaSom=function(){a0.apply(this,arguments);if(mudo)ambPara();else ambToca();pintaAmb()}})();
/*[musica]*/ pintaAmb();
/*[musica]*/ // ganchos para os testes automáticos
window.MQT={get R(){return R},get S(){return S},fimDeFase:function(){fimDeFase()},encerra:function(v,p){encerraRun(v,p)},nova:function(p){novaRunCom(p)},noite:function(){return pontosNoite()},recorde:function(){return recorde()}};
/*[musica]*/ window.addEventListener("resize",function(){if(!$("perso").hidden)psDesenha()});
/*[menu]*/ document.addEventListener("keydown",function(e){
  if(e.key!=="Escape")return;
  if(!$("tuto").hidden){fecharTuto();return}
  if(!$("regras").hidden)$("regras").hidden=true;
  else if(podeFechar)fecharInicio();
});

/*[tuto]*/ /* tutorial (clássico) — passos novos */
(function(){
  function feltro(ds,g,pode){return '<div class="tm-feltro">'+tutoMesa(ds,g,pode)+'</div>'}
  var ORD=[["Ás"],["Full"],["Quadra"],["Duque"],["Seguida"],["Quina"],["Terno"],["Quadrada"],["Sena"],["General"]];
  function cart(v,alvo,risc){return '<div class="tm-cart" aria-hidden="true">'+ORD.map(function(n,i){var k=n[0],x=v[k]||"";
    return '<span class="'+(i===9?"gen ":"")+(k===alvo?"alvo ":"")+(k===risc?"risc":"")+'">'+k+'<b>'+x+'</b></span>'}).join("")+'</div>'}
  tutoDemoPinta=function(){
    var D=tutoDemo,resta=3-D.lance,msg;
    if(D.lance===1&&!D.g.some(Boolean))msg="Toque nos três 6 para manter e jogue o resto.";
    else msg=tutoJogada(D.d)+(resta?"":" Fim das tentativas: hora de anotar.");
    $("tuto-demo").innerHTML=feltro(D.d,D.g,resta>0)+
      '<div class="tm-acao"><button type="button" class="tm-rolar" id="tuto-rola">'+(resta?"JOGAR":"DE NOVO")+'</button>'+
      '<div class="tm-tent"><small>Tentativas</small><b>'+resta+'</b></div></div>'+
      '<p class="tuto-msg" aria-live="polite">'+msg+'</p>';
  };
  TUTO=[
    {t:"Bem-vindo ao Matraqueado",h:function(){return feltro([5,5,5,2,2])+
      '<p>O Matraqueado tem 5 dados, uma cartela com 10 casas e 10 rodadas.</p>'+
      '<p>A cada rodada você monta uma jogada e anota numa casa. No fim, ganha quem somou mais.</p>'}},
    {t:"Jogue até 3 vezes",h:function(){return '<p>Toque em <b>JOGAR</b>. Depois toque nos dados que quer manter: aparece <b>FICA</b> e eles não rolam mais.</p><p><b>Experimente:</b></p><div id="tuto-demo"></div>'},
     depois:function(){tutoDemoNovo();tutoDemoPinta()}},
    {t:"Anote na cartela",h:function(){return feltro([6,6,6,2,4])+cart({Sena:"18"},"Sena")+
      '<p>No fim da rodada, toque numa casa livre. De <b>Ás a Sena</b>, soma os dados daquele número: três 6 na Sena valem <b>18</b>.</p>'}},
    {t:"Jogadas especiais",h:function(){
      var L=[[[3,3,3,5,5],"Full","3 iguais + 2 iguais","15"],[[2,3,4,5,6],"Seguida","1 a 5 ou 2 a 6","20"],[[4,4,4,4,1],"Quadrada","4 iguais","25"],[[1,1,1,1,1],"General","5 iguais","50"]];
      return '<div class="tm-lista">'+L.map(function(x){return '<div class="tm-linha">'+tutoMini(x[0])+'<strong>'+x[1]+'<small>'+x[2]+'</small></strong><em>'+x[3]+'</em></div>'}).join("")+'</div>'+
      '<p>Essas valem pontos fixos, não importa a soma.</p>'}},
    {t:"De boca vale mais",h:function(){return feltro([2,3,4,5,6])+
      '<p>Se a jogada especial sair com os <b>5 dados jogados juntos</b> (sem nenhum FICA), ganha <b>+5</b>.</p>'+
      '<p>E o <b>General de boca</b> vale <b>100</b>!</p>'}},
    {t:"Uma casa por rodada",h:function(){return cart({"Ás":"3",Duque:"6",Sena:"18",Full:"15",Quadrada:"25",Quina:"0"},null,"Quina")+
      '<p>Cada casa só pode ser usada <b>uma vez</b>. Se nada servir, <b>risque</b> uma casa: ela fica com zero.</p>'+
      '<p>Dica: riscar o General costuma doer menos que gastar a Sena com pouco.</p>'}},
    {t:"Pronto!",h:function(){return feltro([6,6,6,6,6])+
      '<p>Agora é com você. Vamos para a mesa no <b>Modo Clássico</b>.</p>'+
      '<p>Para rever, toque em <b>Tutorial</b> na tela inicial.</p>'}}
  ];
  // no último passo, JOGAR já abre o modo clássico
  $("tuto-corpo").addEventListener("click",function(e){if(e.target.closest("#tuto-reset")){e.stopPropagation();tutoDemoNovo();tutoDemoPinta()}},true);
  $("tuto-prox").addEventListener("click",function(){if(tutoPasso>=TUTO.length-1)setTimeout(function(){var c=$("ini-comecar");if(c&&$("tuto").hidden)c.click()},60)},true);
})();
