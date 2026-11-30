#!/usr/bin/env python3
# Caça-níquel com a arte nova: gabinete com orelhas de gato, alavanca de 3 quadros e símbolos (sem o diabo).
# O sorteio (abrirSlot/preparaSlot) e o giro dos rolos não mudam; só o desenho. Roda depois de patch_noitada.py,
# sobre bozo/Matraqueado-antes-x1.html.
p = '/home/claude/bozo/Matraqueado-antes-x1.html'
s = open(p, encoding='utf-8').read()

def r1(a, c, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90])
    s = s.replace(a, c)

r1('var SL_W=118,SL_H=104,TH=18,REEL_X=[11,43,75],REEL_W=26,REEL_Y=27,REEL_H=54;',
   '// geometria da máquina nova (MAQ_GEO, em maq_arte.js): janelas de 28×54 px, um símbolo inteiro no centro e meio em cima e embaixo\n'
   'var SL_W=161,SL_H=175,TH=27,REEL_X=[21,57,93],REEL_W=28,REEL_Y=53,REEL_H=54;')
r1('<canvas id="sl-cv" width="118" height="104" aria-label="Caça-níquel de bônus">',
   '<canvas id="sl-cv" width="161" height="175" aria-label="Caça-níquel de bônus">')
r1('#sl-cv{width:354px;height:auto;aspect-ratio:118/104;max-width:100%}',
   '#sl-cv{width:300px;height:auto;aspect-ratio:161/175;max-width:100%;translate:5.9% 0}')   # translate (não transform): o tremor da máquina usa transform e somava com o deslocamento antigo   # centra pela lâmpada do meio (x 71 de 161), não pela caixa com a alavanca

i = s.index('function desenhaTile(g,x,y,b){'); j = s.index('function paraRolo(i){')
NOVO = r'''// peças da máquina (imagens em maq_arte.js)
var MAQ={gab:null,alav:null,sim:null,ok:false};
function maqCarrega(a,b,c){var n=0,fim=function(){if(++n===3)MAQ.ok=true};
  [["gab",a],["alav",b],["sim",c]].forEach(function(x){var im=new Image();im.onload=fim;im.src=x[1];MAQ[x[0]]=im})}
// figura de cada prêmio: lendária = cabeça do gato de ouro; dado colorido = dado; relíquia = amuleto; item = carta; pontos = saco de moedas
var SIMB={dado:0,amuleto:1,carta:2,saco:3,ficha:4,gato:5,chope:6};
function simbolo(b){return b.r==="l"?SIMB.gato:b.t==="rel"?((b.gem||b.verm||b.azul)?SIMB.dado:SIMB.amuleto):b.t==="item"?SIMB.carta:SIMB.saco}
function desenhaTile(g,x,y,b){   // moldura na cor da raridade, fundo escuro e a figura no meio
  var S=MAQ_GEO.S;
  g.fillStyle=RAR_COR[b.r];g.fillRect(x+1,y+1,REEL_W-2,TH-2);
  g.fillStyle="#1a1116";g.fillRect(x+3,y+3,REEL_W-6,TH-6);
  g.drawImage(MAQ.sim,simbolo(b)*S,0,S,S,x+Math.floor((REEL_W-S)/2),y+Math.floor((TH-S)/2),S,S);
}
function txtPx2(g,s,x,y,cor){   // letreiro com as letrinhas 3×5 em dobro
  var i,k,f;g.fillStyle=cor;
  for(i=0;i<s.length;i++){f=F35[s[i]];if(f){for(k=0;k<15;k++)if(f[k]==="1")g.fillRect(x+(k%3)*2,y+Math.floor(k/3)*2,2,2);x+=8}else x+=4}
}
// t = ms desde o giro (0 = parada antes, 99999 = parada depois). Rolos atrás, gabinete por cima, lâmpadas, letreiro e alavanca.
function pintaSlot(t,flash){
  var cv=$("sl-cv"),g=cv.getContext("2d"),s=R&&R.slot,i,j,x,u,pos,ty,d2,fim=t>=SL.stop[2];
  if(!MAQ.ok){setTimeout(function(){pintaSlot(t,flash)},60);return}
  var quase=SL.esc.length>2&&SL.esc[0].r===SL.esc[1].r&&SL.esc[0].r!=="c",fase=Math.floor(t/110),turbo=!!(s&&s.turbo),txt,cor,G=MAQ_GEO;
  g.clearRect(0,0,SL_W,SL_H);g.imageSmoothingEnabled=false;
  for(i=0;i<3;i++){
    x=REEL_X[i];u=lim(t/SL.stop[i]);pos=SL.ini[i]+(1-Math.pow(1-u,3))*SL.F[i];d2=t-SL.stop[i];
    if(d2>0&&d2<240)pos=SL.ini[i]+SL.F[i]-.22*Math.sin(Math.PI*d2/240)*(1-d2/240);   // o rolo passa um tiquinho e assenta
    g.save();g.beginPath();g.rect(x,REEL_Y,REEL_W,REEL_H);g.clip();
    g.fillStyle="#0e0a0d";g.fillRect(x,REEL_Y,REEL_W,REEL_H);
    for(j=Math.floor(pos)-2;j<=Math.floor(pos)+2;j++){
      ty=Math.round(REEL_Y+REEL_H/2-TH/2+(pos-j)*TH);
      desenhaTile(g,x,ty,SL.tiles[i][((j%SL_N)+SL_N)%SL_N]);   // o cilindro dá a volta: depois da última figura vem a primeira
    }
    g.fillStyle="rgba(9,9,13,.7)";g.fillRect(x,REEL_Y,REEL_W,5);g.fillRect(x,REEL_Y+REEL_H-5,REEL_W,5);        // sombra de cilindro
    g.fillStyle="rgba(9,9,13,.35)";g.fillRect(x,REEL_Y+5,REEL_W,6);g.fillRect(x,REEL_Y+REEL_H-11,REEL_W,6);
    g.restore();
  }
  g.drawImage(MAQ.gab,0,0);
  if(flash){g.save();g.globalCompositeOperation="source-atop";g.fillStyle="rgba(255,246,220,.28)";g.fillRect(0,0,SL_W,SL_H);g.restore()}
  for(i=0;i<3;i++){                                         // lâmpada de cada rolo acende na cor da raridade
    var lx=G.lampadas[i][0],ly=G.lampadas[i][1];u=lim(t/SL.stop[i]);
    if(u>=1&&SL.esc[i]){var c=RAR_COR[SL.esc[i].r],gl=g.createRadialGradient(lx,ly,1,lx,ly,9);
      gl.addColorStop(0,c);gl.addColorStop(1,"rgba(0,0,0,0)");g.globalAlpha=.55;g.fillStyle=gl;g.fillRect(lx-9,ly-9,18,18);g.globalAlpha=1;
      g.fillStyle=c;g.beginPath();g.arc(lx,ly,3.2,0,7);g.fill();g.fillStyle="#fff6dc";g.fillRect(lx-2,ly-2,1,1)}
  }
  // letreiro na testa do gato
  txt=fim?(s&&s.jack?"JACKPOT":turbo?"TURBO":"KAT4 SLOT"):(quase&&t>=SL.stop[1]?"QUASE":turbo?"TURBO":"KAT4 SLOT");
  cor=((fim&&s&&s.jack)||turbo)?"#f6d77a":"#f1d9a8";if(txt==="QUASE"&&fase%2)cor="#ff252d";if(flash)cor="#fff6dc";
  var lw=0;for(i=0;i<txt.length;i++)lw+=txt[i]===" "?4:8;lw-=2;
  txtPx2(g,txt,G.letreiro[0]-Math.floor(lw/2),G.letreiro[1]-5,cor);
  // linha de pagamento
  var ym=REEL_Y+Math.floor(REEL_H/2);
  g.fillStyle="#ff252d";g.fillRect(REEL_X[0]-4,ym-1,3,3);g.fillRect(REEL_X[2]+REEL_W+1,ym-1,3,3);
  if(fim){g.fillStyle=flash?"rgba(255,246,220,.9)":"rgba(255,37,45,.7)";g.fillRect(REEL_X[0]-4,ym,REEL_X[2]+REEL_W+8-REEL_X[0],1)}   // linha inteira, de uma marca à outra
  // alavanca: desce rápido (o quadro do meio só de passagem) e volta
  var q=t>0&&t<420?(t<50?0:t<100?1:t<300?2:t<350?1:0):0,A=G.alavanca;
  g.drawImage(MAQ.alav,q*A.w,0,A.w,A.h,A.x,A.y,A.w,A.h);
}
'''
s = s[:i] + NOVO + s[j:]
rv = open('/home/claude/x1/maq_arte.js', encoding='utf-8').read()
r1('function paraRolo(i){', rv + 'function paraRolo(i){')
open(p, 'w', encoding='utf-8').write(s)
print('ok')
