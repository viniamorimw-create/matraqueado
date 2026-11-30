#!/usr/bin/env python3
# Modo Noitada (esqueleto): o Survival com as fases 4, 5, 8, 9 e 10 virando duelos com a bomba do X1.
# Aplica sobre bozo/antes-noitada.html e grava bozo/Matraqueado-antes-x1.html (depois: integra.py).
p = '/home/claude/bozo/Matraqueado-antes-x1.html'
s = open('/home/claude/bozo/antes-noitada.html', encoding='utf-8').read()

def r1(a, c, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90])
    s = s.replace(a, c)

# ---------- fases de duelo ----------
r1('var CHEFES={5:1,10:1};',
   '''var CHEFES={5:1,10:1};
// Modo Noitada: fases de duelo, com a bomba do X1, no lugar da meta. rod = rodadas; l0 = limite inicial da bomba (cai até 25);
// pensa = quanto o adversário guarda casas boas para depois (0 = só pensa na rodada); forca = bônus nos pontos dele.
// Nomes genéricos e números provisórios (a simulação de balanceamento ainda vai ajustar). O visual de cada um: rivalPinta(), no bloco do X1.
var DUELOS={4:{look:0,nome:"Rival 1",rod:6,l0:60,pensa:0,forca:0},
            5:{look:1,nome:"Chefe 1",rod:6,l0:60,pensa:1,forca:.1},
            8:{look:2,nome:"Rival 2",rod:8,l0:60,pensa:1,forca:.2},
            9:{look:3,nome:"Rival 3",rod:8,l0:60,pensa:.5,forca:.3},
            10:{look:4,nome:"Chefe final",rod:10,l0:50,pensa:1,forca:.45}};
function limitesDuelo(D){var out=[],i;for(i=0;i<D.rod;i++)out.push(Math.round((D.l0-(D.l0-25)*i/(D.rod-1))/5)*5);return out}''')

r1('''  R.chefe=!!CHEFES[R.fase];R.k=RODADAS[R.fase-1];
  R.maldAnt=R.mald||null;R.mald=sorteiaMald();''',
   '''  R.chefe=!!CHEFES[R.fase];R.k=RODADAS[R.fase-1];R.duelo=DUELOS[R.fase]?{res:null}:null;
  R.maldAnt=R.mald||null;R.mald=R.duelo?null:sorteiaMald();''')
r1('R.alvo=calcMeta();R.cred=R.credProx;R.credProx=0;R.rext=false;R.cedo=false;R.estado="jogando";R.slot=null;',
   'R.alvo=calcMeta();R.cred=R.credProx;R.credProx=0;R.rext=false;R.cedo=false;R.estado=R.duelo?"duelo":"jogando";R.slot=null;')

r1('''function abrePainelFase(){
  var l=''', '''function abrePainelFase(){
  if(R.duelo){abrePainelDuelo();return}
  var l=''')

r1('function fimDeFase(){', '''function abrePainelDuelo(){
  var D=DUELOS[R.fase],L=limitesDuelo(D),l=[];
  l.push("Duelo contra <b>"+D.nome+"</b>: <b>"+D.rod+" rodadas</b>, cada um com a sua cartela.");
  l.push("Depois que os dois jogam a rodada, a bomba confere a diferença de pontos. Passou do limite, estoura em quem está atrás. O limite começa em <b>"+L[0]+"</b> e cai até <b>"+L[L.length-1]+"</b>.");
  if(D.forca)l.push(D.nome+" joga com <b>+"+Math.round(D.forca*100)+"%</b> nos pontos. As suas relíquias também valem no duelo.");
  else if(R.relics.length)l.push("As suas relíquias valem no duelo.");
  l.push("Se a bomba não estourar, vence quem estiver na frente no fim; empate não salva. Perder o duelo encerra a noitada.");
  abrePainel("Fase "+R.fase+" / "+FASES+(R.fase>=FASES?": chefe final":R.chefe?": chefe":": duelo"),l,[{txt:"COMEÇAR DUELO",cb:abrirDuelo}]);
}
function abrirDuelo(){
  var D=DUELOS[R.fase];
  X1UI.abrir({tag:"F"+R.fase,rodadas:D.rod,limites:limitesDuelo(D),look:D.look,nome:D.nome,pensa:D.pensa,forca:D.forca,
    pontosEu:function(id,d,boca){return pontos(CATS.filter(function(c){return c.id===id})[0],d,boca)},   // as relíquias valem no duelo
    aoFim:fimDuelo,aoSair:function(){abrirInicio(false)}});
}
function fimDuelo(res){
  if(!R)return;
  R.duelo={res:res};R.hist.push({f:R.fase,pts:res.eu,alvo:res.ele,duelo:1});salvaRun();
  if(!res.vence)encerraRun(false,res.eu);
  else if(R.fase>=FASES)encerraRun(true,res.eu);
  else abrirSlot(false);
}
function fimDeFase(){''')

# caça-níquel depois do duelo (até o mercado existir): estourar a bomba no adversário turbina a máquina
r1('var pts=pontosFase(),turbo=pts/R.alvo-1>=MARGEM_TURBO,w=turbo?SLOT_PESOS.t:SLOT_PESOS.n,esc=[],rs=[],i;',
   'var du=R.duelo&&R.duelo.res,pts=du?du.eu:pontosFase(),turbo=du?du.bomba:pts/R.alvo-1>=MARGEM_TURBO,w=turbo?SLOT_PESOS.t:SLOT_PESOS.n,esc=[],rs=[],i;')
r1('R.slot={ids:esc.map(function(b){return b.id}),jack:jack,cx:cx,turbo:turbo,pts:pts,alvo:R.alvo,pick:null};',
   'R.slot={ids:esc.map(function(b){return b.id}),jack:jack,cx:cx,turbo:turbo,pts:pts,alvo:du?du.ele:R.alvo,duelo:!!du,pick:null};')
r1('function subSlot(){var s=R.slot;return "Você fez <b>"+s.pts+"</b> de "+s.alvo+" (+"+Math.round((s.pts/s.alvo-1)*100)+"%)."+(s.turbo?" <b>Máquina turbinada: mais raros e lendários!</b>":"")}',
   '''function subSlot(){var s=R.slot;
  if(s.duelo)return "Duelo vencido: <b>"+s.pts+" × "+s.alvo+"</b>."+(s.turbo?" A bomba estourou do outro lado: <b>máquina turbinada, mais raros e lendários!</b>":"");
  return "Você fez <b>"+s.pts+"</b> de "+s.alvo+" (+"+Math.round((s.pts/s.alvo-1)*100)+"%)."+(s.turbo?" <b>Máquina turbinada: mais raros e lendários!</b>":"")}''')

# fim da noitada
r1('''  abrePainel(venceu?"Run completa!":"Run encerrada",[
    venceu?"Você bateu as "+FASES+" metas.":"Fase "+R.fase+": "+pts+" pontos, faltaram "+(R.alvo-pts)+" para a meta de "+R.alvo+".",
    "Fases vencidas: <b>"+feitas+" de "+FASES+"</b>. Melhor run: "+melhor()+".",
    "Bônus: "+listaBonus()+"."],
    [{txt:"NOVA RUN",cb:novaRun},''',
   '''  var du=R.duelo&&R.duelo.res,D=DUELOS[R.fase];
  abrePainel(venceu?"Noitada completa!":"Noitada encerrada",[
    venceu?"Você venceu as "+FASES+" fases e o chefe final.":
      du?"Duelo da fase "+R.fase+": você <b>"+du.eu+" × "+du.ele+"</b> "+D.nome+"."+(du.bomba?" A bomba estourou na sua mão.":" "+D.nome+" terminou na frente."):
      "Fase "+R.fase+": "+pts+" pontos, faltaram "+(R.alvo-pts)+" para a meta de "+R.alvo+".",
    "Fases vencidas: <b>"+feitas+" de "+FASES+"</b>. Melhor noitada: "+melhor()+".",
    "Bônus: "+listaBonus()+"."],
    [{txt:"NOVA NOITADA",cb:novaRun},''')

# retomar: duelo em andamento recomeça do início (o duelo não fica salvo no meio)
r1('''  if(R.estado==="slot"&&R.slot)abrirSlot(true);
  else if(S.fim)fimDeFase();
}''', '''  if(R.estado==="slot"&&R.slot)abrirSlot(true);
  else if(R.estado==="duelo")abrePainelDuelo();
  else if(S.fim)fimDeFase();
}''')
r1('''  if(u.m===naMemoria()||!u.d){marca(u.m);fecharInicio();return}   // já está aberta: só fecha o menu
  if(u.m==="s"){retomarRun();return}''',
   '''  if(u.m==="s"){retomarRun();return}                               // noitada: retoma do que está salvo (reabre duelo ou caça-níquel)
  if(u.m===naMemoria()||!u.d){marca(u.m);fecharInicio();return}   // já está aberta: só fecha o menu''')

# menu
r1('<button class="rolar px modo sv" id="ini-survival" type="button">MODO SURVIVAL<small>10 fases, bônus e maldições</small></button>',
   '<button class="rolar px modo sv" id="ini-survival" type="button">MODO NOITADA<small>10 fases: metas, duelos e chefes</small></button>')
r1('''    abrePainel("Run em aberto",["Já existe uma run salva (fase "+d.R.fase+"). Começar outra apaga a anterior."],
      [{txt:"CONTINUAR RUN",cb:function(){if(naMemoria()==="s"){marca("s");fecharInicio()}else retomarRun()}},''',
   '''    abrePainel("Noitada em aberto",["Já existe uma noitada salva (fase "+d.R.fase+"). Começar outra apaga a anterior."],
      [{txt:"CONTINUAR NOITADA",cb:retomarRun},''')
r1('''if(u.m==="s"){r=u.m===naMemoria()?R:u.d.R;t="Survival · "+(r.chefe?"chefe, fase ":"fase ")+r.fase+" de "+FASES}''',
   '''if(u.m==="s"){r=u.m===naMemoria()?R:u.d.R;t="Noitada · "+(DUELOS[r.fase]?"duelo, fase ":"fase ")+r.fase+" de "+FASES}''')
r1('Passar com folga turbina a caça-níquel. Errou a meta, a run acaba. São "+FASES+" fases.");',
   'Passar com folga turbina a caça-níquel. Errou a meta, a noitada acaba. São "+FASES+" fases: metas e duelos.");')

# regras
r1('''      <h3>Modo Survival</h3>
      <ul>
        <li>São 10 fases, cada uma com uma meta. Bateu a meta, escolhe 1 bônus na caça-níquel. Errou, a run acaba.</li>''',
   '''      <h3>Modo Noitada</h3>
      <ul>
        <li>Uma noite no KAT4 House em 10 fases. As fases 1, 2, 3, 6 e 7 têm uma meta de pontos; as fases 4, 8 e 9 são duelos, e as fases 5 e 10 são os chefes, também em duelo.</li>
        <li><b>Meta:</b> bateu, escolhe 1 bônus na caça-níquel. Errou, a noitada acaba.</li>
        <li><b>Duelo:</b> cada um com a sua cartela. Depois que os dois jogam a rodada, a bomba confere a diferença de pontos: passou do limite, estoura em quem está atrás. Se não estourar, vence quem terminar na frente. Perder encerra a noitada; vencer dá a caça-níquel, turbinada se a bomba estourar do outro lado.</li>
        <li>As suas relíquias valem nos duelos. Os adversários das últimas fases jogam com um bônus nos pontos.</li>''')

# tutorial: dois modos
r1("""{t:"Três modos",h:function(){""", """{t:"Dois modos",h:function(){""")
r1("""      '<div class="tuto-modo px"><b>MODO SURVIVAL</b>10 fases, cada uma com uma meta de pontos. Passou da meta, gira a caça-níquel e escolhe um bônus. A partir da fase 3 aparecem maldições.</div>'+
      '<div class="tuto-modo px"><b>MODO X1</b>Duelo de 8 rodadas contra o adversário do bar. Se a diferença de pontos passar do limite da bomba, ela explode em quem está atrás.</div>'+""",
   """      '<div class="tuto-modo px"><b>MODO NOITADA</b>Uma noite no bar em 10 fases. Algumas pedem uma meta de pontos; outras são duelos contra os frequentadores, com uma bomba que explode em quem fica muito para trás. Cada fase vencida dá um bônus na caça-níquel.</div>'+""")

# cabeçalho do código
r1('- abrirInicio(), pintaInicio(): tela inicial (Modo clássico, Modo survival, Continuar partida, nome, som, efeitos, regras).',
   '- abrirInicio(), pintaInicio(): tela inicial (Modo clássico, Modo noitada, Continuar partida, Tutorial, Configurações).')
r1('- MODO SURVIVAL: bloco "modo survival" (constantes FASES, TAXA, MARGEM_TURBO, BONUS...). R = a run (null no modo clássico),',
   '- MODO NOITADA (antes Survival): bloco "modo survival" (constantes FASES, TAXA, MARGEM_TURBO, BONUS, DUELOS...). R = a noitada (null no clássico),\n'
   '  as fases em DUELOS abrem o duelo com bomba (abrirDuelo -> X1UI.abrir -> fimDuelo); as outras são metas, como no Survival.')

# topo das fases de meta: a mesma cena do bar do duelo (mesa vazia), no lugar do banner, para a tela não mudar tanto
r1('\n  <canvas class="banner" width="841" height="250" role="img" aria-label="KAT4 House"></canvas>\n',
   '\n  <canvas class="banner" width="841" height="250" role="img" aria-label="KAT4 House"></canvas>\n'
   '  <canvas class="cena-n" id="cena-n" width="195" height="92" aria-hidden="true" hidden></canvas>\n')
r1('  document.body.classList.toggle("surv",!!R);', '  document.body.classList.toggle("surv",!!R);cenaNoite();')
r1('function abrePainelDuelo(){', """var cenaN=false;
function cenaNoite(){   // anima a mesa vazia (X1UI.pintaVazia, no bloco do X1) enquanto a noitada está na tela
  var c=$("cena-n");c.hidden=!R;
  if(R&&!cenaN&&typeof X1UI!=="undefined"&&X1UI&&X1UI.pintaVazia){
    cenaN=true;
    (function quadro(now){if(!R||c.hidden){cenaN=false;return}X1UI.pintaVazia(c,now/1000);requestAnimationFrame(quadro)})(performance.now());
  }
}
function abrePainelDuelo(){""")
CSSN = """
/* ---------- Modo Noitada: o topo é a cena do bar (a mesma do duelo), no lugar do banner ---------- */
.cena-n{display:block;width:100%;flex:none;min-height:96px;height:min(calc(min(100vw,430px)*.472),22vh);object-fit:contain;object-position:50% 100%;image-rendering:pixelated;background:#050507;border-bottom:3px solid var(--preto)}
.cena-n[hidden]{display:none}
.surv .banner{display:none}
/* mesmos tamanhos do duelo, para a tela não pular de uma fase para a outra */
.surv .dados{max-width:312px;margin:0 auto;gap:8px;padding-top:4px}
.surv .acao{height:50px}.surv .acao .rolar{font-size:26px;padding:2px 8px 4px}.surv .acao .tent{padding:2px 10px 0}.surv .acao .tent b{font-size:24px}
.surv .copo-btn canvas{height:46px;width:auto}
.surv .pata{display:none}
.surv .casa small,.surv .casa .tag{font-size:9px;line-height:1}
@media (max-height:650px){.cena-n{height:min(calc(min(100vw,430px)*.472),14vh);min-height:72px}.surv .dados{max-width:262px}.surv .casa{min-height:34px}.surv .acao{height:44px}.surv .copo-btn canvas{height:40px}.surv .bonus{min-height:26px}.surv .chip,.surv .slot{min-height:26px}}
.surv .casa{min-height:40px;padding-top:2px;justify-content:flex-start}.surv .casa.general{min-height:38px}
.surv .casa strong{font-size:18px}.surv .casa b{font-size:22px;min-height:18px}.surv .casa.pode b.x{font-size:13px}
"""
k = s.index('</style>'); assert k < s.index('<body'); s = s[:k] + CSSN + s[k:]
# caça-níquel: a lista de prêmios da máquina anterior não pode aparecer antes de girar
# (o display:flex do #sl-res vencia o atributo hidden)
r1('$("sl-res").hidden=true;$("sl-ok").hidden=true;', '$("sl-res").hidden=true;$("sl-res").innerHTML="";$("sl-ok").hidden=true;')
k = s.index('</style>'); s = s[:k] + '#sl-res[hidden]{display:none}\n' + s[k:]
# caça-níquel com 4 ou 5 opções: a máquina encolhe quando os prêmios aparecem, para caber tudo na tela;
# se ainda passar, uma seta piscando no rodapé avisa que dá para rolar (e rola ao tocar)
r1('$("sl-res").hidden=true;$("sl-res").innerHTML="";', '$("sl-res").hidden=true;$("sl-res").innerHTML="";$("slot").classList.remove("com-res");')
r1('$("sl-res").innerHTML=h;$("sl-res").hidden=false;', '$("sl-res").innerHTML=h;$("sl-res").hidden=false;$("slot").classList.add("com-res");requestAnimationFrame(setaSlot);')
r1('  $("slot").hidden=false;\n', '  $("slot").hidden=false;$("slot").scrollTop=0;requestAnimationFrame(setaSlot);\n')
r1('<div class="inicio" id="slot" hidden>', '<div class="inicio" id="slot" hidden>\n  <button type="button" id="sl-seta" hidden aria-label="Ver mais opções abaixo">▼</button>')
r1('function subSlot(){', '''function setaSlot(){var sl=$("slot"),b=$("sl-seta");b.hidden=sl.hidden||sl.scrollHeight-sl.clientHeight-sl.scrollTop<12}
$("slot").addEventListener("scroll",setaSlot);window.addEventListener("resize",setaSlot);
$("sl-seta").addEventListener("click",function(){$("slot").scrollTo({top:$("slot").scrollHeight,behavior:"smooth"})});
function subSlot(){''')
k = s.index('</style>'); s = s[:k] + '''/* caça-níquel com os prêmios na tela: máquina menor e cartões compactos; seta quando ainda falta espaço */
#slot.com-res{padding-top:10px;padding-bottom:10px}
#slot.com-res .rl{gap:6px;padding-top:10px;padding-bottom:10px}
#slot.com-res .rl h2{font-size:26px;line-height:1}
#slot.com-res #sl-cv{width:auto;height:min(24vh,170px);min-height:96px}
#slot.com-res #sl-res{gap:5px}
#slot.com-res .res{padding:5px 10px 6px 12px}
#slot.com-res .res strong{font-size:22px}
#slot.com-res .res span{font-size:12px;line-height:1.25}
#sl-seta{position:fixed;left:50%;bottom:12px;transform:translateX(-50%);z-index:35;width:48px;height:40px;border:3px solid var(--preto);background:var(--ouro);color:var(--preto);font-size:20px;line-height:1;cursor:pointer;box-shadow:0 4px 0 var(--preto);animation:setaPisca 1s steps(2) infinite}
#sl-seta[hidden]{display:none}
@keyframes setaPisca{50%{transform:translateX(-50%) translateY(4px)}}
@media (prefers-reduced-motion:reduce){#sl-seta{animation:none}}
''' + s[k:]
open(p, 'w', encoding='utf-8').write(s)
print('ok')
