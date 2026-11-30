#!/usr/bin/env python3
# Duelo CASA A CASA com LINHA MORTAL (23/11/2026, simulação simrun7 V2):
# - cada casa se decide quando os dois anotaram: o maior leva os pontos das duas; empate cada um com o seu; riscar entrega a casa.
# - 3 casas tomadas em linha (de pé, deitada ou diagonal; a coluna do meio pede o General) = NOCAUTE na hora. Sem bomba.
# - acabaram as rodadas sem nocaute: vence quem tem mais pontos; empate fica com a casa (o adversário).
# - adversários: CFG.tat (0 ignora linhas, 1 bloqueia, 2 bloqueia e caça) e poderes de casa:
#     Empate é meu (Rival 2, Chefe 1, Black Cat) · Escudo (Chefe 1: as 3 primeiras casas dela com 20+ não podem ser tomadas)
#     Encanto (Chefe 1: 1x, toma a sua melhor casa ganha) · Fecha a conta (Black Cat: 2x, toma a sua melhor casa ganha)
# - CFG.escudosEu: escudos do jogador (capivara e Balcão): as primeiras casas suas de 20+ não podem ser tomadas.
p = '/home/claude/x1/base.html'
s = open(p, encoding='utf-8').read()
def r1(a, c, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:80]); s = s.replace(a, c)

CSS = '''
.casa.tomada{background:#f2c55c!important}
.casa{position:relative}
.bozo.duo .casa .par{display:flex;gap:10px;align-items:baseline;justify-content:center;min-height:22px}
.bozo.duo .casa .par b{font-family:var(--f-display);font-weight:400;font-size:24px;line-height:.9;min-height:0}
.bozo.duo .v-eu{color:#8e1420}.bozo.duo .v-ele{color:#1d3f8a}
.bozo.duo .v-eu.prev{color:#8e1420;text-decoration:underline dotted 2px}
.bozo.duo .v-eu.x{font-size:13px!important;letter-spacing:1px;text-transform:uppercase;color:#a87a7a}
.bozo.duo .riscado{text-decoration:line-through 3px;opacity:.5}
.bozo.duo .casa.dono-eu{background:#f1cfcf!important}
.bozo.duo .casa.dono-ele{background:#cfdcf3!important}
.bozo.duo .casa .ic.esc2.ele{left:auto;right:2px}
.total.duo{display:flex!important;justify-content:space-between;background:#141b2b!important}
.total.duo .t-eu{color:#ffc2c2}.total.duo .t-ele{color:#bcd0ff}
.total.duo b{font-size:28px}
.casa .ic{position:absolute;right:2px;top:2px;width:20px;height:20px;background:center/contain no-repeat;pointer-events:none}
.casa .ic.esc2{left:2px;right:auto}
.casa.perdida strong,.casa.perdida b{text-decoration:line-through 2px #a81720;opacity:.55}
.casa .vs{display:block;font-family:var(--f-corpo);font-size:11px;line-height:1;color:#7a5a3a;margin-top:1px}
.casa.perigo{box-shadow:inset 0 0 0 3px #e0352b!important;animation:perigo .8s steps(2) infinite}
.casa.fecha{box-shadow:inset 0 0 0 3px #d9a21e!important}
@keyframes perigo{50%{box-shadow:inset 0 0 0 3px #7a0d10}}
.casa .esc{font-style:normal;font-size:10px;color:#1b2740;background:#d49a48;padding:0 3px;margin-left:3px;vertical-align:2px}
.placa.casas b{font-size:24px}
.placa.casas.perigo{border-color:var(--neon)}
.placa.casas.perigo span{color:#ff8a7a}
'''
i = s.index('</style>'); s = s[:i] + CSS + s[i:]

JS = r'''
/* ---------- casa a casa + linha mortal ---------- */
function empEle(){return CFG.look===1||CFG.look===2||CFG.look===4}   // poder "Empate é meu"
function donoC(ci){var id=CATS[ci].id,a=J.eu.sc[id],b=J.ele.sc[id];
  if(J.forca&&J.forca[id])return J.forca[id];
  if(a==null||b==null)return null;
  if(a===b)return empEle()?"ele":"empate";
  if(a>b)return J.escudo[id]==="ele"?"empate":"eu";
  return J.escudo[id]==="eu"?"empate":"ele";
}
function recalcTot(){var a=J.eu.xp||0,b=0,ci,id,d,va,vb;
  for(ci=0;ci<10;ci++){id=CATS[ci].id;d=donoC(ci);va=J.eu.sc[id]||0;vb=J.ele.sc[id]||0;
    if(d==="eu")a+=va+vb;else if(d==="ele")b+=va+vb;else{a+=va;b+=vb}}
  if(CFG.regra==="linha"){a+=10*linhasDono("eu").length;b+=10*linhasDono("ele").length}   // linha de 3 casas tomadas = +10
  J.eu.tot=a;J.ele.tot=b;
}
function linhasDono(q){return LINHAS.filter(function(l){return l.every(function(k){return donoC(ORDEM[k])===q})})}
function ameacas(q){var out=[];if(CFG.regra!=="nocaute"&&CFG.regra!=="linha")return out;LINHAS.forEach(function(l){var cs=l.map(function(k){return ORDEM[k]}),d=cs.map(donoC),meus=d.filter(function(x){return x===q}).length,ab=cs.filter(function(c,i){return d[i]===null});
  if(meus===cs.length-1&&ab.length===1&&out.indexOf(ab[0])<0)out.push(ab[0])});return out}
function nomesCasas(l){return l.map(function(ci){return CATS[ci].nome}).join(", ")}
function koCheck(){   // alguém fechou 3 em linha? nocaute na hora (só na regra "nocaute")
  if(J.fim||J.ko)return true;if(CFG.regra!=="nocaute")return false;
  var a=linhasDono("eu").length,b=linhasDono("ele").length;if(!a&&!b)return false;
  var v=a&&!b?"eu":b&&!a?"ele":(J.eu.tot>J.ele.tot?"eu":"ele");nocaute(v);return true;
}
function nocaute(v){
  J.ko=v;ocupado=true;CENA.morto=v==="eu"?"ele":"eu";J.vez=v;desenha();
  aviso("NOCAUTE!");somBoom();treme("treme");if(typeof efeitosOk!=="function"||efeitosOk()){var fl=$("flash");fl.classList.remove("on");void fl.offsetWidth;fl.classList.add("on")}
  balao(v==="eu"?"Não acredito...":CFG.look===4?"A casa sempre vence.":"Fechei a linha!",null,2);
  setTimeout(function(){if(!J.fim)fim(v,true)},1700);
}
function avisaDisputa(ci,q){   // a casa acabou de ser decidida?
  var d=donoC(ci),id=CATS[ci].id;if(J.eu.sc[id]==null||J.ele.sc[id]==null)return "";
  if(d==="empate")return " · empate";
  if(d===q)return " · TOMOU "+CATS[ci].nome.toUpperCase()+"!";
  return d==="ele"&&q==="eu"&&J.eu.sc[id]===J.ele.sc[id]?" · empate é dele":" · perdeu "+CATS[ci].nome;
}
function anota(q,ci){
  var p=valor(q,ci),id=CATS[ci].id;J[q].sc[id]=p;J.nova=q+id;somAnota(p>0);J.velha=0;
  if(q==="ele"&&CFG.look===1&&p>=20&&(J.nEscEle||0)<3){J.escudo[id]="ele";J.nEscEle=(J.nEscEle||0)+1;balao("Essa casa está protegida pelos astros.",null,2.2)}
  if(q==="eu"&&p>=20&&(J.nEscEu||0)<(CFG.escudosEu||0)){J.escudo[id]="eu";J.nEscEu=(J.nEscEu||0)+1}
  recalcTot();return p;
}
function roubaCasa(frase){   // poderes Encanto / Fecha a conta: toma a melhor casa que o jogador ganhou
  var bc=-1,bv=-1,ci,id;for(ci=0;ci<10;ci++){id=CATS[ci].id;if(donoC(ci)==="eu"&&!J.forca[id]&&J.eu.sc[id]>bv){bv=J.eu.sc[id];bc=ci}}
  if(bc<0)return false;
  J.forca[CATS[bc].id]="ele";recalcTot();balao(frase,null,2.4);aviso("TOMOU SUA "+CATS[bc].nome.toUpperCase()+"!","p");somTapa();treme("tapa");desenha();return true;
}
function poderCasa(){   // depois da jogada do adversário
  if(CFG.look===1&&!J.furtos&&J.rod>=4){if(roubaCasa("Essa casa já era sua? Não é mais."))J.furtos=1}
  if(CFG.look===4&&((J.furtos||0)<1&&J.rod>=3||(J.furtos||0)<2&&J.rod>=6)){if(roubaCasa("Fechou a conta. Essa é da casa."))J.furtos=(J.furtos||0)+1}
}
function escolheCasaIA(c0){   // o adversário escolhe a casa pensando na disputa e nas linhas (CFG.tat)
  if(CFG.erro&&Math.random()<CFG.erro)return c0;
  var tat=CFG.tat||0,best=c0,bv=-1e9,ameEu=ameacas("eu"),ci,id,v,o,sc,ant;
  for(ci=0;ci<10;ci++){id=CATS[ci].id;if(J.ele.sc[id]!=null)continue;
    v=X1.pontos(ci,J.dados,J.boca);o=J.eu.sc[id];
    sc=o==null?v*.9:(v>o||(v===o&&empEle())?v+2*o:v===o?v:-v);
    if(tat>0){ant=J.ele.sc[id];J.ele.sc[id]=v;
      if(linhasDono("ele").length)sc+=1000;if(tat>=2)sc+=10*ameacas("ele").length;if(linhasDono("eu").length)sc-=500;
      delete J.ele.sc[id];if(ant!=null)J.ele.sc[id]=ant;
      if(ameEu.indexOf(ci)>=0)sc+=o==null?Math.min(30,v*1.2):(v>o?60:0)}
    if(ci===c0)sc+=1;if(sc>bv){bv=sc;best=ci}}
  return best;
}
function limite(){var l=LIMITES[Math.min(J.rod,RODADAS-1)];return CFG.regra==="bomba"?Math.round(l*1.8/5)*5:l}   // casa a casa dá saltos maiores
function desenhaPlacas(){
  var joga=!J.fim,ca=0,cb=0,ci,ae=ameacas("ele"),am=ameacas("eu");
  for(ci=0;ci<10;ci++){var d=donoC(ci);if(d==="eu")ca++;else if(d==="ele")cb++}
  $("placas").innerHTML=
    '<button type="button" class="placa px'+(joga&&J.vez==="eu"?' vez':'')+(vendo==="eu"?' vendo':'')+'" data-v="eu" aria-label="Você, '+J.eu.tot+' pontos"><span>Você</span><b>'+J.eu.tot+'</b></button>'+
    (CFG.regra==="bomba"?'<div class="placa px bomba'+(Math.abs(J.eu.tot-J.ele.tot)>limite()*.7?' quente':'')+'"><span>Bomba</span><b>'+Math.abs(J.eu.tot-J.ele.tot)+'/'+limite()+'</b></div>':
    '<div class="placa px casas'+(ae.length?' perigo':'')+'" aria-label="Casas tomadas: você '+ca+', '+nomeR()+' '+cb+'"><span>Casas</span><b>'+ca+' × '+cb+'</b></div>')+
    '<button type="button" class="placa px'+(joga&&J.vez==="ele"?' vez':'')+(vendo==="ele"?' vendo':'')+'" data-v="ele" aria-label="'+nomeR()+', '+J.ele.tot+' pontos"><span>'+nomeR()+'</span><b>'+J.ele.tot+'</b></button>'+
    '<div class="placa rodada px"><span>Rodada</span><b>'+Math.min(J.rod+1,RODADAS)+'/'+RODADAS+'</b></div>';
}
function desenhaCartela(){   // uma cartela só: cada casa mostra o seu valor (vermelho) e o dele (azul); o maior risca o outro
  var pode=J.vez==="eu"&&J.lances>0&&!ocupado&&!J.fim,ae=ameacas("ele"),am=ameacas("eu"),h='<div class="bozo duo">',k,ci,c,a,b,p,cl,d,ve,vr,ie,ir;
  function num(v,quem,risca){return '<b class="v-'+quem+(risca?' riscado':'')+'">'+(v==null?'·':v===0?'X':v)+'</b>'}
  for(k=0;k<10;k++){
    ci=ORDEM[k];c=CATS[ci];a=J.eu.sc[c.id];b=J.ele.sc[c.id];d=donoC(ci);
    cl="casa"+(k<6?" linha":"")+(k<9&&k%3===1?" meio":"")+(k===7?" fundo":"")+(k===9?" general":"");
    cl+=d==="eu"?" dono-eu":d==="ele"?" dono-ele":"";
    ie=J.escudo[c.id]==="eu"?'<i class="ic esc2" style="background-image:var(--ic-escudo)"></i>':J.escudo[c.id]==="ele"?'<i class="ic esc2 ele" style="background-image:var(--ic-escudo)"></i>':'';
    ir=J.forca[c.id]?'<i class="ic" style="background-image:var(--ic-roubo)"></i>':'';
    vr=num(b,"ele",d==="eu");
    if(a==null&&pode&&ci===J.tranca){h+='<div class="'+cl+' trancada"><strong>'+c.nome+'</strong><span class="par"><b class="v-eu">fechada</b>'+vr+'</span></div>';continue}
    if(a==null&&pode){p=valor("eu",ci);
      h+='<button type="button" class="'+cl+' pode'+(ae.indexOf(ci)>=0?' perigo':am.indexOf(ci)>=0?' fecha':'')+'" data-c="'+ci+'" aria-label="'+(p?"Anotar "+p+" em ":"Riscar ")+c.nome+'"><strong>'+c.nome+'</strong><span class="par"><b class="v-eu prev'+(p?'':' x')+'">'+(p||"riscar")+'</b>'+vr+'</span></button>';continue}
    ve=num(a,"eu",d==="ele");
    h+='<div class="'+cl+(a==null&&ae.indexOf(ci)>=0?' perigo':a==null&&am.indexOf(ci)>=0?' fecha':'')+(J.nova==="eu"+c.id||J.nova==="ele"+c.id?' nova':'')+'">'+ie+ir+'<strong>'+c.nome+'</strong><span class="par">'+ve+vr+'</span></div>';
  }
  $("cartela").innerHTML=h+'</div><div class="total duo"><span class="t-eu">Você <b>'+J.eu.tot+'</b></span><span class="t-ele"><b>'+J.ele.tot+'</b> '+nomeR()+'</span></div>';
  $("cartela").className="cartela px";
}
function dicaCasa(){
  if(CFG.regra==="bomba"){var d=J.eu.tot-J.ele.tot,L=limite();return d===0?"Empatados. Abrir mais de <b>"+L+"</b> estoura o outro.":d<0?"<b>"+(-d)+"</b> atrás. Passou de <b>"+L+"</b>, estoura em você.":"<b>"+d+"</b> na frente. Passou de <b>"+L+"</b>, estoura nele."}
  var ae=ameacas("ele"),am=ameacas("eu");
  if(ae.length)return "<b>Perigo!</b> "+nomeR()+" fecha linha em "+nomesCasas(ae)+".";
  if(am.length)return "Você fecha linha em <b>"+nomesCasas(am)+"</b>.";
  return CFG.regra==="nocaute"?"Tome as casas dele. 3 em linha = nocaute.":CFG.regra==="linha"?"Tome as casas dele. 3 em linha = +10.":"Tome as casas dele. Vence quem somar mais.";
}
async function confere(){
  if(CFG.regra==="bomba"){var dif=J.eu.tot-J.ele.tot;
    if(Math.abs(dif)>limite()){var per=dif>0?"ele":"eu";if(per!==J.vez){CENA.alvo+=Math.PI;await espera(800)}explode(per);return}}
  J.rod++;
  if(J.rod>=RODADAS){
    if(CFG.regra==="bomba"){J.ultimo=true;var pe=J.eu.tot>J.ele.tot?"ele":"eu";aviso("ÚLTIMO TAPA!");CENA.alvo+=pe!==J.vez?Math.PI:2*Math.PI;somTapa();await espera(1000);explode(pe);return}
    fim(J.eu.tot>J.ele.tot?"eu":"ele",false);return}   // empate fica com a casa
  if(J.primeiro==="ele"){J.vez="ele";vendo="ele";J.nova=null;desenha();await espera(900);vezDele();return}
  J.vez="eu";vendo="eu";J.nova=null;ocupado=false;poderInicioRodada();desenha();
}
function fim(vence,ko){
  J.fim=vence;ocupado=true;vendo="eu";desenha();
  var emp=J.eu.tot===J.ele.tot,bom=CFG.regra==="bomba",t=bom&&ko?"BUM!":vence==="eu"?(ko?"NOCAUTE!":"VENCEU"):(ko?"NOCAUTE":"NÃO DEU"),
      s=bom&&ko?(J.ultimo?"Último tapa: "+(vence==="eu"?"você terminou na frente e a bomba detonou do lado de "+nomeR()+".":nomeR()+(emp?" empatou (empate fica com a casa)":" terminou na frente")+" e a bomba detonou na sua mão."):
        vence==="eu"?"A bomba estourou do lado de "+nomeR()+".":"A bomba estourou na sua mão."):ko?(vence==="eu"?"Você tomou 3 casas em linha.":nomeR()+" tomou 3 casas suas em linha."):
        vence==="eu"?"As rodadas acabaram com você na frente.":emp?"Empate: fica com a casa.":"As rodadas acabaram com "+nomeR()+" na frente.";
  $("cx").innerHTML='<h2'+(vence==="eu"?' class="bom"':'')+'>'+t+'</h2><p>'+s+'</p><p class="placar">VOCÊ '+J.eu.tot+' × '+J.ele.tot+' '+nomeR().toUpperCase()+'</p><button type="button" id="de-novo">'+(CFG.aoFim?"CONTINUAR":"DE NOVO")+'</button>';
  $("tela").classList.remove("quem");$("tela").hidden=false;
  $("de-novo").onclick=CFG.aoFim?function(){var cb=CFG.aoFim,res={vence:vence==="eu",bomba:!!ko&&vence==="eu"&&!J.ultimo,ko:!!ko,eu:J.eu.tot,ele:J.ele.tot,rod:Math.min(J.rod+1,RODADAS)};fechar();cb(res)}:novo;
}
function regras(){
  $("cx").innerHTML='<h2 class="bom">CASA A CASA</h2><ul><li>Cada casa é uma disputa: quem anotar mais leva os pontos das duas. Empate, cada um com o seu. Riscar entrega a casa.</li>'+
    (CFG.regra==="bomba"?'<li>A <b>bomba</b> confere a diferença de pontos depois de cada rodada: passou do limite, estoura em quem está atrás. No fim, o último tapa detona em quem terminou atrás.</li>':
     CFG.regra==="nocaute"?'<li><b>3 casas tomadas em linha</b> (de pé, deitada ou diagonal) = <b>nocaute</b>. A coluna do meio precisa do General.</li><li>Sem nocaute, vence quem tiver mais pontos no fim.</li>':
     CFG.regra==="linha"?'<li><b>3 casas tomadas em linha</b> valem <b>+10</b>. Vence quem tiver mais pontos no fim.</li>':'<li>Vence quem tiver mais pontos no fim.</li>')+'<li>Empate fica com a casa.</li>'+
    '<li>Uma cartela só: o seu valor em <b style="color:#ff8a8a">vermelho</b>, o dele em <b style="color:#9bb6ff">azul</b>. O maior risca o outro e a casa fica com a cor de quem ganhou. Escudo = protegida, pata = roubada, riscado = casa perdida, borda vermelha = perigo de linha dele, borda dourada = você fecha linha.</li></ul><button type="button" id="ok">OK</button>';
  $("tela").hidden=false;$("ok").onclick=function(){$("tela").hidden=true};
}
window.X1TESTE={vence:function(){if(!J.fim){if(CFG.regra==="bomba")explode("ele");else nocaute("eu")}},perde:function(){if(!J.fim){if(CFG.regra==="bomba")explode("eu");else nocaute("ele")}}};   // modo de teste
'''
i = s.rindex('})();\n</script>'); s = s[:i] + JS + s[i:]

# a conta da bomba sai (o confere novo está no bloco de cima)
a=s.index('/* ---------- a conta da bomba ---------- */\nasync function confere(){');b=s.index('\n}\n',a)+3
s=s[:a]+s[b:]
# estado novo
r1('''fim:null,nova:null,extra:0,carta:null,modo:-1};''', '''fim:null,nova:null,extra:0,carta:null,modo:-1,forca:{},escudo:{},ko:null};''')
# bomba e mecanismo fora da cena
r1('  if(!frente){braco();bomba()}\n', '  if(!frente&&CFG.regra==="bomba"){braco();bomba()}\n')
r1('function giraBomba(para){', 'function giraBomba(para){if(CFG.regra!=="bomba")return;')
r1('''  g.fillStyle="#1c1c22";g.beginPath();g.ellipse(97,70,11,3.5,0,0,7);g.fill();g.fillStyle="#32323c";g.beginPath();g.ellipse(97,69,9,2.5,0,0,7);g.fill();
  px(96,58,3,11,"#55555f");px(95,56,5,3,"#9a9aa6");
  if(frente){braco();bomba()}''', '''  if(CFG.regra==="bomba"){g.fillStyle="#1c1c22";g.beginPath();g.ellipse(97,70,11,3.5,0,0,7);g.fill();g.fillStyle="#32323c";g.beginPath();g.ellipse(97,69,9,2.5,0,0,7);g.fill();
  px(96,58,3,11,"#55555f");px(95,56,5,3,"#9a9aa6");
  if(frente){braco();bomba()}}''')
# humor do adversário pela diferença (sem limite)
r1('var dd=J.ele.tot-J.eu.tot,L2=limite(),', 'var dd=J.ele.tot-J.eu.tot,L2=CFG.regra==="bomba"?limite():40,')
# dica
r1('''  if(!meu)t="Vez de "+nomeR()+". A bomba está do outro lado.";''', '''  if(!meu)t="Vez de "+nomeR()+".";''')
r1('''  else if(J.lances===0)t=J.eu.tot<J.ele.tot?''', '''  else if(J.lances===0)t=dicaCasa();
  else if(false)t=J.eu.tot<J.ele.tot?''')
# jogador anota: extras, disputa e nocaute
r1('''  var tx=(p?"+"+p:"X")+(J.velha?" +"+J.velha+" velha!":"");
  if(x&&x.pts){J.eu.tot+=x.pts;aviso(tx+" +"+x.pts+" "+x.txt,"")}else aviso(tx,p?"":"p");''',
   '''  var tx=(p?"+"+p:"X")+avisaDisputa(ci,"eu");
  if(x&&x.pts){J.eu.xp=(J.eu.xp||0)+x.pts;recalcTot();aviso(tx+" +"+x.pts+" "+x.txt,"")}else aviso(tx,p?"":"p");''')
r1('''  J.dados=[0,0,0,0,0];J.guard=[false,false,false,false,false];J.lances=0;J.extra=0;J.carta=null;J.modo=-1;desenha();
  await espera(650);''', '''  J.dados=[0,0,0,0,0];J.guard=[false,false,false,false,false];J.lances=0;J.extra=0;J.carta=null;J.modo=-1;desenha();
  if(koCheck())return;
  await espera(650);''')
# adversário: escolhe a casa pela disputa, anota, poderes de casa, nocaute
r1('''  var p=anota("ele",r.casa);aviso((p?"+"+p+" ":"riscou ")+CATS[r.casa].nome+(J.velha?" +"+J.velha+" velha!":""),"p");
  desenha();''', '''  r.casa=escolheCasaIA(r.casa);
  var p=anota("ele",r.casa);aviso((p?"+"+p+" ":"riscou ")+CATS[r.casa].nome+avisaDisputa(r.casa,"ele"),"p");
  desenha();
  if(koCheck())return;
  await espera(700);poderCasa();
  if(koCheck())return;''')
open(p, 'w', encoding='utf-8').write(s); print('ok')
