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
