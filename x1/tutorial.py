#!/usr/bin/env python3
# Tutorial do Matraqueado: abre sozinho no primeiro acesso e pelo botão "Tutorial" da tela inicial.
# Aplica no código-fonte sem o X1 (Matraqueado-antes-x1.html); depois rode integra.py.
p = '/home/claude/bozo/Matraqueado-antes-x1.html'
s = open('/home/claude/bozo/antes-tutorial.html', encoding='utf-8').read()

def r1(a, c):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80])
    s = s.replace(a, c)

# ---------- botão na tela inicial (lado a lado com Configurações) ----------
r1('    <button class="opc px" id="ini-cfg" type="button"><span>Configurações</span></button>',
   '    <div class="ini-dupla">\n'
   '      <button class="opc px" id="ini-tuto" type="button"><span>Tutorial</span></button>\n'
   '      <button class="opc px" id="ini-cfg" type="button"><span>Configurações</span></button>\n'
   '    </div>')

# ---------- tela do tutorial ----------
r1('<div class="inicio" id="regras" hidden>',
   '''<div class="inicio tuto" id="tuto" hidden role="dialog" aria-modal="true" aria-labelledby="tuto-tit">
  <div class="col">
    <div class="regras tuto-card px">
      <div class="tuto-topo"><span id="tuto-n" aria-live="polite"></span><button type="button" class="tuto-pular" id="tuto-pular">Pular</button></div>
      <h2 id="tuto-tit"></h2>
      <div class="tuto-corpo" id="tuto-corpo"></div>
      <div class="tuto-pontos" id="tuto-pontos" aria-hidden="true"></div>
      <div class="tuto-nav">
        <button class="opc px" id="tuto-volta" type="button">Voltar</button>
        <button class="rolar px" id="tuto-prox" type="button">PRÓXIMO</button>
      </div>
    </div>
  </div>
</div>

<div class="inicio" id="regras" hidden>''')

# ---------- estilo ----------
CSS = '''
/* ---------- tutorial (primeiro acesso e botão "Tutorial" da tela inicial) ---------- */
.ini-dupla{display:flex;gap:12px}
.ini-dupla .opc{flex:1;justify-content:center;padding:8px 6px}
.inicio.cfg .ini-dupla{display:none}
.inicio.tuto{z-index:45;background:rgba(5,5,7,.86)}
.tuto-card{gap:10px;padding:14px 14px 16px}
.tuto-topo{display:flex;justify-content:space-between;align-items:center;font-size:13px;font-weight:700;color:var(--vinho);letter-spacing:1px;text-transform:uppercase}
.tuto-pular{background:none;border:0;color:var(--vinho);font:inherit;font-size:14px;text-decoration:underline;padding:6px 0 6px 12px;cursor:pointer}
.tuto-card h2{font-size:34px}
.tuto-corpo{display:flex;flex-direction:column;gap:10px;min-height:250px}
.tuto-corpo p{margin:0;line-height:1.35}
.tuto-mesa{background:var(--marinho);border:3px solid var(--tinta);padding:14px 10px 6px}
.tuto-mesa .dados{padding:0;gap:8px}
.tuto-mesa .dado{cursor:default}
.tuto-mesa.pode .dado{cursor:pointer}
.tuto-mesa .etiquetas{margin-top:6px;gap:8px}
.tuto-acao{display:flex;gap:10px;align-items:stretch}
.tuto-acao .rolar{font-size:26px;padding:8px 6px 9px}
.tuto-lances{flex:none;background:var(--marinho);border:3px solid var(--borda);color:var(--osso);padding:4px 10px;text-align:center;font-size:11px;text-transform:uppercase}
.tuto-lances b{display:block;font-family:var(--f-display);font-weight:400;font-size:26px;line-height:.9;color:var(--ouro)}
.tuto-msg{margin:0;min-height:40px;font-size:14px;font-weight:700;color:var(--vinho)}
.tuto-lista{display:flex;flex-direction:column;gap:6px}
.tuto-linha{display:grid;grid-template-columns:auto 1fr auto;gap:8px;align-items:center;border-bottom:2px solid var(--pergaminho-sombra);padding-bottom:5px}
.tuto-linha:last-child{border-bottom:0}
.tuto-mini{display:flex;gap:3px;background:var(--marinho);padding:4px;border:2px solid var(--tinta)}
.tuto-mini .dado{width:24px;height:24px;flex:none;border-width:2px;padding:2px;gap:0;box-shadow:inset -2px -2px 0 #cbb994;transform:none}
.tuto-mini .dado i{width:4px;height:4px;aspect-ratio:auto}
.tuto-linha strong{font-size:14px;line-height:1.15}
.tuto-linha small{display:block;font-size:12px;font-weight:400}
.tuto-linha em{font-style:normal;font-family:var(--f-display);font-size:28px;line-height:1;color:var(--vinho)}
.tuto-cartela{display:grid;grid-template-columns:repeat(5,1fr);gap:4px}
.tuto-cartela span{background:#fff3d6;border:2px solid var(--tinta);text-align:center;padding:4px 2px 3px;font-size:11px;line-height:1.2}
.tuto-cartela span b{display:block;font-family:var(--f-display);font-weight:400;font-size:22px;line-height:1}
.tuto-cartela span.risc{background:var(--pergaminho-sombra);color:#5b4630}
.tuto-cartela span.risc b{color:var(--vinho)}
.tuto-cartela span.livre b{color:#b3956a}
.tuto-boca{display:flex;align-items:center;gap:10px}
.tuto-selo{flex:none;background:var(--vinho);color:var(--osso);padding:6px 8px;font-size:12px;font-weight:700;text-transform:uppercase;text-align:center;line-height:1.2}
.tuto-modos{display:flex;flex-direction:column;gap:8px}
.tuto-modo{background:var(--marinho);color:var(--osso);border:3px solid var(--borda);padding:8px 10px;font-size:13px;line-height:1.3}
.tuto-modo b{display:block;font-family:var(--f-display);font-weight:400;font-size:24px;line-height:1;color:var(--ouro);letter-spacing:1px}
.tuto-pontos{display:flex;justify-content:center;gap:6px}
.tuto-pontos i{width:10px;height:10px;background:var(--pergaminho-sombra)}
.tuto-pontos i.on{background:var(--vinho)}
.tuto-nav{display:flex;gap:10px}
.tuto-nav .opc{flex:0 0 34%;justify-content:center;min-height:54px;font-size:16px}
.tuto-nav .rolar{flex:1;font-size:28px}
.tuto-nav .opc[hidden]{display:none}
@media (max-height:640px){.tuto-card h2{font-size:28px}.tuto-corpo{min-height:0;gap:8px}.tuto-card{gap:8px}.inicio.tuto{padding:12px 12px}}
'''
k = s.index('</style>')
assert k < s.index('<body')
s = s[:k] + CSS + s[k:]

# ---------- lógica ----------
JS = r'''
/* ---------- tutorial ----------
   Abre sozinho no primeiro acesso (marca "matraqueado-tutorial-v1" no localStorage ao fechar)
   e pelo botão "Tutorial" da tela inicial. É só explicação: não mexe na partida em andamento. */
var TUTO_CHAVE="matraqueado-tutorial-v1",tutoPasso=0,tutoDemo=null;
function tutoVisto(){try{return localStorage.getItem(TUTO_CHAVE)==="1"}catch(e){return true}}
function tutoDado(v,g,i){
  var h='<'+(i!=null?'button type="button" data-t="'+i+'" aria-pressed="'+!!g+'" aria-label="Dado '+(i+1)+', valor '+v+(g?', guardado':'')+'"':'div aria-hidden="true"')+' class="dado'+(g?' guardado':'')+'">';
  for(var p=0;p<9;p++)h+='<i'+(PINGOS[v].indexOf(p)>=0?' class="on"':'')+'></i>';
  return h+(i!=null?'</button>':'</div>');
}
function tutoMini(ds){return '<span class="tuto-mini" aria-hidden="true">'+ds.map(function(v){return tutoDado(v)}).join("")+'</span>'}
function tutoMesa(ds,g,pode){
  var h='<div class="tuto-mesa'+(pode?' pode':'')+'"><div class="dados">',e='<div class="etiquetas">';
  for(var i=0;i<5;i++){h+=pode?tutoDado(ds[i],g&&g[i],i):tutoDado(ds[i],g&&g[i]);e+='<span>'+(g&&g[i]?'fica':'')+'</span>'}
  return h+'</div>'+e+'</div></div>';
}
// nome da melhor jogada especial na mão de exemplo (só para o texto do tutorial)
function tutoJogada(d){
  var c=[0,0,0,0,0,0,0],i,mx=0,fc=0;for(i=0;i<5;i++)c[d[i]]++;
  for(i=1;i<=6;i++)if(c[i]>mx||(c[i]===mx&&i>fc)){mx=c[i];fc=i}
  var tem=function(a){return a.every(function(f){return c[f]===1})};
  if(mx===5)return "General! 5 dados iguais.";
  if(mx===4)return "Quadrada! 4 dados iguais.";
  if(mx===3&&c.indexOf(2)>0)return "Full! 3 iguais e 2 iguais.";
  if(tem([1,2,3,4,5])||tem([2,3,4,5,6]))return "Seguida!";
  return "Você tem "+mx+(mx>1?" dados ":" dado ")+fc+".";
}
function tutoDemoNovo(){tutoDemo={d:[6,3,6,1,6],g:[false,false,false,false,false],lance:1}}
function tutoDemoPinta(){
  var D=tutoDemo,resta=3-D.lance,msg;
  if(D.lance===1&&!D.g.some(Boolean))msg="Experimente: toque nos três 6 para guardar e role o resto.";
  else msg=tutoJogada(D.d)+(resta?"":" Acabaram os lances: agora você anotaria numa casa.");
  $("tuto-demo").innerHTML=tutoMesa(D.d,D.g,resta>0)+
    '<div class="tuto-acao"><button type="button" class="rolar px" id="tuto-rola">'+(resta?"ROLAR":"DE NOVO")+'</button>'+
    '<div class="tuto-lances px"><span>Lance</span><b>'+D.lance+'/3</b></div></div>'+
    '<p class="tuto-msg" aria-live="polite">'+msg+'</p>';
}
var TUTO=[
  {t:"Bem-vindo ao Matraqueado",h:function(){return tutoMesa([5,5,5,2,2])+
    '<p>Um jogo de dados de bar: cinco dados, uma cartela com 10 casas e uma jogada por rodada.</p>'+
    '<p>Em cada rodada você tenta formar a melhor combinação e anota os pontos numa casa. Em um minuto dá para aprender.</p>'}},
  {t:"Até 3 lances",h:function(){return '<p>Toque em JOGAR para lançar os dados. Depois, toque nos que quer <b>guardar</b>: eles ficam marcados com "fica" e não rolam de novo.</p><div id="tuto-demo"></div>'},
   depois:function(){tutoDemoNovo();tutoDemoPinta()}},
  {t:"Anote numa casa",h:function(){
    var L=[[[6,6,6,2,4],"Ás a Sena","soma dos dados do número","18"],[[3,3,3,5,5],"Full","3 iguais + 2 iguais","10"],
           [[2,3,4,5,6],"Seguida","1 a 5 ou 2 a 6","20"],[[4,4,4,4,1],"Quadrada","4 iguais","30"],[[1,1,1,1,1],"General","5 iguais","50"]];
    return '<p>Quando terminar os lances, toque numa casa livre da cartela. Exemplos:</p><div class="tuto-lista">'+
      L.map(function(x){return '<div class="tuto-linha">'+tutoMini(x[0])+'<strong>'+x[1]+'<small>'+x[2]+'</small></strong><em>'+x[3]+'</em></div>'}).join("")+
      '</div><p>No primeiro exemplo, três 6 na Sena valem 18.</p>'}},
  {t:"Cada casa, uma vez",h:function(){
    var C=[["Ás","3"],["Duque","6"],["Terno","—"],["Quadra","12"],["Quina","X"],["Sena","18"],["Full","10"],["Seguida","—"],["Quadrada","30"],["General","—"]];
    return '<div class="tuto-cartela" aria-hidden="true">'+C.map(function(x){return '<span class="'+(x[1]==="X"?"risc":x[1]==="—"?"livre":"")+'">'+x[0]+'<b>'+x[1]+'</b></span>'}).join("")+'</div>'+
      '<p>São 10 rodadas para 10 casas, e cada casa só pode ser usada uma vez.</p>'+
      '<p>Se nada servir, <b>risque</b> uma casa: ela vale zero e fica fechada até o fim. Vale mais riscar uma casa difícil, como o General, do que gastar a Sena com pouco.</p>'}},
  {t:"De boca vale mais",h:function(){
    return '<div class="tuto-boca"><span class="tuto-selo">1º lance</span>'+tutoMini([2,3,4,5,6])+'</div>'+
      '<p>Se Full, Seguida ou Quadrada sair logo no <b>primeiro lance</b> da rodada, vale 5 pontos a mais. O General de boca vale 100.</p>'+
      '<div class="tuto-lista">'+[["Full","15"],["Seguida","25"],["Quadrada","35"],["General","100"]].map(function(x){return '<div class="tuto-linha" style="grid-template-columns:1fr auto"><strong>'+x[0]+' de boca</strong><em>'+x[1]+'</em></div>'}).join("")+'</div>'}},
  {t:"Três modos",h:function(){
    return '<div class="tuto-modos">'+
      '<div class="tuto-modo px"><b>MODO CLÁSSICO</b>Uma cartela, 10 rodadas. Faça o máximo de pontos e tente bater seu recorde.</div>'+
      '<div class="tuto-modo px"><b>MODO SURVIVAL</b>10 fases, cada uma com uma meta de pontos. Passou da meta, gira a caça-níquel e escolhe um bônus. A partir da fase 3 aparecem maldições.</div>'+
      '<div class="tuto-modo px"><b>MODO X1</b>Duelo de 8 rodadas contra o adversário do bar. Se a diferença de pontos passar do limite da bomba, ela explode em quem está atrás.</div>'+
      '</div>'}},
  {t:"Pronto!",h:function(){return tutoMesa([6,6,6,6,6])+
    '<p>É isso. Comece pelo Modo clássico para pegar o jeito.</p>'+
    '<p>Para ver este tutorial de novo, toque em <b>Tutorial</b> na tela inicial. As regras completas ficam em <b>Configurações</b>, no botão Regras.</p>'}}
];
function tutoPinta(){
  var P=TUTO[tutoPasso],ult=tutoPasso===TUTO.length-1,i,pt="";
  $("tuto-n").textContent=(tutoPasso+1)+" de "+TUTO.length;
  $("tuto-tit").textContent=P.t;$("tuto-corpo").innerHTML=P.h();if(P.depois)P.depois();
  for(i=0;i<TUTO.length;i++)pt+='<i'+(i===tutoPasso?' class="on"':'')+'></i>';
  $("tuto-pontos").innerHTML=pt;
  $("tuto-volta").hidden=tutoPasso===0;$("tuto-prox").textContent=ult?"JOGAR":"PRÓXIMO";$("tuto-pular").hidden=ult;
  $("tuto").scrollTop=0;
}
function abrirTuto(){tutoPasso=0;tutoPinta();$("tuto").hidden=false;$("tuto-prox").focus({preventScroll:true})}
function fecharTuto(){
  $("tuto").hidden=true;try{localStorage.setItem(TUTO_CHAVE,"1")}catch(e){}
  if(!$("inicio").hidden)$("ini-tuto").focus({preventScroll:true});
}
$("ini-tuto").addEventListener("click",function(){somFica(true);abrirTuto()});
$("tuto-pular").addEventListener("click",fecharTuto);
$("tuto-volta").addEventListener("click",function(){if(tutoPasso>0){tutoPasso--;tutoPinta();somFica(false)}});
$("tuto-prox").addEventListener("click",function(){
  if(tutoPasso>=TUTO.length-1){fecharTuto();if(!$("inicio").hidden&&!$("inicio").classList.contains("so-menu"))$("ini-comecar").focus({preventScroll:true});return}
  tutoPasso++;tutoPinta();somFica(true);
});
$("tuto-corpo").addEventListener("click",function(e){
  if(!tutoDemo||!$("tuto-demo"))return;
  var D=tutoDemo,b=e.target.closest("[data-t]");
  if(b&&D.lance<3){var i=+b.getAttribute("data-t");D.g[i]=!D.g[i];somFica(D.g[i]);tutoDemoPinta();return}
  if(e.target.closest("#tuto-rola")){
    if(D.lance>=3){tutoDemoNovo();tutoDemoPinta();return}
    for(var j=0;j<5;j++)if(!D.g[j])D.d[j]=1+Math.floor(Math.random()*6);
    D.lance++;somPouso();
    tutoDemoPinta();$("tuto-rola").focus({preventScroll:true});
  }
});
'''
r1('\nfunction start(d){', JS + '\nfunction start(d){')

# abre sozinho no primeiro acesso, por cima da tela inicial
r1('''  if(R&&R.estado==="slot"&&R.slot)abrirSlot(true);
  else if(!salvo)abrirInicio(false);
}''', '''  if(R&&R.estado==="slot"&&R.slot)abrirSlot(true);
  else if(!salvo)abrirInicio(false);
  if(!tutoVisto()){if($("inicio").hidden&&!(R&&R.estado==="slot"))abrirInicio(false);abrirTuto()}   // primeiro acesso
}''')

# Esc fecha o tutorial primeiro
r1('''  if(e.key!=="Escape")return;
  if(!$("regras").hidden)$("regras").hidden=true;''', '''  if(e.key!=="Escape")return;
  if(!$("tuto").hidden){fecharTuto();return}
  if(!$("regras").hidden)$("regras").hidden=true;''')

# cabeçalho do código: onde fica o tutorial
r1('© 2026 Vinicius Amorim e Ariel Tucci\n', '© 2026 Vinicius Amorim e Ariel Tucci\n')
open(p, 'w', encoding='utf-8').write(s)
print('ok')
