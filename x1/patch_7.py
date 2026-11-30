#!/usr/bin/env python3
# Noitada simplificada em 7 etapas (pedido do Vinicius, 23/11/2026): Mesa 1 → Rival 1 → Mesa 2 → Rival 2 → Mesa 3 → Chefe 1 → Black Cat.
# Cada mesa é UMA fase: cartela inteira (10 rodadas), uma meta só, e depois a caça-níquel. Maldição nas mesas 2 e 3.
# Balanceamento pela simulação simrun7.js (3000 noitadas, sem Balcão e sem vantagem de personagem):
#   adversários sem bônus de pontos, só inteligência (erro/pensa) e poderes. Médio: Mesa1 90% · Rival1 64% · Mesa2 71% · Rival2 67% ·
#   Mesa3 55% · Chefe 81% · Black Cat 84% → vence 10%; forte 18%; fraco 8%.
# Roda no arquivo final, depois do patch_curto.
p = '/home/claude/bozo/Matraqueado.html'
s = open(p, encoding='utf-8').read()
def r1(a, c, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, c)
def troca_fn(nome, novo):
    global s
    a = s.index('function ' + nome + '('); b = s.index('\n}\n', a) + 3
    s = s[:a] + novo.strip('\n') + '\n' + s[b:]

# ---- estrutura ----
r1('var FASES=15,', 'var FASES=7,')
r1('var INI_BLOCO={1:1,6:1,11:1},SLOT_FASES={2:1,4:1,7:1,9:1,12:1,13:1};', 'var INI_BLOCO={1:1,3:1,5:1},SLOT_FASES={1:1,3:1,5:1};')
import re
s, n = re.subn(r'var RODADAS=\[[^\]]*\];', 'var RODADAS=[10,0,10,0,10,0,0];', s); assert n == 1
r1('var CHEFES={14:1,15:1};', 'var CHEFES={6:1,7:1};')
a = s.index('var DUELOS={5:'); b = s.index('};', a) + 2
s = s[:a] + '''var DUELOS={2:{look:0,nome:"Rival 1",rod:10,l0:70,pensa:0,erro:.75,forca:0},   // 23/11/2026: dificuldade só pela inteligência (erro = jogadas de iniciante)
            4:{look:2,nome:"Rival 2",rod:10,l0:60,pensa:1,erro:.25,forca:0},
            6:{look:1,nome:"Chefe 1",rod:10,l0:55,pensa:1,erro:.1,forca:0},
            7:{look:4,nome:"Black Cat",rod:10,l0:50,pensa:1,erro:0,forca:0}};''' + s[b:]
s, n = re.subn(r'var AJ_META=\[[^\]]*\];', 'var AJ_META=[1,1,1,1,1,1,1],META_MESA=[.73,.75,.84];   // fração do esperado de um jogador perfeito, por mesa (simrun7)', s); assert n == 1
r1('var f=F1+(F10-F1)*(R.fase-1)/(FASES-1),', 'var f=META_MESA[(R.fase-1)>>1]||.7,')
r1('FASE_MALD=6', 'FASE_MALD=3')

# ---- maldição Casa trancada: até a rodada 8 (a cartela inteira não fecharia) ----
r1('  if(R.mald==="casa"&&R.k>=10)R.maldCasa=null;   // a casa trancada abre na última conferência\n', '')
r1('tranca=R&&R.mald==="casa"?R.maldCasa:null', 'tranca=R&&R.mald==="casa"&&(S.rod||0)<8?R.maldCasa:null')
r1('if(R&&R.mald==="casa"&&id===R.maldCasa)return;', 'if(R&&R.mald==="casa"&&id===R.maldCasa&&(S.rod||0)<8)return;')
r1('Uma casa da cartela fica trancada até a última conferência da mesa.', 'Uma casa da cartela fica trancada até a rodada 8.')
r1('casa:"casa trancada"', 'casa:"casa trancada até a rodada 8"')
r1('+" trancada";return', '+" trancada até a rodada 8";return')

# ---- etapas, mapa ----
r1('var DU_ORD=[5,10,14,15];', 'var DU_ORD=[2,4,6,7];')
troca_fn('etapa', '''
function etapa(f){
  if(DUELOS[f]){var j=DU_ORD.indexOf(f);return {duelo:true,j:j+1,nome:DUELOS[f].nome,curto:DUELOS[f].nome}}
  var m=(f+1)>>1;return {duelo:false,mesa:m,conf:1,n:1,curto:"Mesa "+m};
}''')
s, n = re.subn(r'function etapaTxt\(f\)\{[^\n]*\n', 'function etapaTxt(f){var e=etapa(f);return e.duelo?"Duelo com "+e.nome:"Mesa "+e.mesa}\n', s); assert n == 1
s, n = re.subn(r'function melhorTxt\(feitas\)\{[^\n]*\n', 'function melhorTxt(feitas){if(feitas>=FASES)return "noitada vencida";var e=etapa(feitas+1);return e.duelo?"duelo com "+e.nome:"Mesa "+e.mesa}\n', s); assert n == 1
r1('var paradas=[{f:[1,2,3,4],t:"Mesa 1",ic:"mesa1"},{f:[5],t:DUELOS[5].nome,ic:"duelo1"},{f:[6,7,8,9],t:"Mesa 2",ic:"mesa2"},{f:[10],t:DUELOS[10].nome,ic:"duelo2"},{f:[11,12,13],t:"Mesa 3",ic:"mesa3"},{f:[14],t:DUELOS[14].nome,ic:"chefe"},{f:[15],t:DUELOS[15].nome,ic:"gato"}];',
   'var paradas=[{f:[1],t:"Mesa 1",ic:"mesa1"},{f:[2],t:DUELOS[2].nome,ic:"duelo1"},{f:[3],t:"Mesa 2",ic:"mesa2"},{f:[4],t:DUELOS[4].nome,ic:"duelo2"},{f:[5],t:"Mesa 3",ic:"mesa3"},{f:[6],t:DUELOS[6].nome,ic:"chefe"},{f:[7],t:DUELOS[7].nome,ic:"gato"}];')

# ---- painéis ----
r1('''  l.push('<span class="pn-meta"><b>'+R.alvo+'</b> pontos até a rodada <b>'+R.k+'</b></span>');''',
   '''  l.push('<span class="pn-meta">Meta: <b>'+R.alvo+'</b> pontos</span>');''')
r1('abrePainel("Mesa "+et.mesa+(iniMesa?"":" · "+et.conf+"/"+et.n),l,', 'abrePainel("Mesa "+et.mesa,l,')
r1('pensa:D.pensa,forca:D.forca,', 'pensa:D.pensa,forca:D.forca,erro:D.erro,')
r1("if(D.forca)l.push(D.nome+' joga com", "if(D.forca>0)l.push(D.nome+' joga com")
r1("(CFG.forca?'<li>'+nomeR()+' joga com", "(CFG.forca>0?'<li>'+nomeR()+' joga com")
r1('t="Noitada · "+(DUELOS[r.fase]?"duelo, fase ":"fase ")+r.fase+" de "+FASES', 't="Noitada · "+etapaTxt(r.fase)')

# ---- personagens, fichas e balcão ----
r1('if(res.vence&&R.fase===10&&persoLibera("lobo"))', 'if(res.vence&&R.fase===4&&persoLibera("lobo"))')
r1('if(R.fichaFase!==R.fase){R.fichaFase=R.fase;ganhaFichas(1);contaSt("fases")}', 'if(R.fichaFase!==R.fase){R.fichaFase=R.fase;ganhaFichas(3);contaSt("fases")}   // mesa vencida: 3 fichas')
r1('{id:"gorj",nome:"Gorjeta maior",preco:[4,8,12],desc:function(n){return n?"A gorjeta da casa dá +"+(2*n)+" pontos a mais.":"+2 pontos na gorjeta da casa por nível."}}',
   '{id:"gorj",nome:"Couvert da casa",preco:[4,8,12],desc:function(n){return n?"Cada mesa começa com +"+(3*n)+" pontos.":"Cada mesa começa com +3 pontos por nível."}}')
r1('R.cred=novo?R.credProx:(R.cred||0)+R.credProx;R.credProx=0;', 'R.cred=novo?R.credProx:(R.cred||0)+R.credProx;R.credProx=0;if(novo&&!R.duelo)R.cred+=3*nivel("gorj");   // balcão: couvert')
r1("'<span>Conferências e duelos: <b>'", "'<span>Mesas e duelos: <b>'")

# ---- save: run nova e recorde nova (a estrutura mudou) ----
r1('R={v:3,', 'R={v:4,', 2)
r1('d.R.v===3', 'd.R.v===4')
r1('general5-surv-melhor', 'matraq-melhor-v7', 3)

# ---- textos ----
T = [
 ('Rolamento extra da conferência', 'Rolamento extra da mesa', 2),
 ('(uma vez por conferência)', '(uma vez por mesa)', 2),
 ('Uma vez por conferência, ganha +1 lance', 'Uma vez por mesa, ganha +1 lance', 1),
 ('Uma vez por conferência, rola de novo', 'Uma vez por mesa, rola de novo', 1),
 ('Já usada nesta conferência.', 'Já usada nesta mesa.', 1),
 ('Já usado nesta conferência.', 'Já usado nesta mesa.', None),
 ('pontos na próxima conferência."', 'pontos na próxima mesa."', 3),
 ('Os pontos feitos em cada conferência desta mesa valem 15% a menos.', 'Os pontos desta mesa valem 15% a menos.', 1),
 ('Cada conferência vencida dá uma opção a mais na caça-níquel.', 'Vencer a mesa dá uma opção a mais na caça-níquel.', 1),
 ('três a cada conferência vencida', 'três a cada mesa e duelo vencidos', 1),
 ('perdeu uma conferência ou duelo?', 'perdeu uma mesa ou duelo?', 1),
 ('(R.duelo?"o duelo":"a conferência")', '(R.duelo?"o duelo":"a mesa")', 1),
]
for a, c, n in T:
    if n is None: s = s.replace(a, c); continue
    r1(a, c, n)

# ---- regras ----
a = s.index('<li>Uma noite no KAT4 House em 7 etapas'); b = s.index('<li><b>Jogo da velha:</b>', a)
s = s[:a] + ('<li>Uma noite no KAT4 House em 7 etapas: <b>Mesa 1</b>, duelo com o Rival 1, <b>Mesa 2</b>, duelo com o Rival 2, <b>Mesa 3</b>, o Chefe e o <b>Black Cat</b>.</li>'
 '<li><b>Mesas:</b> uma cartela inteira, do Ás ao General, com uma meta. Bateu a meta, vem a caça-níquel; ficou abaixo, a noitada acaba.</li>'
 '<li><b>Caça-níquel:</b> depois de cada mesa e de cada duelo vencido. Bateu a meta: máquina de <b>bronze</b>. Passou 20%: <b>prata</b>. Passou 40%: <b>ouro</b>. No duelo, vitória dá bronze e a bomba estourando no rival dá prata.</li>') + s[b:]
a = s.index('<li><b>Maldições:</b>'); b = s.index('</li>', a) + 5
s = s[:a] + '<li><b>Maldições:</b> as mesas 2 e 3 trazem uma maldição cada (toque na placa vermelha para ler). A meta fica um pouco menor e vencer dá uma opção a mais na caça-níquel.</li>' + s[b:]

open(p, 'w', encoding='utf-8').write(s); print('ok')
