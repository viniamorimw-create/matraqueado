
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
