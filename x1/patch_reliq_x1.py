#!/usr/bin/env python3
# Duelo com todos os bônus da noitada: quarto lance, dados coloridos, cartas de dados viciados, itens, rolamento extra
# e pontos extras ao anotar (combo de cores, consolação, gorjeta). O jogo passa tudo em cfg.ext; sem ext o duelo fica como antes.
# Roda depois de patch_cena.py, sobre base.html.
p = '/home/claude/x1/base.html'
s = open(p, encoding='utf-8').read()

def r1(a, c, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90])
    s = s.replace(a, c)

# ---------- CSS ----------
r1('.dado.vazio{', '''.dado.m-gem{background:#c6f0d6;border-color:#14502c;box-shadow:inset -5px -5px 0 #7cc79a}
.dado.m-verm{background:#f6b9b0;border-color:#5e0f0c;box-shadow:inset -4px -4px 0 #d77a6e,inset 2px 2px 0 #ffe1dc,0 4px 0 #1a0508}
.dado.m-azul{background:#b9d8f6;border-color:#12305a;box-shadow:inset -4px -4px 0 #7aa9d8,inset 2px 2px 0 #e3f1ff,0 4px 0 #1a0508}
.dado.carta-par{background:#e2d4f7;border-color:#3b1f6b;box-shadow:inset -5px -5px 0 #a98ad8}
.dado.carta-alto{background:#cfe3f8;border-color:#1f3f6b;box-shadow:inset -5px -5px 0 #8ab4d8}
.dado.carta-ouro{background:#f7e3a1;border-color:#6b4a0f;box-shadow:inset -5px -5px 0 #d8b24a}
.dado.guardado.m-gem,.dado.guardado.m-verm,.dado.guardado.m-azul,.dado.guardado.carta-par,.dado.guardado.carta-alto,.dado.guardado.carta-ouro{box-shadow:0 0 0 3px var(--neon),0 0 12px rgba(255,37,45,.6)}
.dado.dup::after,.dado.vale6::after{position:absolute;right:1px;top:-1px;font-family:var(--f-display);font-size:16px;line-height:1;background:#fff6dc;padding:0 3px}
.dado.dup::after{content:"×2";color:#14502c}
.dado.vale6::after{content:"ou 6";color:#5e0f0c}
.dado.alvo{outline:3px dashed var(--ouro);outline-offset:2px}
.itens{display:flex;gap:6px;justify-content:center;margin-top:4px}
.itens:empty{display:none}
.item{min-width:48px;min-height:28px;padding:0 6px;background:var(--marinho);color:var(--creme);border:3px solid var(--ouro);font-family:var(--f-display);font-size:18px;line-height:1}
.item.ativo{background:var(--ouro);color:var(--preto)}
.item.usado{opacity:.4;border-style:dashed}
.item.benc{background:#2a1418;font-size:16px;padding:0 8px}
.cx .ops{display:flex;flex-wrap:wrap;gap:6px}
.cx .ops button{flex:1 0 54px;width:auto}
.dado.vazio{''')

# media no fim do CSS (depois das regras base)
r1('@media (max-height:650px){#cena{', '''@media (max-height:800px){
  .app{gap:4px}.mesa{gap:4px}
  #cena{height:min(calc(min(100vw,430px)*.472),18vh)}
  .itens{margin-top:2px}.item{min-height:24px;font-size:16px;border-width:2px}
  .dica{min-height:26px;padding:2px 8px}
  .casa{min-height:36px;padding-bottom:4px}.casa.general{min-height:32px}.casa strong{font-size:17px}.casa b{font-size:21px;min-height:17px}
}
@media (max-height:650px){#cena{''')

# ---------- HTML: barra de itens embaixo das etiquetas ----------
r1('<div class="etiquetas" id="etiquetas" aria-hidden="true"></div>\n',
   '<div class="etiquetas" id="etiquetas" aria-hidden="true"></div>\n    <div class="itens px" id="itens"></div>\n')

# ---------- estado ----------
r1('var CFG={look:0,nome:"Rival",pensa:1,forca:0,pontosEu:null,aoFim:null,aoSair:null};',
   'var CFG={look:0,nome:"Rival",pensa:1,forca:0,pontosEu:null,aoFim:null,aoSair:null,ext:null};\n'
   'function E(){return CFG.ext||{}}\n'
   'function maxL(){return (E().lances||3)+(J.extra||0)}          // lances do jogador na rodada (quarto lance, itens e rolamento extra somam)')
r1('lances:0,boca:false,fim:null,nova:null};', 'lances:0,boca:false,fim:null,nova:null,extra:0,carta:null,modo:-1};')

# ---------- dados ----------
r1('function htmlDado(v,i,fica,rolando,meu){', 'function htmlDado(v,i,fica,rolando,meu,cx){')
r1('  var cl="dado"+(fica?" guardado":"")+(rolando?" rola":"");', '  var cl="dado"+(fica?" guardado":"")+(rolando?" rola":"")+(cx||"");')
r1('  for(i=0;i<5;i++){h+=htmlDado(J.dados[i],i,J.guard[i],rolando&&!J.guard[i],meu&&!rolando&&J.lances>0&&J.lances<3);',
   '  var cor=meu&&E().classeDado;\n'
   '  for(i=0;i<5;i++){h+=htmlDado(J.dados[i],i,J.guard[i],rolando&&!J.guard[i],meu&&!rolando&&J.lances>0&&(J.lances<maxL()||J.modo>=0),'
   '(cor?E().classeDado(i,J.dados[i],J.lances>0&&!rolando,J.dados):"")+(meu&&J.carta?" carta-"+J.carta:"")+(meu&&J.modo>=0?" alvo":""));')

# ---------- interface ----------
r1('  $("tent").textContent=meu&&!J.fim?3-J.lances:"-";\n  b.disabled=!meu||ocupado||J.lances>=3||!!J.fim;',
   '  $("tent").textContent=meu&&!J.fim?maxL()-J.lances:"-";\n  b.disabled=!meu||ocupado||J.lances>=maxL()||!!J.fim;desenhaItens();')
r1('  else if(J.lances<3)t="Toque nos dados para manter, ou anote.";',
   '  else if(J.modo>=0)t="Toque no dado que quer mudar (toque no item de novo para cancelar).";\n'
   '  else if(J.lances<maxL())t="Toque nos dados para manter, ou anote.";')
r1('  if(!meu)t="Vez de "+nomeR()+". A bomba está do outro lado.";',
   '  if(!meu)t="Vez de "+nomeR()+". A bomba está do outro lado.";\n'
   '  else if(J.lances===0&&J.carta)t="Carta ativa: os dados desta rodada saem viciados.";')

# ---------- rolar ----------
r1('  if(J.vez!=="eu"||ocupado||J.lances>=3||J.fim)return;\n  ocupado=true;somRola();',
   '  if(J.vez!=="eu"||ocupado||J.lances>=maxL()||J.fim)return;\n  ocupado=true;somRola();J.modo=-1;')
r1('for(var k=0;k<5;k++){for(var i=0;i<5;i++)if(!J.guard[i])J.dados[i]=sorteia();desenha(true);await espera(90)}',
   'for(var k=0;k<5;k++){for(var i=0;i<5;i++)if(!J.guard[i])J.dados[i]=sorteiaEu();desenha(true);await espera(90)}')
r1('function sorteia(){return 1+Math.floor(Math.random()*6)}',
   '''function sorteia(){return 1+Math.floor(Math.random()*6)}
function sorteiaEu(){   // carta de dados viciados (uma rodada): 9 em 10 saem do grupo da carta (ouro: sempre)
  var c=J.carta,g=c==="par"?[2,4,6]:c==="alto"?[4,5,6]:c==="ouro"?[5,6]:null;
  if(!g)return sorteia();
  if(Math.random()<(c==="ouro"?1:0.9))return g[Math.floor(Math.random()*g.length)];
  var fora=[1,2,3,4,5,6].filter(function(x){return g.indexOf(x)<0});
  return fora[Math.floor(Math.random()*fora.length)];
}''')

# ---------- anotar: pontos extras e limpa a rodada ----------
r1('''  var p=anota("eu",ci);aviso(p?"+"+p:"X",p?"":"p");
  J.dados=[0,0,0,0,0];J.guard=[false,false,false,false,false];J.lances=0;desenha();''',
   '''  var p=anota("eu",ci),x=E().extraAoAnotar?E().extraAoAnotar(CATS[ci].id,p,J.dados.slice()):null;
  if(x&&x.pts){J.eu.tot+=x.pts;aviso((p?"+"+p:"X")+" +"+x.pts+" "+x.txt,"")}else aviso(p?"+"+p:"X",p?"":"p");
  J.dados=[0,0,0,0,0];J.guard=[false,false,false,false,false];J.lances=0;J.extra=0;J.carta=null;J.modo=-1;desenha();''')

# ---------- itens ----------
r1('/* ---------- eventos ---------- */', '''/* ---------- itens da noitada ---------- */
function listaItens(){return E().itens?E().itens():[]}
function desenhaItens(){
  var l=listaItens(),rx=E().rolext?E().rolext():null,bn=E().bencaos?E().bencaos():[],h="";
  if(bn.length)h+='<button type="button" class="item benc" data-benc="1" aria-label="Ver bênçãos">Bênçãos '+bn.length+'</button>';
  l.forEach(function(b,i){h+='<button type="button" class="item'+(J.modo===i?' ativo':'')+'" data-it="'+i+'" style="border-color:'+b.cor+'" aria-label="Item: '+b.nome+'">'+b.curto+'</button>'});
  if(rx)h+='<button type="button" class="item'+(rx.usado?' usado':'')+'" data-rext="1" aria-label="Rolamento extra da fase">+1/F</button>';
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
  if(rx.usado){painel("Rolamento extra",["Já usado nesta fase."],[{txt:"OK"}]);return}
  if(J.lances===0){painel("Rolamento extra",["Role os dados antes de usar o rolamento extra."],[{txt:"OK"}]);return}
  painel("Rolamento extra",["Ganha mais 1 lance na rodada atual (uma vez por fase)."],[{txt:"USAR",cb:function(){E().usaRext();J.extra++;somTique();desenha()}},{txt:"CANCELAR"}]);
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

/* ---------- eventos ---------- */''')
r1('var i=+b.getAttribute("data-i");J.guard[i]=!J.guard[i];',
   'var i=+b.getAttribute("data-i");if(J.modo>=0){escolheDado(i);return}if(J.lances>=maxL())return;J.guard[i]=!J.guard[i];')

open(p, 'w', encoding='utf-8').write(s)
print('ok')
