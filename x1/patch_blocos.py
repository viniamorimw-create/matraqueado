#!/usr/bin/env python3
# Modo Noitada em 15 fases e 3 blocos (nov/2026):
#  - duelos nas fases 5 (Rival 1), 10 (Rival 2), 14 (Chefe 1) e 15 (Chefe final)
#  - metas em blocos: 1-4, 6-9 e 11-13. A cartela atravessa o bloco (3/3/2/2 e 4/3/3 rodadas) e a meta é acumulada
#  - jogo da velha: cada linha da grade 3x3 com as três casas pontuadas vale +10 na hora (só na Noitada)
#  - sai o embalo e o "avançar agora"; caça-níquel só nas fases 2, 4, 7, 9, 12 e 13 (e depois dos duelos)
# Roda depois de patch_reliq_host.py, sobre Matraqueado-antes-x1.html.
p = '/home/claude/bozo/Matraqueado-antes-x1.html'
s = open(p, encoding='utf-8').read()

def r1(a, c, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:100])
    s = s.replace(a, c)

# ---------- estrutura ----------
r1('var FASES=10,TAXA=0.7,', 'var FASES=15,TAXA=1,')   # nov/2026: a meta acompanha 100% do valor das bênçãos (antes 70%)
r1('var RODADAS=[3,4,4,5,6,7,8,9,10,10];          // rodadas de cada fase: começa curto e cresce com a dificuldade\nvar CHEFES={5:1,10:1};',
   '''// a cartela atravessa o bloco: RODADAS = rodadas acumuladas do bloco ao fim de cada fase (0 nas fases de duelo)
var RODADAS=[3,6,8,10,0,3,6,8,10,0,4,7,10,0,0];
var INI_BLOCO={1:1,6:1,11:1},SLOT_FASES={2:1,4:1,7:1,9:1,12:1,13:1};
var CHEFES={14:1,15:1};
// jogo da velha: linhas da grade 3x3 (posições de ORDEM). VELHA = pontos por linha; LIN_ESP = linhas que um bom jogador
// fecha em média até a rodada k (simulação com o cérebro do X1, sem mirar nas linhas)
var VELHA=10,LINHAS=[[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7,9],[2,5,8],[0,4,8],[2,4,6]];   // a coluna do meio (Full, Seguida, Quadrada) também exige o General
var LIN_ESP=[0,0,0,.001,.003,.008,.022,.047,.091,.144];   // com a regra do valor máximo (quase só a coluna do meio sai)
// a casa só conta para a velha com o valor máximo: casa de número com os 5 dados naquela face; Full, Seguida e Quadrada valem se pontuarem
function casaCheia(id,d,p){if(!(p>0))return false;var n=+(/^u(\d)$/.exec(id)||[])[1];return n?d.filter(function(v){return v===n}).length===5:true}
function linhasDe(ch,ord){return LINHAS.filter(function(l){return l.every(function(k){return ch[ord[k]]})})}
function velhaGanho(ch,id){   // linhas que a casa id acabou de fechar
  var k=ORDEM.indexOf(id);if(k<0||!ch[id])return 0;
  return LINHAS.filter(function(l){return l.indexOf(k)>=0&&l.every(function(j){return ch[ORDEM[j]]})}).length*VELHA;
}''')
r1('''var DUELOS={4:{look:0,nome:"Rival 1",rod:6,l0:60,pensa:0,forca:0},
            5:{look:1,nome:"Chefe 1",rod:6,l0:60,pensa:1,forca:.1},
            8:{look:2,nome:"Rival 2",rod:8,l0:60,pensa:1,forca:.2},
            9:{look:3,nome:"Rival 3",rod:8,l0:60,pensa:.5,forca:.3},
            10:{look:4,nome:"Chefe final",rod:10,l0:50,pensa:1,forca:.45}};''',
   '''var DUELOS={5:{look:0,nome:"Rival 1",rod:6,l0:60,pensa:0,forca:0},
            10:{look:2,nome:"Rival 2",rod:8,l0:60,pensa:1,forca:.3},
            14:{look:1,nome:"Chefe 1",rod:8,l0:55,pensa:1,forca:.35},
            15:{look:4,nome:"Black Cat",rod:10,l0:50,pensa:1,forca:.5}};''')

# ---------- meta acumulada do bloco ----------
r1('var AJ_META=[1.2, 1.14, 1, 1, 1, 1, 1, 1, 1, 1.08];',
   'var AJ_META=[1,1.1,1.1,1.1, 1, .85,1,1,1.1, 1, .85,1,1.05, 1,1];   // nov/2026: início de bloco mais leve (3-4 rodadas de cartela vazia), fim de bloco mais duro')
r1('''function calcMeta(){
  var k=R.k-1,f=F1+(F10-F1)*(R.fase-1)/(FASES-1),m=f*E3[k]+TAXA*poder();
  if(R.chefe){var l=3+(M&&M.lance?1:0);m*=EL[l-1][k]/EL[l][k]}
  m*=1-COMP*custoMald();''',
   '''function kAnt(){return INI_BLOCO[R.fase]?0:RODADAS[R.fase-2]}   // rodadas do bloco já jogadas antes desta fase
function espBloco(n){return n>0?E3[n-1]+VELHA*LIN_ESP[n-1]:0}
function calcMeta(){   // meta = total do bloco ao fim desta fase; a maldição só pesa nos pontos esperados desta fase
  var f=F1+(F10-F1)*(R.fase-1)/(FASES-1),m=f*espBloco(R.k)+TAXA*poder();
  m-=COMP*custoMald()*f*(espBloco(R.k)-espBloco(kAnt()));''')
r1('function custoMald(){var c=R.mald&&MALD[R.mald]?MALD[R.mald].custo:0;return typeof c==="number"?c:c[R.k-1]}',
   'function custoMald(){var c=R.mald&&MALD[R.mald]?MALD[R.mald].custo:0;return typeof c==="number"?c:c[Math.max(0,R.k-kAnt()-1)]}')
r1('''function pontosFase(){
  var t=total(S.scores[0])+(S.extraPts||0);
  var f=1+((M&&M.gor)||0);
  if(R&&R.mald==="imposto")f*=.85;               // maldição Imposto
  if(f!==1)t=Math.round(t*f);
  return t+(R?R.cred:0);
}''',
   '''function brutoFase(){var t=total(S.scores[0])+(S.extraPts||0),f=1+((M&&M.gor)||0);return f!==1?Math.round(t*f):t}
function pontosFase(){
  var t=brutoFase();
  if(R&&R.mald==="imposto"&&R.base!=null&&t>R.base)t=R.base+Math.round((t-R.base)*.85);   // maldição Imposto: só o que entra nesta fase
  return t+(S.velha||0)+(R?R.cred:0);
}''')
r1('imposto:{nome:"Imposto",curto:"IMPOSTO",desc:"Os pontos da fase valem 15% a menos.",custo:.15},',
   'imposto:{nome:"Imposto",curto:"IMPOSTO",desc:"Os pontos feitos nesta fase valem 15% a menos.",custo:.15},')
# casa trancada: só entre as casas ainda livres do bloco
r1('''    return id!==R.maldAnt&&!(id==="casa"&&R.k>9)&&!(id==="pedagio"&&R.k<7);''',
   '''    return id!==R.maldAnt&&!(id==="casa"&&(R.k>9||!trancaveis().length))&&!(id==="pedagio"&&R.k<7);''')
r1('var CASAS_TRANCA=["u6","u5","quadra","seq","full"];',
   'var CASAS_TRANCA=["u6","u5","quadra","seq","full"];\nfunction trancaveis(){return CASAS_TRANCA.filter(function(id){return !S||S.scores[0][id]==null})}')

# ---------- início de fase: a cartela continua dentro do bloco ----------
r1('''  R={v:2,fase:1,''', '''  R={v:3,fase:1,''')
r1('''function comecaFase(mostra){
  R.chefe=!!CHEFES[R.fase];R.k=RODADAS[R.fase-1];R.duelo=DUELOS[R.fase]?{res:null}:null;
  R.maldAnt=R.mald||null;R.mald=R.duelo?null:sorteiaMald();R.maldCasa=R.mald==="casa"?CASAS_TRANCA[Math.floor(Math.random()*CASAS_TRANCA.length)]:null;
  R.alvo=calcMeta();R.cred=R.credProx;R.credProx=0;R.rext=false;R.cedo=false;R.estado=R.duelo?"duelo":"jogando";R.slot=null;
  S=novoEstado(1,[]);vendo=0;modoItem=-1;''',
   '''function comecaFase(mostra){
  R.chefe=!!CHEFES[R.fase];R.k=RODADAS[R.fase-1];R.duelo=DUELOS[R.fase]?{res:null}:null;
  var novo=!S||R.duelo||INI_BLOCO[R.fase];
  if(novo)S=novoEstado(1,[]);
  else{S.fim=false;S.vez=0;S.boca=false;S.guardado=[false,false,false,false,false];S.jogadas=0;S.extra=0;S.carta=null}
  R.maldAnt=R.mald||null;R.mald=R.duelo?null:sorteiaMald();
  var tv=trancaveis();R.maldCasa=R.mald==="casa"?tv[Math.floor(Math.random()*tv.length)]:null;
  R.cred=novo?R.credProx:(R.cred||0)+R.credProx;R.credProx=0;R.base=R.duelo?null:brutoFase();
  R.alvo=R.duelo?0:calcMeta();R.rext=false;R.cedo=false;R.estado=R.duelo?"duelo":"jogando";R.slot=null;
  vendo=0;modoItem=-1;''')
r1('function lerRun(){try{var d=JSON.parse(localStorage.getItem("general5-run-v2"));return d&&d.R&&d.R.v===2&&',
   'function lerRun(){try{var d=JSON.parse(localStorage.getItem("general5-run-v2"));return d&&d.R&&d.R.v===3&&')

# ---------- painel da fase ----------
r1('''  var l=["Meta: <b>"+R.alvo+" pontos</b> em <b>"+R.k+" rodadas</b>."];
  if(R.chefe)l.push("<b>Chefe:</b> 1 lance a menos por rodada, com a meta reduzida na proporção.");
  if(R.cred>0)l.push("Você começa com <b>+"+R.cred+" pontos</b> da caça-níquel.");
  if(R.fase===1){
    l.push("Bateu a meta, o botão AVANÇAR libera: avance na hora ou siga jogando. Passar com folga turbina a caça-níquel. Errou a meta, a noitada acaba. São "+FASES+" fases: metas e duelos.");
    l.push("<b>Embalo:</b> da 3ª casa pontuada seguida em diante, cada anotação rende +"+EMB_PTS+" pontos. Riscar apaga o embalo.");
  }''',
   '''  var ka=kAnt(),nr=R.k-ka,fb=faseDoBloco();
  var l=["<b>Bloco "+fb.b+"</b>, fase "+fb.i+" de "+fb.n+": jogue <b>"+nr+" rodada"+(nr>1?"s":"")+"</b> e chegue a <b>"+R.alvo+" pontos</b> no total do bloco."];
  if(ka)l.push("A cartela continua a mesma do bloco: você está com <b>"+pontosFase()+"</b> pontos e "+(10-ka)+" casas livres.");
  else if(R.cred>0)l.push("Você começa com <b>+"+R.cred+" pontos</b> da caça-níquel.");
  if(R.fase===1){
    l.push("A cartela atravessa o bloco: as casas que você usa agora não voltam nas próximas fases. Ficou abaixo da meta no fim de uma fase, a noitada acaba. São "+FASES+" fases: 3 blocos de metas e 4 duelos.");
    l.push("<b>Jogo da velha:</b> três casas em linha (de pé, deitada ou na diagonal) com o <b>valor máximo</b> valem <b>+"+VELHA+"</b>. Máximo: casa de número com os 5 dados iguais (Ás 5, Sena 30); Full, Seguida e Quadrada valem se pontuarem, mas a coluna do meio só fecha com o General também. As casas que contam ficam com borda vermelha.");
  }''')
r1('''    faixa(R.chefe?"CHEFE":"FASE "+R.fase,"meta "+R.alvo+" em "+R.k+" rodadas");tremer(1);''',
   '''    faixa("FASE "+R.fase,"meta "+R.alvo+" até a rodada "+R.k);tremer(1);''')
r1('''var cenaN=false;''', '''function faseDoBloco(){var b=R.fase<6?1:R.fase<11?2:3,i0=b===1?1:b===2?6:11,n=b===3?3:4;return {b:b,i:R.fase-i0+1,n:n}}
var cenaN=false;''')

# ---------- fim de fase: caça-níquel só nas fases-chave ----------
r1('''    if(pts<R.alvo)encerraRun(false,pts);
    else if(R.fase>=FASES)encerraRun(true,pts);
    else abrirSlot(false);
  },600);''',
   '''    if(pts<R.alvo)encerraRun(false,pts);
    else if(R.fase>=FASES)encerraRun(true,pts);
    else if(SLOT_FASES[R.fase])abrirSlot(false);
    else passaFase(pts);
  },600);
}
function passaFase(pts){
  R.estado="passou";salvaRun();
  var prox=R.fase+1,du=DUELOS[prox];
  abrePainel("Fase "+R.fase+" superada",["Você está com <b>"+pts+"</b> pontos no bloco (meta "+R.alvo+").",
    du?"Agora a cartela fecha e vem o duelo contra <b>"+du.nome+"</b>.":"Próxima fase: a mesma cartela, com a meta mais alta."],
    [{txt:"PRÓXIMA FASE",cb:function(){if(!R)return;R.fase++;comecaFase(true)}}]);''')

# ---------- tirar o embalo e o avançar ----------
r1('''  if(R){
    if(sc[id]>0){S.emb=(S.emb||0)+1;if(S.emb>=3){embGanho=EMB_PTS;S.extraPts=(S.extraPts||0)+EMB_PTS}}   // Embalo
    else{S.emb=0;if(R.mald==="pedagio")S.extraPts=(S.extraPts||0)-10}                                    // maldição Pedágio
  }''',
   '''  if(R){
    if(sc[id]===0&&R.mald==="pedagio")S.extraPts=(S.extraPts||0)-10;   // maldição Pedágio
    S.cheia=S.cheia||{};if(casaCheia(id,antigos,sc[id]))S.cheia[id]=true;embGanho=velhaGanho(S.cheia,id);if(embGanho)S.velha=(S.velha||0)+embGanho;   // jogo da velha
  }''')
r1('''    else if(R&&S.emb===3)faixa("EMBALO!","+"+EMB_PTS+" por anotação");\n''', '')
r1('''    if(emb)setTimeout(function(){pop(o.x,o.y-30,"+"+emb+" embalo","f")},220);''',
   '''    if(emb)setTimeout(function(){pop(o.x,o.y-34,"+"+emb+" VELHA!","g");faixa("VELHA!","+"+emb+" pela linha","o");clarao("#a81720");chuva(["#a81720","#ff252d","#fff6dc"],50)},420);''')
r1('''    if((S.emb||0)>=2)p+='<div class="placa emb px'+(S.emb>=3?' fogo':'')+'"><span>Embalo</span><b>×'+S.emb+'</b></div>';\n''', '')
r1('  fogoLiga(!!R&&!S.fim&&(S.emb||0)>=3);', '  fogoLiga(false);')
r1('  av.hidden=!(R&&!S.fim&&!rolando&&pontosFase()>=R.alvo);   // meta batida: libera o AVANÇAR',
   '  av.hidden=true;   // a cartela atravessa o bloco: não dá para encerrar a fase antes')
r1('''faixa("META BATIDA!",S.fim?"":"pode avançar","o")''', '''faixa("META BATIDA!","","o")''')
r1('''  else if(R.estado==="duelo")abrePainelDuelo();''', '''  else if(R.estado==="duelo")abrePainelDuelo();
  else if(R.estado==="passou")passaFase(pontosFase());''')

# ---------- desenho das linhas da velha na cartela ----------
r1('''  $("tabela").innerHTML=h;
  sincTotal();''', '''  $("tabela").innerHTML=h;
  if(R)riscaVelha($("tabela").querySelector(".bozo"),S.cheia||{});
  sincTotal();''')
r1('function textoFim(){', '''function riscaVelha(bz,sc){   // traço de pincel vermelho por cima das linhas feitas (como o jogo da velha no giz)
  Array.prototype.forEach.call(bz.children,function(el,k){if(k<10&&sc[ORDEM[k]])el.classList.add("cheia")});
  var ls=linhasDe(sc,ORDEM);if(!bz||!ls.length)return;
  var r=bz.getBoundingClientRect(),cs=bz.children,h='';if(!r.width)return;
  ls.forEach(function(l,n){
    var a=cs[l[0]].getBoundingClientRect(),b=cs[l[l.length-1]].getBoundingClientRect();
    var x1=a.left+a.width/2-r.left,y1=a.top+a.height/2-r.top,x2=b.left+b.width/2-r.left,y2=b.top+b.height/2-r.top,dx=(x2-x1)*.12,dy=(y2-y1)*.12;
    h+='<line x1="'+(x1-dx)+'" y1="'+(y1-dy)+'" x2="'+(x2+dx)+'" y2="'+(y2+dy)+'"/>';
  });
  bz.insertAdjacentHTML("beforeend",'<svg class="velha" width="'+r.width+'" height="'+r.height+'" aria-hidden="true">'+h+'</svg>');
}
window.addEventListener("resize",function(){if(R&&S&&!$("tabela").hidden)desenhaTabela()});
function textoFim(){''')
r1('.bozo{display:grid;', '.velha{position:absolute;left:0;top:0;pointer-events:none;overflow:visible}\n.velha line{stroke:rgba(168,23,32,.8);stroke-width:9;stroke-linecap:round}\n.casa.cheia{box-shadow:inset 0 0 0 3px rgba(168,23,32,.55)}\n.bozo{position:relative;display:grid;')

# ---------- duelo: a velha vale para os dois ----------
r1('''    lances:3+(M&&M.lance?1:0),''', '''    lances:3+(M&&M.lance?1:0),velha:VELHA,''')

# ---------- textos ----------
r1('''        <li>Uma noite no KAT4 House em 10 fases. As fases 1, 2, 3, 6 e 7 têm uma meta de pontos; as fases 4, 8 e 9 são duelos, e as fases 5 e 10 são os chefes, também em duelo.</li>
        <li><b>Meta:</b> bateu, escolhe 1 bônus na caça-níquel. Errou, a noitada acaba.</li>''',
   '''        <li>Uma noite no KAT4 House em 15 fases: 3 blocos de metas (fases 1 a 4, 6 a 9 e 11 a 13) e 4 duelos (fases 5 e 10 contra rivais, 14 e 15 contra os chefes).</li>
        <li><b>Blocos:</b> a mesma cartela atravessa o bloco inteiro; cada fase joga algumas rodadas nela. A meta é o total do bloco ao fim da fase. Ficou abaixo, a noitada acaba.</li>
        <li><b>Caça-níquel:</b> no meio e no fim de cada bloco (fases 2, 4, 7, 9, 12 e 13) e depois de cada duelo vencido.</li>
        <li><b>Jogo da velha:</b> três casas em linha na grade (de pé, deitada ou diagonal) com o valor máximo valem +10. Máximo: casa de número com os 5 dados iguais (Ás 5, Sena 30); Full, Seguida e Quadrada valem se pontuarem; a coluna do meio só fecha com o General também. Vale também nos duelos, para você e para o adversário.</li>''')
r1('''        <li><b>Embalo:</b> a partir da 3ª casa pontuada seguida, cada anotação rende +2 pontos. Riscar apaga o embalo.</li>\n''', '')
r1('''<b>MODO NOITADA</b>Uma noite no bar em 10 fases. Algumas pedem uma meta de pontos; outras são duelos contra os frequentadores, com uma bomba que explode em quem fica muito para trás. Cada fase vencida dá um bônus na caça-níquel.''',
   '''<b>MODO NOITADA</b>Uma noite no bar em 15 fases. Blocos de metas numa cartela que atravessa várias fases, com jogo da velha valendo pontos, e duelos contra os frequentadores, com uma bomba que explode em quem fica muito para trás. Bônus na caça-níquel pelo caminho.''')

r1('MODO NOITADA<small>10 fases: metas, duelos e chefes</small>', 'MODO NOITADA<small>15 fases: blocos de metas, duelos e chefes</small>')
r1('- Survival: 10 fases com 3 a 10 rodadas cada (RODADAS); meta mínima por fase;', '- Noitada (nov/2026): 15 fases em 3 blocos de metas (a cartela atravessa o bloco, RODADAS acumuladas, meta acumulada, jogo da velha +10) e duelos em 5, 10, 14 e 15. Texto antigo: meta mínima por fase;')
r1('"Se a bomba não estourar, vence quem estiver na frente no fim; empate não salva.', '"Na última rodada vem o <b>último tapa</b>: a bomba vai para quem terminou atrás e detona (empate não salva).')
r1('Se não estourar, vence quem terminar na frente.', 'Se não estourar antes, no fim vem o último tapa: a bomba vai para quem terminou atrás e detona.')
open(p, 'w', encoding='utf-8').write(s)
print('ok')
