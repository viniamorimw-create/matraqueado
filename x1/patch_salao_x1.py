#!/usr/bin/env python3
# Salão aberto ao fundo (fundo_arte.js novo) com figurantes passando atrás da mesa (andando_arte.js),
# e o Rival 1 entrando pelo salão e sentando no começo do duelo.
# Roda depois de patch_tapa_x1.py, sobre base.html.
p = '/home/claude/x1/base.html'
s = open(p, encoding='utf-8').read()
def r1(a, c, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90])
    s = s.replace(a, c)

PASS = r'''var AND=null;   // folha dos figurantes: 6 linhas (0 Rival 1, 1 cartomante, 2 ladrão, 3 garçom, 4 frequentadora, 5 senhor) x 6 quadros, andando para a direita
function andCarrega(src,fw,fh,k){var im=new Image();im.onload=function(){AND={img:im,fw:fw,fh:fh,k:k||1}};im.src=src}   // k = densidade da folha (2 = o dobro de pixels, desenhada no mesmo tamanho)
var PASS_ST=[{l:[],t:0,prox:1.5},{l:[],t:0,prox:1.5}],PASS_PE=62;   // um estado para a mesa vazia (jogo) e outro para o duelo: cada cena tem o seu relógio   // pés escondidos atrás do tampo (y 57)
function andaQuadro(tp,q,x,dir,esc){   // desenha o quadro q da linha tp com o canto esquerdo em x (dir -1 = espelhado; esc = escala, para quem vem chegando perto)
  var fw=AND.fw,fh=AND.fh,d=AND.k,k=esc||1,W=Math.round(fw*k),H=Math.round(fh*k);x=Math.round(x);g.imageSmoothingEnabled=false;
  if(dir<0){g.save();g.translate(x+W,0);g.scale(-1,1);g.drawImage(AND.img,q*fw*d,tp*fh*d,fw*d,fh*d,0,PASS_PE-H,W,H);g.restore()}
  else g.drawImage(AND.img,q*fw*d,tp*fh*d,fw*d,fh*d,x,PASS_PE-H,W,H);
}
// duelo = true: alguns param para assistir (de 2 a 4 s ou de 8 a 15 s), de frente para a mesa, nas laterais (o meio fica atrás do adversário).
// Se a folha tiver 8 colunas, as colunas 6 e 7 são "olhando" (parado de frente) e "reagindo"; senão, usa o 1º quadro da caminhada.
function passantes(t,fora,duelo){   // gente passando no salão, atrás da mesa. fora = linha que não pode aparecer (o rival que está sentado)
  if(!AND)return;
  var st=PASS_ST[duelo?1:0],PASS=st.l,dt=t-st.t;st.t=t;if(!(dt>0)||dt>.1)dt=0;
  st.prox-=dt;
  if(st.prox<=0){
    st.prox=duelo?2+Math.random()*5:3+Math.random()*7;
    if(PASS.length<(duelo?3:2)){
      var tipos=[0,1,2,3,4,5].filter(function(x){return x!==fora&&!PASS.some(function(p){return p.tp===x})});
      var dir=Math.random()<.5?1:-1,np={tp:tipos[Math.floor(Math.random()*tipos.length)],dir:dir,x:dir>0?-AND.fw:195,v:8+Math.random()*6,d:Math.random()*20};
      if(duelo&&Math.random()<.65){   // vai parar para assistir num ponto livre de uma das laterais
        var lado=Math.random()<.5?0:1,alvo=lado?120+Math.random()*14:26+Math.random()*12;   // entre o chope (esquerda), o adversário (meio) e a garrafa (direita)
        if(!PASS.some(function(q){return q.para!=null&&Math.abs(q.para-alvo)<16})){np.para=alvo;np.fica=Math.random()<.5?2+Math.random()*2:8+Math.random()*7}
      }
      PASS.push(np);
    }
  }
  var cols=Math.round(AND.img.width/(AND.fw*AND.k));
  st.l=PASS.filter(function(p){
    if(p.tp===fora)return false;
    if(p.para!=null&&p.fica>0&&(p.dir>0?p.x>=p.para:p.x<=p.para)){   // chegou no lugar: fica olhando o duelo
      p.x=p.para;p.fica-=dt;p.olha=(p.olha||0)+dt;
      var vira=p.x+AND.fw/2<97?1:-1,q=cols>=8?(Math.floor(p.olha/1.6)%5===4?7:6):0;
      andaQuadro(p.tp,q,p.x,cols>=8?1:vira);
      if(p.fica<=0)p.para=null;   // segue o caminho
      return true;
    }
    p.x+=p.dir*p.v*dt;p.d+=p.v*dt;
    andaQuadro(p.tp,Math.floor(p.d/3.2)%6,p.x,p.dir);
    return p.dir>0?p.x<196:p.x>-AND.fw-1;
  });
}
'''
CHEGA = 'var CAD=null;function cadeiraCarrega(src){var im=new Image();im.onload=function(){CAD=im};im.src=src}\nfunction cadeira(){if(CAD){g.imageSmoothingEnabled=false;g.drawImage(CAD,97-CAD.width/2,36)}}   // a cadeira do outro lado do balcão: encosto baixo, na altura dos ombros\nvar CHG={};   // chegada de cada rival ao duelo: caminhada (linha 0) e quadros da sentada (cfg.senta: sx,sy,w,h,x,y na cena)\nfunction chegaCarrega(look,src,cfg){var im=new Image();im.onload=function(){CHG[look]={img:im,c:cfg}};im.src=src}\nfunction C_N(C){return C?C.c.senta.length:0}\n'
r1('function pintaVazia(cvx,t){', PASS + open('/home/claude/x1/andando_arte.js', encoding='utf-8').read() + CHEGA + open('/home/claude/x1/chega_arte.js', encoding='utf-8').read() + 'function pintaVazia(cvx,t){')
# mesa vazia: tira a sombra da antiga cadeira e põe os figurantes
r1('''  cenaFundo(t,pisc);
  var gr=g.createLinearGradient(0,20,0,57);gr.addColorStop(0,"rgba(5,5,7,0)");gr.addColorStop(1,"rgba(5,5,7,.4)");g.fillStyle=gr;g.fillRect(70,20,56,37);''',
   '''  cenaFundo(t,pisc);passantes(t,-1);cadeira();''')
# duelo: figurantes atrás; Rival 1 chega andando e senta
r1('''  rivalPinta(CFG.look,est);
  cenaMesa(pisc);fumaca(t);
  rivalNaMesa(CFG.look,est);''',
   '''  passantes(t,CFG.look<3?CFG.look:-1,true);   // o adversário sentado não passa no salão (linhas 0, 1 e 2 dos figurantes)
  var C=CHG[CFG.look],ch=CENA.chega,ec=ch&&C?t-ch.t0:9,CH_A=2.6,CH_S=.5,CH_F=CH_A+CH_S;   // chegada: anda CH_A s pelo salão e se funde no busto em CH_S s
  g.imageSmoothingEnabled=false;
  if(ec<CH_A){   // vem do fundo do salão até a mesa, crescendo com a perspectiva
    // cresce pouco (de 60% a 100% de uma altura de 66 px) e fica sempre atrás do balcão: os pés somem atrás do tampo, a cabeça não sai da cena
    var u=Math.min(1,ec/CH_A),e=u*u*(3-2*u),kf=74/C.c.ah,k=40/C.c.ah+(kf-40/C.c.ah)*e,W=Math.round(C.c.aw*k),H=Math.round(C.c.ah*k),q=Math.floor(ec*30/3.4)%6,
        x=Math.round(-10-W/2+(84+10)*e),pe=Math.round(52+22*e);   // termina perto do balcão: pés em 74, cabeça no alto da cena   // entra pela esquerda, de frente para onde anda (as folhas olham para a direita)
    g.save();g.beginPath();g.rect(0,0,195,58);g.clip();g.drawImage(C.img,q*C.c.aw,0,C.c.aw,C.c.ah,x,pe-H,W,H);g.restore();
  }else if(ec<CH_F){   // senta: abaixa e chega mais perto do balcão (cresce da escala da caminhada até a do busto), sem transparência
    var v=(ec-CH_A)/CH_S,e2=v*v*(3-2*v),kf2=74/C.c.ah,sc=kf2+(1-kf2)*e2,f=C.c.senta[v<.45?1:2]||C.c.senta[C.c.senta.length-1],
        W2=f[2]*sc,H2=f[3]*sc,x2=Math.round(84+13*e2-W2/2),y2=Math.round((1-e2)*(74-H2)+e2*(f[5]+3));
    g.save();g.beginPath();g.rect(0,0,195,58);g.clip();g.drawImage(C.img,f[0],f[1],f[2],f[3],x2,y2,Math.round(W2),Math.round(H2));g.restore();
  }
  else{cadeira();rivalPinta(CFG.look,est)}
  cenaMesa(pisc);fumaca(t);
  if(ec>=CH_F)rivalNaMesa(CFG.look,est);''')
r1('  CENA.alvo=Math.PI;CENA.ang=Math.PI;CENA.vel=0;CENA.boom=null;CENA.morto=null;CENA.dadosDele=null;\n  $("tela").hidden=true;desenha();',
   '  CENA.alvo=Math.PI;CENA.ang=Math.PI;CENA.vel=0;CENA.boom=null;CENA.morto=null;CENA.dadosDele=null;CENA.chega=CHG[CFG.look]?{t0:CENA.t}:null;\n  $("tela").hidden=true;desenha();')
# tira os dadinhos do rival desenhados no tampo (resto da mesa antiga; os dados dele já aparecem grandes embaixo da cena)
r1('g.save();g.translate(0,4);if(CENA.dadosDele)for(', 'g.save();g.translate(0,4);if(false&&CENA.dadosDele)for(')
open(p, 'w', encoding='utf-8').write(s)
print('ok')
