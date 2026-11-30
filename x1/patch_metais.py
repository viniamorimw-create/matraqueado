#!/usr/bin/env python3
# Caça-níquel em três metais, conforme o desempenho (nov/2026):
#   bronze = bateu a meta · prata = +20% acima da meta · ouro = +40% acima
#   duelo: vitória = prata · bomba estourou no rival pelo limite = ouro
# Cada metal tem gabinete próprio e sorteia raridades com chances diferentes. O placar mostra os alvos de prata e ouro.
# Roda depois de patch_layout.py, sobre Matraqueado-antes-x1.html.
p = '/home/claude/bozo/Matraqueado-antes-x1.html'
s = open(p, encoding='utf-8').read()
def r1(a, c, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:100])
    s = s.replace(a, c)

# chances por metal (substituem normal/turbinada)
r1('var SLOT_PESOS={n:{c:.50,i:.30,r:.15,l:.05},t:{c:.25,i:.35,r:.28,l:.12}};',
   '''var SLOT_PESOS={n:{c:.50,i:.30,r:.15,l:.05},t:{c:.25,i:.35,r:.28,l:.12}};
var MAQ_PESOS=[{c:.60,i:.30,r:.09,l:.01},{c:.35,i:.40,r:.20,l:.05},{c:.15,i:.40,r:.33,l:.12}];   // bronze, prata, ouro (nov/2026: menos raras, a noitada estava fácil)
var MAQ_NOME=["BRONZE","PRATA","OURO"],MAQ_PRATA=1.2,MAQ_OURO=1.4;
// prata e ouro contam os pontos feitos NESTA fase (a folga que veio da fase anterior e os pontos da caça-níquel não valem)
function precisa(){return Math.max(1,R.alvo-(R.alvoAnt||0))}
function alvoPrata(){return Math.max(R.alvo+1,(R.inicio||0)+Math.ceil(precisa()*MAQ_PRATA))}
function alvoOuro(){return Math.max(alvoPrata()+1,(R.inicio||0)+Math.ceil(precisa()*MAQ_OURO))}
function nivelMaq(pts){return !R||!R.alvo||pts<R.alvo?-1:pts>=alvoOuro()?2:pts>=alvoPrata()?1:0}
function nivelSlot(s){return s&&s.nivel!=null?s.nivel:(s&&s.turbo?1:0)}''')
r1('''    var du=R.duelo&&R.duelo.res,pts=du?du.eu:pontosFase(),turbo=du?du.bomba:pts/R.alvo-1>=MARGEM_TURBO,w=turbo?SLOT_PESOS.t:SLOT_PESOS.n,esc=[],rs=[],i;''',
   '''    var du=R.duelo&&R.duelo.res,pts=du?du.eu:pontosFase(),niv=du?(du.bomba?1:0):Math.max(0,nivelMaq(pts)),turbo=niv>0,w=MAQ_PESOS[niv],esc=[],rs=[],i;''')
r1('R.slot={ids:esc.map(function(b){return b.id}),jack:jack,cx:cx,turbo:turbo,',
   'R.slot={ids:esc.map(function(b){return b.id}),jack:jack,cx:cx,turbo:turbo,nivel:niv,')
# gabinete e alavanca do metal
r1('function maqCarrega(a,b,c){', '''function maqMetais(){var a=arguments;MAQ.met={g:[],a:[]};for(var i=0;i<3;i++){var g=new Image();g.src=a[i];MAQ.met.g.push(g);var v=new Image();v.src=a[3+i];MAQ.met.a.push(v)}}
function maqImg(tipo){var n=nivelSlot(R&&R.slot),im=MAQ.met&&MAQ.met[tipo][n];return im&&im.complete&&im.naturalWidth?im:(tipo==="g"?MAQ.gab:MAQ.alav)}
function maqCarrega(a,b,c){''')
r1('  g.drawImage(MAQ.gab,0,0);', '  g.drawImage(maqImg("g"),0,0);')
r1('  g.drawImage(MAQ.alav,q*A.w,0,A.w,A.h,A.x,A.y,A.w,A.h);', '  g.drawImage(maqImg("a"),q*A.w,0,A.w,A.h,A.x,A.y,A.w,A.h);')
# letreiro: KAT4 SLOT no bronze, PRATA e OURO nas outras
r1('turbo=!!(s&&s.turbo),txt,cor,G=MAQ_GEO;', 'turbo=nivelSlot(s)>0,nomeM=["KAT4 SLOT","PRATA","OURO"][nivelSlot(s)],txt,cor,G=MAQ_GEO;')
r1('''  txt=fim?(s&&s.jack?"JACKPOT":turbo?"TURBO":"KAT4 SLOT"):(quase&&t>=SL.stop[1]?"QUASE":turbo?"TURBO":"KAT4 SLOT");''',
   '''  txt=fim?(s&&s.jack?"JACKPOT":nomeM):(quase&&t>=SL.stop[1]?"QUASE":nomeM);''')
# texto da máquina
r1('''  if(s.duelo)return "Duelo vencido: <b>"+s.pts+" × "+s.alvo+"</b>."+(s.turbo?" A bomba estourou do outro lado: <b>máquina turbinada, mais raros e lendários!</b>":"");''',
   '''  if(s.duelo)return "Duelo vencido: <b>"+s.pts+" × "+s.alvo+"</b>. "+(nivelSlot(s)===1?"A bomba estourou do outro lado: <b>máquina de PRATA!</b>":"<b>Máquina de BRONZE.</b>");''')
r1('''+(s.turbo?" <b>Máquina turbinada: mais raros e lendários!</b>":"")}''',
   '''+" <b>Máquina de "+MAQ_NOME[nivelSlot(s)]+(nivelSlot(s)===2?"!":nivelSlot(s)===1?": mais raras.":".")+"</b>"}''')
# placar: barra digital de pontos que atravessa a meta, a prata e o ouro (só nas fases com caça-níquel)
r1('''<b id="fase-b">'+pf+'/'+R.alvo+'</b><i class="barra"><i id="fase-bar"></i></i></div>''',
   '''<b id="fase-b">'+pf+'/'+R.alvo+'</b>'+(R.alvo?trilhoMaq(pf):'<i class="barra"><i id="fase-bar"></i></i>')+'</div>''')
r1('<div class="placa fase px\'+(pf>=R.alvo?\' vez\':\'\')+\'"', '<div class="placa fase px\'+(pf>=R.alvo?\' vez\':\'\')+(R.alvo?\' trilhada\':\'\')+\'"')
r1('function nivelSlot(s){', '''var BAT_Z=[8,3,3,2];   // blocos da bateria: até a meta, meta→prata, prata→ouro, acima do ouro
function zonasMaq(){var a=R.alvo,p=alvoPrata(),o=alvoOuro();return [[0,a],[a,p],[p,o],[o,Math.ceil(o*1.15)]]}
function blocosMaq(v){   // cada zona acende proporcionalmente aos pontos dentro dela
  var z=zonasMaq(),cor=["r","b","p","o"],h="";
  BAT_Z.forEach(function(n,k){
    if(k)h+=\'<i class="sep \'+cor[k]+(v>=z[k][0]?\' ok\':\'\')+\'"></i>\';
    var f=Math.max(0,Math.min(1,(v-z[k][0])/(z[k][1]-z[k][0])));
    for(var q=0;q<n;q++)h+=\'<i class="\'+(f*n>q+.0001?cor[k]+(k===0&&v<.8*R.alvo?" fraco":""):"")+\'"></i>\';
  });
  return h;
}
function rotMaq(v){return \'<s class="m\'+(v>=R.alvo?\' ok\':\'\')+\'">meta \'+R.alvo+\'</s> · <s class="p\'+(v>=alvoPrata()?\' ok\':\'\')+\'">prata \'+alvoPrata()+\'</s> · <s class="o\'+(v>=alvoOuro()?\' ok\':\'\')+\'">ouro \'+alvoOuro()+\'</s>\'}
function trilhoMaq(pf){return \'<i class="bat" id="fase-bat" aria-hidden="true">\'+blocosMaq(pf)+\'</i>\'}   // sem legenda: só os blocos
function nivelSlot(s){''')
# a contagem animada dos pontos acende a bateria aos poucos
r1('e=$("fase-bar");if(e){e.style.width=Math.max(0,Math.min(100,100*v/R.alvo))+"%";e.className=v>=R.alvo?"ok":v>=.8*R.alvo?"perto":""}',
   'e=$("fase-bat");if(e){e.innerHTML=blocosMaq(v);e=$("fase-br");if(e)e.innerHTML=rotMaq(v)}else{e=$("fase-bar");if(e){e.style.width=Math.max(0,Math.min(100,100*v/R.alvo))+"%";e.className=v>=R.alvo?"ok":v>=.8*R.alvo?"perto":""}}')
CSS_TRILHO = '''
.placa.fase.trilhada{padding-bottom:15px}
.placa .bat{position:absolute;left:8px;right:8px;bottom:4px;height:9px;display:flex;gap:2px}
.placa .bat i{flex:1;display:block;border:1px solid #2a3550;background:#0a0f1c}
.placa .bat i.r{background:#c0503a;border-color:#c0503a}.placa .bat i.r.fraco{background:#7a2a2a;border-color:#7a2a2a}
.placa .bat i.b{background:#d08a4a;border-color:#d08a4a;box-shadow:0 0 4px rgba(208,138,74,.6)}
.placa .bat i.p{background:#dfe5ee;border-color:#dfe5ee;box-shadow:0 0 5px rgba(223,229,238,.7)}
.placa .bat i.o{background:#ffd75a;border-color:#ffd75a;box-shadow:0 0 6px rgba(255,215,90,.85);animation:ourobrilha 1s steps(2) infinite}
.placa .bat i.sep{flex:0 0 2px;border:0;height:13px;margin:-2px 1px 0;opacity:.45}
.placa .bat i.sep.b{background:#f1d9a8}.placa .bat i.sep.p{background:#c9d1db}.placa .bat i.sep.o{background:#f1c84b}
.placa .bat i.sep.ok{opacity:1;box-shadow:none;animation:none}
@keyframes ourobrilha{50%{filter:brightness(1.35)}}
.placa .br{position:absolute;left:8px;right:8px;bottom:1px;display:block;text-align:right;font-size:9px;line-height:11px;color:#8a8070}
.placa .br s{text-decoration:none;opacity:.7}.placa .br s.m{color:#f1d9a8}.placa .br s.p{color:#c9d1db}.placa .br s.o{color:#f1c84b}
.placa .br s.ok{opacity:1;text-shadow:0 0 5px currentColor}
@media (prefers-reduced-motion:reduce){.placa .bat i.o{animation:none}}
'''
i = s.index('</style>'); s = s[:i] + CSS_TRILHO + s[i:]
# faixa ao conquistar prata/ouro
r1('  if(R&&antes<R.alvo&&pontosFase()>=R.alvo)setTimeout(metaBatida,forte>1?750:300);',
   '''  if(R&&antes<R.alvo&&pontosFase()>=R.alvo)setTimeout(metaBatida,forte>1?750:300);
  if(R&&SLOT_FASES[R.fase]){var n0=nivelMaq(antes),n1=nivelMaq(pontosFase());
    if(n1>0&&n1>n0)setTimeout(function(){faixa(n1===2?"MÁQUINA DE OURO!":"MÁQUINA DE PRATA!","",n1===2?"o":"");clarao(n1===2?"#f1c84b":"#c9d1db")},antes<R.alvo?(forte>1?1900:1450):(forte>1?750:300));}''')
# arte dos metais
r1('im.onload=fim;im.src=x[1];MAQ[x[0]]=im})}\n', 'im.onload=fim;im.src=x[1];MAQ[x[0]]=im})}\n' + open('/home/claude/x1/maq_metais.js', encoding='utf-8').read())
# regras
r1('''        <li><b>Caça-níquel:</b> no meio e no fim de cada bloco (fases 2, 4, 7, 9, 12 e 13) e depois de cada duelo vencido.</li>''',
   '''        <li><b>Caça-níquel:</b> no meio e no fim de cada bloco (fases 2, 4, 7, 9, 12 e 13) e depois de cada duelo vencido. Bateu a meta: máquina de <b>bronze</b>. Passou 20% da meta: <b>prata</b> (mais raras). Passou 40%: <b>ouro</b> (muito mais raras e lendárias). Prata e ouro contam só os pontos feitos na própria fase. No duelo, vitória dá bronze e a bomba estourando no rival dá prata. Nas fases sem caça-níquel, a casa dá uma gorjeta para a próxima fase: +3 (bronze), +5 (prata) ou +10 (ouro).</li>''')
# sem o total de fases (a noitada vai crescer)
r1('''(R.chefe?"Chefe ":"Fase ")+R.fase+\'/\'+FASES+\'</span>''', '''"Meta"+\'</span>''')   # a placa da pontuação se chama Meta
r1('(R.chefe?"Chefe ":"Fase ")+R.fase+" / "+FASES,', '(R.chefe?"Chefe ":"Fase ")+R.fase,')
# fases sem caça-níquel: prêmio pequeno em pontos para a próxima fase, conforme o metal alcançado
r1('''  R.estado="passou";salvaRun();
  var prox=R.fase+1,du=DUELOS[prox];''','''  if(R.estado!=="passou"){var nv=Math.max(0,nivelMaq(pts));R.gorjCasa=GORJ_CASA[nv];R.credProx=(R.credProx||0)+R.gorjCasa}
  R.estado="passou";salvaRun();
  var prox=R.fase+1,du=DUELOS[prox],gj=R.gorjCasa||0;''')
r1('''du?"Agora a cartela fecha e vem o duelo contra <b>"+du.nome+"</b>.":"Próxima fase: a mesma cartela, com a meta mais alta."],''',
   '''(gj?"Gorjeta da casa"+(gj>GORJ_CASA[0]?" ("+MAQ_NOME[GORJ_CASA.indexOf(gj)].toLowerCase()+")":"")+": <b>+"+gj+" pontos</b> na próxima fase.":""),
    du?"Agora a cartela fecha e vem o duelo contra <b>"+du.nome+"</b>.":"Próxima fase: a mesma cartela, com a meta mais alta."].filter(Boolean),''')
r1('var MAQ_NOME=["BRONZE","PRATA","OURO"],', 'var GORJ_CASA=[3,5,10];   // prêmio das fases sem caça-níquel: bronze, prata, ouro\nvar MAQ_NOME=["BRONZE","PRATA","OURO"],')
# painel e letreiro de início de fase sem descrições: só o título (e a maldição, que não dá para adivinhar)
import re as _re
_i=s.index('  var l=["<b>Bloco "+fb.b');_j=s.index('  var m=R.mald&&MALD[R.mald];',_i)
s=s[:_i]+'  var l=[];\n'+s[_j:]
r1('    if(R.fase===FASE_MALD)l.push("Daqui em diante toda fase traz uma maldição. A meta já vem um pouco menor por causa dela, e vencer dá uma opção a mais na caça-níquel.");\n', '')
r1('faixa("FASE "+R.fase,"meta "+R.alvo+" até a rodada "+R.k);', 'faixa("FASE "+R.fase,"");')
r1('faixa(m.nome.toUpperCase(),"maldição da fase","m")', 'faixa(m.nome.toUpperCase(),"","m")')
# guarda a meta anterior e os pontos do começo da fase (base de prata e ouro)
r1('  R.alvo=R.duelo?0:calcMeta();', '  var aAnt=novo?0:(R.alvo||0);R.alvo=R.duelo?0:calcMeta();R.alvoAnt=aAnt;R.inicio=R.duelo?0:pontosFase();')
open(p, 'w', encoding='utf-8').write(s); print('ok')
