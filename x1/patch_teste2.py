# modo teste: muito mais opções (duelo, mesa, maldição, run, perfil, visual)
P='/home/claude/bozo/Matraqueado.html'
s=open(P,encoding='utf-8').read()
JS=r'''
/* ---------- modo teste: opções extras ---------- */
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
'''
a='/* salvar e retomar a run (localStorage) */';assert s.count(a)==1;i=s.index(a);s=s[:i]+JS+s[i:]
open(P,'w',encoding='utf-8').write(s);print('ok')
