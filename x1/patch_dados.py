#!/usr/bin/env python3
# Jogo: dados, copo e patinha com a arte nova (folha do ChatGPT recortada em arte/dados.py -> dados_arte.js).
# Copo: canvas em resolução 4x (104x112, mesmas medidas na tela); o ator da jogada (copo + mão) também passa a 2x.
from dados_css import CSS
p = '/home/claude/bozo/Matraqueado-antes-x1.html'
s = open(p, encoding='utf-8').read()
def r1(a, c):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, c)
# faces
r1("""  var ii=el.children,on=PINGOS[v];""", """  el.setAttribute("data-v",v);
  var ii=el.children,on=PINGOS[v];""")
r1("""  var h='<button type="button" class="'+cl+'" data-i="'+i+'" """, """  var h='<button type="button" class="'+cl+'" data-v="'+v+'" data-i="'+i+'" """)
r1("""' class="dado'+(g?' guardado':'')+'">';""", """' class="dado'+(g?' guardado':'')+'" data-v="'+v+'">';""")
# copo 2x
r1('<canvas id="copo" width="26" height="28" aria-hidden="true">', '<canvas id="copo" width="104" height="112" aria-hidden="true">')
r1('<canvas id="ator" width="72" height="72">', '<canvas id="ator" width="288" height="288">')
r1('copoBase.width=26;copoBase.height=28;', 'copoBase.width=104;copoBase.height=112;')
r1('srcAtor.width=AW;srcAtor.height=AH}', 'srcAtor.width=AW*4;srcAtor.height=AH*4}')
r1("""  c.clearRect(0,0,AW,AH);
  c.drawImage(copoBase,AO.x,AO.y);
  if(P.mao<1)pintaMao(c,Math.round(P.mao*44));""", """  c.clearRect(0,0,AW*4,AH*4);
  c.drawImage(copoBase,AO.x*4,AO.y*4);
  if(P.mao<1){c.save();c.scale(4,4);pintaMao(c,Math.round(P.mao*44));c.restore()}""")
r1('var br=$("btn-copo").getBoundingClientRect(),kx=br.width/26', 'var br=$("copo").getBoundingClientRect(),kx=br.width/26')   # mede o próprio copo (já com o scale)
r1("var W=src.width,H=src.height,cx=PIV.x,cy=PIV.y,", "var W=src.width,H=src.height,cx=PIV.x*W/AW,cy=PIV.y*H/AH,")
# copo e patinha desenhados pela arte nova (substituem os desenhados por código)
r1("/* ---------- som ---------- */", open('/home/claude/x1/dados_arte.js', encoding='utf-8').read() + """
var ARTE_COPO=null;
function pintaCopo(){                              // copo em pé, 96x96 dentro do canvas 104x112 (4x), apoiado embaixo
  function poe(){var c=$("copo"),g=c.getContext("2d");g.clearRect(0,0,104,112);g.drawImage(ARTE_COPO,0,0,96,96,4,16,96,96)}
  if(ARTE_COPO&&ARTE_COPO.complete){poe();return}
  ARTE_COPO=new Image();ARTE_COPO.onload=poe;ARTE_COPO.src=DADOS_ARTE.copo;
}
function pintaPata(){                              // patinha do JOGAR: normal e apertada (quadros 1 e 2 da folha)
  var im=new Image();
  im.onload=function(){
    var w=im.width/DADOS_ARTE.pataN,h=im.height;
    [["--pata",0],["--pata2",1]].forEach(function(x){
      var c=document.createElement("canvas");c.width=w;c.height=h;c.getContext("2d").drawImage(im,x[1]*w,0,w,h,0,0,w,h);
      try{document.documentElement.style.setProperty(x[0],"url("+c.toDataURL()+")")}catch(e){}
    });
  };
  im.src=DADOS_ARTE.pata;
}
try{document.documentElement.style.setProperty("--dados","url("+DADOS_ARTE.faces+")")}catch(e){}
window.DADOS_ARTE=DADOS_ARTE;   // o duelo usa as faces na previsão da coruja

/* ---------- som ---------- */""")
s = s.replace('</style>', CSS + '#copo{scale:1.15;transform-origin:50% 60%}\n</style>', 1)
open(p, 'w', encoding='utf-8').write(s); print('ok')
