/* ---------- cena do bar em peças: o duelo e as fases de meta do Modo Noitada usam o mesmo cenário ---------- */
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
    g.imageSmoothingEnabled=false;g.drawImage(FUNDO_ARTE,0,-8,195,Math.round(FUNDO_ARTE.height*195/FUNDO_ARTE.width));   // os quadros-negros ficam inteiros acima do tampo
    for(i=0;i<4;i++){g.fillStyle="rgba(255,70,40,"+(.03*pisc)+")";g.beginPath();g.moveTo(97-14,-4);g.lineTo(97+14,-4);g.lineTo(97+44+i*9,92);g.lineTo(97-44-i*9,92);g.fill()}   // luz de cima no centro
    return;
  }
  g.fillStyle="#0a0607";g.fillRect(0,0,195,92);
  fundoDetalhes(t);neonGato(t);
  // cone de luz
  for(i=0;i<5;i++){g.fillStyle="rgba(255,70,40,"+(.035*pisc)+")";g.beginPath();g.moveTo(97-14,-4);g.lineTo(97+14,-4);g.lineTo(97+48+i*9,92);g.lineTo(97-48-i*9,92);g.fill()}
}
var MESA_ARTE=null;   // arte da mesa (mesa_arte.js); sem ela, a mesa desenhada por código
function mesaCarrega(src){var im=new Image();im.onload=function(){MESA_ARTE=im};im.src=src}
function cenaMesa(pisc){
  var x,y;
  if(MESA_ARTE){
    g.fillStyle="#120806";g.fillRect(0,56,195,36);g.imageSmoothingEnabled=false;g.drawImage(MESA_ARTE,0,-34);   // tampo em y≈57
    if(pisc<1){g.fillStyle="rgba(0,0,0,.16)";g.fillRect(0,56,195,36)}   // a luminária falhando escurece a mesa
    return;
  }
  // mesa em perspectiva
  for(y=52;y<92;y++){
    var k=(y-52)/40,xl=38-52*k,xr=157+52*k;
    for(x=Math.max(0,Math.floor(xl));x<Math.min(195,xr);x+=1){
      var dx=(x-97)/90,dy=(y-64)/34,luz=Math.max(0,1-(dx*dx+dy*dy))*pisc,
          veio=((x-97)*72/(y-18)+400)%26<1.2?0.72:1,c=Math.floor(22+58*luz)*veio;
      g.fillStyle="rgb("+Math.floor(c*1.25)+","+Math.floor(c*.5)+","+Math.floor(c*.38)+")";g.fillRect(x,y,1,1);
    }
  }
  px(38,52,119,1,"#6a2a1c");
}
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
var AND=null;   // folha dos figurantes: 6 linhas (0 Rival 1, 1 cartomante, 2 ladrão, 3 garçom, 4 frequentadora, 5 senhor) x 6 quadros, andando para a direita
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
    st.prox=duelo?1.2+Math.random()*3:3+Math.random()*7;
    if(PASS.length<(duelo?4:2)){
      var tipos=[0,1,2,3,4,5].filter(function(x){return x!==fora&&!PASS.some(function(p){return p.tp===x})});
      var dir=Math.random()<.5?1:-1,np={tp:tipos[Math.floor(Math.random()*tipos.length)],dir:dir,x:dir>0?-AND.fw:195,v:8+Math.random()*6,d:Math.random()*20};
      if(duelo&&Math.random()<.9){   // vai parar para assistir num ponto livre de uma das laterais
        var lado=Math.random()<.5?0:1,alvo=lado?120+Math.random()*14:26+Math.random()*12;   // entre o chope (esquerda), o adversário (meio) e a garrafa (direita)
        if(!PASS.some(function(q){return q.para!=null&&Math.abs(q.para-alvo)<16})){np.para=alvo;np.fica=Math.random()<.35?3+Math.random()*3:9+Math.random()*9}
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
// figurantes (arte do ChatGPT): 6 linhas x 8 quadros de 25x37; colunas 0-5 andando para a direita, 6 olhando de frente, 7 reagindo.
// linhas: 0 vira-lata (Rival 1), 1 coruja (Chefe 1), 2 guaxinim (Rival 2), 3 lontra garçom, 4 raposa, 5 jabuti; gerado em /home/claude/arte/anda2.py
andCarrega("assets/cenario/figurantes.png?dd3787a5",25,37,2);
var CAD=null;function cadeiraCarrega(src){var im=new Image();im.onload=function(){CAD=im};im.src=src}
function cadeira(){if(CAD){g.imageSmoothingEnabled=false;g.drawImage(CAD,97-CAD.width/2,36)}}   // a cadeira do outro lado do balcão: encosto baixo, na altura dos ombros
var CHG={};   // chegada de cada rival ao duelo: caminhada (linha 0) e quadros da sentada (cfg.senta: sx,sy,w,h,x,y na cena)
function chegaCarrega(look,src,cfg){var im=new Image();im.onload=function(){CHG[look]={img:im,c:cfg}};im.src=src}
function C_N(C){return C?C.c.senta.length:0}
// chegada do Rival 1 (vira-lata, arte do ChatGPT): caminhada para a esquerda e sentada; gerado em /home/claude/arte/rival1_cao.py
chegaCarrega(0,"assets/rivais/chegada_rival1_vira-lata.png?e30907b8",{"aw": 56, "ah": 103, "senta": [[0, 103, 50, 105, 72, -20], [69, 103, 51, 105, 72, -20], [138, 103, 69, 106, 62, -20]]});
// chegada de Rival 2 (guaxinim)
chegaCarrega(2,"assets/rivais/chegada_rival2_guaxinim.png?e10f8273",{"aw": 60, "ah": 93, "senta": [[0, 93, 66, 116, 64, -32], [79, 93, 70, 117, 62, -32], [158, 93, 79, 117, 58, -32]]});
// chegada de Chefe 1 (coruja)
chegaCarrega(1,"assets/rivais/chegada_chefe1_coruja.png?f960168b",{"aw": 61, "ah": 95, "senta": [[0, 95, 56, 117, 69, -25], [85, 95, 67, 116, 64, -25], [170, 95, 85, 117, 54, -25]]});
// chegada de Chefe final (gato)
chegaCarrega(4,"assets/rivais/chegada_chefe_final_black-cat.png?c1d059c2",{"aw": 80, "ah": 119, "senta": [[0, 119, 84, 146, 55, -22], [120, 119, 104, 145, 45, -22], [240, 119, 120, 145, 37, -22]]});
function pintaVazia(cvx,t){
  var g0=g,pisc=1;g=cvx.getContext("2d");if(cvx.width>195)g.setTransform(cvx.width/195,0,0,cvx.width/195,0,0);
  g.save();g.translate(97,62);g.scale(1.2,1.2);g.translate(-97,-62);cenaFundo(t,pisc);passantes(t,-1);g.restore();cadeira();
  cenaMesa(pisc);fumaca(t);
  // o copo saiu da mesa
  cenaLuz(pisc);
  g=g0;
}
// mesa em primeiro plano (arte do ChatGPT, 195×130, tampo em y≈91); gerado em /home/claude/arte
mesaCarrega("assets/cenario/mesa.png?636b7461");
// salão do bar ao fundo (arte do ChatGPT, 390x195 = 2x da cena, escurecida); gerado em /home/claude/arte/salao2.py
fundoCarrega("assets/cenario/salao.png?fce9cc22");
function desenhaCena(now){
  var dt=Math.min(.05,(now-(CENA.ult||now))/1000);CENA.ult=now;CENA.t+=dt;
  // mola do braço
  CENA.vel+=(CENA.alvo-CENA.ang)*60*dt;CENA.vel*=Math.pow(.02,dt);CENA.ang+=CENA.vel*dt;
  var x,y,i,t=CENA.t,pisc=1;      // sem luminária: luz constante
  g.save();g.translate(97,62);g.scale(1.2,1.2);g.translate(-97,-62);cenaFundo(t,pisc);g.restore();
  // o adversário da vez, desenhado inteiro (rivalPinta: logo acima de desenhaCena)
  CENA.proxPisca-=dt;if(CENA.proxPisca<=0){CENA.pisca=.16;CENA.proxPisca=2+Math.random()*4}
  if(CENA.pisca>0)CENA.pisca-=dt;
  var dd=J.ele.tot-J.eu.tot,L2=limite(),est={abre:CENA.pisca>0?Math.abs(CENA.pisca-.08)/.08:1,
      humor:J.fim?(J.fim==="ele"?"calmo":"bravo"):(J.vez==="ele"&&dd<-.6*L2)?"tenso":dd<-.4*L2?"bravo":dd>.4*L2?"calmo":"normal",
      ox:Math.round(Math.sin(CENA.ang)*2),morto:CENA.morto==="ele",vence:J.fim==="ele",t:t};
  g.save();g.translate(97,62);g.scale(1.2,1.2);g.translate(-97,-62);passantes(t,CFG.look<3?CFG.look:-1,true);g.restore();   // o adversário sentado não passa no salão (linhas 0, 1 e 2 dos figurantes)
  var C=CHG[CFG.look],ch=CENA.chega,ec=ch&&C?t-ch.t0:9,CH_A=2.6,CH_S=.5,CH_F=CH_A+CH_S;   // chegada: anda CH_A s pelo salão e se funde no busto em CH_S s
  g.imageSmoothingEnabled=false;
  if(ec<0){}   // ainda não entrou (abertura do chefe)
  else if(ec<CH_A){   // vem do fundo do salão até a mesa, crescendo com a perspectiva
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
  if(ec>=CH_F)rivalNaMesa(CFG.look,est);
  // dados dele do outro lado da mesa (pequenos; os que valem aparecem grandes embaixo da cena)
  g.save();g.translate(0,4);if(false&&CENA.dadosDele)for(i=0;i<5;i++){px(70+i*12,55,7,6,"#d9bb86");px(70+i*12,60,7,1,"#8a6a40");var v=CENA.dadosDele[i];if(v%2)px(73+i*12,57,1,1,"#1a0a0e");if(v>1){px(71+i*12,56,1,1,"#1a0a0e");px(75+i*12,59,1,1,"#1a0a0e")}if(v>3){px(75+i*12,56,1,1,"#1a0a0e");px(71+i*12,59,1,1,"#1a0a0e")}if(v===6){px(71+i*12,57,1,1,"#1a0a0e");px(75+i*12,58,1,1,"#1a0a0e")}}g.restore();
  // copo de couro: fica do lado de quem joga
  // mecanismo: base, haste, braço e bomba. ang = 0 aponta para ele (longe), PI aponta para você (perto)
  var a=CENA.ang,prof=(1-Math.cos(a))/2,tx=97+40*Math.sin(a),ty=60-8*Math.cos(a)+8*prof,rb=4+6*prof,frente=prof>.5;
  garrafaCena(t,now);
  // faíscas do pavio
  for(i=CENA.fag.length-1;i>=0;i--){var f=CENA.fag[i];f.v-=dt;f.x+=f.vx*dt;f.y+=f.vy*dt;f.vy+=60*dt;if(f.v<=0){CENA.fag.splice(i,1);continue}px(f.x,f.y,1,1,f.v>.2?"#ffd23e":"#ff7a1e")}
  cenaLuz(pisc);
  espumaCena(now,dt);
  if(CENA.morto==="eu"){g.fillStyle="rgba(168,23,32,.35)";g.fillRect(0,0,195,92)}
  poderCena();introCena(dt);
  if(rodando)requestAnimationFrame(desenhaCena);
}
function giraBomba(para){   // tapa na mesa: a garrafa só balança (quem ela aponta é quem está perdendo)
  CENA.tremeG=performance.now();somTapa();
}
function posBomba(){var a=GAR.fim==null?0:GAR.fim;return {x:GAR.cx+Math.sin(a)*GAR.L*.5,y:GAR.cy-Math.cos(a)*GAR.L*.5*GAR.k}}

