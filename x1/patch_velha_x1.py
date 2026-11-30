#!/usr/bin/env python3
# Jogo da velha no duelo (só quando o jogo manda cfg.ext.velha = pontos por linha): vale para os dois jogadores.
# Roda depois de patch_reliq_x1.py, sobre base.html.
p = '/home/claude/x1/base.html'
s = open(p, encoding='utf-8').read()

def r1(a, c, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90])
    s = s.replace(a, c)

r1('function anota(q,ci){var p=valor(q,ci);J[q].sc[CATS[ci].id]=p;J[q].tot+=p;J.nova=q+CATS[ci].id;somAnota(p>0);return p}',
   '''var LINHAS=[[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7,9],[2,5,8],[0,4,8],[2,4,6]];   // coluna do meio exige o General
function feitaPos(ch,k){return !!ch[CATS[ORDEM[k]].id]}
function linhasDe(sc){return LINHAS.filter(function(l){return l.every(function(k){return feitaPos(sc,k)})})}
function anota(q,ci){
  var p=valor(q,ci),k=ORDEM.indexOf(ci),v=E().velha||0,ch=J[q].ch||(J[q].ch={});J[q].sc[CATS[ci].id]=p;J[q].tot+=p;J.nova=q+CATS[ci].id;somAnota(p>0);
  if(p>0&&(ci>5||J.dados.filter(function(x){return x===ci+1}).length===5))ch[CATS[ci].id]=true;   // valor máximo: 5 dados na face (ou combinação que pontuou)
  J.velha=v&&ch[CATS[ci].id]?v*LINHAS.filter(function(l){return l.indexOf(k)>=0&&l.every(function(j){return feitaPos(ch,j)})}).length:0;   // jogo da velha
  J[q].tot+=J.velha;
  return p;
}''')
r1('''  if(x&&x.pts){J.eu.tot+=x.pts;aviso((p?"+"+p:"X")+" +"+x.pts+" "+x.txt,"")}else aviso(p?"+"+p:"X",p?"":"p");''',
   '''  var tx=(p?"+"+p:"X")+(J.velha?" +"+J.velha+" velha!":"");
  if(x&&x.pts){J.eu.tot+=x.pts;aviso(tx+" +"+x.pts+" "+x.txt,"")}else aviso(tx,p?"":"p");''')
r1('''  var p=anota("ele",r.casa);aviso((p?"+"+p+" ":"riscou ")+CATS[r.casa].nome,"p");''',
   '''  var p=anota("ele",r.casa);aviso((p?"+"+p+" ":"riscou ")+CATS[r.casa].nome+(J.velha?" +"+J.velha+" velha!":""),"p");''')
r1('''  $("cartela").innerHTML=h+'</div><div class="total"><span>'+(meu?"Total":"Total de "+nomeR())+'</span><b>'+q.tot+'</b></div>';''',
   '''  $("cartela").innerHTML=h+'</div><div class="total"><span>'+(meu?"Total":"Total de "+nomeR())+'</span><b>'+q.tot+'</b></div>';
  if(E().velha)riscaVelha($("cartela").querySelector(".bozo"),q.ch||{});''')
r1('function desenhaCartela(){', '''function riscaVelha(bz,sc){   // traço vermelho por cima das linhas feitas
  if(bz)Array.prototype.forEach.call(bz.children,function(el,k){if(k<10&&feitaPos(sc,k))el.classList.add("cheia")});
  var ls=linhasDe(sc);if(!bz||!ls.length)return;
  var r=bz.getBoundingClientRect(),cs=bz.children,h='';if(!r.width)return;
  ls.forEach(function(l){
    var a=cs[l[0]].getBoundingClientRect(),b=cs[l[l.length-1]].getBoundingClientRect();
    var x1=a.left+a.width/2-r.left,y1=a.top+a.height/2-r.top,x2=b.left+b.width/2-r.left,y2=b.top+b.height/2-r.top,dx=(x2-x1)*.12,dy=(y2-y1)*.12;
    h+='<line x1="'+(x1-dx)+'" y1="'+(y1-dy)+'" x2="'+(x2+dx)+'" y2="'+(y2+dy)+'"/>';
  });
  bz.insertAdjacentHTML("beforeend",'<svg class="velha" width="'+r.width+'" height="'+r.height+'" aria-hidden="true">'+h+'</svg>');
}
function desenhaCartela(){''')
r1('.bozo{flex:1;display:grid;', '.velha{position:absolute;left:0;top:0;pointer-events:none;overflow:visible}\n.velha line{stroke:rgba(168,23,32,.8);stroke-width:9;stroke-linecap:round}\n.casa.cheia{box-shadow:inset 0 0 0 3px rgba(168,23,32,.55)}\n.bozo{position:relative;flex:1;display:grid;')

r1("(CFG.pontosEu?'<li>As suas relíquias da noitada valem no duelo.</li>':'')",
   "(CFG.pontosEu?'<li>Seus bônus e itens da noitada valem no duelo.</li>':'')+(E().velha?'<li><b>Jogo da velha:</b> três casas em linha com o valor máximo valem +'+E().velha+', para os dois (número: 5 dados iguais; Full, Seguida e Quadrada: pontuou; a coluna do meio também exige o General).</li>':'')")
open(p, 'w', encoding='utf-8').write(s)
print('ok')
