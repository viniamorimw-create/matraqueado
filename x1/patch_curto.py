#!/usr/bin/env python3
# Menos texto (pedido do Vinicius): quem sabe o clássico não precisa de explicação. Painéis da noitada com o essencial:
# mapa, meta em número grande, maldição em uma linha. As explicações ficam nas Regras. Roda no arquivo final, depois do patch_ui.
import re
p = '/home/claude/bozo/Matraqueado.html'
s = open(p, encoding='utf-8').read()
def troca_fn(nome, novo):
    global s
    a = s.index('function ' + nome + '('); b = s.index('\n}\n', a) + 3
    s = s[:a] + novo.strip('\n') + '\n' + s[b:]
def r1(a, c, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, c)

CSS = '''
.pn-meta{display:block;font-family:var(--f-display);font-size:24px;line-height:1.1}
.pn-meta b{font-size:34px;color:#a81720}
.t-azul .pn-meta b,.t-vinho .pn-meta b{color:#ffcf6a}
.pn-mald{display:inline-block;font-family:var(--f-display);font-size:20px;letter-spacing:1px;color:#ffcf6a;background:#3a0a10;border:2px solid #d49a48;padding:2px 8px;margin-right:4px}
.pn-pouco{font-size:14px;opacity:.85}
'''
i = s.find('</style>'); s = s[:i] + CSS + s[i:]

JS_CURTO = r'''
var MALD_CURTO={imposto:"−15% nos pontos",mao3:"“fica” em só 3 dados",casa:"casa trancada",pedagio:"casa riscada: −10",seca:"boca sem bônus",neblina:"cartela sem os valores"};
function linhaMald(m,id){var t=MALD_CURTO[id]||m.desc;if(id==="casa"&&R.maldCasa)t=CATS.filter(function(c){return c.id===R.maldCasa})[0].nome+" trancada";return '<span class="pn-mald">'+m.curto+'</span> '+t}
'''
r1('// ganchos para os testes automáticos', JS_CURTO + '// ganchos para os testes automáticos')

troca_fn('abrePainelFase', r'''
function abrePainelFase(){
  if(R.duelo){abrePainelDuelo();return}
  var m=R.mald&&MALD[R.mald],et=etapa(R.fase),iniMesa=!!INI_BLOCO[R.fase],l=[mapaNoite(R.fase)];
  l.push('<span class="pn-meta"><b>'+R.alvo+'</b> pontos até a rodada <b>'+R.k+'</b></span>');
  if(m)l.push(linhaMald(m,R.mald));
  if(m&&iniMesa)PAINEL_TEMA="t-vinho";
  abrePainel("Mesa "+et.mesa+(iniMesa?"":" · "+et.conf+"/"+et.n),l,[{txt:iniMesa?"SENTAR NA MESA":"CONTINUAR",cb:function(){
    faixa(iniMesa?"MESA "+et.mesa:"CONFERÊNCIA "+et.conf,iniMesa?"":"até a rodada "+R.k);tremer(1);
    if(m&&iniMesa)setTimeout(function(){if(!R)return;faixa(m.nome.toUpperCase(),"","m");clarao("#4a0c0c");tremer(2);somDiabo()},1250);
  }}]);
}
''')
troca_fn('abrePainelDuelo', r'''
function abrePainelDuelo(){
  var D=DUELOS[R.fase],L=limitesDuelo(D),l=[mapaNoite(R.fase)];
  l.push('<span class="pn-meta"><b>'+D.rod+'</b> rodadas · bomba <b>'+L[0]+'</b>→'+L[L.length-1]+'</span>');
  if(D.forca)l.push(D.nome+' joga com <b>+'+Math.round(D.forca*100)+'%</b> nos pontos.');
  PAINEL_TEMA="t-azul";
  abrePainel(R.fase>=FASES?"Chefe final: "+D.nome:R.chefe?"Chefe: "+D.nome:"Duelo: "+D.nome,l,[{txt:"COMEÇAR DUELO",cb:abrirDuelo}]);
}
''')
troca_fn('passaFase', r'''
function passaFase(pts){
  if(R.estado!=="passou"){var nv=Math.max(0,nivelMaq(pts));R.gorjNv=nv;R.gorjCasa=GORJ_CASA[nv]+2*nivel("gorj");R.credProx=(R.credProx||0)+R.gorjCasa}
  R.estado="passou";salvaRun();
  var du=DUELOS[R.fase+1],gj=R.gorjCasa||0,et=etapa(R.fase);
  abrePainel(et.conf>=et.n?"Mesa "+et.mesa+" fechada":"Conferência "+et.conf+" ok",['<span class="pn-meta"><b>'+pts+'</b> de '+R.alvo+'</span>',
    gj?"Gorjeta da casa: <b>+"+gj+"</b> na próxima.":"",du?"Agora: duelo com <b>"+du.nome+"</b>.":""].filter(Boolean),
    [{txt:"CONTINUAR",cb:function(){if(!R)return;R.fase++;comecaFase(true)}}]);
}
''')
r1('''  abrePainel(venceu?"Noitada completa!":"Noitada encerrada",[
    novaOnca?'<b style="color:#e3b341">Novo personagem liberado: Onça-pintada!</b>':"",
    venceu?"Você fechou as 3 mesas e venceu os 4 duelos, até o Black Cat.":
      du?"Duelo com "+D.nome+": você <b>"+du.eu+" × "+du.ele+"</b> "+D.nome+"."+(du.bomba?" A bomba estourou na sua mão.":" "+D.nome+" terminou na frente."):
      etapaTxt(R.fase)+": "+pts+" pontos, faltaram "+(R.alvo-pts)+" para a meta de "+R.alvo+".",
    "Você chegou até: <b>"+melhorTxt(feitas)+"</b>. Melhor noitada: "+melhorTxt(melhor())+".",
    "Bônus: "+listaBonus()+".",
    '<b style="color:#c98a1a">Fichas nesta noitada: +'+(R.fichas||0)+'</b> (total '+lerSave().fichas+'). Gaste no Balcão do Black Cat, na tela de personagens.'].filter(Boolean),''',
   '''  abrePainel(venceu?"Noitada completa!":"Noitada encerrada",[
    novaOnca?'<b style="color:#e3b341">Onça-pintada liberada!</b>':"",
    venceu?'<span class="pn-meta">Você venceu o <b>Black Cat</b>!</span>':
      du?'<span class="pn-meta"><b>'+du.eu+'</b> × '+du.ele+'</span>'+(du.bomba?"A bomba estourou na sua mão.":D.nome+" venceu."):
      '<span class="pn-meta"><b>'+pts+'</b> de '+R.alvo+'</span>Faltaram '+(R.alvo-pts)+'.',
    "Chegou até: <b>"+melhorTxt(feitas)+"</b>",
    '<b style="color:#c98a1a">+'+(R.fichas||0)+' fichas</b> <span class="pn-pouco">(total '+lerSave().fichas+')</span>'].filter(Boolean),''')
r1('''  abrePainel("Segunda chance!",["O Black Cat dá mais uma rodada por conta da casa: "+etapaTxt(R.fase).replace("Duelo","o duelo").replace("Mesa","a mesa")+" recomeça do início.","Só vale uma vez por noitada."],''',
   '''  abrePainel("Segunda chance!",["Por conta da casa: "+(R.duelo?"o duelo":"a conferência")+" recomeça."],''')
# quem começa: sem a frase de explicação
r1('''<p class="qm-sub">Cada um rola um dado. O mais alto começa.</p>''', '')
open(p, 'w', encoding='utf-8').write(s); print('ok')
