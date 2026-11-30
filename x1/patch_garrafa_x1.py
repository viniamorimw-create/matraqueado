# duelo: a bomba vira uma garrafa deitada no meio da mesa. O gargalo aponta para quem está perdendo;
# a pressão (quadros 1–4) segue diferença/limite; no limite a tampinha estoura e a espuma vai em quem perdeu.
import json
p='/home/claude/x1/base.html'
s=open(p,encoding='utf-8').read()
def r1(a,c):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,c)
G=json.load(open('/home/claude/x1/garrafa_arte.json'));Q0=json.load(open('/home/claude/x1/queda0.json'));G3=json.load(open('/home/claude/x1/garrafa3d.json'))
# pontos da borda da tampinha em cada ângulo (para a espuma vazar dali, não do meio do gargalo)
import base64,io,math
from PIL import Image
def _im(u):return Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGBA')
for o in G3:
    a=_im(o['src']);b=_im(o['open']);w,h=a.size;th=math.radians(o['th']);dx,dy=math.cos(th),-math.sin(th)
    pts=[(x,y) for y in range(h) for x in range(w) if a.getpixel((x,y))!=b.getpixel((x,y)) and a.getpixel((x,y))[3]>0 and sum(a.getpixel((x,y))[:3])>150]
    m=max(x*dx+y*dy for x,y in pts);cap=set(p for p in pts if p[0]*dx+p[1]*dy>m-6)
    borda=[p for p in cap if any((p[0]+i,p[1]+j) not in cap for i,j in((1,0),(-1,0),(0,1),(0,-1)))]
    o['cap']=sorted(borda);o['ccx']=sum(p[0] for p in cap)/len(cap);o['ccy']=sum(p[1] for p in cap)/len(cap)
a=s.index("  function bomba(){\n    if(CENA.boom)return;")
b=s.index("  if(frente){braco();bomba()}")+len("  if(frente){braco();bomba()}")
s=s[:a]+"  garrafaCena(t,now);"+s[b:]
a=s.index("  // explosão\n  if(CENA.boom){")
b=s.index("  if(CENA.morto===\"eu\")",a)
s=s[:a]+"  espumaCena(now,dt);\n"+s[b:]
r1("function giraBomba(para){   // dá o tapa: a bomba roda meio giro até o lado de quem vai jogar\n  CENA.alvo+=Math.PI;somTapa();treme(\"tapa\");aviso(\"TAPA!\",\"p\");\n}",
   "function giraBomba(para){   // tapa na mesa: a garrafa só balança (quem ela aponta é quem está perdendo)\n  CENA.tremeG=performance.now();somTapa();\n}")
r1("function posBomba(){var a=CENA.alvo,prof=(1-Math.cos(a))/2;return {x:97+40*Math.sin(a),y:60-8*Math.cos(a)+8*prof+6}}",
   "function posBomba(){var a=GAR.fim==null?0:GAR.fim;return {x:GAR.cx+Math.sin(a)*GAR.L*.5,y:GAR.cy-Math.cos(a)*GAR.L*.5*GAR.k}}")
JS=r'''
/* ---------- garrafa no lugar da bomba ---------- */
var GAR={cx:97,cy:64,L:44,k:.42,img:@IMGS@.map(function(s){var i=new Image();i.src=s;return i}),lado:null,spray:[],v3:@G3@.map(function(o){var i=new Image();i.src=o.src;o.img=i;var j=new Image();j.src=o.open;o.imgA=j;return o})};
var QUEDA=Object.assign({0:@Q0@},@QO@);Object.keys(QUEDA).forEach(function(k){QUEDA[k].img=QUEDA[k].fr.map(function(x){var i=new Image();i.src=x;return i})});
window.X1DBG={pts:function(a,b){J.eu.tot=a;J.ele.tot=b;desenha()},boom:function(q){explode(q)},
  eu:function(n){J.eu.tot=Math.max(0,J.eu.tot+n);desenha()},ele:function(n){J.ele.tot=Math.max(0,J.ele.tot+n);desenha()},
  pressao:function(n){if(J.eu.tot>=J.ele.tot)J.eu.tot+=n;else J.ele.tot+=n;desenha()},
  quase:function(q){var L=limite();if(q==="ele"){J.eu.tot=J.ele.tot+L-2}else{J.ele.tot=J.eu.tot+L-2}desenha()},
  zera:function(){J.eu.tot=0;J.ele.tot=0;J.eu.sc={};J.ele.sc={};desenha()},
  rodada:function(r){J.rod=Math.max(0,Math.min(RODADAS-1,r));desenha()},
  ultima:function(){J.rod=RODADAS-1;desenha()},
  giro:function(){GAR.lado=GAR.lado==="eu"?"ele":"eu";var t=J.eu.tot;J.eu.tot=J.ele.tot;J.ele.tot=t;desenha()},
  tentativas:function(){J.lances=0;desenha()},
  queda:function(){CENA.boom={x:GAR.cx,y:GAR.cy,t0:performance.now(),feito:1};CENA.morto="ele";setTimeout(function(){if(!J.fim){CENA.boom=null;CENA.morto=null}},3600)},
  plateia:function(){var st=PASS_ST[1];st.prox=0;st.l.forEach(function(p){p.fica=12})},
  info:function(){return {rod:J.rod+1,eu:J.eu.tot,ele:J.ele.tot,lim:limite(),vez:J.vez}}};
function garrafaQuadro(){var r=dif()/Math.max(1,limite());return r<.25?0:r<.5?1:r<.8?2:3}
function garrafaAlvo(now){
  if(CENA.boom)return;
  var perde=J.eu.tot<J.ele.tot?"eu":J.ele.tot<J.eu.tot?"ele":GAR.lado;
  if(!perde)perde="eu";
  if(GAR.ang==null){GAR.ang=GAR.fim=perde==="eu"?Math.PI:0;GAR.lado=perde;return}
  if(perde===GAR.lado)return;
  var d=perde==="eu"?Math.PI:0,dd=((d-GAR.ang)%(2*Math.PI)+2*Math.PI)%(2*Math.PI);
  GAR.ini=GAR.ang;GAR.fim=GAR.ang+dd+2*Math.PI*2;GAR.t0=now;GAR.dur=2600;GAR.lado=perde;somTapa()}
function garrafaGiro(now){   // gira só num sentido: sai embalada e perde velocidade (atrito constante)
  if(GAR.t0==null)return;var u=Math.min(1,(now-GAR.t0)/GAR.dur);
  GAR.ang=GAR.ini+(GAR.fim-GAR.ini)*(1-(1-u)*(1-u));if(u>=1)GAR.t0=null}
function garrafaCena(t,now){
  garrafaAlvo(now);garrafaGiro(now);
  var q=CENA.boom?4:garrafaQuadro();
  var a=GAR.ang==null?0:GAR.ang,th=((90-a*180/Math.PI)%360+360)%360,best=GAR.v3[0],bd=999;
  GAR.v3.forEach(function(o){var d=Math.abs(o.th-th);d=Math.min(d,360-d);if(d<bd){bd=d;best=o}});
  var bi=CENA.boom?best.imgA:best.img;if(!bi.complete||!bi.naturalWidth)return;
  var tre=0;
  if(!CENA.boom&&q>=3)tre=Math.sin(now/30)*.9;
  if(!CENA.boom){var fimK=Math.pow(Math.min(1,J.rod/Math.max(1,RODADAS-1)),2);tre+=Math.sin(now/26)*fimK*1.3*(.4+.6*dif()/Math.max(1,limite()))}   // treme mais perto do fim da partida
  if(CENA.tremeG&&now-CENA.tremeG<350)tre+=Math.sin((now-CENA.tremeG)/25)*1.2;
  g.save();g.imageSmoothingEnabled=false;g.drawImage(bi,Math.round(GAR.cx+tre-best.cx),Math.round(GAR.cy-best.cy),best.w,best.h);g.restore();
  if(!CENA.boom&&q>=2&&best.cap&&best.cap.length){   // vaza pela borda da tampinha, em vários pontos
    var ox=Math.round(GAR.cx+tre-best.cx),oy=Math.round(GAR.cy-best.cy),n=q===3?(Math.random()<.6?1+(Math.random()*3|0):0):(Math.random()<.2?1:0);
    for(var k=0;k<n;k++){var c=best.cap[Math.random()*best.cap.length|0],ux=c[0]-best.ccx,uy=c[1]-best.ccy,l=Math.hypot(ux,uy)||1,sp=6+Math.random()*10;
      GAR.spray.push({x:ox+c[0],y:oy+c[1],vx:ux/l*sp+(Math.random()-.5)*4,vy:uy/l*sp-4-Math.random()*6,v:.25+Math.random()*.3,s:Math.random()<.5?1:2})}}
}
function espumaCena(now,dt){
  if(CENA.boom&&!CENA.boom.feito){CENA.boom.feito=1;var p=posBomba(),alvoY=CENA.morto==="eu"?1:-1;
    for(var i=0;i<90;i++){var ang=(CENA.morto==="eu"?Math.PI/2:-Math.PI/2)+(Math.random()-.5)*1.3,v=40+Math.random()*90;
      GAR.spray.push({x:p.x,y:p.y,vx:Math.cos(ang)*v*.8,vy:Math.sin(ang)*v,v:.6+Math.random()*.8,big:Math.random()<.4})}
    if(!(CENA.morto==="ele"&&QUEDA[CFG.look]))CENA.tampa={x:p.x,y:p.y,vx:(Math.random()-.5)*40,vy:-70,t:0}}
  for(var i=GAR.spray.length-1;i>=0;i--){var f=GAR.spray[i];f.v-=dt;f.x+=f.vx*dt;f.y+=f.vy*dt;f.vy+=50*dt;if(f.v<=0){GAR.spray.splice(i,1);continue}
    var z=f.s||(f.big?3:2);px(f.x,f.y,z,z,f.v>.3?"#fff6e0":"#f0d898")}
  var tp=CENA.tampa;if(tp&&tp.t<1.6){tp.t+=dt;tp.x+=tp.vx*dt;tp.y+=tp.vy*dt;tp.vy+=120*dt;px(tp.x-2,tp.y-1,5,2,"#c98a30");px(tp.x-2,tp.y+1,5,1,"#7a4a10")}
  if(CENA.boom&&CENA.morto){var e=(now-CENA.boom.t0)/1400;if(e<1){g.fillStyle="rgba(255,246,224,"+(1-e)*.35+")";
    g.beginPath();if(CENA.morto==="eu")g.ellipse(97,80,90*(.5+e),30,0,0,7);else g.ellipse(97,24,34*(.6+e*.6),26*(.6+e*.6),0,0,7);g.fill()}}
}
'''.replace('@IMGS@',json.dumps(G)).replace('@G3@',json.dumps(G3)).replace('@Q0@',json.dumps(Q0)).replace('@QO@',json.dumps(json.load(open('/home/claude/x1/queda_outros.json'))))
i=s.index('function px(x,y,w,h,c){');s=s[:i]+JS+s[i:]
# rival toma a tampada e cai para trás (pernas para o alto); depois levanta em linha reta com a cara de antes
r1('function rivalArte(look,e){\n  var s=SPR[look];if(!s||!s.ok)return false;','''function rivalArte(look,e){
  var s=SPR[look];if(!s||!s.ok)return false;
  if(e.morto&&QUEDA[look]&&CENA.boom){var Qd=QUEDA[look],el=performance.now()-CENA.boom.t0,T=Qd.img.length===7?[0,150,330,520,700,950,1300]:[0,150,330,520,700,880,1060,1300],TL=2900,TU=600;
    if(el<TL){var f=0;for(var i=0;i<T.length;i++)if(el>=T[i])f=i;var im=Qd.img[f];
      if(im.complete&&im.naturalWidth){g.save();g.beginPath();g.rect(0,0,195,58);g.clip();g.imageSmoothingEnabled=false;g.drawImage(im,Math.round(99-Qd.w/2),58-Qd.h+3-(f>=Qd.img.length-2?2:0),Qd.w,Qd.h);g.restore()}
      return true}
    var u=Math.min(1,(el-TL)/TU),dy=Math.round((1-u)*s.h);
    g.save();g.beginPath();g.rect(0,0,195,58);g.clip();g.imageSmoothingEnabled=false;g.drawImage(s.img,0,0,s.w,s.h,Math.round(97-s.w/2),SPR_Y+dy,s.w,s.h);g.restore();
    return true}''')
r1('var q=e.morto?5:(e.vence','var q=e.morto?(QUEDA[look]?0:2):(e.vence')
r1('  setTimeout(function(){fim(quem==="eu"?"ele":"eu",true)},1500);','  setTimeout(function(){fim(quem==="eu"?"ele":"eu",true)},quem==="ele"&&QUEDA[CFG.look]?3800:1500);')
# sem fuligem de bomba: derrotado usa a cara de bravo, sem quadro chamuscado nem sombra escura
r1('dy=e.morto?2:(Math.sin','dy=e.morto?0:(Math.sin')
r1('  if(e.morto&&!arte){g.fillStyle="rgba(8,6,8,.62)";g.fillRect(64,0,68,57)}','')
# textos visíveis
for a_,c_ in [('<span>Bomba</span>','<span>Pressão</span>'),
              ('"Vez de "+nomeR()+". A bomba está do outro lado."','"Vez de "+nomeR()+"."'),
              ('(bomba?"BUM!":"ESCAPOU")','(bomba?"ESTOUROU!":"ESCAPOU")'),('(bomba?"BUM!":"NÃO DEU")','(bomba?"ESTOUROU!":"NÃO DEU")'),
              ('"A bomba estourou do lado de "+nomeR()+".','"A garrafa estourou na cara de "+nomeR()+".'),
              ('"A bomba estourou na sua mão. "','"A garrafa estourou na sua cara. "'),
              ('A bomba estoura acima de','A garrafa estoura acima de')]:
    if s.count(a_)==1:s=s.replace(a_,c_)
    else:print('não achei',a_[:40],s.count(a_))
open(p,'w',encoding='utf-8').write(s);print('ok')
