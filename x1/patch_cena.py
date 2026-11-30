#!/usr/bin/env python3
# Cena do bar em peças reaproveitáveis (fundo com letreiro neon do gato, mesa, luminária) e a versão "mesa vazia",
# que o jogo usa no topo das fases de meta do Modo Noitada (X1UI.pintaVazia). Roda depois de patch_duelo.py, sobre base.html.
p = '/home/claude/x1/base.html'
s = open(p, encoding='utf-8').read()

def r1(a, c, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90])
    s = s.replace(a, c)

FUNDO = '''  g.fillStyle="#050507";g.fillRect(0,0,195,92);
  // parede: prateleiras e garrafas quase invisíveis
  for(i=0;i<7;i++){px(8+i*9,30-(i%3)*3,4,10+(i%3)*3,"#0d0709");px(9+i*9,27-(i%3)*3,2,3,"#0d0709");px(128+i*9,31-(i%2)*4,4,9+(i%2)*4,"#0d0709");px(129+i*9,28-(i%2)*4,2,3,"#0d0709")}
  px(4,40,66,2,"#120a0c");px(124,40,66,2,"#120a0c");
  // cone de luz
  for(i=0;i<5;i++){g.fillStyle="rgba(255,70,40,"+(.035*pisc)+")";g.beginPath();g.moveTo(97-10,8);g.lineTo(97+10,8);g.lineTo(97+48+i*9,92);g.lineTo(97-48-i*9,92);g.fill()}
'''
r1(FUNDO, '  cenaFundo(t,pisc);\n')

i = s.index('  // mesa em perspectiva\n'); j = s.index('  px(38,52,119,1,"#6a2a1c");\n')
MESA = s[i:j] + '  px(38,52,119,1,"#6a2a1c");\n'
s = s[:i] + '  cenaMesa(pisc);fumaca(t);\n' + s[j + len('  px(38,52,119,1,"#6a2a1c");\n'):]

LUZ = '''  // luminária
  px(96,0,2,5,"#2a1a1a");g.fillStyle="#5a0f14";g.beginPath();g.moveTo(84,10);g.lineTo(110,10);g.lineTo(104,4);g.lineTo(90,4);g.fill();px(84,10,27,1,"#a81720");
  px(94,11,7,2,pisc<1?"#c9781f":"#ffd23e");g.fillStyle="rgba(255,120,60,"+(.18*pisc)+")";g.beginPath();g.arc(97,12,9,0,7);g.fill();
'''
r1(LUZ, '  cenaLuz(pisc);\n')

PECAS = '''/* ---------- cena do bar em peças: o duelo e as fases de meta do Modo Noitada usam o mesmo cenário ---------- */
function neonGato(t){   // letreiro neon de gato na parede da esquerda; falha de vez em quando
  var falha=Math.floor(t*8)%53===0||Math.floor(t*8)%53===2,c=falha?"#3a1018":"#ff4d6a",x=18,y=3;
  if(!falha){g.fillStyle="rgba(255,77,106,.07)";g.fillRect(x-4,y-2,30,22)}
  px(x+1,y+8,1,8,c);px(x+21,y+8,1,8,c);px(x+3,y+17,17,1,c);px(x+2,y+16,1,1,c);px(x+20,y+16,1,1,c);   // cabeça
  px(x+1,y+2,1,6,c);px(x+2,y+3,1,1,c);px(x+3,y+4,1,1,c);px(x+4,y+5,1,1,c);px(x+5,y+6,13,1,c);           // orelha esquerda e testa
  px(x+21,y+2,1,6,c);px(x+20,y+3,1,1,c);px(x+19,y+4,1,1,c);px(x+18,y+5,1,1,c);                         // orelha direita
  px(x+6,y+10,3,2,c);px(x+14,y+10,3,2,c);px(x+11,y+13,1,1,c);px(x+10,y+14,1,1,c);px(x+12,y+14,1,1,c);  // olhos e focinho
  px(x-2,y+12,5,1,c);px(x+19,y+12,5,1,c);                                                               // bigodes
}
function fundoDetalhes(t){   // parede do bar: o centro (x 64–130) fica livre para quem senta
  var x,y,i,k;
  for(y=0;y<58;y+=5){px(0,y,195,1,"#150a0b");for(x=(y/5)%2?6:0;x<195;x+=12)px(x,y,1,5,"#150a0b")}   // tijolos
  // quadro torto na esquerda
  px(48,5,14,12,"#4a3418");px(49,6,12,10,"#1c1012");px(50,8,10,6,"#3a1c22");px(52,10,4,3,"#6a3030");px(56,9,3,2,"#2a3a2a");px(47,16,2,1,"#4a3418");
  // prateleira da esquerda com garrafas
  var cores=["#1f4a2a","#5a1c16","#6a4416","#2a2a48","#4a1c3a"];
  px(32,41,32,2,"#3a1c12");px(32,43,32,1,"#1a0a08");
  for(i=0;i<5;i++){k=i%5;x=34+i*6;y=31+(i%2)*2;px(x,y,4,10-(i%2)*2,cores[k]);px(x+1,y-3,2,3,cores[k]);px(x+1,y-4,2,1,"#c9a24a");px(x+1,y+2,1,4,"rgba(255,220,200,.25)")}
  // quadro-negro com riscos de giz na direita
  px(136,4,36,20,"#4a2a16");px(137,5,34,18,"#18221e");
  for(i=0;i<3;i++){for(k=0;k<4;k++)px(140+i*10+k*2,8,1,5,"#8a958c");px(139+i*10,11,9,1,"#8a958c")}
  for(k=0;k<3;k++)px(140+k*2,16,1,5,"#8a958c");px(160,18,6,1,"#6a756c");
  // relógio
  px(176,2,10,10,"#3a2a18");px(177,3,8,8,"#d9c9a0");px(181,4,1,4,"#1a0a0a");px(181,7,3,1,"#1a0a0a");
  var a=t*.5;px(181+Math.round(Math.cos(a)*3),7+Math.round(Math.sin(a)*3),1,1,"#a81720");   // o ponteiro dos segundos anda
  // prateleira da direita com garrafas
  px(134,41,42,2,"#3a1c12");px(134,43,42,1,"#1a0a08");
  for(i=0;i<6;i++){k=(i+2)%5;x=136+i*7;y=30+(i%3);px(x,y,4,11-(i%3),cores[k]);px(x+1,y-3,2,3,cores[k]);px(x+1,y-4,2,1,"#c9a24a");px(x+1,y+2,1,4,"rgba(255,220,200,.25)")}
}
var FUNDO_ARTE=null;   // arte da parede (fundo_arte.js); sem ela, a parede desenhada por código
function fundoCarrega(src){var im=new Image();im.onload=function(){FUNDO_ARTE=im};im.src=src}
function cenaFundo(t,pisc){
  var i;
  if(FUNDO_ARTE){
    g.imageSmoothingEnabled=false;g.drawImage(FUNDO_ARTE,0,-8);   // os quadros-negros ficam inteiros acima do tampo
    for(i=0;i<4;i++){g.fillStyle="rgba(255,70,40,"+(.03*pisc)+")";g.beginPath();g.moveTo(97-14,-4);g.lineTo(97+14,-4);g.lineTo(97+44+i*9,92);g.lineTo(97-44-i*9,92);g.fill()}   // luz de cima no centro
    return;
  }
''' + FUNDO.replace('  g.fillStyle="#050507";g.fillRect(0,0,195,92);\n', '  g.fillStyle="#0a0607";g.fillRect(0,0,195,92);\n  fundoDetalhes(t);neonGato(t);\n').replace('g.moveTo(97-10,8);g.lineTo(97+10,8);','g.moveTo(97-14,-4);g.lineTo(97+14,-4);').replace('  // parede: prateleiras e garrafas quase invisíveis\n  for(i=0;i<7;i++){px(8+i*9,30-(i%3)*3,4,10+(i%3)*3,"#0d0709");px(9+i*9,27-(i%3)*3,2,3,"#0d0709");px(128+i*9,31-(i%2)*4,4,9+(i%2)*4,"#0d0709");px(129+i*9,28-(i%2)*4,2,3,"#0d0709")}\n  px(4,40,66,2,"#120a0c");px(124,40,66,2,"#120a0c");\n','') + '''}
var MESA_ARTE=null;   // arte da mesa (mesa_arte.js); sem ela, a mesa desenhada por código
function mesaCarrega(src){var im=new Image();im.onload=function(){MESA_ARTE=im};im.src=src}
function cenaMesa(pisc){
  var x,y;
  if(MESA_ARTE){
    g.fillStyle="#120806";g.fillRect(0,56,195,36);g.imageSmoothingEnabled=false;g.drawImage(MESA_ARTE,0,-34);   // tampo em y≈57
    if(pisc<1){g.fillStyle="rgba(0,0,0,.16)";g.fillRect(0,56,195,36)}   // a luminária falhando escurece a mesa
    return;
  }
''' + MESA + '''}
function fumaca(t){   // fumaça do cigarro no cinzeiro (a ponta acesa fica em x 166, y 56)
  if(!MESA_ARTE)return;
  for(var i=0;i<6;i++){var f=(t*.45+i/6)%1,x=166+Math.sin(t*1.3+i*1.7)*2*f+f*4,y=55-f*22;
    g.fillStyle="rgba(170,160,170,"+(.32*(1-f))+")";g.fillRect(Math.round(x),Math.round(y),f>.5?2:1,f>.5?2:1)}
  if(Math.floor(t*3)%2)px(166,56,1,1,"#ffb347");                     // a brasa respira
}
function cenaLuz(pisc){}   // a luminária saiu da cena: a luz vem de cima, de fora do quadro
function cadeiraVazia(){   // a cadeira do adversário, esperando o próximo duelo
  var c="#4a2414",e="#2c140c";
  px(83,12,29,4,c);px(83,12,29,1,"#6a3a22");px(83,12,3,46,c);px(109,12,3,46,c);px(86,15,1,43,e);px(108,15,1,43,e);
  px(91,18,3,39,c);px(101,18,3,39,c);px(83,32,29,2,e);
}
// mesa vazia: o topo das fases de meta (canvas de 195×92 do jogo; t em segundos)
function pintaVazia(cvx,t){
  var g0=g,pisc=Math.sin(t*23)>.86?0.82:1;g=cvx.getContext("2d");
  cenaFundo(t,pisc);
  var gr=g.createLinearGradient(0,20,0,57);gr.addColorStop(0,"rgba(5,5,7,0)");gr.addColorStop(1,"rgba(5,5,7,.4)");g.fillStyle=gr;g.fillRect(70,20,56,37);
  cenaMesa(pisc);fumaca(t);
  // o copo saiu da mesa
  cenaLuz(pisc);
  g=g0;
}
'''
import os
if os.path.exists('/home/claude/x1/mesa_arte.js'): PECAS += open('/home/claude/x1/mesa_arte.js', encoding='utf-8').read()
if os.path.exists('/home/claude/x1/fundo_arte.js'): PECAS += open('/home/claude/x1/fundo_arte.js', encoding='utf-8').read()
r1('function desenhaCena(now){', PECAS + 'function desenhaCena(now){')
# a cena do duelo com a mesma altura da cena das fases de meta
r1('#cena{flex:0 1 auto;min-height:120px;height:calc(min(100vw,430px)*.472);', '#cena{flex:none;min-height:96px;height:min(calc(min(100vw,430px)*.472),22vh);')
r1('@media (max-height:620px){', '@media (max-height:650px){#cena{height:min(calc(min(100vw,430px)*.472),14vh);min-height:72px}}\n@media (max-height:620px){')
r1('  #cena{min-height:96px}', '  #cena{min-height:72px}')
# os dados do adversário acompanham o tampo, 4 px mais baixo
import re as _re
_m=_re.search(r'\n(  if\(CENA\.dadosDele\)for[^\n]*)\n',s);assert _m
s=s.replace(_m.group(1),'  g.save();g.translate(0,4);'+_m.group(1).strip()+'g.restore();',1)

# bomba: quando o limite cai na virada da rodada, confere de novo (antes passava "30/25" sem estourar)
_a='  J.rod++;\n  if(J.rod>=RODADAS){fim(J.eu.tot===J.ele.tot?"empate":(J.eu.tot>J.ele.tot?"eu":"ele"),false);return}\n'
assert s.count(_a)==1
s=s.replace(_a,_a+'  if(dif()>limite()){if(perde==="eu"){giraBomba();await espera(800)}explode(perde);return;}\n',1)

# tira o copo/pote que ainda aparecia em cima da mesa no duelo
_c='  if(!J.fim){if(J.vez==="eu"){px(140,72,13,14,"#1a0c08");px(139,71,15,3,"#3a1a10");px(142,77,9,2,"#a81720")}else{px(128,55,7,7,"#1a0c08");px(127,54,9,2,"#3a1a10")}}\n'
assert s.count(_c)==1
s=s.replace(_c,'',1)
open(p, 'w', encoding='utf-8').write(s)
print('ok')
