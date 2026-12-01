
var nIni=1,podeFechar=false;
var MIN_NOITADA=85,faixaMenu=null;   // faixaMenu: aviso guardado para quando voltar ao menu
function classicoOk(){try{if(localStorage.getItem("matraq-classico-ok")==="85")return true}catch(e){}return lerRecorde()>=MIN_NOITADA}
function pintaSemFim(){var n=$("ini-survival");if(n)n.classList.toggle("trava",!classicoOk());
  var b=$("ini-semfim");if(!b)return;var ok=semFimLiberado();b.classList.toggle("livre",ok);b.innerHTML=ok?"NOITADA SEM FIM<small>a verdadeira KAT4 House</small>":"<small class=\"bt-trava\">Vença a Noitada para desbloquear</small>"}
function pintaInicio(){pintaSemFim();
  $("ini-n").textContent=nIni;$("ini-linha2").hidden=nIni<2;$("ini-rot1").textContent=nIni<2?"Nome":"Nome 1";$("ini-nome1").placeholder=nIni<2?"Você":"Jogador 1";$("ini-menos").disabled=nIni<=1;$("ini-mais").disabled=nIni>=2;
  $("ini-som-v").textContent=mudo?"desligado":"ligado";
  $("ini-fx-v").textContent=FX_NOMES[fxNv];
}
function pintaPerfilInicio(){var d=lerSave(),l1=document.getElementById("nt-l1"),l2=document.getElementById("nt-l2");if(!l1)return;l1.textContent=classicoOk()?"Encare a noite na KAT4 House":"Faça "+MIN_NOITADA+" pontos no Clássico para desbloquear";l2.textContent="";return;
  if(!d.st.noitadas){l1.textContent="2 mesas e 3 duelos";l2.textContent="até o Black Cat";return}
  var rc=recorde();l1.textContent=(d.nome||"Jogador")+" • "+d.fichas+" Fichas";
  l2.textContent=""}
function abrirInicio(cont,soMenu){if(typeof sfFechaCards==="function")sfFechaCards();pintaPerfilInicio();pintaTop5();if(!soMenu){document.body.classList.remove("sf");pintaPano("")}   // soMenu: só Som, Efeitos, Regras e Voltar ao jogo (botão Menu); sem ele, a tela inicial completa (botão Sair)
  nIni=1;$("inicio").classList.toggle("so-menu",!!soMenu);$("inicio").classList.remove("cfg");$("ini-voltar").textContent=soMenu?"VOLTAR AO JOGO":"VOLTAR";
  var nm=(S&&S.nomes&&S.nomes.length)?S.nomes:lerNomes();
  $("ini-nome1").value=nm[0]||"";$("ini-nome2").value=nm[1]||"";podeFechar=!!cont;pintaInicio();pintaCont();
  $("inicio").hidden=false;$(soMenu?"ini-voltar":"ini-comecar").focus();
  if(faixaMenu&&!soMenu){var fm=faixaMenu;faixaMenu=null;setTimeout(function(){faixa(fm[0],fm[1],fm[2],fm[3])},500)}
}
function fecharInicio(){$("inicio").hidden=true;$("regras").hidden=true}
function alternaSom(){mudo=!mudo;try{localStorage.setItem("general5-mudo",mudo?"1":"0")}catch(e){}pintaInicio();if(!mudo)somFica(true)}
function lerNomes(){try{return JSON.parse(localStorage.getItem("general5-nomes"))||[]}catch(e){return []}}
$("ini-comecar").addEventListener("click",function(){
  var nomes=[$("ini-nome1").value.trim().slice(0,12)];if(nIni>1)nomes.push($("ini-nome2").value.trim().slice(0,12));
  try{localStorage.setItem("general5-nomes",JSON.stringify(nomes))}catch(e){}
  cancelaCena();R=null;recalcMods();modoItem=-1;S=novoEstado(nIni,nomes);vendo=0;fecharInicio();desenha();window.scrollTo(0,0);somFica(true)});
$("ini-menos").addEventListener("click",function(){if(nIni>1)nIni--;pintaInicio()});
$("ini-mais").addEventListener("click",function(){if(nIni<2)nIni++;pintaInicio()});
$("ini-som").addEventListener("click",function(){alternaSom()});
$("ini-fx").addEventListener("click",function(){
  fxNv=(fxNv+1)%4;fxOff=fxNv===0;try{localStorage.setItem("general5-fx",["0","L","1","I"][fxNv])}catch(e){}
  pintaInicio();if(S)desenha();
  if(!fxOff){var o=centro(this);particulas(o.x,o.y,30,OURO);tremer(1)}
});
$("ini-regras").addEventListener("click",function(){$("regras").hidden=false;$("regras").scrollTop=0;$("regras-voltar").focus({preventScroll:true})});
$("regras-voltar").addEventListener("click",function(){$("regras").hidden=true;$("ini-regras").focus()});

$("btn-rolar").addEventListener("click",rolar);
$("btn-copo").addEventListener("click",function(){
  if(rolando)return;
  var b=this;somCopo();b.classList.remove("balanco");void b.offsetWidth;b.classList.add("balanco");
  setTimeout(function(){b.classList.remove("balanco")},520);
});
$("placas").addEventListener("click",function(e){if(e.target.closest("#btn-mald")&&R&&!rolando){painelMald();return}var b=e.target.closest("[data-j]");if(b&&!rolando){vendo=+b.getAttribute("data-j");desenha()}});
$("btn-novo").addEventListener("click",function(){abrirInicio(true,true)});
$("btn-sair").addEventListener("click",function(){abrirInicio(true,false)});
$("ini-voltar").addEventListener("click",function(){
  var ini=$("inicio");
  if(ini.classList.contains("cfg")){ini.classList.remove("cfg");$("ini-cfg").focus()}   // veio da tela inicial: volta para ela
  else fecharInicio();                                                                  // veio do botão Menu: volta ao jogo
});
$("ini-cfg").addEventListener("click",function(){$("inicio").classList.add("cfg");$("ini-voltar").textContent="VOLTAR";somFica(true);$("ini-voltar").focus()});
$("dados").addEventListener("click",function(e){var b=e.target.closest("[data-i]");if(!b)return;if(modoLing&&R&&!rolando){linguaDado(+b.getAttribute("data-i"));return}if(modoItem>=0&&R&&!rolando){escolheDado(+b.getAttribute("data-i"));return}guardar(+b.getAttribute("data-i"))});
$("tabela").addEventListener("click",function(e){var b=e.target.closest("[data-cat]");if(b)anotar(b.getAttribute("data-cat"))});
$("ini-semfim").addEventListener("click",function(){
  if(semFimLiberado())abrePainel("Noitada sem fim",["A verdadeira KAT4 House nunca fecha.","Cada noite é diferente. Até onde você aguenta?"],[{txt:"JOGAR",cb:function(){iniciaNoitada(true)}},{txt:"VOLTAR",cls:"opc"}]);
  else abrePainel("Noitada sem fim",["Vença a <b>Noitada</b> com o <b>Purim</b> para liberar a Noitada sem fim e os outros personagens."],[{txt:"OK"}]);
});
// Noitada só abre depois de uma partida no Clássico (vem antes do aviso do tutorial da Noitada)
addEventListener("click",function(e){var t=e.target.closest&&e.target.closest("#ini-survival");if(!t||classicoOk())return;
  e.stopImmediatePropagation();e.preventDefault();abrePainel("Noitada",["Faça <b>"+MIN_NOITADA+" pontos</b> numa partida do <b>Modo Clássico</b> para liberar a Noitada.","Seu recorde: <b>"+lerRecorde()+"</b>"],[{txt:"JOGAR CLÁSSICO",cb:function(){$("ini-comecar").click()}},{txt:"VOLTAR",cls:"opc"}])},true);
/* menu principal cabe inteiro na tela (sem rolar): encolhe a coluna quando a tela é baixa. Opções continua rolando. */
function encaixaMenu(){
  var i=$("inicio");if(!i)return;var c=i.querySelector(".col");if(!c)return;
  c.style.zoom="";i.classList.remove("encaixa");
  if(i.hidden||i.classList.contains("cfg"))return;
  var H=i.clientHeight,h=Math.max(c.offsetHeight,c.scrollHeight,i.scrollHeight);
  if(h>H+1)c.style.zoom=(H/h).toFixed(3);
  i.classList.add("encaixa");
}
(function(){var t=0,f=function(){cancelAnimationFrame(t);t=requestAnimationFrame(encaixaMenu)};
  addEventListener("resize",f);
  var mo=new MutationObserver(f);mo.observe($("inicio"),{attributes:true,attributeFilter:["hidden","class"]});
  var ct=$("ini-cont");if(ct)mo.observe(ct,{attributes:true,attributeFilter:["hidden"]});
  f();})();
pintaTop5();
