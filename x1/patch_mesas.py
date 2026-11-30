#!/usr/bin/env python3
# Noitada em MESAS (pedido do Vinicius, 23/11/2026). Para o jogador a noitada vira 7 etapas:
# Mesa 1 → Duelo (Rival 1) → Mesa 2 → Duelo (Rival 2) → Mesa 3 → Chefe → Black Cat.
# Cada mesa é uma cartela inteira; as antigas "fases" de meta viram CONFERÊNCIAS dentro da mesa (a casa confere a conta).
# Por dentro nada muda (R.fase continua 1..15). Maldições: uma por mesa (mesas 2 e 3), valendo a cartela inteira.
# Roda no arquivo final (depois do integra e do patch_limpa).
p = '/home/claude/bozo/Matraqueado.html'
s = open(p, encoding='utf-8').read()
def r1(a, c, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, c)

CSS = ''''''
i = s.find('</style>'); s = s[:i] + CSS + s[i:]   # o primeiro </style> é o do jogo (o último fica dentro do X1)

JS = r'''
// ---------- noitada em mesas: nomes das etapas ----------
var DU_ORD=[5,10,14,15];
function etapa(f){
  if(DUELOS[f]){var j=DU_ORD.indexOf(f);return {duelo:true,j:j+1,nome:DUELOS[f].nome,curto:DUELOS[f].nome}}
  var m=f<6?1:f<11?2:3,i0=[1,6,11][m-1],n=m===3?3:4;
  return {duelo:false,mesa:m,conf:f-i0+1,n:n,curto:"Mesa "+m};
}
function etapaTxt(f){var e=etapa(f);return e.duelo?"Duelo com "+e.nome:"Mesa "+e.mesa+", conferência "+e.conf+" de "+e.n}
function melhorTxt(feitas){if(feitas>=FASES)return "noitada vencida";var e=etapa(feitas+1);return e.duelo?"duelo com "+e.nome:"Mesa "+e.mesa+" (conferência "+e.conf+")"}
function mapaNoite(f){   // as 7 paradas com ícones (arte em ui_arte.json, CSS do patch_ui)
  var paradas=[{f:[1,2,3,4],t:"Mesa 1",ic:"mesa1"},{f:[5],t:DUELOS[5].nome,ic:"duelo1"},{f:[6,7,8,9],t:"Mesa 2",ic:"mesa2"},{f:[10],t:DUELOS[10].nome,ic:"duelo2"},{f:[11,12,13],t:"Mesa 3",ic:"mesa3"},{f:[14],t:DUELOS[14].nome,ic:"chefe"},{f:[15],t:DUELOS[15].nome,ic:"gato"}];
  return '<span class="mapa" role="img" aria-label="Mapa da noitada">'+paradas.map(function(p,k){var ag=p.f.indexOf(f)>=0,ok=p.f[p.f.length-1]<f;
    return (k?'<b class="mp-seta"></b>':'')+'<i class="mp'+(ag?' ag':ok?' ok':'')+'" title="'+p.t+'" style="background-image:var(--mp-'+p.ic+')"></i>'}).join("")+'</span>';
}
'''
r1('// ganchos para os testes automáticos', JS + '// ganchos para os testes automáticos')

# ---- maldições: uma por mesa (2 e 3), a cartela inteira ----
r1('var COMP=0.6,EMB_PTS=2,FASE_MALD=3;', 'var COMP=0.6,EMB_PTS=2,FASE_MALD=6;') if 'var COMP=0.6,EMB_PTS=2,FASE_MALD=3;' in s else r1('FASE_MALD=3', 'FASE_MALD=6')
r1('''    return id!==R.maldAnt&&!(id==="casa"&&(R.k>9||!trancaveis().length))&&!(id==="pedagio"&&R.k<7);   // tranca precisa sobrar casa; pedágio só pesa em fase longa''',
   '''    return id!==R.maldUlt&&!(id==="casa"&&!trancaveis().length);   // uma por mesa; não repete a da mesa anterior''')
r1('''  R.maldAnt=R.mald||null;R.mald=R.duelo?null:sorteiaMald();
  var tv=trancaveis();R.maldCasa=R.mald==="casa"?tv[Math.floor(Math.random()*tv.length)]:null;''',
   '''  if(R.duelo){R.mald=null;R.maldCasa=null}
  else if(INI_BLOCO[R.fase]||(R.fase>=FASE_MALD&&R.maldMesa!==etapa(R.fase).mesa)){R.maldMesa=etapa(R.fase).mesa;R.mald=sorteiaMald();if(R.mald)R.maldUlt=R.mald;var tv=trancaveis();R.maldCasa=R.mald==="casa"?tv[Math.floor(Math.random()*tv.length)]:null}   // maldição da mesa
  if(R.mald==="casa"&&R.k>=10)R.maldCasa=null;   // a casa trancada abre na última conferência''')
r1('function custoMald(){var c=', 'function custoMald(){if(R.mald==="casa"&&!R.maldCasa)return 0;var c=')

# ---- placas e dicas ----
r1('''aria-label="Fase '+R.fase+', rodada '+Math.min((S.rod||0)+1,10)+' de 10 da cartela"><span class="selo">FASE '+R.fase+'</span>''',
   '''aria-label="Mesa '+etapa(R.fase).mesa+', rodada '+Math.min((S.rod||0)+1,10)+' de 10 da cartela"><span class="selo">MESA '+etapa(R.fase).mesa+'</span>''')
r1('b.textContent="FASE "+R.fase;b.disabled=true;', 'b.textContent="CONFERÊNCIA";b.disabled=true;')
r1('(pontosFase()>=R.alvo?"Meta batida! ":"Fim da fase: ")', '(pontosFase()>=R.alvo?"Meta batida! ":"Conferência: ")')

# ---- painel da conferência ----
r1('''  var m=R.mald&&MALD[R.mald],pp=persoPor(R.perso);''', '''  var m=R.mald&&MALD[R.mald],pp=persoPor(R.perso),et=etapa(R.fase),iniMesa=!!INI_BLOCO[R.fase];
  l.push(mapaNoite(R.fase));
  l.push(iniMesa?"Uma cartela inteira, do Ás ao General. A casa confere a sua conta <b>"+et.n+" vezes</b> no caminho.":"A mesma cartela continua.");
  l.push("Jogue até a <b>rodada "+R.k+"</b> da cartela. Na conferência, você precisa ter <b>"+R.alvo+" pontos</b> no total.");''')
r1('''    l.push('<b style="color:#a81c1f">Maldição: '+m.nome+'.</b> '+m.desc''', '''    l.push('<b style="color:#a81c1f">'+(iniMesa?'Maldição desta mesa: ':'A maldição continua: ')+m.nome+'.</b> '+m.desc''')
r1('''  abrePainel((R.chefe?"Chefe ":"Fase ")+R.fase,l,[{txt:"COMEÇAR",cb:function(){
    faixa("FASE "+R.fase,"");tremer(1);
    if(m)setTimeout(''', '''  l.splice(1,0,'<b>Conferência '+et.conf+' de '+et.n+'</b>');
  abrePainel("Mesa "+et.mesa,l,[{txt:iniMesa?"SENTAR NA MESA":"CONTINUAR",cb:function(){
    faixa(iniMesa?"MESA "+et.mesa:"CONFERÊNCIA "+et.conf,iniMesa?"":"até a rodada "+R.k);tremer(1);
    if(m&&iniMesa)setTimeout(''')

# ---- conferência superada ----
r1('''  abrePainel("Fase "+R.fase+" superada",["Você está com <b>"+pts+"</b> pontos no bloco (meta "+R.alvo+").",''',
   '''  var et=etapa(R.fase);
  abrePainel(et.conf>=et.n?"Mesa "+et.mesa+" fechada":"Conferência "+et.conf+" superada",["Você está com <b>"+pts+"</b> pontos na cartela (meta "+R.alvo+").",''')
r1('"Próxima fase: a mesma cartela, com a meta mais alta."', '"Próxima conferência: na rodada "+RODADAS[R.fase]+", com a meta mais alta."')
r1('[{txt:"PRÓXIMA FASE",cb:function(){if(!R)return;R.fase++;comecaFase(true)}}]', '[{txt:"CONTINUAR",cb:function(){if(!R)return;R.fase++;comecaFase(true)}}]')
r1('''$("sl-tit").textContent=(R.chefe?"Chefe ":"Fase ")+R.fase+" superada";''',
   '''$("sl-tit").textContent=(function(){var e=etapa(R.fase);return e.duelo?"Venceu "+e.nome+"!":e.conf>=e.n?"Mesa "+e.mesa+" fechada":"Conferência "+e.conf+" superada"})();''')

# ---- duelo ----
r1('''  abrePainel("Fase "+R.fase+" / "+FASES+(R.fase>=FASES?": chefe final":R.chefe?": chefe":": duelo"),l,''',
   '''  l.unshift(mapaNoite(R.fase));
  abrePainel(R.fase>=FASES?"Chefe final: "+D.nome:R.chefe?"Chefe: "+D.nome:"Duelo: "+D.nome,l,''')
r1('tag:"F"+R.fase,', 'tag:"D"+(DU_ORD.indexOf(R.fase)+1),')

# ---- fim da noitada ----
r1('"Você venceu as "+FASES+" fases e o chefe final."', '"Você fechou as 3 mesas e venceu os 4 duelos, até o Black Cat."')
r1('du?"Duelo da fase "+R.fase+": você <b>"', 'du?"Duelo com "+D.nome+": você <b>"')
r1('"Fase "+R.fase+": "+pts+" pontos, faltaram "', 'etapaTxt(R.fase)+": "+pts+" pontos, faltaram "')
r1('"Fases vencidas: <b>"+feitas+" de "+FASES+"</b>. Melhor noitada: "+melhor()+"."', '"Você chegou até: <b>"+melhorTxt(feitas)+"</b>. Melhor noitada: "+melhorTxt(melhor())+"."')
r1('''"O Black Cat dá mais uma rodada por conta da casa: a fase "+R.fase+" recomeça do início."''', '''"O Black Cat dá mais uma rodada por conta da casa: "+etapaTxt(R.fase).replace("Duelo","o duelo").replace("Mesa","a mesa")+" recomeça do início."''')
r1('"Já existe uma noitada salva (fase "+d.R.fase+")', '"Já existe uma noitada salva ("+etapaTxt(d.R.fase)+")')
r1('" fichas · melhor "+melhor()+"/"+FASES:"15 fases: metas, duelos e chefes"', '" fichas · melhor: "+melhorTxt(melhor()):"3 mesas e 4 duelos, até o Black Cat"')
r1('<small>15 fases: metas, duelos e chefes</small>', '<small>3 mesas e 4 duelos, até o Black Cat</small>')
r1("'<span>Melhor: <b>'+melhor()+' de '+FASES+'</b></span>", "'<span>Melhor: <b>'+melhorTxt(melhor())+'</b></span>")
r1("'<span>Fases vencidas: <b>'+st.fases+'</b></span>", "'<span>Conferências e duelos: <b>'+st.fases+'</b></span>")

# ---- textos com "fase" ----
T = [
 ('Rolamento extra da fase', 'Rolamento extra da conferência', 2),
 ('(uma vez por fase)', '(uma vez por conferência)', 2),
 ('Uma vez por fase, ganha +1 lance', 'Uma vez por conferência, ganha +1 lance', 1),
 ('% nos pontos da fase."', '% nos pontos."', 3),
 ('dá +5 pontos na fase."', 'dá +5 pontos."', 1),
 ('pontos na próxima fase."', 'pontos na próxima conferência."', 3),
 ('pontos</b> na próxima fase."', 'pontos</b> na próxima conferência."', 1),
 ('Os pontos feitos nesta fase valem 15% a menos.', 'Os pontos feitos em cada conferência desta mesa valem 15% a menos.', 1),
 ('Uma casa da cartela fica trancada nesta fase.', 'Uma casa da cartela fica trancada até a última conferência da mesa.', 1),
 ('Cada casa riscada tira 10 pontos da fase.', 'Cada casa riscada tira 10 pontos.', 1),
 ('Jogadas de boca não valem bônus nesta fase.', 'Jogadas de boca não valem bônus nesta mesa.', 1),
 ('Vencer a fase dá uma opção a mais na caça-níquel.', 'Cada conferência vencida dá uma opção a mais na caça-níquel.', 1),
 ('três a cada fase vencida', 'três a cada conferência vencida', 1),
 ('Já usada nesta fase.', 'Já usada nesta conferência.', 1),
 ('Já usado nesta fase.', 'Já usado nesta conferência.', None),
 ('Uma vez por fase de meta, rola de novo', 'Uma vez por conferência, rola de novo', 1),
 ('Nas fases com maldição, o desconto na meta é o dobro.', 'Nas mesas com maldição, o desconto na meta é o dobro.', 1),
 ('Vença o duelo da fase 10 para liberar.', 'Vença o duelo contra o '+'"+DUELOS[10].nome+"'+' para liberar.', 0),
 ('perdeu uma fase ou duelo?', 'perdeu uma conferência ou duelo?', 1),
 ('As suas relíquias também valem no duelo.', 'As suas bênçãos também valem no duelo.', None),
 ('As suas relíquias valem no duelo.', 'As suas bênçãos valem no duelo.', None),
 ('Os adversários das últimas fases jogam', 'Os adversários do Rival 2 em diante jogam', 1),
]
for a, c, n in T:
    if n == 0: continue
    if n is None: s = s.replace(a, c); continue
    r1(a, c, n)
r1('trava:"Vença o duelo da fase 10 para liberar."', 'trava:"Vença o duelo da Mesa 2 (Rival 2) para liberar."')

# ---- regras ----
a = s.index('<li>Uma noite no KAT4 House em 15 fases'); b = s.index('<li><b>Jogo da velha:</b>', a)
s = s[:a] + ('<li>Uma noite no KAT4 House em 7 etapas: <b>Mesa 1</b>, duelo com o Rival 1, <b>Mesa 2</b>, duelo com o Rival 2, <b>Mesa 3</b>, o Chefe e o <b>Black Cat</b>.</li>'
 '<li><b>Mesas:</b> cada mesa é uma cartela inteira, do Ás ao General. No caminho, a casa confere a sua conta (4 conferências nas mesas 1 e 2, 3 na mesa 3): '
 'em cada uma você precisa ter o total pedido. Ficou abaixo, a noitada acaba.</li>'
 '<li><b>Caça-níquel:</b> na 2ª e na última conferência de cada mesa e depois de cada duelo vencido. Bateu a meta: máquina de <b>bronze</b>. Passou 20% da meta: <b>prata</b> (mais raras). '
 'Passou 40%: <b>ouro</b> (muito mais raras e lendárias). Prata e ouro contam só os pontos feitos desde a conferência anterior. No duelo, vitória dá bronze e a bomba estourando no rival dá prata. '
 'Nas outras conferências, a casa dá uma gorjeta para a próxima: +3 (bronze), +5 (prata) ou +10 (ouro).</li>') + s[b:]
a = s.index('<li><b>Maldições:</b> da fase 3 em diante'); b = s.index('</li>', a) + 5
s = s[:a] + '<li><b>Maldições:</b> as mesas 2 e 3 trazem uma maldição cada, que vale a cartela inteira (toque na placa vermelha para ler). A meta fica um pouco menor e cada conferência vencida dá uma opção a mais na caça-níquel.</li>' + s[b:]

open(p, 'w', encoding='utf-8').write(s); print('ok')
