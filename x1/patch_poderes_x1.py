#!/usr/bin/env python3
# Poderes especiais dos adversários no duelo.
# - Coruja (look 1, Chefe 1) "Previsão": em algumas rodadas ela prevê uma mão ruim (ex.: 1 1 2 3 6) e o 1º lance do jogador cai exatamente nela.
# - Guaxinim (look 2, Rival 2) "Mão leve": em algumas rodadas ele fica de olho; no 1º lance com dados guardados, rouba o melhor dado guardado e ele volta a rolar.
# Os poderes aparecem num balão na cena e nas regras do duelo.
p = '/home/claude/x1/base.html'
s = open(p, encoding='utf-8').read()
def r1(a, c):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, c)
POD = r'''
/* ---------- poderes dos adversários ---------- */
var PODERES={
  1:{nome:"Previsão",desc:"Em algumas rodadas a coruja prevê uma mão ruim, e o seu primeiro lance da rodada cai exatamente nela. Use os outros lances para escapar."},
  2:{nome:"Mão leve",desc:"Em algumas rodadas o guaxinim fica de olho: no primeiro lance com dados guardados, ele rouba o melhor dado guardado e ele volta a rolar."},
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
  var melhor=-1;for(var i=0;i<5;i++)if(J.guard[i]&&(melhor<0||J.dados[i]>J.dados[melhor]))melhor=i;
  if(melhor<0)return;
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
'''
r1('/* ---------- estado ---------- */', POD + '/* ---------- estado ---------- */')
# previsão: o 1º lance cai na mão prevista; mão leve: rouba antes de rolar
r1('  ocupado=true;somRola();J.modo=-1;\n  var todos=J.lances===0||J.guard.every(function(g){return !g});',
   '  ocupado=true;somRola();J.modo=-1;poderRouba();\n  var todos=J.lances===0||J.guard.every(function(g){return !g});')
r1('  if(window.TESTE_PROX){', '  if(J.prev&&J.lances===0){J.dados=J.prev.slice();J.prev=null;balao(CFG.look===4?"Eu avisei.":"Eu disse.",null,1.6)}   // a previsão da coruja se cumpre\n  if(window.TESTE_PROX){')
r1('  J.vez="eu";vendo="eu";giraBomba();J.nova=null;ocupado=false;desenha();\n}', '  J.vez="eu";vendo="eu";giraBomba();J.nova=null;ocupado=false;poderInicioRodada();desenha();\n}')
r1('CENA.dadosDele=null;CENA.chega=CHG[CFG.look]?{t0:CENA.t}:null;', 'CENA.dadosDele=null;CENA.balao=null;CENA.chega=CHG[CFG.look]?{t0:CENA.t}:null;')
# casa trancada pelo Black Cat: não dá para anotar nela nesta rodada
r1("  if(J.vez!==\"eu\"||ocupado||J.lances===0||J.fim||J.eu.sc[CATS[ci].id]!=null)return;\n  ocupado=true;", "  if(J.vez!==\"eu\"||ocupado||J.lances===0||J.fim||J.eu.sc[CATS[ci].id]!=null)return;\n  if(ci===J.tranca){aviso(\"CASA TRANCADA NESTA RODADA\",\"p\");somAnota(false);return}\n  ocupado=true;")
r1("    else if(pode){p=valor(\"eu\",ci);", "    else if(pode&&ci===J.tranca)h+='<div class=\"'+cl+' trancada\"><strong>'+c.nome+'</strong><b>fechada</b></div>';\n    else if(pode){p=valor(\"eu\",ci);")
s = s.replace('</style>', '.casa.trancada{background:repeating-linear-gradient(45deg,#3a0d12 0 6px,#5a1418 6px 12px)!important;color:#ffb0a0!important}.casa.trancada b{color:#ff6b6b!important;font-size:11px}\n</style>', 1)
r1('  introCena(dt);\n  requestAnimationFrame(desenhaCena);', '  poderCena();introCena(dt);\n  requestAnimationFrame(desenhaCena);')
r1("</ul><button type=\"button\" id=\"ok\">VOLTAR</button>'", "'+(poder()?'<li><b>Poder de '+nomeR()+': '+PODERES[CFG.look].nome+'.</b> '+PODERES[CFG.look].desc+'</li>':'')+'</ul><button type=\"button\" id=\"ok\">VOLTAR</button>'")
open(p, 'w', encoding='utf-8').write(s); print('ok')
